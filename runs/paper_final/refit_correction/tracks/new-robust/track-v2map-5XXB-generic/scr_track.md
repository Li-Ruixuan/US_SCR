# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.20** | 7.63 | 100 % | 0.981 | 1.27 |
| smoothed 0.25 s | **3.16** | 7.50 | 100 % | 0.442 | 0.98 |
| smoothed 0.5 s | **3.16** | 7.52 | 100 % | 0.444 | 1.02 |
| smoothed 1 s | **3.15** | 7.46 | 100 % | 0.275 | 0.82 |
| smoothed 2 s | **3.13** | 7.47 | 100 % | 0.234 | 0.68 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 3.5 (1.27) | 3.4 (0.98) | 3.4 (1.02) | 3.4 (0.80) | 3.5 (0.69) |
| run-510 | 2.7 (1.22) | 2.7 (0.88) | 2.6 (0.91) | 2.6 (0.69) | 2.6 (0.53) |
| run-511 | 2.0 (1.00) | 1.9 (0.68) | 1.9 (0.72) | 1.9 (0.52) | 1.9 (0.40) |
| run-512 | 4.9 (1.35) | 4.9 (1.01) | 4.9 (1.05) | 5.0 (0.82) | 4.9 (0.66) |
| run-513 | 2.5 (1.27) | 2.4 (0.97) | 2.5 (1.02) | 2.4 (0.78) | 2.4 (0.60) |
| run-514 | 2.9 (1.57) | 2.9 (1.31) | 2.9 (1.36) | 2.9 (1.13) | 2.8 (1.01) |
| run-515 | 3.7 (1.10) | 3.6 (0.92) | 3.6 (0.94) | 3.6 (0.82) | 3.6 (0.74) |
| run-516 | 3.4 (1.37) | 3.4 (1.12) | 3.5 (1.16) | 3.4 (0.96) | 3.4 (0.82) |
