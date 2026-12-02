# Single-model tracking: SCR alone on every 2th row (train_3XX, `runs/abl-3XX-aug/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/repro/map-3XX/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.30** | 6.28 | 100 % | 1.416 | 1.68 |
| smoothed 0.25 s | **3.25** | 6.10 | 100 % | 0.598 | 1.24 |
| smoothed 0.5 s | **3.27** | 6.10 | 100 % | 0.599 | 1.30 |
| smoothed 1 s | **3.23** | 6.09 | 100 % | 0.375 | 1.02 |
| smoothed 2 s | **3.25** | 6.11 | 100 % | 0.359 | 0.94 |
| real time 0.25 s, delay 0.25 s | **3.37** | 6.47 | 100 % | 0.620 | 1.37 |
| real time 0.5 s, delay 0.25 s | **3.23** | 6.07 | 100 % | 0.369 | 0.91 |
| real time 1 s, delay 0.25 s | **3.25** | 6.09 | 100 % | 0.377 | 0.94 |
| real time 2 s, delay 0.25 s | **3.24** | 6.02 | 100 % | 0.362 | 0.95 |
| real time 0.25 s, delay 0 s | **3.41** | 6.15 | 100 % | 0.538 | 1.15 |
| real time 0.5 s, delay 0 s | **3.26** | 6.15 | 100 % | 0.732 | 1.45 |
| real time 1 s, delay 0 s | **3.23** | 6.20 | 100 % | 0.500 | 1.24 |
| real time 2 s, delay 0 s | **3.47** | 6.32 | 100 % | 0.434 | 1.25 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s | real time 0.25 s, delay 0.25 s | real time 0.5 s, delay 0.25 s | real time 1 s, delay 0.25 s | real time 2 s, delay 0.25 s | real time 0.25 s, delay 0 s | real time 0.5 s, delay 0 s | real time 1 s, delay 0 s | real time 2 s, delay 0 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run-313 | 3.2 (1.42) | 3.1 (0.96) | 3.1 (1.01) | 3.1 (0.74) | 3.1 (0.67) | 3.3 (1.02) | 3.1 (0.66) | 3.1 (0.69) | 3.1 (0.68) | 3.1 (0.91) | 3.2 (1.16) | 3.2 (1.01) | 3.2 (0.96) |
| run-314 | 3.5 (1.60) | 3.4 (1.12) | 3.4 (1.18) | 3.3 (0.85) | 3.4 (0.65) | 3.3 (1.14) | 3.3 (0.72) | 3.3 (0.70) | 3.4 (0.65) | 3.6 (1.06) | 3.4 (1.36) | 3.4 (1.05) | 3.7 (0.87) |
| run-315 | 3.8 (1.82) | 3.8 (1.40) | 3.9 (1.47) | 3.9 (1.23) | 3.9 (1.15) | 4.1 (1.63) | 3.9 (1.14) | 4.0 (1.18) | 3.8 (1.16) | 3.7 (1.29) | 3.8 (1.60) | 3.8 (1.42) | 4.1 (1.41) |
| run-316 | 2.5 (1.52) | 2.4 (1.15) | 2.4 (1.20) | 2.4 (0.97) | 2.4 (0.97) | 2.5 (1.29) | 2.4 (0.90) | 2.4 (0.93) | 2.4 (0.99) | 3.0 (1.07) | 2.5 (1.31) | 2.4 (1.18) | 2.6 (1.33) |
| run-317 | 3.4 (2.05) | 3.4 (1.56) | 3.5 (1.65) | 3.4 (1.29) | 3.4 (1.25) | 3.5 (1.76) | 3.4 (1.15) | 3.4 (1.21) | 3.4 (1.27) | 3.6 (1.44) | 3.4 (1.84) | 3.4 (1.52) | 3.8 (1.67) |
