# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/v2map-5XXC-exam-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXD-exam-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.03** | 4.45 | 100 % | 0.943 | 1.28 |
| smoothed 0.25 s | **1.96** | 4.34 | 100 % | 0.465 | 1.02 |
| smoothed 0.5 s | **1.96** | 4.35 | 100 % | 0.478 | 1.07 |
| smoothed 1 s | **1.92** | 4.26 | 100 % | 0.295 | 0.81 |
| smoothed 2 s | **1.91** | 4.13 | 100 % | 0.265 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 2.4 (1.30) | 2.3 (0.99) | 2.3 (1.05) | 2.2 (0.76) | 2.2 (0.61) |
| run-526 | 1.4 (1.20) | 1.3 (0.95) | 1.3 (1.00) | 1.2 (0.76) | 1.2 (0.64) |
| run-527 | 1.7 (1.33) | 1.7 (1.08) | 1.7 (1.13) | 1.6 (0.87) | 1.7 (0.83) |
| run-528 | 2.6 (1.30) | 2.6 (1.05) | 2.6 (1.10) | 2.6 (0.86) | 2.6 (0.78) |
