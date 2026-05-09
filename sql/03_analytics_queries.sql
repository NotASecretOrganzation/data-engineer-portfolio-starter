SELECT
    FORMAT(order_date, 'yyyy-MM') AS year_month,
    SUM(sales_amount) AS total_revenue,
    SUM(cost_amount) AS total_cost,
    SUM(sales_amount - cost_amount) AS total_profit
FROM analytics.fact_sales
GROUP BY FORMAT(order_date, 'yyyy-MM')
ORDER BY year_month;
