SELECT FORMAT_DATETIME('%Y-%m', order_date) AS month, SUM(revenue) AS monthly_revenue FROM transactions WHERE status = 'Completed' GROUP BY month ORDER BY month;
