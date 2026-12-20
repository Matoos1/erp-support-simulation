SELECT sku,SUM(erp),SUM(counted),SUM(ABS(counted-erp)) AS absolute_bin_variance
FROM stock GROUP BY sku;
SELECT * FROM exceptions;
SELECT * FROM candidates;
