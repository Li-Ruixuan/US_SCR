# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ60-loc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.8 / 7.1 | 1.6 | 0.21 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.51 | 4.10 | 100 % | 0.92 |
| run-510 | 1.96 | 11.66 | 100 % | 1.34 |
| run-511 | 1.72 | 5.73 | 100 % | 0.70 |
| run-512 | 6.64 | 25.47 | 100 % | 1.85 |
| run-513 | 1.42 | 9.16 | 100 % | 1.11 |
| run-514 | 1.78 | 4.03 | 100 % | 1.43 |
| run-515 | 2.79 | 24.52 | 100 % | 2.39 |
| run-516 | 2.24 | 81.77 | 100 % | 1.65 |
| **mean** | **2.51** | 20.81 | 100 % | 1.42 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ60-loc-rep2/poses/*.json --out runs/slam-5XXB-exam-occ60-loc-rep2/shape.md`
