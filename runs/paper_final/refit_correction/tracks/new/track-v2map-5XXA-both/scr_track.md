# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-both/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXA-both/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.19** | 5.90 | 100 % | 1.226 | 1.47 |
| smoothed 0.25 s | **4.13** | 5.71 | 100 % | 0.500 | 1.06 |
| smoothed 0.5 s | **4.13** | 5.72 | 100 % | 0.507 | 1.12 |
| smoothed 1 s | **4.11** | 5.67 | 100 % | 0.283 | 0.83 |
| smoothed 2 s | **4.10** | 5.66 | 100 % | 0.223 | 0.63 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 4.1 (1.35) | 4.0 (0.97) | 4.0 (1.03) | 4.0 (0.75) | 4.0 (0.55) |
| run-502 | 3.9 (1.24) | 3.8 (0.90) | 3.8 (0.95) | 3.8 (0.72) | 3.8 (0.61) |
| run-503 | 4.5 (1.38) | 4.5 (1.02) | 4.5 (1.07) | 4.5 (0.80) | 4.5 (0.59) |
| run-504 | 4.4 (1.89) | 4.3 (1.38) | 4.3 (1.44) | 4.2 (1.12) | 4.2 (0.92) |
| run-505 | 4.7 (1.78) | 4.7 (1.35) | 4.7 (1.42) | 4.7 (1.09) | 4.7 (0.86) |
| run-506 | 4.4 (1.46) | 4.3 (1.05) | 4.3 (1.11) | 4.3 (0.81) | 4.3 (0.60) |
| run-507 | 3.8 (1.40) | 3.7 (0.92) | 3.7 (0.98) | 3.7 (0.66) | 3.7 (0.46) |
| run-508 | 3.7 (1.25) | 3.7 (0.89) | 3.7 (0.94) | 3.7 (0.66) | 3.6 (0.47) |
