# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-exam-seed1/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-exam-seed1/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.28** | 4.87 | 100 % | 1.249 | 1.51 |
| smoothed 0.25 s | **2.15** | 4.71 | 100 % | 0.511 | 1.09 |
| smoothed 0.5 s | **2.16** | 4.72 | 100 % | 0.518 | 1.15 |
| smoothed 1 s | **2.11** | 4.64 | 100 % | 0.289 | 0.85 |
| smoothed 2 s | **2.09** | 4.61 | 100 % | 0.226 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 2.3 (1.41) | 2.3 (1.01) | 2.3 (1.06) | 2.3 (0.78) | 2.4 (0.54) |
| run-502 | 1.7 (1.29) | 1.6 (0.94) | 1.6 (0.99) | 1.6 (0.76) | 1.6 (0.64) |
| run-503 | 3.0 (1.40) | 2.9 (1.03) | 2.9 (1.08) | 3.0 (0.81) | 2.9 (0.63) |
| run-504 | 2.5 (1.98) | 2.3 (1.46) | 2.4 (1.52) | 2.2 (1.18) | 2.2 (0.93) |
| run-505 | 2.8 (1.79) | 2.6 (1.35) | 2.7 (1.42) | 2.6 (1.07) | 2.6 (0.83) |
| run-506 | 2.1 (1.47) | 2.0 (1.07) | 2.0 (1.13) | 2.0 (0.83) | 1.9 (0.61) |
| run-507 | 2.3 (1.43) | 2.0 (0.96) | 2.0 (1.02) | 1.9 (0.71) | 1.8 (0.49) |
| run-508 | 1.5 (1.27) | 1.3 (0.90) | 1.3 (0.96) | 1.3 (0.66) | 1.2 (0.47) |
