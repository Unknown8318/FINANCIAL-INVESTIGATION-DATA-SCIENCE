# network

Arrows show source to destination; reciprocal transfers alone do not prove circular movement of the same funds.

```mermaid
flowchart LR
 A[P001] -->|5000 USD| B[P003]
 B -->|7300 USD| A
 A -->|1200 USD| C[P002]
 C -->|200 USD| A
 C -->|300 USD| B
```
