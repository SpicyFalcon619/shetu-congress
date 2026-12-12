"""Mandatory annual leave: who has scheduled or taken enough leave this year?

Bangladesh Bank's BRPD Circular No. 15 of 25 October 2018 ("Regarding Employee Transfer and
Mandatory Annual Leave", published in Bangla only, read in full on 12 Dec 2026, task E3) tells every
scheduled bank to give employees working in branches 10 days of uninterrupted leave once a year.
Anyone who takes recreation leave that year is not entitled to it that year. During the leave the
branch reviews that person's previous year of work, so someone else does the work and irregularities
can surface. The circular covers branch employees in general, not only sensitive roles, and it does
not say whether the 10 days are calendar or working days; this module counts calendar days. It does
not model the recreation-leave exception. This module only counts. The number of days is a setting.

Pure functions, no database. Nothing here asks why anyone is away.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from typing import Literal

Status = Literal["scheduled", "short", "missing"]


@dataclass(frozen=True)
class Span:
    starts_on: date
    ends_on: date


@dataclass(frozen=True)
class MandatoryStatus:
    status: Status
    days: int  # days of the best leave that fall inside the year; 0 when there is none
    best: Span | None


def days_in_year(span: Span, year: int) -> int:
    """Calendar days of the leave that fall inside the year (both ends included)."""
    start = max(span.starts_on, date(year, 1, 1))
    end = min(span.ends_on, date(year, 12, 31))
    return max(0, (end - start).days + 1)


def mandatory_leave_status(spans: Sequence[Span], year: int, required_days: int) -> MandatoryStatus:
    """scheduled: one leave with at least `required_days` inside the year.
    short: some leave in the year, but none long enough on its own (leaves do not add up,
    because the rule asks for one unbroken block). missing: no leave in the year at all."""
    inside = [(days_in_year(s, year), s) for s in spans]
    inside = [(d, s) for d, s in inside if d > 0]
    if not inside:
        return MandatoryStatus("missing", 0, None)
    days, best = max(inside, key=lambda pair: pair[0])
    return MandatoryStatus("scheduled" if days >= required_days else "short", days, best)
