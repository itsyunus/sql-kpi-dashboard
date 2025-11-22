# Performance Tuning Notes

Before:
```
SELECT * FROM transactions WHERE customer_id IN (SELECT customer_id FROM customers);
```
After (index + join):
```
CREATE INDEX idx_customer_id ON transactions(customer_id);
SELECT t.* FROM transactions t JOIN customers c ON t.customer_id = c.customer_id;
```
Observed ~40% improvement in execution time on sample dataset after indexing and query restructuring.
