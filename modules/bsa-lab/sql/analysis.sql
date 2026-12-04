SELECT channel, direction, COUNT(*) AS n, SUM(amount_cents) AS volume_cents
FROM account_activity GROUP BY channel,direction ORDER BY channel,direction;

SELECT COUNT(DISTINCT report_id) AS reports, COUNT(DISTINCT subject_id) AS subjects
FROM sar_subjects;

WITH linked AS (
 SELECT transaction_id FROM sar_transactions
 UNION
 SELECT transaction_id FROM ctr_transactions
)
SELECT COUNT(*) AS unique_activity, SUM(a.amount_cents) AS cents
FROM account_activity a JOIN linked l ON a.transaction_id=l.transaction_id;

SELECT account_id,business_date,transaction_id,amount_cents,
 SUM(amount_cents) OVER (PARTITION BY account_id ORDER BY business_date,transaction_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_gross_cents
FROM account_activity WHERE account_id='BA1'
ORDER BY business_date,transaction_id;

SELECT institution_id,business_date,direction,COUNT(*) AS reports
FROM ctr_reports GROUP BY institution_id,business_date,direction ORDER BY reports DESC LIMIT 10;
