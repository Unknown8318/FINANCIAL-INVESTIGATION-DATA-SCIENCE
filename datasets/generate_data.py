"""Deterministic synthetic training data. No real people, companies or accounts.
Run from any directory: python datasets/generate_data.py --rows 10000
Writes a fresh output directory only; refuses to overwrite an existing dataset.
"""
import argparse
import csv
import hashlib
import json
import random
from datetime import date, timedelta
from pathlib import Path

def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def generate(output, count, seed=8318):
    output.mkdir(parents=True, exist_ok=False)
    rng = random.Random(seed)
    accounts = [{"account_id": f"A{i:03}", "entity_id": f"E{i//2:03}", "sector": ["retail", "logistics", "services"][i%3]} for i in range(60)]
    write_csv(output/"accounts.csv", list(accounts[0]), accounts)
    rows = []
    for i in range(count):
        day = date(2025,1,1) + timedelta(days=i*180//count)
        source, destination = rng.sample(accounts, 2)
        # Synthetic class, deliberately overlapping distributions.
        label = int(rng.random() < .08)
        amount = rng.randint(80, 10000) + (rng.randint(0, 4000) if label else 0)
        prior_count = rng.randint(0, 40) + (rng.randint(0, 8) if label else 0)
        rows.append(dict(transaction_id=f"T{i:07}", date=day.isoformat(), source_account=source["account_id"], destination_account=destination["account_id"], amount_usd=amount, prior_count=prior_count, channel=rng.choice(["wire","card","ach"]), label=label))
    write_csv(output/"transactions.csv", list(rows[0]), rows)
    dirty = [{k:v for k,v in r.items() if k!="label"} for r in rows[:min(100,count)]]
    dirty.append(dict(dirty[0]))
    dirty[0]["amount_usd"] = ""
    if len(dirty)>2:
        dirty[1]["source_account"] = " " + dirty[1]["source_account"].lower() + " "
        dirty[2]["amount_usd"] = "invalid"
    write_csv(output/"dirty_transactions.csv", list(dirty[0]), dirty)
    (output/"manifest.json").write_text(json.dumps({"synthetic":True,"seed":seed,"rows":count,"sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in output.glob("*.csv")}},indent=2),encoding="utf-8")

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--rows",type=int,default=10000)
    parser.add_argument("--seed",type=int,default=8318)
    parser.add_argument("--output",type=Path,default=Path("generated-training-data"))
    args=parser.parse_args()
    if args.rows < 1:
        parser.error("rows must be positive")
    generate(args.output,args.rows,args.seed)
