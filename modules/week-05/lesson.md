# Fraud classification

## Supervised learning

A classifier learns relationships between input features and a known target label. In this course labels are generated synthetic classes, not court findings. Exclude IDs, post-event decisions and labels from features; choose inputs available at prediction time.

## Chronological validation and leakage

Use earlier observations for training, later for validation and final holdout. Fit preprocessing only on training. A temporal split is a starting point; linked entities may require grouped tests. Do not tune on final test results. Compare to an all-negative baseline.

## Confusion matrix and review burden

True positives and negatives match reference labels; false positives create review workload; false negatives miss labeled positives. Precision=TP/(TP+FP); recall=TP/(TP+FN). Rare labels make accuracy misleading. Choose a decision threshold on validation and document trade-offs.

## Visual workflow

```mermaid
flowchart LR
 A[Labeled data] --> B[Time split]
 B --> C[Train]
 B --> D[Validate]
 B --> E[Test]
 C --> F[Fit pipeline]
 F --> D
 D --> G[Freeze threshold]
 G --> H[Final evaluation]
 E --> H
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

If a split contains one label class, report it and obtain an appropriate larger dataset. Do not move rows from the test set into training just to improve metrics.

## Reference

[Primary reading](https://scikit-learn.org/stable/common_pitfalls.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

True positives and negatives match reference labels; false positives create review workload; false negatives miss labeled positives. Precision=TP/(TP+FP); recall=TP/(TP+FN). Rare labels make accuracy misleading. Choose a decision threshold on validation and document trade-offs.
