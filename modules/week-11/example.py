import json
import re
import hashlib
from email import policy
from email.parser import BytesParser
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

api=json.loads((DATA/"api_response.json").read_text(encoding="utf-8"))
print("Registry rows",len(api["results"]))
invoice=CASE/"invoice.txt"
text=invoice.read_text(encoding="utf-8")
print("Invoice candidate IDs",re.findall(r"\bINV-\d+\b",text))
print("SHA256",hashlib.sha256(invoice.read_bytes()).hexdigest())
with (CASE/"email.eml").open("rb") as f:
    msg=BytesParser(policy=policy.default).parse(f)
print("Email subject:",msg["Subject"])
print("Message ID:",msg["Message-ID"])
