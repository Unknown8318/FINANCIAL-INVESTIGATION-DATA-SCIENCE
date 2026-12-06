-- One output row per account-side observation. SAR links are reference-only:
-- collapse the bridge before joining so repeated links cannot inflate amounts.
WITH sar_by_activity AS (
  SELECT transaction_id, COUNT(*) AS simulated_sar_report_count
  FROM sar_links
  GROUP BY transaction_id
)
SELECT act.transaction_id, act.business_date, act.account_id, act.institution_id,
       acc.subject_id, subj.sector, act.channel, act.direction, act.amount_cents,
       CASE WHEN act.amount_cents >= ? THEN 1 ELSE 0 END AS review_flag,
       COALESCE(sar.simulated_sar_report_count, 0) AS simulated_sar_report_count
FROM activity AS act
JOIN accounts AS acc
  ON act.account_id = acc.account_id AND act.institution_id = acc.institution_id
JOIN subjects AS subj ON subj.subject_id = acc.subject_id
LEFT JOIN sar_by_activity AS sar ON sar.transaction_id = act.transaction_id
ORDER BY act.business_date, act.transaction_id;
