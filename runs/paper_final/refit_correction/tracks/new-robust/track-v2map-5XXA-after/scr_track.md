# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-after/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-after/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.34** | 5.32 | 100 % | 1.288 | 1.54 |
| smoothed 0.25 s | **2.23** | 5.16 | 100 % | 0.527 | 1.11 |
| smoothed 0.5 s | **2.23** | 5.16 | 100 % | 0.534 | 1.17 |
| smoothed 1 s | **2.17** | 5.06 | 100 % | 0.293 | 0.87 |
| smoothed 2 s | **2.13** | 5.06 | 100 % | 0.230 | 0.66 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 1.9 (1.38) | 1.8 (0.97) | 1.8 (1.03) | 1.7 (0.76) | 1.6 (0.53) |
| run-502 | 1.6 (1.31) | 1.5 (0.94) | 1.5 (1.00) | 1.4 (0.75) | 1.4 (0.63) |
| run-503 | 2.6 (1.41) | 2.6 (1.02) | 2.5 (1.07) | 2.4 (0.80) | 2.5 (0.63) |
| run-504 | 3.0 (1.98) | 2.9 (1.49) | 2.9 (1.55) | 2.8 (1.19) | 2.8 (0.98) |
| run-505 | 2.6 (1.93) | 2.5 (1.49) | 2.6 (1.56) | 2.5 (1.21) | 2.4 (0.95) |
| run-506 | 1.7 (1.49) | 1.4 (1.07) | 1.5 (1.12) | 1.4 (0.81) | 1.3 (0.58) |
| run-507 | 3.5 (1.57) | 3.4 (1.02) | 3.4 (1.09) | 3.4 (0.75) | 3.4 (0.52) |
| run-508 | 1.8 (1.29) | 1.7 (0.91) | 1.8 (0.96) | 1.7 (0.68) | 1.7 (0.47) |
