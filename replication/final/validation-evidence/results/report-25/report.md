# Experiment collection report

local Linux functional validation; functional pressure; monotonic ns

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-25-d07_qsvw-r1-v1 | linux-signal | 1 | 1 | complete | True | 1 | 0 |  |
| queued-signal-25-d07_qsvw-r1-v2 | linux-signal | 2 | 1 | complete | True | 4 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-25-d07_qsvw-r1-v1 | linux-signal | 1 | NewOrder | complete | 6014 | 41.240 / 75.778 / 152.146 / 338.278 | 24.287 / 58.023 / 131.185 / 306.175 | 2004.6666666666667 | 0 | 4 | False |
| queued-signal-25-d07_qsvw-r1-v1 | linux-signal | 1 | Payment | complete | 5974 | 29.538 / 62.953 / 150.793 / 334.099 | 23.696 / 56.750 / 143.188 / 328.238 | 1991.3333333333333 | 0 | 4 | False |
| queued-signal-25-d07_qsvw-r1-v1 | linux-signal | 1 | Q2 | complete | 19495 | 121.356 / 208.325 / 303.870 / 488.760 | 7.134 / 68.663 / 169.039 / 273.591 | 6498.0 | 0 | 0 | False |
| queued-signal-25-d07_qsvw-r1-v2 | linux-signal | 2 | NewOrder | complete | 11962 | 41.330 / 86.628 / 182.204 / 513.948 | 24.678 / 68.833 / 165.572 / 439.063 | 3987.3333333333335 | 0 | 0 | False |
| queued-signal-25-d07_qsvw-r1-v2 | linux-signal | 2 | Payment | complete | 12029 | 30.189 / 76.177 / 171.383 / 739.045 | 24.859 / 70.467 / 163.698 / 735.088 | 4009.6666666666665 | 0 | 1 | False |
| queued-signal-25-d07_qsvw-r1-v2 | linux-signal | 2 | Q2 | complete | 36435 | 181.984 / 309.211 / 441.007 / 646.546 | 32.563 / 139.291 / 247.872 / 363.176 | 12143.666666666666 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
