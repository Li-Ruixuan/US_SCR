# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXE-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXE-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.38** | 6.89 | 100 % | 0.757 | 1.01 |
| smoothed 0.25 s | **4.39** | 6.86 | 100 % | 0.354 | 0.80 |
| smoothed 0.5 s | **4.38** | 6.87 | 100 % | 0.362 | 0.84 |
| smoothed 1 s | **4.36** | 6.84 | 100 % | 0.235 | 0.67 |
| smoothed 2 s | **4.35** | 6.77 | 100 % | 0.212 | 0.58 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 6.5 (1.05) | 6.6 (0.85) | 6.6 (0.89) | 6.5 (0.72) | 6.5 (0.61) |
| run-530 | 2.5 (0.83) | 2.6 (0.62) | 2.6 (0.65) | 2.5 (0.50) | 2.5 (0.41) |
| run-531 | 4.1 (1.12) | 4.0 (0.90) | 4.1 (0.94) | 4.0 (0.77) | 4.0 (0.72) |
| run-532 | 4.4 (1.03) | 4.4 (0.82) | 4.4 (0.86) | 4.4 (0.68) | 4.4 (0.58) |
