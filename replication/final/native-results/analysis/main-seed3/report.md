# Experiment collection report

native x86-64 Linux bighusky2, performance candidate

Measurement arrival cohorts; each row is one repetition, with no pooling. Latencies are committed requests including drain commits, in microseconds, using nearest rank. Throughput counts only commits before cutoff. The CSV also retains global/local queue and scheduled latency, all outcome counts, attempts, aborts, and sample counts.

Outstanding at cutoff includes pending global, queued, running/suspended, and due-but-not-generated requests. Unaccounted at exit is known only for a reconciled terminal trace. It excludes recorded cancellation/rejection; these remain separate outcomes. Unknown is never zero.

| run_id | policy | workers | repeat | status | reconciled | outstanding_at_cutoff | unaccounted_at_exit | issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed3-g_sznf8k-r1-v1 | linux-signal | 8 | 1 | complete | True | 14 | 0 |  |
| main-seed3-g_sznf8k-r1-v2 | wait | 8 | 1 | complete | True | 16 | 0 |  |
| main-seed3-g_sznf8k-r1-v3 | cooperative | 8 | 1 | complete | True | 16 | 0 |  |

| Run | Policy | Workers | Type | Status | n | Latency p50/p90/p99/p99.9 (µs) | Queue p50/p90/p99/p99.9 (µs) | Window txn/s | Aborts | Not committed | p99.9 <1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main-seed3-g_sznf8k-r1-v1 | linux-signal | 8 | NewOrder | complete | 478831 | 65.267 / 92.831 / 114.242 / 1069.311 | 40.163 / 72.856 / 93.627 / 1000.282 | 15961.033333333333 | 50 | 1521 | False |
| main-seed3-g_sznf8k-r1-v1 | linux-signal | 8 | Payment | complete | 478030 | 46.400 / 79.487 / 101.096 / 952.649 | 40.135 / 72.903 / 93.460 / 912.396 | 15934.333333333334 | 4 | 1586 | False |
| main-seed3-g_sznf8k-r1-v1 | linux-signal | 8 | Q2 | complete | 480470 | 913.894 / 1368.861 / 1618.774 / 1936.887 | 373.207 / 742.580 / 838.129 / 953.331 | 16015.2 | 0 | 0 | False |
| main-seed3-g_sznf8k-r1-v2 | wait | 8 | NewOrder | complete | 478874 | 262.881 / 584.467 / 748.994 / 1486.801 | 242.604 / 561.596 / 727.817 / 1437.477 | 15962.466666666667 | 4 | 1478 | False |
| main-seed3-g_sznf8k-r1-v2 | wait | 8 | Payment | complete | 478107 | 249.015 / 567.570 / 734.905 / 1422.670 | 242.715 / 560.825 / 727.747 / 1397.380 | 15936.9 | 0 | 1509 | False |
| main-seed3-g_sznf8k-r1-v2 | wait | 8 | Q2 | complete | 521896 | 819.644 / 1223.365 / 1448.010 / 1634.302 | 346.853 / 685.661 / 770.619 / 834.252 | 17396.0 | 0 | 0 | False |
| main-seed3-g_sznf8k-r1-v3 | cooperative | 8 | NewOrder | complete | 478618 | 325.745 / 730.982 / 928.634 / 1716.540 | 305.220 / 710.112 / 907.420 / 1669.245 | 15953.933333333332 | 5 | 1734 | False |
| main-seed3-g_sznf8k-r1-v3 | cooperative | 8 | Payment | complete | 477922 | 311.084 / 718.955 / 913.672 / 1653.352 | 304.641 / 712.222 / 906.761 / 1636.934 | 15930.733333333334 | 0 | 1694 | False |
| main-seed3-g_sznf8k-r1-v3 | cooperative | 8 | Q2 | complete | 466841 | 920.944 / 1391.526 / 1701.439 / 1886.599 | 387.407 / 792.595 / 927.894 / 1008.663 | 15560.833333333334 | 0 | 0 | False |

Failed/incomplete runs are retained for diagnosis and must be excluded from performance claims.
