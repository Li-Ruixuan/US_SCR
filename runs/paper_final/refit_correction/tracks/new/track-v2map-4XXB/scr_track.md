# Single-model tracking: SCR alone on every 2th row (test_4XXB, `runs/v2map-4XXB/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-4XXB/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.71** | 8.35 | 100 % | 1.285 | 1.58 |
| smoothed 0.25 s | **6.66** | 8.24 | 100 % | 0.559 | 1.19 |
| smoothed 0.5 s | **6.66** | 8.27 | 100 % | 0.556 | 1.24 |
| smoothed 1 s | **6.65** | 8.20 | 100 % | 0.356 | 0.99 |
| smoothed 2 s | **6.65** | 8.16 | 100 % | 0.323 | 0.88 |
| real time 0.25 s, delay 0.25 s | **6.78** | 8.43 | 100 % | 0.581 | 1.31 |
| real time 0.5 s, delay 0.25 s | **6.66** | 8.14 | 100 % | 0.351 | 0.88 |
| real time 1 s, delay 0.25 s | **6.66** | 8.11 | 100 % | 0.356 | 0.90 |
| real time 2 s, delay 0.25 s | **6.65** | 8.29 | 100 % | 0.339 | 0.90 |
| real time 0.25 s, delay 0 s | **6.59** | 8.17 | 100 % | 0.493 | 1.09 |
| real time 0.5 s, delay 0 s | **6.66** | 8.29 | 100 % | 0.670 | 1.39 |
| real time 1 s, delay 0 s | **6.67** | 8.31 | 100 % | 0.458 | 1.18 |
| real time 2 s, delay 0 s | **6.75** | 8.59 | 100 % | 0.394 | 1.15 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-409 | 7.1 (1.47) | 7.1 (1.07) | 7.0 (1.12) | 7.0 (0.89) | 7.1 (0.94) | 7.1 (1.30) | 7.1 (0.83) | 7.0 (0.91) | 7.1 (0.94) | 7.0 (0.92) | 7.0 (1.21) | 7.1 (1.03) | 7.1 (1.13) |
| run-410 | 6.3 (1.40) | 6.3 (1.03) | 6.3 (1.08) | 6.3 (0.84) | 6.3 (0.73) | 6.4 (1.13) | 6.3 (0.75) | 6.3 (0.77) | 6.3 (0.75) | 6.3 (0.93) | 6.3 (1.19) | 6.3 (0.95) | 6.4 (0.92) |
| run-411 | 5.9 (1.89) | 5.9 (1.45) | 5.9 (1.53) | 5.8 (1.21) | 5.8 (0.96) | 5.9 (1.52) | 5.8 (1.04) | 5.8 (1.02) | 5.7 (1.00) | 5.8 (1.38) | 5.9 (1.75) | 5.9 (1.50) | 6.0 (1.39) |
| run-412 | 7.5 (1.58) | 7.4 (1.21) | 7.5 (1.25) | 7.4 (1.01) | 7.4 (0.89) | 7.6 (1.29) | 7.4 (0.90) | 7.5 (0.91) | 7.5 (0.90) | 7.3 (1.13) | 7.4 (1.39) | 7.4 (1.22) | 7.5 (1.16) |
