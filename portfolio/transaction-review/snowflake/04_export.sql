-- Keep this in the same session. Use a new, writable output directory.
-- The header follows the existing Power BI CSV contract.
COPY INTO @FIP_TRANSACTION_STAGE/output/activity_review.csv
FROM (
  SELECT transaction_id AS "transaction_id",
         TO_CHAR(business_date, 'YYYY-MM-DD') AS "business_date",
         account_id AS "account_id", institution_id AS "institution_id",
         subject_id AS "subject_id", sector AS "sector", channel AS "channel",
         direction AS "direction", amount_cents AS "amount_cents",
         review_flag AS "review_flag",
         simulated_sar_report_count AS "simulated_sar_report_count"
  FROM FIP_ACTIVITY_REVIEW
  ORDER BY business_date, transaction_id
)
FILE_FORMAT = (TYPE = CSV COMPRESSION = NONE FIELD_OPTIONALLY_ENCLOSED_BY = '"')
HEADER = TRUE SINGLE = TRUE OVERWRITE = TRUE;

-- Replace this Windows output path before running.
GET @FIP_TRANSACTION_STAGE/output/activity_review.csv
  'file://C:/REPLACE_WITH_OUTPUT_DIRECTORY/';
