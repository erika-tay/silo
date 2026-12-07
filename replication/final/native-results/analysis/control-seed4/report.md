# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed4-qs_5txgf-r1-v1 | wait | 8 | 1 | complete | True | 13 | 0 |  |
| control-seed4-qs_5txgf-r1-v2 | linux-signal | 8 | 1 | complete | True | 16 | 0 |  |
| control-seed4-qs_5txgf-r1-v3 | cooperative | 8 | 1 | complete | True | 11 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed4-qs_5txgf-r1-v1 | wait | 8 | NewOrder | complete | 478681 | 263.729 / 583.073 / 744.011 / 1390.946 | 243.401 / 562.329 / 722.852 / 1348.213 | 15956.033333333333 | 11 | 1672 | False |
| control-seed4-qs_5txgf-r1-v1 | wait | 8 | Payment | complete | 477988 | 249.142 / 569.225 / 729.447 / 1371.542 | 242.806 / 562.606 / 722.401 / 1341.396 | 15932.933333333332 | 0 | 1627 | False |
| control-seed4-qs_5txgf-r1-v1 | wait | 8 | Q2 | complete | 521586 | 818.965 / 1222.576 / 1445.714 / 1638.898 | 344.868 / 683.932 / 769.382 / 822.195 | 17385.766666666666 | 0 | 0 | False |
| control-seed4-qs_5txgf-r1-v2 | linux-signal | 8 | NewOrder | complete | 478815 | 66.520 / 93.827 / 114.757 / 900.453 | 45.591 / 73.988 / 94.375 / 856.304 | 15960.5 | 37 | 1538 | False |
| control-seed4-qs_5txgf-r1-v2 | linux-signal | 8 | Payment | complete | 478140 | 51.967 / 80.581 / 102.029 / 921.730 | 45.556 / 74.094 / 94.506 / 896.567 | 15938.0 | 3 | 1475 | False |
| control-seed4-qs_5txgf-r1-v2 | linux-signal | 8 | Q2 | complete | 480005 | 914.990 / 1369.710 / 1619.108 / 1960.601 | 374.247 / 742.622 / 838.653 / 995.125 | 15999.633333333333 | 0 | 0 | False |
| control-seed4-qs_5txgf-r1-v3 | cooperative | 8 | NewOrder | complete | 478884 | 46.315 / 72.773 / 93.192 / 941.751 | 25.878 / 53.299 / 72.987 / 886.591 | 15962.8 | 39 | 1469 | False |
| control-seed4-qs_5txgf-r1-v3 | cooperative | 8 | Payment | complete | 478101 | 31.944 / 59.667 / 80.397 / 985.066 | 25.841 / 53.381 / 73.161 / 927.252 | 15936.7 | 3 | 1514 | False |
| control-seed4-qs_5txgf-r1-v3 | cooperative | 8 | Q2 | complete | 493530 | 895.719 / 1337.738 / 1577.047 / 1930.173 | 369.573 / 729.266 / 815.982 / 958.955 | 16450.633333333335 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
