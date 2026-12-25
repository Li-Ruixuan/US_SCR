# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-reloc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 2.0 | 0.24 | 1.2 / 3.3 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 2.33 | 3.11 | 100 % | 0.38 |
| run-518 | 2.58 | 3.20 | 100 % | 0.33 |
| run-519 | 2.48 | 3.41 | 100 % | 0.38 |
| run-520 | 1.94 | 3.82 | 100 % | 0.53 |
| run-521 | 2.88 | 3.89 | 100 % | 0.44 |
| run-522 | 2.57 | 3.79 | 100 % | 0.41 |
| run-523 | 2.49 | 4.29 | 100 % | 0.72 |
| run-524 | 2.12 | 3.51 | 100 % | 0.48 |
| **mean** | **2.42** | 3.63 | 100 % | 0.46 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-reloc-rep2/poses/*.json --out runs/slam-5XXC-exam-occ30-reloc-rep2/shape.md`
