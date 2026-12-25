# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-loc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.1 | 1.5 | 0.22 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.24 | 2.54 | 100 % | 0.52 |
| run-510 | 1.67 | 2.40 | 100 % | 0.40 |
| run-511 | 1.29 | 2.06 | 100 % | 0.32 |
| run-512 | 2.69 | 3.81 | 100 % | 0.50 |
| run-513 | 1.25 | 2.25 | 100 % | 0.42 |
| run-514 | 1.40 | 2.63 | 100 % | 0.65 |
| run-515 | 1.74 | 2.72 | 100 % | 0.45 |
| run-516 | 1.46 | 2.97 | 100 % | 0.59 |
| **mean** | **1.59** | 2.67 | 100 % | 0.48 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-loc-rep1/poses/*.json --out runs/slam-5XXB-exam-loc-rep1/shape.md`
