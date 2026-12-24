# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-exam-occ30/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.88** | 10.36 | 100 % | 1.261 | 1.70 |
| smoothed 0.25 s | **5.84** | 10.30 | 100 % | 0.571 | 1.35 |
| smoothed 0.5 s | **5.84** | 10.28 | 100 % | 0.575 | 1.41 |
| smoothed 1 s | **5.81** | 10.22 | 100 % | 0.364 | 1.15 |
| smoothed 2 s | **5.78** | 10.07 | 100 % | 0.311 | 0.97 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.7 (1.59) | 4.7 (1.25) | 4.7 (1.30) | 4.7 (1.06) | 4.7 (0.90) |
| run-510 | 6.3 (1.65) | 6.3 (1.23) | 6.3 (1.28) | 6.2 (1.01) | 6.3 (0.83) |
| run-511 | 4.8 (1.51) | 4.7 (1.13) | 4.7 (1.18) | 4.7 (0.93) | 4.7 (0.75) |
| run-512 | 8.8 (2.13) | 8.7 (1.67) | 8.7 (1.75) | 8.7 (1.37) | 8.7 (1.24) |
| run-513 | 5.0 (1.68) | 5.0 (1.31) | 5.0 (1.37) | 5.1 (1.08) | 4.9 (0.81) |
| run-514 | 5.5 (1.84) | 5.4 (1.54) | 5.4 (1.60) | 5.4 (1.36) | 5.4 (1.17) |
| run-515 | 6.0 (1.45) | 6.0 (1.24) | 6.0 (1.28) | 6.0 (1.12) | 6.0 (1.00) |
| run-516 | 5.8 (1.77) | 5.7 (1.44) | 5.8 (1.50) | 5.6 (1.26) | 5.6 (1.08) |
