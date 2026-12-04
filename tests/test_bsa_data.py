import csv
import json
import unittest
from pathlib import Path
from collections import defaultdict

DATA=Path(__file__).resolve().parents[1]/"datasets"/"bsa"
def read(name):
    with (DATA/f"{name}.csv").open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

class BSADataTests(unittest.TestCase):
    def test_activity_and_wire_subset(self):
        rows=read("account_activity")
        accounts={r["account_id"]:r for r in read("accounts")}
        self.assertEqual(len(rows),2400)
        self.assertEqual(len({r["transaction_id"] for r in rows}),len(rows))
        self.assertTrue(all(int(r["amount_cents"])>0 and accounts[r["account_id"]]["institution_id"]==r["institution_id"] for r in rows))
        self.assertEqual(read("wire_transfers"),[r for r in rows if r["channel"]=="wire"])
    def test_report_links(self):
        tx={r["transaction_id"]:r for r in read("account_activity")}
        for kind in ["sar","ctr"]:
            reports={r["report_id"]:r for r in read(f"{kind}_reports")}
            sums=defaultdict(int)
            for link in read(f"{kind}_transactions"):
                self.assertIn(link["report_id"],reports)
                activity=tx[link["transaction_id"]]
                if kind=="ctr":
                    self.assertEqual(activity["channel"],"cash")
                sums[link["report_id"]]+=int(activity["amount_cents"])
            self.assertEqual(set(sums),set(reports))
            for k,r in reports.items():
                self.assertEqual(sums[k],int(r["reported_amount_cents"]))
                if kind=="ctr": self.assertGreater(sums[k],1000000)
    def test_narrative_ids(self):
        docs=[json.loads(line) for line in (DATA/"sar_narratives.jsonl").read_text(encoding="utf-8").splitlines()]
        reports=read("sar_reports")
        self.assertEqual(len(docs),len(reports))
        self.assertEqual({d["report_id"] for d in docs},{r["report_id"] for r in reports})
        self.assertTrue(all(d["synthetic"] for d in docs))
if __name__=="__main__":
    unittest.main()
