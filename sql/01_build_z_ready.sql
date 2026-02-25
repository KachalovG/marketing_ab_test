SELECT
	test_group,
	COUNT(*) AS n_users,
	SUM(CASE WHEN converted THEN 1 ELSE 0 END) AS n_converted,
	(SUM(CASE WHEN converted THEN 1 ELSE 0 END)::FLOAT / COUNT(*)) AS converted_rate
FROM marketing_ab_test mab
WHERE (test_group IN ('ad','psa')) AND (converted IS NOT NULL)
GROUP BY test_group
ORDER BY test_group