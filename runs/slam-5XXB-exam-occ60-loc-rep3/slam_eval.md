# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ60-loc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.2 | 1.6 | 0.23 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.59 | 4.73 | 100 % | 0.94 |
| run-510 | 1.92 | 14.12 | 100 % | 1.32 |
| run-511 | 1.85 | 6.28 | 100 % | 0.70 |
| run-512 | 6.57 | 24.50 | 100 % | 1.86 |
| run-513 | 1.48 | 4.46 | 100 % | 1.16 |
| run-514 | 1.81 | 4.27 | 100 % | 1.42 |
| run-515 | 2.58 | 35.02 | 100 % | 2.37 |
| run-516 | 2.19 | 86.86 | 100 % | 1.65 |
| **mean** | **2.50** | 22.53 | 100 % | 1.43 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ60-loc-rep3/poses/*.json --out runs/slam-5XXB-exam-occ60-loc-rep3/shape.md`
