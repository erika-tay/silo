import json
from pathlib import Path
import tempfile
import unittest

import verify_study


class AccountingChecks(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.run = self.root / "fixture"
        self.run.mkdir()
        fixtures = Path(__file__).resolve().parents[1] / "replication/tests/fixtures/i05"
        (self.run / "stdout.log").write_bytes((fixtures / "queued.tsv").read_bytes())
        (self.run / "stderr.log").write_bytes((fixtures / "queued.err").read_bytes())
        self.manifest = {"run_id": "fixture", "format": "queued", "state": "finished",
                         "exit_status": 0, "phases_s": {"measurement": 1}}
        self.write_manifest()
        (self.root / "batch.json").write_text(json.dumps({"run_ids": ["fixture"]}))

    def write_manifest(self):
        (self.run / "manifest.json").write_text(json.dumps(self.manifest))

    def test_valid_accounting_does_not_claim_native_acceptance(self):
        result = verify_study.verify_batch(self.root)
        self.assertTrue(result["accounting_passed"])
        self.assertFalse(result["native_accepted"])

    def test_invalid_placement_and_missing_records_fail(self):
        self.manifest["state"] = "invalid_placement"
        self.write_manifest()
        self.assertFalse(verify_study.verify_batch(self.root)["accounting_passed"])
        self.manifest["state"] = "finished"
        self.write_manifest()
        (self.run / "stdout.log").write_text("")
        self.assertFalse(verify_study.verify_batch(self.root)["accounting_passed"])

    def test_duplicate_run_ids_fail(self):
        (self.root / "batch.json").write_text(json.dumps({"run_ids": ["fixture", "fixture"]}))
        with self.assertRaises(ValueError):
            verify_study.verify_batch(self.root)

    def test_mismatched_run_id_fails(self):
        self.manifest["run_id"] = "other"
        self.write_manifest()
        self.assertFalse(verify_study.verify_batch(self.root)["accounting_passed"])


if __name__ == "__main__":
    unittest.main()
