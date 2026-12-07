# Streamlit: interactive transaction review

Rebuild the review queue without editing SQL each time you want to compare a threshold or filter. The dashboard only reads the synthetic CSV. It does not write to a database or call a public API.

## Run it locally

Use Python 3.10 or newer. From the repository root, activate your preferred virtual environment and run:

```shell
python -m pip install -r portfolio/transaction-review/requirements-streamlit.txt
python portfolio/transaction-review/build.py --output .portfolio-output
python -m streamlit run portfolio/transaction-review/streamlit_app.py --server.address 127.0.0.1
```

The app loads `.portfolio-output/activity_review.csv` by default. To use the [Snowflake export](snowflake/README.md), upload the downloaded synthetic file named `activity_review.csv` in the sidebar. Do **not** substitute `review_queue.csv` or `daily_channel_summary.csv`: the denominator must include every observation in the chosen dataset. Do not upload customer data, confidential reports, credentials or real financial records.

## Practice and verify

1. Open the dashboard with all dates, channels and sectors selected. At **$5,000**, expect **2,400** observations, **1,665** queued, a **69.38%** queue rate and **90.77%** of gross volume queued.
2. Change the threshold to **$10,000**. Expect **937** queued, a **39.04%** queue rate and **62.83%** of gross volume queued. The selected population should still contain 2,400 observations.
3. Select only **Wire** and return the threshold to **$5,000**. Expect **599** observations and **422** queued. Date/channel/sector filters all change the denominator; the threshold only changes which rows are queued.
4. Write a two-sentence takeaway: how much does workload change, and what evidence would you need before recommending a different rule? Check your conclusion against the [investigation brief](brief.md).

This same fact table also powers the [Power BI exercise](power-bi.md). Both reporting tools should give the same totals when given the same threshold and filters. The Streamlit app recomputes the flag from integer cents and ignores exported flags and simulated SAR links.

## Tests

```shell
python portfolio/transaction-review/test_streamlit.py
```

Pure-Python checks validate parsing, filters, rates and thresholds. The optional Streamlit AppTest runs against the SQLite-generated export if Streamlit is installed. No warehouse credentials are used.
