"""Runs the ORLEN analysis and writes ``results/orlen``: CSV tables, ``summary.md`` and ``orlen_nowcast.png``."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .. import report as base
from .equity import equity_tests
from .model import SPECS, average_cracks, cee_nowcasts, evaluate, level_residuals, nowcast, to_quarters
from .sources import EQUITY_DIR, FRED_DIR, ORLEN_DIR, load_equity, load_orlen, load_prices

START = "2014-01"  # first out-of-sample month; 2008-2013 is the first estimation window
EQUITY_START = "2011-01"  # first month of the share tests (MSCI Poland in PLN starts in mid-2010)


def run(out: Path, orlen_dir: Path = ORLEN_DIR, fred_dir: Path = FRED_DIR, equity_dir: Path = EQUITY_DIR, start: str = START) -> dict:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    margins, cee = load_orlen(orlen_dir)
    prices = load_prices(fred_dir)
    cracks, cracks_q = average_cracks(prices, "M"), average_cracks(prices, "Q")
    y = margins["refining_margin"].dropna()
    y_q = to_quarters(y)

    # 1. accuracy of the nowcast against the last published value
    results_m = {spec: nowcast(y, cracks.loc[y.index, cols], start) for spec, cols in SPECS.items()}
    results_q = {spec: nowcast(y_q, cracks_q.loc[y_q.index, cols], start[:4] + "Q1") for spec, cols in SPECS.items()}
    accuracy = pd.concat([evaluate(results_m).assign(freq="monthly"), evaluate(results_q, lags=2).assign(freq="quarterly")])
    accuracy.to_csv(out / "accuracy.csv", index=False)
    for spec in SPECS:
        results_m[spec].to_csv(out / f"nowcast_monthly_{spec.lower()}.csv")
        results_q[spec].to_csv(out / f"nowcast_quarterly_{spec.lower()}.csv")

    # 2. formula changes
    breaks = level_residuals(y, cracks.loc[y.index, SPECS["USGC"]])
    breaks.to_csv(out / "level_residuals_by_year.csv")

    # 3. the new quarterly CEE indicator
    cee_tab = pd.concat({spec: cee_nowcasts(y_q, cee, cracks_q, cols) for spec, cols in SPECS.items()}, names=["spec"]).reset_index()
    cee_tab.to_csv(out / "cee_nowcasts.csv", index=False)

    # 4. ORLEN's shares, if the prices have been downloaded
    equity = None
    ret = load_equity(equity_dir)
    if ret is not None:
        nc_long = nowcast(y, cracks.loc[y.index, SPECS["USGC"]], EQUITY_START)
        equity = equity_tests(nc_long, ret, brent=prices["brent"], daily=load_equity(equity_dir, freq="D"))
        equity[0].to_csv(out / "equity_regressions.csv", index=False)
        equity[1].to_csv(out / "equity_strategy.csv", index=False)

    last_day = prices["brent"].dropna().index[-1].date()
    days = int(cracks_q["days"].iloc[-1])
    figure(results_q["USGC"], cee, cee_tab[cee_tab["spec"] == "USGC"].set_index("quarter"), last_day, out / "orlen_nowcast.png")
    summary(accuracy, breaks, cee_tab, cracks_q.drop(columns="days"), last_day, days, equity, out / "summary.md")
    return {"accuracy": accuracy, "cee": cee_tab, "breaks": breaks, "equity": equity}


def figure(rq: pd.DataFrame, cee: pd.Series, cee_now: pd.DataFrame, last_day, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 4))
    x = rq.index.to_timestamp()
    ax.plot(x, rq["actual"], color="#222222", lw=1.6, label="published model refining margin")
    ax.plot(x, rq["nowcast"], color="#d95f02", lw=1.2, ls="--", label="nowcast at quarter end (US Gulf Coast cracks)")
    ax.plot(cee.index.to_timestamp(), cee.to_numpy(), "o-", color="#1b9e77", lw=1.6, ms=4, label="published CEE refining indicator (2026)")
    past, future = cee_now[cee_now["actual"].notna()], cee_now[cee_now["actual"].isna()]
    ax.plot(past.index.to_timestamp(), past["nowcast"], "o", mfc="none", color="#d95f02", ms=6, label="nowcast of the CEE indicator")
    if not future.empty:
        ax.plot(future.index.to_timestamp(), future["nowcast"], "D", color="#d95f02", ms=7, label=f"nowcast, not yet published (prices to {last_day})")
        for t, v in future["nowcast"].items():
            ax.annotate(f"{v:.1f}", (t.to_timestamp(), v), textcoords="offset points", xytext=(8, -3), fontsize=8, color="#d95f02")
    ax.set_ylabel("USD/bbl", fontsize=8)
    base._style(ax, "ORLEN refining margin: published values and nowcasts, quarterly averages")
    ax.legend(fontsize=7, frameon=False, loc="upper left")
    base._save(fig, path)


ACCURACY_COLS = {
    "model": "Cracks",
    "period": "Period",
    "n": "n",
    "rmse": "RMSE nowcast",
    "rmse_last": "RMSE last published",
    "rmse_ratio": "ratio",
    "dm_t": "DM t",
    "direction": "direction right",
}


def summary(accuracy, breaks, cee_tab, cracks_q, last_day, days, equity, path: Path) -> None:
    lines = ["# ORLEN refining margin nowcast", "", f"Prices to {last_day}. All margins and cracks in USD/bbl.", ""]
    for freq in ("quarterly", "monthly"):
        lines += [f"## Accuracy, {freq} (DM t > 0: the nowcast is more accurate than the last published value)", ""]
        lines += [base.fmt(accuracy[accuracy["freq"] == freq], ACCURACY_COLS, {"n": 0, "direction": "%"}), ""]
    lines += ["## CEE refining indicator, 2026 (betas from the 2008-2025 model margin)", ""]
    cee_tab = cee_tab.assign(quarter=cee_tab["quarter"].astype(str))
    lines += [base.fmt(cee_tab, {"spec": "Cracks", "quarter": "Quarter", "last_published": "Previous quarter", "nowcast": "Nowcast", "actual": "Published"}, {}), ""]
    lines += [f"The last quarter averages the {days} trading days so far.", ""]
    lines += ["## Mean residual of one static level regression, by year (formula changes show as jumps)", ""]
    lines += [base.fmt(breaks.reset_index(), {"year": "Year", "mean_residual": "Mean residual"}, {"year": 0}), ""]
    lines += ["## Quarterly average prices and cracks", ""]
    q = cracks_q.loc["2025Q1":].copy()
    q.index = pd.Index(q.index.astype(str), name="quarter")
    q = q.reset_index()
    lines += [base.fmt(q, {c: c for c in q.columns}, {}), ""]
    if equity is None:
        lines += ["ORLEN share prices not downloaded: run `crack orlen-download --equity` for the share tests.", ""]
    else:
        regs, strat = equity
        lines += ["## ORLEN excess return over MSCI Poland (PLN) and the margin, monthly, Newey-West t", ""]
        lines += [base.fmt(regs, {"test": "Test", "period": "Period", "beta_pct_per_usd": "% per USD/bbl", "t": "t", "r2": "R2", "n": "n"}, {"r2": 3, "n": 0}), ""]
        lines += ["## Long ORLEN / short MSCI Poland for one month after a positive surprise, short after a negative one (20 bp per unit of turnover)", ""]
        strat_cols = {"period": "Period", "ann_return": "Return", "ann_vol": "Volatility", "sharpe": "Sharpe", "hit": "Months up", "n": "n"}
        lines += [base.fmt(strat, strat_cols, {"ann_return": "%", "ann_vol": "%", "hit": "%", "n": 0}), ""]
    Path(path).write_text("\n".join(lines))
