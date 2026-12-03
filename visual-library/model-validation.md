# model validation

Split before fitting. Use validation to choose a model and an untouched test set for final evaluation.

```mermaid
flowchart TD
 A[Labeled data] --> B[Chronological split]
 B --> C[Train]
 B --> D[Validation]
 B --> E[Held out test]
 C --> F[Fit model and preprocessing]
 D --> G[Select model and threshold]
 F --> G
 G --> H[Freeze model]
 E --> I[Final evaluation]
 H --> I
```
