# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed6-q_myg76y-r1-v1 | cooperative | 8 | 1 | complete | True | 12 | 0 |  |
| main-seed6-q_myg76y-r1-v2 | wait | 8 | 1 | complete | True | 14 | 0 |  |
| main-seed6-q_myg76y-r1-v3 | linux-signal | 8 | 1 | complete | True | 15 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed6-q_myg76y-r1-v1 | cooperative | 8 | NewOrder | complete | 478370 | 330.731 / 740.014 / 936.777 / 1799.196 | 310.258 / 719.370 / 916.018 / 1753.937 | 15945.666666666666 | 4 | 1982 | False |
| main-seed6-q_myg76y-r1-v1 | cooperative | 8 | Payment | complete | 477583 | 317.011 / 726.385 / 921.600 / 1694.245 | 310.587 / 719.685 / 914.868 / 1673.947 | 15919.433333333332 | 1 | 2033 | False |
| main-seed6-q_myg76y-r1-v1 | cooperative | 8 | Q2 | complete | 463885 | 928.054 / 1399.058 / 1712.122 / 1880.643 | 390.050 / 795.320 / 925.252 / 1039.740 | 15462.433333333332 | 0 | 0 | False |
| main-seed6-q_myg76y-r1-v2 | wait | 8 | NewOrder | complete | 478789 | 262.699 / 587.338 / 748.895 / 1495.446 | 242.386 / 566.702 / 727.554 / 1451.971 | 15959.633333333333 | 3 | 1563 | False |
| main-seed6-q_myg76y-r1-v2 | wait | 8 | Payment | complete | 477998 | 248.894 / 574.053 / 734.900 / 1484.431 | 242.460 / 567.329 / 727.925 / 1466.509 | 15933.266666666666 | 0 | 1618 | False |
| main-seed6-q_myg76y-r1-v2 | wait | 8 | Q2 | complete | 521203 | 819.962 / 1222.071 / 1444.968 / 1606.264 | 344.269 / 684.314 / 769.592 / 819.970 | 17372.966666666667 | 0 | 0 | False |
| main-seed6-q_myg76y-r1-v3 | linux-signal | 8 | NewOrder | complete | 479109 | 62.135 / 89.350 / 109.807 / 875.831 | 41.315 / 69.549 / 89.422 / 827.809 | 15970.3 | 41 | 1243 | False |
| main-seed6-q_myg76y-r1-v3 | linux-signal | 8 | Payment | complete | 478334 | 47.742 / 76.240 / 97.265 / 881.952 | 41.273 / 69.652 / 89.604 / 857.657 | 15944.466666666667 | 5 | 1282 | False |
| main-seed6-q_myg76y-r1-v3 | linux-signal | 8 | Q2 | complete | 481923 | 912.519 / 1363.617 / 1611.174 / 1978.674 | 373.893 / 740.296 / 833.639 / 936.853 | 16063.6 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
