# Single-model tracking: SCR alone on every 2th row (test_4XXB, `runs/v2map-4XXB/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-4XXB/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.94** | 7.75 | 100 % | 1.285 | 1.58 |
| smoothed 0.25 s | **5.89** | 7.63 | 100 % | 0.559 | 1.19 |
| smoothed 0.5 s | **5.89** | 7.63 | 100 % | 0.556 | 1.24 |
| smoothed 1 s | **5.89** | 7.57 | 100 % | 0.356 | 0.99 |
| smoothed 2 s | **5.91** | 7.48 | 100 % | 0.323 | 0.88 |
| real time 0.25 s, delay 0.25 s | **6.01** | 7.83 | 100 % | 0.581 | 1.31 |
| real time 0.5 s, delay 0.25 s | **5.89** | 7.48 | 100 % | 0.351 | 0.88 |
| real time 1 s, delay 0.25 s | **5.91** | 7.47 | 100 % | 0.356 | 0.90 |
| real time 2 s, delay 0.25 s | **5.93** | 7.61 | 100 % | 0.339 | 0.90 |
| real time 0.25 s, delay 0 s | **5.85** | 7.50 | 100 % | 0.493 | 1.09 |
| real time 0.5 s, delay 0 s | **5.90** | 7.67 | 100 % | 0.670 | 1.39 |
| real time 1 s, delay 0 s | **5.94** | 7.62 | 100 % | 0.458 | 1.18 |
| real time 2 s, delay 0 s | **6.08** | 7.96 | 100 % | 0.394 | 1.15 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-409 | 6.2 (1.47) | 6.2 (1.07) | 6.2 (1.12) | 6.2 (0.89) | 6.2 (0.94) | 6.3 (1.30) | 6.2 (0.83) | 6.2 (0.92) | 6.2 (0.94) | 6.1 (0.92) | 6.2 (1.21) | 6.2 (1.03) | 6.2 (1.13) |
| run-410 | 5.6 (1.40) | 5.6 (1.03) | 5.6 (1.08) | 5.6 (0.84) | 5.6 (0.73) | 5.7 (1.13) | 5.6 (0.75) | 5.6 (0.77) | 5.6 (0.75) | 5.6 (0.93) | 5.6 (1.19) | 5.6 (0.95) | 5.8 (0.92) |
| run-411 | 5.2 (1.89) | 5.0 (1.45) | 5.0 (1.53) | 5.0 (1.21) | 5.0 (0.96) | 5.1 (1.52) | 5.0 (1.04) | 5.0 (1.02) | 5.0 (1.00) | 5.1 (1.38) | 5.1 (1.75) | 5.2 (1.50) | 5.4 (1.39) |
| run-412 | 6.8 (1.58) | 6.8 (1.21) | 6.8 (1.25) | 6.8 (1.01) | 6.9 (0.89) | 7.0 (1.29) | 6.8 (0.90) | 6.9 (0.91) | 6.9 (0.90) | 6.7 (1.13) | 6.8 (1.39) | 6.8 (1.22) | 7.0 (1.16) |
