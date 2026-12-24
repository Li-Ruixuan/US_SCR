# RGB-D SLAM baseline: test_5XXA (`runs/slam-5XXA-after-map/CameraTrajectory.txt`)

One alignment of the session and the camera calibration (fitted on the room scan: 7.7 mm, 1.72 deg) from the room-scan frames (room-503) against Polaris; the sweeps are not used for the fit. Smoothing: 2 s.

| room scan: frames with a pose | scene points at 1 m (median / p90) | camera position | rotation | 1 s motion (median / p90) |
|---|---|---|---|---|
| 100 % | 2.5 / 4.7 | 1.7 | 0.13 | 1.7 / 3.9 |

| sweep | US image median | p90 | frames with a pose | step, 8 rows |
|---|---|---|---|---|
| run-501 | nan | nan | 0 % | nan |
| **mean** | **nan** | nan | 0 % | nan |

Shape: `python tools/us_analysis.py shape --json runs/slam-5XXA-after-map/poses/*.json --out runs/slam-5XXA-after-map/shape.md`
