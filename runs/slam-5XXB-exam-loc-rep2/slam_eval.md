# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-loc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.1 | 1.6 | 0.21 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.23 | 2.42 | 100 % | 0.52 |
| run-510 | 1.65 | 2.50 | 100 % | 0.38 |
| run-511 | 1.32 | 1.94 | 100 % | 0.33 |
| run-512 | 2.91 | 4.12 | 100 % | 0.50 |
| run-513 | 1.08 | 2.39 | 100 % | 0.41 |
| run-514 | 1.45 | 2.57 | 100 % | 0.65 |
| run-515 | 2.01 | 3.21 | 100 % | 0.47 |
| run-516 | 1.44 | 3.21 | 100 % | 0.59 |
| **mean** | **1.64** | 2.79 | 100 % | 0.48 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-loc-rep2/poses/*.json --out runs/slam-5XXB-exam-loc-rep2/shape.md`
