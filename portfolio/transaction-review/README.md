# Transaction review queue: SQL and Power BI case study

**Decision:** Does a flat $5,000 review threshold produce a workable first-pass queue on a synthetic financial activity fixture? This extends the [Week 1 screening exercise](../../modules/week-01/PracticalExercises/lesson_1_2d.py) to a larger, linked dataset. Its results are not meant to reproduce the original mini-fixture.

![Static dashboard preview showing review queue metrics by channel](dashboard-preview.svg)

## Run the interactive dashboard

Use the [Streamlit lab](streamlit.md) to explore thresholds and filters in your browser. It uses the same full synthetic CSV as Power BI, from either SQLite or Snowflake.

## Run in Snowflake

Use the [Snowflake SQL walkthrough](snowflake/README.md) to stage the same files, reproduce the joins and threshold results, and export the Power BI input from a sandbox warehouse. The local SQLite workflow below is unchanged.

## Reproduce it with SQLite

From the repository root with Python 3.10 or newer (no third-party packages):

```shell
python portfolio/transaction-review/build.py --output .portfolio-output
python portfolio/transaction-review/test_build.py
python portfolio/transaction-review/build.py --output .portfolio-high --threshold-usd 10000
```

The first command writes `activity_review.csv` (one row per activity), `review_queue.csv` (flagged subset), and `daily_channel_summary.csv` (date/channel aggregates). The two latter files are for inspection and reconciliation; they should not be added to the Power BI fact table. Thresholds are denominated in USD and bound to SQLite as integer cents.

## How it works

- Uses the bundled [synthetic BSA fixtures](../../datasets/bsa/README.md): subjects, accounts, account-side activity and simulated report-to-activity links.
- Joins each activity to its account and sector. Collapses the many-to-many report bridge by activity ID **before** a left join to avoid inflating counts or dollars. Rows without simulated report links stay in the result.
- Flags positive gross amounts at or above the chosen threshold across all channels and directions. Aggregates by date and channel. Checks row counts, distinct IDs and total cents before exporting.
- Uses simulated SAR linkage only for retrospective comparison, not for the flag. SAR linkage is not truth data and does not establish fraud or validate the rule.

See the [investigation brief](brief.md) for the result, and the [Power BI build guide](power-bi.md) for the report model, DAX measures, layout and validation. The guide is not a prebuilt Power BI report.
