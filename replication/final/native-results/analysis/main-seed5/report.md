# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed5-t99or671-r1-v1 | linux-signal | 8 | 1 | complete | True | 16 | 0 |  |
| main-seed5-t99or671-r1-v2 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |
| main-seed5-t99or671-r1-v3 | wait | 8 | 1 | complete | True | 15 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed5-t99or671-r1-v1 | linux-signal | 8 | NewOrder | complete | 479079 | 62.119 / 89.086 / 109.484 / 908.365 | 41.441 / 69.420 / 89.196 / 852.990 | 15969.3 | 43 | 1273 | False |
| main-seed5-t99or671-r1-v1 | linux-signal | 8 | Payment | complete | 478314 | 47.807 / 76.006 / 96.980 / 915.427 | 41.417 / 69.454 / 89.341 / 878.427 | 15943.8 | 3 | 1302 | False |
| main-seed5-t99or671-r1-v1 | linux-signal | 8 | Q2 | complete | 478766 | 916.083 / 1374.756 / 1625.909 / 1960.940 | 374.573 / 746.748 / 840.336 / 1006.878 | 15958.333333333334 | 0 | 0 | False |
| main-seed5-t99or671-r1-v2 | cooperative | 8 | NewOrder | complete | 478422 | 324.326 / 736.724 / 932.001 / 1612.549 | 303.893 / 715.860 / 910.434 / 1549.279 | 15947.4 | 4 | 1930 | False |
| main-seed5-t99or671-r1-v2 | cooperative | 8 | Payment | complete | 477641 | 310.497 / 722.147 / 917.372 / 1536.506 | 303.742 / 715.170 / 909.936 / 1498.855 | 15921.366666666667 | 1 | 1975 | False |
| main-seed5-t99or671-r1-v2 | cooperative | 8 | Q2 | complete | 466637 | 922.263 / 1392.949 / 1705.420 / 1867.672 | 387.209 / 791.352 / 923.970 / 1030.817 | 15554.033333333333 | 0 | 0 | False |
| main-seed5-t99or671-r1-v3 | wait | 8 | NewOrder | complete | 478674 | 260.825 / 583.501 / 746.465 / 1470.271 | 240.612 / 561.284 / 725.252 / 1432.442 | 15955.8 | 5 | 1678 | False |
| main-seed5-t99or671-r1-v3 | wait | 8 | Payment | complete | 477898 | 246.556 / 567.275 / 732.850 / 1479.190 | 240.332 / 560.548 / 725.884 / 1457.490 | 15929.933333333332 | 0 | 1718 | False |
| main-seed5-t99or671-r1-v3 | wait | 8 | Q2 | complete | 523592 | 816.340 / 1218.466 / 1439.747 / 1604.252 | 343.255 / 682.398 / 767.070 / 821.971 | 17452.566666666666 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
