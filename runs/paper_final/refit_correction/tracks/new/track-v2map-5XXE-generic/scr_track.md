# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXE-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXE-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **12.82** | 15.03 | 100 % | 0.757 | 1.01 |
| smoothed 0.25 s | **12.85** | 14.98 | 100 % | 0.354 | 0.80 |
| smoothed 0.5 s | **12.85** | 14.98 | 100 % | 0.361 | 0.83 |
| smoothed 1 s | **12.85** | 14.97 | 100 % | 0.235 | 0.67 |
| smoothed 2 s | **12.84** | 14.96 | 100 % | 0.211 | 0.58 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 14.4 (1.05) | 14.5 (0.85) | 14.4 (0.89) | 14.4 (0.72) | 14.4 (0.61) |
| run-530 | 11.9 (0.83) | 11.9 (0.62) | 11.9 (0.65) | 11.9 (0.50) | 12.0 (0.41) |
| run-531 | 11.7 (1.12) | 11.8 (0.89) | 11.8 (0.94) | 11.8 (0.77) | 11.7 (0.71) |
| run-532 | 13.2 (1.03) | 13.2 (0.82) | 13.2 (0.86) | 13.3 (0.68) | 13.3 (0.58) |
