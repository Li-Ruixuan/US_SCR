# RGB-D SLAM baseline: test_5XXB (`runs/slam-5XXB-exam-occ30-reloc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-505) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.9 / 7.1 | 1.6 | 0.22 | 1.1 / 2.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-509 | 1.49 | 3.70 | 100 % | 0.57 |
| run-510 | 1.69 | 4.85 | 100 % | 0.52 |
| run-511 | 1.59 | 3.91 | 100 % | 0.45 |
| run-512 | 2.72 | 5.60 | 100 % | 0.78 |
| run-513 | 1.37 | 3.34 | 100 % | 0.49 |
| run-514 | 1.53 | 3.16 | 100 % | 0.72 |
| run-515 | 1.77 | 2.93 | 100 % | 0.54 |
| run-516 | 1.73 | 3.44 | 100 % | 0.66 |
| **mean** | **1.74** | 3.87 | 100 % | 0.59 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXB-exam-occ30-reloc-rep3/poses/*.json --out runs/slam-5XXB-exam-occ30-reloc-rep3/shape.md`
