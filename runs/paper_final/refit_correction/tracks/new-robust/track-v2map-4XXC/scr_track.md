# Single-model tracking: SCR alone on every 2th row (test_4XXC, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-4XXC/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **7.26** | 11.87 | 100 % | 1.082 | 1.32 |
| smoothed 0.25 s | **7.26** | 11.80 | 100 % | 0.456 | 0.97 |
| smoothed 0.5 s | **7.27** | 11.82 | 100 % | 0.462 | 1.02 |
| smoothed 1 s | **7.26** | 11.75 | 100 % | 0.297 | 0.80 |
| smoothed 2 s | **7.23** | 11.74 | 100 % | 0.283 | 0.75 |
| real time 0.25 s, delay 0.25 s | **7.31** | 11.97 | 100 % | 0.478 | 1.05 |
| real time 0.5 s, delay 0.25 s | **7.25** | 11.73 | 100 % | 0.297 | 0.72 |
| real time 1 s, delay 0.25 s | **7.24** | 11.71 | 100 % | 0.303 | 0.75 |
| real time 2 s, delay 0.25 s | **7.22** | 11.68 | 100 % | 0.292 | 0.76 |
| real time 0.25 s, delay 0 s | **7.28** | 11.74 | 100 % | 0.420 | 0.92 |
| real time 0.5 s, delay 0 s | **7.28** | 11.84 | 100 % | 0.570 | 1.15 |
| real time 1 s, delay 0 s | **7.29** | 11.77 | 100 % | 0.390 | 0.97 |
| real time 2 s, delay 0 s | **7.38** | 11.79 | 100 % | 0.341 | 0.98 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-413 | 6.0 (1.24) | 6.1 (0.90) | 6.1 (0.95) | 6.0 (0.73) | 5.9 (0.65) | 6.2 (1.00) | 6.0 (0.64) | 5.9 (0.66) | 5.9 (0.67) | 6.1 (0.83) | 6.1 (1.10) | 6.2 (0.91) | 6.3 (0.90) |
| run-414 | 9.0 (1.28) | 8.9 (0.95) | 8.9 (0.99) | 9.0 (0.80) | 9.0 (0.76) | 8.9 (1.03) | 9.0 (0.74) | 9.0 (0.75) | 9.0 (0.74) | 9.0 (0.90) | 9.0 (1.12) | 9.0 (0.95) | 9.1 (0.92) |
| run-415 | 7.2 (1.37) | 7.1 (1.00) | 7.2 (1.07) | 7.1 (0.79) | 7.1 (0.73) | 7.3 (1.06) | 7.1 (0.71) | 7.1 (0.74) | 7.1 (0.74) | 7.1 (0.94) | 7.2 (1.18) | 7.1 (0.95) | 7.2 (0.91) |
| run-416 | 6.8 (1.38) | 6.9 (1.03) | 6.9 (1.08) | 7.0 (0.86) | 6.9 (0.86) | 6.9 (1.13) | 7.0 (0.80) | 6.9 (0.83) | 6.9 (0.90) | 7.0 (0.99) | 6.9 (1.22) | 6.9 (1.07) | 6.9 (1.18) |
