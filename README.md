# SQL-Driven Enterprise KPI Analytics & Business Intelligence

An end-to-end analytics engineering repository featuring standardized SQL business queries, automated Python ETL pipelines, and Power BI visualization designs evaluating sales performance, customer conversion, and SKU profitability.

## Repository Contents

- `sql/`: Production-tested SQL queries computing total revenue, monthly recurring trends, conversion funnel metrics, and top-performing products.
- `python/python_cleaning.py`: Pandas preprocessing pipeline handling missing value imputations, type casting, and anomaly filtering.
- `docs/performance.md`: Query execution plan optimizations and indexing strategies.
- `power-bi/`: Metric definitions, DAX measures, and dashboard layout specifications.

## Execution

```bash
python python/python_cleaning.py
# Execute target scripts in sql/ against your database warehouse
```
