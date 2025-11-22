SELECT p.product_id, p.category, SUM(t.quantity) AS total_sales FROM transactions t JOIN products p USING(product_id) GROUP BY p.product_id, p.category ORDER BY total_sales DESC LIMIT 5;
