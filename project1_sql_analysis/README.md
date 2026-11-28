# Project 1: SQL Business Analysis of a Retail Company

**One-sentence summary:** I used SQL to answer 10 business questions about sales, profit, customers and channels for a simulated retail company.

## Problem
A retail manager wants to know which categories make the most profit, how revenue changes by month, who the best customers are, and which channels perform best.

## Data
Simulated SQLite database (`retail.db`): 800 customers, 40 products, 6,000 orders, about 15,000 order lines (2024-01 to 2025-08). Created by `build_database.py`. No real data.

## Tools
SQL (SQLite) and Python (only to build the database and run the queries).

## SQL skills shown
JOINs across 4 tables, GROUP BY / HAVING, CTEs, window functions (`LAG`, `RANK`, `ROW_NUMBER`, running `SUM`), `CASE WHEN`, date functions.

## How to run
```bash
python build_database.py
python run_queries.py
```

## Findings (write these after you run the queries)
1. Which category has the highest revenue, and which has the best margin? (Q2)
2. Which month grew the most compared with the month before? (Q3)
3. Which channel and segment earns the most? (Q6)
4. What percentage of customers buy more than once? (Q9)

## Recommendation (2-3 sentences)
Example: "Focus marketing budget on the highest-margin category and run a re-purchase campaign for one-time customers."
