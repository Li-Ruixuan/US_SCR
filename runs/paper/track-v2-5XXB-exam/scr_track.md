# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/paper/v2-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.88** | 6.44 | 100 % | 1.096 | 1.42 |
| smoothed 0.25 s | **2.83** | 6.30 | 100 % | 0.493 | 1.10 |
| smoothed 0.5 s | **2.84** | 6.31 | 100 % | 0.495 | 1.15 |
| smoothed 1 s | **2.84** | 6.31 | 100 % | 0.298 | 0.90 |
| smoothed 2 s | **2.83** | 6.19 | 100 % | 0.244 | 0.72 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 3.0 (1.34) | 3.0 (1.04) | 3.0 (1.08) | 3.0 (0.84) | 3.0 (0.72) |
| run-510 | 2.7 (1.35) | 2.6 (0.99) | 2.6 (1.04) | 2.6 (0.78) | 2.6 (0.56) |
| run-511 | 1.8 (1.13) | 1.7 (0.78) | 1.8 (0.83) | 1.7 (0.59) | 1.7 (0.45) |
| run-512 | 3.3 (1.63) | 3.3 (1.22) | 3.3 (1.27) | 3.3 (0.95) | 3.3 (0.70) |
| run-513 | 2.6 (1.51) | 2.5 (1.16) | 2.5 (1.21) | 2.5 (0.93) | 2.5 (0.69) |
| run-514 | 3.2 (1.70) | 3.2 (1.41) | 3.2 (1.47) | 3.2 (1.21) | 3.2 (1.06) |
| run-515 | 3.2 (1.14) | 3.1 (0.93) | 3.1 (0.97) | 3.1 (0.82) | 3.2 (0.72) |
| run-516 | 3.2 (1.55) | 3.2 (1.23) | 3.2 (1.29) | 3.1 (1.05) | 3.1 (0.88) |
