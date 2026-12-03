# Cryptocurrency investigation

## Ledger foundations

A public blockchain records protocol-specific events. Bitcoin uses UTXOs; an input consumes a prior output and a transaction creates new outputs. Other chains use account balances and contract events. Addresses are not automatically individuals.

## Transaction arithmetic

In the simplified UTXO example, fee equals total inputs minus total outputs. A change output is a hypothesis unless supported by wallet information. Use integer smallest units and avoid floating-point currency arithmetic.

## Attribution and limitations

Trace observed ledger links without assuming ownership, real-world identity or illicit purpose. Exchange deposit addresses and shared services complicate attribution. Collect only authorized public records; do not attempt to access wallets or secrets.

## Visual workflow

```mermaid
flowchart LR
 A[Prior output] --> B[Transaction inputs]
 B --> C[New output 1]
 B --> D[New output 2]
 B --> E[Fee difference]
```

Read left to right; each step represents a distinct processing or reasoning stage. See [visual library](../../visual-library/README.md).

## Worked example

Open [example.py](example.py). Read each line and predict the output before running. Compare observed results with your prediction and record discrepancies.

## Troubleshooting

Negative fees in this simple fixture signal inconsistent input data. Real transaction parsing requires protocol-aware handling, including coinbase transactions.

## Reference

[Primary reading](https://developer.bitcoin.org/devguide/transactions.html). See the central [reference library](../../references/README.md) for related materials.

## Key takeaway

Trace observed ledger links without assuming ownership, real-world identity or illicit purpose. Exchange deposit addresses and shared services complicate attribution. Collect only authorized public records; do not attempt to access wallets or secrets.
