CREATE TABLE sales (
 order_id TEXT PRIMARY KEY, date TEXT NOT NULL, region TEXT NOT NULL,
 category TEXT NOT NULL, product TEXT NOT NULL, customer_id TEXT NOT NULL,
 quantity INTEGER NOT NULL CHECK(quantity > 0), unit_price_cents INTEGER NOT NULL CHECK(unit_price_cents >= 0),
 unit_cost_cents INTEGER NOT NULL CHECK(unit_cost_cents >= 0), discount_bps INTEGER NOT NULL CHECK(discount_bps BETWEEN 0 AND 10000)
);
CREATE VIEW fact_sales AS
SELECT *, ROUND(quantity * unit_price_cents * (10000-discount_bps)/10000.0)/100.0 AS revenue,
 quantity * unit_cost_cents/100.0 AS cost FROM sales;
