# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 0 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/map-5XXB-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.36** | 6.38 | 100 % | 1.002 | 1.29 |
| smoothed 2 s | **4.28** | 6.36 | 100 % | 0.244 | 0.69 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 2 s |
|---|---|---|
| run-509 | 4.4 (1.29) | 4.3 (0.69) |
