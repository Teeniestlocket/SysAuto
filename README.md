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


loans.csv needs these five columns, with dates written as YYYY/MM/DD, DD/MM/YYYY or YYYY-MM-DD, DD-MM-YYYY:

loan_id,borrower_name,item_name,due_date,returned
1,Sam Patel,Laptop,2026-11-27,no
<img width="477" height="28" alt="image" src="https://github.com/user-attachments/assets/7b4d8e78-bc49-4603-9ecf-8648b5ef1d9d" />


returned is yes once the item is back. Anything else counts as not returned.


***Run it***

```python tracker.py ```
(or path\tracker.py depending on placement of files)

The script checks against today's date. For a repeatable demo, open tracker.py and change this line near the top:

```CHECK_DATE = date(2026, 11, 30)```
<img width="231" height="30" alt="image" src="https://github.com/user-attachments/assets/a6017be9-1576-447f-972a-f74effbe5554" />


***Expected output***

With the sample loans.csv and CHECK_DATE = date(2026, 11, 30), the screen shows:

```Read 4 rows, 1 overdue, 1 bad row(s)```
<img width="399" height="28" alt="image" src="https://github.com/user-attachments/assets/19500540-1f81-4197-ab2d-da7ecca585d6" />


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
Error: loans.csv is missing column(s):	| The CSV header is missing one of the five column names, or has a spelling mistake
No module named pytest | Run pip install pytestQ

# Setting up pytest
To setup pytest, start off by doing ```pip install pytest``` in your virtual environment, IDE or onto your device

Once thats done, you can then run the test file by typing ```pytest test_tracker.py``` into your terminal

That then runs the test_tracker.py file, which should output all 5 tests as successful
<img width="1498" height="184" alt="image" src="https://github.com/user-attachments/assets/75d5a5e7-5419-435f-be02-e9046febc3b0" />

