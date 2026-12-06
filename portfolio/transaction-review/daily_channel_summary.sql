-- Reporting grain: business date and channel. Never add this to the fact table.
SELECT business_date, channel, COUNT(*) AS observations,
       SUM(amount_cents) AS total_cents,
       SUM(review_flag) AS queued_observations,
       SUM(amount_cents * review_flag) AS queued_cents
FROM activity_review
GROUP BY business_date, channel
ORDER BY business_date, channel;
