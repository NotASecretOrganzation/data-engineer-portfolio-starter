SELECT COUNT(*) AS total_rows
FROM staging.sales_clean;

SELECT COUNT(*) AS null_order_id_rows
FROM staging.sales_clean
WHERE order_id IS NULL;
