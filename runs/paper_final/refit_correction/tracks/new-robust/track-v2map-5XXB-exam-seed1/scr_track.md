# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam-seed1/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-exam-seed1/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.79** | 8.69 | 100 % | 1.046 | 1.34 |
| smoothed 0.25 s | **4.76** | 8.66 | 100 % | 0.477 | 1.04 |
| smoothed 0.5 s | **4.77** | 8.67 | 100 % | 0.470 | 1.08 |
| smoothed 1 s | **4.75** | 8.64 | 100 % | 0.286 | 0.86 |
| smoothed 2 s | **4.77** | 8.60 | 100 % | 0.242 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.1 (1.30) | 4.1 (1.01) | 4.1 (1.06) | 4.1 (0.82) | 4.2 (0.69) |
| run-510 | 5.4 (1.21) | 5.3 (0.88) | 5.4 (0.91) | 5.3 (0.70) | 5.3 (0.54) |
| run-511 | 4.1 (1.09) | 4.1 (0.77) | 4.1 (0.81) | 4.1 (0.59) | 4.1 (0.45) |
| run-512 | 7.4 (1.56) | 7.3 (1.21) | 7.3 (1.21) | 7.3 (0.90) | 7.3 (0.71) |
| run-513 | 3.7 (1.32) | 3.7 (1.00) | 3.7 (1.05) | 3.7 (0.80) | 3.7 (0.61) |
| run-514 | 4.4 (1.58) | 4.4 (1.34) | 4.4 (1.39) | 4.4 (1.17) | 4.4 (1.02) |
| run-515 | 4.8 (1.18) | 4.9 (0.99) | 4.9 (1.02) | 4.9 (0.88) | 4.9 (0.80) |
| run-516 | 4.3 (1.47) | 4.3 (1.18) | 4.3 (1.23) | 4.3 (1.03) | 4.2 (0.88) |
