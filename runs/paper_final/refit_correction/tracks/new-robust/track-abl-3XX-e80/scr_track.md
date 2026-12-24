# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e80/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-abl-3XX-e80/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.58** | 5.11 | 100 % | 1.346 | 1.64 |
| smoothed 0.25 s | **2.50** | 4.99 | 100 % | 0.575 | 1.22 |
| smoothed 0.5 s | **2.51** | 5.06 | 100 % | 0.577 | 1.28 |
| smoothed 1 s | **2.46** | 4.96 | 100 % | 0.370 | 1.00 |
| smoothed 2 s | **2.44** | 4.99 | 100 % | 0.352 | 0.91 |
| real time 0.25 s, delay 0.25 s | **2.90** | 5.57 | 100 % | 0.600 | 1.34 |
| real time 0.5 s, delay 0.25 s | **2.44** | 4.94 | 100 % | 0.361 | 0.88 |
| real time 1 s, delay 0.25 s | **2.45** | 4.93 | 100 % | 0.365 | 0.90 |
| real time 2 s, delay 0.25 s | **2.46** | 5.12 | 100 % | 0.354 | 0.93 |
| real time 0.25 s, delay 0 s | **2.36** | 4.65 | 100 % | 0.520 | 1.15 |
| real time 0.5 s, delay 0 s | **2.52** | 5.05 | 100 % | 0.706 | 1.45 |
| real time 1 s, delay 0 s | **2.53** | 5.12 | 100 % | 0.494 | 1.25 |
| real time 2 s, delay 0 s | **2.75** | 5.74 | 100 % | 0.434 | 1.26 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.5 (1.30) | 2.4 (0.92) | 2.4 (0.97) | 2.3 (0.71) | 2.4 (0.69) | 2.7 (0.98) | 2.4 (0.65) | 2.4 (0.68) | 2.4 (0.73) | 2.3 (0.89) | 2.4 (1.12) | 2.5 (1.01) | 2.6 (0.99) |
| run-314 | 2.4 (1.53) | 2.3 (1.07) | 2.3 (1.13) | 2.3 (0.84) | 2.2 (0.63) | 2.4 (1.10) | 2.3 (0.70) | 2.3 (0.67) | 2.2 (0.63) | 2.2 (1.02) | 2.3 (1.31) | 2.3 (1.02) | 2.3 (0.83) |
| run-315 | 2.6 (1.85) | 2.4 (1.43) | 2.4 (1.50) | 2.3 (1.23) | 2.4 (1.10) | 2.9 (1.64) | 2.3 (1.11) | 2.3 (1.13) | 2.3 (1.09) | 2.2 (1.31) | 2.5 (1.67) | 2.5 (1.47) | 2.9 (1.43) |
| run-316 | 1.8 (1.54) | 1.6 (1.16) | 1.7 (1.22) | 1.6 (0.94) | 1.6 (0.91) | 2.1 (1.29) | 1.6 (0.84) | 1.6 (0.87) | 1.7 (0.96) | 1.7 (1.11) | 1.7 (1.37) | 1.7 (1.23) | 2.0 (1.36) |
| run-317 | 3.6 (1.97) | 3.7 (1.50) | 3.7 (1.59) | 3.7 (1.25) | 3.6 (1.20) | 4.3 (1.71) | 3.7 (1.10) | 3.7 (1.15) | 3.6 (1.24) | 3.4 (1.40) | 3.7 (1.78) | 3.8 (1.53) | 3.9 (1.71) |
