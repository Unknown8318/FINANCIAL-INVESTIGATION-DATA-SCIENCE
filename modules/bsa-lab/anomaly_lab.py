import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import IsolationForest
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"/"bsa"

df=pd.read_csv(DATA/"account_activity.csv")
print(df.groupby(["channel","direction"]).amount_cents.agg(["count","median","std"]))
train=df[df.business_date<"2025-03-01"]
later=df[df.business_date>="2025-03-01"].copy()
cols=["channel","direction","amount_cents"]
pre=ColumnTransformer([("category",OneHotEncoder(handle_unknown="ignore"),["channel","direction"])],remainder="passthrough")
model=make_pipeline(pre,IsolationForest(n_estimators=100,random_state=42,n_jobs=1))
model.fit(train[cols])
later["unusualness"]=-model.score_samples(later[cols])
print(later.nlargest(10,"unusualness")[["transaction_id","channel","direction","amount_cents","unusualness"]].to_string(index=False))
