import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

df=pd.read_csv(DATA/"transactions.csv",parse_dates=["date"])
print(df["amount_usd"].describe())
print(df.groupby("channel")["amount_usd"].agg(["count","sum","median"]))
fig, ax=plt.subplots()
ax.hist(df["amount_usd"],bins=25)
ax.set(xlabel="Amount (whole USD)",ylabel="Transaction count",title="Synthetic transaction distribution")
out=Path("week04_histogram.png")
fig.savefig(out,dpi=140,bbox_inches="tight")
plt.close(fig)
print("Saved",out)
