import numpy as np
import pandas as pd
import pytest

from crackspread import orlen


def _synthetic(n=120, seed=0):
    rng = np.random.default_rng(seed)
    idx = pd.period_range("2010-01", periods=n, freq="M")
    x = pd.DataFrame(np.cumsum(rng.normal(size=(n, 2)), axis=0), index=idx, columns=["a", "b"])
    y = 0.4 * x["a"] - 0.2 * x["b"] + 5 + np.cumsum(rng.normal(scale=0.05, size=n))
    return y, x


# --------------------------------------------------------------------------------------------- model


def test_change_betas_recover_known_coefficients():
    y, x = _synthetic()
    beta = orlen.change_betas(y, x)
    assert abs(beta["a"] - 0.4) < 0.03 and abs(beta["b"] + 0.2) < 0.03


def test_nowcast_does_not_use_the_target_period():
    y, x = _synthetic()
    base = orlen.nowcast(y, x, "2015-01")
    shocked = y.copy()
    t = pd.Period("2016-06", "M")
    shocked.loc[t] += 100.0
    again = orlen.nowcast(shocked, x, "2015-01")
    assert again.loc[t, "nowcast"] == base.loc[t, "nowcast"]
    assert again.loc[t, "actual"] == base.loc[t, "actual"] + 100.0


def test_nowcast_is_robust_to_a_level_shift():
    y, x = _synthetic()
    shifted = y.copy()
    shifted.loc[pd.Period("2016-01", "M") :] += 5.0  # a formula change
    r = orlen.nowcast(shifted, x, "2016-02")
    assert (r["actual"] - r["nowcast"]).abs().max() < 0.5


def test_nowcast_beats_last_value_when_cracks_drive_the_margin():
    y, x = _synthetic()
    ev = orlen.evaluate({"test": orlen.nowcast(y, x, "2013-01")})
    row = ev[ev["period"] == "2014-2021"].iloc[0]
    assert row["rmse_ratio"] < 0.5 and row["dm_t"] > 2


def test_average_cracks_uses_daily_data_for_a_running_period():
    days = pd.bdate_range("2026-10-01", "2026-12-01")
    prices = pd.DataFrame({c: 42.0 for c in ["gasoline_nyh", "ulsd_nyh", "gasoline_usgc", "ulsd_usgc"]}, index=days)
    prices["brent"] = 40.0
    prices.loc["2026-12-01", "brent"] = 100.0
    q = orlen.average_cracks(prices, "Q")
    assert q["brent"].iloc[-1] == pytest.approx((40.0 * (len(days) - 1) + 100.0) / len(days))
    assert q["gasoline_crack_usgc"].iloc[-1] == pytest.approx(42.0 - q["brent"].iloc[-1])
    assert q["days"].iloc[-1] == len(days)


def test_cee_nowcast_chains_from_the_last_published_quarter():
    y, x = _synthetic(n=72)
    yq = orlen.to_quarters(y)
    xq = x.groupby(x.index.asfreq("Q")).mean()
    cee = pd.Series([12.0, 14.0], index=pd.PeriodIndex(["2015Q1", "2015Q2"], freq="Q"))
    tab = orlen.cee_nowcasts(yq, cee, xq, ["a", "b"], until="2014Q4")
    beta = orlen.change_betas(yq.loc[:"2014Q4"], xq.loc[:"2014Q4"])
    t = pd.Period("2015Q2", "Q")
    assert tab.loc[t, "nowcast"] == pytest.approx(12.0 + float(beta @ (xq.loc[t] - xq.loc[t - 1])))
    assert tab.loc[t, "actual"] == 14.0 and np.isnan(tab.loc[pd.Period("2015Q3", "Q"), "actual"])


# --------------------------------------------------------------------------------------------- equity


def _equity(n=180, seed=3, lag_effect=0.01):
    """Monthly returns whose next-month excess return loads on the surprise, all of it in the first six days."""
    rng = np.random.default_rng(seed)
    idx = pd.period_range("2010-01", periods=n, freq="M")
    surprise = rng.normal(size=n)
    nc = pd.DataFrame({"last": 10.0, "nowcast": 10.0 + surprise, "actual": 10.0 + surprise + rng.normal(scale=0.3, size=n)}, index=idx)
    days = pd.bdate_range(idx[0].start_time, idx[-1].end_time)
    daily_excess = pd.Series(rng.normal(scale=0.01, size=len(days)), index=days)
    by_month = daily_excess.groupby(days.to_period("M"))
    for i, (p, g) in enumerate(by_month):
        if i > 0:
            daily_excess.loc[g.index[:6]] += lag_effect * surprise[i - 1] / 6
    daily = pd.DataFrame({"excess": daily_excess})
    monthly = daily_excess.groupby(days.to_period("M")).sum()
    ret = pd.DataFrame({"orlen": monthly, "market": 0.0, "excess": monthly})
    return nc, ret, daily


def test_equity_tests_find_the_lag_in_the_publication_window():
    nc, ret, daily = _equity()
    regs, strat = orlen.equity_tests(nc, ret, daily=daily)
    get = regs.set_index(["test", "period"])
    assert get.loc[("next month, first 6 trading days", "2011-2025"), "t"] > 4
    assert abs(get.loc[("next month, remaining days", "2011-2025"), "t"]) < 2.5
    assert get.loc[("next month, first 6 trading days", "2011-2025"), "beta_pct_per_usd"] == pytest.approx(1.0, abs=0.3)
    assert get.loc[("next month, nowcast surprise", "2011-2025"), "beta_pct_per_usd"] > 0.5
    assert strat.set_index("period").loc["2011-2025", "sharpe"] > 0


def test_split_month_adds_up_to_the_month():
    days = pd.bdate_range("2026-01-01", "2026-03-31")
    x = pd.Series(np.arange(len(days), dtype=float), index=days)
    parts = orlen.split_month(x)
    assert np.allclose(parts.sum(axis=1).to_numpy(), x.groupby(days.to_period("M")).sum().to_numpy())
    assert parts.loc[pd.Period("2026-01", "M"), "early"] == x.iloc[:6].sum()


# --------------------------------------------------------------------------------------------- sources


def test_extract_workbook_reads_monthly_and_quarterly_blocks(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    wb = openpyxl.Workbook()
    ws = wb.active
    months = ["Styczeń", "Luty", "Marzec", "Kwiecień", "Maj", "Czerwiec", "Lipiec", "Sierpień", "Wrzesień", "Październik", "Listopad", "Grudzień"]
    ws.append(["Dane makro - średnia: 2025", *months])
    ws.append(["Modelowa marża rafineryjna", *[float(i) for i in range(1, 13)]])
    ws.append(["Dyferencjał", *[0.5] * 12])
    ws.append(["Something else", *[99.0] * 12])
    ws.append([None])
    ws.append(["Dane makro - średnia: 2026", "1Q", "2Q", "3Q", "4Q"])
    ws.append(["Wskaźnik Marży Rafineryjnej CEE (USD/bbl)", 12.9, 14.5, 35.9, None])
    path = tmp_path / "macro.xlsx"
    wb.save(path)
    monthly, quarterly = orlen.extract_workbook(path)
    assert list(monthly.columns) == ["differential", "refining_margin"]
    assert monthly.loc["2025-12", "refining_margin"] == 12.0 and len(monthly) == 12
    assert quarterly["cee_refining_index"].to_dict() == {"2026Q1": 12.9, "2026Q2": 14.5, "2026Q3": 35.9}


def test_shipped_data_load():
    margins, cee = orlen.load_orlen()
    assert margins.index[0] == pd.Period("2008-01", "M") and margins["refining_margin"].notna().sum() == 216
    assert cee.loc[pd.Period("2026Q3", "Q")] == 35.9
    prices = orlen.load_prices()
    assert set(prices.columns) == set(orlen.FRED_FILES)
    assert prices.index.is_monotonic_increasing
