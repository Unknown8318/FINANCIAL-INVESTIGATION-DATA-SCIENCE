import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import treasury_api as lab


def fixture(page):
    return (lab.FIXTURES / f"page-{page}.json").read_bytes()


class TreasuryAPILabTest(unittest.TestCase):
    def test_offline_collection_keeps_raw_pages_and_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "report"
            self.assertEqual(lab.run(out), (4, 2))
            manifest = json.loads((out / "provenance.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["mode"], "offline")
            self.assertEqual(manifest["pages"][0]["sha256"],
                             hashlib.sha256(fixture(1)).hexdigest())
            self.assertEqual((out / "raw-page-2.json").read_bytes(), fixture(2))
            self.assertIn("2024-01-05,1008.00",
                          (out / "treasury_debt.csv").read_text(encoding="utf-8"))

    def test_live_paging_uses_fixed_endpoint_and_two_queries(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(
                lab, "fetch", side_effect=[fixture(1), fixture(2)]) as fetch:
            self.assertEqual(lab.run(Path(temp) / "out", live=True), (4, 2))
            urls = [urlsplit(call.args[0]) for call in fetch.call_args_list]
            self.assertTrue(all(url.hostname == "api.fiscaldata.treasury.gov" for url in urls))
            self.assertEqual([parse_qs(url.query)["page[number]"][0] for url in urls], ["1", "2"])

    def test_duplicate_date_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            lab.collect(lambda _: (fixture(1), "test"))

    def test_invalid_pagination_rejected(self):
        payload = json.loads(fixture(1))
        payload["meta"]["total-pages"] = 200
        with self.assertRaisesRegex(ValueError, "page counts"):
            lab.collect(lambda _: (json.dumps(payload).encode(), "test"))


if __name__ == "__main__":
    unittest.main()
