# Feature engineering and ensembles

## Feature design

Feature engineering translates records into informative inputs. Use only information available at the intended decision time. Rolling and group statistics must exclude future events. One-hot encoding represents categorical values without implying an ordering.

## Ensembles and imbalance

A random forest aggregates multiple randomized trees. Boosting sequentially improves weak learners; it may overfit and requires careful validation. Class weighting can change decision trade-offs. A score is not necessarily a calibrated probability.

## Explainability and validation

Permutation importance measures performance change when a feature is shuffled; correlated features complicate interpretation. Examine stability across time and subgroups, calibration and review capacity. Keep test data untouched until model selection is complete.

## Visual workflow

```mermaid
flowchart LR
 A[Allowed features] --> B[Train-only preprocessing]
 B --> C[Ensemble]
 C --> D[Validation metrics]
 D --> E[Freeze model]
 E --> F[Test and limitations]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

Unseen categories are handled by the encoder. Never fit a new encoder on test data. Record feature column names consistently.

## Reference

[Primary reading](https://scikit-learn.org/stable/modules/ensemble.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Permutation importance measures performance change when a feature is shuffled; correlated features complicate interpretation. Examine stability across time and subgroups, calibration and review capacity. Keep test data untouched until model selection is complete.
