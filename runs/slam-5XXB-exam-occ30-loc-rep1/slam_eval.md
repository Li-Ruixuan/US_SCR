# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ30-loc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.8 / 7.1 | 1.6 | 0.21 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.44 | 3.90 | 100 % | 0.60 |
| run-510 | 1.67 | 4.84 | 100 % | 0.53 |
| run-511 | 1.59 | 3.12 | 100 % | 0.41 |
| run-512 | 117.38 | 126.67 | 100 % | 1.44 |
| run-513 | 1.30 | 3.54 | 100 % | 0.53 |
| run-514 | 1.61 | 3.04 | 100 % | 0.74 |
| run-515 | 1.80 | 3.21 | 100 % | 0.63 |
| run-516 | 1.73 | 3.02 | 100 % | 0.67 |
| **mean** | **16.07** | 18.92 | 100 % | 0.69 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ30-loc-rep1/poses/*.json --out runs/slam-5XXB-exam-occ30-loc-rep1/shape.md`
