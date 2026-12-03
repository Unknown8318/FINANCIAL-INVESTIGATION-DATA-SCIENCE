# SQL, databases and deployment

## Relational design

Tables organize records with primary keys and foreign keys. A transaction references source and destination accounts. Constraints reject invalid rows. Normalize recurring entity information and avoid duplicating it in every row.

## SQL and joins

SELECT retrieves rows; WHERE filters; GROUP BY aggregates; JOIN combines related tables. Parameterized queries protect values from injection. Verify join cardinality and reconcile counts. Use transactions for atomic database updates.

## Deployment and testing

Separate data layer, analysis and presentation. A local database is not an access-controlled production system. A dashboard must restrict sensitive data and handle errors; log version and inputs. Use unit tests and reproducible environment instructions.

## Visual workflow

```mermaid
flowchart LR
 A[Validated CSV] --> B[SQLite tables]
 B --> C[Parameterized query]
 C --> D[Summary report]
 D --> E[Local application]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

IntegrityError indicates a violated constraint; inspect the input and do not bypass foreign-key checks to force data into the database.

## Reference

[Primary reading](https://docs.python.org/3.10/library/sqlite3.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Separate data layer, analysis and presentation. A local database is not an access-controlled production system. A dashboard must restrict sensitive data and handle errors; log version and inputs. Use unit tests and reproducible environment instructions.
