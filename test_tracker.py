"""pytest tests for tracker.py. Run with: pytest"""
# Used ChatGPT to create all but the first test.

from datetime import date

from tracker import days_overdue, find_overdue, main

TODAY = date(2026, 11, 30)  # fixed date so results are repeatable


def make_row(loan_id="1", due="2026-11-27", returned="no"):
    return {
        "loan_id": loan_id,
        "borrower_name": "Sam Patel",
        "item_name": "Laptop",
        "due_date": due,
        "returned": returned,
    }


def test_late_item_is_reported_with_correct_days():
    """Valid: due 27 Nov, checked 30 Nov, so 3 days late."""
    assert days_overdue(date(2026, 11, 27), TODAY) == 3
    overdue, bad_rows = find_overdue([make_row()], TODAY)
    assert len(overdue) == 1
    assert overdue[0]["days_overdue"] == 3
    assert bad_rows == 0


def test_returned_item_is_not_reported():
    """Valid: a returned item is ignored."""
    overdue, bad_rows = find_overdue([make_row(returned="yes")], TODAY)
    assert overdue == []


def test_item_due_today_is_not_reported():
    """Edge: due on the check date means 0 days late, so not overdue."""
    overdue, bad_rows = find_overdue([make_row(due="2026-11-30")], TODAY)
    assert overdue == []


def test_bad_date_is_skipped_and_run_continues():
    """Invalid: the bad row is skipped, the other row is still checked."""
    rows = [make_row(loan_id="4", due="31/13/2026"), make_row(loan_id="1")]
    overdue, bad_rows = find_overdue(rows, TODAY)
    assert bad_rows == 1
    assert [r["loan_id"] for r in overdue] == ["1"]


def test_missing_file_writes_no_report(tmp_path, monkeypatch):
    """Invalid: a missing file stops the run and no report is created."""
    monkeypatch.chdir(tmp_path)  # keeps tracker.log and the report out of the project
    main("nope.csv")
    assert not (tmp_path / "overdue_report.csv").exists()
