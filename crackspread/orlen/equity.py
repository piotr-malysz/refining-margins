"""Do ORLEN's shares price the margin, and when?

``surprise`` (nowcast minus the last published value) is known at the end of month ``t``. ORLEN published the
month-``t`` margin in the first days of ``t+1``. The tests ask whether the surprise lines up with ORLEN's excess return
over MSCI Poland in the same month, in the next month, and within the next month in the publication window.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .. import stats

SUBPERIODS = {"2011-2025": ("2011", "2025"), "2011-2015": ("2011", "2015"), "2016-2021": ("2016", "2021"), "2022-2025": ("2022", "2025")}
STRATEGY_PERIODS = {"2011-2025": ("2011", "2025"), "2011-2018": ("2011", "2018"), "2019-2025": ("2019", "2025")}
PUBLICATION_DAYS = 6  # trading days at the start of a month in which ORLEN published the previous month's margin


def split_month(excess_daily: pd.Series, first: int = PUBLICATION_DAYS) -> pd.DataFrame:
    """Excess return over the first ``first`` trading days of each month and over the rest of the month."""
    g = excess_daily.groupby(excess_daily.index.to_period("M"))
    return pd.DataFrame({"early": g.apply(lambda x: x.iloc[:first].sum()), "late": g.apply(lambda x: x.iloc[first:].sum())})


def _frame(nc: pd.DataFrame, ret: pd.DataFrame, brent: pd.Series | None, daily: pd.DataFrame | None) -> pd.DataFrame:
    d = ret.join(nc, how="inner")
    d["change"] = d["actual"] - d["last"]
    d["surprise"] = d["nowcast"] - d["last"]
    d["next_excess"] = ret["excess"].shift(-1).reindex(d.index)
    if brent is not None:  # month-end oil price change, the predictor of Driesprong, Jacobsen and Maat (2008)
        eom = brent.dropna().resample("ME").last()
        eom.index = eom.index.to_period("M")
        d["brent_change"] = np.log(eom).diff().reindex(d.index) * 100
    if daily is not None:
        parts = split_month(daily["excess"])
        d["next_first6"] = parts["early"].shift(-1).reindex(d.index)
        d["next_rest"] = parts["late"].shift(-1).reindex(d.index)
    return d


def equity_tests(
    nc: pd.DataFrame,
    ret: pd.DataFrame,
    brent: pd.Series | None = None,
    daily: pd.DataFrame | None = None,
    cost: float = 0.002,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Regressions of ORLEN's excess return on the margin and its surprise, and a long/short strategy on the surprise.

    Returns the regressions (slope in % of excess return per USD/bbl, Newey-West t) by subperiod, and the strategy:
    long ORLEN and short MSCI Poland for one month after a positive surprise, the reverse after a negative one, with
    ``cost`` per unit of change in the position (a flip from long to short costs twice ``cost``).
    """
    d = _frame(nc, ret, brent, daily)
    tests = [
        ("excess", [], "same month, published change", "change"),
        ("excess", [], "same month, nowcast surprise", "surprise"),
        ("next_excess", [], "next month, nowcast surprise", "surprise"),
    ]
    if "brent_change" in d:
        tests.append(("next_excess", ["brent_change"], "next month, surprise with Brent change as control", "surprise"))
    if "next_first6" in d:
        tests += [("next_first6", [], "next month, first 6 trading days", "surprise"), ("next_rest", [], "next month, remaining days", "surprise")]
    rows = []
    for lhs, controls, label, rhs in tests:
        names = [rhs] + controls
        for period, (a, b) in SUBPERIODS.items():
            s = d.loc[a:b, [lhs] + names].dropna()
            fit = stats.ols(s[lhs] * 100, s[names], lags=4, names=names)
            rows.append({"test": label, "period": period, "beta_pct_per_usd": fit["coef"][rhs], "t": fit["t"][rhs], "r2": fit["r2"], "n": fit["n"]})

    pos = np.sign(d["surprise"])
    gross = (pos * d["next_excess"]).dropna()
    net = gross - cost * pos.diff().abs().reindex(gross.index).fillna(1.0)
    strat = []
    for period, (a, b) in STRATEGY_PERIODS.items():
        x = net.loc[a:b]
        strat.append(
            {"period": period, "ann_return": x.mean() * 12, "ann_vol": x.std() * np.sqrt(12), "sharpe": x.mean() / x.std() * np.sqrt(12), "hit": (x > 0).mean(), "n": len(x)}
        )
    return pd.DataFrame(rows), pd.DataFrame(strat)
