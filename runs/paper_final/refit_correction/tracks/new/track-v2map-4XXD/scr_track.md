# Single-model tracking: SCR alone on every 2th row (test_4XXD, `runs/v2map-4XXC/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-4XXD/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **11.01** | 16.38 | 97 % | 1.371 | 1.77 |
| smoothed 0.25 s | **10.92** | 16.49 | 100 % | 0.666 | 1.48 |
| smoothed 0.5 s | **10.92** | 16.48 | 100 % | 0.671 | 1.54 |
| smoothed 1 s | **10.92** | 16.45 | 100 % | 0.432 | 1.24 |
| smoothed 2 s | **10.90** | 16.46 | 100 % | 0.394 | 1.13 |
| real time 0.25 s, delay 0.25 s | **11.03** | 16.74 | 100 % | 0.650 | 1.55 |
| real time 0.5 s, delay 0.25 s | **10.98** | 16.65 | 100 % | 0.418 | 1.12 |
| real time 1 s, delay 0.25 s | **10.97** | 16.68 | 100 % | 0.449 | 1.19 |
| real time 2 s, delay 0.25 s | **11.02** | 16.88 | 100 % | 0.458 | 1.30 |
| real time 0.25 s, delay 0 s | **10.99** | 16.64 | 100 % | 0.570 | 1.36 |
| real time 0.5 s, delay 0 s | **11.00** | 16.74 | 100 % | 0.755 | 1.68 |
| real time 1 s, delay 0 s | **11.03** | 16.83 | 100 % | 0.578 | 1.55 |
| real time 2 s, delay 0 s | **11.13** | 17.26 | 100 % | 0.528 | 1.61 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-418 | 11.7 (1.37) | 11.7 (1.05) | 11.7 (1.10) | 11.7 (0.86) | 11.7 (0.77) | 11.8 (1.13) | 11.7 (0.77) | 11.7 (0.79) | 11.7 (0.82) | 11.6 (0.99) | 11.7 (1.22) | 11.7 (1.06) | 11.8 (1.07) |
| run-419 | 11.9 (1.59) | 11.8 (1.28) | 11.8 (1.34) | 11.8 (1.05) | 11.7 (1.05) | 11.9 (1.45) | 11.7 (0.96) | 11.7 (1.03) | 11.7 (1.04) | 11.8 (1.15) | 11.8 (1.47) | 11.8 (1.25) | 11.8 (1.26) |
| run-420 | 15.3 (2.04) | 15.2 (1.84) | 15.2 (1.86) | 15.2 (1.54) | 15.0 (1.40) | 15.7 (1.90) | 15.5 (1.44) | 15.5 (1.53) | 15.6 (1.77) | 15.6 (1.72) | 15.6 (2.04) | 15.6 (1.93) | 15.8 (2.11) |
| run-421 | 11.2 (2.34) | 11.1 (1.97) | 11.1 (2.05) | 11.1 (1.69) | 11.2 (1.60) | 11.2 (2.04) | 11.2 (1.50) | 11.1 (1.68) | 11.4 (2.00) | 11.1 (1.87) | 11.1 (2.29) | 11.2 (2.27) | 11.5 (2.58) |
| run-423 | 6.4 (2.20) | 6.4 (1.98) | 6.4 (2.04) | 6.4 (1.68) | 6.4 (1.45) | 6.4 (1.91) | 6.4 (1.49) | 6.4 (1.54) | 6.4 (1.56) | 6.3 (1.73) | 6.3 (2.09) | 6.4 (2.01) | 6.4 (1.90) |
| run-424 | 9.5 (1.11) | 9.4 (0.80) | 9.4 (0.86) | 9.4 (0.61) | 9.4 (0.54) | 9.4 (0.86) | 9.4 (0.54) | 9.4 (0.57) | 9.4 (0.58) | 9.5 (0.74) | 9.4 (0.94) | 9.5 (0.77) | 9.5 (0.76) |
