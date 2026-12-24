# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXE-exam-seed1/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXE-exam-seed1/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.77** | 10.69 | 100 % | 0.717 | 1.00 |
| smoothed 0.25 s | **6.77** | 10.72 | 100 % | 0.364 | 0.84 |
| smoothed 0.5 s | **6.78** | 10.70 | 100 % | 0.371 | 0.87 |
| smoothed 1 s | **6.78** | 10.68 | 100 % | 0.242 | 0.72 |
| smoothed 2 s | **6.76** | 10.68 | 100 % | 0.218 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 5.4 (0.95) | 5.4 (0.76) | 5.4 (0.80) | 5.4 (0.65) | 5.4 (0.54) |
| run-530 | 7.1 (0.85) | 7.1 (0.66) | 7.1 (0.69) | 7.1 (0.55) | 7.1 (0.48) |
| run-531 | 8.7 (1.16) | 8.8 (1.07) | 8.8 (1.11) | 8.8 (0.97) | 8.8 (0.96) |
| run-532 | 5.8 (1.05) | 5.8 (0.85) | 5.8 (0.89) | 5.8 (0.70) | 5.7 (0.59) |
