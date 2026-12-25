# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ30-reloc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.1 | 1.6 | 0.21 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.39 | 3.50 | 100 % | 0.57 |
| run-510 | 1.86 | 5.32 | 100 % | 0.55 |
| run-511 | 1.62 | 4.26 | 100 % | 0.47 |
| run-512 | 2.96 | 6.67 | 100 % | 0.78 |
| run-513 | 1.26 | 3.24 | 100 % | 0.49 |
| run-514 | 1.62 | 3.00 | 100 % | 0.73 |
| run-515 | 2.01 | 3.23 | 100 % | 0.57 |
| run-516 | 1.77 | 3.49 | 100 % | 0.68 |
| **mean** | **1.81** | 4.09 | 100 % | 0.60 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ30-reloc-rep2/poses/*.json --out runs/slam-5XXB-exam-occ30-reloc-rep2/shape.md`
