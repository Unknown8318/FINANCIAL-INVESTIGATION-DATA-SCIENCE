# Synthetic BSA financial intelligence data

Fictional training fixtures only, not real FinCEN exports or filing forms. SAR categories are illustrative concerns, not official codes or crime labels. CTR fixtures model simplified known same-subject cash activity at one institution on one business day, separately by cash-in and cash-out; exemptions, corrections and other filing requirements are not modeled. Wire records are a subset of account activity; do not add the two. Amounts are integer USD cents.

| File | Grain | Rows |
|---|---|---:|
| subjects.csv | Subject | 24 |
| accounts.csv | Account | 48 |
| account_activity.csv | Account-side observation | 2400 |
| wire_transfers.csv | Wire-only subset | 599 |
| ctr_reports.csv | Simulated CTR | 226 |
| ctr_transactions.csv | CTR-to-activity link | 237 |
| sar_reports.csv | Simulated SAR | 48 |
| sar_subjects.csv | SAR-to-subject link | 56 |
| sar_transactions.csv | SAR-to-activity link | 143 |
| sar_narratives.jsonl | Narrative per SAR | 48 |

## Dictionary
- IDs are fictional strings; entity/report/transaction IDs are primary keys in their respective tables; bridge keys are pairs of IDs.
- business_date is an assigned business day, without time zone or intraday ordering. activity_end_date is the latest modeled activity date; filing_date is the report date.
- channel is cash, wire, ach or card; direction is relative to the account. No paired transfer legs; totals measure account-side observations, not system-wide unique payments.
- amount_cents is positive integer cents; reported_amount_cents sums linked observations. Reports may overlap: do not add reported amounts to the transaction ledger or treat report sums as distinct transaction volume.
- counterparty_id is an external wire token, blank otherwise; not verified identity. reported_category and role are illustrative review categories and subject relationships, not guilt. narrative is an unstructured fictional claim, written after activity; never use it as a pre-event model feature.

```mermaid
erDiagram
 SUBJECTS ||--o{ ACCOUNTS : owns_in_fixture
 ACCOUNTS ||--o{ ACTIVITY : records
 SAR_REPORTS ||--o{ SAR_SUBJECTS : references
 SUBJECTS ||--o{ SAR_SUBJECTS : appears_in
 SAR_REPORTS ||--o{ SAR_TRANSACTIONS : links
 ACTIVITY ||--o{ SAR_TRANSACTIONS : referenced_by
 CTR_REPORTS ||--o{ CTR_TRANSACTIONS : links
 ACTIVITY ||--o{ CTR_TRANSACTIONS : referenced_by
 SAR_REPORTS ||--|| NARRATIVES : describes
```

Never upload actual restricted BSA reports, customer records or credentials. See [applied lab](../../modules/bsa-lab/README.md).