"""Nowcasting ORLEN's refining margin from public US product prices.

ORLEN published a monthly model refining margin from 2008 to 2025. In 2026 it replaced it with a quarterly "CEE
refining margin indicator" that includes the crude differential and freight, so between publications investors have
no official number. This package estimates the next published value on the last day of the period from free daily
EIA spot prices (via FRED): the last published value plus the change in monthly-average US gasoline and diesel
cracks and Brent, with betas from an expanding regression of past margin changes on past crack changes.

European product prices (ARA diesel, Eurobob) are not free; US Gulf Coast or New York Harbor cracks stand in for
them, because the Atlantic basin trades the same barrels and changes move together even when levels differ.

Modules: ``sources`` (ORLEN workbook, FRED, Yahoo), ``model`` (cracks, nowcast, accuracy, CEE check),
``equity`` (ORLEN's shares and the margin surprise), ``report`` (tables, figure, summary).
"""

from .equity import equity_tests, split_month
from .model import PERIODS, SPECS, average_cracks, cee_nowcasts, change_betas, evaluate, level_residuals, nowcast, to_quarters
from .report import run
from .sources import (
    EQUITY_DIR,
    FRED_DIR,
    FRED_FILES,
    ORLEN_DIR,
    ORLEN_URL,
    YAHOO,
    download_equity,
    download_prices,
    download_workbook,
    extract_workbook,
    load_equity,
    load_orlen,
    load_prices,
)

__all__ = [
    "EQUITY_DIR",
    "FRED_DIR",
    "FRED_FILES",
    "ORLEN_DIR",
    "ORLEN_URL",
    "PERIODS",
    "SPECS",
    "YAHOO",
    "average_cracks",
    "cee_nowcasts",
    "change_betas",
    "download_equity",
    "download_prices",
    "download_workbook",
    "equity_tests",
    "evaluate",
    "extract_workbook",
    "level_residuals",
    "load_equity",
    "load_orlen",
    "load_prices",
    "nowcast",
    "run",
    "split_month",
    "to_quarters",
]
