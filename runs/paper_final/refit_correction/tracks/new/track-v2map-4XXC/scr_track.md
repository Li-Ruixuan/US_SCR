# Single-model tracking: SCR alone on every 2th row (test_4XXC, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-4XXC/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **8.29** | 12.96 | 100 % | 1.082 | 1.32 |
| smoothed 0.25 s | **8.29** | 12.91 | 100 % | 0.456 | 0.97 |
| smoothed 0.5 s | **8.29** | 12.93 | 100 % | 0.462 | 1.02 |
| smoothed 1 s | **8.26** | 12.91 | 100 % | 0.297 | 0.80 |
| smoothed 2 s | **8.24** | 12.91 | 100 % | 0.283 | 0.75 |
| real time 0.25 s, delay 0.25 s | **8.35** | 13.07 | 100 % | 0.478 | 1.05 |
| real time 0.5 s, delay 0.25 s | **8.24** | 12.92 | 100 % | 0.297 | 0.72 |
| real time 1 s, delay 0.25 s | **8.24** | 12.90 | 100 % | 0.303 | 0.75 |
| real time 2 s, delay 0.25 s | **8.26** | 12.87 | 100 % | 0.292 | 0.76 |
| real time 0.25 s, delay 0 s | **8.28** | 12.89 | 100 % | 0.420 | 0.92 |
| real time 0.5 s, delay 0 s | **8.34** | 12.96 | 100 % | 0.570 | 1.15 |
| real time 1 s, delay 0 s | **8.34** | 12.92 | 100 % | 0.390 | 0.97 |
| real time 2 s, delay 0 s | **8.49** | 12.97 | 100 % | 0.341 | 0.98 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-413 | 7.1 (1.24) | 7.2 (0.90) | 7.2 (0.95) | 7.2 (0.73) | 7.0 (0.65) | 7.3 (1.00) | 7.0 (0.64) | 7.0 (0.66) | 7.0 (0.67) | 7.2 (0.83) | 7.3 (1.10) | 7.4 (0.91) | 7.5 (0.90) |
| run-414 | 10.2 (1.28) | 10.2 (0.95) | 10.2 (0.99) | 10.2 (0.80) | 10.2 (0.76) | 10.2 (1.03) | 10.2 (0.74) | 10.2 (0.75) | 10.2 (0.74) | 10.2 (0.90) | 10.2 (1.12) | 10.2 (0.95) | 10.3 (0.92) |
| run-415 | 8.2 (1.37) | 8.1 (1.00) | 8.1 (1.07) | 8.1 (0.79) | 8.1 (0.73) | 8.2 (1.06) | 8.1 (0.71) | 8.1 (0.74) | 8.1 (0.74) | 8.1 (0.94) | 8.2 (1.18) | 8.1 (0.95) | 8.3 (0.91) |
| run-416 | 7.7 (1.38) | 7.7 (1.03) | 7.7 (1.08) | 7.6 (0.86) | 7.6 (0.86) | 7.7 (1.13) | 7.6 (0.80) | 7.6 (0.83) | 7.7 (0.90) | 7.7 (0.99) | 7.7 (1.22) | 7.7 (1.07) | 7.9 (1.18) |
