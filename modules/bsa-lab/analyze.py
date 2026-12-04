import pandas as pd
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"/"bsa"

def read(name):
    return pd.read_csv(DATA/f"{name}.csv",dtype=str,keep_default_na=False)

def main():
    tx=read("account_activity")
    tx["amount_cents"]=pd.to_numeric(tx.amount_cents,errors="raise").astype("int64")
    accounts=read("accounts")
    assert tx.transaction_id.is_unique and accounts.account_id.is_unique
    assert (tx.amount_cents>0).all()
    joined=tx.merge(accounts,on=["account_id","institution_id"],validate="many_to_one",how="left",indicator=True)
    assert (joined["_merge"]=="both").all()
    print(joined.groupby(["channel","direction"]).amount_cents.agg(["count","sum"]))
    sar=read("sar_reports");ctr=read("ctr_reports")
    s=read("sar_transactions");c=read("ctr_transactions")
    a=set(s.transaction_id);b=set(c.transaction_id)
    assert a|b<=set(tx.transaction_id)
    print("SAR reports",sar.report_id.nunique(),"CTR reports",ctr.report_id.nunique())
    print("Distinct overlapping activity IDs",len(a&b))
    print("Distinct linked activity cents",tx.loc[tx.transaction_id.isin(a|b),"amount_cents"].sum())
if __name__=="__main__":
    main()
