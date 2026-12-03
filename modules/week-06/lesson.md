# Statistics and regression

## Descriptive statistics and uncertainty

Mean, median, variance and standard deviation summarize observations; sample variability and selection affect inference. Correlation measures association, not causation. A z-score is deviation from mean in standard deviation units and can be misleading for skewed data.

## Regression and residuals

Regression predicts a numeric target from inputs. Fit on training and evaluate on later data. Residual = observed minus predicted. MAE is mean absolute error in target units. R-squared can be negative on test data; compare to a simple baseline.

## Statistical inference

Confidence intervals quantify uncertainty under assumptions; they do not establish criminal probability. Repeated transactions from one entity may be dependent. Report sampling limitations, effect sizes and assumptions before interpreting significance.

## Visual workflow

```mermaid
flowchart LR
 A[Historical data] --> B[Fit baseline and regression]
 C[Later observations] --> D[Predictions]
 B --> D
 D --> E[Residuals and error]
 E --> F[Contextual review]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

Negative held-out R2 is possible and indicates poorer performance than the test mean benchmark. Do not hide unfavorable results.

## Reference

[Primary reading](https://scikit-learn.org/stable/modules/linear_model.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Confidence intervals quantify uncertainty under assumptions; they do not establish criminal probability. Repeated transactions from one entity may be dependent. Report sampling limitations, effect sizes and assumptions before interpreting significance.
