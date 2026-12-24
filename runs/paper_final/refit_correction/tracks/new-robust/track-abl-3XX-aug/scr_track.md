# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-aug/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-abl-3XX-aug/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.52** | 6.50 | 100 % | 1.420 | 1.69 |
| smoothed 0.25 s | **3.41** | 6.36 | 100 % | 0.599 | 1.24 |
| smoothed 0.5 s | **3.43** | 6.35 | 100 % | 0.600 | 1.31 |
| smoothed 1 s | **3.44** | 6.30 | 100 % | 0.376 | 1.02 |
| smoothed 2 s | **3.43** | 6.29 | 100 % | 0.361 | 0.94 |
| real time 0.25 s, delay 0.25 s | **3.74** | 6.79 | 100 % | 0.622 | 1.38 |
| real time 0.5 s, delay 0.25 s | **3.41** | 6.25 | 100 % | 0.369 | 0.91 |
| real time 1 s, delay 0.25 s | **3.42** | 6.24 | 100 % | 0.378 | 0.94 |
| real time 2 s, delay 0.25 s | **3.46** | 6.30 | 100 % | 0.363 | 0.95 |
| real time 0.25 s, delay 0 s | **3.43** | 6.12 | 100 % | 0.539 | 1.16 |
| real time 0.5 s, delay 0 s | **3.49** | 6.45 | 100 % | 0.736 | 1.47 |
| real time 1 s, delay 0 s | **3.56** | 6.43 | 100 % | 0.504 | 1.25 |
| real time 2 s, delay 0 s | **3.78** | 6.65 | 100 % | 0.438 | 1.27 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 2.7 (1.43) | 2.6 (0.97) | 2.6 (1.01) | 2.6 (0.74) | 2.6 (0.67) | 2.8 (1.03) | 2.6 (0.66) | 2.6 (0.69) | 2.6 (0.68) | 2.5 (0.91) | 2.7 (1.18) | 2.7 (1.02) | 2.8 (0.97) |
| run-314 | 3.6 (1.60) | 3.5 (1.12) | 3.5 (1.19) | 3.5 (0.86) | 3.6 (0.65) | 3.6 (1.15) | 3.5 (0.72) | 3.5 (0.70) | 3.6 (0.65) | 3.6 (1.07) | 3.5 (1.37) | 3.6 (1.06) | 3.8 (0.88) |
| run-315 | 4.5 (1.82) | 4.3 (1.40) | 4.3 (1.47) | 4.5 (1.22) | 4.5 (1.14) | 4.8 (1.63) | 4.4 (1.12) | 4.5 (1.17) | 4.6 (1.16) | 4.2 (1.28) | 4.4 (1.61) | 4.6 (1.44) | 5.1 (1.44) |
| run-316 | 2.5 (1.54) | 2.4 (1.16) | 2.4 (1.21) | 2.4 (0.98) | 2.4 (0.97) | 2.7 (1.30) | 2.4 (0.90) | 2.4 (0.92) | 2.4 (0.99) | 2.6 (1.08) | 2.5 (1.34) | 2.5 (1.21) | 2.6 (1.35) |
| run-317 | 4.3 (2.06) | 4.2 (1.57) | 4.2 (1.66) | 4.3 (1.30) | 4.1 (1.26) | 4.9 (1.78) | 4.1 (1.15) | 4.0 (1.22) | 4.1 (1.28) | 4.3 (1.44) | 4.4 (1.86) | 4.5 (1.54) | 4.6 (1.69) |
