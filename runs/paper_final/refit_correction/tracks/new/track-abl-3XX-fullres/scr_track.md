# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-fullres/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-abl-3XX-fullres/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.37** | 5.15 | 100 % | 1.309 | 1.55 |
| smoothed 0.25 s | **3.27** | 5.06 | 100 % | 0.549 | 1.13 |
| smoothed 0.5 s | **3.29** | 5.11 | 100 % | 0.549 | 1.19 |
| smoothed 1 s | **3.23** | 5.07 | 100 % | 0.352 | 0.93 |
| smoothed 2 s | **3.20** | 5.02 | 100 % | 0.349 | 0.89 |
| real time 0.25 s, delay 0.25 s | **3.61** | 5.64 | 100 % | 0.578 | 1.27 |
| real time 0.5 s, delay 0.25 s | **3.19** | 5.01 | 100 % | 0.349 | 0.83 |
| real time 1 s, delay 0.25 s | **3.19** | 4.99 | 100 % | 0.356 | 0.87 |
| real time 2 s, delay 0.25 s | **3.30** | 5.14 | 100 % | 0.349 | 0.91 |
| real time 0.25 s, delay 0 s | **3.10** | 4.80 | 100 % | 0.496 | 1.06 |
| real time 0.5 s, delay 0 s | **3.30** | 5.14 | 100 % | 0.673 | 1.35 |
| real time 1 s, delay 0 s | **3.32** | 5.24 | 100 % | 0.471 | 1.16 |
| real time 2 s, delay 0 s | **3.51** | 6.03 | 100 % | 0.424 | 1.23 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.6 (1.26) | 2.5 (0.87) | 2.5 (0.91) | 2.5 (0.67) | 2.5 (0.68) | 2.8 (0.94) | 2.5 (0.63) | 2.5 (0.66) | 2.6 (0.70) | 2.4 (0.83) | 2.6 (1.06) | 2.6 (0.94) | 2.9 (0.97) |
| run-314 | 2.9 (1.41) | 2.8 (0.98) | 2.9 (1.04) | 2.8 (0.77) | 2.8 (0.60) | 3.0 (1.01) | 2.8 (0.65) | 2.8 (0.63) | 2.8 (0.60) | 2.8 (0.95) | 2.9 (1.21) | 2.8 (0.94) | 2.9 (0.81) |
| run-315 | 3.6 (1.73) | 3.6 (1.31) | 3.6 (1.38) | 3.5 (1.10) | 3.5 (1.06) | 3.8 (1.54) | 3.5 (1.01) | 3.5 (1.06) | 3.5 (1.07) | 3.4 (1.17) | 3.6 (1.51) | 3.5 (1.30) | 3.8 (1.36) |
| run-316 | 3.1 (1.43) | 3.0 (1.05) | 3.0 (1.10) | 3.0 (0.85) | 3.0 (0.87) | 3.3 (1.21) | 3.0 (0.78) | 3.0 (0.82) | 3.0 (0.91) | 3.0 (0.99) | 3.0 (1.24) | 3.0 (1.12) | 3.1 (1.30) |
| run-317 | 4.7 (1.91) | 4.4 (1.46) | 4.5 (1.53) | 4.3 (1.23) | 4.2 (1.22) | 5.2 (1.66) | 4.1 (1.09) | 4.1 (1.15) | 4.6 (1.25) | 4.0 (1.37) | 4.5 (1.72) | 4.7 (1.51) | 5.0 (1.71) |
