# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-exam-occ30/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.01** | 6.77 | 100 % | 0.732 | 1.05 |
| smoothed 0.25 s | **2.99** | 6.70 | 100 % | 0.362 | 0.85 |
| smoothed 0.5 s | **3.00** | 6.70 | 100 % | 0.365 | 0.88 |
| smoothed 1 s | **2.99** | 6.65 | 100 % | 0.246 | 0.73 |
| smoothed 2 s | **2.97** | 6.65 | 100 % | 0.216 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 3.7 (0.89) | 3.7 (0.71) | 3.7 (0.74) | 3.7 (0.62) | 3.7 (0.57) |
| run-518 | 1.8 (0.81) | 1.8 (0.65) | 1.8 (0.67) | 1.8 (0.55) | 1.8 (0.49) |
| run-519 | 2.4 (0.86) | 2.4 (0.69) | 2.4 (0.72) | 2.4 (0.61) | 2.4 (0.55) |
| run-520 | 5.9 (1.18) | 5.8 (0.99) | 5.8 (1.03) | 5.9 (0.88) | 5.8 (0.78) |
| run-521 | 1.7 (0.95) | 1.6 (0.76) | 1.6 (0.79) | 1.6 (0.65) | 1.6 (0.58) |
| run-522 | 1.6 (0.89) | 1.6 (0.72) | 1.6 (0.74) | 1.5 (0.63) | 1.6 (0.56) |
| run-523 | 4.0 (1.61) | 3.9 (1.32) | 3.9 (1.38) | 4.0 (1.12) | 3.9 (0.94) |
| run-524 | 3.1 (1.18) | 3.1 (0.92) | 3.1 (0.96) | 3.1 (0.78) | 3.0 (0.64) |
