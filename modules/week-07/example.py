import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

df=pd.read_csv(DATA/"transactions.csv")
train=df[df.date<"2025-04-20"]
valid=df[(df.date>="2025-04-20")&(df.date<"2025-05-25")]
test=df[df.date>="2025-05-25"]
cols=["amount_usd","prior_count","channel"]
pre=ColumnTransformer([("channel",OneHotEncoder(handle_unknown="ignore"),["channel"])],remainder="passthrough")
model=make_pipeline(pre,RandomForestClassifier(n_estimators=100,min_samples_leaf=8,class_weight="balanced",random_state=42,n_jobs=1))
model.fit(train[cols],train.label)
for name,split in [("Validation",valid),("Test",test)]:
    score=model.predict_proba(split[cols])[:,1]
    print(name,"average precision",average_precision_score(split.label,score),"prevalence",split.label.mean())
