# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ60-reloc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.2 | 1.6 | 0.22 | 1.1 / 3.0 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.53 | 2.75 | 100 % | 0.65 |
| run-510 | 1.88 | 4.60 | 100 % | 0.78 |
| run-511 | 1.56 | 3.58 | 100 % | 0.59 |
| run-512 | 3.22 | 6.39 | 100 % | 0.99 |
| run-513 | 1.54 | 3.33 | 100 % | 0.64 |
| run-514 | 1.74 | 3.23 | 100 % | 0.81 |
| run-515 | 2.11 | 3.42 | 100 % | 0.95 |
| run-516 | 1.83 | 4.48 | 100 % | 1.01 |
| **mean** | **1.92** | 3.97 | 100 % | 0.80 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ60-reloc-rep2/poses/*.json --out runs/slam-5XXB-exam-occ60-reloc-rep2/shape.md`
