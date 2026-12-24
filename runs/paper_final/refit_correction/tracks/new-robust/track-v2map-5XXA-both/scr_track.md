# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-both/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-both/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.86** | 5.09 | 100 % | 1.226 | 1.47 |
| smoothed 0.25 s | **2.76** | 4.93 | 100 % | 0.500 | 1.06 |
| smoothed 0.5 s | **2.76** | 4.93 | 100 % | 0.507 | 1.12 |
| smoothed 1 s | **2.72** | 4.90 | 100 % | 0.283 | 0.83 |
| smoothed 2 s | **2.69** | 4.85 | 100 % | 0.223 | 0.63 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 2.8 (1.35) | 2.7 (0.97) | 2.7 (1.03) | 2.7 (0.75) | 2.7 (0.55) |
| run-502 | 2.2 (1.24) | 2.0 (0.90) | 2.1 (0.95) | 2.0 (0.72) | 2.0 (0.61) |
| run-503 | 2.9 (1.38) | 2.8 (1.02) | 2.8 (1.07) | 2.8 (0.80) | 2.8 (0.59) |
| run-504 | 3.1 (1.89) | 3.0 (1.38) | 3.0 (1.44) | 2.9 (1.12) | 2.9 (0.92) |
| run-505 | 3.7 (1.78) | 3.6 (1.35) | 3.6 (1.42) | 3.6 (1.09) | 3.6 (0.86) |
| run-506 | 2.9 (1.46) | 2.8 (1.05) | 2.8 (1.11) | 2.8 (0.81) | 2.8 (0.60) |
| run-507 | 3.1 (1.40) | 3.0 (0.92) | 3.0 (0.98) | 2.9 (0.66) | 2.9 (0.46) |
| run-508 | 2.2 (1.25) | 2.0 (0.89) | 2.1 (0.94) | 2.0 (0.66) | 2.0 (0.47) |
