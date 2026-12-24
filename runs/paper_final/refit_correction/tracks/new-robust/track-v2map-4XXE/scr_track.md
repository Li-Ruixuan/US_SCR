# Single-model tracking: SCR alone on every 2th row (test_4XXE, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-4XXE/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.67** | 9.68 | 95 % | 1.498 | 2.01 |
| smoothed 0.25 s | **5.54** | 9.39 | 100 % | 0.760 | 1.68 |
| smoothed 0.5 s | **5.54** | 9.40 | 100 % | 0.777 | 1.76 |
| smoothed 1 s | **5.55** | 9.26 | 100 % | 0.545 | 1.44 |
| smoothed 2 s | **5.59** | 9.25 | 100 % | 0.757 | 1.65 |
| real time 0.25 s, delay 0.25 s | **5.69** | 9.67 | 100 % | 0.755 | 1.81 |
| real time 0.5 s, delay 0.25 s | **5.56** | 9.20 | 100 % | 0.482 | 1.27 |
| real time 1 s, delay 0.25 s | **5.53** | 9.20 | 100 % | 0.520 | 1.37 |
| real time 2 s, delay 0.25 s | **5.75** | 9.56 | 100 % | 0.566 | 1.59 |
| real time 0.25 s, delay 0 s | **5.62** | 9.37 | 100 % | 0.619 | 1.49 |
| real time 0.5 s, delay 0 s | **5.61** | 9.49 | 100 % | 0.821 | 1.86 |
| real time 1 s, delay 0 s | **5.68** | 9.49 | 100 % | 0.632 | 1.72 |
| real time 2 s, delay 0 s | **6.05** | 10.74 | 100 % | 0.674 | 2.07 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-425 | 4.0 (2.23) | 3.9 (1.81) | 3.9 (1.90) | 3.9 (1.59) | 3.9 (1.59) | 4.1 (2.16) | 3.9 (1.47) | 3.9 (1.53) | 4.0 (1.70) | 3.9 (1.63) | 4.0 (2.06) | 4.0 (1.88) | 4.6 (2.28) |
| run-426 | 5.3 (2.11) | 5.4 (1.66) | 5.3 (1.75) | 5.4 (1.36) | 5.4 (1.43) | 5.4 (1.87) | 5.4 (1.28) | 5.4 (1.37) | 5.7 (1.45) | 5.6 (1.53) | 5.4 (1.92) | 5.6 (1.64) | 5.9 (1.85) |
| run-427 | 10.0 (2.04) | 9.6 (2.02) | 9.6 (2.08) | 9.7 (1.80) | 9.7 (2.69) | 9.7 (1.85) | 9.7 (1.45) | 9.7 (1.66) | 10.1 (2.27) | 9.8 (1.72) | 9.8 (2.06) | 9.9 (2.24) | 10.3 (3.02) |
| run-428 | 3.4 (1.65) | 3.3 (1.23) | 3.3 (1.30) | 3.3 (0.99) | 3.2 (0.91) | 3.5 (1.38) | 3.2 (0.88) | 3.2 (0.93) | 3.3 (0.93) | 3.2 (1.09) | 3.3 (1.40) | 3.2 (1.12) | 3.4 (1.14) |
