--CREATE DATABASE HR_Analytics;

USE HR_Analytics;

SELECT * FROM Employees;
SELECT TOP 10 *
FROM Employees;

SELECT COUNT(*) AS TotalEmployees
FROM Employees;

SELECT COLUMN_NAME, DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Employees';

SELECT Age, Gender, Department
FROM Employees;

SELECT *
FROM Employees
WHERE Department = 'Sales';

SELECT TOP 10
    EmployeeNumber,
    JobRole,
    MonthlyIncome
FROM Employees
ORDER BY MonthlyIncome DESC;

SELECT DISTINCT Department
FROM Employees;

SELECT
    Department,
    COUNT(*) AS EmployeeCount
FROM Employees
GROUP BY Department;


 SELECT
    Department,
    COUNT(*) AS EmployeeCount
FROM Employees
GROUP BY Department
HAVING COUNT(*) > 100;


SELECT
    AVG(MonthlyIncome) AS AverageSalary,
    MAX(MonthlyIncome) AS HighestSalary,
    MIN(MonthlyIncome) AS LowestSalary
FROM Employees;


SELECT COUNT(*) AS TOTALEMPLOYEES FROM Employees