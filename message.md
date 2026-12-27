# From Imani, who owns the flower shops

Hello,

It is 2 April 2026, and I have just read the report for March. It shows orders in November 2026. We are good, but we are not that good.

I use this report to order my flowers for May. So I have two questions. Where do these orders come from? And can I trust the rest of March?

The shops S2, S3 and S6 still count the orders of each day in a paper book. I have typed their numbers into `march/paper.csv` for you. The other four shops and the website have no book.

Imani

## What we have agreed

**The files.** For each month there are two files, `tills.csv` and `website.csv`. A till is the machine where a shop takes the money. Every order in the files of a month was made in that month.

**The columns.** `order_id` is the till and a number, and at each till this number goes up with every order. `shop` is the shop, from S1 to S7. `till` is the machine. `date` is the day of the order.

**The rule for a row that fails.** The program stops it, and a person looks at it. The program never tries to read it a second way, because a second try can turn an error into a wrong date.
