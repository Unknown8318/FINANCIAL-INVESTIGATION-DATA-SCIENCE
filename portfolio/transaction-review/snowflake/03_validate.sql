-- Fixture-specific checks; inspect the PASS/FAIL values after running.
WITH raw AS (
  SELECT COUNT(*) AS rows_n, COUNT(DISTINCT transaction_id) AS ids_n,
         SUM(amount_cents) AS cents_n,
         SUM(IFF(amount_cents <= 0, 1, 0)) AS nonpositive_n
  FROM FIP_ACTIVITY
), review AS (
  SELECT COUNT(*) AS rows_n, COUNT(DISTINCT transaction_id) AS ids_n,
         SUM(amount_cents) AS cents_n,
         SUM(review_flag) AS default_n, SUM(review_flag * amount_cents) AS default_cents,
         SUM(IFF(amount_cents >= 1000000, 1, 0)) AS higher_n,
         SUM(IFF(amount_cents >= 1000000, amount_cents, 0)) AS higher_cents,
         SUM(IFF(simulated_sar_report_count > 0, 1, 0)) AS linked_n,
         SUM(IFF(simulated_sar_report_count > 0 AND review_flag = 1, 1, 0)) AS overlap_n
  FROM FIP_ACTIVITY_REVIEW
), missing AS (
  SELECT COUNT(*) AS rows_n
  FROM FIP_ACTIVITY AS a
  LEFT JOIN FIP_ACTIVITY_REVIEW AS r ON a.transaction_id = r.transaction_id
  WHERE r.transaction_id IS NULL
)
SELECT IFF(raw.rows_n = 2400 AND raw.ids_n = raw.rows_n AND review.rows_n = raw.rows_n
           AND review.ids_n = raw.ids_n AND missing.rows_n = 0, 'PASS', 'FAIL') AS activity_grain,
       IFF(raw.nonpositive_n = 0 AND raw.cents_n = 1952470000
           AND review.cents_n = raw.cents_n, 'PASS', 'FAIL') AS gross_cents_reconciliation,
       IFF(review.default_n = 1665 AND review.default_cents = 1772334800
           AND review.higher_n = 937 AND review.higher_cents = 1226686000,
           'PASS', 'FAIL') AS threshold_parity,
       IFF(review.linked_n = 139 AND review.overlap_n = 91,
           'PASS', 'FAIL') AS retrospective_link_parity
FROM raw CROSS JOIN review CROSS JOIN missing;
