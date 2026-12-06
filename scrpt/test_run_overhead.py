from pathlib import Path
import tempfile
import unittest

import run_overhead


class OutputTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.record = {"stdout": "samples.tsv", "stderr": "run.log"}
        (self.directory / "run.log").write_text(
            "mode=voluntary cpu=2 observed_cpu=2 warmup=1 samples=2 "
            "service_count=3 captures=0 clock=CLOCK_MONOTONIC unit=ns\n")
        (self.directory / "samples.tsv").write_text(
            "sample\telapsed_ns\ttimer_pair_ns\n0\t100\t20\n1\t110\t19\n")

    def test_valid_output(self):
        run_overhead.validate_output(self.directory, self.record, "voluntary", 2, 2, 1)

    def test_bad_count_and_cpu_fail(self):
        with self.assertRaises(ValueError):
            run_overhead.validate_output(self.directory, self.record, "voluntary", 3, 2, 1)
        (self.directory / "samples.tsv").write_text(
            "sample\telapsed_ns\ttimer_pair_ns\n0\t100\t20\n")
        with self.assertRaises(ValueError):
            run_overhead.validate_output(self.directory, self.record, "voluntary", 2, 2, 1)

    def test_prompt_timestamps_are_ordered_and_reconciled(self):
        (self.directory / "run.log").write_text(
            "mode=prompt-delivery receiver_cpu=2 sender_cpu=4 "
            "receiver_observed=2 sender_observed=4 warmup=1 samples=2 "
            "sent=3 received=3 clock=CLOCK_MONOTONIC unit=ns\n")
        sample_path = self.directory / "samples.tsv"
        sample_path.write_text(
            "sample\tsend_ns\thandler_ns\telapsed_ns\ttimer_pair_ns\n"
            "0\t100\t120\t20\t5\n1\t200\t230\t30\t6\n")
        run_overhead.validate_output(self.directory, self.record, "prompt-delivery", 2, 2, 1, 4)
        sample_path.write_text(sample_path.read_text().replace("200\t230\t30", "200\t190\t30"))
        with self.assertRaises(ValueError):
            run_overhead.validate_output(self.directory, self.record, "prompt-delivery", 2, 2, 1, 4)

    def test_window_timestamps_and_counts(self):
        (self.directory / "run.log").write_text(
            "mode=round-trip receiver_cpu=2 sender_cpu=4 receiver_observed=2 sender_observed=4 "
            "warmup=1 samples=2 sent=3 captured=3 resumed=3 clock=CLOCK_MONOTONIC unit=ns "
            "capture_timestamp=instrumented_handler round_trip_endpoint=window_return_after_resume "
            "window_rounds=256\n")
        sample_path = self.directory / "samples.tsv"
        sample_path.write_text(
            "sample\tsend_ns\tcapture_ns\twindow_return_ns\telapsed_ns\ttimer_pair_ns\twindows\n"
            "0\t100\t120\t130\t30\t5\t1\n1\t200\t230\t250\t50\t6\t2\n")
        run_overhead.validate_output(self.directory, self.record, "round-trip", 2, 2, 1, 4)
        sample_path.write_text(sample_path.read_text().replace("230\t250\t50", "230\t220\t50"))
        with self.assertRaises(ValueError):
            run_overhead.validate_output(self.directory, self.record, "round-trip", 2, 2, 1, 4)


if __name__ == "__main__":
    unittest.main()
