"""Every command of the project. Type: python3 run.py"""
import csv
import sqlite3
import sys
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True  # so that Python always reads your newest code
import load  # noqa: E402

HERE = Path(__file__).resolve().parent
TABLE = HERE / "orders.db"
NAMES = list(load.MONTHS)
HELP = """python3 run.py load march       empty the table, then load the orders of one month
python3 run.py sql count.sql    run the query in a file and print its rows
python3 run.py test             run your tests in test_mine.py
python3 run.py score march      compare one month with the paper books"""


def say(text):
    print(text.replace("python3", "py -3") if sys.platform == "win32" else text)


def unpack(month):
    """Check the name of the month. The files of April are unpacked when they are needed first."""
    if month not in NAMES:
        sys.exit("Type the month too: march or april.")
    if not (HERE / month).exists():
        with zipfile.ZipFile(HERE / f"part_3_{month}.zip") as file:
            file.extractall(HERE)


def new_table(where, month):
    """Make both tables, empty, and load one month into them."""
    db = sqlite3.connect(where)
    db.executescript("""
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS stopped;
        CREATE TABLE orders (order_id TEXT, shop TEXT, till TEXT, day TEXT);
        CREATE TABLE stopped (order_id TEXT, shop TEXT, till TEXT, date_text TEXT, reason TEXT);
    """)
    load.load_month(month, db)
    return db


def load_command(month):
    unpack(month)
    db = new_table(TABLE, month)
    db.execute(f"PRAGMA user_version = {NAMES.index(month) + 1}")
    entered, first, last = db.execute("SELECT COUNT(*), MIN(day), MAX(day) FROM orders").fetchone()
    reasons = db.execute("SELECT reason, COUNT(*) FROM stopped GROUP BY reason").fetchall()
    stopped = sum(number for _, number in reasons)
    print(f"Rows in the files of {month}: {entered + stopped}")
    print(f"Rows in the table orders:  {entered}")
    print(f"Rows in the table stopped: {stopped}")
    for reason, number in reasons:
        print(f"    {reason}: {number}")
    print(f"First day in the table orders: {first}\nLast day in the table orders:  {last}")
    db.close()


def sql(name):
    if not (HERE / name).is_file():
        sys.exit(f"There is no file {name} in this folder.")
    if not TABLE.exists():
        say("There is no table yet. Type: python3 run.py load march")
        sys.exit(1)
    db = sqlite3.connect(f"{TABLE.as_uri()}?mode=ro", uri=True)
    try:
        answer = db.execute((HERE / name).read_text(encoding="utf-8-sig"))
        rows = answer.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as problem:
        if "readonly" in str(problem):
            sys.exit("This command only reads the tables. It cannot change them.")
        sys.exit(f"The query cannot run: {problem}")
    if not answer.description:
        sys.exit(f"There is no SELECT in {name}.")
    lines = [[column[0] for column in answer.description], *rows[:40]]
    wide = [max(len(str(value)) for value in column) for column in zip(*lines)]
    for line in lines:
        print("  ".join(str(value).ljust(size) for value, size in zip(line, wide)).rstrip())
    month = NAMES[db.execute("PRAGMA user_version").fetchone()[0] - 1]
    print(f"({len(rows)} rows, from {month})" if len(rows) <= 40 else f"(the first 40 of {len(rows)} rows, from {month})")


def test():
    result = unittest.TextTestRunner(verbosity=2, stream=sys.stdout).run(
        unittest.defaultTestLoader.loadTestsFromName("test_mine"))
    failed = {str(one) for one, _ in result.failures + result.errors}
    print(f"In test_mine.py: {result.testsRun - len(failed)} of {result.testsRun} passed")


def score(month):
    """Load the month with your code of now, and count the shop days that are the same as on paper."""
    unpack(month)
    db = new_table(":memory:", month)
    found = {(shop, day): number for shop, day, number in
             db.execute("SELECT shop, day, COUNT(*) FROM orders GROUP BY shop, day")}
    with open(HERE / month / "paper.csv", encoding="utf-8", newline="") as file:
        paper = list(csv.DictReader(file))
    same = [row["shop"] for row in paper if found.get((row["shop"], row["day"]), 0) == int(row["orders"])]
    shops = sorted({row["shop"] for row in paper})
    for shop in shops:
        print(f"{shop}: {same.count(shop)} of {sum(row['shop'] == shop for row in paper)} days are the same as on paper")
    print(f"Score for {month}: {len(same)} of {len(paper)} shop days")
    print(f"Rows of {month} that are still stopped: {db.execute('SELECT COUNT(*) FROM stopped').fetchone()[0]}")
    print(f"Only {len(shops)} of the 7 shops count on paper. This score says nothing about the other {7 - len(shops)} shops, or about the website.")


def main(words):
    command, value = (words + ["", ""])[:2]
    if command == "load":
        load_command(value.lower())
    elif command == "sql" and value:
        sql(value)
    elif command == "test":
        test()
    elif command == "score":
        score(value.lower())
    else:
        say(HELP)


if __name__ == "__main__":
    main(sys.argv[1:])
