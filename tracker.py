"""Equipment Loan Overdue Tracker.

Reads loans.csv, finds equipment that is overdue, and writes
overdue_report.csv and tracker.log.

Usage:
    python tracker.py
    python tracker.py --run-date 2026-11-30
"""

import argparse
import csv
import logging
import sys
from datetime import date, datetime

INPUT_FILE = "loans.csv"
REPORT_FILE = "overdue_report.csv"
LOG_FILE = "tracker.log"

REQUIRED_COLUMNS = ["loan_id", "borrower_name", "item_name", "due_date", "returned"]
REPORT_COLUMNS = ["loan_id", "borrower_name", "item_name", "due_date", "days_overdue"]


def days_overdue(due_date, today):
    """Return how many days after the due date it is today (negative = not yet due)."""
    return (today - due_date).days


def parse_date(text):
    """Turn 'YYYY-MM-DD' into a date. Return None if it is not a real date."""
    try:
        return datetime.strptime((text or "").strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def read_loans(path):
    """Read the loan file. Raise FileNotFoundError or ValueError if it is unusable."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("Missing column(s): " + ", ".join(missing))
        return list(reader)


def find_overdue(rows, today):
    """Check each row. Return (overdue_rows, bad_row_count)."""
    overdue = []
    bad_rows = 0
    for row in rows:
        if (row.get("returned") or "").strip().lower() == "yes":
            continue  # returned items are ignored

        due = parse_date(row.get("due_date"))
        if due is None:
            bad_rows += 1
            logging.warning("Bad date for loan %s", row.get("loan_id"))
            continue  # skip this row and carry on with the rest

        late = days_overdue(due, today)
        if late > 0:  # due today (0 days) is not overdue
            overdue.append(
                {
                    "loan_id": row["loan_id"],
                    "borrower_name": row["borrower_name"],
                    "item_name": row["item_name"],
                    "due_date": row["due_date"],
                    "days_overdue": late,
                }
            )
    overdue.sort(key=lambda r: r["days_overdue"], reverse=True)
    return overdue, bad_rows


def write_report(overdue, path):
    """Write the overdue loans to a CSV report."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REPORT_COLUMNS)
        writer.writeheader()
        writer.writerows(overdue)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find overdue equipment loans.")
    parser.add_argument("--input", default=INPUT_FILE, help="loan CSV file")
    parser.add_argument("--output", default=REPORT_FILE, help="report CSV file")
    parser.add_argument("--run-date", help="date to check against (YYYY-MM-DD), default today")
    args = parser.parse_args(argv)

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    if args.run_date:
        today = parse_date(args.run_date)
        if today is None:
            logging.error("Invalid --run-date: %s", args.run_date)
            print("Error: --run-date must be a real date in YYYY-MM-DD format")
            return 1
    else:
        today = date.today()

    try:
        rows = read_loans(args.input)
    except FileNotFoundError:
        logging.error("%s not found", args.input)
        print("Error: " + args.input + " not found")
        return 1
    except ValueError as err:
        logging.error("%s: %s", args.input, err)
        print("Error: " + str(err))
        return 1

    overdue, bad_rows = find_overdue(rows, today)
    write_report(overdue, args.output)

    summary = "Read %d rows, %d overdue, %d bad row(s)" % (len(rows), len(overdue), bad_rows)
    logging.info(summary)
    print(summary)
    print("Report written to " + args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
