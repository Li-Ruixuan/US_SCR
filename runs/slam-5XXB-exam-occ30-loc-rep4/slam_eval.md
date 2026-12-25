# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ30-loc-rep4/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.1 | 1.6 | 0.21 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.40 | 3.74 | 100 % | 0.60 |
| run-510 | 1.72 | 4.42 | 100 % | 0.55 |
| run-511 | 1.52 | 3.04 | 100 % | 0.42 |
| run-512 | 130.31 | 136.97 | 100 % | 1.49 |
| run-513 | 1.25 | 3.39 | 100 % | 0.52 |
| run-514 | 1.50 | 3.08 | 100 % | 0.75 |
| run-515 | 1.72 | 3.29 | 100 % | 0.66 |
| run-516 | 1.66 | 2.92 | 100 % | 0.69 |
| **mean** | **17.63** | 20.11 | 100 % | 0.71 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ30-loc-rep4/poses/*.json --out runs/slam-5XXB-exam-occ30-loc-rep4/shape.md`
