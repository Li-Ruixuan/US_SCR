# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXC-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.69** | 7.77 | 100 % | 0.638 | 0.84 |
| smoothed 0.25 s | **5.68** | 7.73 | 100 % | 0.304 | 0.66 |
| smoothed 0.5 s | **5.68** | 7.74 | 100 % | 0.308 | 0.69 |
| smoothed 1 s | **5.65** | 7.71 | 100 % | 0.199 | 0.55 |
| smoothed 2 s | **5.66** | 7.73 | 100 % | 0.177 | 0.47 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 7.1 (0.65) | 7.1 (0.50) | 7.1 (0.52) | 7.1 (0.41) | 7.1 (0.38) |
| run-518 | 6.5 (0.58) | 6.5 (0.43) | 6.5 (0.46) | 6.5 (0.35) | 6.5 (0.29) |
| run-519 | 5.3 (0.67) | 5.3 (0.53) | 5.3 (0.55) | 5.3 (0.45) | 5.4 (0.39) |
| run-520 | 6.6 (1.07) | 6.5 (0.87) | 6.5 (0.91) | 6.5 (0.75) | 6.5 (0.67) |
| run-521 | 6.1 (0.73) | 6.1 (0.58) | 6.2 (0.61) | 6.1 (0.49) | 6.1 (0.43) |
| run-522 | 5.0 (0.69) | 5.0 (0.54) | 5.0 (0.56) | 5.0 (0.45) | 5.0 (0.39) |
| run-523 | 4.7 (1.41) | 4.7 (1.16) | 4.7 (1.22) | 4.6 (0.96) | 4.6 (0.81) |
| run-524 | 4.1 (0.93) | 4.1 (0.68) | 4.1 (0.71) | 4.0 (0.53) | 4.0 (0.41) |
