# Experiment collection report

local Linux functional validation; functional pressure; monotonic ns

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-100-xdkdn6n5-r1-v1 | linux-signal | 1 | 1 | complete | True | 1 | 0 |  |
| queued-signal-100-xdkdn6n5-r1-v2 | linux-signal | 2 | 1 | complete | True | 1 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-100-xdkdn6n5-r1-v1 | linux-signal | 1 | NewOrder | complete | 6018 | 38.835 / 64.054 / 97.870 / 635.704 | 22.944 / 47.282 / 76.008 / 620.645 | 2006.0 | 0 | 0 | False |
| queued-signal-100-xdkdn6n5-r1-v1 | linux-signal | 1 | Payment | complete | 5978 | 27.653 / 52.542 / 79.715 / 317.877 | 22.264 / 46.941 / 70.667 / 273.430 | 1992.6666666666667 | 0 | 0 | False |
| queued-signal-100-xdkdn6n5-r1-v1 | linux-signal | 1 | Q2 | complete | 19761 | 119.973 / 198.095 / 305.122 / 521.622 | 6.873 / 65.648 / 154.901 / 276.847 | 6586.666666666667 | 0 | 0 | False |
| queued-signal-100-xdkdn6n5-r1-v2 | linux-signal | 2 | NewOrder | complete | 11954 | 44.467 / 71.949 / 103.811 / 551.189 | 26.221 / 53.504 / 79.053 / 489.309 | 3984.6666666666665 | 1 | 8 | False |
| queued-signal-100-xdkdn6n5-r1-v2 | linux-signal | 2 | Payment | complete | 12022 | 31.872 / 59.575 / 87.750 / 774.523 | 26.080 / 53.834 / 79.364 / 768.972 | 4007.3333333333335 | 0 | 8 | False |
| queued-signal-100-xdkdn6n5-r1-v2 | linux-signal | 2 | Q2 | complete | 36263 | 187.994 / 311.374 / 434.894 / 640.732 | 37.663 / 141.695 / 237.481 / 362.573 | 12087.333333333334 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
