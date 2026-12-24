# Single-model tracking: SCR alone on every 2th row (test_5XXD, `runs/v2map-5XXC-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXD-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.20** | 5.67 | 100 % | 0.959 | 1.29 |
| smoothed 0.25 s | **4.15** | 5.58 | 100 % | 0.471 | 1.02 |
| smoothed 0.5 s | **4.16** | 5.59 | 100 % | 0.485 | 1.07 |
| smoothed 1 s | **4.11** | 5.52 | 100 % | 0.296 | 0.81 |
| smoothed 2 s | **4.12** | 5.53 | 100 % | 0.262 | 0.69 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-525 | 3.4 (1.29) | 3.3 (0.96) | 3.3 (1.02) | 3.3 (0.73) | 3.3 (0.57) |
| run-526 | 4.3 (1.20) | 4.3 (0.95) | 4.3 (1.01) | 4.2 (0.75) | 4.3 (0.60) |
| run-527 | 4.7 (1.38) | 4.7 (1.11) | 4.7 (1.17) | 4.7 (0.88) | 4.7 (0.83) |
| run-528 | 4.4 (1.30) | 4.3 (1.05) | 4.4 (1.11) | 4.2 (0.87) | 4.2 (0.77) |
