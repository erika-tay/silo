# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed2-v4wpgw_0-r1-v1 | cooperative | 8 | 1 | complete | True | 14 | 0 |  |
| main-seed2-v4wpgw_0-r1-v2 | linux-signal | 8 | 1 | complete | True | 14 | 0 |  |
| main-seed2-v4wpgw_0-r1-v3 | wait | 8 | 1 | complete | True | 15 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed2-v4wpgw_0-r1-v1 | cooperative | 8 | NewOrder | complete | 478356 | 323.174 / 728.298 / 929.222 / 1690.438 | 302.664 / 707.521 / 906.463 / 1644.072 | 15945.2 | 1 | 1997 | False |
| main-seed2-v4wpgw_0-r1-v1 | cooperative | 8 | Payment | complete | 477514 | 309.789 / 713.534 / 913.370 / 1678.542 | 303.436 / 706.789 / 905.429 / 1653.147 | 15917.133333333333 | 1 | 2101 | False |
| main-seed2-v4wpgw_0-r1-v1 | cooperative | 8 | Q2 | complete | 466259 | 921.822 / 1389.740 / 1700.212 / 1867.034 | 387.751 / 792.916 / 918.174 / 1051.787 | 15541.5 | 0 | 0 | False |
| main-seed2-v4wpgw_0-r1-v2 | linux-signal | 8 | NewOrder | complete | 479144 | 61.361 / 88.418 / 109.067 / 884.034 | 40.566 / 68.692 / 88.698 / 824.116 | 15971.466666666667 | 46 | 1209 | False |
| main-seed2-v4wpgw_0-r1-v2 | linux-signal | 8 | Payment | complete | 478268 | 46.865 / 75.251 / 96.464 / 843.589 | 40.541 / 68.770 / 88.938 / 805.806 | 15942.266666666666 | 9 | 1347 | False |
| main-seed2-v4wpgw_0-r1-v2 | linux-signal | 8 | Q2 | complete | 481749 | 909.729 / 1362.499 / 1614.090 / 1951.383 | 369.099 / 739.985 / 834.955 / 1032.638 | 16057.833333333334 | 0 | 0 | False |
| main-seed2-v4wpgw_0-r1-v3 | wait | 8 | NewOrder | complete | 478599 | 262.642 / 582.386 / 744.976 / 1503.003 | 242.500 / 561.532 / 723.619 / 1459.315 | 15953.3 | 2 | 1754 | False |
| main-seed2-v4wpgw_0-r1-v3 | wait | 8 | Payment | complete | 477810 | 248.441 / 567.471 / 731.520 / 1534.530 | 242.142 / 560.805 / 724.597 / 1512.891 | 15927.0 | 0 | 1805 | False |
| main-seed2-v4wpgw_0-r1-v3 | wait | 8 | Q2 | complete | 522447 | 819.906 / 1222.592 / 1446.971 / 1670.159 | 345.410 / 685.174 / 770.644 / 869.743 | 17414.4 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
