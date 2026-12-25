# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-loc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.5 | 1.7 | 0.23 | 1.2 / 3.5 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.52 | 2.46 | 100 % | 0.40 |
| run-518 | 1.77 | 2.71 | 100 % | 0.36 |
| run-519 | 1.74 | 3.16 | 100 % | 0.46 |
| run-520 | 2.05 | 4.30 | 100 % | 0.63 |
| run-521 | 2.17 | 3.35 | 100 % | 0.43 |
| run-522 | 1.80 | 3.13 | 100 % | 0.39 |
| run-523 | 1.99 | 3.82 | 100 % | 0.70 |
| run-524 | 1.91 | 3.31 | 100 % | 0.47 |
| **mean** | **1.87** | 3.28 | 100 % | 0.48 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-loc-rep3/poses/*.json --out runs/slam-5XXC-exam-occ30-loc-rep3/shape.md`
