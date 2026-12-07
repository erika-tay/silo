# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed3-n8dma1ar-r1-v1 | linux-signal | 8 | 1 | complete | True | 12 | 0 |  |
| control-seed3-n8dma1ar-r1-v2 | wait | 8 | 1 | complete | True | 14 | 0 |  |
| control-seed3-n8dma1ar-r1-v3 | cooperative | 8 | 1 | complete | True | 13 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control-seed3-n8dma1ar-r1-v1 | linux-signal | 8 | NewOrder | complete | 479031 | 62.404 / 89.492 / 109.939 / 941.016 | 41.655 / 69.760 / 89.719 / 896.909 | 15967.7 | 51 | 1321 | False |
| control-seed3-n8dma1ar-r1-v1 | linux-signal | 8 | Payment | complete | 478344 | 47.994 / 76.307 / 97.440 / 859.056 | 41.607 / 69.746 / 89.852 / 829.012 | 15944.8 | 3 | 1272 | False |
| control-seed3-n8dma1ar-r1-v1 | linux-signal | 8 | Q2 | complete | 479832 | 915.109 / 1371.106 / 1620.134 / 1958.599 | 373.345 / 743.187 / 838.251 / 987.740 | 15994.0 | 0 | 0 | False |
| control-seed3-n8dma1ar-r1-v2 | wait | 8 | NewOrder | complete | 478567 | 261.718 / 581.669 / 746.538 / 1498.850 | 241.378 / 560.910 / 723.941 / 1437.419 | 15952.233333333334 | 7 | 1785 | False |
| control-seed3-n8dma1ar-r1-v2 | wait | 8 | Payment | complete | 477842 | 248.527 / 568.756 / 731.972 / 1546.931 | 241.894 / 561.754 / 724.501 / 1532.115 | 15928.066666666668 | 0 | 1774 | False |
| control-seed3-n8dma1ar-r1-v2 | wait | 8 | Q2 | complete | 522881 | 816.798 / 1218.902 / 1442.564 / 1597.140 | 342.818 / 681.737 / 767.806 / 818.601 | 17428.9 | 0 | 0 | False |
| control-seed3-n8dma1ar-r1-v3 | cooperative | 8 | NewOrder | complete | 478939 | 46.111 / 72.695 / 93.196 / 954.413 | 25.708 / 53.151 / 73.183 / 883.054 | 15964.633333333333 | 50 | 1413 | False |
| control-seed3-n8dma1ar-r1-v3 | cooperative | 8 | Payment | complete | 478144 | 31.760 / 59.406 / 80.266 / 874.648 | 25.657 / 53.158 / 73.197 / 817.837 | 15938.133333333333 | 4 | 1472 | False |
| control-seed3-n8dma1ar-r1-v3 | cooperative | 8 | Q2 | complete | 492080 | 897.942 / 1340.517 / 1584.972 / 1895.659 | 371.240 / 732.342 / 819.901 / 915.998 | 16402.233333333334 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
