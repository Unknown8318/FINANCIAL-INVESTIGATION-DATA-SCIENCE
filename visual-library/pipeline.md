# pipeline

Keep raw inputs unchanged. Validate and document transformations before analysis.

```mermaid
flowchart LR
 A[CSV] --> D[Extract]
 B[JSON] --> D
 C[Documents] --> D
 D --> E[Validate and clean]
 E --> F[Store processed data]
 F --> G[Analyze and report]
```
