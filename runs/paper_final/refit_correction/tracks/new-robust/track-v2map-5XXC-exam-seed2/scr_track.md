# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-exam-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.68** | 5.18 | 100 % | 0.627 | 0.81 |
| smoothed 0.25 s | **2.66** | 5.13 | 100 % | 0.297 | 0.63 |
| smoothed 0.5 s | **2.66** | 5.13 | 100 % | 0.298 | 0.66 |
| smoothed 1 s | **2.66** | 5.11 | 100 % | 0.193 | 0.53 |
| smoothed 2 s | **2.65** | 5.01 | 100 % | 0.174 | 0.46 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 3.5 (0.64) | 3.5 (0.48) | 3.5 (0.49) | 3.5 (0.39) | 3.4 (0.36) |
| run-518 | 1.8 (0.56) | 1.7 (0.41) | 1.7 (0.43) | 1.7 (0.33) | 1.8 (0.27) |
| run-519 | 1.9 (0.62) | 1.9 (0.49) | 1.9 (0.51) | 1.9 (0.42) | 1.9 (0.38) |
| run-520 | 5.3 (0.99) | 5.3 (0.82) | 5.3 (0.86) | 5.3 (0.71) | 5.2 (0.64) |
| run-521 | 1.5 (0.71) | 1.4 (0.54) | 1.4 (0.57) | 1.4 (0.45) | 1.4 (0.40) |
| run-522 | 1.5 (0.66) | 1.4 (0.51) | 1.4 (0.53) | 1.4 (0.43) | 1.4 (0.39) |
| run-523 | 3.3 (1.39) | 3.2 (1.11) | 3.2 (1.16) | 3.2 (0.91) | 3.2 (0.77) |
| run-524 | 2.8 (0.96) | 2.8 (0.71) | 2.8 (0.74) | 2.8 (0.57) | 2.8 (0.46) |
