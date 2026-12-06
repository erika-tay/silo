#!/usr/bin/env python3
"""Check queued-run accounting. Native-study acceptance is still pending."""

import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "replication" / "experiments"))
import analyze


def verify_batch(directory):
    batch = json.loads((directory / "batch.json").read_text(encoding="utf-8"))
    run_ids = batch["run_ids"]
    if (not isinstance(run_ids, list) or not run_ids
            or any(not isinstance(run_id, str) or
                   not re.fullmatch(r"[A-Za-z0-9_-]+", run_id) for run_id in run_ids)
            or len(set(run_ids)) != len(run_ids)):
        raise ValueError("batch must contain unique, safe run IDs")

    findings = []
    for run_id in run_ids:
        path = directory / run_id
        manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
        errors = []
        warnings = []
        if manifest.get("run_id") != run_id:
            errors.append("manifest run ID differs from batch")
        if manifest.get("format") != "queued":
            errors.append("run is not a queued workload")
        else:
            result = analyze.analyze_run(manifest, path / "stdout.log", path / "stderr.log")
            if result["status"] != "complete":
                errors.append("run is not complete")
            errors.extend(result["issues"])
            if result["queued"]:
                measurement = [group for group in result["queued"]["groups"]
                               if group["phase"] == "measurement" and group["type"] == "All"]
                if not measurement or not measurement[0]["reconciled"]:
                    errors.append("measurement accounting is not reconciled")
                elif measurement[0]["committed"] < 1000:
                    warnings.append("fewer than 1000 committed measurement requests")
        findings.append({"run_id": run_id, "errors": errors, "warnings": warnings})
    return {
        "schema_version": 1,
        "scope": "queued accounting only",
        "accounting_passed": all(not item["errors"] for item in findings),
        "native_accepted": False,
        "native_acceptance_pending": [
            "host and binary identity", "thread and NUMA evidence", "matched triplets",
            "signal and continuation evidence", "complete sample and workload checks"
        ],
        "runs": findings,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path, help="batch directory from the experiment runner")
    parser.add_argument("--output", type=Path, required=True, help="JSON findings file")
    args = parser.parse_args()
    try:
        result = verify_batch(args.batch)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(f"Accounting {'passed' if result['accounting_passed'] else 'failed'}; native acceptance pending")
    return 0 if result["accounting_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
