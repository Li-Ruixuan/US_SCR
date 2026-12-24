# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXB-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-oldB/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **18.19** | 25.17 | 18 % | 6.718 | 7.32 |
| smoothed 0.25 s | **41.38** | 84.25 | 96 % | 1.989 | 3.76 |
| smoothed 0.5 s | **41.37** | 84.25 | 96 % | 1.962 | 3.78 |
| smoothed 1 s | **41.14** | 84.25 | 96 % | 1.682 | 3.42 |
| smoothed 2 s | **41.05** | 84.23 | 96 % | 1.541 | 3.09 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 28.9 (8.08) | 35.6 (7.07) | 35.4 (7.10) | 34.5 (6.67) | 34.1 (6.38) |
| run-518 | 18.1 (7.70) | 64.8 (1.72) | 64.8 (1.75) | 64.8 (1.60) | 64.8 (1.50) |
| run-519 | 18.6 (4.34) | 27.8 (3.24) | 27.8 (3.23) | 27.7 (2.95) | 27.7 (2.81) |
| run-520 | 19.3 (12.33) | 45.5 (5.88) | 45.5 (5.83) | 45.0 (5.00) | 45.0 (4.20) |
| run-521 | 19.8 (5.09) | 69.0 (2.15) | 69.0 (2.13) | 69.0 (1.93) | 69.0 (1.78) |
| run-522 | 26.1 (10.32) | 62.3 (2.48) | 62.3 (2.48) | 62.3 (2.36) | 62.3 (2.35) |
| run-523 | 8.0 (7.01) | 14.1 (4.70) | 14.1 (4.87) | 13.9 (4.11) | 13.5 (3.11) |
| run-524 | 6.7 (3.71) | 12.0 (2.87) | 12.1 (2.87) | 12.0 (2.74) | 12.0 (2.62) |
