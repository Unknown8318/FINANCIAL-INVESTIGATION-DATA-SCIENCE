# Power BI report build guide

1. Generate the exports using the [case study commands](README.md). In Power BI Desktop, choose **Get data → Text/CSV** and import only `activity_review.csv`. Name the table `Activity Review`. Set the date column to **Date** and `amount_cents`, `review_flag` and `simulated_sar_report_count` to **Whole number**; keep IDs as text. For separate threshold runs, use separate output folders and label the threshold on the page. Refresh the source after changing it.
2. Use the following DAX measures. Create each as a separate measure.

```dax
Observations = COUNTROWS('Activity Review')
Queued Observations = SUM('Activity Review'[review_flag])
Queue Rate = DIVIDE([Queued Observations], [Observations])
Gross Volume USD = DIVIDE(SUM('Activity Review'[amount_cents]), 100)
Queued Volume USD =
    DIVIDE(
        CALCULATE(SUM('Activity Review'[amount_cents]), 'Activity Review'[review_flag] = 1),
        100
    )
Queued Volume Share = DIVIDE([Queued Volume USD], [Gross Volume USD])
```

3. Build a one-page report. On top, add cards for observations, queue rate, gross volume and queued volume share. Below, compare observations and queued observations by channel in a clustered column chart, and show queued observations over time in a line chart. Add business date, channel and sector slicers. Put a transaction-level table at the bottom with date, transaction ID, account, channel and amount; set a **visual-only** filter on that table to `review_flag = 1`. Do not filter the whole page to flagged rows: the headline measures need the full filtered population for their denominators.
4. Format rates as percentages and gross/queued USD measures as currency. In the detail table, show `amount_cents` clearly labeled as cents or use a calculated `Amount USD = DIVIDE('Activity Review'[amount_cents], 100)` column formatted as currency. Keep any SAR overlap in a separate diagnostic callout, not as an input to the queue.
5. With no slicers active and the $5,000 run loaded, check **2,400 observations**, **1,665 queued**, **69.38% queued**, and **90.77% gross volume queued** against the [brief](brief.md). Label the report **Synthetic data only**.

This is a build guide and CSV data model, not a verified native `.pbix` file.
