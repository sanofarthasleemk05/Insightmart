
-- 1. Total sales, profit and quantity
SELECT
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    SUM(Quantity) AS total_quantity
FROM superstore;

-- 2. Sales and profit by category
SELECT
    Category,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM superstore
GROUP BY Category
ORDER BY total_sales DESC;

-- 3. Top 10 profitable products
SELECT
    [Product Name],
    SUM(Profit) AS total_profit
FROM superstore
GROUP BY [Product Name]
ORDER BY total_profit DESC
LIMIT 10;

-- 4. Loss-making products
SELECT
    [Product Name],
    SUM(Profit) AS total_profit
FROM superstore
GROUP BY [Product Name]
HAVING SUM(Profit) < 0
ORDER BY total_profit ASC
LIMIT 10;
