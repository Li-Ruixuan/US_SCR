# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/dec_oldX_kabsch/repro__track-v2map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.65** | 4.83 | 100 % | 1.316 | 1.60 |
| smoothed 0.25 s | **2.55** | 4.67 | 100 % | 0.569 | 1.19 |
| smoothed 0.5 s | **2.56** | 4.70 | 100 % | 0.573 | 1.26 |
| smoothed 1 s | **2.51** | 4.59 | 100 % | 0.366 | 0.98 |
| smoothed 2 s | **2.55** | 4.62 | 100 % | 0.349 | 0.90 |
| real time 0.25 s, delay 0.25 s | **2.87** | 5.00 | 100 % | 0.592 | 1.32 |
| real time 0.5 s, delay 0.25 s | **2.51** | 4.54 | 100 % | 0.358 | 0.87 |
| real time 1 s, delay 0.25 s | **2.51** | 4.59 | 100 % | 0.364 | 0.90 |
| real time 2 s, delay 0.25 s | **2.52** | 4.70 | 100 % | 0.352 | 0.92 |
| real time 0.25 s, delay 0 s | **2.58** | 4.69 | 100 % | 0.519 | 1.13 |
| real time 0.5 s, delay 0 s | **2.58** | 4.77 | 100 % | 0.695 | 1.42 |
| real time 1 s, delay 0 s | **2.55** | 4.91 | 100 % | 0.487 | 1.22 |
| real time 2 s, delay 0 s | **2.73** | 5.24 | 100 % | 0.426 | 1.24 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.7 (1.26) | 2.7 (0.91) | 2.7 (0.95) | 2.7 (0.73) | 2.7 (0.68) | 2.9 (0.97) | 2.7 (0.66) | 2.7 (0.68) | 2.7 (0.71) | 2.7 (0.88) | 2.7 (1.10) | 2.7 (1.01) | 2.9 (0.97) |
| run-314 | 2.3 (1.53) | 2.2 (1.07) | 2.3 (1.13) | 2.3 (0.82) | 2.3 (0.63) | 2.4 (1.10) | 2.3 (0.69) | 2.3 (0.67) | 2.4 (0.62) | 2.4 (1.02) | 2.3 (1.31) | 2.3 (1.00) | 2.3 (0.81) |
| run-315 | 2.6 (1.82) | 2.5 (1.38) | 2.5 (1.46) | 2.4 (1.19) | 2.4 (1.10) | 2.7 (1.60) | 2.4 (1.10) | 2.4 (1.13) | 2.4 (1.09) | 2.4 (1.27) | 2.5 (1.60) | 2.4 (1.38) | 2.8 (1.37) |
| run-316 | 2.3 (1.53) | 2.2 (1.16) | 2.2 (1.23) | 2.2 (0.94) | 2.3 (0.90) | 2.7 (1.30) | 2.2 (0.84) | 2.2 (0.87) | 2.0 (0.94) | 2.4 (1.11) | 2.3 (1.37) | 2.2 (1.20) | 2.2 (1.32) |
| run-317 | 3.3 (1.88) | 3.1 (1.44) | 3.1 (1.52) | 3.0 (1.22) | 3.1 (1.18) | 3.6 (1.64) | 3.0 (1.07) | 3.0 (1.13) | 3.0 (1.23) | 2.9 (1.37) | 3.2 (1.70) | 3.2 (1.51) | 3.5 (1.72) |
