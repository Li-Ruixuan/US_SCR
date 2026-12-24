# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-exam-occ60/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.83** | 12.02 | 87 % | 1.832 | 2.35 |
| smoothed 0.25 s | **6.09** | 12.22 | 100 % | 0.990 | 2.23 |
| smoothed 0.5 s | **6.07** | 12.17 | 100 % | 0.976 | 2.26 |
| smoothed 1 s | **6.06** | 11.95 | 100 % | 0.695 | 1.89 |
| smoothed 2 s | **6.04** | 11.69 | 100 % | 0.598 | 1.61 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.7 (2.42) | 4.8 (2.13) | 4.8 (2.15) | 4.7 (1.75) | 4.8 (1.51) |
| run-510 | 6.1 (1.72) | 6.3 (1.88) | 6.3 (1.90) | 6.3 (1.67) | 6.3 (1.52) |
| run-511 | 4.4 (1.96) | 4.6 (1.84) | 4.6 (1.87) | 4.6 (1.53) | 4.6 (1.28) |
| run-512 | 9.4 (3.16) | 10.0 (2.83) | 10.0 (2.86) | 9.9 (2.35) | 9.9 (1.88) |
| run-513 | 4.8 (2.10) | 5.2 (1.85) | 5.2 (1.86) | 5.2 (1.55) | 5.2 (1.33) |
| run-514 | 5.4 (2.38) | 5.5 (2.44) | 5.5 (2.52) | 5.5 (2.22) | 5.6 (1.91) |
| run-515 | 5.8 (2.12) | 6.1 (2.02) | 6.1 (1.99) | 6.1 (1.72) | 6.0 (1.45) |
| run-516 | 5.9 (2.98) | 6.1 (2.84) | 6.1 (2.91) | 6.1 (2.36) | 6.0 (1.98) |
