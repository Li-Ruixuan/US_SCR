# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e80/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/repro/map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.55** | 4.73 | 100 % | 1.342 | 1.63 |
| smoothed 0.25 s | **2.45** | 4.62 | 100 % | 0.576 | 1.22 |
| smoothed 0.5 s | **2.47** | 4.61 | 100 % | 0.577 | 1.28 |
| smoothed 1 s | **2.45** | 4.58 | 100 % | 0.370 | 1.00 |
| smoothed 2 s | **2.36** | 4.48 | 100 % | 0.352 | 0.91 |
| real time 0.25 s, delay 0.25 s | **2.74** | 4.93 | 100 % | 0.598 | 1.34 |
| real time 0.5 s, delay 0.25 s | **2.41** | 4.46 | 100 % | 0.361 | 0.89 |
| real time 1 s, delay 0.25 s | **2.41** | 4.44 | 100 % | 0.366 | 0.91 |
| real time 2 s, delay 0.25 s | **2.36** | 4.62 | 100 % | 0.354 | 0.93 |
| real time 0.25 s, delay 0 s | **2.47** | 4.59 | 100 % | 0.520 | 1.15 |
| real time 0.5 s, delay 0 s | **2.52** | 4.71 | 100 % | 0.704 | 1.44 |
| real time 1 s, delay 0 s | **2.50** | 4.82 | 100 % | 0.490 | 1.24 |
| real time 2 s, delay 0 s | **2.63** | 5.23 | 100 % | 0.430 | 1.25 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 3.3 (1.29) | 3.2 (0.92) | 3.2 (0.97) | 3.2 (0.71) | 3.3 (0.69) | 3.4 (0.97) | 3.2 (0.65) | 3.3 (0.68) | 3.3 (0.72) | 3.2 (0.89) | 3.2 (1.11) | 3.3 (0.99) | 3.4 (0.98) |
| run-314 | 2.6 (1.52) | 2.6 (1.07) | 2.6 (1.12) | 2.6 (0.84) | 2.5 (0.63) | 2.6 (1.09) | 2.6 (0.70) | 2.6 (0.67) | 2.5 (0.63) | 2.6 (1.02) | 2.7 (1.31) | 2.6 (1.01) | 2.6 (0.82) |
| run-315 | 2.2 (1.85) | 2.0 (1.44) | 2.0 (1.51) | 2.0 (1.23) | 1.9 (1.12) | 2.3 (1.64) | 1.9 (1.12) | 1.9 (1.15) | 1.9 (1.10) | 1.9 (1.32) | 2.1 (1.66) | 2.1 (1.45) | 2.2 (1.40) |
| run-316 | 2.0 (1.53) | 1.9 (1.15) | 2.0 (1.21) | 1.9 (0.94) | 1.8 (0.92) | 2.3 (1.29) | 1.8 (0.85) | 1.9 (0.89) | 1.8 (0.97) | 2.1 (1.11) | 2.0 (1.35) | 1.9 (1.21) | 2.0 (1.35) |
| run-317 | 2.7 (1.96) | 2.5 (1.50) | 2.5 (1.58) | 2.5 (1.25) | 2.4 (1.20) | 3.1 (1.70) | 2.5 (1.10) | 2.5 (1.15) | 2.4 (1.23) | 2.5 (1.41) | 2.6 (1.77) | 2.6 (1.52) | 2.8 (1.70) |
