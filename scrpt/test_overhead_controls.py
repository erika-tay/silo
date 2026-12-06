import csv
import io
import os
from pathlib import Path
import subprocess
import sys
import unittest


if len(sys.argv) != 2:
    raise SystemExit("usage: python3 scrpt/test_overhead_controls.py BINARY")
BINARY = str(Path(sys.argv.pop()).resolve())


class ControlTests(unittest.TestCase):
    def test_samples_and_accounting(self):
        cpu = str(min(os.sched_getaffinity(0)))
        for mode, services in (("window", 0), ("voluntary", 5)):
            result = subprocess.run([BINARY, mode, cpu, "3", "2"], capture_output=True,
                                    text=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(f"service_count={services} captures=0", result.stderr)
            rows = list(csv.DictReader(io.StringIO(result.stdout), delimiter="\t"))
            self.assertEqual([int(row["sample"]) for row in rows], [0, 1, 2])
            self.assertTrue(all(int(row["elapsed_ns"]) >= 0 and
                                int(row["timer_pair_ns"]) >= 0 for row in rows))

    def test_bad_cpu_and_zero_samples_fail(self):
        cpu = str(min(os.sched_getaffinity(0)))
        for args in (("window", "-1", "3", "1"), ("window", cpu, "0", "1")):
            result = subprocess.run([BINARY, *args], capture_output=True, text=True, timeout=10)
            self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
