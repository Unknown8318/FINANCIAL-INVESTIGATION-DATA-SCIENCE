# Statistics, machine learning and anomaly detection

Use the original independently labeled synthetic dataset for supervised classification, not SAR presence as crime ground truth. Predicting future SAR occurrence predicts reporting behavior, not criminality. Define an as-of time and outcome window; exclude post-event narratives, filing dates and report links. Use historical data to fit models and later observations to evaluate. Compare channels and direction; distributions differ. Where defensible labels exist, report precision, recall, baseline, false positives and subgroup limitations. Without labels, review queue size and stability are observable but fraud accuracy is not.

Run anomaly_lab.py to compare medians and construct an Isolation Forest review queue. The example uses historical data, amount and categorical channel/direction; score is not probability. Compare with Week 6 regression and Week 8 anomaly examples.

```mermaid
flowchart LR
 A[Historical features] --> B[Fit detector]
 C[Later observations] --> D[Score]
 B --> D
 D --> E[Review queue]
 F[Later reports] --> G[Retrospective comparison]
 E --> G
```

Independent tasks: compare review queues by channel and direction; compare a robust median/MAD rule; evaluate sensitivity to review capacity; compare linked later reports descriptively and explain selection bias. For supervised models use the separate labeled data in Weeks 5 and 7. Never treat reports as verified crime labels.