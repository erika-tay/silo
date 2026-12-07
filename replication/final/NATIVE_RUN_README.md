# Native replication run (Linux signal vs Wait vs Cooperative in Silo)

Native x86-64 Linux measurements for the PreemptDB scheduling question, run
on `bighusky2.cc.gatech.edu` on 2026-12-07. Silo is built from this branch
(based on `brian/test-local`, commit efa37a7). This measures
**signal-assisted scheduling at safe windows**, not UINTR.

## Setup
- Host: 2 sockets x 12 cores, SMT on (details in `native-results/host.txt`).
- Placement: 8 workers on CPUs 0-7, producer on CPU 8, memory on NUMA node 0 (`numactl --membind 0`).
  Per-thread placement is checked from the run logs.
- Build: g++ 13.3, `-O1 -funroll-loops -fno-omit-frame-pointer` (the default `-Werror` fails on GCC 13),
  `MODE=perf WORKER_CONTEXTS=1 BDB=0`, via `scrpt/build_native.sh`. libnuma headers came from an
  unpacked `libnuma-dev` package (no root). Hashes: `native-results/build/binaries.sha256`.

## Workload
8 warehouses, 8 workers. High priority: 50% NewOrder / 50% Payment, 4 per worker every 1 ms
(32,000/s nominal). Low priority: Q2 (`q2_min_stock_v1`, 100 suppliers). Queues: global high 32,
local high 4/worker, starvation threshold 100%. 5 s warm-up, 30 s measurement, up to 30 s drain.

## Design (36 runs)
Seeds 1-6, each running Wait, Cooperative and linux-signal in a rotated order
(W,C,S / C,S,W / S,W,C / W,S,C / S,C,W / C,W,S). Two series:
- `main`: Cooperative checks every 10,000 reads.
- `control`: Cooperative checks every read.
Each series has its own Wait and signal runs. Configs: `configs/final/` (made by `gen_study.py`).

## How to reproduce
1. Build: `bash scrpt/build_native.sh . LOGDIR` with `SILO_OPTFLAGS="-O1 -funroll-loops -fno-omit-frame-pointer"`.
2. Configs: `python3 replication/final/gen_study.py replication/final/configs/final`.
3. Run each config with `python3 replication/experiments/run.py CONFIG --source . --dbtest out-perf.masstree.contexts/benchmarks/dbtest --output OUT --build-info "..."`.
4. Analyze each batch with `experiments/analyze.py` then `experiments/report.py --require-complete`,
   then `python3 replication/final/summarize.py ANALYSIS_DIR` -> `summary.csv`.

## Results (median p99 end-to-end latency in us, across 6 runs)
| Series | Policy | NewOrder | Payment | Q2 | Q2 throughput/s |
|---|---|---|---|---|---|
| main | Wait | 747.7 | 733.9 | 1447 | 17387 |
| main | Cooperative (10,000) | 932.4 | 917.5 | 1707 | 15522 |
| main | linux-signal | 109.5 | 96.9 | 1615 | 16038 |
| control | Wait | 747.8 | 733.7 | 1448 | 17375 |
| control | Cooperative (1) | 93.5 | 80.9 | 1581 | 16444 |
| control | linux-signal | 109.5 | 96.9 | 1620 | 15999 |

High-priority throughput matched the offered load (about 15.9k/s per type) for all policies.
All 36 runs reconciled with no health issues. Signal runs had about 238,500 captures and
28-240 voluntary fallbacks each. Cooperative at 10,000 made zero switches in all six runs.

## Limitations
- `-O1` build; one machine; not UINTR.
- Cooperative (10,000) did no switches yet was slower than Wait (p99 +25%, Q2 throughput -11%); cause not investigated.
- Not done: pilots, formal freeze/preregistration, native acceptance checker, signal overhead microbenchmarks, full upstream test suite.
- The data came from the plan in `replication/NATIVE_SIGNAL_REPLICATION_PLAN.md`, with shortcuts noted above.

## Raw data
Full archive (per-request traces, 2.4 GB): LINK_TO_DRIVE_HERE
SHA-256 `d0a5d48a662b1fdffba83120a948193ca86f9a311be04aaeab5961f1af5322a5` (`results-final.tgz`).
This repo holds the summaries, run manifests and stderr counter logs only.
