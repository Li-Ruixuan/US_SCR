# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.30** | 5.29 | 100 % | 0.638 | 0.84 |
| smoothed 0.25 s | **3.26** | 5.22 | 100 % | 0.304 | 0.66 |
| smoothed 0.5 s | **3.26** | 5.24 | 100 % | 0.308 | 0.69 |
| smoothed 1 s | **3.23** | 5.20 | 100 % | 0.199 | 0.55 |
| smoothed 2 s | **3.23** | 5.20 | 100 % | 0.177 | 0.47 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 4.6 (0.65) | 4.6 (0.50) | 4.6 (0.52) | 4.6 (0.41) | 4.6 (0.38) |
| run-518 | 4.0 (0.58) | 4.0 (0.43) | 4.0 (0.46) | 4.0 (0.35) | 4.0 (0.29) |
| run-519 | 2.8 (0.67) | 2.7 (0.53) | 2.7 (0.55) | 2.7 (0.45) | 2.7 (0.39) |
| run-520 | 3.9 (1.08) | 3.9 (0.87) | 3.9 (0.91) | 3.8 (0.75) | 3.8 (0.67) |
| run-521 | 3.4 (0.73) | 3.4 (0.58) | 3.4 (0.61) | 3.4 (0.49) | 3.4 (0.43) |
| run-522 | 2.5 (0.69) | 2.4 (0.54) | 2.4 (0.56) | 2.4 (0.45) | 2.4 (0.39) |
| run-523 | 2.9 (1.41) | 2.8 (1.16) | 2.8 (1.22) | 2.8 (0.96) | 2.7 (0.80) |
| run-524 | 2.3 (0.93) | 2.2 (0.68) | 2.2 (0.72) | 2.1 (0.53) | 2.2 (0.41) |
