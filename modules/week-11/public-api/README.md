# Free public API lab: U.S. Treasury to CSV

**Question:** Can you collect a small public dataset, validate it, and show exactly where each result came from? This lab uses the U.S. Treasury Fiscal Data [Debt to the Penny dataset](https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/). It requires no API key and uses only Python's standard library.

An API endpoint is a URL that serves data. A GET request retrieves it. Query parameters ask for specific columns, dates, sorting and page size. JSON is the API response; CSV is the tidy output for analysis. The date window is January 2–5, 2024, so this is not a current-debt report. This macroeconomic data has a different grain than the synthetic account transactions; do not join the two for fraud analysis.

## Run the lab

From the repository root with Python 3.10+:

```powershell
python modules/week-11/public-api/treasury_api.py --output .api-lab-offline
python modules/week-11/public-api/test_treasury_api.py
python modules/week-11/public-api/treasury_api.py --live --output .api-lab-live
```

Offline mode uses two fictional response pages and never accesses the network. Expect **4 rows from 2 pages**. The optional live run makes a small, bounded set of GET requests for the fixed date range. Each run requires a new output folder to prevent mixing old and new files.

## Follow the data

1. Open `request_url()`. Identify the host, API version, resource path and five query parameter keys.
2. Compare the two raw JSON pages with `treasury_debt.csv`. Trace a row to the raw page and inspect `meta.total-pages`.
3. Read `provenance.json`: it records the source, collection time, request URL or fixture, and the SHA-256 hash of each saved raw page. Verify a hash in PowerShell with `Get-FileHash .api-lab-offline/raw-page-1.json -Algorithm SHA256`.
4. Explain the error checks. The client uses a timeout, limits pages and response size, validates the dates and amounts, rejects duplicate dates, and stops on errors. If a real API responds with HTTP 429, respect its rate limit and retry later rather than looping.
5. **Practice:** change the offline fixture to add a duplicate date and predict the failure. Restore the file and try graphing the valid CSV as its own public-data exercise in Streamlit or Power BI. Keep real public and synthetic outputs clearly labeled.

## Other free APIs to try

| API | Practice idea | Access |
| --- | --- | --- |
| [Treasury Fiscal Data](https://fiscaldata.treasury.gov/api-documentation/) | Request two fields, constrain a date range, and paginate. | No key for this lab. |
| [World Bank Indicators](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392) | Compare a public annual indicator across countries and handle missing years. | No API key. |
| [BLS Public Data v1](https://www.bls.gov/developers/) | Read a published time series and compare monthly values. | v1 has no registration; documented limits apply. |

Use official documentation, collect only public data, and keep passwords, keys, private records, and generated local outputs out of Git.
