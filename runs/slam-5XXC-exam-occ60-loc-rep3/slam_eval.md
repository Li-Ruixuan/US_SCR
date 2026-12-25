# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-loc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 1.7 | 0.23 | 1.2 / 3.4 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 2.02 | 5.43 | 100 % | 0.58 |
| run-518 | 2.21 | 4.43 | 100 % | 0.42 |
| run-519 | 2.17 | 10.47 | 100 % | 1.15 |
| run-520 | 2.05 | 7.38 | 100 % | 1.00 |
| run-521 | 2.39 | 5.97 | 100 % | 0.60 |
| run-522 | 1.98 | 5.37 | 100 % | 0.55 |
| run-523 | 2.26 | 5.56 | 100 % | 0.92 |
| run-524 | 2.08 | 5.55 | 100 % | 0.76 |
| **mean** | **2.15** | 6.27 | 100 % | 0.75 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-loc-rep3/poses/*.json --out runs/slam-5XXC-exam-occ60-loc-rep3/shape.md`
