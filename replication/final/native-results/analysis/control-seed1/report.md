# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed1-khwh918l-r1-v1 | wait | 8 | 1 | complete | True | 16 | 0 |  |
| control-seed1-khwh918l-r1-v2 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |
| control-seed1-khwh918l-r1-v3 | linux-signal | 8 | 1 | complete | True | 14 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed1-khwh918l-r1-v1 | wait | 8 | NewOrder | complete | 478570 | 267.318 / 588.158 / 749.978 / 1532.215 | 246.995 / 567.391 / 728.777 / 1479.017 | 15952.333333333334 | 6 | 1782 | False |
| control-seed1-khwh918l-r1-v1 | wait | 8 | Payment | complete | 477819 | 253.779 / 574.749 / 735.359 / 1402.058 | 247.391 / 568.135 / 728.300 / 1383.896 | 15927.3 | 0 | 1797 | False |
| control-seed1-khwh918l-r1-v1 | wait | 8 | Q2 | complete | 520581 | 821.051 / 1223.786 / 1449.452 / 1629.639 | 344.195 / 685.769 / 771.678 / 823.494 | 17352.166666666668 | 0 | 0 | False |
| control-seed1-khwh918l-r1-v2 | cooperative | 8 | NewOrder | complete | 478746 | 46.357 / 73.052 / 93.724 / 985.650 | 25.797 / 53.453 / 73.434 / 931.201 | 15958.2 | 39 | 1606 | False |
| control-seed1-khwh918l-r1-v2 | cooperative | 8 | Payment | complete | 478026 | 31.952 / 59.777 / 80.869 / 934.112 | 25.744 / 53.455 / 73.517 / 893.666 | 15934.2 | 2 | 1590 | False |
| control-seed1-khwh918l-r1-v2 | cooperative | 8 | Q2 | complete | 495930 | 891.945 / 1331.891 / 1574.392 / 1902.171 | 368.666 / 726.853 / 814.156 / 903.929 | 16530.466666666667 | 0 | 0 | False |
| control-seed1-khwh918l-r1-v3 | linux-signal | 8 | NewOrder | complete | 478957 | 62.063 / 89.015 / 109.435 / 916.428 | 41.348 / 69.347 / 89.129 / 876.507 | 15965.233333333334 | 44 | 1395 | False |
| control-seed1-khwh918l-r1-v3 | linux-signal | 8 | Payment | complete | 478188 | 47.617 / 75.874 / 96.891 / 949.555 | 41.246 / 69.337 / 89.243 / 917.183 | 15939.6 | 1 | 1428 | False |
| control-seed1-khwh918l-r1-v3 | linux-signal | 8 | Q2 | complete | 478275 | 918.909 / 1376.678 / 1627.910 / 1937.462 | 376.868 / 746.794 / 841.082 / 1007.825 | 15942.033333333333 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
