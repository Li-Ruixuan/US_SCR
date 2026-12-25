# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-loc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 1.8 | 0.23 | 1.2 / 3.2 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.61 | 2.62 | 100 % | 0.42 |
| run-518 | 1.74 | 2.64 | 100 % | 0.38 |
| run-519 | 1.95 | 3.63 | 100 % | 0.49 |
| run-520 | 1.82 | 4.24 | 100 % | 0.65 |
| run-521 | 2.13 | 3.24 | 100 % | 0.46 |
| run-522 | 1.77 | 3.70 | 100 % | 0.44 |
| run-523 | 2.02 | 3.91 | 100 % | 0.72 |
| run-524 | 1.88 | 3.33 | 100 % | 0.49 |
| **mean** | **1.86** | 3.42 | 100 % | 0.51 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-loc-rep2/poses/*.json --out runs/slam-5XXC-exam-occ30-loc-rep2/shape.md`
