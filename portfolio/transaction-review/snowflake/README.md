# Snowflake SQL: transaction review queue

This is the cloud-warehouse version of the [SQLite case study](../README.md). It uses the same four [synthetic CSVs](../../../datasets/bsa/README.md), the same account-side observation grain and the same $5,000 and $10,000 illustrative review thresholds. Simulated SAR links are retrospective context only, not labels or proof of fraud.

## Run it

1. Use a Snowflake account and role authorized for a **dedicated sandbox** database/schema, a small warehouse, and temporary staging. Queries use warehouse credits. Do not upload real transaction data, reports, or credentials. The files and tables in this exercise are session-scoped.
2. In [01_load.sql](01_load.sql), replace the four `C:/REPLACE_WITH_REPO` paths with the absolute path to your local checkout. On Windows, use forward slashes and keep the quotes. On macOS/Linux, a full file URI looks like `'file:///home/matt/repo/datasets/bsa/subjects.csv'`. For the optional export, also set the absolute, existing output directory in [04_export.sql](04_export.sql). Do not commit local paths or credentials.
3. From the repository root, using your authenticated [Snowflake CLI connection](https://docs.snowflake.com/en/developer-guide/snowflake-cli/connecting/configure-connections), run the scripts together so they share one session. Replace the connection and object names below with yours. The sample command skips the optional export.

```text
snow sql -c my_sandbox --database MY_SANDBOX_DB --schema MY_SANDBOX_SCHEMA --warehouse MY_XS_WH -f portfolio/transaction-review/snowflake/01_load.sql -f portfolio/transaction-review/snowflake/02_review.sql -f portfolio/transaction-review/snowflake/03_validate.sql
```

Start a fresh session for each complete run. To export, append `-f portfolio/transaction-review/snowflake/04_export.sql` to the **same command**. Import only the downloaded `activity_review.csv` into [Power BI](../power-bi.md). The download requires a local Snowflake client; a Snowsight browser worksheet cannot read the local paths used by `PUT` and `GET`.

## Check the result

The source count should be **24 subjects, 48 accounts, 2,400 observations and 143 link rows**. Every column in the validation result should show **PASS**.

| Threshold | Observations queued | Queue rate | Queued gross volume | Gross volume share |
| --- | ---: | ---: | ---: | ---: |
| $5,000 | 1,665 | 69.38% | $17,723,348 | 90.77% |
| $10,000 | 937 | 39.04% | $12,266,860 | 62.83% |

Both runs cover $19,524,700 in gross account-side activity. Compare 143 report-to-activity links with 139 distinct linked observations: collapsing the link table **before** joining keeps repeated links from inflating row counts or dollars. Read the [investigation brief](../brief.md) for interpretations and limitations.

## What to practice

- **Load:** stage CSVs and check `COPY INTO` results.
- **Query:** join activity to account and subject, pre-aggregate the many-to-many bridge, and group by date and channel.
- **Validate:** check the activity grain and gross cents before relying on the headline metrics.
- **Report:** reproduce the SQLite totals, then use the optional export to build the same dashboard.

SQLite syntax and the Snowflake workflow have different setup requirements. The checked-in counts are fixture baselines; an authenticated Snowflake warehouse is required to execute and verify the cloud workflow.
