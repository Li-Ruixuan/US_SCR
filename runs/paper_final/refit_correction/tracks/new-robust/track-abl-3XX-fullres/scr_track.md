# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-fullres/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-abl-3XX-fullres/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.53** | 4.49 | 100 % | 1.309 | 1.55 |
| smoothed 0.25 s | **2.51** | 4.30 | 100 % | 0.549 | 1.13 |
| smoothed 0.5 s | **2.51** | 4.34 | 100 % | 0.549 | 1.19 |
| smoothed 1 s | **2.50** | 4.27 | 100 % | 0.352 | 0.93 |
| smoothed 2 s | **2.48** | 4.26 | 100 % | 0.349 | 0.89 |
| real time 0.25 s, delay 0.25 s | **2.85** | 4.88 | 100 % | 0.578 | 1.27 |
| real time 0.5 s, delay 0.25 s | **2.48** | 4.19 | 100 % | 0.349 | 0.83 |
| real time 1 s, delay 0.25 s | **2.47** | 4.23 | 100 % | 0.356 | 0.87 |
| real time 2 s, delay 0.25 s | **2.52** | 4.43 | 100 % | 0.349 | 0.91 |
| real time 0.25 s, delay 0 s | **2.35** | 4.08 | 100 % | 0.496 | 1.06 |
| real time 0.5 s, delay 0 s | **2.55** | 4.44 | 100 % | 0.673 | 1.35 |
| real time 1 s, delay 0 s | **2.54** | 4.52 | 100 % | 0.471 | 1.16 |
| real time 2 s, delay 0 s | **2.80** | 5.39 | 100 % | 0.424 | 1.23 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.4 (1.25) | 2.3 (0.87) | 2.3 (0.91) | 2.2 (0.67) | 2.3 (0.68) | 2.7 (0.94) | 2.2 (0.63) | 2.3 (0.66) | 2.4 (0.70) | 2.2 (0.83) | 2.3 (1.06) | 2.4 (0.94) | 2.8 (0.97) |
| run-314 | 2.5 (1.41) | 2.7 (0.98) | 2.6 (1.04) | 2.6 (0.77) | 2.6 (0.60) | 2.6 (1.01) | 2.6 (0.65) | 2.7 (0.63) | 2.5 (0.60) | 2.5 (0.95) | 2.6 (1.21) | 2.5 (0.94) | 2.6 (0.81) |
| run-315 | 2.3 (1.73) | 2.2 (1.31) | 2.2 (1.38) | 2.2 (1.10) | 2.2 (1.06) | 2.6 (1.54) | 2.2 (1.01) | 2.2 (1.06) | 2.3 (1.07) | 2.0 (1.17) | 2.2 (1.51) | 2.3 (1.30) | 2.6 (1.36) |
| run-316 | 1.9 (1.43) | 1.9 (1.05) | 1.9 (1.10) | 1.8 (0.85) | 1.8 (0.87) | 2.3 (1.21) | 1.8 (0.78) | 1.8 (0.82) | 1.9 (0.91) | 1.8 (0.99) | 1.9 (1.24) | 1.9 (1.12) | 2.1 (1.30) |
| run-317 | 3.5 (1.91) | 3.5 (1.46) | 3.5 (1.53) | 3.6 (1.23) | 3.5 (1.22) | 4.0 (1.67) | 3.5 (1.09) | 3.5 (1.15) | 3.5 (1.25) | 3.3 (1.37) | 3.6 (1.72) | 3.7 (1.52) | 3.9 (1.71) |
