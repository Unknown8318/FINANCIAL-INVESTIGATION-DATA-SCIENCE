import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

df=pd.read_csv(DATA/"transactions.csv").sort_values(["date","transaction_id"])
train=df[df.date<"2025-04-20"]
valid=df[(df.date>="2025-04-20")&(df.date<"2025-05-25")]
test=df[df.date>="2025-05-25"]
features=["amount_usd","prior_count"]
model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,class_weight="balanced",random_state=42))
model.fit(train[features],train.label)
print("Validation at fixed 0.5 threshold")
print(classification_report(valid.label,model.predict(valid[features]),zero_division=0))
pred=model.predict(test[features])
print("Held-out confusion matrix",confusion_matrix(test.label,pred,labels=[0,1]))
print(classification_report(test.label,pred,zero_division=0))
print("All-negative baseline accuracy:",(test.label==0).mean())
