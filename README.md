# SysAuto
Repository containing project for my end of module assessment, information below.

Equipment Loan Overdue Tracker

A small Python script for a college IT service desk. It reads a list of borrowed equipment, finds the items that are overdue and writes a report of who to chase. 

| File | Purpose |
| --- | --- |
tracker.py | The script.
loans.csv | Sample loan report, used by tracker.py to find and report the overdue items
test_tracker.py | pytest tests
overdue_report.csv | Report of overdue equipment, created by tracker.py when finished running
tracker.log | Log file created by tracker.py showing the steps its taken and results found
