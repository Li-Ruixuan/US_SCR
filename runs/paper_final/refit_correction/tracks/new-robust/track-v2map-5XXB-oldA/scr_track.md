# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXA-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-oldA/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.10** | 8.83 | 100 % | 2.100 | 2.43 |
| smoothed 0.25 s | **3.86** | 8.67 | 100 % | 0.818 | 1.71 |
| smoothed 0.5 s | **3.89** | 8.67 | 100 % | 0.818 | 1.80 |
| smoothed 1 s | **3.79** | 8.60 | 100 % | 0.420 | 1.33 |
| smoothed 2 s | **3.74** | 8.48 | 100 % | 0.290 | 0.93 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.4 (2.59) | 4.1 (1.80) | 4.1 (1.88) | 3.9 (1.34) | 3.9 (0.92) |
| run-510 | 3.3 (2.39) | 3.2 (1.57) | 3.2 (1.65) | 3.2 (1.14) | 3.1 (0.71) |
| run-511 | 2.5 (2.39) | 2.2 (1.54) | 2.2 (1.65) | 2.1 (1.06) | 2.1 (0.62) |
| run-512 | 7.6 (2.04) | 7.4 (1.44) | 7.4 (1.53) | 7.4 (1.10) | 7.3 (0.76) |
| run-513 | 3.2 (2.55) | 2.9 (1.79) | 2.9 (1.87) | 2.8 (1.39) | 2.7 (0.94) |
| run-514 | 3.6 (2.75) | 3.4 (2.17) | 3.4 (2.27) | 3.3 (1.82) | 3.3 (1.43) |
| run-515 | 4.2 (2.01) | 4.1 (1.45) | 4.1 (1.53) | 4.0 (1.16) | 4.0 (0.86) |
| run-516 | 4.0 (2.71) | 3.7 (1.95) | 3.7 (2.04) | 3.6 (1.61) | 3.5 (1.18) |
