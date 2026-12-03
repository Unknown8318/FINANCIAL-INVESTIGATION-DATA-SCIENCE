import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

ledger=json.loads((DATA/"ledger.json").read_text(encoding="utf-8"))
for tx in ledger["transactions"]:
    incoming=sum(x["value"] for x in tx["inputs"])
    outgoing=sum(x["value"] for x in tx["outputs"])
    fee=incoming-outgoing
    if fee<0:
        raise ValueError("Invalid synthetic transaction")
    print(tx["txid"],"inputs",incoming,"outputs",outgoing,"fee",fee,ledger["unit"])
