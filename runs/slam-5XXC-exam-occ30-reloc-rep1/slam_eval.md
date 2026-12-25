# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ30-reloc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 1.7 | 0.23 | 1.2 / 3.4 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.27 | 2.09 | 100 % | 0.38 |
| run-518 | 1.55 | 2.31 | 100 % | 0.33 |
| run-519 | 1.50 | 2.38 | 100 % | 0.39 |
| run-520 | 1.71 | 3.04 | 100 % | 0.53 |
| run-521 | 1.77 | 2.85 | 100 % | 0.42 |
| run-522 | 1.52 | 2.86 | 100 % | 0.40 |
| run-523 | 1.85 | 3.53 | 100 % | 0.71 |
| run-524 | 1.83 | 2.95 | 100 % | 0.45 |
| **mean** | **1.63** | 2.75 | 100 % | 0.45 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ30-reloc-rep1/poses/*.json --out runs/slam-5XXC-exam-occ30-reloc-rep1/shape.md`
