"""Data sources: ORLEN's macro-data workbook, EIA spot prices from FRED, and ORLEN share prices from Yahoo Finance."""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

from ..data import GAL_PER_BBL

ORLEN_DIR = Path("data") / "orlen"
FRED_DIR = Path("data") / "fred"
EQUITY_DIR = Path("data") / "equity"

# ORLEN's full macro-data workbook; a new file is published every quarter under a new path.
ORLEN_URL = "https://www.orlen.pl/content/dam/internet/orlen/pl/pl/relacje-inwestorskie/prezentacje/dane-makro/2026/3q26/Raport-pelny-dane-makro-3Q26.xlsx"

FRED_FILES = {
    # name: (file, FRED series, description)
    "brent": ("brent.csv", "DCOILBRENTEU", "Brent spot FOB ($/bbl)"),
    "gasoline_nyh": ("gasoline_nyh.csv", "DGASNYH", "Conventional gasoline, New York Harbor ($/gal)"),
    "ulsd_nyh": ("ulsd_nyh.csv", "DDFUELNYH", "Ultra-low-sulfur diesel, New York Harbor ($/gal)"),
    "gasoline_usgc": ("gasoline_usgc.csv", "DGASUSGULF", "Conventional gasoline, US Gulf Coast ($/gal)"),
    "ulsd_usgc": ("ulsd_usgc.csv", "DDFUELUSGULF", "Ultra-low-sulfur diesel, US Gulf Coast ($/gal)"),
}

# Yahoo Finance symbols: ORLEN, iShares MSCI Poland (USD) and the dollar in zloty, to price the market in PLN.
YAHOO = {"orlen": "PKN.WA", "msci_poland_usd": "EPOL", "usdpln": "PLN=X"}

# Rows of the workbook that are kept, by their Polish label.
ROWS = {
    "Modelowa marża rafineryjna": "refining_margin",
    "Modelowa marża downstream": "downstream_margin",
    "Dyferencjał": "differential",
    "Dyferencjał Brent/URAL": "differential",
    "Cena ropy Brent": "brent_orlen",
}
CEE_LABEL = "Wskaźnik Marży Rafineryjnej CEE"
HEADER = re.compile(r"Dane makro - średnia:\s*(\d{4})")


# --------------------------------------------------------------------------------------------- ORLEN


def extract_workbook(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Monthly model margins and the quarterly CEE indicator from ORLEN's macro-data workbook (needs openpyxl).

    Each year is a block headed ``Dane makro - średnia: YYYY`` followed by months (``Styczeń`` ...) or quarters
    (``1Q`` ...) in columns.
    """
    import openpyxl

    sheet = openpyxl.load_workbook(path, data_only=True).active
    monthly, quarterly = [], []
    year, kind = None, None
    for row in sheet.iter_rows(values_only=True):
        if row[0] is None:
            continue
        label = str(row[0]).strip()
        header = HEADER.match(label)
        if header:
            year, kind = int(header.group(1)), {"Styczeń": "M", "1Q": "Q"}.get(row[1] if len(row) > 1 else None)
            continue
        key = "cee_refining_index" if label.startswith(CEE_LABEL) else ROWS.get(label)
        if key is None or year is None or kind is None:
            continue
        for i in range(12 if kind == "M" else 4):
            value = row[1 + i] if 1 + i < len(row) else None
            if isinstance(value, (int, float)):
                period = f"{year}-{i + 1:02d}" if kind == "M" else f"{year}Q{i + 1}"
                (monthly if kind == "M" else quarterly).append((period, key, float(value)))
    m = pd.DataFrame(monthly, columns=["month", "series", "value"]).drop_duplicates(["month", "series"])
    q = pd.DataFrame(quarterly, columns=["quarter", "series", "value"]).drop_duplicates(["quarter", "series"])
    return m.pivot(index="month", columns="series", values="value"), q.pivot(index="quarter", columns="series", values="value")


def download_workbook(directory: Path = ORLEN_DIR, url: str = ORLEN_URL) -> None:
    """Download ORLEN's workbook and rewrite the two CSV files the model reads (needs openpyxl)."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=60) as fh:
        content = fh.read()
    if not content.startswith(b"PK"):  # an .xlsx is a zip file; anything else is an error page
        raise RuntimeError(f"ORLEN's server did not return a workbook for {url}: {content[:120]!r}")
    xlsx = directory / Path(urllib.parse.urlparse(url).path).name
    xlsx.write_bytes(content)
    try:
        monthly, quarterly = extract_workbook(xlsx)
    finally:
        xlsx.unlink()
    monthly.to_csv(directory / "model_margins_monthly.csv")
    quarterly[["cee_refining_index"]].dropna().to_csv(directory / "cee_refining_index_quarterly.csv")


def load_orlen(directory: Path = ORLEN_DIR) -> tuple[pd.DataFrame, pd.Series]:
    """Monthly model margins (2008-2025) and the quarterly CEE refining indicator (2026 on), USD/bbl."""
    m = pd.read_csv(Path(directory) / "model_margins_monthly.csv", index_col="month")
    m.index = pd.PeriodIndex(m.index, freq="M")
    q = pd.read_csv(Path(directory) / "cee_refining_index_quarterly.csv", index_col="quarter")["cee_refining_index"].dropna()
    q.index = pd.PeriodIndex(q.index, freq="Q")
    return m.sort_index(), q.sort_index()


# --------------------------------------------------------------------------------------------- FRED


def download_prices(directory: Path = FRED_DIR, start: str = "2007-01-01") -> None:
    """Refresh the FRED snapshots (EIA spot prices, public domain)."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for fname, series, _ in FRED_FILES.values():
        raw = pd.read_csv(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}", na_values=".")
        raw = raw.rename(columns={"observation_date": "date", series: "value"}).dropna()
        raw[raw["date"] >= start].to_csv(directory / fname, index=False)


def load_prices(directory: Path = FRED_DIR) -> pd.DataFrame:
    """Daily spot prices in USD/bbl."""
    cols = {}
    for name, (fname, _, _) in FRED_FILES.items():
        s = pd.read_csv(Path(directory) / fname, parse_dates=["date"]).set_index("date")["value"].astype(float).sort_index()
        cols[name] = s if name == "brent" else s * GAL_PER_BBL
    return pd.DataFrame(cols)


# --------------------------------------------------------------------------------------------- Yahoo


def download_equity(directory: Path = EQUITY_DIR) -> None:
    """Daily adjusted closes from Yahoo Finance. Not redistributed: run this locally (the folder is git-ignored)."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for name, symbol in YAHOO.items():
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?period1=946684800&period2=4102444800&interval=1d&events=div%2Csplit"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as fh:
            r = json.load(fh)["chart"]["result"][0]
        s = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], index=pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype=float)
        s.dropna().groupby(level=0).last().rename_axis("date").rename("value").to_csv(directory / f"{name}.csv")


def load_equity(directory: Path = EQUITY_DIR, freq: str = "M") -> pd.DataFrame | None:
    """Log returns (monthly ``M`` or daily ``D``) of ORLEN, of MSCI Poland in PLN, and ORLEN's excess return.

    Returns None if the prices have not been downloaded.
    """
    directory = Path(directory)
    if not all((directory / f"{n}.csv").exists() for n in YAHOO):
        return None
    s = {n: pd.read_csv(directory / f"{n}.csv", parse_dates=["date"]).set_index("date")["value"] for n in YAHOO}
    market = (s["msci_poland_usd"] * s["usdpln"].reindex(s["msci_poland_usd"].index, method="ffill")).dropna()
    px = pd.DataFrame({"orlen": s["orlen"], "market": market}).dropna()
    if freq == "M":
        px = px.resample("ME").last()
        px.index = px.index.to_period("M")
    ret = np.log(px).diff().dropna()
    ret["excess"] = ret["orlen"] - ret["market"]
    return ret
