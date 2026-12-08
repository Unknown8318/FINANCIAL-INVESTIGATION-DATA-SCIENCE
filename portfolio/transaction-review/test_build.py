import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class CaseStudyTest(unittest.TestCase):
    def test_bundled_fixture_via_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            subprocess.run([sys.executable, str(HERE / "build.py"), "--output", directory],
                           check=True, capture_output=True, text=True)
            fact = read(out / "activity_review.csv")
            daily = read(out / "daily_channel_summary.csv")
            queue = read(out / "review_queue.csv")
            self.assertEqual(len(fact), 2400)
            self.assertEqual(len({row["transaction_id"] for row in fact}), 2400)
            self.assertEqual(sum(int(row["amount_cents"]) for row in fact), 1_952_470_000)
            self.assertEqual(sum(int(row["observations"]) for row in daily), len(fact))
            self.assertEqual(sum(int(row["total_cents"]) for row in daily), 1_952_470_000)
            self.assertEqual(sum(int(row["queued_observations"]) for row in daily), len(queue))
            self.assertEqual(sum(int(row["queued_cents"]) for row in daily), 1_772_334_800)
            self.assertEqual(len(queue), 1665)
            self.assertEqual(sum(int(row["amount_cents"]) for row in queue), 1_772_334_800)
            self.assertTrue(all(int(row["amount_cents"]) >= 500_000 for row in queue))
            self.assertEqual(sum(int(row["simulated_sar_report_count"]) for row in fact), 143)
            self.assertEqual(sum(int(row["simulated_sar_report_count"]) > 0 for row in fact), 139)
            self.assertEqual(sum(int(row["simulated_sar_report_count"]) > 0 for row in queue), 91)

    def test_threshold_override_via_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(HERE / "build.py"), "--output", directory,
                 "--threshold-usd", "9999999.99"], check=True, capture_output=True, text=True)
            self.assertIn("Queue: 0 (0.00%)", result.stdout)
            self.assertEqual(read(Path(directory) / "review_queue.csv"), [])


if __name__ == "__main__":
    unittest.main()
