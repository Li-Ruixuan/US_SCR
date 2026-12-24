# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXB-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXC-oldB/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **18.46** | 25.43 | 18 % | 6.718 | 7.32 |
| smoothed 0.25 s | **41.51** | 84.28 | 96 % | 1.989 | 3.76 |
| smoothed 0.5 s | **41.49** | 84.28 | 96 % | 1.962 | 3.78 |
| smoothed 1 s | **41.26** | 84.28 | 96 % | 1.682 | 3.42 |
| smoothed 2 s | **41.14** | 84.26 | 96 % | 1.541 | 3.09 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 29.2 (8.08) | 35.8 (7.07) | 35.6 (7.10) | 34.8 (6.67) | 34.3 (6.38) |
| run-518 | 18.5 (7.70) | 64.8 (1.72) | 64.8 (1.75) | 64.8 (1.60) | 64.8 (1.50) |
| run-519 | 19.0 (4.34) | 27.8 (3.24) | 27.8 (3.23) | 27.6 (2.95) | 27.6 (2.81) |
| run-520 | 19.4 (12.33) | 45.7 (5.88) | 45.7 (5.83) | 45.0 (5.00) | 45.0 (4.20) |
| run-521 | 20.1 (5.09) | 69.0 (2.15) | 69.0 (2.13) | 69.0 (1.93) | 69.0 (1.78) |
| run-522 | 26.5 (10.32) | 62.4 (2.48) | 62.4 (2.48) | 62.4 (2.36) | 62.4 (2.35) |
| run-523 | 8.2 (7.01) | 14.4 (4.70) | 14.5 (4.87) | 14.3 (4.11) | 13.8 (3.11) |
| run-524 | 6.8 (3.71) | 12.2 (2.87) | 12.2 (2.87) | 12.2 (2.74) | 12.3 (2.62) |
