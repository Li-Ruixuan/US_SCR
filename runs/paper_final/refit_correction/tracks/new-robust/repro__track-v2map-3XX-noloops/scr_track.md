# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX-noloops/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/repro__track-v2map-3XX-noloops/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.49** | 8.33 | 100 % | 1.389 | 1.81 |
| smoothed 0.25 s | **5.45** | 8.21 | 100 % | 0.613 | 1.40 |
| smoothed 0.5 s | **5.46** | 8.23 | 100 % | 0.621 | 1.47 |
| smoothed 1 s | **5.43** | 8.15 | 100 % | 0.412 | 1.17 |
| smoothed 2 s | **5.43** | 8.05 | 100 % | 0.384 | 1.05 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-313 | 5.7 (1.41) | 5.6 (1.03) | 5.6 (1.09) | 5.7 (0.83) | 5.7 (0.74) |
| run-314 | 7.8 (1.64) | 7.9 (1.18) | 7.9 (1.24) | 8.0 (0.94) | 7.9 (0.72) |
| run-315 | 4.2 (2.05) | 4.1 (1.64) | 4.2 (1.72) | 4.1 (1.41) | 4.2 (1.26) |
| run-316 | 4.3 (1.70) | 4.2 (1.34) | 4.3 (1.41) | 4.1 (1.15) | 4.2 (1.05) |
| run-317 | 5.4 (2.27) | 5.4 (1.80) | 5.4 (1.89) | 5.2 (1.53) | 5.1 (1.47) |
