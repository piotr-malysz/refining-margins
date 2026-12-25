"""Unadjusted futures and spot prices from the EIA (in the repository) and roll-adjusted returns (downloaded, pinned).

Crack spreads need the actual price of each contract, so their levels come from the EIA's daily series of the
nearest NYMEX contract ("contract 1"), which the EIA published until 5 April 2024. Profit and loss of a position
needs returns that do not jump when the front contract rolls, so it comes from roll-adjusted generic futures. That
file has no return for WTI, RBOB and heating oil on the day after a contract expires; ``fill_missing`` computes it
from the EIA's contracts 1 and 2.
"""

from __future__ import annotations

import hashlib
import shutil
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

from .calendar import BDAY, roll_days

GAL_PER_BBL = 42.0
EIA_DIR = Path("data") / "eia"
EIA_FILES = {
    # name: (file, EIA series, description, sha256)
    "cl": ("cl1.csv", "RCLC1", "NYMEX WTI crude oil futures, contract 1 ($/bbl)", "c59916f4146e0f0a27fc72b6af37112728f90b7db0b558413621227f02646f18"),
    "ho": ("ho1.csv", "EER_EPD2F_PE1_Y35NY_DPG", "NYMEX NY Harbor heating oil / ULSD futures, contract 1 ($/gal)", "1c92492d875fcbc1d54d405a7cabc54816097e5ad7d99135dd8fe705a5a84c23"),
    "rb": ("rb1.csv", "EER_EPMRR_PE1_Y35NY_DPG", "NYMEX NY Harbor RBOB gasoline futures, contract 1 ($/gal)", "3c416a3addcd2df3120597b81b01cc5f62c8a8b080ac8ad247f967220fbdcb61"),
    "wti_spot": ("wti_spot.csv", "RWTC", "WTI Cushing spot ($/bbl)", "da3dd3a62e2852bc98ca2c4330dddffd162ee282a7b8bd5c26f60533799c141b"),
    "brent_spot": ("brent_spot.csv", "RBRTE", "Brent spot FOB ($/bbl)", "1b4a4bbe521ee589ce1f520f12c2a83d4de16af9b61520ddff54e860307c38c1"),
}
EIA_NEXT = {
    "cl": ("cl2.csv", "RCLC2", "NYMEX WTI crude oil futures, contract 2 ($/bbl)", "85ecb6e329f27a3ec5581307a1dc8afea00ac59f4f82501bbd3e8cfc86d1ce80"),
    "ho": ("ho2.csv", "EER_EPD2F_PE2_Y35NY_DPG", "NYMEX NY Harbor heating oil / ULSD futures, contract 2 ($/gal)", "4c370a33dc71cc96eb1d274a035831487e4deaa83f897c4becd2a4f8659d1792"),
    "rb": ("rb2.csv", "EER_EPMRR_PE2_Y35NY_DPG", "NYMEX NY Harbor RBOB gasoline futures, contract 2 ($/gal)", "02646d6ab4c0b77bb28afe2cb232b667f3c9674953f6389a5670cb8cdf11fe31"),
}

PRICE_COMMIT = "6d886c6aa755ab28354ff99d95e2ed6f3ba872b6"
PRICE_URL = f"https://raw.githubusercontent.com/ArturSepp/TrendFollowingSystems/{PRICE_COMMIT}/src/trendfollowing/resources/futures/tf_system_data_prices.csv"
PRICE_SHA256 = "454c0292dea4d817526042ff10db9e7b35b6c5c1ebb210f97ca97a449a739ace"
PRICE_PATH = Path("data") / "tf_system_data_prices.csv"
GENERIC = {"cl": "CL1 Comdty", "rb": "XB1 Comdty", "ho": "HO1 Comdty"}
BLANK = 1e-3  # on a roll day a smaller return than this is the previous price repeated, up to the file's rounding


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def load_levels(directory: Path = EIA_DIR, check: bool = True, files: dict = EIA_FILES) -> pd.DataFrame:
    """Daily prices; products converted to $/bbl. ``files=EIA_NEXT`` gives contract 2 of the three futures."""
    cols = {}
    for name, (fname, _, _, digest) in files.items():
        path = Path(directory) / fname
        if check and sha256(path) != digest:
            raise ValueError(f"{path} does not match its recorded checksum")
        s = pd.read_csv(path, parse_dates=["date"]).set_index("date")["value"].astype(float).sort_index()
        cols[name] = s * GAL_PER_BBL if name in ("ho", "rb") else s
    return pd.DataFrame(cols)


def download_returns(path: Path = PRICE_PATH) -> Path:
    path = Path(path)
    if path.exists() and sha256(path) == PRICE_SHA256:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".part")
    with urllib.request.urlopen(PRICE_URL, timeout=120) as response, open(tmp, "wb") as fh:
        shutil.copyfileobj(response, fh)
    if sha256(tmp) != PRICE_SHA256:
        tmp.unlink()
        raise ValueError("checksum mismatch for the futures price file")
    tmp.replace(path)
    return path


def load_returns(path: Path = PRICE_PATH) -> pd.DataFrame:
    """Daily simple returns of the roll-adjusted generic futures as the file has them; ``fill_missing`` completes them."""
    prices = pd.read_csv(path, index_col=0, parse_dates=True).sort_index()
    prices = prices[list(GENERIC.values())].astype(float)
    prices.columns = list(GENERIC)
    prices = prices.where(prices > 0)
    r = prices / prices.shift(1) - 1.0
    return r.where(prices.notna() & prices.shift(1).notna())


def sessions(levels: pd.DataFrame, returns: pd.DataFrame) -> pd.DatetimeIndex:
    """Days on which the futures traded: the EIA has a settlement of any leg or, where its series all have a gap, the
    futures file moves on a business day. A US holiday on which only Brent or the spot market has a price is none."""
    quoted = levels.index[levels[list(GENERIC)].notna().any(axis=1)]
    moved = returns.index[(returns.fillna(0.0) != 0.0).any(axis=1)].difference(quoted)
    return quoted.union([d for d in moved if quoted[0] < d < quoted[-1] and BDAY.is_on_offset(d)])


def fill_missing(returns: pd.DataFrame, levels: pd.DataFrame, following: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Returns with the days filled on which the file repeats the previous price although the contract moved.

    On the first session of a new contract 1 the file shows no return, so the move of that day is lost. The EIA's
    settlements give it: contract 1 today over contract 2 the session before, which are the same contract. Where the
    EIA lacks one of the two prices the return becomes missing and the P&L leaves the day out. In its first years the
    file also repeats prices for some days after a roll; there it is contract 1 over contract 1. ``levels`` and
    ``following`` hold contracts 1 and 2. The second table counts the days.
    """
    out, counts = returns.copy(), []
    days = sessions(levels, returns)
    rolls = roll_days(days)
    for leg in GENERIC:
        now, before, other = levels[leg].reindex(days), levels[leg].reindex(days).shift(1), following[leg].reindex(days).shift(1)
        own = returns[leg].reindex(days)
        at_roll = own.index.isin(rolls[leg])
        blank = at_roll & (own.abs() < BLANK)
        # a negative price (WTI on 20 April 2020) gives no return: the file books both days on the 21st
        stale = ~at_roll & (own == 0.0) & (now > 0) & (before > 0) & (now != before)
        fill = (now / other - 1.0).where(blank, now / before - 1.0)
        out.loc[days[blank | stale], leg] = fill[blank | stale]
        start = own.first_valid_index()
        counts.append(
            {
                "leg": leg,
                "from": start.strftime("%Y-%m-%d"),
                "roll_days": int((at_roll & (days >= start)).sum()),
                "without_return": int(blank.sum()),
                "filled": int(fill[blank].notna().sum()),
                "left_out": int(fill[blank].isna().sum()),
                "other_days_filled": int(stale.sum()),
            }
        )
    return out, pd.DataFrame(counts)


def monthly(levels: pd.DataFrame) -> pd.DataFrame:
    """Monthly averages of daily prices (the convention of the oil price forecasting literature)."""
    m = levels.resample("ME").mean()
    return m.where(m > 0)


def log(x):
    return np.log(x.where(x > 0))
