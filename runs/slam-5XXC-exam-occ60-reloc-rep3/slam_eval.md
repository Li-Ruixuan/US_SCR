# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-reloc-rep3/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.5 | 1.8 | 0.23 | 1.2 / 3.4 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.83 | 4.94 | 100 % | 0.53 |
| run-518 | 2.01 | 5.24 | 100 % | 0.46 |
| run-519 | 1.97 | 4.18 | 100 % | 0.52 |
| run-520 | 1.95 | 4.40 | 100 % | 0.69 |
| run-521 | 2.24 | 4.28 | 100 % | 0.52 |
| run-522 | 2.04 | 5.61 | 100 % | 0.55 |
| run-523 | 2.11 | 4.94 | 100 % | 0.81 |
| run-524 | 1.95 | 4.54 | 100 % | 0.57 |
| **mean** | **2.01** | 4.77 | 100 % | 0.58 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-reloc-rep3/poses/*.json --out runs/slam-5XXC-exam-occ60-reloc-rep3/shape.md`
