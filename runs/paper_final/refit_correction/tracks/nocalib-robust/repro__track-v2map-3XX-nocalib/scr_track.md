# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX-nocalib/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/nocalib-robust/repro__track-v2map-3XX-nocalib/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.40** | 9.63 | 100 % | 1.342 | 1.74 |
| smoothed 0.25 s | **6.36** | 9.44 | 100 % | 0.598 | 1.34 |
| smoothed 0.5 s | **6.34** | 9.45 | 100 % | 0.602 | 1.40 |
| smoothed 1 s | **6.37** | 9.42 | 100 % | 0.400 | 1.15 |
| smoothed 2 s | **6.36** | 9.33 | 100 % | 0.382 | 1.06 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-313 | 6.7 (1.32) | 6.9 (0.94) | 6.8 (0.98) | 6.9 (0.75) | 6.9 (0.71) |
| run-314 | 4.7 (1.58) | 4.6 (1.12) | 4.6 (1.18) | 4.6 (0.88) | 4.6 (0.66) |
| run-315 | 6.1 (1.96) | 5.9 (1.55) | 6.0 (1.63) | 5.9 (1.37) | 5.9 (1.26) |
| run-316 | 5.4 (1.61) | 5.4 (1.27) | 5.3 (1.33) | 5.4 (1.08) | 5.2 (1.06) |
| run-317 | 9.0 (2.23) | 9.0 (1.84) | 9.0 (1.90) | 9.0 (1.65) | 9.1 (1.62) |
