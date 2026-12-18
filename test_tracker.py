"""pytest tests for tracker.py. Run with: pytest"""
 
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
 
 
def test_day_first_date_is_accepted():
    """Valid: 27/11/2026 (as saved by UK Excel) is read as 27 November."""
    overdue, bad_rows = find_overdue([make_row(due="27/11/2026")], TODAY)
    assert bad_rows == 0
    assert overdue[0]["days_overdue"] == 3
 
 
def test_day_first_dash_date_is_accepted():
    """Valid: 27-11-2026 is read as 27 November."""
    overdue, bad_rows = find_overdue([make_row(due="27-11-2026")], TODAY)
    assert bad_rows == 0
    assert overdue[0]["days_overdue"] == 3
 
 
def test_year_first_slash_date_is_accepted():
    """Valid: 2026/11/27 is read as 27 November."""
    overdue, bad_rows = find_overdue([make_row(due="2026/11/27")], TODAY)
    assert bad_rows == 0
    assert overdue[0]["days_overdue"] == 3
 
 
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
 
 
def test_incomplete_row_is_skipped_and_run_continues():
    """Invalid: a row with missing columns is skipped instead of crashing."""
    short_row = {"loan_id": "5", "borrower_name": "Sam Patel", "item_name": "Laptop",
                 "due_date": None, "returned": None}  # what csv gives for a short line
    overdue, bad_rows = find_overdue([short_row, make_row(loan_id="1")], TODAY)
    assert bad_rows == 1
    assert [r["loan_id"] for r in overdue] == ["1"]
 
 
def test_blank_key_field_is_skipped_and_run_continues():
    """Invalid: a blank borrower name is skipped like any other incomplete row."""
    blank_name = make_row(loan_id="6")
    blank_name["borrower_name"] = ""
    overdue, bad_rows = find_overdue([blank_name, make_row(loan_id="1")], TODAY)
    assert bad_rows == 1
    assert [r["loan_id"] for r in overdue] == ["1"]
 
 
def test_missing_column_stops_with_clear_message(tmp_path, monkeypatch, capsys):
    """Invalid: a file with no due_date column stops the run and writes no report."""
    monkeypatch.chdir(tmp_path)
    (tmp_path / "loans.csv").write_text(
        "loan_id,borrower_name,item_name,returned\n1,Sam Patel,Laptop,no\n"
    )
    main("loans.csv")
    assert "due_date" in capsys.readouterr().out
    assert not (tmp_path / "overdue_report.csv").exists()
 
 
def test_missing_file_writes_no_report(tmp_path, monkeypatch):
    """Invalid: a missing file stops the run and no report is created."""
    monkeypatch.chdir(tmp_path)  # keeps tracker.log and the report out of the project
    main("nope.csv")
    assert not (tmp_path / "overdue_report.csv").exists()
 
