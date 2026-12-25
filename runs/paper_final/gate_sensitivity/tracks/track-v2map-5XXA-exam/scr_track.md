# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 0 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/map-5XXA-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.43** | 4.98 | 100 % | 1.266 | 1.52 |
| smoothed 2 s | **2.26** | 4.75 | 100 % | 0.229 | 0.65 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 2 s |
|---|---|---|
| run-501 | 2.4 (1.42) | 2.2 (0.55) |
| run-502 | 2.0 (1.25) | 2.0 (0.64) |
| run-503 | 2.4 (1.43) | 2.2 (0.63) |
| run-504 | 2.9 (2.09) | 2.7 (0.97) |
| run-505 | 3.0 (1.78) | 2.8 (0.85) |
| run-506 | 2.4 (1.47) | 2.3 (0.60) |
| run-507 | 2.5 (1.43) | 2.2 (0.48) |
| run-508 | 1.8 (1.29) | 1.6 (0.47) |
