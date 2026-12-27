# How Python reads a date

A date in a file is only text. Python has to be told which number means what. Here is an example with train tickets.

## One ticket

A ticket says `24.07.2026`. This line turns it into a day:

```python
datetime.strptime("24.07.2026", "%d.%m.%Y").date()
```

The second text is the **pattern**. It says how the first text is written.

- `%d` is the day
- `%m` is the month
- `%Y` is the year with four digits

The pattern has the same order as the ticket, and the same signs between the numbers. Here the signs are dots.

If a text does not fit its pattern, Python stops with a `ValueError`. It does not try another pattern.

## Two machines

The machine in the north hall prints the same day as `2026-07-24`. So a function can look at the hall first, and then choose the pattern:

```python
def read_ticket(text, hall):
    if hall in ("north", "garden"):
        return datetime.strptime(text, "%Y-%m-%d").date()
    return datetime.strptime(text, "%d.%m.%Y").date()
```

`in` asks if the hall is one of the names in the brackets. With a single name, write `hall == "north"`.

## A test for it

`date(2026, 7, 24)` is year, month, day. What you expect comes first:

```python
self.assertEqual(date(2026, 7, 24), read_ticket("2026-07-24", "north"))
```
