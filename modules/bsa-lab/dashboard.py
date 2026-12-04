import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"/"bsa"

tx=pd.read_csv(DATA/"account_activity.csv")
sar=pd.read_csv(DATA/"sar_reports.csv")
fig,axes=plt.subplots(1,2,figsize=(10,4))
(tx.groupby("channel").amount_cents.sum()/100).plot.bar(ax=axes[0],title="Observed account-side volume")
axes[0].set_ylabel("USD")
sar.groupby(sar.filing_date.str[:7]).report_id.nunique().plot.bar(ax=axes[1],title="Synthetic SAR filings")
axes[1].set_ylabel("Distinct reports, not crimes")
fig.tight_layout()
out=Path("outputs");out.mkdir(exist_ok=True)
fig.savefig(out/"bsa_dashboard.png",dpi=150)
plt.close(fig)
print(out/"bsa_dashboard.png")
