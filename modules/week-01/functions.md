# Lesson 1.2E — Functions

A function is reusable code. Define with `def`, call by name with arguments, and use `return` to give a result back. Parameters are the names in the definition. A local variable belongs to that function. Printing is different from returning.

```python
def meets_threshold(amount, threshold):
    return amount >= threshold

print(meets_threshold(5000, 5000))
```

```mermaid
flowchart LR
 A[Arguments] --> B[Function body]
 B --> C[Return value]
```

## Exercises
A. In `PracticalExercises/lesson_1_2e_a.py`, define screen_transaction(transaction_id, amount, threshold) to print the ID, formatted amount, and review result. Test P001/1200, P003/5000, P005/7300 at threshold 5000.
B. Write a function returning Boolean rather than printing. Test equality and below threshold.
C. Explain local scope; use a local counter and return it.
D. Refactor the CSV screening exercise into load, screen, summarize and report functions; guard missing or zero amounts. Keep original work intact.

See [Python tutorial](https://docs.python.org/3.10/tutorial/controlflow.html) and [Week 2](../week-02/README.md).