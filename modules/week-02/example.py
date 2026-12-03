import csv
from decimal import Decimal
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

def screen(amount, threshold):
    return amount >= threshold

def summarize(rows, threshold):
    amounts = [Decimal(r["amount_usd"]) for r in rows]
    flagged = [a for a in amounts if screen(a, threshold)]
    return {"count":len(amounts), "volume":sum(amounts,Decimal(0)), "flagged_count":len(flagged), "flagged_volume":sum(flagged,Decimal(0))}

if __name__ == "__main__":
    with (CASE/"case_transactions.csv").open(newline="",encoding="utf-8") as f:
        result = summarize(list(csv.DictReader(f)), Decimal("5000"))
    print(result)
    assert screen(Decimal("5000"), Decimal("5000"))
    assert summarize([], Decimal("5000"))["count"] == 0
