# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ30-reloc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.8 / 7.1 | 1.7 | 0.21 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.46 | 3.81 | 100 % | 0.59 |
| run-510 | 1.85 | 5.65 | 100 % | 0.56 |
| run-511 | 1.73 | 4.63 | 100 % | 0.47 |
| run-512 | 2.83 | 6.05 | 100 % | 0.79 |
| run-513 | 1.29 | 3.70 | 100 % | 0.51 |
| run-514 | 1.73 | 3.40 | 100 % | 0.75 |
| run-515 | 2.00 | 3.15 | 100 % | 0.59 |
| run-516 | 1.91 | 3.77 | 100 % | 0.70 |
| **mean** | **1.85** | 4.27 | 100 % | 0.62 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ30-reloc-rep1/poses/*.json --out runs/slam-5XXB-exam-occ30-reloc-rep1/shape.md`
