import csv
import io
from datetime import date
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from streamlit_metrics import filter_activities, format_cents, parse_activity, summarize


def payload(*records):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    # Snowflake / BOM compatibility plus exported flags that must be ignored.
    writer.writerow(["TRANSACTION_ID", "BUSINESS_DATE", "ACCOUNT_ID", "CHANNEL",
                     "SECTOR", "AMOUNT_CENTS", "REVIEW_FLAG"])
    writer.writerows(records)
    return buffer.getvalue().encode("utf-8-sig")


ROWS = (
    ("BT1", "2025-01-01", "A1", "wire", "retail", 500000, 0),
    ("BT2", "2025-01-02", "A1", "wire", "retail", 400000, 1),
    ("BT3", "2025-01-03", "A2", "cash", "services", 1000000, 0),
)


class MetricsTest(unittest.TestCase):
    def test_cutoff_is_inclusive_and_ignores_exported_flags(self):
        rows = parse_activity(payload(*ROWS))
        result = summarize(rows, 500_000)
        self.assertEqual((result.count, result.queued_count), (3, 2))
        self.assertEqual((result.gross_cents, result.queued_cents), (1_900_000, 1_500_000))
        self.assertAlmostEqual(result.queue_rate, 2 / 3)
        self.assertAlmostEqual(result.volume_share, 15 / 19)
        self.assertEqual(format_cents(1_500_001), "$15,000.01")

    def test_inclusive_date_channel_and_sector_filters_preserve_denominator(self):
        rows = parse_activity(payload(*ROWS))
        subset = filter_activities(rows, date(2025, 1, 1), date(2025, 1, 2), ["wire"], ["retail"])
        self.assertEqual([row.transaction_id for row in subset], ["BT1", "BT2"])
        self.assertEqual(summarize(subset, 500_000).queue_rate, 0.5)
        self.assertIsNone(summarize([], 500_000).queue_rate)
        self.assertIsNone(summarize([], 500_000).volume_share)

    def test_validation_errors(self):
        for invalid in (
            b"channel,observations\nwire,5\n",
            payload(ROWS[0], ROWS[0]),
            payload(("BT5", "2025-01-01", "A1", "cash", "retail", "12.50", 0)),
            payload(("BT5", "2025-01-01", "A1", "cash", "retail", 0, 0)),
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                parse_activity(invalid)


@unittest.skipUnless(find_spec("streamlit"), "Install the optional Streamlit requirements")
class DashboardTest(unittest.TestCase):
    def test_sqlite_fixture_and_threshold_interaction(self):
        from streamlit.testing.v1 import AppTest
        from build import SOURCE, run

        with TemporaryDirectory() as directory:
            output = Path(directory)
            run(SOURCE, output, 500_000)
            app = AppTest.from_string(
                "from pathlib import Path\n"
                "import streamlit_app\n"
                f"streamlit_app.DEFAULT_EXPORT = Path({str(output / 'activity_review.csv')!r})\n"
                "streamlit_app.main()\n",
                default_timeout=15,
            ).run()
            self.assertFalse(list(app.exception))
            self.assertFalse(list(app.error))
            self.assertEqual([metric.value for metric in app.metric],
                             ["2,400", "1,665", "69.38%", "90.77%"])

            app.number_input[0].set_value(10_000).run()
            self.assertFalse(list(app.exception))
            self.assertEqual([metric.value for metric in app.metric],
                             ["2,400", "937", "39.04%", "62.83%"])

            app.number_input[0].set_value(5_000)
            app.multiselect[0].set_value(["wire"]).run()
            self.assertFalse(list(app.exception))
            self.assertEqual([metric.value for metric in app.metric][:2], ["599", "422"])

            app.multiselect[0].set_value([]).run()
            self.assertFalse(list(app.exception))
            self.assertEqual([metric.value for metric in app.metric], ["0", "0", "N/A", "N/A"])


if __name__ == "__main__":
    unittest.main()
