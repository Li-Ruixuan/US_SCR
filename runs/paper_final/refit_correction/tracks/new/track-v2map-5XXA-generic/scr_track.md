# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-generic/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new/track-v2map-5XXA-generic/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **12.43** | 18.45 | 100 % | 1.810 | 2.15 |
| smoothed 0.25 s | **12.31** | 18.38 | 100 % | 0.717 | 1.56 |
| smoothed 0.5 s | **12.33** | 18.42 | 100 % | 0.721 | 1.64 |
| smoothed 1 s | **12.31** | 18.35 | 100 % | 0.393 | 1.25 |
| smoothed 2 s | **12.29** | 18.31 | 100 % | 0.296 | 0.95 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 12.0 (1.75) | 12.0 (1.26) | 12.1 (1.33) | 12.1 (0.97) | 12.2 (0.72) |
| run-502 | 13.5 (1.71) | 13.4 (1.26) | 13.4 (1.32) | 13.4 (1.02) | 13.4 (0.82) |
| run-503 | 14.4 (2.78) | 14.2 (2.05) | 14.2 (2.14) | 14.0 (1.63) | 14.0 (1.12) |
| run-504 | 9.7 (2.57) | 9.5 (1.92) | 9.5 (1.99) | 9.5 (1.58) | 9.3 (1.32) |
| run-505 | 11.2 (2.80) | 11.1 (2.17) | 11.1 (2.25) | 11.1 (1.82) | 11.0 (1.49) |
| run-506 | 11.0 (1.89) | 10.9 (1.36) | 10.9 (1.42) | 10.8 (1.08) | 10.8 (0.82) |
| run-507 | 14.9 (2.09) | 14.9 (1.38) | 14.9 (1.48) | 15.0 (1.04) | 15.0 (0.71) |
| run-508 | 12.7 (1.58) | 12.6 (1.11) | 12.6 (1.17) | 12.7 (0.84) | 12.6 (0.61) |
