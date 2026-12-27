-- There are two tables:
--   orders   order_id, shop, till, day
--   stopped  order_id, shop, till, date_text, reason
-- A day looks like 2026-03-15.
-- substr(day, 1, 7) starts at sign 1 and gives seven signs: 2026-03
--
-- MIN(x) and MAX(x) give the lowest and the highest value in each group.
-- This gives the lowest and the highest order_id of each till:
--   SELECT till, MIN(order_id), MAX(order_id) FROM orders GROUP BY till;
--
-- This example counts the orders of each shop. Change it to answer
-- your own question, save the file, and run it again.
SELECT shop, COUNT(*)
FROM orders
GROUP BY shop;
