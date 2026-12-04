# Training data library

All bundled data are fabricated. Account and entity identifiers are fictional. Use sample datasets immediately, or generate larger sets with `python datasets/generate_data.py --rows 100000 --output generated-large`. Generator uses a fixed default seed; the committed sample uses a separate deterministic generator and is not byte-identical to its output. Supervised labels represent synthetic classes, not proven real-world crime. Do not use label or transaction ID as a model feature. No external data is bundled without redistribution review.

| File | Records | Purpose |
|---|---:|---|
| sample/accounts.csv | 60 | Entity joins |
| sample/transactions.csv | 1200 | Analysis and supervised training |
| sample/dirty_transactions.csv | 101 | Cleaning and validation |
| sample/ledger.json | 2 transfers | Offline ledger arithmetic |
| sample/api_response.json | 2 registry records | Offline API practice |
| ../investigations/operation-paper-trail/evidence/ | 8 documents | Independent investigative evidence |

The larger generator creates accounts, transactions, dirty records and hashes. Generated outputs should stay local unless reviewed. See [dictionary](data_dictionary.md).

## Applied BSA financial intelligence track

[Linked synthetic BSA records](bsa/README.md). Complete alongside the 13 core weeks. Includes SAR/CTR report relationships, wire and account activity, structured and unstructured data, Python, SQL, narrative NLP, statistics, anomaly detection, dashboard output and optional Spark. No real confidential BSA data.
