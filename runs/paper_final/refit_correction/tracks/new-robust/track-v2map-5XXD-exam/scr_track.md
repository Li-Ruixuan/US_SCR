# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXD-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.02** | 4.34 | 100 % | 0.946 | 1.28 |
| smoothed 0.25 s | **1.96** | 4.24 | 100 % | 0.465 | 1.02 |
| smoothed 0.5 s | **1.97** | 4.26 | 100 % | 0.478 | 1.07 |
| smoothed 1 s | **1.93** | 4.19 | 100 % | 0.297 | 0.82 |
| smoothed 2 s | **1.91** | 4.13 | 100 % | 0.265 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 2.4 (1.30) | 2.4 (1.00) | 2.4 (1.05) | 2.3 (0.77) | 2.3 (0.61) |
| run-526 | 1.4 (1.18) | 1.3 (0.94) | 1.3 (0.99) | 1.2 (0.76) | 1.2 (0.63) |
| run-527 | 1.7 (1.34) | 1.7 (1.09) | 1.7 (1.14) | 1.7 (0.87) | 1.7 (0.82) |
| run-528 | 2.5 (1.30) | 2.5 (1.05) | 2.5 (1.10) | 2.5 (0.87) | 2.5 (0.78) |
