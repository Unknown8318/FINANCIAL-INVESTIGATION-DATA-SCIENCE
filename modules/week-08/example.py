import pandas as pd
from sklearn.ensemble import IsolationForest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

df=pd.read_csv(DATA/"transactions.csv")
train=df[df.date<"2025-05-01"]
later=df[df.date>="2025-05-01"].copy()
cols=["amount_usd","prior_count"]
model=IsolationForest(n_estimators=100,random_state=42,n_jobs=1).fit(train[cols])
later["unusualness"]=-model.score_samples(later[cols])
print(later.nlargest(10,"unusualness")[["transaction_id","amount_usd","prior_count","unusualness"]].to_string(index=False))
