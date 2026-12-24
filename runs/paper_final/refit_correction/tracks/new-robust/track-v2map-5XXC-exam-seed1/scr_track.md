# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam-seed1/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-exam-seed1/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.56** | 4.92 | 100 % | 0.629 | 0.81 |
| smoothed 0.25 s | **2.54** | 4.89 | 100 % | 0.295 | 0.63 |
| smoothed 0.5 s | **2.53** | 4.91 | 100 % | 0.297 | 0.65 |
| smoothed 1 s | **2.55** | 4.84 | 100 % | 0.192 | 0.52 |
| smoothed 2 s | **2.53** | 4.79 | 100 % | 0.173 | 0.45 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 3.3 (0.62) | 3.3 (0.47) | 3.3 (0.48) | 3.4 (0.37) | 3.4 (0.36) |
| run-518 | 1.6 (0.56) | 1.6 (0.42) | 1.5 (0.44) | 1.6 (0.33) | 1.6 (0.28) |
| run-519 | 1.8 (0.62) | 1.8 (0.48) | 1.8 (0.50) | 1.8 (0.41) | 1.8 (0.37) |
| run-520 | 5.0 (0.97) | 5.0 (0.79) | 5.0 (0.83) | 5.1 (0.69) | 5.0 (0.62) |
| run-521 | 1.3 (0.69) | 1.3 (0.53) | 1.3 (0.55) | 1.2 (0.44) | 1.3 (0.39) |
| run-522 | 1.3 (0.65) | 1.3 (0.50) | 1.3 (0.52) | 1.3 (0.43) | 1.2 (0.38) |
| run-523 | 3.4 (1.38) | 3.4 (1.11) | 3.3 (1.17) | 3.4 (0.91) | 3.3 (0.77) |
| run-524 | 2.8 (0.96) | 2.7 (0.71) | 2.7 (0.74) | 2.8 (0.57) | 2.8 (0.46) |
