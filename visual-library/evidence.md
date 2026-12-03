# evidence

Hashing detects byte changes but does not independently prove authenticity.

```mermaid
flowchart LR
 A[Authorized source] --> B[Raw copy and SHA256]
 B --> C[Evidence register]
 B --> D[Working copy]
 D --> E[Analysis]
 E --> F[Report with source IDs]
```
