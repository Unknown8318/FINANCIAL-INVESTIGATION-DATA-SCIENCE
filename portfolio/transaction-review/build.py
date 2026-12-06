"""Build reproducible SQLite exports from the bundled synthetic BSA fixture."""
import argparse
import csv
import sqlite3
from decimal import Decimal, DecimalException
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "datasets" / "bsa"
TABLES = {
    "subjects": ("subjects.csv", ("subject_id", "sector")),
    "accounts": ("accounts.csv", ("account_id", "subject_id", "institution_id")),
    "activity": ("account_activity.csv", (
        "transaction_id", "business_date", "account_id", "institution_id",
        "channel", "direction", "amount_cents")),
    "sar_links": ("sar_transactions.csv", ("report_id", "transaction_id")),
}
SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE subjects(subject_id TEXT PRIMARY KEY, sector TEXT NOT NULL);
CREATE TABLE accounts(account_id TEXT PRIMARY KEY, subject_id TEXT NOT NULL
 REFERENCES subjects(subject_id), institution_id TEXT NOT NULL,
 UNIQUE(account_id,institution_id));
CREATE TABLE activity(transaction_id TEXT PRIMARY KEY, business_date TEXT NOT NULL,
 account_id TEXT NOT NULL, institution_id TEXT NOT NULL, channel TEXT NOT NULL,
 direction TEXT NOT NULL, amount_cents INTEGER NOT NULL CHECK(amount_cents > 0),
 FOREIGN KEY(account_id,institution_id) REFERENCES accounts(account_id,institution_id));
CREATE TABLE sar_links(report_id TEXT NOT NULL, transaction_id TEXT NOT NULL
 REFERENCES activity(transaction_id), PRIMARY KEY(report_id,transaction_id));
"""


def load_sources(db, source):
    db.executescript(SCHEMA)
    for table, (filename, columns) in TABLES.items():
        with (source / filename).open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if not set(columns).issubset(reader.fieldnames or ()):
                raise ValueError(f"Missing required columns in {filename}")
            rows = [
                tuple(int(row[key]) if key == "amount_cents" else row[key] for key in columns)
                for row in reader
            ]
        if not rows and table != "sar_links":
            raise ValueError(f"No source rows in {filename}")
        placeholders = ",".join("?" for _ in columns)
        db.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)


def export(db, query, path):
    cursor = db.execute(query)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([column[0] for column in cursor.description])
        writer.writerows(cursor)


def signature(db, table):
    return db.execute(f"SELECT COUNT(*), SUM(amount_cents) FROM {table}").fetchone()


def run(source, output, threshold_cents):
    if not isinstance(threshold_cents, int) or not 0 <= threshold_cents < 2**63:
        raise ValueError("Threshold must be a nonnegative integer number of cents")
    with sqlite3.connect(":memory:") as db:
        load_sources(db, source)
        sql = (HERE / "activity_review.sql").read_text(encoding="utf-8").strip().rstrip(";")
        db.execute("CREATE TABLE activity_review AS " + sql, (threshold_cents,))
        count, cents = signature(db, "activity")
        if (count, cents) != signature(db, "activity_review"):
            raise ValueError("Join changed the activity row count or gross cents")
        distinct = db.execute("SELECT COUNT(DISTINCT transaction_id) FROM activity_review").fetchone()[0]
        if distinct != count:
            raise ValueError("Duplicate activity IDs after enrichment")
        queued, queued_cents, linked, overlap = db.execute("""
            SELECT SUM(review_flag), SUM(review_flag * amount_cents),
                   SUM(simulated_sar_report_count > 0),
                   SUM(review_flag * (simulated_sar_report_count > 0))
            FROM activity_review
        """).fetchone()
        output.mkdir(parents=True, exist_ok=True)
        export(db, "SELECT * FROM activity_review ORDER BY business_date, transaction_id",
               output / "activity_review.csv")
        export(db, (HERE / "daily_channel_summary.sql").read_text(encoding="utf-8"),
               output / "daily_channel_summary.csv")
        export(db, """SELECT * FROM activity_review WHERE review_flag = 1
                   ORDER BY amount_cents DESC, business_date, transaction_id""",
               output / "review_queue.csv")
    return count, cents, queued, queued_cents, linked, overlap


def parse_threshold(value):
    try:
        scaled = Decimal(value) * 100
        if scaled.is_finite() and 0 <= scaled < 2**63 and scaled == scaled.to_integral_value():
            return int(scaled)
    except (DecimalException, OverflowError):
        pass
    raise argparse.ArgumentTypeError("enter a nonnegative USD amount with at most two decimals")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--threshold-usd", type=parse_threshold, default=500_000)
    args = parser.parse_args()
    count, cents, queued, queued_cents, linked, overlap = run(
        args.source, args.output, args.threshold_usd)
    print(f"Observations: {count:,}; gross account-side volume: ${cents / 100:,.2f}")
    print(f"Queue: {queued:,} ({queued / count:.2%}); queued volume: "
          f"${queued_cents / 100:,.2f} ({queued_cents / cents:.2%})")
    print(f"Distinct simulated SAR-linked observations: {linked:,}; overlap with queue: {overlap:,}")


if __name__ == "__main__":
    main()
