# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e40/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/repro/map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.60** | 4.71 | 100 % | 1.369 | 1.67 |
| smoothed 0.25 s | **2.51** | 4.55 | 100 % | 0.586 | 1.23 |
| smoothed 0.5 s | **2.51** | 4.55 | 100 % | 0.589 | 1.30 |
| smoothed 1 s | **2.50** | 4.51 | 100 % | 0.372 | 1.00 |
| smoothed 2 s | **2.45** | 4.48 | 100 % | 0.355 | 0.91 |
| real time 0.25 s, delay 0.25 s | **2.75** | 4.98 | 100 % | 0.612 | 1.37 |
| real time 0.5 s, delay 0.25 s | **2.47** | 4.45 | 100 % | 0.363 | 0.89 |
| real time 1 s, delay 0.25 s | **2.46** | 4.43 | 100 % | 0.369 | 0.92 |
| real time 2 s, delay 0.25 s | **2.45** | 4.49 | 100 % | 0.354 | 0.92 |
| real time 0.25 s, delay 0 s | **2.49** | 4.48 | 100 % | 0.525 | 1.15 |
| real time 0.5 s, delay 0 s | **2.54** | 4.66 | 100 % | 0.713 | 1.46 |
| real time 1 s, delay 0 s | **2.50** | 4.70 | 100 % | 0.492 | 1.23 |
| real time 2 s, delay 0 s | **2.60** | 5.13 | 100 % | 0.427 | 1.22 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 3.2 (1.38) | 3.2 (0.96) | 3.2 (1.02) | 3.2 (0.74) | 3.2 (0.71) | 3.4 (1.02) | 3.2 (0.68) | 3.2 (0.71) | 3.2 (0.73) | 3.2 (0.92) | 3.2 (1.17) | 3.2 (1.02) | 3.3 (0.99) |
| run-314 | 2.7 (1.53) | 2.6 (1.07) | 2.6 (1.13) | 2.6 (0.85) | 2.5 (0.63) | 2.8 (1.10) | 2.6 (0.72) | 2.6 (0.68) | 2.6 (0.63) | 2.6 (1.02) | 2.6 (1.31) | 2.7 (1.01) | 2.7 (0.82) |
| run-315 | 2.3 (1.86) | 2.1 (1.43) | 2.2 (1.50) | 2.1 (1.21) | 2.0 (1.09) | 2.3 (1.65) | 2.0 (1.10) | 2.1 (1.12) | 2.0 (1.06) | 2.1 (1.29) | 2.2 (1.65) | 2.1 (1.43) | 2.2 (1.36) |
| run-316 | 2.0 (1.53) | 1.8 (1.15) | 1.8 (1.20) | 1.8 (0.94) | 1.8 (0.93) | 2.1 (1.29) | 1.8 (0.86) | 1.8 (0.90) | 1.8 (0.98) | 2.1 (1.07) | 1.9 (1.32) | 1.8 (1.17) | 2.0 (1.34) |
| run-317 | 2.9 (2.02) | 2.8 (1.55) | 2.8 (1.64) | 2.7 (1.28) | 2.7 (1.21) | 3.2 (1.76) | 2.7 (1.12) | 2.6 (1.17) | 2.6 (1.22) | 2.5 (1.44) | 2.8 (1.83) | 2.7 (1.50) | 2.8 (1.61) |
