# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/paper/v2-5XXE-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.46** | 8.78 | 100 % | 0.723 | 0.99 |
| smoothed 0.25 s | **3.44** | 8.76 | 100 % | 0.365 | 0.83 |
| smoothed 0.5 s | **3.44** | 8.78 | 100 % | 0.370 | 0.86 |
| smoothed 1 s | **3.43** | 8.82 | 100 % | 0.238 | 0.70 |
| smoothed 2 s | **3.43** | 8.78 | 100 % | 0.215 | 0.62 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 3.2 (0.93) | 3.1 (0.74) | 3.2 (0.77) | 3.1 (0.62) | 3.1 (0.52) |
| run-530 | 3.4 (0.82) | 3.4 (0.63) | 3.4 (0.66) | 3.4 (0.52) | 3.3 (0.44) |
| run-531 | 4.3 (1.15) | 4.2 (1.10) | 4.2 (1.14) | 4.2 (0.95) | 4.3 (0.91) |
| run-532 | 3.1 (1.06) | 3.0 (0.85) | 3.0 (0.88) | 3.1 (0.70) | 3.0 (0.60) |
