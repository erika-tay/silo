# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed6-i4dg07q7-r1-v1 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |
| control-seed6-i4dg07q7-r1-v2 | wait | 8 | 1 | complete | True | 14 | 0 |  |
| control-seed6-i4dg07q7-r1-v3 | linux-signal | 8 | 1 | complete | True | 12 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed6-i4dg07q7-r1-v1 | cooperative | 8 | NewOrder | complete | 478967 | 46.472 / 73.158 / 93.808 / 930.432 | 25.956 / 53.588 / 73.545 / 871.342 | 15965.566666666668 | 46 | 1385 | False |
| control-seed6-i4dg07q7-r1-v1 | cooperative | 8 | Payment | complete | 478161 | 32.040 / 59.977 / 80.954 / 911.752 | 25.917 / 53.732 / 73.723 / 858.357 | 15938.7 | 4 | 1455 | False |
| control-seed6-i4dg07q7-r1-v1 | cooperative | 8 | Q2 | complete | 493821 | 899.232 / 1336.750 / 1584.278 / 1940.852 | 376.617 / 737.860 / 818.204 / 967.829 | 16460.166666666668 | 0 | 0 | False |
| control-seed6-i4dg07q7-r1-v2 | wait | 8 | NewOrder | complete | 478622 | 266.849 / 586.512 / 749.177 / 1549.586 | 246.622 / 565.907 / 727.944 / 1508.382 | 15954.066666666668 | 5 | 1730 | False |
| control-seed6-i4dg07q7-r1-v2 | wait | 8 | Payment | complete | 477897 | 252.232 / 572.239 / 735.373 / 1493.839 | 245.894 / 565.590 / 728.295 / 1464.570 | 15929.9 | 1 | 1719 | False |
| control-seed6-i4dg07q7-r1-v2 | wait | 8 | Q2 | complete | 520745 | 820.918 / 1222.331 / 1447.993 / 1628.291 | 344.478 / 684.496 / 771.579 / 822.073 | 17357.7 | 0 | 0 | False |
| control-seed6-i4dg07q7-r1-v3 | linux-signal | 8 | NewOrder | complete | 478940 | 61.896 / 88.929 / 109.507 / 919.522 | 41.124 / 69.232 / 89.152 / 882.079 | 15964.666666666666 | 46 | 1412 | False |
| control-seed6-i4dg07q7-r1-v3 | linux-signal | 8 | Payment | complete | 478201 | 47.458 / 75.829 / 96.899 / 904.041 | 41.112 / 69.302 / 89.368 / 882.288 | 15940.033333333333 | 6 | 1415 | False |
| control-seed6-i4dg07q7-r1-v3 | linux-signal | 8 | Q2 | complete | 478556 | 918.171 / 1373.929 / 1621.500 / 1967.723 | 375.562 / 744.573 / 840.523 / 954.201 | 15951.466666666667 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
