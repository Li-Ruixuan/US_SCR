# Single-model tracking: SCR alone on every 2th row (test_4XXE, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-4XXE/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.46** | 10.38 | 95 % | 1.498 | 2.01 |
| smoothed 0.25 s | **6.34** | 10.22 | 100 % | 0.760 | 1.68 |
| smoothed 0.5 s | **6.35** | 10.20 | 100 % | 0.777 | 1.76 |
| smoothed 1 s | **6.39** | 10.10 | 100 % | 0.545 | 1.44 |
| smoothed 2 s | **6.41** | 9.99 | 100 % | 0.756 | 1.65 |
| real time 0.25 s, delay 0.25 s | **6.43** | 10.47 | 100 % | 0.755 | 1.81 |
| real time 0.5 s, delay 0.25 s | **6.38** | 10.01 | 100 % | 0.482 | 1.27 |
| real time 1 s, delay 0.25 s | **6.38** | 9.95 | 100 % | 0.519 | 1.37 |
| real time 2 s, delay 0.25 s | **6.45** | 10.36 | 100 % | 0.566 | 1.59 |
| real time 0.25 s, delay 0 s | **6.37** | 10.12 | 100 % | 0.619 | 1.49 |
| real time 0.5 s, delay 0 s | **6.38** | 10.26 | 100 % | 0.821 | 1.86 |
| real time 1 s, delay 0 s | **6.43** | 10.18 | 100 % | 0.632 | 1.72 |
| real time 2 s, delay 0 s | **6.71** | 11.43 | 100 % | 0.674 | 2.07 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-425 | 4.4 (2.23) | 4.4 (1.81) | 4.4 (1.90) | 4.4 (1.59) | 4.3 (1.59) | 4.5 (2.16) | 4.3 (1.47) | 4.3 (1.53) | 4.3 (1.70) | 4.3 (1.63) | 4.4 (2.06) | 4.5 (1.88) | 4.9 (2.28) |
| run-426 | 6.0 (2.11) | 6.1 (1.66) | 6.1 (1.75) | 6.3 (1.36) | 6.3 (1.42) | 6.3 (1.87) | 6.3 (1.28) | 6.3 (1.37) | 6.3 (1.45) | 6.2 (1.53) | 6.1 (1.92) | 6.2 (1.64) | 6.5 (1.85) |
| run-427 | 11.2 (2.04) | 10.7 (2.02) | 10.7 (2.07) | 10.7 (1.80) | 10.9 (2.69) | 10.7 (1.85) | 10.7 (1.45) | 10.8 (1.66) | 11.1 (2.27) | 10.8 (1.72) | 10.8 (2.06) | 10.9 (2.24) | 11.3 (3.02) |
| run-428 | 4.2 (1.65) | 4.2 (1.23) | 4.2 (1.30) | 4.1 (0.99) | 4.1 (0.91) | 4.3 (1.38) | 4.1 (0.88) | 4.1 (0.93) | 4.1 (0.93) | 4.1 (1.09) | 4.2 (1.40) | 4.1 (1.12) | 4.2 (1.14) |
