# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/repro/v2map-3XX/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/repro__track-v2map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.52** | 5.79 | 100 % | 1.320 | 1.61 |
| smoothed 0.25 s | **3.41** | 5.70 | 100 % | 0.569 | 1.19 |
| smoothed 0.5 s | **3.43** | 5.72 | 100 % | 0.574 | 1.26 |
| smoothed 1 s | **3.40** | 5.67 | 100 % | 0.366 | 0.98 |
| smoothed 2 s | **3.40** | 5.66 | 100 % | 0.349 | 0.90 |
| real time 0.25 s, delay 0.25 s | **3.74** | 6.21 | 100 % | 0.594 | 1.32 |
| real time 0.5 s, delay 0.25 s | **3.37** | 5.67 | 100 % | 0.358 | 0.87 |
| real time 1 s, delay 0.25 s | **3.37** | 5.67 | 100 % | 0.363 | 0.89 |
| real time 2 s, delay 0.25 s | **3.41** | 5.83 | 100 % | 0.353 | 0.92 |
| real time 0.25 s, delay 0 s | **3.32** | 5.40 | 100 % | 0.518 | 1.13 |
| real time 0.5 s, delay 0 s | **3.46** | 5.72 | 100 % | 0.698 | 1.43 |
| real time 1 s, delay 0 s | **3.43** | 5.83 | 100 % | 0.491 | 1.24 |
| real time 2 s, delay 0 s | **3.57** | 6.40 | 100 % | 0.430 | 1.25 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.5 (1.27) | 2.4 (0.91) | 2.4 (0.96) | 2.3 (0.73) | 2.3 (0.68) | 2.7 (0.97) | 2.3 (0.66) | 2.3 (0.68) | 2.4 (0.71) | 2.3 (0.89) | 2.4 (1.12) | 2.4 (1.02) | 2.5 (0.98) |
| run-314 | 3.0 (1.53) | 2.9 (1.08) | 2.9 (1.13) | 2.8 (0.83) | 2.8 (0.63) | 3.0 (1.10) | 2.8 (0.69) | 2.8 (0.67) | 2.8 (0.62) | 2.9 (1.02) | 2.9 (1.32) | 2.8 (1.01) | 2.8 (0.82) |
| run-315 | 4.0 (1.81) | 3.9 (1.38) | 3.9 (1.46) | 3.8 (1.18) | 3.8 (1.08) | 4.1 (1.60) | 3.8 (1.08) | 3.9 (1.10) | 3.8 (1.08) | 3.8 (1.25) | 3.8 (1.61) | 3.8 (1.40) | 4.1 (1.39) |
| run-316 | 3.1 (1.53) | 3.0 (1.17) | 3.0 (1.24) | 3.1 (0.94) | 3.0 (0.89) | 3.3 (1.30) | 3.1 (0.83) | 3.0 (0.86) | 3.0 (0.93) | 3.0 (1.11) | 3.0 (1.39) | 3.0 (1.22) | 3.0 (1.34) |
| run-317 | 5.0 (1.89) | 4.9 (1.45) | 5.0 (1.53) | 5.0 (1.23) | 5.0 (1.19) | 5.6 (1.65) | 4.9 (1.08) | 4.8 (1.13) | 5.1 (1.24) | 4.6 (1.37) | 5.1 (1.71) | 5.2 (1.53) | 5.5 (1.73) |
