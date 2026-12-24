# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-exam-occ60/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.54** | 10.65 | 98 % | 1.810 | 2.29 |
| smoothed 0.25 s | **3.53** | 10.68 | 100 % | 0.818 | 1.81 |
| smoothed 0.5 s | **3.53** | 10.65 | 100 % | 0.802 | 1.84 |
| smoothed 1 s | **3.51** | 10.36 | 100 % | 0.469 | 1.42 |
| smoothed 2 s | **3.45** | 10.03 | 100 % | 0.350 | 1.10 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 4.3 (2.61) | 4.3 (1.93) | 4.2 (2.00) | 4.2 (1.52) | 4.1 (1.13) |
| run-518 | 1.9 (1.73) | 1.9 (1.34) | 1.9 (1.39) | 1.9 (1.08) | 1.9 (0.82) |
| run-519 | 2.9 (2.35) | 2.9 (1.88) | 2.9 (1.79) | 2.9 (1.38) | 2.9 (1.12) |
| run-520 | 7.3 (2.90) | 7.3 (2.23) | 7.3 (2.29) | 7.3 (1.78) | 7.2 (1.31) |
| run-521 | 1.8 (1.94) | 1.8 (1.52) | 1.8 (1.55) | 1.8 (1.18) | 1.8 (0.96) |
| run-522 | 1.9 (1.90) | 1.9 (1.39) | 1.9 (1.42) | 1.9 (1.12) | 1.9 (0.81) |
| run-523 | 5.0 (3.29) | 4.9 (2.57) | 4.9 (2.58) | 4.8 (1.97) | 4.6 (1.45) |
| run-524 | 3.2 (1.65) | 3.3 (1.63) | 3.3 (1.65) | 3.3 (1.36) | 3.2 (1.22) |
