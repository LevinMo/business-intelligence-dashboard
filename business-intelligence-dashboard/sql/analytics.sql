-- Monthly performance by region/category (filterable BI dataset)
SELECT substr(date,1,7) AS month, region, category, COUNT(*) AS orders,
       ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(revenue-cost),2) AS profit
FROM fact_sales GROUP BY month,region,category ORDER BY month,region,category;
