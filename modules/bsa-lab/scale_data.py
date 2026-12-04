import argparse
import csv
import random
from datetime import date,timedelta
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("--rows",type=int,default=100000)
p.add_argument("--output",type=Path,default=Path("outputs/bsa-scale.csv"))
a=p.parse_args()
if a.rows<1: p.error("rows must be positive")
a.output.parent.mkdir(parents=True,exist_ok=True)
rng=random.Random(42)
with a.output.open("x",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["transaction_id","business_date","channel","direction","amount_cents"])
    for i in range(a.rows):
        w.writerow([f"SCALE{i:09}",(date(2025,1,1)+timedelta(days=i*365//a.rows)).isoformat(),rng.choice(["cash","wire","ach","card"]),rng.choice(["in","out"]),100*rng.randint(100,16000)])
print(a.output,a.rows)
