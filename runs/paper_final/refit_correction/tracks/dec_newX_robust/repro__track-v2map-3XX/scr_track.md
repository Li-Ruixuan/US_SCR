# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/dec_newX_robust/repro__track-v2map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.54** | 4.85 | 100 % | 1.320 | 1.61 |
| smoothed 0.25 s | **2.44** | 4.69 | 100 % | 0.569 | 1.20 |
| smoothed 0.5 s | **2.44** | 4.72 | 100 % | 0.574 | 1.26 |
| smoothed 1 s | **2.40** | 4.64 | 100 % | 0.366 | 0.98 |
| smoothed 2 s | **2.37** | 4.73 | 100 % | 0.349 | 0.90 |
| real time 0.25 s, delay 0.25 s | **2.83** | 5.36 | 100 % | 0.594 | 1.33 |
| real time 0.5 s, delay 0.25 s | **2.38** | 4.67 | 100 % | 0.358 | 0.87 |
| real time 1 s, delay 0.25 s | **2.38** | 4.64 | 100 % | 0.363 | 0.89 |
| real time 2 s, delay 0.25 s | **2.41** | 4.86 | 100 % | 0.353 | 0.92 |
| real time 0.25 s, delay 0 s | **2.29** | 4.33 | 100 % | 0.518 | 1.13 |
| real time 0.5 s, delay 0 s | **2.47** | 4.78 | 100 % | 0.698 | 1.43 |
| real time 1 s, delay 0 s | **2.46** | 4.84 | 100 % | 0.491 | 1.24 |
| real time 2 s, delay 0 s | **2.70** | 5.52 | 100 % | 0.430 | 1.25 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.3 (1.27) | 2.1 (0.91) | 2.1 (0.96) | 2.1 (0.73) | 2.1 (0.68) | 2.5 (0.97) | 2.1 (0.66) | 2.1 (0.68) | 2.2 (0.71) | 2.1 (0.89) | 2.2 (1.12) | 2.1 (1.02) | 2.4 (0.98) |
| run-314 | 2.3 (1.53) | 2.3 (1.08) | 2.3 (1.13) | 2.3 (0.83) | 2.2 (0.63) | 2.3 (1.10) | 2.3 (0.69) | 2.2 (0.67) | 2.2 (0.62) | 2.2 (1.02) | 2.3 (1.32) | 2.2 (1.01) | 2.3 (0.82) |
| run-315 | 2.5 (1.81) | 2.4 (1.38) | 2.4 (1.46) | 2.3 (1.18) | 2.3 (1.08) | 2.8 (1.60) | 2.3 (1.08) | 2.3 (1.10) | 2.4 (1.08) | 2.2 (1.25) | 2.4 (1.61) | 2.5 (1.40) | 2.8 (1.39) |
| run-316 | 1.8 (1.53) | 1.6 (1.17) | 1.6 (1.24) | 1.6 (0.94) | 1.5 (0.89) | 2.1 (1.30) | 1.5 (0.83) | 1.6 (0.86) | 1.6 (0.93) | 1.6 (1.11) | 1.7 (1.39) | 1.6 (1.22) | 1.9 (1.34) |
| run-317 | 3.8 (1.90) | 3.7 (1.45) | 3.7 (1.53) | 3.7 (1.23) | 3.7 (1.19) | 4.4 (1.65) | 3.7 (1.08) | 3.6 (1.13) | 3.8 (1.24) | 3.4 (1.37) | 3.8 (1.71) | 3.8 (1.53) | 4.1 (1.73) |
