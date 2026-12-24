# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ60-loc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.8 / 7.2 | 1.6 | 0.22 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.62 | 5.14 | 100 % | 0.96 |
| run-510 | 1.94 | 7.55 | 100 % | 1.29 |
| run-511 | 1.68 | 5.85 | 100 % | 0.68 |
| run-512 | 14.32 | 25.03 | 100 % | 2.30 |
| run-513 | 1.43 | 4.60 | 100 % | 1.13 |
| run-514 | 2.11 | 44.22 | 100 % | 1.49 |
| run-515 | 3.22 | 27.00 | 100 % | 2.34 |
| run-516 | 2.32 | 83.57 | 100 % | 1.52 |
| **mean** | **3.58** | 25.37 | 100 % | 1.46 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ60-loc-rep1/poses/*.json --out runs/slam-5XXB-exam-occ60-loc-rep1/shape.md`
