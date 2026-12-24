# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXE-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXE-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.26** | 10.05 | 100 % | 0.718 | 1.00 |
| smoothed 0.25 s | **6.22** | 9.98 | 100 % | 0.363 | 0.83 |
| smoothed 0.5 s | **6.22** | 10.01 | 100 % | 0.369 | 0.87 |
| smoothed 1 s | **6.22** | 9.96 | 100 % | 0.242 | 0.72 |
| smoothed 2 s | **6.25** | 10.00 | 100 % | 0.217 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 4.9 (0.95) | 4.8 (0.77) | 4.8 (0.80) | 4.8 (0.65) | 4.8 (0.54) |
| run-530 | 6.7 (0.85) | 6.7 (0.66) | 6.7 (0.68) | 6.7 (0.55) | 6.8 (0.47) |
| run-531 | 7.7 (1.17) | 7.7 (1.06) | 7.7 (1.11) | 7.7 (0.97) | 7.7 (0.94) |
| run-532 | 5.7 (1.04) | 5.6 (0.84) | 5.6 (0.88) | 5.6 (0.70) | 5.7 (0.60) |
