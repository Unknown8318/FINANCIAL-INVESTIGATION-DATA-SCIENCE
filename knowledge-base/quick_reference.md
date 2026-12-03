# Quick reference

| Expression | Meaning |
|---|---|
| len(rows) | Number of rows |
| sum(amounts) | Gross volume |
| max(amounts), min(amounts) | Extremes; require nonempty data |
| sum(amounts) / len(amounts) | Mean; guard zero count |
| rows[0] | First record; guard empty list |
| row['amount'] | Dictionary key access |
| ids.append(id) | Append one item |
| def f(x): | Define a function |
| return x | Return a value |
| git status | Inspect working tree |
| git fetch origin | Fetch without editing working files |
| git pull --ff-only origin main | Fast-forward or refuse |
| git add path | Stage chosen changes |
| git commit -m 'message' | Record staged snapshot |
| git push origin main | Publish commits |

## Statistics
Mean = sum / count. Net flow = incoming − outgoing. Precision = TP / (TP + FP). Recall = TP / (TP + FN). F1 = 2 × precision × recall / (precision + recall). Undefined denominators must be handled explicitly.