"""Mandatory annual leave: who has scheduled or taken enough leave this year?

Banks in Bangladesh are covered by Bangladesh Bank's BRPD Circular No. 15 of 25 October 2018,
"Regarding Employee Transfer and Mandatory Annual Leave" (the title is confirmed on bb.org.bd; the
circular is published in Bangla only). The idea is that someone else does the work during the leave
so irregularities can surface. News reports say 10 days, but the exact number of days, which staff
it covers and whether the days must be one block are NOT yet confirmed from the circular's text
(project task E3), so do not quote them. This module only counts. The number of days is a setting,
not a fixed fact.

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
