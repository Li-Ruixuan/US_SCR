# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/paper/v2-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **1.67** | 3.33 | 100 % | 0.623 | 0.80 |
| smoothed 0.25 s | **1.63** | 3.28 | 100 % | 0.294 | 0.62 |
| smoothed 0.5 s | **1.63** | 3.29 | 100 % | 0.297 | 0.65 |
| smoothed 1 s | **1.61** | 3.27 | 100 % | 0.190 | 0.51 |
| smoothed 2 s | **1.60** | 3.26 | 100 % | 0.169 | 0.43 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 1.4 (0.63) | 1.3 (0.48) | 1.3 (0.49) | 1.3 (0.38) | 1.3 (0.35) |
| run-518 | 1.2 (0.55) | 1.2 (0.40) | 1.2 (0.42) | 1.2 (0.32) | 1.2 (0.27) |
| run-519 | 1.7 (0.61) | 1.6 (0.47) | 1.6 (0.49) | 1.6 (0.39) | 1.6 (0.34) |
| run-520 | 1.7 (0.92) | 1.6 (0.72) | 1.6 (0.76) | 1.6 (0.60) | 1.6 (0.52) |
| run-521 | 1.1 (0.72) | 1.1 (0.57) | 1.1 (0.59) | 1.1 (0.47) | 1.1 (0.40) |
| run-522 | 1.2 (0.64) | 1.1 (0.49) | 1.1 (0.51) | 1.1 (0.42) | 1.1 (0.36) |
| run-523 | 2.8 (1.40) | 2.7 (1.14) | 2.7 (1.19) | 2.7 (0.94) | 2.7 (0.76) |
| run-524 | 2.4 (0.95) | 2.3 (0.71) | 2.3 (0.75) | 2.3 (0.57) | 2.3 (0.45) |
