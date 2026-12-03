# Python programming fundamentals

## Functions and return values

A function defines reusable behavior. Parameters are names in its definition; arguments are values supplied by the caller. A return statement ends the function and passes its result back. Printing displays a value but does not return that value. Keep screening decisions separate from presentation so tests can inspect them.

## Scope, modules and errors

Local names exist inside a function; avoid modifying global counters. Import reusable functions from a module. Use try/except only for errors you can handle; catch specific exceptions. Check empty datasets, missing keys and invalid amounts before computing averages.

## Exact money and testing

Store currency in integer minor units or Decimal parsed from strings; never silently mix currencies. Test equality at the threshold, amounts below it and empty lists. Use a main guard so imports do not execute a script automatically.

## Visual workflow

```mermaid
flowchart LR
 A[CSV rows] --> B[Parse and validate]
 B --> C[Reusable functions]
 C --> D[Return summaries]
 D --> E[Display report]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

If a function returns None unexpectedly, inspect return paths. A function that only prints returns None. If Decimal conversion fails, quarantine invalid records instead of silently assigning zero.

## Reference

[Primary reading](https://docs.python.org/3.10/tutorial/controlflow.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Store currency in integer minor units or Decimal parsed from strings; never silently mix currencies. Test equality at the threshold, amounts below it and empty lists. Use a main guard so imports do not execute a script automatically.
