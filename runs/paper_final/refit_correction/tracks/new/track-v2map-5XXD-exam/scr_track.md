# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXD-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.08** | 4.18 | 100 % | 0.946 | 1.28 |
| smoothed 0.25 s | **2.01** | 4.06 | 100 % | 0.465 | 1.02 |
| smoothed 0.5 s | **2.02** | 4.08 | 100 % | 0.478 | 1.07 |
| smoothed 1 s | **1.99** | 4.00 | 100 % | 0.297 | 0.82 |
| smoothed 2 s | **1.99** | 4.00 | 100 % | 0.265 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 2.5 (1.30) | 2.4 (1.00) | 2.4 (1.05) | 2.4 (0.77) | 2.4 (0.61) |
| run-526 | 1.6 (1.18) | 1.5 (0.94) | 1.5 (0.99) | 1.4 (0.76) | 1.5 (0.63) |
| run-527 | 1.9 (1.34) | 1.9 (1.09) | 1.9 (1.14) | 1.9 (0.87) | 1.8 (0.82) |
| run-528 | 2.3 (1.30) | 2.3 (1.05) | 2.3 (1.10) | 2.3 (0.87) | 2.3 (0.78) |
