# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-loc-rep4/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 1.8 | 0.24 | 1.2 / 3.3 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 2.15 | 6.82 | 100 % | 0.62 |
| run-518 | 2.36 | 5.53 | 100 % | 0.44 |
| run-519 | 4.85 | 45.71 | 100 % | 1.05 |
| run-520 | 1.98 | 7.86 | 100 % | 1.00 |
| run-521 | 2.63 | 6.94 | 100 % | 0.65 |
| run-522 | 2.26 | 5.67 | 100 % | 0.56 |
| run-523 | 2.37 | 6.10 | 100 % | 0.95 |
| run-524 | 2.08 | 5.63 | 100 % | 0.74 |
| **mean** | **2.59** | 11.28 | 100 % | 0.75 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-loc-rep4/poses/*.json --out runs/slam-5XXC-exam-occ60-loc-rep4/shape.md`
