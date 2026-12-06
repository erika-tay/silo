#!/usr/bin/env python3
"""Generate a planning-only study outline without assuming a qualified host."""

import argparse
import json
from pathlib import Path


ORDERS = (
    ("wait", "cooperative", "linux-signal"),
    ("cooperative", "linux-signal", "wait"),
    ("linux-signal", "wait", "cooperative"),
    ("wait", "linux-signal", "cooperative"),
    ("linux-signal", "cooperative", "wait"),
    ("cooperative", "wait", "linux-signal"),
)


def planning_study():
    invocations = []
    for series, interval in (("main", 10000), ("matched-boundary", 1)):
        for seed, policies in enumerate(ORDERS, 1):
            for policy in policies:
                invocations.append({
                    "series": series,
                    "seed": seed,
                    "policy": policy,
                    "cooperative_interval": interval if policy == "cooperative" else None,
                    "workers": 8,
                    "warehouses": 8,
                })
    return {
        "schema_version": 1,
        "frozen": False,
        "planning_only": True,
        "host": None,
        "source": None,
        "binary": None,
        "settings": {
            "batch_per_worker": 4, "interval_us": 1000,
            "global_capacity_per_worker": 4, "worker_capacity": 4,
            "warmup_s": 5, "measurement_s": 30, "drain_limit_s": 30,
            "timeout_s": 900, "starvation_threshold": 100,
            "q2_variant": "q2_min_stock_v1",
        },
        "pilots": [{"workers": workers, "warehouses": workers, "policy": policy}
                   for workers in (1, 2, 8)
                   for policy in ("wait", "cooperative", "linux-signal")],
        "invocations": invocations,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--planning", action="store_true", required=True,
                        help="write a non-executable outline")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(planning_study(), output, indent=2)
            output.write("\n")
    except OSError as error:
        parser.exit(2, f"{error}\n")
    print("Planning outline written; qualified host and runnable configs are pending")


if __name__ == "__main__":
    main()
