"""Mandatory annual leave: the pure counting rules and the report endpoint."""

from datetime import date

from fastapi.testclient import TestClient

from shetu_api.domain.compliance import Span, days_in_year, mandatory_leave_status
from tests.conftest import as_


def span(a: str, b: str) -> Span:
    return Span(date.fromisoformat(a), date.fromisoformat(b))


def test_days_in_year_counts_both_ends_and_clips_to_the_year() -> None:
    assert days_in_year(span("2026-03-02", "2026-03-11"), 2026) == 10
    assert days_in_year(span("2026-12-25", "2027-01-10"), 2026) == 7  # 25 to 31 December
    assert days_in_year(span("2026-12-25", "2027-01-10"), 2027) == 10  # 1 to 10 January
    assert days_in_year(span("2025-01-01", "2025-02-01"), 2026) == 0


def test_enough_days_in_one_block_is_scheduled() -> None:
    result = mandatory_leave_status([span("2026-03-02", "2026-03-11")], 2026, 10)
    assert (result.status, result.days) == ("scheduled", 10)
    assert result.best == span("2026-03-02", "2026-03-11")


def test_one_day_short_is_short() -> None:
    result = mandatory_leave_status([span("2026-03-02", "2026-03-10")], 2026, 10)
    assert (result.status, result.days) == ("short", 9)


def test_two_short_leaves_do_not_add_up() -> None:
    # The rule asks for one unbroken block, so 6 days plus 6 days is not enough.
    spans = [span("2026-02-02", "2026-02-07"), span("2026-06-01", "2026-06-06")]
    assert mandatory_leave_status(spans, 2026, 10).status == "short"


def test_no_leave_in_the_year_is_missing() -> None:
    assert mandatory_leave_status([], 2026, 10).status == "missing"
    assert mandatory_leave_status([span("2027-01-04", "2027-01-20")], 2026, 10).status == "missing"


def test_a_leave_across_new_year_counts_only_its_days_in_each_year() -> None:
    spans = [span("2026-12-25", "2027-01-10")]
    assert mandatory_leave_status(spans, 2026, 10).status == "short"
    assert mandatory_leave_status(spans, 2027, 10).status == "scheduled"


def test_report_is_for_managers_and_hr_only(client: TestClient) -> None:
    url = "/api/v1/compliance/mandatory-leave"
    assert client.get(url, headers=as_("nusrat")).status_code == 403
    assert client.get(url, headers=as_("karim")).status_code == 403
    assert client.get(url, headers=as_("rafiq")).status_code == 200
    assert client.get(url, headers=as_("farzana")).status_code == 200


def test_report_covers_everyone_in_the_team_and_is_consistent(client: TestClient) -> None:
    year = date.today().year
    report = client.get(
        f"/api/v1/compliance/mandatory-leave?year={year}", headers=as_("farzana")
    ).json()
    rows = report["rows"]
    assert report["year"] == year and report["required_days"] == 10
    assert report["scheduled"] + report["short"] + report["missing"] == len(rows) > 5
    ids = {r["person"]["id"] for r in rows}
    assert {"nusrat", "karim"} <= ids  # employees and cover colleagues alike
    assert "rafiq" not in ids and "farzana" not in ids  # the manager and HR are not in the list
    for r in rows:
        if r["status"] == "scheduled":
            assert r["leave_id"] and r["days"] >= 10
        if r["status"] == "missing":
            assert r["leave_id"] is None and r["days"] == 0 and r["plan"] == "none"
