# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-exam-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **4.64** | 8.66 | 100 % | 1.069 | 1.37 |
| smoothed 0.25 s | **4.62** | 8.59 | 100 % | 0.482 | 1.07 |
| smoothed 0.5 s | **4.62** | 8.61 | 100 % | 0.481 | 1.11 |
| smoothed 1 s | **4.61** | 8.59 | 100 % | 0.291 | 0.87 |
| smoothed 2 s | **4.60** | 8.51 | 100 % | 0.243 | 0.72 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 3.8 (1.27) | 3.8 (0.98) | 3.9 (1.03) | 3.8 (0.80) | 3.8 (0.69) |
| run-510 | 5.1 (1.24) | 5.0 (0.90) | 5.0 (0.94) | 5.0 (0.71) | 5.0 (0.53) |
| run-511 | 4.0 (1.09) | 3.9 (0.75) | 3.9 (0.79) | 3.9 (0.58) | 3.9 (0.43) |
| run-512 | 7.3 (1.81) | 7.3 (1.38) | 7.3 (1.43) | 7.3 (1.03) | 7.4 (0.77) |
| run-513 | 3.5 (1.32) | 3.5 (1.02) | 3.5 (1.07) | 3.5 (0.82) | 3.5 (0.62) |
| run-514 | 4.3 (1.62) | 4.3 (1.37) | 4.3 (1.42) | 4.4 (1.19) | 4.3 (1.04) |
| run-515 | 4.9 (1.16) | 4.9 (0.96) | 4.9 (0.99) | 4.9 (0.85) | 4.8 (0.77) |
| run-516 | 4.2 (1.47) | 4.1 (1.17) | 4.1 (1.23) | 4.1 (1.01) | 4.1 (0.87) |
