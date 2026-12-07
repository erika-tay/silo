# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed2-_61_n36e-r1-v1 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |
| control-seed2-_61_n36e-r1-v2 | linux-signal | 8 | 1 | complete | True | 15 | 0 |  |
| control-seed2-_61_n36e-r1-v3 | wait | 8 | 1 | complete | True | 14 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed2-_61_n36e-r1-v1 | cooperative | 8 | NewOrder | complete | 478823 | 49.164 / 77.471 / 98.509 / 910.304 | 27.124 / 56.614 / 77.997 / 874.840 | 15960.766666666666 | 50 | 1530 | False |
| control-seed2-_61_n36e-r1-v1 | cooperative | 8 | Payment | complete | 478094 | 33.332 / 64.089 / 85.571 / 907.645 | 27.068 / 56.625 / 78.228 / 880.137 | 15936.466666666667 | 7 | 1521 | False |
| control-seed2-_61_n36e-r1-v1 | cooperative | 8 | Q2 | complete | 495031 | 893.334 / 1332.398 / 1574.666 / 1904.062 | 366.329 / 727.743 / 814.779 / 912.038 | 16500.5 | 0 | 0 | False |
| control-seed2-_61_n36e-r1-v2 | linux-signal | 8 | NewOrder | complete | 478824 | 61.690 / 88.637 / 109.041 / 976.259 | 40.963 / 68.958 / 88.790 / 918.181 | 15960.8 | 51 | 1529 | False |
| control-seed2-_61_n36e-r1-v2 | linux-signal | 8 | Payment | complete | 478114 | 47.352 / 75.621 / 96.655 / 1007.626 | 40.943 / 69.043 / 88.942 / 969.001 | 15937.133333333333 | 8 | 1501 | False |
| control-seed2-_61_n36e-r1-v2 | linux-signal | 8 | Q2 | complete | 481390 | 912.237 / 1364.428 / 1619.001 / 1958.293 | 370.961 / 741.335 / 837.165 / 925.413 | 16045.833333333334 | 0 | 0 | False |
| control-seed2-_61_n36e-r1-v3 | wait | 8 | NewOrder | complete | 478715 | 263.439 / 583.874 / 749.089 / 1420.850 | 243.168 / 562.928 / 727.965 / 1373.449 | 15957.166666666666 | 4 | 1638 | False |
| control-seed2-_61_n36e-r1-v3 | wait | 8 | Payment | complete | 477946 | 248.364 / 569.677 / 735.749 / 1469.795 | 242.001 / 562.826 / 728.714 / 1436.725 | 15931.533333333333 | 0 | 1669 | False |
| control-seed2-_61_n36e-r1-v3 | wait | 8 | Q2 | complete | 521043 | 819.898 / 1223.002 / 1448.497 / 1622.433 | 343.596 / 685.174 / 770.597 / 828.539 | 17367.633333333335 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
