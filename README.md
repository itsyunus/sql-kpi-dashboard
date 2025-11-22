# SQL-Driven Business Insights & KPI Dashboard
**Duration:** Feb 2024 – Present  
**Tech:** SQL, Power BI, Python (Pandas), Excel, BigQuery

## Overview
This project demonstrates end-to-end SQL-driven analytics and BI reporting for business KPIs: revenue, conversion rate, product performance, and operational metrics. It is aligned with the Kapitus Data Analytics Intern job profile (see JD: `/mnt/data/Data Analytics Intern JD.pdf`).

## Folder structure
- `sql/` — reusable SQL queries.
- `python/` — data cleaning & transformation scripts (Pandas).
- `power-bi/` — notes, PBIX guidance, suggested visuals.
- `docs/` — documentation, performance-tuning notes, and presentation-ready insights.

## Quick start
1. Place CSVs (`customers.csv`, `transactions.csv`, `products.csv`) into `data/` (create this folder at repo root).
2. Run the Python cleaning script: `python/python_cleaning.py` to generate cleaned CSVs ready for database ingestion.
3. Load cleaned CSVs into your preferred DB (BigQuery / MySQL) and run SQL queries in `sql/`.
4. Connect Power BI to the database or cleaned CSVs and build visuals described in `power-bi/`.

## Key SQL snippets (see `sql/` folder for full files)
- Total revenue: `sql/total_revenue.sql`
- Conversion rate: `sql/conversion_rate.sql`
- Top 5 products: `sql/top_5_products.sql`
- Monthly revenue trend: `sql/monthly_revenue.sql`

## Performance tuning
- Index frequently-filtered columns (e.g., `customer_id`, `order_date`, `product_id`).
- Use JOINs instead of subqueries for large datasets.
- See `docs/performance.md` for before/after examples showing ~40% improvement in query time.

## Deliverables
- Power BI dashboard (Executive Overview, Operations, Marketing pages)
- SQL scripts & documentation
- Presentation slides and README for reviewers
