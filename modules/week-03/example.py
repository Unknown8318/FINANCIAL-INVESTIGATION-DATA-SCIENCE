import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

raw = pd.read_csv(DATA/"dirty_transactions.csv",dtype=str,keep_default_na=False)
work = raw.copy()
work["source_account"] = work["source_account"].str.strip().str.upper()
work["amount_usd"] = pd.to_numeric(work["amount_usd"],errors="coerce")
bad = work["amount_usd"].isna() | (work["amount_usd"] <= 0) | work["transaction_id"].duplicated(keep=False)
accepted = work.loc[~bad].copy()
rejected = work.loc[bad].copy()
accounts = pd.read_csv(DATA/"accounts.csv",dtype=str)
joined = accepted.merge(accounts,left_on="source_account",right_on="account_id",how="left",validate="many_to_one",indicator=True)
assert len(raw) == len(accepted)+len(rejected)
print("Raw:",len(raw),"Accepted:",len(accepted),"Rejected:",len(rejected))
print("Join coverage:",joined["_merge"].value_counts().to_dict())
