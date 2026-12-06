# Queued TPC-C

Latency cells show n / p50 / p90 / p99 / p99.9. † p99.9 uses fewer than 1,000 samples.

| Run | Status | Phase | Type | Generated | Committed | Rejected | Cancelled | Window commits | Drain completions | Drain commits | Queue delay (µs) | End-to-end latency (µs) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| queued-signal-100-xdkdn6n5-r1-v1 | complete | measurement | All | 31,757 | 31,757 | 0 | 0 | 31,756 | 1 | 1 | 31,757 / 9.709 / 55.889 / 143.799 / 291.696 | 31,757 / 67.541 / 174.909 / 282.989 / 521.622 |
| queued-signal-100-xdkdn6n5-r1-v1 | complete | measurement | NewOrder | 6,018 | 6,018 | 0 | 0 | 6,018 | 0 | 0 | 6,018 / 22.944 / 47.282 / 76.008 / 620.645 | 6,018 / 38.835 / 64.054 / 97.870 / 635.704 |
| queued-signal-100-xdkdn6n5-r1-v1 | complete | measurement | Payment | 5,978 | 5,978 | 0 | 0 | 5,978 | 0 | 0 | 5,978 / 22.264 / 46.941 / 70.667 / 273.430 | 5,978 / 27.653 / 52.542 / 79.715 / 317.877 |
| queued-signal-100-xdkdn6n5-r1-v1 | complete | measurement | Q2 | 19,761 | 19,761 | 0 | 0 | 19,760 | 1 | 1 | 19,761 / 6.873 / 65.648 / 154.901 / 276.847 | 19,761 / 119.973 / 198.095 / 305.122 / 521.622 |
| queued-signal-100-xdkdn6n5-r1-v2 | complete | measurement | All | 60,255 | 60,239 | 16 | 0 | 60,238 | 1 | 1 | 60,239 / 29.106 / 113.711 / 220.789 / 489.309 | 60,239 / 103.762 / 281.365 / 412.750 / 661.704 |
| queued-signal-100-xdkdn6n5-r1-v2 | complete | measurement | NewOrder | 11,962 | 11,954 | 8 | 0 | 11,954 | 0 | 0 | 11,954 / 26.221 / 53.504 / 79.053 / 489.309 | 11,954 / 44.467 / 71.949 / 103.811 / 551.189 |
| queued-signal-100-xdkdn6n5-r1-v2 | complete | measurement | Payment | 12,030 | 12,022 | 8 | 0 | 12,022 | 0 | 0 | 12,022 / 26.080 / 53.834 / 79.364 / 768.972 | 12,022 / 31.872 / 59.575 / 87.750 / 774.523 |
| queued-signal-100-xdkdn6n5-r1-v2 | complete | measurement | Q2 | 36,263 | 36,263 | 0 | 0 | 36,262 | 1 | 1 | 36,263 / 37.663 / 141.695 / 237.481 / 362.573 | 36,263 / 187.994 / 311.374 / 434.894 / 640.732 |
