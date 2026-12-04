import sys
from collections import defaultdict
import pandas as pd
totals=defaultdict(int)
count=0
for chunk in pd.read_csv(sys.argv[1],usecols=["channel","amount_cents"],dtype={"amount_cents":"int64"},chunksize=25000):
    count+=len(chunk)
    for channel,value in chunk.groupby("channel").amount_cents.sum().items():
        totals[channel]+=int(value)
print("Rows",count,"Gross observed cents",sum(totals.values()),dict(totals))
