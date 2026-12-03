# Exploratory data analysis

## Distribution and summaries

Use counts, totals, median, quantiles and histograms. A mean can be distorted by extremes; examine skew and sample size. Compare like currencies and time windows. Report missing data before interpreting patterns.

## Time series and segmentation

Group transactions by date, channel and account. A rolling window uses preceding records; distinguish observed count from complete activity. Gross volume counts each row once. Net flow is receipts minus outgoing payments for a chosen entity.

## Visual communication

Label axes, units and scope; use appropriate scales and readable colors. A histogram shows distribution, not identity. A time plot reveals observed patterns, not necessarily causation. Avoid exposing sensitive records in public dashboards.

## Visual workflow

```mermaid
flowchart LR
 A[Validated records] --> B[Summaries]
 A --> C[Time and channel groups]
 B --> D[Plots]
 C --> D
 D --> E[Findings with limitations]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

If no plot window appears, the example intentionally saves a PNG. Check the terminal working directory. If date parsing fails, inspect invalid values.

## Reference

[Primary reading](https://matplotlib.org/stable/tutorials/index.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Label axes, units and scope; use appropriate scales and readable colors. A histogram shows distribution, not identity. A time plot reveals observed patterns, not necessarily causation. Avoid exposing sensitive records in public dashboards.
