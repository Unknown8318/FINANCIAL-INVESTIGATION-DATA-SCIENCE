# Investigation brief: fixed-threshold queue

**Decision:** Do not use the $5,000 flat threshold as the only criterion for a review queue. On this fixture it puts nearly seven in ten account observations in scope.

| Measure | Default run |
| --- | ---: |
| Account-side observations | 2,400 |
| Observations at or above $5,000 | 1,665 (69.38%) |
| Gross account-side volume | $19,524,700 |
| Gross volume of queued observations | $17,723,348 (90.77%) |
| Distinct observations with simulated SAR links | 139 |
| Simulated SAR-linked observations also in the queue | 91 of 139 |

**What stands out:** ACH and wire each contributed 422 queued observations, despite different fixture totals (611 ACH vs. 599 wire). The flat rule captures a large share of gross dollars by design, but does little to narrow workload. The link comparison is a separate after-the-fact diagnostic: 48 simulated SAR-linked observations were below the threshold. It is not evidence of missed fraud or a measure of sensitivity.

**Threshold comparison:** At $10,000, the queue shrinks to 937 observations (39.04%) and $12,266,860 (62.83% of gross volume), with 52 of 139 simulated SAR-linked observations in the queue. This illustrates the workload tradeoff, not which threshold is more accurate.

**What to investigate next:** Compare both runs against a channel-specific baseline, holding a review budget fixed. Sample flagged and unflagged rows to look for repeated or atypical patterns, and review whether peer-group or account history adds useful context before changing any rule.

**Limitations:** These are fictional fixtures, not customer records or real BSA reports. Values represent positive gross account-side observations, not net flows or distinct system-wide payments. Business dates do not establish intraday sequence. The screening threshold is illustrative and is not a filing threshold, policy or regulatory recommendation.
