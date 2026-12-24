# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/repro__track-v2map-3XX-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.41** | 5.03 | 100 % | 1.325 | 1.62 |
| smoothed 0.25 s | **2.27** | 4.87 | 100 % | 0.564 | 1.21 |
| smoothed 0.5 s | **2.28** | 4.89 | 100 % | 0.569 | 1.28 |
| smoothed 1 s | **2.25** | 4.85 | 100 % | 0.370 | 1.00 |
| smoothed 2 s | **2.19** | 4.92 | 100 % | 0.354 | 0.92 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-313 | 2.0 (1.29) | 1.8 (0.95) | 1.8 (0.99) | 1.8 (0.76) | 1.8 (0.71) |
| run-314 | 2.1 (1.52) | 2.0 (1.05) | 2.0 (1.12) | 2.0 (0.81) | 2.0 (0.62) |
| run-315 | 2.5 (1.86) | 2.3 (1.45) | 2.3 (1.53) | 2.3 (1.25) | 2.2 (1.18) |
| run-316 | 1.8 (1.51) | 1.6 (1.14) | 1.7 (1.20) | 1.6 (0.92) | 1.6 (0.90) |
| run-317 | 3.6 (1.93) | 3.5 (1.48) | 3.5 (1.56) | 3.5 (1.26) | 3.3 (1.20) |
