# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/v2map-3XX-room301/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-3XX-room301/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.70** | 5.97 | 100 % | 1.432 | 1.87 |
| smoothed 0.25 s | **3.55** | 5.86 | 100 % | 0.651 | 1.45 |
| smoothed 0.5 s | **3.57** | 5.90 | 100 % | 0.655 | 1.52 |
| smoothed 1 s | **3.55** | 5.86 | 100 % | 0.444 | 1.23 |
| smoothed 2 s | **3.52** | 5.82 | 100 % | 0.436 | 1.15 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-315 | 3.8 (1.93) | 3.7 (1.52) | 3.7 (1.59) | 3.7 (1.31) | 3.7 (1.19) |
| run-316 | 2.6 (1.60) | 2.4 (1.21) | 2.4 (1.27) | 2.3 (0.99) | 2.3 (0.94) |
| run-317 | 4.7 (2.08) | 4.6 (1.63) | 4.6 (1.70) | 4.6 (1.39) | 4.5 (1.33) |
