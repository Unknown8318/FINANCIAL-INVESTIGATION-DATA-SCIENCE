"""Week 11 lab: paginated public JSON to a validated CSV with provenance."""
import argparse
import csv
import hashlib
import json
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = ("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/"
            "v2/accounting/od/debt_to_penny")
FIXTURES = Path(__file__).resolve().parent / "fixtures"
START = "2024-01-02"
END = "2024-01-05"
AMOUNT = "tot_pub_debt_out_amt"
PAGE_SIZE = 2
MAX_PAGES = 4
MAX_BYTES = 1_000_000


def request_url(page):
    query = {
        "fields": f"record_date,{AMOUNT}",
        "filter": f"record_date:gte:{START},record_date:lte:{END}",
        "sort": "record_date",
        "page[number]": page,
        "page[size]": PAGE_SIZE,
    }
    return f"{ENDPOINT}?{urlencode(query)}"


def fetch(url):
    request = Request(url, headers={"Accept": "application/json",
                                    "User-Agent": "FinancialAnalyticsTraining/1.0"})
    with urlopen(request, timeout=15) as response:
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Expected a JSON response")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Response exceeded the lab's size limit")
    return data


def collect(read_page):
    """Read capped pages, validate the schema, and return raw pages and tidy rows."""
    pages, rows, seen = [], [], set()
    expected_pages = None
    for page in range(1, MAX_PAGES + 1):
        raw, source = read_page(page)
        try:
            payload = json.loads(raw)
            data, total = payload["data"], payload["meta"]["total-pages"]
            if (type(total) is not int or not 1 <= total <= MAX_PAGES
                    or not isinstance(data, list) or not 1 <= len(data) <= PAGE_SIZE):
                raise ValueError("Unexpected page counts or empty response")
            if expected_pages is None:
                expected_pages = total
            elif expected_pages != total:
                raise ValueError("Pagination changed between requests")
            for item in data:
                day = date.fromisoformat(item["record_date"]).isoformat()
                amount = Decimal(item[AMOUNT])
                if not START <= day <= END or day in seen:
                    raise ValueError("Unexpected or duplicate record date")
                if not amount.is_finite() or amount <= 0 or amount.as_tuple().exponent < -2:
                    raise ValueError("Amount must be positive USD with at most two decimals")
                seen.add(day)
                rows.append((day, f"{amount:.2f}"))
        except (TypeError, AttributeError, KeyError, InvalidOperation) as exc:
            raise ValueError(f"Unexpected Treasury schema on page {page}") from exc
        pages.append((raw, source))
        if page == expected_pages:
            return pages, sorted(rows)
    raise ValueError("Exceeded the lab's page limit")


def run(output, live=False):
    def read_page(page):
        if live:
            url = request_url(page)
            return fetch(url), url
        path = FIXTURES / f"page-{page}.json"
        return path.read_bytes(), f"fixtures/{path.name}"

    captured_at = datetime.now(timezone.utc).isoformat()
    pages, rows = collect(read_page)
    output.mkdir(parents=True, exist_ok=False)
    manifest = {"provider": "US Treasury Fiscal Data" if live else "Synthetic fixture",
                "mode": "live" if live else "offline", "captured_at_utc": captured_at,
                "date_window": [START, END], "row_count": len(rows), "pages": []}
    for index, (raw, source) in enumerate(pages, start=1):
        filename = f"raw-page-{index}.json"
        (output / filename).write_bytes(raw)
        manifest["pages"].append({"file": filename, "source": source,
                                  "sha256": hashlib.sha256(raw).hexdigest()})
    with (output / "treasury_debt.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["record_date", "total_public_debt_usd"])
        writer.writerows(rows)
    (output / "provenance.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return len(rows), len(pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Fetch public Treasury data")
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    try:
        rows, pages = run(args.output, args.live)
    except HTTPError as exc:
        note = " Provider rate limit; wait before retrying." if exc.code == 429 else ""
        parser.exit(1, f"Treasury HTTP {exc.code}.{note}\n")
    except (URLError, ValueError, OSError) as exc:
        parser.exit(1, f"Collection failed: {exc}\n")
    print(f"Saved {rows} rows from {pages} pages ({'live' if args.live else 'synthetic offline'})")


if __name__ == "__main__":
    main()
