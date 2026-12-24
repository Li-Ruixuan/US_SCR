# Single-model tracking: SCR alone on every 2th row (test_5XXB, `runs/v2map-5XXB-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXB-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **5.16** | 8.75 | 100 % | 1.063 | 1.37 |
| smoothed 0.25 s | **5.14** | 8.71 | 100 % | 0.469 | 1.05 |
| smoothed 0.5 s | **5.15** | 8.73 | 100 % | 0.475 | 1.10 |
| smoothed 1 s | **5.14** | 8.66 | 100 % | 0.289 | 0.87 |
| smoothed 2 s | **5.14** | 8.65 | 100 % | 0.242 | 0.71 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-509 | 4.5 (1.30) | 4.4 (1.00) | 4.4 (1.05) | 4.4 (0.82) | 4.5 (0.70) |
| run-510 | 5.9 (1.26) | 5.9 (0.92) | 5.9 (0.96) | 5.9 (0.73) | 5.8 (0.55) |
| run-511 | 4.2 (1.11) | 4.1 (0.77) | 4.1 (0.82) | 4.2 (0.58) | 4.1 (0.45) |
| run-512 | 7.7 (1.66) | 7.7 (1.18) | 7.7 (1.25) | 7.8 (0.91) | 7.8 (0.71) |
| run-513 | 4.2 (1.37) | 4.2 (1.05) | 4.2 (1.11) | 4.1 (0.84) | 4.2 (0.64) |
| run-514 | 5.0 (1.58) | 5.0 (1.32) | 5.0 (1.37) | 5.0 (1.15) | 5.0 (1.01) |
| run-515 | 5.1 (1.18) | 5.1 (0.98) | 5.2 (1.02) | 5.1 (0.89) | 5.1 (0.79) |
| run-516 | 4.7 (1.48) | 4.7 (1.18) | 4.7 (1.24) | 4.7 (1.02) | 4.7 (0.86) |
