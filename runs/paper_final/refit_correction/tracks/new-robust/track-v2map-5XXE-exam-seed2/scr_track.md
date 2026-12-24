# Single-model tracking: SCR alone on every 2th row (test_5XXE, `runs/v2map-5XXE-exam-seed2/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXE-exam-seed2/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **6.21** | 10.40 | 100 % | 0.710 | 0.99 |
| smoothed 0.25 s | **6.21** | 10.39 | 100 % | 0.363 | 0.84 |
| smoothed 0.5 s | **6.21** | 10.40 | 100 % | 0.370 | 0.88 |
| smoothed 1 s | **6.20** | 10.36 | 100 % | 0.240 | 0.71 |
| smoothed 2 s | **6.18** | 10.33 | 100 % | 0.216 | 0.63 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-529 | 4.9 (0.95) | 4.9 (0.75) | 4.9 (0.79) | 4.9 (0.63) | 4.9 (0.53) |
| run-530 | 6.6 (0.85) | 6.7 (0.66) | 6.6 (0.69) | 6.6 (0.55) | 6.6 (0.48) |
| run-531 | 7.6 (1.13) | 7.7 (1.10) | 7.7 (1.14) | 7.7 (0.96) | 7.7 (0.91) |
| run-532 | 5.7 (1.05) | 5.6 (0.85) | 5.6 (0.89) | 5.6 (0.70) | 5.5 (0.59) |
