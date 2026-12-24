# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX-seed1/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/repro__track-v2map-3XX-seed1/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.38** | 4.60 | 100 % | 1.310 | 1.61 |
| smoothed 0.25 s | **2.28** | 4.44 | 100 % | 0.560 | 1.19 |
| smoothed 0.5 s | **2.29** | 4.46 | 100 % | 0.567 | 1.26 |
| smoothed 1 s | **2.26** | 4.41 | 100 % | 0.368 | 0.99 |
| smoothed 2 s | **2.23** | 4.41 | 100 % | 0.354 | 0.92 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-313 | 2.0 (1.29) | 1.9 (0.94) | 1.9 (0.98) | 1.9 (0.77) | 1.9 (0.72) |
| run-314 | 2.1 (1.53) | 1.9 (1.07) | 2.0 (1.14) | 1.9 (0.84) | 2.0 (0.65) |
| run-315 | 2.5 (1.80) | 2.4 (1.38) | 2.4 (1.46) | 2.4 (1.19) | 2.4 (1.11) |
| run-316 | 1.7 (1.50) | 1.6 (1.14) | 1.6 (1.21) | 1.6 (0.93) | 1.5 (0.89) |
| run-317 | 3.6 (1.90) | 3.5 (1.43) | 3.5 (1.51) | 3.5 (1.23) | 3.4 (1.22) |
