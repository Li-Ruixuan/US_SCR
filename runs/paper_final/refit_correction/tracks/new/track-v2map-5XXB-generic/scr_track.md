# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXB-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **3.24** | 7.74 | 100 % | 0.981 | 1.27 |
| smoothed 0.25 s | **3.19** | 7.65 | 100 % | 0.442 | 0.98 |
| smoothed 0.5 s | **3.20** | 7.66 | 100 % | 0.444 | 1.02 |
| smoothed 1 s | **3.19** | 7.60 | 100 % | 0.275 | 0.82 |
| smoothed 2 s | **3.17** | 7.61 | 100 % | 0.234 | 0.68 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 3.8 (1.27) | 3.7 (0.98) | 3.7 (1.02) | 3.7 (0.80) | 3.8 (0.69) |
| run-510 | 2.6 (1.22) | 2.5 (0.88) | 2.5 (0.91) | 2.5 (0.69) | 2.5 (0.53) |
| run-511 | 2.0 (1.00) | 1.9 (0.68) | 1.9 (0.72) | 1.9 (0.52) | 1.9 (0.40) |
| run-512 | 4.6 (1.35) | 4.6 (1.01) | 4.6 (1.05) | 4.7 (0.82) | 4.6 (0.66) |
| run-513 | 2.8 (1.27) | 2.7 (0.97) | 2.7 (1.02) | 2.7 (0.78) | 2.6 (0.60) |
| run-514 | 3.0 (1.57) | 2.9 (1.31) | 3.0 (1.36) | 3.0 (1.13) | 2.9 (1.01) |
| run-515 | 3.8 (1.10) | 3.8 (0.92) | 3.8 (0.94) | 3.8 (0.82) | 3.7 (0.74) |
| run-516 | 3.4 (1.37) | 3.4 (1.12) | 3.4 (1.16) | 3.4 (0.96) | 3.4 (0.82) |
