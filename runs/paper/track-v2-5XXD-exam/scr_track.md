# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/paper/v2-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.68** | 4.13 | 100 % | 0.941 | 1.26 |
| smoothed 0.25 s | **2.62** | 4.05 | 100 % | 0.461 | 0.99 |
| smoothed 0.5 s | **2.63** | 4.06 | 100 % | 0.473 | 1.04 |
| smoothed 1 s | **2.59** | 3.99 | 100 % | 0.290 | 0.78 |
| smoothed 2 s | **2.59** | 3.95 | 100 % | 0.260 | 0.69 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 3.1 (1.29) | 3.0 (0.97) | 3.0 (1.03) | 3.0 (0.75) | 3.0 (0.57) |
| run-526 | 2.6 (1.14) | 2.5 (0.91) | 2.5 (0.96) | 2.5 (0.72) | 2.5 (0.60) |
| run-527 | 2.2 (1.32) | 2.1 (1.06) | 2.1 (1.12) | 2.1 (0.84) | 2.1 (0.80) |
| run-528 | 2.8 (1.27) | 2.8 (1.02) | 2.8 (1.07) | 2.8 (0.83) | 2.8 (0.77) |
