-- Same session as 01_load.sql. Work in integer cents.
SET REVIEW_THRESHOLD_CENTS = 500000;

CREATE OR REPLACE TEMPORARY TABLE FIP_ACTIVITY_REVIEW AS
WITH sar_by_activity AS (
  SELECT transaction_id, COUNT(DISTINCT report_id) AS simulated_sar_report_count
  FROM FIP_SAR_LINKS
  GROUP BY transaction_id
)
SELECT act.transaction_id, act.business_date, act.account_id, act.institution_id,
       acc.subject_id, subj.sector, act.channel, act.direction, act.amount_cents,
       IFF(act.amount_cents >= $REVIEW_THRESHOLD_CENTS, 1, 0) AS review_flag,
       COALESCE(sar.simulated_sar_report_count, 0) AS simulated_sar_report_count
FROM FIP_ACTIVITY AS act
JOIN FIP_ACCOUNTS AS acc
  ON act.account_id = acc.account_id AND act.institution_id = acc.institution_id
JOIN FIP_SUBJECTS AS subj ON subj.subject_id = acc.subject_id
LEFT JOIN sar_by_activity AS sar ON sar.transaction_id = act.transaction_id;

-- Compare both illustrative thresholds without changing the Power BI fact table.
WITH thresholds AS (
  SELECT column1 AS threshold_cents FROM VALUES (500000), (1000000)
), metrics AS (
  SELECT t.threshold_cents,
         COUNT(*) AS observations,
         SUM(IFF(r.amount_cents >= t.threshold_cents, 1, 0)) AS queued_observations,
         SUM(r.amount_cents) AS gross_cents,
         SUM(IFF(r.amount_cents >= t.threshold_cents, r.amount_cents, 0)) AS queued_cents,
         SUM(IFF(r.simulated_sar_report_count > 0, 1, 0)) AS simulated_sar_linked,
         SUM(IFF(r.amount_cents >= t.threshold_cents AND
                 r.simulated_sar_report_count > 0, 1, 0)) AS simulated_sar_linked_and_queued
  FROM FIP_ACTIVITY_REVIEW AS r
  CROSS JOIN thresholds AS t
  GROUP BY t.threshold_cents
)
SELECT metrics.*,
       ROUND(100 * queued_observations / NULLIF(observations, 0), 2) AS queue_pct,
       ROUND(100 * queued_cents / NULLIF(gross_cents, 0), 2) AS queued_volume_pct
FROM metrics
ORDER BY threshold_cents;

-- Reporting grain: business date and channel, not an additional fact source.
SELECT business_date, channel, COUNT(*) AS observations,
       SUM(amount_cents) AS total_cents, SUM(review_flag) AS queued_observations,
       SUM(amount_cents * review_flag) AS queued_cents
FROM FIP_ACTIVITY_REVIEW
GROUP BY business_date, channel
ORDER BY business_date, channel;

-- Transaction-level workload review, default $5,000 threshold.
SELECT transaction_id, business_date, account_id, channel, amount_cents
FROM FIP_ACTIVITY_REVIEW
WHERE review_flag = 1
ORDER BY amount_cents DESC, business_date, transaction_id
LIMIT 25;
