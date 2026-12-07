"""Run with: python -m streamlit run portfolio/transaction-review/streamlit_app.py"""

import csv
from collections import defaultdict
from pathlib import Path

import streamlit as st

from streamlit_metrics import MAX_BYTES, filter_activities, format_cents, parse_activity, summarize

REPO = Path(__file__).resolve().parents[2]
DEFAULT_EXPORT = REPO / ".portfolio-output" / "activity_review.csv"


def rate(value):
    return f"{value:.2%}" if value is not None else "N/A"


def main():
    st.set_page_config(page_title="Synthetic transaction review", layout="wide")
    st.title("Synthetic transaction review")
    st.caption("Training only · Account-side observations, not unique system-wide payments. "
               "A queue flag is not evidence of fraud or a regulatory filing requirement.")
    upload = st.sidebar.file_uploader("Full synthetic activity_review.csv", type=["csv"])
    try:
        if upload is not None:
            if upload.name.casefold() != "activity_review.csv":
                raise ValueError("Select the full export named activity_review.csv, not the review queue.")
            if upload.size > MAX_BYTES:
                raise ValueError("The training CSV must be no larger than 2 MB.")
            payload = upload.getvalue()
            source = "uploaded synthetic export"
        else:
            with DEFAULT_EXPORT.open("rb") as file:
                payload = file.read(MAX_BYTES + 1)
            source = "local case-study export"
        rows = parse_activity(payload)
    except FileNotFoundError:
        st.info("Generate the local SQLite export or upload the full synthetic Snowflake export.")
        st.code("python portfolio/transaction-review/build.py --output .portfolio-output")
        return
    except (OSError, ValueError, csv.Error) as error:
        st.error(f"Could not load training CSV: {error}")
        return

    st.caption(f"Source: {source} · {len(rows):,} rows. The app recalculates flags from "
               "integer cents; it does not use exported flags or simulated SAR links.")
    threshold = st.sidebar.number_input("Review threshold (whole USD)", min_value=0,
                                        max_value=1_000_000_000, value=5_000, step=100)
    channels = sorted({row.channel for row in rows})
    sectors = sorted({row.sector for row in rows})
    left = min(row.business_date for row in rows)
    right = max(row.business_date for row in rows)
    # The source identity is included so a new upload resets the filter widgets.
    filter_key = f"{source}:{len(rows)}:{left}:{right}:{channels}:{sectors}"
    selected = st.sidebar.date_input("Business date range", value=(left, right), min_value=left,
                                     max_value=right, key=f"dates:{filter_key}")
    chosen_channels = st.sidebar.multiselect("Channels", channels, default=channels,
                                              key=f"channels:{filter_key}")
    chosen_sectors = st.sidebar.multiselect("Sectors", sectors, default=sectors,
                                            key=f"sectors:{filter_key}")
    if len(selected) != 2:
        st.info("Select a start and end date to apply the date filter.")
        return

    filtered = filter_activities(rows, *selected, chosen_channels, chosen_sectors)
    cutoff = int(threshold) * 100
    stats = summarize(filtered, cutoff)
    queued = sorted((row for row in filtered if row.amount_cents >= cutoff),
                    key=lambda row: (-row.amount_cents, row.business_date, row.transaction_id))

    columns = st.columns(4)
    columns[0].metric("Observations", f"{stats.count:,}")
    columns[1].metric("Queued observations", f"{stats.queued_count:,}")
    columns[2].metric("Queue rate", rate(stats.queue_rate))
    columns[3].metric("Gross volume queued", rate(stats.volume_share))
    st.caption(f"Gross selected volume: {format_cents(stats.gross_cents)} · "
               f"Gross queued volume: {format_cents(stats.queued_cents)}.")
    if not filtered:
        st.info("No observations match the selected filters.")
        return

    by_channel = defaultdict(list)
    by_date = defaultdict(int)
    for row in filtered:
        by_channel[row.channel].append(row)
        by_date[row.business_date] += int(row.amount_cents >= cutoff)
    channel_chart = []
    for channel, group in sorted(by_channel.items()):
        summary = summarize(group, cutoff)
        channel_chart.append({"Channel": channel, "Queued": summary.queued_count,
                              "Not queued": summary.count - summary.queued_count})
    st.subheader("Observations by channel")
    st.bar_chart(channel_chart, x="Channel", y=["Queued", "Not queued"])
    st.subheader("Queued observations by business date")
    st.line_chart([{"Business date": d, "Queued": count} for d, count in sorted(by_date.items())],
                  x="Business date", y="Queued")

    st.subheader("Review queue")
    if queued:
        st.caption(f"Showing up to 100 of {len(queued):,} queued observations, largest first.")
        st.dataframe([
            {"Transaction": row.transaction_id, "Date": row.business_date,
             "Account": row.account_id, "Channel": row.channel, "Sector": row.sector,
             "Amount USD": format_cents(row.amount_cents)}
            for row in queued[:100]
        ], hide_index=True)
    else:
        st.info("No observations meet this threshold within the selected filters.")


if __name__ == "__main__":
    main()
