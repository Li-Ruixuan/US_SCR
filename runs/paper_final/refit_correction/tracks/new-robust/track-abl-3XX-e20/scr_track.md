# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e20/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-abl-3XX-e20/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.79** | 5.27 | 100 % | 1.463 | 1.79 |
| smoothed 0.25 s | **2.66** | 5.03 | 100 % | 0.618 | 1.32 |
| smoothed 0.5 s | **2.65** | 5.07 | 100 % | 0.626 | 1.39 |
| smoothed 1 s | **2.62** | 5.04 | 100 % | 0.388 | 1.07 |
| smoothed 2 s | **2.61** | 4.96 | 100 % | 0.364 | 0.95 |
| real time 0.25 s, delay 0.25 s | **3.07** | 5.69 | 100 % | 0.646 | 1.45 |
| real time 0.5 s, delay 0.25 s | **2.59** | 4.99 | 100 % | 0.376 | 0.94 |
| real time 1 s, delay 0.25 s | **2.58** | 4.99 | 100 % | 0.380 | 0.96 |
| real time 2 s, delay 0.25 s | **2.62** | 5.09 | 100 % | 0.360 | 0.94 |
| real time 0.25 s, delay 0 s | **2.48** | 4.71 | 100 % | 0.559 | 1.23 |
| real time 0.5 s, delay 0 s | **2.71** | 5.10 | 100 % | 0.763 | 1.57 |
| real time 1 s, delay 0 s | **2.70** | 5.18 | 100 % | 0.525 | 1.33 |
| real time 2 s, delay 0 s | **2.91** | 5.66 | 100 % | 0.440 | 1.26 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.9 (1.51) | 2.9 (1.03) | 2.8 (1.10) | 2.9 (0.78) | 2.9 (0.71) | 3.2 (1.10) | 2.8 (0.70) | 2.9 (0.72) | 2.9 (0.73) | 2.6 (0.99) | 2.9 (1.30) | 2.9 (1.11) | 3.1 (1.01) |
| run-314 | 2.7 (1.62) | 2.6 (1.11) | 2.6 (1.17) | 2.5 (0.87) | 2.5 (0.66) | 2.8 (1.14) | 2.5 (0.74) | 2.5 (0.71) | 2.5 (0.65) | 2.4 (1.05) | 2.6 (1.35) | 2.5 (1.06) | 2.5 (0.85) |
| run-315 | 2.9 (2.07) | 2.7 (1.61) | 2.7 (1.70) | 2.6 (1.38) | 2.6 (1.18) | 3.1 (1.82) | 2.6 (1.22) | 2.6 (1.23) | 2.6 (1.14) | 2.4 (1.47) | 2.7 (1.89) | 2.8 (1.64) | 3.1 (1.48) |
| run-316 | 1.6 (1.63) | 1.5 (1.20) | 1.5 (1.27) | 1.4 (0.98) | 1.4 (0.94) | 1.9 (1.35) | 1.4 (0.88) | 1.4 (0.91) | 1.6 (0.99) | 1.6 (1.12) | 1.6 (1.41) | 1.5 (1.24) | 1.9 (1.36) |
| run-317 | 3.9 (2.11) | 3.7 (1.62) | 3.6 (1.72) | 3.7 (1.34) | 3.6 (1.26) | 4.4 (1.83) | 3.6 (1.17) | 3.5 (1.22) | 3.6 (1.22) | 3.4 (1.48) | 3.8 (1.91) | 3.7 (1.58) | 4.0 (1.59) |
