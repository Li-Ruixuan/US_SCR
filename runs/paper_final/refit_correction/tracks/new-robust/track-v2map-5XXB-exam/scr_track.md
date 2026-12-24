# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXB-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.08** | 8.70 | 100 % | 1.063 | 1.37 |
| smoothed 0.25 s | **5.06** | 8.67 | 100 % | 0.469 | 1.05 |
| smoothed 0.5 s | **5.07** | 8.67 | 100 % | 0.475 | 1.10 |
| smoothed 1 s | **5.06** | 8.61 | 100 % | 0.289 | 0.87 |
| smoothed 2 s | **5.06** | 8.60 | 100 % | 0.242 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.4 (1.30) | 4.4 (1.00) | 4.3 (1.05) | 4.3 (0.82) | 4.4 (0.70) |
| run-510 | 5.7 (1.26) | 5.8 (0.92) | 5.7 (0.96) | 5.7 (0.73) | 5.7 (0.55) |
| run-511 | 4.1 (1.11) | 4.1 (0.77) | 4.1 (0.82) | 4.1 (0.58) | 4.1 (0.45) |
| run-512 | 7.7 (1.66) | 7.7 (1.18) | 7.7 (1.25) | 7.8 (0.91) | 7.8 (0.71) |
| run-513 | 4.1 (1.37) | 4.1 (1.05) | 4.1 (1.11) | 4.0 (0.84) | 4.0 (0.64) |
| run-514 | 4.9 (1.58) | 4.9 (1.32) | 4.9 (1.37) | 4.9 (1.15) | 4.9 (1.01) |
| run-515 | 5.1 (1.18) | 5.1 (0.98) | 5.1 (1.02) | 5.0 (0.89) | 5.0 (0.79) |
| run-516 | 4.7 (1.48) | 4.6 (1.18) | 4.6 (1.24) | 4.6 (1.02) | 4.6 (0.86) |
