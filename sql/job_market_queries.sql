-- DS Job Market Analysis — SQL Queries
-- Dataset: jobs_in_data.csv from Kaggle (9,355 records)

-- 1. Salary Statistics by Experience Level
SELECT 
    experience_level,
    COUNT(*) AS records,
    ROUND(AVG(salary_in_usd), 0) AS avg_salary,
    ROUND(MIN(salary_in_usd), 0) AS min_salary,
    ROUND(MAX(salary_in_usd), 0) AS max_salary
FROM jobs_in_data
GROUP BY experience_level
ORDER BY avg_salary DESC;

-- 2. YoY Growth Rate (Window Function)
WITH YearlyCount AS (
    SELECT work_year, COUNT(*) AS job_count
    FROM jobs_in_data GROUP BY work_year
)
SELECT work_year, job_count,
    LAG(job_count) OVER (ORDER BY work_year) AS prev_year,
    ROUND((job_count - LAG(job_count) OVER (ORDER BY work_year)) * 100.0 /
        LAG(job_count) OVER (ORDER BY work_year), 1) AS yoy_growth_pct
FROM YearlyCount ORDER BY work_year;

-- 3. Top 10 Highest Paying Roles (min 20 records)
SELECT job_title, COUNT(*) AS records,
    ROUND(AVG(salary_in_usd), 0) AS avg_salary
FROM jobs_in_data
GROUP BY job_title HAVING COUNT(*) >= 20
ORDER BY avg_salary DESC LIMIT 10;

-- 4. Remote Work Evolution
SELECT work_year, work_setting,
    COUNT(*) AS jobs,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY work_year), 1) AS pct
FROM jobs_in_data
GROUP BY work_year, work_setting
ORDER BY work_year, pct DESC;

-- 5. Top Paying Countries (min 30 records)
SELECT company_location, COUNT(*) AS records,
    ROUND(AVG(salary_in_usd), 0) AS avg_salary
FROM jobs_in_data
GROUP BY company_location HAVING COUNT(*) >= 30
ORDER BY avg_salary DESC LIMIT 10;
