# FIDSDP glossary

Original learner terminology: [Core Financial Investigation Terms](../Core%20Financial%20Investigation%20Terms.md). Definitions are instructional summaries, not legal advice.

### AML

**Anti-money laundering · Financial crime · Week 1**

Controls intended to detect and prevent laundering of criminal proceeds.

Application: Review alerts in context; do not infer guilt.

### Analytical confidence

**Analytical confidence · Intelligence · Week 1**

Assessment of evidence quality and support for a judgment.

Application: Separate confidence from probability.

### Anomaly detection

**Anomaly detection · Machine learning · Week 8**

Identification of observations unusual relative to a defined baseline.

Application: Review outliers, not automatic guilt.

### API

**Application programming interface · Programming · Week 11**

A defined interface for software communication.

Application: Retrieve authorized public data.

### append

**List append method · Python · Week 1**

Adds one item to a list.

Application: Append a flagged ID.

### Argument

**Argument · Python · Week 2**

Value passed to a function.

Application: Pass 5000 as a classroom threshold.

### Balance sheet

**Balance sheet · Finance · Week 1**

Assets, liabilities and equity at a point in time.

Application: Do not confuse flow with balance.

### Beneficial ownership

**Beneficial ownership · Financial crime · Week 9**

The natural persons who ultimately own or control an entity under applicable definitions.

Application: Test a common-control hypothesis with records.

### Cash flow

**Cash flow · Finance · Week 4**

Cash inflows and outflows over a period.

Application: Compare cash receipts and payments.

### CDD

**Customer due diligence · Compliance · Week 1**

Risk-based understanding and verification of a customer relationship.

Application: Document expected business activity.

### Class imbalance

**Class imbalance · Machine learning · Week 5**

Unequal frequencies of target classes.

Application: Avoid relying on accuracy alone.

### Commit

**Git commit · Git · Week 1**

Recorded snapshot of tracked changes.

Application: Commit completed exercises.

### CSV

**Comma-separated values · Data · Week 1**

Tabular text format.

Application: Import rows with csv.DictReader.

### Data leakage

**Data leakage · Machine learning · Week 5**

Information unavailable at prediction time contaminating model development.

Application: Split before fitting preprocessing.

### Decimal

**Decimal arithmetic · Python · Week 2**

Base-ten arithmetic useful for exact monetary calculations.

Application: Parse money from strings.

### Dictionary

**Dictionary · Python · Week 1**

Mapping from unique keys to values.

Application: Store records keyed by transaction ID.

### EDA

**Exploratory data analysis · Data science · Week 4**

Inspect data distributions, patterns and quality before modeling.

Application: Plot transaction amounts.

### EDD

**Enhanced due diligence · Compliance · Week 1**

Additional scrutiny for higher-risk circumstances.

Application: Seek authorized corroboration.

### Edge

**Edge · Network analysis · Week 9**

Relationship connecting nodes.

Application: Represent a directed transfer.

### Entity resolution

**Entity resolution · Data engineering · Week 3**

Determining whether records refer to the same entity.

Application: Compare identifiers and aliases; retain uncertainty.

### ETL

**Extract, transform, load · Data engineering · Week 3**

Collect, prepare and store data.

Application: Keep source records unchanged.

### F1

**F1 score · Machine learning · Week 5**

Harmonic mean of precision and recall.

Application: Compare model trade-offs.

### False negative

**False negative · Machine learning · Week 5**

Predicted negative with a positive reference label.

Application: Estimate missed cases.

### False positive

**False positive · Machine learning · Week 5**

Predicted positive with a negative reference label.

Application: Account for review burden.

### Feature

**Feature · Machine learning · Week 5**

Input variable supplied to a model.

Application: Use amount and prior activity known at prediction time.

### Fetch

**Git fetch · Git · Week 1**

Retrieves remote references without changing working files.

Application: Inspect remote changes before pulling.

### Foreign key

**Foreign key · Databases · Week 12**

Reference to a key in another table.

Application: Link a transaction to an account.

### Function

**Function · Python · Week 2**

Reusable callable block of code.

Application: Define a transaction screening routine.

### Gross volume

**Gross volume · Finance · Week 1**

Sum of transfer amounts counted once per transaction.

Application: Avoid double-counting both sides.

### Hypothesis

**Hypothesis · Intelligence · Week 1**

Testable explanation of observed activity.

Application: Compare common ownership and routine commerce.

### Illicit finance

**Illicit finance · Financial crime · Week 1**

Financial activity connected to unlawful conduct.

Application: Distinguish allegations from evidence.

### Isolation forest

**Isolation forest · Machine learning · Week 8**

Anomaly method based on isolating observations.

Application: Validate unusual records with context.

### JOIN

**Join · Databases · Week 12**

Combines rows using a specified relationship.

Application: Check cardinality to avoid inflated totals.

### JSON

**JavaScript Object Notation · Data · Week 11**

Text format for objects, arrays and scalar values.

Application: Parse an offline API response.

### KYC

**Know Your Customer · Compliance · Week 1**

Processes for establishing customer identity and understanding the relationship.

Application: Compare verified account profile to activity.

### Label

**Label · Machine learning · Week 5**

Target used for supervised learning.

Application: Use synthetic adjudicated labels, not alert flags.

### List

**List · Python · Week 1**

Ordered mutable collection.

Application: Collect transaction IDs.

### Net flow

**Net flow · Finance · Week 1**

Receipts minus payments over a defined scope.

Application: Not a balance without complete records.

### NLP

**Natural language processing · Data science · Week 11**

Computational analysis of natural language.

Application: Extract candidate entities from messages.

### Node

**Node · Network analysis · Week 9**

Entity represented in a graph.

Application: Represent an account.

### OCR

**Optical character recognition · Data engineering · Week 11**

Conversion of visible text in images to machine-readable text.

Application: Verify extracted invoice amounts manually.

### OSINT

**Open-source intelligence · Intelligence · Week 11**

Systematic collection and evaluation of publicly available information.

Application: Check provenance of public filings.

### Parameter

**Parameter · Python · Week 2**

Name declared in a function definition.

Application: Use threshold as a parameter.

### PII

**Personally identifiable information · Privacy · Week 1**

Information that identifies or can help identify a person.

Application: Never commit real customer records.

### Precision

**Precision · Machine learning · Week 5**

True positives divided by predicted positives.

Application: Estimate review yield on held-out labels.

### Primary key

**Primary key · Databases · Week 12**

Unique row identifier in a table.

Application: Use transaction ID.

### Provenance

**Provenance · Intelligence · Week 1**

Record of source, collection and transformations.

Application: Document where evidence originated.

### Random forest

**Random forest · Machine learning · Week 7**

Ensemble of randomized decision trees.

Application: Compare to a baseline with held-out metrics.

### Rebase

**Git rebase · Git · Week 1**

Reapplies commits on another base.

Application: Use carefully for unpublished local work.

### Recall

**Recall · Machine learning · Week 5**

True positives divided by actual positives.

Application: Estimate coverage of known positives.

### Reconciliation

**Reconciliation · Finance · Week 3**

Comparing records or totals to explain differences.

Application: Match ledger entries to invoices.

### Regression

**Regression · Statistics · Week 6**

Modeling a numeric outcome from predictors.

Application: Estimate expected amount with uncertainty.

### return

**Return statement · Python · Week 2**

Ends a function and returns a value to its caller.

Application: Return a Boolean screening result.

### ROC

**Receiver operating characteristic · Machine learning · Week 5**

True-positive versus false-positive rate over thresholds.

Application: Use with precision-recall for rare classes.

### SAR

**Suspicious Activity Report · Compliance · Week 1**

A regulated report of qualifying suspicious activity; rules vary by jurisdiction.

Application: A classroom alert is not a filing decision.

### Scope

**Scope · Python · Week 2**

Region where a name is accessible.

Application: Keep counters local to functions.

### SHA-256

**Secure Hash Algorithm 256-bit · Evidence · Week 1**

Cryptographic digest used to compare file bytes.

Application: Detect changes; hash alone does not authenticate source.

### SQL

**Structured Query Language · Databases · Week 12**

Language for querying and managing relational data.

Application: Join transactions to account profiles.

### Transaction monitoring

**Transaction monitoring · Financial crime · Week 1**

Review of financial activity for indicators requiring attention.

Application: Compare amounts to a configurable rule.

### UTXO

**Unspent transaction output · Cryptocurrency · Week 10**

An output not yet spent in a UTXO-based ledger.

Application: Distinguish ledger outputs from account balances.

### Z-score

**Standard score · Statistics · Week 6**

Distance from mean measured in standard deviations.

Application: Check assumptions before interpreting.
