# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-loc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 1.5 | 0.23 | 1.2 / 3.2 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.75 | 2.40 | 100 % | 0.30 |
| run-518 | 2.04 | 2.57 | 100 % | 0.24 |
| run-519 | 1.80 | 2.62 | 100 % | 0.32 |
| run-520 | 1.82 | 3.38 | 100 % | 0.50 |
| run-521 | 2.34 | 3.04 | 100 % | 0.36 |
| run-522 | 2.18 | 3.17 | 100 % | 0.34 |
| run-523 | 2.08 | 3.63 | 100 % | 0.64 |
| run-524 | 1.78 | 2.92 | 100 % | 0.39 |
| **mean** | **1.98** | 2.97 | 100 % | 0.39 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-loc-rep1/poses/*.json --out runs/slam-5XXC-exam-loc-rep1/shape.md`
