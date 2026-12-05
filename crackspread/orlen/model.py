"""Cracks from daily prices, the change-based nowcast, its accuracy, and the check on ORLEN's 2026 CEE indicator."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .. import stats

# Regressors of each specification: gasoline and diesel cracks at one US hub, and the Brent price.
SPECS = {
    "USGC": ["gasoline_crack_usgc", "diesel_crack_usgc", "brent"],
    "NYH": ["gasoline_crack_nyh", "diesel_crack_nyh", "brent"],
}
# Evaluation periods: calm years, the years after the 2022 formula change, and all out-of-sample years.
PERIODS = {"2014-2021": ("2014", "2021"), "2022-2025": ("2022", "2025"), "2014-2025": ("2014", "2025")}


def average_cracks(prices: pd.DataFrame, freq: str = "M") -> pd.DataFrame:
    """Monthly (``M``) or quarterly (``Q``) averages of daily prices and cracks against Brent (USD/bbl).

    Averages come straight from the daily data, so a period that is still running is the mean of the days so far;
    ``days`` counts the Brent quotes in each period.
    """
    rule = {"M": "MS", "Q": "QS"}[freq]
    m = prices.resample(rule).mean()
    m.index = m.index.to_period(freq)
    out = pd.DataFrame({"brent": m["brent"]})
    for hub in ("usgc", "nyh"):
        out[f"gasoline_crack_{hub}"] = m[f"gasoline_{hub}"] - m["brent"]
        out[f"diesel_crack_{hub}"] = m[f"ulsd_{hub}"] - m["brent"]
    out["days"] = prices["brent"].resample(rule).count().to_numpy()
    return out


def to_quarters(x: pd.Series) -> pd.Series:
    """Quarterly mean of a monthly series (ORLEN's quarterly figures are averages of its months)."""
    return x.groupby(x.index.asfreq("Q")).mean()


def change_betas(y: pd.Series, x: pd.DataFrame) -> pd.Series:
    """Least-squares betas of the change in ``y`` on the changes in ``x``, without a constant."""
    d = pd.concat([y.diff().rename("y"), x.diff()], axis=1).dropna()
    beta, *_ = np.linalg.lstsq(d[x.columns].to_numpy(), d["y"].to_numpy(), rcond=None)
    return pd.Series(beta, index=x.columns)


def nowcast(y: pd.Series, x: pd.DataFrame, start: str) -> pd.DataFrame:
    """Expanding-window nowcast of ``y_t`` at the end of period ``t``.

    The information set is ``y`` up to ``t-1`` (the last published value) and ``x`` up to ``t``. The betas are
    estimated only on periods before ``t``, so the target never enters its own forecast. Working in changes makes
    the nowcast robust to shifts in the level of ``y``, such as ORLEN's 2022 formula change.
    """
    rows = []
    for t in y.index[y.index >= pd.Period(start, y.index.freq)]:
        beta = change_betas(y.loc[: t - 1], x.loc[: t - 1])
        change = float(beta @ (x.loc[t] - x.loc[t - 1]))
        rows.append({"period": t, "actual": y.loc[t], "last": y.loc[t - 1], "nowcast": y.loc[t - 1] + change})
    return pd.DataFrame(rows).set_index("period")


def evaluate(results: dict[str, pd.DataFrame], lags: int = 4) -> pd.DataFrame:
    """RMSE, MAE, Diebold-Mariano t against the last published value, and the share of correct directions."""
    rows = []
    for name, r in results.items():
        for label, (a, b) in PERIODS.items():
            s = r.loc[a:b]
            if s.empty:
                continue
            e_model, e_last = s["actual"] - s["nowcast"], s["actual"] - s["last"]
            moved = (s["actual"] - s["last"]) != 0
            hit = (np.sign(s["nowcast"] - s["last"]) == np.sign(s["actual"] - s["last"]))[moved].mean()
            t, _ = stats.diebold_mariano(e_model**2, e_last**2, lags=lags)
            rows.append(
                {
                    "model": name,
                    "period": label,
                    "n": len(s),
                    "rmse": float(np.sqrt((e_model**2).mean())),
                    "rmse_last": float(np.sqrt((e_last**2).mean())),
                    "rmse_ratio": float(np.sqrt((e_model**2).mean() / (e_last**2).mean())),
                    "mae": float(e_model.abs().mean()),
                    "dm_t": t,
                    "direction": float(hit),
                }
            )
    return pd.DataFrame(rows)


def level_residuals(y: pd.Series, x: pd.DataFrame) -> pd.Series:
    """Yearly mean residual of one static level regression: changes in ORLEN's formula show up as jumps."""
    fit = stats.ols(y, x, lags=0, names=list(x.columns))
    fitted = fit["coef"]["const"] + x.to_numpy() @ np.array([fit["coef"][c] for c in x.columns])
    resid = y - fitted
    out = resid.groupby(resid.index.year).mean()
    out.index.name = "year"
    return out.rename("mean_residual")


def cee_nowcasts(margin_q: pd.Series, cee: pd.Series, cracks_q: pd.DataFrame, cols: list[str], until: str = "2025Q4") -> pd.DataFrame:
    """Nowcasts of the quarterly CEE indicator, chained from its last published value.

    The betas come from the quarterly averages of the old model margin up to ``until``: three quarters of the new
    indicator are too few to estimate anything. Quarters without a published value are nowcasts still to be checked.
    """
    beta = change_betas(margin_q.loc[:until], cracks_q.loc[:until, cols])
    rows = []
    for t in cracks_q.index[cracks_q.index > cee.index[0]]:
        if t - 1 not in cee.index:
            continue
        change = float(beta @ (cracks_q.loc[t, cols] - cracks_q.loc[t - 1, cols]))
        rows.append({"quarter": t, "last_published": cee.loc[t - 1], "nowcast": cee.loc[t - 1] + change, "actual": cee.get(t, np.nan)})
    return pd.DataFrame(rows).set_index("quarter")
