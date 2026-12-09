# SysAuto
Repository containing project for my end of module assessment, information below.

***Equipment Loan Overdue Tracker***

A small Python script for a college IT service desk. It reads a list of borrowed equipment, finds the items that are overdue and writes a report of who to chase. 

| File | Purpose |
| --- | --- |
tracker.py | The script.
loans.csv | Sample loan report, used by tracker.py to find and report the overdue items
test_tracker.py | pytest tests
overdue_report.csv | Report of overdue equipment, created by tracker.py when finished running
tracker.log | Log file created by tracker.py showing the steps its taken and results found

***Input Format***


loans.csv needs these five columns, with dates written as YYYY-MM-DD:

loan_id,borrower_name,item_name,due_date,returned
1,Sam Patel,Laptop,2026-11-27,no

returned is yes once the item is back. Anything else counts as not returned.


***Run it***

```python tracker.py ```
(or path\tracker.py depending on placement of files)

The script checks against today's date. For a repeatable demo, open tracker.py and change this line near the top:

```CHECK_DATE = date(2026, 11, 30)```

***Expected output***

With the sample loans.csv and CHECK_DATE = date(2026, 11, 30), the screen shows:

```Read 4 rows, 1 overdue, 1 bad row(s)```

overdue_report.csv contains one row (loan 1, 3 days overdue) and tracker.log records the bad date for loan 4 plus the summary line.

***Rules***

Returned items are ignored.
A due date before the check date means overdue. Due today is not overdue.
A row with an unreadable date is skipped and logged, and the run continues.
A missing loans.csv stops the run with a clear message and no report.

***Run the tests***

```pytest```

***Troubleshooting***

| Problem | Fixes |
| --- | --- |
Error: loans.csv not found | Run the script from the folder that contains loans.csv
A loan is missing from the report	| It may be marked yes in returned, not yet due, or have a bad date (see tracker.log)
The days overdue look wrong	| Check CHECK_DATE in tracker.py is None (today) or the date you intended
KeyError when running	| The CSV header is missing one of the five column names, or has a spelling mistake
No module named pytest | Run pip install pytestQ
