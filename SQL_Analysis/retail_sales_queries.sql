-- 1. Dataset overview
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM retail_sales;

-- 2. Sales and profit by region
SELECT region, SUM(sales) AS sales, SUM(profit) AS profit,
       SUM(profit) / NULLIF(SUM(sales), 0) * 100 AS profit_margin_pct
FROM retail_sales
GROUP BY region
ORDER BY sales DESC;

-- 3. Category and sub-category performance
SELECT category, sub_category, SUM(sales) AS sales, SUM(profit) AS profit
FROM retail_sales
GROUP BY category, sub_category
ORDER BY sales DESC;

-- 4. Monthly trend
SELECT DATE_FORMAT(order_date, '%Y-%m') AS order_month,
       SUM(sales) AS sales, SUM(profit) AS profit
FROM retail_sales
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY order_month;

-- 5. Customer analysis
SELECT customer_id, customer_name, SUM(sales) AS sales,
       SUM(profit) AS profit, COUNT(DISTINCT order_id) AS orders
FROM retail_sales
GROUP BY customer_id, customer_name
ORDER BY sales DESC;

-- 6. Loss-making orders
SELECT order_id, order_date, customer_name, region, SUM(sales) AS sales,
       SUM(profit) AS profit
FROM retail_sales
GROUP BY order_id, order_date, customer_name, region
HAVING SUM(profit) < 0
ORDER BY profit;

-- 7. Join example: monthly customer metrics
SELECT c.customer_id, c.customer_name,
       SUM(r.sales) AS sales, SUM(r.profit) AS profit
FROM retail_sales r
JOIN customers c ON c.customer_id = r.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY sales DESC;
