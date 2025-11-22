SELECT COUNT(DISTINCT CASE WHEN status='Completed' THEN order_id END) / NULLIF(COUNT(DISTINCT order_id),0) * 100 AS conversion_rate FROM transactions;
