-- revenue_by_city:
SELECT city, SUM(total_spent) AS revenue
FROM _mart.fact_orders
GROUP BY city
ORDER BY revenue DESC;

-- top_products_by_city:
SELECT city, title, SUM(quantity) AS total_quantity
FROM _mart.fact_orders
GROUP BY city, title
ORDER BY city, total_quantity DESC;
