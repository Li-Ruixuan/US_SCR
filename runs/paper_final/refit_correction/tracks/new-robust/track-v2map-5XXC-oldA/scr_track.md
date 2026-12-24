# Single-model tracking: SCR alone on every 2th row (test_5XXC, `runs/v2map-5XXA-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXC-oldA/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **15.44** | 49.23 | 5 % | 16.398 | 17.92 |
| smoothed 0.25 s | **60.76** | 89.19 | 21 % | 2.357 | 4.94 |
| smoothed 0.5 s | **60.91** | 89.19 | 21 % | 2.404 | 5.09 |
| smoothed 1 s | **59.74** | 89.19 | 21 % | 1.678 | 4.13 |
| smoothed 2 s | **59.10** | 89.19 | 21 % | 1.446 | 3.53 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-517 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-518 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-519 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-520 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-521 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-522 | nan (nan) | nan (nan) | nan (nan) | nan (nan) | nan (nan) |
| run-523 | 13.6 (9.02) | 34.0 (5.75) | 33.9 (5.87) | 33.7 (4.93) | 32.4 (4.47) |
| run-524 | 17.2 (26.82) | 87.5 (4.13) | 87.9 (4.32) | 85.8 (3.33) | 85.8 (2.59) |
