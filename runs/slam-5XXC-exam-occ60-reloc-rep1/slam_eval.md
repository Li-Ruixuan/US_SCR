# RGB-D SLAM baseline: test_5XXC (`runs/slam-5XXC-exam-occ60-reloc-rep1/online.txt`)

One alignment of the session and the camera calibration (fixed from `runs/slam-3XX/slam_eval.json`) from the room-scan frames (room-507) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 3.4 / 6.4 | 2.2 | 0.25 | 1.2 / 3.4 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-517 | 2.66 | 5.77 | 100 % | 0.55 |
| run-518 | 2.80 | 6.42 | 100 % | 0.46 |
| run-519 | 2.54 | 4.99 | 100 % | 0.54 |
| run-520 | 1.98 | 5.02 | 100 % | 0.68 |
| run-521 | 3.08 | 5.35 | 100 % | 0.53 |
| run-522 | 2.70 | 6.31 | 100 % | 0.56 |
| run-523 | 2.34 | 5.46 | 100 % | 0.82 |
| run-524 | 2.17 | 5.13 | 100 % | 0.59 |
| **mean** | **2.53** | 5.56 | 100 % | 0.59 |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXC-exam-occ60-reloc-rep1/poses/*.json --out runs/slam-5XXC-exam-occ60-reloc-rep1/shape.md`
