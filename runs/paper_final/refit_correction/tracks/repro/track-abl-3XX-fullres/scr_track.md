# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-fullres/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/repro/track-abl-3XX-fullres/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.58** | 4.28 | 100 % | 1.304 | 1.54 |
| smoothed 0.25 s | **2.52** | 4.10 | 100 % | 0.549 | 1.13 |
| smoothed 0.5 s | **2.52** | 4.14 | 100 % | 0.548 | 1.19 |
| smoothed 1 s | **2.51** | 4.10 | 100 % | 0.352 | 0.92 |
| smoothed 2 s | **2.53** | 4.07 | 100 % | 0.348 | 0.89 |
| real time 0.25 s, delay 0.25 s | **2.82** | 4.50 | 100 % | 0.576 | 1.27 |
| real time 0.5 s, delay 0.25 s | **2.50** | 4.06 | 100 % | 0.349 | 0.83 |
| real time 1 s, delay 0.25 s | **2.51** | 4.08 | 100 % | 0.356 | 0.87 |
| real time 2 s, delay 0.25 s | **2.53** | 4.09 | 100 % | 0.348 | 0.91 |
| real time 0.25 s, delay 0 s | **2.57** | 4.07 | 100 % | 0.495 | 1.06 |
| real time 0.5 s, delay 0 s | **2.56** | 4.21 | 100 % | 0.670 | 1.33 |
| real time 1 s, delay 0 s | **2.57** | 4.25 | 100 % | 0.467 | 1.14 |
| real time 2 s, delay 0 s | **2.71** | 4.84 | 100 % | 0.420 | 1.21 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 3.1 (1.25) | 3.1 (0.86) | 3.1 (0.90) | 3.1 (0.67) | 3.1 (0.68) | 3.3 (0.93) | 3.1 (0.63) | 3.1 (0.66) | 3.1 (0.70) | 3.1 (0.83) | 3.1 (1.04) | 3.1 (0.92) | 3.2 (0.96) |
| run-314 | 2.8 (1.41) | 2.8 (0.98) | 2.8 (1.04) | 2.8 (0.77) | 2.8 (0.60) | 2.9 (1.01) | 2.8 (0.65) | 2.8 (0.64) | 2.9 (0.60) | 2.9 (0.95) | 2.8 (1.21) | 2.9 (0.94) | 3.0 (0.80) |
| run-315 | 2.4 (1.72) | 2.4 (1.31) | 2.4 (1.37) | 2.3 (1.10) | 2.4 (1.06) | 2.5 (1.53) | 2.4 (1.01) | 2.4 (1.07) | 2.3 (1.07) | 2.3 (1.17) | 2.4 (1.49) | 2.2 (1.26) | 2.4 (1.33) |
| run-316 | 1.9 (1.41) | 1.8 (1.04) | 1.8 (1.09) | 1.7 (0.85) | 1.8 (0.87) | 2.3 (1.20) | 1.7 (0.78) | 1.8 (0.82) | 1.8 (0.92) | 2.0 (0.98) | 1.8 (1.21) | 1.9 (1.09) | 2.0 (1.28) |
| run-317 | 2.7 (1.90) | 2.6 (1.46) | 2.6 (1.53) | 2.5 (1.24) | 2.5 (1.22) | 3.1 (1.66) | 2.5 (1.10) | 2.5 (1.16) | 2.5 (1.25) | 2.6 (1.38) | 2.7 (1.71) | 2.7 (1.51) | 3.0 (1.70) |
