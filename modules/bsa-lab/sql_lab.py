import sqlite3
import csv
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"/"bsa"

TABLES=["subjects","accounts","account_activity","sar_reports","sar_subjects","sar_transactions","ctr_reports","ctr_transactions"]
def load(db):
    for table in TABLES:
        with (DATA/f"{table}.csv").open(newline="",encoding="utf-8") as f:
            reader=csv.reader(f)
            header=next(reader)
            schema=", ".join(f'"{c}" '+("INTEGER" if c.endswith("_cents") else "TEXT") for c in header)
            db.execute(f"CREATE TABLE {table} ({schema})")
            db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in header)})",reader)
def main():
    with sqlite3.connect(":memory:") as db:
        load(db)
        sql=(Path(__file__).parent/"sql"/"analysis.sql").read_text(encoding="utf-8")
        for query in sql.split(";"):
            if query.strip():
                cursor=db.execute(query)
                if cursor.description:
                    print([c[0] for c in cursor.description])
                    for row in cursor: print(row)
if __name__=="__main__":
    main()
