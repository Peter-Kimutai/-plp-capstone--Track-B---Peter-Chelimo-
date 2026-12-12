
-- Q1 (JOIN): retained value per user in first 90 days, by acquisition channel
SELECT u.acquisition_channel AS channel,
       COUNT(DISTINCT u.user_id) AS users,
       ROUND(SUM(t.amount), 2) AS retained_value_90d,
       ROUND(SUM(t.amount) / COUNT(DISTINCT u.user_id), 2) AS value_per_user
FROM users u
LEFT JOIN transactions t
  ON u.user_id = t.user_id AND t.status = 'success'
 AND t.txn_date BETWEEN u.signup_date AND datetime(u.signup_date, '+90 days')
GROUP BY u.acquisition_channel
ORDER BY value_per_user DESC;

-- Q2 (GROUP BY + HAVING): channels with >1000 txns and their failure rate
SELECT u.acquisition_channel AS channel,
       COUNT(*) AS txns,
       ROUND(AVG(t.status = 'failed') * 100, 2) AS failed_pct
FROM transactions t
JOIN users u ON t.user_id = u.user_id
GROUP BY u.acquisition_channel
HAVING COUNT(*) > 1000
ORDER BY failed_pct DESC;

-- Q3 (window): monthly active users + 3-month moving average
WITH m AS (
  SELECT strftime('%Y-%m', txn_date) AS month, COUNT(DISTINCT user_id) AS mau
  FROM transactions WHERE status = 'success' GROUP BY 1
)
SELECT month, mau,
       ROUND(AVG(mau) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS mau_3mo_avg
FROM m ORDER BY month;

-- Q4 (window + ranking): recency rank and monetary quintile per user
WITH last_txn AS (
  SELECT user_id, MAX(txn_date) AS last_date, SUM(amount) AS monetary
  FROM transactions WHERE status = 'success' GROUP BY user_id
)
SELECT user_id, last_date, monetary,
       RANK()  OVER (ORDER BY last_date DESC) AS recency_rank,
       NTILE(5) OVER (ORDER BY monetary)      AS monetary_quintile
FROM last_txn;

-- Q5 (JOIN + GROUP BY + HAVING): churn concentration by county
SELECT u.county,
       COUNT(DISTINCT u.user_id) AS users,
       SUM(CASE WHEN l.last_date < date('2026-06-30','-90 days') THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0 * SUM(CASE WHEN l.last_date < date('2026-06-30','-90 days')
                              THEN 1 ELSE 0 END) / COUNT(DISTINCT u.user_id), 1) AS churn_pct
FROM users u
LEFT JOIN (SELECT user_id, MAX(txn_date) AS last_date
           FROM transactions WHERE status = 'success' GROUP BY user_id) l
  ON u.user_id = l.user_id
GROUP BY u.county
HAVING COUNT(DISTINCT u.user_id) > 200
ORDER BY churn_pct DESC;
