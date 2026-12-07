"""CSV validation and integer-cent metrics for the synthetic review dashboard."""

import csv
from dataclasses import dataclass
from datetime import date
from io import StringIO
from typing import Iterable, Sequence

MAX_BYTES = 2_000_000
REQUIRED = {
    "transaction_id", "business_date", "account_id", "channel", "sector", "amount_cents",
}


@dataclass(frozen=True)
class Activity:
    transaction_id: str
    business_date: date
    account_id: str
    channel: str
    sector: str
    amount_cents: int


@dataclass(frozen=True)
class Summary:
    count: int
    queued_count: int
    gross_cents: int
    queued_cents: int

    @property
    def queue_rate(self) -> float | None:
        return self.queued_count / self.count if self.count else None

    @property
    def volume_share(self) -> float | None:
        return self.queued_cents / self.gross_cents if self.gross_cents else None


def parse_activity(payload: bytes) -> list[Activity]:
    """Accept the full activity export, not the aggregate or already filtered queue."""
    if len(payload) > MAX_BYTES:
        raise ValueError("The training CSV must be no larger than 2 MB.")
    reader = csv.reader(StringIO(payload.decode("utf-8-sig"), newline=""), strict=True)
    headers = [name.strip().casefold() for name in next(reader, [])]
    if len(set(headers)) != len(headers) or not REQUIRED.issubset(headers):
        raise ValueError("Expected the full activity_review.csv export with unique column names.")
    result = []
    seen = set()
    for fields in reader:
        if not fields:
            continue
        try:
            if len(fields) != len(headers):
                raise ValueError
            row = dict(zip(headers, fields))
            if any(not row[key].strip() for key in REQUIRED):
                raise ValueError
            amount = int(row["amount_cents"])
            if amount <= 0:
                raise ValueError
            tx_id = row["transaction_id"].strip()
            if tx_id in seen:
                raise ValueError
            business_date = date.fromisoformat(row["business_date"].strip())
        except ValueError as error:
            raise ValueError(f"Invalid activity at CSV line {reader.line_num}: check fields, date, "
                             "positive integer cents, and unique transaction ID.") from error
        seen.add(tx_id)
        result.append(Activity(tx_id, business_date, row["account_id"].strip(),
                               row["channel"].strip(), row["sector"].strip(), amount))
    if not result:
        raise ValueError("The activity export is empty.")
    return result


def filter_activities(
    rows: Iterable[Activity], start: date, end: date,
    channels: Sequence[str], sectors: Sequence[str],
) -> list[Activity]:
    return [row for row in rows if start <= row.business_date <= end
            and row.channel in channels and row.sector in sectors]


def summarize(rows: Iterable[Activity], threshold_cents: int) -> Summary:
    count = queued_count = gross = queued_cents = 0
    for row in rows:
        count += 1
        gross += row.amount_cents
        if row.amount_cents >= threshold_cents:
            queued_count += 1
            queued_cents += row.amount_cents
    return Summary(count, queued_count, gross, queued_cents)


def format_cents(cents: int) -> str:
    dollars, remainder = divmod(cents, 100)
    return f"${dollars:,}.{remainder:02d}"
