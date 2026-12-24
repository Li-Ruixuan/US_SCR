# Camera correction fitted without a test set (tools/paper/refit_correction.py)

Re-scoring of stored results only. CHECK FAILED: none

## 2. Choice of the scan (rule fixed before any test error is computed)

Rule: at least 95 % of the room-scan images placed and median camera error at most 4.32 mm after the joint fit of A and X on these images (scr_map.align_calib).

| Scan | Map folder | images placed | camera error median / p90 (mm) | per scan: median / p90 (n) | 1 s motion p90 (mm) | rule |
|---|---|---|---|---|---|---|
| Val-F (2XX), room-201 + room-202 | `runs/map-2XX` | 99.98 % of 5366 | 5.23 / 14.60 | room-201: 5.87 / 25.00 (3588); room-202: 4.46 / 7.19 (1777) | 32.11 | fail |
| room-503 (Ref-P, after the sweeps) | `runs/map-5XXA-after` | 100.00 % of 1763 | 1.62 / 3.52 | room-503: 1.62 / 3.52 (1763) | 3.95 | pass |

Chosen: **room-503 (Ref-P, after the sweeps)** (`runs/map-5XXA-after`), the first scan in the order of section 2 that passes.

## 3. New against current correction
- current X (Ref-F1, `runs/repro/map-3XX/map.json`): |t| 31.71 mm, 1.51 deg
- new X (room-503 (Ref-P, after the sweeps)): |t| 32.80 mm, 2.28 deg
- difference: translation 9.64 mm, rotation 1.14 deg; displacement of the US image centre 10.38 mm (in the camera frame, before any alignment)

## 1. Reproduction check
Re-scoring the stored raw poses with the current correction (and unchanged alignment) reproduces every stored per-sweep value of the 25 tracks: yes.

## 4a. Every value, new correction with the robust alignment (the objective of the joint fit; the paper: "a robust fit"): current / new / difference (mm)

| Row | absolute, current | absolute, new | diff | shape, current | shape, new | diff | worst sweep, current / new | n |
|---|---|---|---|---|---|---|---|---|
| Ref-P exam-view | 2.26 ± 0.38 | 2.04 ± 0.46 | -0.22 | 1.90 | 2.09 | +0.19 | 2.78 / 2.60 | 8 |
| Ref-P generic | 13.57 ± 2.16 | 11.85 ± 1.96 | -1.73 | 3.79 | 3.87 | +0.08 | 16.25 / 14.76 | 8 |
| Ref-F1 exam-view | 2.34 ± 0.47 | 2.37 ± 0.80 | +0.04 | 1.72 | 1.84 | +0.12 | 2.97 / 3.69 | 5 |
| Ref-F2 generic | 5.04 ± 1.51 | 5.75 ± 1.71 | +0.72 | 2.94 | 3.02 | +0.08 | 7.02 / 8.01 | 8 |
| Rearr-P1 exam-view | 4.41 ± 0.92 | 5.06 ± 1.22 | +0.64 | 2.81 | 2.93 | +0.12 | 6.34 / 7.78 | 8 |
| Rearr-P1 generic | 3.35 ± 0.57 | 3.13 ± 0.94 | -0.23 | 2.46 | 2.61 | +0.15 | 4.27 / 4.93 | 8 |
| Rearr-P2 exam-view | 3.09 ± 0.93 | 2.49 ± 1.26 | -0.60 | 1.76 | 1.96 | +0.20 | 5.00 / 4.95 | 8 |
| Rearr-P2 generic | 6.32 ± 0.88 | 3.23 ± 0.87 | -3.09 | 1.76 | 1.77 | +0.01 | 7.42 / 4.63 | 8 |
| Rearr-F1 generic | 6.55 ± 0.79 | 5.91 ± 0.81 | -0.64 | 2.40 | 2.55 | +0.15 | 7.49 / 6.89 | 4 |
| Rearr-F2 generic (4XXC) | 9.40 ± 1.62 | 7.23 ± 1.28 | -2.18 | 2.05 | 2.45 | +0.40 | 11.69 / 8.98 | 4 |
| second volunteer (4XXD) | 11.54 ± 2.30 | 9.75 ± 2.98 | -1.79 | 3.10 | 3.35 | +0.24 | 15.08 / 14.05 | 6 |
| Empty-P exam-view | 5.86 ± 1.06 | 6.25 ± 1.27 | +0.39 | 3.04 | 2.95 | -0.09 | 7.44 / 7.73 | 4 |
| Empty-P generic | 13.07 ± 1.59 | 4.35 ± 1.66 | -8.72 | 2.83 | 2.78 | -0.04 | 15.05 / 6.51 | 4 |
| Arm-P exam-view | 2.19 ± 0.25 | 1.91 ± 0.61 | -0.28 | 1.70 | 1.64 | -0.06 | 2.47 / 2.52 | 4 |
| Arm-P generic | 5.09 ± 0.48 | 2.09 ± 0.43 | -3.00 | 1.28 | 1.32 | +0.04 | 5.45 / 2.47 | 4 |
| Arm-F generic | 7.07 ± 3.27 | 5.59 ± 2.92 | -1.48 | 2.98 | 3.25 | +0.28 | 11.69 / 9.74 | 4 |
| Ref-F1 without loop closures | 5.76 ± 1.42 | 5.43 ± 1.53 | -0.33 | 3.18 | 3.14 | -0.04 | 7.73 / 7.93 | 5 |
| Ref-F1 full-resolution input | 2.53 ± 0.51 | 2.48 ± 0.64 | -0.04 | 1.72 | 1.85 | +0.13 | 3.13 / 3.51 | 5 |
| Ref-F1 no smoothing | 2.50 ± 0.43 | 2.54 ± 0.77 | +0.03 | – | – | – | 2.96 / 3.81 | 5 |
| Ref-F1 real time (1 s, delay 0.25 s) | 2.34 ± 0.47 | 2.38 ± 0.77 | +0.04 | – | – | – | 2.97 / 3.64 | 5 |
| Ref-F1 causal (0.25 s, no delay) | 2.42 ± 0.41 | 2.29 ± 0.65 | -0.14 | – | – | – | 3.00 / 3.39 | 5 |
| Ref-F1 last 3 sweeps, map room-301 only | 2.94 ± 0.67 | 3.52 ± 1.11 | +0.58 | 2.18 | 2.47 | +0.29 | 3.54 / 4.51 | 3 |
| Ref-F1 last 3 sweeps, map both scans | 2.07 ± 0.33 | 2.52 ± 1.09 | +0.45 | 1.84 | 2.01 | +0.17 | 2.38 / 3.69 | 3 |
| Ref-P exam-view + generic in one map | 3.11 ± 0.39 | 2.69 ± 0.52 | -0.42 | 1.81 | 1.84 | +0.02 | 3.67 / 3.60 | 8 |
| Rearr-P1 none | 4.41 ± 0.92 | 5.06 ± 1.22 | +0.64 | 2.81 | 2.93 | +0.12 | 6.34 / 7.78 | 8 |
| Rearr-P1 30 % | 5.15 ± 1.14 | 5.78 ± 1.30 | +0.64 | 3.38 | 3.51 | +0.13 | 7.46 / 8.68 | 8 |
| Rearr-P1 60 % | 5.25 ± 1.43 | 6.04 ± 1.66 | +0.79 | 3.88 | 4.06 | +0.18 | 8.38 / 9.85 | 8 |
| Rearr-P2 none | 3.09 ± 0.93 | 2.49 ± 1.26 | -0.60 | 1.76 | 1.96 | +0.20 | 5.00 / 4.95 | 8 |
| Rearr-P2 30 % | 3.53 ± 1.13 | 2.97 ± 1.47 | -0.56 | 2.27 | 2.47 | +0.19 | 6.03 / 5.82 | 8 |
| Rearr-P2 60 % | 3.86 ± 1.28 | 3.45 ± 1.84 | -0.41 | 2.80 | 2.95 | +0.15 | 6.58 / 7.16 | 8 |
| Rearr-P2 with Rearr-P1's map | 40.70 ± 22.41 | 41.05 ± 22.80 | +0.35 | 29.24 | 29.20 | -0.04 | 67.77 / 69.04 | 8 |
| Rearr-P2 with Rearr-P1's map, run-517 | 34.96 ± nan | 34.10 ± nan | -0.86 | 33.86 | 33.66 | -0.20 | 34.96 / 34.10 | 1 |
| Arm-F sweep 1 (run-425) | 5.28 ± nan | 3.93 ± nan | -1.35 | 3.09 | 3.32 | +0.23 | 5.28 / 3.93 | 1 |
| Arm-F sweep 2 (run-426) | 6.97 ± nan | 5.44 ± nan | -1.53 | 3.61 | 3.70 | +0.09 | 6.97 / 5.44 | 1 |
| Rearr-F2 + second volunteer (merged, 10 sweeps) | 10.69 ± 2.24 | 8.74 ± 2.68 | -1.94 | 2.68 | 2.99 | +0.31 | 15.08 / 14.05 | 10 |
| Forearm mean (4 sets) (mean of set means ± SD between them) | 7.34 ± 2.39 | 6.50 ± 1.50 | -0.84 | 2.75 | 2.95 | +0.20 | – | 4 sets |
| Ref-F1 without camera correction | 11.49 | unchanged (no correction) | 0 | 4.08 | unchanged | 0 | – | 5 |

## 4b. Every value, new correction with the Kabsch alignment on the view points (the code path for a fixed correction, `scr_map.align`): current / new / difference (mm)

| Row | absolute, current | absolute, new | diff | shape, current | shape, new | diff | worst sweep, current / new | n |
|---|---|---|---|---|---|---|---|---|
| Ref-P exam-view | 2.26 ± 0.38 | 2.25 ± 0.48 | -0.01 | 1.90 | 2.09 | +0.19 | 2.78 / 2.85 | 8 |
| Ref-P generic | 13.57 ± 2.16 | 12.29 ± 1.86 | -1.29 | 3.79 | 3.87 | +0.08 | 16.25 / 15.01 | 8 |
| Ref-F1 exam-view | 2.34 ± 0.47 | 3.40 ± 1.06 | +1.06 | 1.72 | 1.84 | +0.12 | 2.97 / 5.02 | 5 |
| Ref-F2 generic | 5.04 ± 1.51 | 6.39 ± 1.85 | +1.36 | 2.94 | 3.02 | +0.08 | 7.02 / 8.79 | 8 |
| Rearr-P1 exam-view | 4.41 ± 0.92 | 5.14 ± 1.22 | +0.72 | 2.81 | 2.93 | +0.12 | 6.34 / 7.84 | 8 |
| Rearr-P1 generic | 3.35 ± 0.57 | 3.17 ± 0.87 | -0.19 | 2.46 | 2.61 | +0.15 | 4.27 / 4.63 | 8 |
| Rearr-P2 exam-view | 3.09 ± 0.93 | 2.80 ± 1.27 | -0.29 | 1.76 | 1.96 | +0.20 | 5.00 / 5.37 | 8 |
| Rearr-P2 generic | 6.32 ± 0.88 | 5.66 ± 1.08 | -0.66 | 1.76 | 1.77 | +0.01 | 7.42 / 7.15 | 8 |
| Rearr-F1 generic | 6.55 ± 0.79 | 6.65 ± 0.71 | +0.10 | 2.40 | 2.55 | +0.15 | 7.49 / 7.41 | 4 |
| Rearr-F2 generic (4XXC) | 9.40 ± 1.62 | 8.24 ± 1.40 | -1.17 | 2.05 | 2.45 | +0.40 | 11.69 / 10.21 | 4 |
| second volunteer (4XXD) | 11.54 ± 2.30 | 10.90 ± 2.88 | -0.64 | 3.10 | 3.35 | +0.24 | 15.08 / 15.03 | 6 |
| Empty-P exam-view | 5.86 ± 1.06 | 7.00 ± 0.89 | +1.14 | 3.04 | 2.95 | -0.09 | 7.44 / 7.92 | 4 |
| Empty-P generic | 13.07 ± 1.59 | 12.84 ± 1.27 | -0.23 | 2.83 | 2.78 | -0.04 | 15.05 / 14.45 | 4 |
| Arm-P exam-view | 2.19 ± 0.25 | 1.99 ± 0.44 | -0.20 | 1.70 | 1.64 | -0.06 | 2.47 / 2.40 | 4 |
| Arm-P generic | 5.09 ± 0.48 | 4.12 ± 0.60 | -0.97 | 1.28 | 1.32 | +0.04 | 5.45 / 4.70 | 4 |
| Arm-F generic | 7.07 ± 3.27 | 6.41 ± 3.13 | -0.67 | 2.98 | 3.25 | +0.28 | 11.69 / 10.87 | 4 |
| Ref-F1 without loop closures | 5.76 ± 1.42 | 4.94 ± 1.11 | -0.82 | 3.18 | 3.14 | -0.04 | 7.73 / 6.77 | 5 |
| Ref-F1 full-resolution input | 2.53 ± 0.51 | 3.20 ± 0.69 | +0.67 | 1.72 | 1.85 | +0.13 | 3.13 / 4.25 | 5 |
| Ref-F1 no smoothing | 2.50 ± 0.43 | 3.52 ± 1.00 | +1.02 | – | – | – | 2.96 / 5.05 | 5 |
| Ref-F1 real time (1 s, delay 0.25 s) | 2.34 ± 0.47 | 3.37 ± 0.98 | +1.03 | – | – | – | 2.97 / 4.80 | 5 |
| Ref-F1 causal (0.25 s, no delay) | 2.42 ± 0.41 | 3.32 ± 0.89 | +0.89 | – | – | – | 3.00 / 4.57 | 5 |
| Ref-F1 last 3 sweeps, map room-301 only | 2.94 ± 0.67 | 4.50 ± 1.14 | +1.55 | 2.18 | 2.47 | +0.29 | 3.54 / 5.43 | 3 |
| Ref-F1 last 3 sweeps, map both scans | 2.07 ± 0.33 | 3.96 ± 1.00 | +1.90 | 1.84 | 2.01 | +0.17 | 2.38 / 5.02 | 3 |
| Ref-P exam-view + generic in one map | 3.11 ± 0.39 | 4.10 ± 0.39 | +0.99 | 1.81 | 1.84 | +0.02 | 3.67 / 4.68 | 8 |
| Rearr-P1 none | 4.41 ± 0.92 | 5.14 ± 1.22 | +0.72 | 2.81 | 2.93 | +0.12 | 6.34 / 7.84 | 8 |
| Rearr-P1 30 % | 5.15 ± 1.14 | 5.87 ± 1.30 | +0.72 | 3.38 | 3.51 | +0.13 | 7.46 / 8.76 | 8 |
| Rearr-P1 60 % | 5.25 ± 1.43 | 6.12 ± 1.65 | +0.87 | 3.88 | 4.06 | +0.18 | 8.38 / 9.91 | 8 |
| Rearr-P2 none | 3.09 ± 0.93 | 2.80 ± 1.27 | -0.29 | 1.76 | 1.96 | +0.20 | 5.00 / 5.37 | 8 |
| Rearr-P2 30 % | 3.53 ± 1.13 | 3.25 ± 1.42 | -0.27 | 2.27 | 2.47 | +0.19 | 6.03 / 6.14 | 8 |
| Rearr-P2 60 % | 3.86 ± 1.28 | 3.73 ± 1.80 | -0.13 | 2.80 | 2.95 | +0.15 | 6.58 / 7.40 | 8 |
| Rearr-P2 with Rearr-P1's map | 40.70 ± 22.41 | 41.14 ± 22.71 | +0.45 | 29.24 | 29.20 | -0.04 | 67.77 / 68.99 | 8 |
| Rearr-P2 with Rearr-P1's map, run-517 | 34.96 ± nan | 34.26 ± nan | -0.70 | 33.86 | 33.66 | -0.20 | 34.96 / 34.26 | 1 |
| Arm-F sweep 1 (run-425) | 5.28 ± nan | 4.34 ± nan | -0.94 | 3.09 | 3.32 | +0.23 | 5.28 / 4.34 | 1 |
| Arm-F sweep 2 (run-426) | 6.97 ± nan | 6.30 ± nan | -0.67 | 3.61 | 3.70 | +0.09 | 6.97 / 6.30 | 1 |
| Rearr-F2 + second volunteer (merged, 10 sweeps) | 10.69 ± 2.24 | 9.84 ± 2.67 | -0.85 | 2.68 | 2.99 | +0.31 | 15.08 / 15.03 | 10 |
| Forearm mean (4 sets) (mean of set means ± SD between them) | 7.34 ± 2.39 | 7.32 ± 1.68 | -0.01 | 2.75 | 2.95 | +0.20 | – | 4 sets |
| Ref-F1 without camera correction | 11.49 | unchanged (no correction) | 0 | 4.08 | unchanged | 0 | – | 5 |

### Map error of every map (camera position, median / p90, mm)

| Map | current alignment | current | new, robust | new, Kabsch |
|---|---|---|---|---|
| `runs/map-3XX-room301` | robust joint | 2.20 | 2.72 / 6.75 | 3.22 / 6.70 |
| `runs/map-4XXA` | Kabsch | 4.82 | 2.56 / 4.62 | 3.44 / 5.51 |
| `runs/map-4XXB` | Kabsch | 2.99 | 1.78 / 3.45 | 2.28 / 4.25 |
| `runs/map-4XXC` | Kabsch | 3.36 | 1.88 / 3.92 | 2.43 / 4.61 |
| `runs/map-5XXA-both` | Kabsch | 3.45 | 3.35 / 9.58 | 4.32 / 10.25 |
| `runs/map-5XXA-exam` | Kabsch | 2.65 | 2.42 / 6.29 | 2.68 / 6.35 |
| `runs/map-5XXA-generic` | Kabsch | 6.46 | 3.92 / 10.29 | 5.65 / 10.29 |
| `runs/map-5XXB-exam` | Kabsch | 2.41 | 2.56 / 4.65 | 2.58 / 4.65 |
| `runs/map-5XXB-generic` | Kabsch | 2.17 | 1.94 / 4.79 | 2.08 / 4.65 |
| `runs/map-5XXC-exam` | Kabsch | 2.17 | 1.88 / 8.39 | 1.93 / 8.79 |
| `runs/map-5XXC-generic` | Kabsch | 5.16 | 1.47 / 4.91 | 3.82 / 6.58 |
| `runs/map-5XXE-exam` | Kabsch | 4.32 | 4.12 / 6.74 | 4.44 / 7.21 |
| `runs/map-5XXE-generic` | Kabsch | 10.90 | 3.56 / 7.27 | 11.24 / 15.39 |
| `runs/repro/map-3XX` | robust joint | 1.96 | 2.11 / 4.10 | 2.70 / 5.28 |
| `runs/repro/map-3XX-noloops` | robust joint | 5.20 | 5.53 / 9.52 | 6.27 / 9.47 |

### Unchanged by construction
- Oracle maps (tracker labels, no correction): `track-3XX`: cam_calib None; `track-4XXA`: cam_calib None; `track-4XXB`: cam_calib None; `track-4XXC`: cam_calib None; `track-4XXD`: cam_calib None; `track-4XXE`: cam_calib None; `track-v2-5XXA-exam`: cam_calib None; `track-v2-5XXA-generic`: cam_calib None.
- Classical pipeline, hybrid and odometry only: tracker-made maps and tracker poses; no camera correction in their code path (`baselines/anchoring.py`), so their values do not change.
- Coverage: computed from the tracker poses of the raw `pose.csv` (rgbd-us `tools/check_coverage.py`, `tools/paper/fig_coverage_error.py`), not from estimated poses: unchanged.
