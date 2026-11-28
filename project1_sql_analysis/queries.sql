-- =====================================================================
-- PROJECT 1: SQL BUSINESS ANALYSIS (SQLite syntax, simulated retail data)
-- Run: python build_database.py  then  python run_queries.py
-- =====================================================================

-- Q1. Total revenue, profit and number of orders (basic aggregation)
SELECT COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(oi.quantity * p.unit_price), 2) AS revenue,
       ROUND(SUM(oi.quantity * (p.unit_price - p.unit_cost)), 2) AS profit
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id;

-- Q2. Revenue and profit margin by product category (JOIN + GROUP BY)
SELECT p.category,
       ROUND(SUM(oi.quantity * p.unit_price), 2) AS revenue,
       ROUND(100.0 * SUM(oi.quantity * (p.unit_price - p.unit_cost))
             / SUM(oi.quantity * p.unit_price), 1) AS margin_pct
FROM order_items oi JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- Q3. Monthly revenue with month-over-month growth (CTE + LAG window function)
WITH monthly AS (
  SELECT strftime('%Y-%m', o.order_date) AS month,
         SUM(oi.quantity * p.unit_price) AS revenue
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  JOIN products p     ON p.product_id = oi.product_id
  GROUP BY month
)
SELECT month,
       ROUND(revenue, 2) AS revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- Q4. Top 10 customers by revenue (RANK window function)
WITH cust AS (
  SELECT o.customer_id, SUM(oi.quantity * p.unit_price) AS revenue
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  JOIN products p     ON p.product_id = oi.product_id
  GROUP BY o.customer_id
)
SELECT RANK() OVER (ORDER BY revenue DESC) AS rnk, customer_id, ROUND(revenue, 2) AS revenue
FROM cust
ORDER BY rnk
LIMIT 10;

-- Q5. Best-selling product in each category (ROW_NUMBER + PARTITION BY)
WITH sales AS (
  SELECT p.category, p.product_name, SUM(oi.quantity) AS units,
         ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(oi.quantity) DESC) AS rn
  FROM order_items oi JOIN products p ON p.product_id = oi.product_id
  GROUP BY p.category, p.product_name
)
SELECT category, product_name, units FROM sales WHERE rn = 1;

-- Q6. Revenue by sales channel and customer segment (multi-table JOIN)
SELECT o.channel, c.segment,
       ROUND(SUM(oi.quantity * p.unit_price), 2) AS revenue
FROM orders o
JOIN customers c    ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY o.channel, c.segment
ORDER BY o.channel, revenue DESC;

-- Q7. Average order value by city
WITH order_totals AS (
  SELECT o.order_id, o.customer_id, SUM(oi.quantity * p.unit_price) AS order_value
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  JOIN products p     ON p.product_id = oi.product_id
  GROUP BY o.order_id
)
SELECT c.city, COUNT(*) AS orders, ROUND(AVG(order_value), 2) AS avg_order_value
FROM order_totals ot JOIN customers c ON c.customer_id = ot.customer_id
GROUP BY c.city
ORDER BY avg_order_value DESC;

-- Q8. Customers who ordered only once (HAVING)
SELECT customer_id, COUNT(*) AS orders
FROM orders
GROUP BY customer_id
HAVING COUNT(*) = 1;

-- Q9. Repeat-purchase rate (CASE WHEN)
WITH per_customer AS (
  SELECT customer_id, COUNT(*) AS n FROM orders GROUP BY customer_id
)
SELECT ROUND(100.0 * SUM(CASE WHEN n > 1 THEN 1 ELSE 0 END) / COUNT(*), 1) AS repeat_rate_pct
FROM per_customer;

-- Q10. Running total of revenue by month (cumulative SUM window function)
WITH monthly AS (
  SELECT strftime('%Y-%m', o.order_date) AS month,
         SUM(oi.quantity * p.unit_price) AS revenue
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  JOIN products p     ON p.product_id = oi.product_id
  GROUP BY month
)
SELECT month, ROUND(revenue, 2) AS revenue,
       ROUND(SUM(revenue) OVER (ORDER BY month), 2) AS running_total
FROM monthly;
