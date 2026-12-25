# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-reloc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 1.9 | 0.24 | 1.2 / 3.3 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.61 | 2.36 | 100 % | 0.37 |
| run-518 | 1.87 | 2.63 | 100 % | 0.32 |
| run-519 | 1.77 | 2.53 | 100 % | 0.39 |
| run-520 | 1.80 | 3.23 | 100 % | 0.54 |
| run-521 | 2.03 | 3.16 | 100 % | 0.43 |
| run-522 | 1.96 | 3.22 | 100 % | 0.40 |
| run-523 | 2.08 | 3.76 | 100 % | 0.71 |
| run-524 | 1.88 | 3.19 | 100 % | 0.46 |
| **mean** | **1.87** | 3.01 | 100 % | 0.45 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-reloc-rep3/poses/*.json --out runs/slam-5XXC-exam-occ30-reloc-rep3/shape.md`
