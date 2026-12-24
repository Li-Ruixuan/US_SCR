# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXC-exam-occ30/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.29** | 6.86 | 100 % | 0.732 | 1.05 |
| smoothed 0.25 s | **3.27** | 6.78 | 100 % | 0.362 | 0.85 |
| smoothed 0.5 s | **3.27** | 6.79 | 100 % | 0.365 | 0.88 |
| smoothed 1 s | **3.27** | 6.76 | 100 % | 0.246 | 0.73 |
| smoothed 2 s | **3.25** | 6.72 | 100 % | 0.216 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 4.1 (0.89) | 4.1 (0.71) | 4.1 (0.74) | 4.1 (0.62) | 4.1 (0.57) |
| run-518 | 2.3 (0.81) | 2.3 (0.65) | 2.3 (0.67) | 2.3 (0.55) | 2.3 (0.49) |
| run-519 | 2.6 (0.86) | 2.7 (0.69) | 2.6 (0.72) | 2.7 (0.61) | 2.7 (0.55) |
| run-520 | 6.2 (1.18) | 6.1 (0.99) | 6.1 (1.03) | 6.2 (0.88) | 6.1 (0.78) |
| run-521 | 2.2 (0.95) | 2.1 (0.76) | 2.1 (0.79) | 2.1 (0.65) | 2.1 (0.58) |
| run-522 | 1.9 (0.89) | 1.9 (0.72) | 1.9 (0.74) | 1.9 (0.63) | 1.9 (0.56) |
| run-523 | 4.1 (1.61) | 4.1 (1.32) | 4.1 (1.38) | 4.1 (1.12) | 4.0 (0.94) |
| run-524 | 2.9 (1.18) | 2.9 (0.92) | 2.9 (0.96) | 2.8 (0.78) | 2.8 (0.64) |
