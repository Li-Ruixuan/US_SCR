# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXE-oldC/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **9.19** | 19.55 | 56 % | 4.740 | 4.88 |
| smoothed 0.25 s | **14.38** | 47.63 | 100 % | 2.150 | 4.21 |
| smoothed 0.5 s | **14.30** | 47.33 | 100 % | 2.086 | 4.16 |
| smoothed 1 s | **14.14** | 47.26 | 100 % | 1.571 | 3.56 |
| smoothed 2 s | **13.73** | 47.03 | 100 % | 1.408 | 3.07 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 9.0 (5.05) | 9.5 (4.08) | 9.6 (4.15) | 9.5 (3.31) | 9.5 (2.63) |
| run-530 | 9.9 (3.01) | 17.0 (3.18) | 17.0 (3.21) | 16.8 (2.84) | 16.7 (2.53) |
| run-531 | 7.1 (2.86) | 10.6 (3.50) | 10.6 (3.26) | 10.6 (2.93) | 10.5 (2.56) |
| run-532 | 10.7 (8.60) | 20.4 (6.09) | 20.1 (6.02) | 19.6 (5.15) | 18.3 (4.56) |
