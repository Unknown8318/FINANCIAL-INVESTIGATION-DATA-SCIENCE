# programming

A function receives arguments and returns a value. Definition alone does not run it.

```mermaid
flowchart LR
 A[Transaction amount] --> C[screen function]
 B[Threshold] --> C
 C --> D{Amount meets threshold?}
 D -->|Yes| E[True]
 D -->|No| F[False]
```
