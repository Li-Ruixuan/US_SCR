# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.52** | 4.99 | 100 % | 0.621 | 0.81 |
| smoothed 0.25 s | **2.49** | 4.93 | 100 % | 0.295 | 0.63 |
| smoothed 0.5 s | **2.49** | 4.94 | 100 % | 0.297 | 0.66 |
| smoothed 1 s | **2.50** | 4.91 | 100 % | 0.192 | 0.52 |
| smoothed 2 s | **2.49** | 4.83 | 100 % | 0.173 | 0.46 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 3.1 (0.62) | 3.1 (0.47) | 3.1 (0.49) | 3.1 (0.38) | 3.1 (0.35) |
| run-518 | 1.6 (0.56) | 1.6 (0.41) | 1.6 (0.44) | 1.6 (0.33) | 1.6 (0.28) |
| run-519 | 1.9 (0.62) | 1.8 (0.49) | 1.8 (0.51) | 1.8 (0.42) | 1.8 (0.38) |
| run-520 | 4.9 (0.98) | 4.9 (0.81) | 4.9 (0.84) | 5.0 (0.70) | 4.9 (0.64) |
| run-521 | 1.3 (0.70) | 1.3 (0.54) | 1.3 (0.57) | 1.3 (0.45) | 1.3 (0.39) |
| run-522 | 1.3 (0.67) | 1.3 (0.52) | 1.3 (0.53) | 1.3 (0.44) | 1.3 (0.39) |
| run-523 | 3.2 (1.36) | 3.1 (1.09) | 3.1 (1.14) | 3.1 (0.90) | 3.0 (0.77) |
| run-524 | 2.8 (0.95) | 2.8 (0.70) | 2.8 (0.74) | 2.8 (0.56) | 2.9 (0.45) |
