# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-loc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 1.7 | 0.23 | 1.2 / 3.2 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.73 | 2.54 | 100 % | 0.31 |
| run-518 | 1.93 | 2.60 | 100 % | 0.25 |
| run-519 | 1.64 | 2.51 | 100 % | 0.32 |
| run-520 | 1.68 | 3.10 | 100 % | 0.49 |
| run-521 | 2.12 | 3.07 | 100 % | 0.36 |
| run-522 | 2.05 | 3.06 | 100 % | 0.34 |
| run-523 | 2.00 | 3.53 | 100 % | 0.64 |
| run-524 | 1.90 | 2.84 | 100 % | 0.39 |
| **mean** | **1.88** | 2.91 | 100 % | 0.39 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-loc-rep2/poses/*.json --out runs/slam-5XXC-exam-loc-rep2/shape.md`
