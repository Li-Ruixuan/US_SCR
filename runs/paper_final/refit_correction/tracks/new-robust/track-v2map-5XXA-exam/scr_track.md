# Single-model tracking: SCR alone on every 2th row (test_5XXA, `runs/v2map-5XXA-exam/best.pt`)

No odometry, no Polaris start pose; Kabsch RANSAC, gate >= 400 inliers; camera calibration from `/data2/u0137815/US_SCR/runs/paper_final/refit_correction/tracks/new-robust/track-v2map-5XXA-exam/map.json`. Error at the US image (5 points, mm): median per sweep, mean over sweeps; step-to-step error = mean change of the error vector between rows (2 row(s), 66 ms) and 8 rows (anchoring.py's odometry step).

| method | US image median | p90 | frames with a pose | step, 2 row(s) | step, 8 rows |
|---|---|---|---|---|---|
| raw | **2.25** | 4.71 | 100 % | 1.248 | 1.50 |
| smoothed 0.25 s | **2.13** | 4.52 | 100 % | 0.510 | 1.09 |
| smoothed 0.5 s | **2.14** | 4.53 | 100 % | 0.517 | 1.14 |
| smoothed 1 s | **2.08** | 4.47 | 100 % | 0.288 | 0.84 |
| smoothed 2 s | **2.04** | 4.42 | 100 % | 0.227 | 0.64 |

Per sweep (US image median, step 8 rows):

| sweep | raw | smoothed 0.25 s | smoothed 0.5 s | smoothed 1 s | smoothed 2 s |
|---|---|---|---|---|---|
| run-501 | 2.3 (1.43) | 2.3 (1.03) | 2.3 (1.08) | 2.3 (0.79) | 2.3 (0.55) |
| run-502 | 1.7 (1.26) | 1.6 (0.92) | 1.6 (0.97) | 1.6 (0.74) | 1.6 (0.65) |
| run-503 | 2.7 (1.43) | 2.6 (1.06) | 2.6 (1.12) | 2.6 (0.84) | 2.6 (0.64) |
| run-504 | 2.6 (1.94) | 2.4 (1.42) | 2.4 (1.48) | 2.3 (1.14) | 2.2 (0.93) |
| run-505 | 2.7 (1.77) | 2.6 (1.34) | 2.6 (1.41) | 2.5 (1.05) | 2.5 (0.84) |
| run-506 | 2.2 (1.47) | 2.1 (1.07) | 2.1 (1.13) | 2.1 (0.83) | 2.0 (0.61) |
| run-507 | 2.3 (1.43) | 2.0 (0.94) | 2.0 (1.01) | 1.9 (0.69) | 1.8 (0.48) |
| run-508 | 1.5 (1.27) | 1.4 (0.90) | 1.4 (0.95) | 1.3 (0.66) | 1.2 (0.47) |
