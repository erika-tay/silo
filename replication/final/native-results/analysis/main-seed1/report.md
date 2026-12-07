# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed1-66ev8zxs-r1-v1 | wait | 8 | 1 | complete | True | 14 | 0 |  |
| main-seed1-66ev8zxs-r1-v2 | cooperative | 8 | 1 | complete | True | 12 | 0 |  |
| main-seed1-66ev8zxs-r1-v3 | linux-signal | 8 | 1 | complete | True | 16 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed1-66ev8zxs-r1-v1 | wait | 8 | NewOrder | complete | 478944 | 262.252 / 582.206 / 745.519 / 1396.196 | 241.902 / 561.546 / 724.145 / 1347.999 | 15964.8 | 6 | 1408 | False |
| main-seed1-66ev8zxs-r1-v1 | wait | 8 | Payment | complete | 478172 | 249.306 / 568.748 / 731.439 / 1372.833 | 242.854 / 561.969 / 724.072 / 1353.892 | 15939.066666666668 | 0 | 1444 | False |
| main-seed1-66ev8zxs-r1-v1 | wait | 8 | Q2 | complete | 520955 | 819.891 / 1223.719 / 1447.171 / 1651.460 | 344.533 / 684.583 / 770.576 / 889.709 | 17364.7 | 0 | 0 | False |
| main-seed1-66ev8zxs-r1-v2 | cooperative | 8 | NewOrder | complete | 478322 | 328.995 / 735.404 / 932.754 / 1782.879 | 308.540 / 714.604 / 911.513 / 1731.120 | 15944.066666666668 | 2 | 2030 | False |
| main-seed1-66ev8zxs-r1-v2 | cooperative | 8 | Payment | complete | 477647 | 315.370 / 720.578 / 917.704 / 1686.640 | 308.900 / 713.710 / 910.737 / 1651.702 | 15921.566666666668 | 0 | 1969 | False |
| main-seed1-66ev8zxs-r1-v2 | cooperative | 8 | Q2 | complete | 465180 | 926.690 / 1396.237 / 1708.531 / 1881.648 | 389.550 / 794.088 / 922.597 / 1049.252 | 15505.6 | 0 | 0 | False |
| main-seed1-66ev8zxs-r1-v3 | linux-signal | 8 | NewOrder | complete | 478962 | 60.966 / 87.999 / 108.635 / 891.341 | 40.224 / 68.326 / 88.217 / 853.714 | 15965.4 | 43 | 1390 | False |
| main-seed1-66ev8zxs-r1-v3 | linux-signal | 8 | Payment | complete | 478199 | 46.515 / 74.819 / 95.971 / 904.468 | 40.205 / 68.357 / 88.549 / 871.704 | 15939.966666666667 | 2 | 1417 | False |
| main-seed1-66ev8zxs-r1-v3 | linux-signal | 8 | Q2 | complete | 483112 | 908.766 / 1359.922 / 1609.183 / 1955.002 | 370.376 / 737.780 / 832.466 / 1023.368 | 16103.2 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
