# Anomaly detection

## Unsupervised detection

An anomaly detector finds observations unlike a reference distribution. Unlike supervised classification, it need not use labels. A rare transaction can be legitimate; a common pattern can be illicit. Baselines must match the relevant population and time.

## Isolation and clustering

Isolation Forest isolates points through random splits; shorter paths tend to indicate unusual points. Clustering groups similar observations and can surface small or distant groups. Scale distance-based features consistently and inspect feature contributions.

## Review and drift

Set review capacity on validation, not presumed crime prevalence. Compare alert volumes and data drift over time. Review examples with contextual records and track uncertainty; do not convert anomaly score into an unsupported fraud likelihood.

## Visual workflow

```mermaid
flowchart LR
 A[Historical baseline] --> B[Fit detector]
 C[Later data] --> D[Score unusualness]
 B --> D
 D --> E[Review queue]
 E --> F[Corroborate context]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

If the anomaly score direction seems reversed, check documentation: lower score_samples means more abnormal; this example negates it.

## Reference

[Primary reading](https://scikit-learn.org/stable/modules/outlier_detection.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Set review capacity on validation, not presumed crime prevalence. Compare alert volumes and data drift over time. Review examples with contextual records and track uncertainty; do not convert anomaly score into an unsupported fraud likelihood.
