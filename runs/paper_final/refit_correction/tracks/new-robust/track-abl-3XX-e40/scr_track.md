# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e40/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-abl-3XX-e40/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.71** | 5.36 | 100 % | 1.373 | 1.67 |
| smoothed 0.25 s | **2.66** | 5.19 | 100 % | 0.586 | 1.24 |
| smoothed 0.5 s | **2.65** | 5.21 | 100 % | 0.590 | 1.30 |
| smoothed 1 s | **2.63** | 5.11 | 100 % | 0.373 | 1.01 |
| smoothed 2 s | **2.61** | 5.15 | 100 % | 0.356 | 0.91 |
| real time 0.25 s, delay 0.25 s | **3.05** | 5.75 | 100 % | 0.614 | 1.37 |
| real time 0.5 s, delay 0.25 s | **2.62** | 5.12 | 100 % | 0.364 | 0.89 |
| real time 1 s, delay 0.25 s | **2.62** | 5.14 | 100 % | 0.370 | 0.91 |
| real time 2 s, delay 0.25 s | **2.58** | 5.22 | 100 % | 0.355 | 0.93 |
| real time 0.25 s, delay 0 s | **2.47** | 4.79 | 100 % | 0.526 | 1.15 |
| real time 0.5 s, delay 0 s | **2.67** | 5.23 | 100 % | 0.717 | 1.47 |
| real time 1 s, delay 0 s | **2.65** | 5.31 | 100 % | 0.496 | 1.25 |
| real time 2 s, delay 0 s | **2.85** | 5.81 | 100 % | 0.431 | 1.24 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.6 (1.39) | 2.6 (0.97) | 2.6 (1.02) | 2.6 (0.74) | 2.6 (0.71) | 2.9 (1.03) | 2.6 (0.68) | 2.6 (0.71) | 2.6 (0.74) | 2.4 (0.93) | 2.7 (1.18) | 2.6 (1.04) | 2.9 (1.00) |
| run-314 | 2.7 (1.54) | 2.7 (1.07) | 2.7 (1.13) | 2.7 (0.85) | 2.7 (0.63) | 2.9 (1.11) | 2.7 (0.72) | 2.7 (0.68) | 2.6 (0.63) | 2.5 (1.02) | 2.7 (1.32) | 2.7 (1.02) | 2.6 (0.82) |
| run-315 | 2.6 (1.86) | 2.4 (1.43) | 2.4 (1.51) | 2.4 (1.22) | 2.3 (1.08) | 2.9 (1.65) | 2.3 (1.09) | 2.3 (1.11) | 2.3 (1.06) | 2.2 (1.29) | 2.5 (1.68) | 2.5 (1.46) | 2.7 (1.39) |
| run-316 | 1.7 (1.54) | 1.6 (1.15) | 1.6 (1.21) | 1.5 (0.94) | 1.5 (0.92) | 2.1 (1.30) | 1.5 (0.85) | 1.5 (0.89) | 1.6 (0.97) | 1.6 (1.07) | 1.6 (1.33) | 1.5 (1.19) | 2.0 (1.36) |
| run-317 | 3.9 (2.03) | 4.0 (1.56) | 3.9 (1.65) | 4.0 (1.28) | 3.9 (1.22) | 4.6 (1.77) | 4.0 (1.12) | 3.9 (1.17) | 3.7 (1.23) | 3.6 (1.44) | 3.9 (1.85) | 4.0 (1.52) | 4.0 (1.62) |
