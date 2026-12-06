# Queued TPC-C

Latency cells show n / p50 / p90 / p99 / p99.9. † p99.9 uses fewer than 1,000 samples.

| Run | Status | Phase | Type | Generated | Committed | Rejected | Cancelled | Window commits | Drain completions | Drain commits | Queue delay (µs) | End-to-end latency (µs) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-25-d07_qsvw-r1-v1 | complete | measurement | All | 31,491 | 31,483 | 8 | 0 | 31,482 | 1 | 1 | 31,483 / 11.142 / 63.854 / 159.610 / 300.864 | 31,483 / 73.904 / 184.048 / 283.942 / 457.689 |
| queued-signal-25-d07_qsvw-r1-v1 | complete | measurement | NewOrder | 6,018 | 6,014 | 4 | 0 | 6,014 | 0 | 0 | 6,014 / 24.287 / 58.023 / 131.185 / 306.175 | 6,014 / 41.240 / 75.778 / 152.146 / 338.278 |
| queued-signal-25-d07_qsvw-r1-v1 | complete | measurement | Payment | 5,978 | 5,974 | 4 | 0 | 5,974 | 0 | 0 | 5,974 / 23.696 / 56.750 / 143.188 / 328.238 | 5,974 / 29.538 / 62.953 / 150.793 / 334.099 |
| queued-signal-25-d07_qsvw-r1-v1 | complete | measurement | Q2 | 19,495 | 19,495 | 0 | 0 | 19,494 | 1 | 1 | 19,495 / 7.134 / 68.663 / 169.039 / 273.591 | 19,495 / 121.356 / 208.325 / 303.870 / 488.760 |
| queued-signal-25-d07_qsvw-r1-v2 | complete | measurement | All | 60,427 | 60,426 | 1 | 0 | 60,422 | 4 | 4 | 60,426 / 26.922 / 117.949 / 230.247 / 409.165 | 60,426 / 113.781 / 277.940 / 415.066 / 630.354 |
| queued-signal-25-d07_qsvw-r1-v2 | complete | measurement | NewOrder | 11,962 | 11,962 | 0 | 0 | 11,962 | 0 | 0 | 11,962 / 24.678 / 68.833 / 165.572 / 439.063 | 11,962 / 41.330 / 86.628 / 182.204 / 513.948 |
| queued-signal-25-d07_qsvw-r1-v2 | complete | measurement | Payment | 12,030 | 12,029 | 1 | 0 | 12,029 | 0 | 0 | 12,029 / 24.859 / 70.467 / 163.698 / 735.088 | 12,029 / 30.189 / 76.177 / 171.383 / 739.045 |
| queued-signal-25-d07_qsvw-r1-v2 | complete | measurement | Q2 | 36,435 | 36,435 | 0 | 0 | 36,431 | 4 | 4 | 36,435 / 32.563 / 139.291 / 247.872 / 363.176 | 36,435 / 181.984 / 309.211 / 441.007 / 646.546 |
