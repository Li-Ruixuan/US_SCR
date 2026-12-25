# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-loc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 1.7 | 0.23 | 1.2 / 3.3 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.77 | 4.31 | 100 % | 0.56 |
| run-518 | 1.81 | 4.16 | 100 % | 0.39 |
| run-519 | 2.01 | 52.89 | 100 % | 1.10 |
| run-520 | 1.93 | 6.89 | 100 % | 0.98 |
| run-521 | 2.01 | 6.08 | 100 % | 0.62 |
| run-522 | 1.69 | 5.66 | 100 % | 0.55 |
| run-523 | 2.11 | 5.71 | 100 % | 0.95 |
| run-524 | 2.04 | 5.92 | 100 % | 0.75 |
| **mean** | **1.92** | 11.45 | 100 % | 0.74 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-loc-rep2/poses/*.json --out runs/slam-5XXC-exam-occ60-loc-rep2/shape.md`
