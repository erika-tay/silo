# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed5-i_xwt9ld-r1-v1 | linux-signal | 8 | 1 | complete | True | 15 | 0 |  |
| control-seed5-i_xwt9ld-r1-v2 | cooperative | 8 | 1 | complete | True | 12 | 0 |  |
| control-seed5-i_xwt9ld-r1-v3 | wait | 8 | 1 | complete | True | 14 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed5-i_xwt9ld-r1-v1 | linux-signal | 8 | NewOrder | complete | 478813 | 61.404 / 88.234 / 108.523 / 961.545 | 40.744 / 68.617 / 88.265 / 912.157 | 15960.433333333332 | 42 | 1539 | False |
| control-seed5-i_xwt9ld-r1-v1 | linux-signal | 8 | Payment | complete | 478111 | 46.961 / 75.085 / 96.207 / 971.047 | 40.727 / 68.703 / 88.732 / 949.475 | 15937.033333333333 | 3 | 1505 | False |
| control-seed5-i_xwt9ld-r1-v1 | linux-signal | 8 | Q2 | complete | 481769 | 910.682 / 1365.527 / 1614.052 / 1944.734 | 371.360 / 740.746 / 834.840 / 932.469 | 16058.466666666667 | 0 | 0 | False |
| control-seed5-i_xwt9ld-r1-v2 | cooperative | 8 | NewOrder | complete | 478842 | 46.307 / 72.979 / 93.363 / 900.560 | 25.795 / 53.362 / 73.161 / 865.340 | 15961.4 | 45 | 1510 | False |
| control-seed5-i_xwt9ld-r1-v2 | cooperative | 8 | Payment | complete | 478059 | 31.927 / 59.735 / 80.842 / 975.700 | 25.804 / 53.425 / 73.550 / 940.844 | 15935.3 | 4 | 1557 | False |
| control-seed5-i_xwt9ld-r1-v2 | cooperative | 8 | Q2 | complete | 489586 | 904.049 / 1350.877 / 1597.212 / 1924.959 | 374.138 / 739.641 / 823.570 / 900.019 | 16319.133333333333 | 0 | 0 | False |
| control-seed5-i_xwt9ld-r1-v3 | wait | 8 | NewOrder | complete | 478674 | 263.136 / 585.232 / 744.903 / 1374.215 | 242.714 / 564.273 / 723.600 / 1326.151 | 15955.8 | 4 | 1678 | False |
| control-seed5-i_xwt9ld-r1-v3 | wait | 8 | Payment | complete | 477992 | 248.636 / 571.137 / 731.211 / 1408.907 | 242.241 / 564.463 / 724.368 / 1376.422 | 15933.066666666668 | 0 | 1624 | False |
| control-seed5-i_xwt9ld-r1-v3 | wait | 8 | Q2 | complete | 520837 | 821.598 / 1229.767 / 1449.220 / 1636.565 | 349.833 / 689.314 / 771.163 / 824.424 | 17360.766666666666 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
