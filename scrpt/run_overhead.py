#!/usr/bin/env python3
"""Run preliminary overhead measurements and retain raw samples."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def save(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def validate_output(directory, record, mode, cpu, samples, warmup, sender_cpu=None):
    fields = (directory / record["stderr"]).read_text(encoding="utf-8").strip().split()
    metadata = dict(field.split("=", 1) for field in fields if "=" in field)
    expected = {"mode": mode, "warmup": str(warmup), "samples": str(samples),
                "clock": "CLOCK_MONOTONIC", "unit": "ns"}
    if mode in ("prompt-delivery", "safe-window", "round-trip"):
        expected.update(receiver_cpu=str(cpu), receiver_observed=str(cpu),
                        sender_cpu=str(sender_cpu), sender_observed=str(sender_cpu),
                        sent=str(warmup + samples))
        if mode == "prompt-delivery":
            expected["received"] = str(warmup + samples)
            header = ["sample", "send_ns", "handler_ns", "elapsed_ns", "timer_pair_ns"]
        else:
            expected.update(captured=str(warmup + samples), resumed=str(warmup + samples),
                            capture_timestamp="instrumented_handler",
                            round_trip_endpoint="window_return_after_resume", window_rounds="256")
            header = ["sample", "send_ns", "capture_ns", "window_return_ns",
                      "elapsed_ns", "timer_pair_ns", "windows"]
    else:
        expected.update(cpu=str(cpu), observed_cpu=str(cpu), captures="0",
                        service_count=str(warmup + samples if mode == "voluntary" else 0))
        header = ["sample", "elapsed_ns", "timer_pair_ns"]
    if any(metadata.get(key) != value for key, value in expected.items()):
        raise ValueError("missing or inconsistent control metadata")
    with (directory / record["stdout"]).open(encoding="utf-8", newline="") as source:
        rows = csv.DictReader(source, delimiter="\t")
        if rows.fieldnames != header:
            raise ValueError("unexpected sample header")
        count = 0
        for count, row in enumerate(rows, 1):
            if (None in row or int(row["sample"]) != count - 1 or
                    int(row["elapsed_ns"]) < 0 or int(row["timer_pair_ns"]) < 0):
                raise ValueError("invalid sample row")
            if mode == "prompt-delivery" and (
                    int(row["send_ns"]) < 0 or int(row["handler_ns"]) < int(row["send_ns"]) or
                    int(row["handler_ns"]) - int(row["send_ns"]) != int(row["elapsed_ns"])):
                raise ValueError("invalid signal timestamp ordering")
            if mode in ("safe-window", "round-trip"):
                start, capture, end = (int(row[key]) for key in
                                       ("send_ns", "capture_ns", "window_return_ns"))
                endpoint = capture if mode == "safe-window" else end
                if (start < 0 or capture < start or end < capture or int(row["windows"]) < 1 or
                        int(row["elapsed_ns"]) != endpoint - start):
                    raise ValueError("invalid window timestamp ordering or count")
        if count != samples:
            raise ValueError("sample count does not match request")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True, help="new output directory")
    parser.add_argument("--mode", choices=("window", "voluntary", "prompt-delivery",
                                           "safe-window", "round-trip"), required=True)
    parser.add_argument("--cpu", type=int, required=True)
    parser.add_argument("--sender-cpu", type=int, help="sender CPU for signal modes")
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--warmup", type=int, default=1000)
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--build-info", required=True)
    args = parser.parse_args()
    if (args.cpu < 0 or args.samples < 1 or args.warmup < 0 or args.repeats < 1
            or args.timeout < 1 or args.samples + args.warmup > 10000000):
        parser.error("invalid CPU, sample, warmup, repetition or timeout value")
    binary = args.binary.resolve()
    if not binary.is_file() or not os.access(binary, os.X_OK):
        parser.error("binary must be an executable file")
    if not hasattr(os, "sched_getaffinity") or args.cpu not in os.sched_getaffinity(0):
        parser.error("CPU must belong to the inherited Linux affinity mask")
    if args.mode in ("prompt-delivery", "safe-window", "round-trip"):
        if args.sender_cpu is None or args.sender_cpu == args.cpu or args.sender_cpu not in os.sched_getaffinity(0):
            parser.error("signal modes require a distinct allowed sender CPU")
    elif args.sender_cpu is not None:
        parser.error("sender CPU is only used by signal modes")

    args.output.mkdir()
    root = Path(__file__).resolve().parents[1]
    sources = ("scrpt/overhead_controls.cc", "scrpt/prompt_delivery.cc", "scrpt/signal_window_overhead.cc",
               "benchmarks/worker_context.cc",
               "benchmarks/worker_context.h", "benchmarks/signal_backend.cc",
               "benchmarks/signal_backend.h", "preemption.h", "Makefile")
    manifest = {
        "schema_version": 1, "status": "running", "mode": args.mode,
        "clock": "CLOCK_MONOTONIC", "unit": "ns", "cpu": args.cpu, "sender_cpu": args.sender_cpu,
        "samples": args.samples, "warmup": args.warmup, "repeats": args.repeats,
        "timeout_s": args.timeout, "binary": str(binary), "binary_sha256": sha256(binary),
        "build_info": args.build_info, "platform": platform.platform(),
        "source_hashes_at_run": {path: sha256(root / path) for path in sources},
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "native_qualified": False, "runs": [],
    }
    manifest_path = args.output / "manifest.json"
    save(manifest_path, manifest)
    if args.mode == "prompt-delivery":
        command = [str(binary), str(args.cpu), str(args.sender_cpu), str(args.samples), str(args.warmup)]
    elif args.mode in ("safe-window", "round-trip"):
        command = [str(binary), args.mode, str(args.cpu), str(args.sender_cpu),
                   str(args.samples), str(args.warmup)]
    else:
        command = [str(binary), args.mode, str(args.cpu), str(args.samples), str(args.warmup)]
    for repetition in range(1, args.repeats + 1):
        record = {"repetition": repetition, "command": command,
                  "stdout": f"run-{repetition}.tsv", "stderr": f"run-{repetition}.log"}
        manifest["runs"].append(record)
        save(manifest_path, manifest)
        try:
            with (args.output / record["stdout"]).open("wb") as stdout, \
                    (args.output / record["stderr"]).open("wb") as stderr:
                result = subprocess.run(command, stdout=stdout, stderr=stderr, timeout=args.timeout)
            record.update(status="finished", exit_status=result.returncode)
        except subprocess.TimeoutExpired:
            record.update(status="timed_out", exit_status=None)
        except OSError as error:
            record.update(status="launch_failed", exit_status=None, error=str(error))
        if record["status"] == "finished" and record["exit_status"] == 0:
            try:
                validate_output(args.output, record, args.mode, args.cpu, args.samples, args.warmup,
                                args.sender_cpu)
            except (OSError, ValueError, TypeError, KeyError, csv.Error) as error:
                record.update(status="invalid_output", error=str(error))
        if record["status"] != "finished" or record["exit_status"] != 0:
            manifest["status"] = "failed"
            save(manifest_path, manifest)
            return 1
        save(manifest_path, manifest)
    manifest["status"] = "finished"
    manifest["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
    save(manifest_path, manifest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
