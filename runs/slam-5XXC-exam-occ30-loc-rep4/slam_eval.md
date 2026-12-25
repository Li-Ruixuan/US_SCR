# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-loc-rep4/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 1.6 | 0.23 | 1.2 / 3.2 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.40 | 2.30 | 100 % | 0.41 |
| run-518 | 1.60 | 2.31 | 100 % | 0.37 |
| run-519 | 1.56 | 3.54 | 100 % | 0.49 |
| run-520 | 1.94 | 3.74 | 100 % | 0.63 |
| run-521 | 1.85 | 2.85 | 100 % | 0.43 |
| run-522 | 1.43 | 3.00 | 100 % | 0.40 |
| run-523 | 1.90 | 3.62 | 100 % | 0.71 |
| run-524 | 2.00 | 3.15 | 100 % | 0.48 |
| **mean** | **1.71** | 3.07 | 100 % | 0.49 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-loc-rep4/poses/*.json --out runs/slam-5XXC-exam-occ30-loc-rep4/shape.md`
