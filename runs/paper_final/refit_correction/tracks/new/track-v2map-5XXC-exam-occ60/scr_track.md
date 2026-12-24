# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXC-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXC-exam-occ60/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.83** | 10.68 | 98 % | 1.810 | 2.29 |
| smoothed 0.25 s | **3.80** | 10.77 | 100 % | 0.818 | 1.81 |
| smoothed 0.5 s | **3.81** | 10.70 | 100 % | 0.802 | 1.84 |
| smoothed 1 s | **3.78** | 10.38 | 100 % | 0.469 | 1.42 |
| smoothed 2 s | **3.73** | 10.07 | 100 % | 0.350 | 1.10 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | 4.7 (2.61) | 4.7 (1.93) | 4.6 (2.00) | 4.6 (1.52) | 4.5 (1.13) |
| run-518 | 2.4 (1.73) | 2.4 (1.34) | 2.4 (1.39) | 2.4 (1.08) | 2.4 (0.82) |
| run-519 | 3.1 (2.35) | 3.1 (1.88) | 3.2 (1.79) | 3.1 (1.38) | 3.1 (1.12) |
| run-520 | 7.6 (2.90) | 7.5 (2.23) | 7.5 (2.29) | 7.5 (1.78) | 7.4 (1.31) |
| run-521 | 2.3 (1.94) | 2.3 (1.52) | 2.3 (1.55) | 2.3 (1.18) | 2.3 (0.96) |
| run-522 | 2.2 (1.90) | 2.2 (1.39) | 2.2 (1.42) | 2.1 (1.12) | 2.1 (0.81) |
| run-523 | 5.1 (3.29) | 5.0 (2.57) | 5.0 (2.58) | 5.0 (1.97) | 4.8 (1.45) |
| run-524 | 3.1 (1.65) | 3.2 (1.63) | 3.3 (1.65) | 3.2 (1.36) | 3.2 (1.22) |
