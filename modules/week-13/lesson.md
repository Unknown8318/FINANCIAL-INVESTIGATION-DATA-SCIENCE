# Capstone investigation

## Investigation design

Define scope, authority, timeline and questions before analysis. Maintain an evidence register with raw file hashes and documented source limitations. Keep observations distinct from hypotheses and evaluate disconfirming evidence.

## Integrating methods

Reconcile transaction summaries and entity links; produce a timeline and directed network. Extract candidate claims from documents and verify them against originals. Models from synthetic data can be discussed as methodological demonstrations, not proof of this case.

## Defensible reporting

Write key judgments with confidence, cite transaction IDs and document evidence, provide alternative explanations and authorized collection requirements. Explain limitations and make the analysis reproducible with scripts, inputs and environment instructions.

## Visual workflow

```mermaid
flowchart LR
 A[Evidence register] --> B[Validated records]
 B --> C[Financial analysis]
 A --> D[Document claims]
 C --> E[Competing hypotheses]
 D --> E
 E --> F[Assessment and limitations]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

If analysis cannot be reproduced from the raw packet, record missing steps and rebuild the workflow. Never silently edit evidence.

## Reference

[Primary reading](https://www.fincen.gov/resources/advisories/overview/). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Write key judgments with confidence, cite transaction IDs and document evidence, provide alternative explanations and authorized collection requirements. Explain limitations and make the analysis reproducible with scripts, inputs and environment instructions.
