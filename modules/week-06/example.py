import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

df=pd.read_csv(DATA/"transactions.csv").sort_values(["date","transaction_id"])
train=df[df.date<"2025-05-01"]
test=df[df.date>="2025-05-01"]
x=["prior_count"]
model=LinearRegression().fit(train[x],train.amount_usd)
pred=model.predict(test[x])
baseline=[train.amount_usd.median()]*len(test)
print("Regression MAE",mean_absolute_error(test.amount_usd,pred))
print("Median baseline MAE",mean_absolute_error(test.amount_usd,baseline))
print("Test R2",r2_score(test.amount_usd,pred))
print("Training correlation",train[["prior_count","amount_usd"]].corr())
