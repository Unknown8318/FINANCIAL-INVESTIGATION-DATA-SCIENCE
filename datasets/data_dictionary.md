# Data dictionary

| Field | Type | Meaning / limitations |
|---|---|---|
| transaction_id | string | Unique transfer identifier; duplicates in dirty fixture |
| date | ISO date | Synthetic observation date; no intraday ordering |
| source_account | string | Sending account |
| destination_account | string | Receiving account |
| amount_usd | integer | Whole USD, positive; dirty fixture contains invalid/missing values |
| prior_count | integer | Fabricated prior activity feature; not derived from the sample ledger |
| channel | category | wire, card, ach |
| label | 0 or 1 | Synthetic supervised target; never an input feature |
| account_id | string | Account key |
| entity_id | string | Synthetic linked entity; not necessarily a person |
| sector | category | Broad business type |

Missing values are unknown, not zero. Count each transaction once for gross volume. Separate training, validation and test sets chronologically. Raw data are immutable. Report invalid records and maintain a transformation log.