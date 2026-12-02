# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-e20/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/repro/map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.63** | 4.68 | 100 % | 1.460 | 1.78 |
| smoothed 0.25 s | **2.56** | 4.46 | 100 % | 0.617 | 1.31 |
| smoothed 0.5 s | **2.56** | 4.46 | 100 % | 0.625 | 1.38 |
| smoothed 1 s | **2.49** | 4.40 | 100 % | 0.387 | 1.07 |
| smoothed 2 s | **2.52** | 4.35 | 100 % | 0.363 | 0.95 |
| real time 0.25 s, delay 0.25 s | **2.87** | 4.89 | 100 % | 0.644 | 1.44 |
| real time 0.5 s, delay 0.25 s | **2.49** | 4.35 | 100 % | 0.376 | 0.94 |
| real time 1 s, delay 0.25 s | **2.50** | 4.34 | 100 % | 0.380 | 0.96 |
| real time 2 s, delay 0.25 s | **2.47** | 4.37 | 100 % | 0.359 | 0.94 |
| real time 0.25 s, delay 0 s | **2.50** | 4.37 | 100 % | 0.558 | 1.22 |
| real time 0.5 s, delay 0 s | **2.58** | 4.48 | 100 % | 0.760 | 1.56 |
| real time 1 s, delay 0 s | **2.54** | 4.50 | 100 % | 0.521 | 1.31 |
| real time 2 s, delay 0 s | **2.63** | 4.95 | 100 % | 0.435 | 1.24 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 3.3 (1.51) | 3.3 (1.02) | 3.3 (1.09) | 3.2 (0.77) | 3.3 (0.71) | 3.6 (1.09) | 3.3 (0.70) | 3.3 (0.72) | 3.3 (0.72) | 3.2 (0.99) | 3.3 (1.28) | 3.2 (1.09) | 3.4 (1.00) |
| run-314 | 2.7 (1.62) | 2.6 (1.11) | 2.6 (1.16) | 2.5 (0.87) | 2.6 (0.66) | 2.8 (1.13) | 2.5 (0.74) | 2.5 (0.71) | 2.6 (0.64) | 2.7 (1.05) | 2.7 (1.35) | 2.6 (1.06) | 2.8 (0.85) |
| run-315 | 2.7 (2.06) | 2.5 (1.61) | 2.6 (1.70) | 2.4 (1.38) | 2.5 (1.18) | 2.8 (1.82) | 2.4 (1.22) | 2.5 (1.23) | 2.3 (1.13) | 2.4 (1.47) | 2.6 (1.87) | 2.5 (1.61) | 2.4 (1.45) |
| run-316 | 1.8 (1.61) | 1.7 (1.20) | 1.7 (1.26) | 1.7 (0.98) | 1.6 (0.95) | 2.0 (1.34) | 1.7 (0.89) | 1.7 (0.91) | 1.6 (0.99) | 1.9 (1.12) | 1.7 (1.39) | 1.7 (1.22) | 1.9 (1.34) |
| run-317 | 2.7 (2.09) | 2.7 (1.61) | 2.7 (1.70) | 2.6 (1.33) | 2.6 (1.25) | 3.2 (1.81) | 2.6 (1.16) | 2.6 (1.21) | 2.5 (1.21) | 2.3 (1.48) | 2.6 (1.89) | 2.7 (1.56) | 2.6 (1.57) |
