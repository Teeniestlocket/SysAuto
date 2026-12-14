# Equipment Loan Overdue Tracker.

# Reads loans.csv, finds overdue items, and writes overdue_report.csv
# and tracker.log.

# Run with:  python tracker.py


import csv
import logging
from datetime import date, datetime

INPUT_FILE = "loans.csv"
REPORT_FILE = "overdue_report.csv"
LOG_FILE = "tracker.log"
DATE_FORMATS = ["%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%d-%m-%Y"]#changes format of date accepted from loans.csv to either YYYY-MM-DD or DD/MM/YYYY

# Leave as None to use today's date.
# For a repeatable demo, change it to date(2026, 11, 30).
CHECK_DATE = None


def days_overdue(due_date, today):
    #How many days after the due date it is today.
    return (today - due_date).days

def parse_date(text):#turn text into a date object, returns None if the text is not a valid date in any of the formats specified in DATE_FORMATS
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), date_format).date()
        except ValueError:
            pass  # not this format, try the next one
    return None

def find_overdue(rows, today):
    #Check each row. Return the overdue items and the number of bad rows.
    overdue = [] #empty list 
    bad_rows = 0

    for row in rows:
        if row["returned"].strip().lower() == "yes": #lowercase and strips spaces for easier comparison, returns yes or no values based on returned key
            continue  # returned items are ignored

        due = parse_date(row["due_date"]) #checks due date column for date in valid format
        if due is None:
                bad_rows += 1
                logging.warning("Bad date for loan %s", row["loan_id"])
                continue

        late = days_overdue(due, today)
        if late > 0:  # due today is 0 days late, so not overdue, if overdue, append to the list of overdue items with relevant information
            overdue.append(
                {
                    "loan_id": row["loan_id"],
                    "borrower_name": row["borrower_name"],
                    "item_name": row["item_name"],
                    "due_date": row["due_date"],
                    "days_overdue": late,
                }   
            )

    return overdue, bad_rows


def main(path=INPUT_FILE):
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s", # configures the logging format to include timestamp, log type, message and filename
    )
    today = CHECK_DATE or date.today() # uses today unless date is set in CHECK_DATE variable

    try:
        with open(path, newline="") as f:
            rows = list(csv.DictReader(f)) # opens the csv and reads the data in list format
    except FileNotFoundError:
        logging.error("%s not found", path)
        print("Error: " + path + " not found") # no file found
        return

    overdue, bad_rows = find_overdue(rows, today) # recieves results to put in report file

    with open(REPORT_FILE, "w", newline="") as f:# creates report file
        columns = ["loan_id", "borrower_name", "item_name", "due_date", "days_overdue"] # creates a list containing the column headings for the report.
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(overdue) #writes column headings and overdue items to the report file

    summary = "Read %d rows, %d overdue, %d bad row(s)" % (len(rows), len(overdue), bad_rows) # counts the number of rows read, overdue items and bad rows and formats them into a string and creates a summary message
    logging.info(summary)
    print(summary) #logs the summary message to the log file and prints it to the console


if __name__ == "__main__":
    main() #runs script 
