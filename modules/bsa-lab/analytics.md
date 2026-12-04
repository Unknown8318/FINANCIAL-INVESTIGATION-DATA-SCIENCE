# Cleaning, transforming and querying BSA data

Inspect schema, data grain, missing fields, unique keys, date range, amounts and referential integrity. Preserve IDs as strings and money as integer cents. Check join cardinality before totaling. Distinct reports, subjects and linked transactions answer different questions. The wire extract overlaps the activity ledger.

```mermaid
flowchart LR
 A[Raw CSV and JSONL] --> B[Validate keys and types]
 B --> C[Relational links]
 C --> D[Distinct observations]
 C --> E[Distinct reports and subjects]
 D --> F[Dashboard]
 E --> F
```

Run analyze.py and sql_lab.py; compare results. GROUP BY aggregates; CTEs organize query steps; window functions calculate across related rows without collapsing them. See sql/analysis.sql. dashboard.py saves a two-panel PNG with channel volume and filing counts.

Independent tasks: quarantine invalid rows in a working copy, document validation; summarize monthly wire amounts by institution and direction; compare report and subject counts; find overlapping SAR/CTR transaction links without double-counting; build a dashboard with scope, time period and denominators. Never equate filing frequency with crime incidence.