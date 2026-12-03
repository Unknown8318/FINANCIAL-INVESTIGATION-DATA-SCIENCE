import csv
import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

with sqlite3.connect(":memory:") as db:
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("CREATE TABLE accounts (id TEXT PRIMARY KEY, sector TEXT NOT NULL)")
    db.execute("CREATE TABLE transfers (id TEXT PRIMARY KEY, src TEXT REFERENCES accounts(id), dst TEXT REFERENCES accounts(id), amount INTEGER CHECK(amount>0))")
    with (DATA/"accounts.csv").open(newline="",encoding="utf-8") as f:
        db.executemany("INSERT INTO accounts VALUES (?,?)",[(r["account_id"],r["sector"]) for r in csv.DictReader(f)])
    with (DATA/"transactions.csv").open(newline="",encoding="utf-8") as f:
        db.executemany("INSERT INTO transfers VALUES (?,?,?,?)",[(r["transaction_id"],r["source_account"],r["destination_account"],int(r["amount_usd"])) for r in csv.DictReader(f)])
    for row in db.execute("SELECT a.sector, COUNT(*), SUM(t.amount) FROM transfers t JOIN accounts a ON a.id=t.src WHERE t.amount>=? GROUP BY a.sector",(5000,)):
        print(row)
    assert db.execute("SELECT COUNT(*) FROM transfers").fetchone()[0]==1200
