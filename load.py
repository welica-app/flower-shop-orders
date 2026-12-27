"""The load. It puts the orders of one month into the table. In part 2 you change two functions here."""
import csv
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
MONTHS = {  # the first and the last day of each month
    "march": (date(2026, 3, 1), date(2026, 3, 31)),
    "april": (date(2026, 4, 1), date(2026, 4, 30)),
}


# ---- Part 2: you work in the two functions below ----

def read_day(text, shop, till):
    """Turn the date of an order from a shop into a day."""
    # %d is the day, %m is the month and %Y is the year with four digits
    return datetime.strptime(text, "%d/%m/%Y").date()


def belongs(day, first, last):
    """Say if a day may enter the table. True means yes, False means no."""
    return True


# ---- The rest can stay as it is ----

def read_file(month, name):
    with open(HERE / month / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def load_month(month, db):
    """Read both files of a month. Each row goes into the table orders or into the table stopped."""
    first, last = MONTHS[month]
    for row in read_file(month, "tills.csv"):
        try:
            day = read_day(row["date"], row["shop"], row["till"])
        except ValueError:  # Python cannot read this text as a date
            stop(db, row["order_id"], row["shop"], row["till"], row["date"], "cannot read the date")
            continue
        if day is None:
            raise SystemExit(f"read_day gave no day for the till {row['till']}. Is there a return for every case?")
        enter(db, row["order_id"], row["shop"], row["till"], row["date"], day, first, last)
    for row in read_file(month, "website.csv"):  # the website always writes year, month, day
        day = date.fromisoformat(row["date"])
        enter(db, row["order_id"], "website", "", row["date"], day, first, last)
    db.commit()


def enter(db, order_id, shop, till, text, day, first, last):
    if belongs(day, first, last):
        db.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", (order_id, shop, till, day.isoformat()))
    else:
        stop(db, order_id, shop, till, text, "refused by the guard")


def stop(db, order_id, shop, till, text, reason):
    db.execute("INSERT INTO stopped VALUES (?, ?, ?, ?, ?)", (order_id, shop, till, text, reason))
