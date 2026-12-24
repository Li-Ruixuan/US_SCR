# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **11.90** | 18.32 | 100 % | 1.810 | 2.15 |
| smoothed 0.25 s | **11.86** | 18.24 | 100 % | 0.717 | 1.56 |
| smoothed 0.5 s | **11.87** | 18.26 | 100 % | 0.721 | 1.64 |
| smoothed 1 s | **11.84** | 18.18 | 100 % | 0.393 | 1.25 |
| smoothed 2 s | **11.85** | 18.15 | 100 % | 0.297 | 0.95 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 12.0 (1.75) | 12.1 (1.26) | 12.1 (1.33) | 12.1 (0.97) | 12.1 (0.72) |
| run-502 | 13.1 (1.71) | 13.0 (1.26) | 13.0 (1.32) | 13.0 (1.02) | 13.0 (0.82) |
| run-503 | 14.0 (2.78) | 13.7 (2.05) | 13.8 (2.14) | 13.6 (1.63) | 13.6 (1.12) |
| run-504 | 9.3 (2.57) | 9.3 (1.92) | 9.3 (1.99) | 9.2 (1.58) | 9.2 (1.33) |
| run-505 | 10.1 (2.80) | 10.2 (2.17) | 10.2 (2.25) | 10.1 (1.82) | 10.1 (1.50) |
| run-506 | 10.0 (1.89) | 9.9 (1.36) | 9.9 (1.43) | 9.9 (1.08) | 9.9 (0.82) |
| run-507 | 14.6 (2.09) | 14.7 (1.38) | 14.7 (1.48) | 14.7 (1.04) | 14.8 (0.71) |
| run-508 | 12.1 (1.58) | 12.1 (1.11) | 12.1 (1.17) | 12.2 (0.84) | 12.2 (0.61) |
