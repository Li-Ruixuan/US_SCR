# Single-model tracking: SCR alone on every 2th row (test_4XXD, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-4XXD/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **9.86** | 15.53 | 97 % | 1.371 | 1.77 |
| smoothed 0.25 s | **9.78** | 15.63 | 100 % | 0.666 | 1.48 |
| smoothed 0.5 s | **9.78** | 15.60 | 100 % | 0.671 | 1.54 |
| smoothed 1 s | **9.76** | 15.57 | 100 % | 0.432 | 1.24 |
| smoothed 2 s | **9.75** | 15.61 | 100 % | 0.394 | 1.13 |
| real time 0.25 s, delay 0.25 s | **9.90** | 15.88 | 100 % | 0.650 | 1.55 |
| real time 0.5 s, delay 0.25 s | **9.84** | 15.79 | 100 % | 0.418 | 1.12 |
| real time 1 s, delay 0.25 s | **9.83** | 15.82 | 100 % | 0.449 | 1.19 |
| real time 2 s, delay 0.25 s | **9.86** | 16.04 | 100 % | 0.458 | 1.30 |
| real time 0.25 s, delay 0 s | **9.84** | 15.79 | 100 % | 0.570 | 1.36 |
| real time 0.5 s, delay 0 s | **9.86** | 15.87 | 100 % | 0.755 | 1.68 |
| real time 1 s, delay 0 s | **9.88** | 15.95 | 100 % | 0.578 | 1.55 |
| real time 2 s, delay 0 s | **9.99** | 16.43 | 100 % | 0.528 | 1.61 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-418 | 10.6 (1.37) | 10.5 (1.05) | 10.5 (1.10) | 10.6 (0.86) | 10.6 (0.77) | 10.6 (1.13) | 10.6 (0.77) | 10.6 (0.79) | 10.6 (0.82) | 10.5 (0.99) | 10.6 (1.22) | 10.6 (1.06) | 10.7 (1.07) |
| run-419 | 10.8 (1.59) | 10.7 (1.28) | 10.7 (1.34) | 10.7 (1.05) | 10.6 (1.05) | 10.7 (1.44) | 10.6 (0.96) | 10.6 (1.03) | 10.6 (1.04) | 10.6 (1.15) | 10.7 (1.47) | 10.7 (1.25) | 10.7 (1.26) |
| run-420 | 14.3 (2.04) | 14.2 (1.84) | 14.2 (1.86) | 14.2 (1.54) | 14.0 (1.40) | 14.7 (1.89) | 14.6 (1.44) | 14.5 (1.53) | 14.5 (1.77) | 14.5 (1.71) | 14.6 (2.04) | 14.5 (1.93) | 14.8 (2.11) |
| run-421 | 10.1 (2.34) | 10.0 (1.97) | 9.9 (2.05) | 9.9 (1.69) | 10.0 (1.60) | 10.0 (2.04) | 10.0 (1.50) | 10.1 (1.68) | 10.2 (2.00) | 10.0 (1.87) | 10.0 (2.29) | 10.1 (2.27) | 10.4 (2.58) |
| run-423 | 5.1 (2.20) | 5.1 (1.98) | 5.1 (2.04) | 5.1 (1.68) | 5.1 (1.45) | 5.2 (1.91) | 5.1 (1.49) | 5.1 (1.54) | 5.1 (1.56) | 5.1 (1.73) | 5.1 (2.09) | 5.1 (2.01) | 5.1 (1.90) |
| run-424 | 8.3 (1.11) | 8.2 (0.80) | 8.2 (0.86) | 8.2 (0.61) | 8.2 (0.54) | 8.2 (0.86) | 8.2 (0.54) | 8.2 (0.57) | 8.2 (0.58) | 8.2 (0.74) | 8.2 (0.94) | 8.3 (0.77) | 8.2 (0.76) |
