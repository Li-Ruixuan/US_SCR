# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX-noloops/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/repro__track-v2map-3XX-noloops/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.02** | 8.00 | 100 % | 1.389 | 1.81 |
| smoothed 0.25 s | **4.96** | 7.78 | 100 % | 0.613 | 1.40 |
| smoothed 0.5 s | **4.97** | 7.81 | 100 % | 0.621 | 1.47 |
| smoothed 1 s | **4.94** | 7.71 | 100 % | 0.412 | 1.17 |
| smoothed 2 s | **4.94** | 7.62 | 100 % | 0.384 | 1.05 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-313 | 4.7 (1.41) | 4.6 (1.03) | 4.6 (1.09) | 4.5 (0.83) | 4.5 (0.74) |
| run-314 | 6.6 (1.64) | 6.7 (1.18) | 6.7 (1.24) | 6.7 (0.94) | 6.8 (0.72) |
| run-315 | 4.4 (2.05) | 4.4 (1.64) | 4.4 (1.72) | 4.4 (1.41) | 4.5 (1.26) |
| run-316 | 3.9 (1.70) | 3.9 (1.34) | 3.9 (1.41) | 3.9 (1.15) | 3.9 (1.05) |
| run-317 | 5.4 (2.27) | 5.2 (1.80) | 5.2 (1.89) | 5.1 (1.53) | 5.1 (1.47) |
