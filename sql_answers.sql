-- Задание 1

SELECT
    id,
    scores,
    DENSE_RANK() OVER (ORDER BY scores DESC) AS rating_position
FROM examination;


-- Задание 3

SELECT
    a.client_id
FROM account a
JOIN transaction t
    ON a.id = t.account_id
WHERE
    t.type = 'buy'
    AND t.transaction_date >= CURRENT_DATE - INTERVAL '1 month'
GROUP BY a.client_id
HAVING SUM(t.amount) < 5000;