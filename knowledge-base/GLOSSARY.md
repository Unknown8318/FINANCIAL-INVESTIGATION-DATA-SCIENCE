# FIDSDP glossary

Original learner terminology: [Core Financial Investigation Terms](../Core%20Financial%20Investigation%20Terms.md). Definitions are instructional summaries, not legal advice. Related reading links provide context rather than verbatim definitions.

### AML

**Anti-money laundering · Financial crime · Week 1**

Controls intended to detect and prevent laundering of criminal proceeds.

Application: Review alerts in context; do not infer guilt.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Analytical confidence

**Analytical confidence · Intelligence · Week 1**

Assessment of evidence quality and support for a judgment.

Application: Separate confidence from probability.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Anomaly detection

**Anomaly detection · Machine learning · Week 8**

Identification of observations unusual relative to a defined baseline.

Application: Review outliers, not automatic guilt.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### API

**Application programming interface · Programming · Week 11**

A defined interface for software communication.

Application: Retrieve authorized public data.

[Related reading](https://docs.python.org/3.10/library/urllib.request.html)

### append

**List append method · Python · Week 1**

Adds one item to a list.

Application: Append a flagged ID.

[Related reading](https://docs.python.org/3.10/tutorial/)

### Argument

**Argument · Python · Week 2**

Value passed to a function.

Application: Pass 5000 as a classroom threshold.

[Related reading](https://docs.python.org/3.10/tutorial/)

### Balance sheet

**Balance sheet · Finance · Week 1**

Assets, liabilities and equity at a point in time.

Application: Do not confuse flow with balance.

[Related reading](https://www.sec.gov/search-filings)

### Beneficial ownership

**Beneficial ownership · Financial crime · Week 9**

The natural persons who ultimately own or control an entity under applicable definitions.

Application: Test a common-control hypothesis with records.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Cash flow

**Cash flow · Finance · Week 4**

Cash inflows and outflows over a period.

Application: Compare cash receipts and payments.

[Related reading](https://www.sec.gov/search-filings)

### CDD

**Customer due diligence · Compliance · Week 1**

Risk-based understanding and verification of a customer relationship.

Application: Document expected business activity.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Class imbalance

**Class imbalance · Machine learning · Week 5**

Unequal frequencies of target classes.

Application: Avoid relying on accuracy alone.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Commit

**Git commit · Git · Week 1**

Recorded snapshot of tracked changes.

Application: Commit completed exercises.

[Related reading](https://git-scm.com/docs)

### CSV

**Comma-separated values · Data · Week 1**

Tabular text format.

Application: Import rows with csv.DictReader.

[Related reading](https://docs.python.org/3.10/library/csv.html)

### Data leakage

**Data leakage · Machine learning · Week 5**

Information unavailable at prediction time contaminating model development.

Application: Split before fitting preprocessing.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Decimal

**Decimal arithmetic · Python · Week 2**

Base-ten arithmetic useful for exact monetary calculations.

Application: Parse money from strings.

[Related reading](https://docs.python.org/3.10/library/decimal.html)

### Dictionary

**Dictionary · Python · Week 1**

Mapping from unique keys to values.

Application: Store records keyed by transaction ID.

[Related reading](https://docs.python.org/3.10/tutorial/)

### EDA

**Exploratory data analysis · Data science · Week 4**

Inspect data distributions, patterns and quality before modeling.

Application: Plot transaction amounts.

[Related reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

### EDD

**Enhanced due diligence · Compliance · Week 1**

Additional scrutiny for higher-risk circumstances.

Application: Seek authorized corroboration.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Edge

**Edge · Network analysis · Week 9**

Relationship connecting nodes.

Application: Represent a directed transfer.

[Related reading](https://networkx.org/documentation/stable/tutorial.html)

### Entity resolution

**Entity resolution · Data engineering · Week 3**

Determining whether records refer to the same entity.

Application: Compare identifiers and aliases; retain uncertainty.

[Related reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

### ETL

**Extract, transform, load · Data engineering · Week 3**

Collect, prepare and store data.

Application: Keep source records unchanged.

[Related reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

### F1

**F1 score · Machine learning · Week 5**

Harmonic mean of precision and recall.

Application: Compare model trade-offs.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### False negative

**False negative · Machine learning · Week 5**

Predicted negative with a positive reference label.

Application: Estimate missed cases.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### False positive

**False positive · Machine learning · Week 5**

Predicted positive with a negative reference label.

Application: Account for review burden.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Feature

**Feature · Machine learning · Week 5**

Input variable supplied to a model.

Application: Use amount and prior activity known at prediction time.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Fetch

**Git fetch · Git · Week 1**

Retrieves remote references without changing working files.

Application: Inspect remote changes before pulling.

[Related reading](https://git-scm.com/docs)

### Foreign key

**Foreign key · Databases · Week 12**

Reference to a key in another table.

Application: Link a transaction to an account.

[Related reading](https://docs.python.org/3.10/library/sqlite3.html)

### Function

**Function · Python · Week 2**

Reusable callable block of code.

Application: Define a transaction screening routine.

[Related reading](https://docs.python.org/3.10/tutorial/)

### Gross volume

**Gross volume · Finance · Week 1**

Sum of transfer amounts counted once per transaction.

Application: Avoid double-counting both sides.

[Related reading](https://www.sec.gov/search-filings)

### Hypothesis

**Hypothesis · Intelligence · Week 1**

Testable explanation of observed activity.

Application: Compare common ownership and routine commerce.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Illicit finance

**Illicit finance · Financial crime · Week 1**

Financial activity connected to unlawful conduct.

Application: Distinguish allegations from evidence.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Isolation forest

**Isolation forest · Machine learning · Week 8**

Anomaly method based on isolating observations.

Application: Validate unusual records with context.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### JOIN

**Join · Databases · Week 12**

Combines rows using a specified relationship.

Application: Check cardinality to avoid inflated totals.

[Related reading](https://docs.python.org/3.10/library/sqlite3.html)

### JSON

**JavaScript Object Notation · Data · Week 11**

Text format for objects, arrays and scalar values.

Application: Parse an offline API response.

[Related reading](https://docs.python.org/3.10/library/json.html)

### KYC

**Know Your Customer · Compliance · Week 1**

Processes for establishing customer identity and understanding the relationship.

Application: Compare verified account profile to activity.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Label

**Label · Machine learning · Week 5**

Target used for supervised learning.

Application: Use synthetic adjudicated labels, not alert flags.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### List

**List · Python · Week 1**

Ordered mutable collection.

Application: Collect transaction IDs.

[Related reading](https://docs.python.org/3.10/tutorial/)

### Net flow

**Net flow · Finance · Week 1**

Receipts minus payments over a defined scope.

Application: Not a balance without complete records.

[Related reading](https://www.sec.gov/search-filings)

### NLP

**Natural language processing · Data science · Week 11**

Computational analysis of natural language.

Application: Extract candidate entities from messages.

[Related reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

### Node

**Node · Network analysis · Week 9**

Entity represented in a graph.

Application: Represent an account.

[Related reading](https://networkx.org/documentation/stable/tutorial.html)

### OCR

**Optical character recognition · Data engineering · Week 11**

Conversion of visible text in images to machine-readable text.

Application: Verify extracted invoice amounts manually.

[Related reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

### OSINT

**Open-source intelligence · Intelligence · Week 11**

Systematic collection and evaluation of publicly available information.

Application: Check provenance of public filings.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Parameter

**Parameter · Python · Week 2**

Name declared in a function definition.

Application: Use threshold as a parameter.

[Related reading](https://docs.python.org/3.10/tutorial/)

### PII

**Personally identifiable information · Privacy · Week 1**

Information that identifies or can help identify a person.

Application: Never commit real customer records.

[Related reading](https://www.consumerfinance.gov/complaint/data-use/)

### Precision

**Precision · Machine learning · Week 5**

True positives divided by predicted positives.

Application: Estimate review yield on held-out labels.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Primary key

**Primary key · Databases · Week 12**

Unique row identifier in a table.

Application: Use transaction ID.

[Related reading](https://docs.python.org/3.10/library/sqlite3.html)

### Provenance

**Provenance · Intelligence · Week 1**

Record of source, collection and transformations.

Application: Document where evidence originated.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Random forest

**Random forest · Machine learning · Week 7**

Ensemble of randomized decision trees.

Application: Compare to a baseline with held-out metrics.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Rebase

**Git rebase · Git · Week 1**

Reapplies commits on another base.

Application: Use carefully for unpublished local work.

[Related reading](https://git-scm.com/docs)

### Recall

**Recall · Machine learning · Week 5**

True positives divided by actual positives.

Application: Estimate coverage of known positives.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### Reconciliation

**Reconciliation · Finance · Week 3**

Comparing records or totals to explain differences.

Application: Match ledger entries to invoices.

[Related reading](https://www.sec.gov/search-filings)

### Regression

**Regression · Statistics · Week 6**

Modeling a numeric outcome from predictors.

Application: Estimate expected amount with uncertainty.

[Related reading](https://docs.python.org/3.10/library/statistics.html)

### return

**Return statement · Python · Week 2**

Ends a function and returns a value to its caller.

Application: Return a Boolean screening result.

[Related reading](https://docs.python.org/3.10/tutorial/)

### ROC

**Receiver operating characteristic · Machine learning · Week 5**

True-positive versus false-positive rate over thresholds.

Application: Use with precision-recall for rare classes.

[Related reading](https://scikit-learn.org/stable/user_guide.html)

### SAR

**Suspicious Activity Report · Compliance · Week 1**

A regulated report of qualifying suspicious activity; rules vary by jurisdiction.

Application: A classroom alert is not a filing decision.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### Scope

**Scope · Python · Week 2**

Region where a name is accessible.

Application: Keep counters local to functions.

[Related reading](https://docs.python.org/3.10/tutorial/)

### SHA-256

**Secure Hash Algorithm 256-bit · Evidence · Week 1**

Cryptographic digest used to compare file bytes.

Application: Detect changes; hash alone does not authenticate source.

[Related reading](https://docs.python.org/3.10/library/hashlib.html)

### SQL

**Structured Query Language · Databases · Week 12**

Language for querying and managing relational data.

Application: Join transactions to account profiles.

[Related reading](https://docs.python.org/3.10/library/sqlite3.html)

### Transaction monitoring

**Transaction monitoring · Financial crime · Week 1**

Review of financial activity for indicators requiring attention.

Application: Compare amounts to a configurable rule.

[Related reading](https://www.fincen.gov/resources/advisories/overview/)

### UTXO

**Unspent transaction output · Cryptocurrency · Week 10**

An output not yet spent in a UTXO-based ledger.

Application: Distinguish ledger outputs from account balances.

[Related reading](https://developer.bitcoin.org/devguide/transactions.html)

### Z-score

**Standard score · Statistics · Week 6**

Distance from mean measured in standard deviations.

Application: Check assumptions before interpreting.

[Related reading](https://docs.python.org/3.10/library/statistics.html)

## BSA and data-platform additions

### BSA

**Bank Secrecy Act · Compliance · Week 1**

US statutory framework for financial reporting and recordkeeping.

Application: Distinguish reports from underlying activity.

[Related reading](https://www.fincen.gov/about-fincen/fincen-year-review)

### CTR

**Currency Transaction Report · Compliance · Week 1**

Report of qualifying currency activity under applicable requirements.

Application: Analyze cash activity and distinct reports separately.

[Related reading](https://www.fincen.gov/resources/frequently-asked-questions-regarding-fincen-currency-transaction-report-ctr)

### FinCEN

**Financial Crimes Enforcement Network · Compliance · Week 1**

US Treasury bureau administering BSA reporting and financial intelligence functions.

Application: Consult official guidance and public aggregate statistics.

[Related reading](https://www.fincen.gov/)

### CTE

**Common table expression · Databases · Week 12**

Named query result scoped to one SQL statement.

Application: Deduplicate linked observations before aggregating.

[Related reading](https://www.postgresql.org/docs/current/queries-with.html)

### TF-IDF

**Term frequency–inverse document frequency · Data science · Week 11**

Text weighting based on frequency and rarity across documents.

Application: Retrieve fictional SAR narratives.

[Related reading](https://scikit-learn.org/stable/modules/feature_extraction.html)

### Parquet

**Apache Parquet · Data engineering · Week 12**

Column-oriented analytical file format.

Application: Store partitioned data.

[Related reading](https://parquet.apache.org/)

### Spark

**Apache Spark · Data engineering · Week 12**

Distributed processing engine supporting SQL and DataFrames.

Application: Practice local large-scale aggregation.

[Related reading](https://spark.apache.org/docs/latest/)

### Hive

**Apache Hive · Data engineering · Week 12**

SQL-oriented data warehouse technology.

Application: Learn table and partition concepts.

[Related reading](https://hive.apache.org/docs/latest/language/languagemanual/)
