# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed4-80rz81a_-r1-v1 | wait | 8 | 1 | complete | True | 13 | 0 |  |
| main-seed4-80rz81a_-r1-v2 | linux-signal | 8 | 1 | complete | True | 15 | 0 |  |
| main-seed4-80rz81a_-r1-v3 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed4-80rz81a_-r1-v1 | wait | 8 | NewOrder | complete | 478802 | 267.879 / 589.834 / 752.780 / 1485.830 | 247.659 / 568.987 / 731.614 / 1414.599 | 15960.066666666668 | 2 | 1551 | False |
| main-seed4-80rz81a_-r1-v1 | wait | 8 | Payment | complete | 478095 | 253.579 / 575.986 / 738.559 / 1518.134 | 247.155 / 569.220 / 731.485 / 1493.736 | 15936.5 | 0 | 1520 | False |
| main-seed4-80rz81a_-r1-v1 | wait | 8 | Q2 | complete | 519739 | 822.586 / 1232.790 / 1449.678 / 1653.926 | 352.394 / 691.670 / 772.915 / 830.260 | 17324.2 | 0 | 0 | False |
| main-seed4-80rz81a_-r1-v2 | linux-signal | 8 | NewOrder | complete | 479005 | 61.819 / 88.861 / 109.542 / 988.704 | 41.034 / 69.176 / 89.306 / 932.558 | 15966.833333333334 | 41 | 1348 | False |
| main-seed4-80rz81a_-r1-v2 | linux-signal | 8 | Payment | complete | 478183 | 47.349 / 75.712 / 96.762 / 916.536 | 41.011 / 69.227 / 89.313 / 885.967 | 15939.433333333332 | 2 | 1432 | False |
| main-seed4-80rz81a_-r1-v2 | linux-signal | 8 | Q2 | complete | 480826 | 913.594 / 1367.255 / 1615.040 / 1970.764 | 374.012 / 741.979 / 835.135 / 947.780 | 16027.033333333333 | 0 | 0 | False |
| main-seed4-80rz81a_-r1-v3 | cooperative | 8 | NewOrder | complete | 478314 | 326.677 / 736.240 / 935.084 / 1636.143 | 306.222 / 715.460 / 912.012 / 1555.723 | 15943.8 | 4 | 2039 | False |
| main-seed4-80rz81a_-r1-v3 | cooperative | 8 | Payment | complete | 477662 | 312.377 / 722.213 / 920.747 / 1642.005 | 305.992 / 715.527 / 913.807 / 1613.957 | 15922.066666666668 | 0 | 1953 | False |
| main-seed4-80rz81a_-r1-v3 | cooperative | 8 | Q2 | complete | 465239 | 922.219 / 1393.570 / 1713.281 / 1881.398 | 388.376 / 794.990 / 924.619 / 1037.768 | 15507.433333333332 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
