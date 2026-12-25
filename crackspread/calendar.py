"""Which contract month each "contract 1" series refers to.

NYMEX WTI stops trading three business days before the 25th calendar day of the month before delivery (four if the
25th is not a business day); RBOB and heating oil/ULSD trade until the last business day of that month. Between the
two dates contract 1 of crude already refers to the next delivery month while the products do not, so a crack spread
built from the three contract-1 series mixes delivery months. Those days are flagged and signals are not updated on
them. US federal holidays plus Good Friday approximate the exchange calendar; the months in which NYMEX closed on
one more day before the 25th are listed in ``EARLY_EXPIRY``.
"""

from __future__ import annotations

import pandas as pd
from pandas.tseries.holiday import AbstractHolidayCalendar, GoodFriday, USFederalHolidayCalendar
from pandas.tseries.offsets import CustomBusinessDay


class ExchangeCalendar(AbstractHolidayCalendar):
    rules = [r for r in USFederalHolidayCalendar.rules if r.name not in ("Columbus Day", "Veterans Day")] + [GoodFriday]


BDAY = CustomBusinessDay(calendar=ExchangeCalendar())
# In these months NYMEX also closed on the Friday after Thanksgiving or on 24 December, so WTI expired one session before
# the rule. The prices show it: contract 1 had changed the day before the rule's roll day
EARLY_EXPIRY = {(1990, 12), (1992, 12), (1994, 11), (1995, 11), (2000, 11), (2001, 12), (2006, 11), (2007, 11), (2007, 12), (2011, 11), (2012, 11)}

RBOB_FIRST_ROLL = pd.Timestamp("2006-01-01")  # RBOB began to trade in October 2005 with the January 2006 contract


def wti_last_trade(year: int, month: int) -> pd.Timestamp:
    """Last trading day of the WTI contract that delivers in the month after ``month`` of ``year``."""
    day25 = pd.Timestamp(year, month, 25)
    days = 3 if BDAY.is_on_offset(day25) else 4
    return day25 - (days + ((year, month) in EARLY_EXPIRY)) * BDAY


def roll_days(sessions: pd.DatetimeIndex) -> dict:
    """First session of each new contract 1, by leg: after the WTI expiry, and the first of a month for the products."""
    s = pd.DatetimeIndex(sessions)
    expiries = [wti_last_trade(y, m) for y in range(s[0].year, s[-1].year + 1) for m in range(1, 13)]
    after = s.searchsorted([e for e in expiries if s[0] <= e < s[-1]], side="right")
    products = s[1:][s[1:].month != s[:-1].month]
    return {"cl": s[after].unique(), "rb": products[products >= RBOB_FIRST_ROLL], "ho": products}


def mismatch(index: pd.DatetimeIndex) -> pd.Series:
    """True on days after the WTI expiry and up to the end of that month (crude and products in different months)."""
    idx = pd.DatetimeIndex(index)
    ltd = {}
    flags = []
    for d in idx:
        key = (d.year, d.month)
        if key not in ltd:
            ltd[key] = wti_last_trade(*key)
        flags.append(d > ltd[key])
    return pd.Series(flags, index=idx)
