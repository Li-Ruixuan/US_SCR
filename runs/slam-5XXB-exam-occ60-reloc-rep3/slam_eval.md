# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ60-reloc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.8 / 7.2 | 1.5 | 0.22 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.32 | 3.04 | 100 % | 0.65 |
| run-510 | 1.83 | 5.85 | 100 % | 1.53 |
| run-511 | 1.61 | 5.17 | 100 % | 0.96 |
| run-512 | 3.13 | 7.61 | 100 % | 1.15 |
| run-513 | 1.35 | 3.11 | 100 % | 0.89 |
| run-514 | 1.57 | 3.38 | 100 % | 0.83 |
| run-515 | 1.87 | 3.74 | 100 % | 1.14 |
| run-516 | 1.82 | 4.21 | 100 % | 0.86 |
| **mean** | **1.81** | 4.51 | 100 % | 1.00 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ60-reloc-rep3/poses/*.json --out runs/slam-5XXB-exam-occ60-reloc-rep3/shape.md`
