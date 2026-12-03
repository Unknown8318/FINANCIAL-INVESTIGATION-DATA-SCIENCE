import csv
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"datasets"/"sample"

def read_csv(path):
    with path.open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

class DataTests(unittest.TestCase):
    def test_transactions(self):
        rows=read_csv(DATA/"transactions.csv")
        accounts={r["account_id"] for r in read_csv(DATA/"accounts.csv")}
        self.assertEqual(len(rows),1200)
        self.assertEqual(len({r["transaction_id"] for r in rows}),len(rows))
        self.assertTrue(all(int(r["amount_usd"])>0 for r in rows))
        self.assertTrue(all(r["source_account"] in accounts and r["destination_account"] in accounts for r in rows))
        self.assertEqual({r["label"] for r in rows},{"0","1"})
    def test_dirty_data(self):
        rows=read_csv(DATA/"dirty_transactions.csv")
        self.assertEqual(len(rows),101)
        self.assertLess(len({r["transaction_id"] for r in rows}),len(rows))
        self.assertTrue(any(not r["amount_usd"].isdigit() for r in rows))
    def test_original_week_one(self):
        rows=read_csv(ROOT/"modules"/"week-01"/"data"/"practice_transactions.csv")
        self.assertEqual(sum(int(r["amount_usd"]) for r in rows),14000)
        self.assertEqual(sum(int(r["amount_usd"])>=5000 for r in rows),2)

if __name__=="__main__":
    unittest.main()
