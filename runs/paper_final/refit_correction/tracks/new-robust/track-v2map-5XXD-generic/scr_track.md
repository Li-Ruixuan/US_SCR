# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/v2map-5XXC-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXD-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.20** | 3.62 | 100 % | 0.959 | 1.29 |
| smoothed 0.25 s | **2.13** | 3.49 | 100 % | 0.471 | 1.02 |
| smoothed 0.5 s | **2.14** | 3.52 | 100 % | 0.485 | 1.07 |
| smoothed 1 s | **2.08** | 3.44 | 100 % | 0.296 | 0.81 |
| smoothed 2 s | **2.09** | 3.41 | 100 % | 0.262 | 0.69 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 1.7 (1.29) | 1.7 (0.96) | 1.7 (1.02) | 1.6 (0.73) | 1.6 (0.57) |
| run-526 | 1.9 (1.20) | 1.9 (0.95) | 1.9 (1.01) | 1.8 (0.75) | 1.8 (0.60) |
| run-527 | 2.6 (1.38) | 2.5 (1.11) | 2.5 (1.17) | 2.5 (0.88) | 2.5 (0.83) |
| run-528 | 2.5 (1.30) | 2.4 (1.05) | 2.5 (1.11) | 2.4 (0.87) | 2.4 (0.77) |
