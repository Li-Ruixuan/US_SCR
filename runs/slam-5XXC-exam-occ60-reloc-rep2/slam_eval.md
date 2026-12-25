# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-reloc-rep2/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.3 / 6.4 | 1.7 | 0.24 | 1.2 / 3.5 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 1.82 | 4.57 | 100 % | 0.54 |
| run-518 | 1.92 | 4.38 | 100 % | 0.44 |
| run-519 | 1.74 | 3.85 | 100 % | 0.49 |
| run-520 | 1.83 | 4.10 | 100 % | 0.67 |
| run-521 | 2.20 | 3.95 | 100 % | 0.52 |
| run-522 | 2.01 | 5.33 | 100 % | 0.55 |
| run-523 | 2.29 | 4.85 | 100 % | 0.82 |
| run-524 | 1.76 | 4.86 | 100 % | 0.59 |
| **mean** | **1.95** | 4.49 | 100 % | 0.58 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-reloc-rep2/poses/*.json --out runs/slam-5XXC-exam-occ60-reloc-rep2/shape.md`
