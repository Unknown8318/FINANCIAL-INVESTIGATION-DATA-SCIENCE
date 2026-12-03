# Data cleaning and engineering

## Schema and data validation

A schema defines column names, types and constraints. Account IDs are strings, not numbers; dates need a consistent timezone policy; money requires exact units. Preserve raw records. Use explicit missing-value handling rather than replacing unknown amounts with zero.

## pandas and deduplication

DataFrames organize columns and rows. read_csv imports a table; to_numeric(errors='coerce') marks invalid values. Duplicates with conflicting content require review; dropping duplicates blindly can hide evidence. Normalize IDs while retaining raw values and count all rejected records.

## Entity resolution and joins

Exact joins depend on reliable keys. Use merge(validate='many_to_one') for account lookup; unexpected cardinality may inflate totals. Fuzzy matches are candidate links, not established identity. Reconcile input, accepted and rejected counts.

## Visual workflow

```mermaid
flowchart LR
 A[Immutable CSV] --> B[Normalize identifiers]
 B --> C[Validate types and keys]
 C --> D[Accepted rows]
 C --> E[Quarantine]
 D --> F[Reconcile counts and join]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

A merge validation error signals duplicate lookup keys. Inspect duplicates rather than disabling validation. NaN means missing, not zero.

## Reference

[Primary reading](https://pandas.pydata.org/docs/getting_started/intro_tutorials/). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Exact joins depend on reliable keys. Use merge(validate='many_to_one') for account lookup; unexpected cardinality may inflate totals. Fuzzy matches are candidate links, not established identity. Reconcile input, accepted and rejected counts.
