# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-exam-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-exam-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.19** | 4.75 | 100 % | 1.243 | 1.49 |
| smoothed 0.25 s | **2.07** | 4.57 | 100 % | 0.510 | 1.08 |
| smoothed 0.5 s | **2.07** | 4.58 | 100 % | 0.517 | 1.14 |
| smoothed 1 s | **2.01** | 4.48 | 100 % | 0.288 | 0.85 |
| smoothed 2 s | **1.99** | 4.43 | 100 % | 0.225 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 2.2 (1.38) | 2.2 (0.99) | 2.2 (1.05) | 2.2 (0.76) | 2.2 (0.53) |
| run-502 | 1.6 (1.26) | 1.6 (0.93) | 1.6 (0.98) | 1.6 (0.75) | 1.5 (0.63) |
| run-503 | 2.7 (1.41) | 2.6 (1.05) | 2.6 (1.10) | 2.6 (0.83) | 2.6 (0.64) |
| run-504 | 2.5 (1.98) | 2.4 (1.46) | 2.4 (1.51) | 2.2 (1.19) | 2.2 (0.95) |
| run-505 | 2.6 (1.74) | 2.5 (1.33) | 2.5 (1.39) | 2.5 (1.06) | 2.4 (0.82) |
| run-506 | 2.2 (1.48) | 2.1 (1.08) | 2.1 (1.14) | 2.0 (0.83) | 2.0 (0.61) |
| run-507 | 2.1 (1.42) | 1.9 (0.95) | 1.9 (1.02) | 1.7 (0.70) | 1.7 (0.48) |
| run-508 | 1.5 (1.25) | 1.4 (0.88) | 1.4 (0.94) | 1.3 (0.65) | 1.3 (0.47) |
