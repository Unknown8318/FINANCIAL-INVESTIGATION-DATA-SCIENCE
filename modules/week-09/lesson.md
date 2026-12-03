# Network and graph analytics

## Graph representation

Nodes represent entities or accounts; directed edges represent transfer direction. Aggregate repeated edges explicitly while retaining transaction IDs in source records. Weight can represent gross amount or count; distinguish them.

## Centrality and paths

In-degree/out-degree count unique directed neighbors; weighted degree sums weights. Betweenness measures a form of shortest-path brokerage under chosen assumptions. A path or cycle is a structural relationship, not proof the same money moved through it.

## Entity resolution and visualization

Link verified identifiers and record candidate matches separately. Use edge labels, direction arrows and a legend. Do not treat co-occurrence as ownership or identity. Document missing accounts, dates and incomplete coverage.

## Visual workflow

```mermaid
flowchart LR
 A[CASE-A] -->|5000| C[CASE-C]
 C -->|7300| A
 A -->|1200| B[CASE-B]
 B -->|200| A
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

A DiGraph holds one edge per ordered pair; adding another without accumulation overwrites attributes. Use aggregation or MultiDiGraph intentionally.

## Reference

[Primary reading](https://networkx.org/documentation/stable/tutorial.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Link verified identifiers and record candidate matches separately. Use edge labels, direction arrows and a legend. Do not treat co-occurrence as ownership or identity. Document missing accounts, dates and incomplete coverage.
