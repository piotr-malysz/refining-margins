import numpy as np
import pandas as pd
import pytest

from crackspread import calendar, data, spreads
from crackspread import strategy as st

LEGS = ["cl", "rb", "ho"]


@pytest.fixture(scope="module")
def eia():
    return data.load_levels(), data.load_levels(files=data.EIA_NEXT)


def _as_in_the_file(levels, start, end):
    """Returns with the gap of the futures file: contract 1 over contract 1, and none on the first session of a new contract."""
    days = levels.index[levels[LEGS].notna().any(axis=1)]
    r = levels.loc[days, LEGS].pct_change(fill_method=None)
    for leg, roll in calendar.roll_days(days).items():
        r.loc[r.index.isin(roll), leg] = 0.0
    r.loc["2020-04-20", "cl"] = 0.0
    return r.loc[start:end]


def test_eia_files_and_known_prices():
    lv = data.load_levels()
    assert lv.loc["2008-07-03", "cl"] == 145.29
    assert lv.loc["2020-04-20", "cl"] == -37.63
    assert abs(lv.loc["2024-04-05", "rb"] - 2.789 * 42) < 1e-9
    assert lv.index.is_monotonic_increasing


def test_wti_last_trading_days():
    assert calendar.wti_last_trade(2020, 4) == pd.Timestamp("2020-04-21")  # May 2020 contract, 25th a Saturday
    assert calendar.wti_last_trade(2020, 5) == pd.Timestamp("2020-05-19")  # 25th is Memorial Day
    assert calendar.wti_last_trade(2020, 9) == pd.Timestamp("2020-09-22")
    assert calendar.wti_last_trade(1990, 5) == pd.Timestamp("1990-05-22")


def test_mismatch_window():
    idx = pd.bdate_range("2020-09-18", "2020-10-02")
    m = calendar.mismatch(idx)
    assert not m.loc["2020-09-22"]
    assert m.loc["2020-09-23"] and m.loc["2020-09-30"]
    assert not m.loc["2020-10-01"]


def test_wti_expires_early_when_the_exchange_closes_an_extra_day():
    assert calendar.wti_last_trade(2006, 11) == pd.Timestamp("2006-11-17")
    assert calendar.wti_last_trade(2007, 12) == pd.Timestamp("2007-12-18")
    assert calendar.wti_last_trade(2012, 11) == pd.Timestamp("2012-11-16")


def test_roll_days_are_the_first_sessions_of_the_new_contract():
    s = pd.DatetimeIndex(["2020-03-31", "2020-04-01", "2020-04-20", "2020-04-21", "2020-04-22", "2020-04-30", "2020-05-01"])
    r = calendar.roll_days(s)
    assert list(r["cl"]) == [pd.Timestamp("2020-04-22")]
    assert list(r["rb"]) == list(r["ho"]) == [pd.Timestamp("2020-04-01"), pd.Timestamp("2020-05-01")]


def test_missing_roll_day_returns_come_from_the_same_contract(eia):
    levels, following = eia
    file = _as_in_the_file(levels, "2022-01-03", "2022-06-30")
    filled, counts = data.fill_missing(file, levels, following)
    # 1 March 2022: the April ULSD contract rose from contract 2 on 28 February to contract 1
    assert file.loc["2022-03-01", "ho"] == 0.0
    assert filled.loc["2022-03-01", "ho"] == pytest.approx(levels.loc["2022-03-01", "ho"] / following.loc["2022-02-28", "ho"] - 1)
    assert filled.loc["2022-03-01", "ho"] == pytest.approx(0.075, abs=0.001)
    assert filled.loc["2022-03-23", "cl"] == pytest.approx(levels.loc["2022-03-23", "cl"] / following.loc["2022-03-22", "cl"] - 1)
    assert (counts.left_out == 0).all() and (counts.filled == counts.without_return).all()
    rolls = calendar.roll_days(data.sessions(levels, file))
    for leg in LEGS:
        assert filled[leg].drop(rolls[leg], errors="ignore").equals(file[leg].drop(rolls[leg], errors="ignore"))


def test_roll_day_without_a_price_is_left_out_not_zero(eia):
    levels, following = eia
    file = _as_in_the_file(levels, "2022-01-03", "2022-06-30")
    gap = following.copy()
    gap.loc["2022-02-28", "ho"] = np.nan
    filled, counts = data.fill_missing(file, levels, gap)
    assert np.isnan(filled.loc["2022-03-01", "ho"])
    assert counts.set_index("leg").left_out["ho"] == 1


def test_negative_price_has_no_return(eia):
    levels, following = eia
    filled, _ = data.fill_missing(_as_in_the_file(levels, "2020-04-01", "2020-04-30"), levels, following)
    assert filled.loc["2020-04-20", "cl"] == 0.0


def test_pnl_is_the_change_of_the_spread_when_nothing_rolls(eia):
    levels, following = eia
    returns, _ = data.fill_missing(_as_in_the_file(levels, "2022-01-03", "2022-12-30"), levels, following)
    pnl = st.unit_pnl("321", levels, returns).pnl
    quoted = spreads.build(levels)["321"].dropna()
    rolls = calendar.roll_days(data.sessions(levels, returns))
    days = [d for d in pnl.index[1:] if d in quoted.index and d not in rolls["cl"] and d not in rolls["rb"]]
    gone = quoted.diff().reindex(days)
    np.testing.assert_allclose(pnl[days], gone, atol=1e-9)
    # Brent traded on 4 July 2022 and NYMEX did not: the session after the holiday counts, the holiday does not
    assert np.isfinite(levels.loc["2022-07-04", "brent_spot"]) and pd.Timestamp("2022-07-04") not in pnl.index
    assert pnl["2022-07-05"] == pytest.approx(quoted["2022-07-05"] - quoted["2022-07-01"])
