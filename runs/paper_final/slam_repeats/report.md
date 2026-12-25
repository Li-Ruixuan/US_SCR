# ORB-SLAM3 repeats under occlusion: failure rate (tools/paper/slam_failure_rate.py)

CHECK FAILED: none

## Reproduction check (section 1)

The paper's single runs, re-scored here: mean (worst sweep) of the absolute error, mm, 2 s smoothing, room-503 correction and robust alignment (tasks_tomorrow.md, rule 5).

| Set | Occluder | Loc. only | Each image relocalised | Proposed |
|---|---|---|---|---|
| Rearr-P1 | none | 1.55 (2.64)<br>`runs/paper_final/slam-5XXB-exam-loc` | 1.51 (2.62)<br>`runs/paper_final/slam-5XXB-exam-reloc` | 5.06 (7.78)<br>`runs/track-v2map-5XXB-exam` |
| Rearr-P1 | 30 % | 17.81 (132.06)<br>`runs/paper_final/slam-5XXB-exam-occ30-loc` | 1.70 (2.86)<br>`runs/paper_final/slam-5XXB-exam-occ30-reloc` | 5.78 (8.68)<br>`runs/track-v2map-5XXB-exam-occ30` |
| Rearr-P1 | 60 % | 3.31 (12.89)<br>`runs/paper_final/slam-5XXB-exam-occ60-loc` | 1.80 (2.95)<br>`runs/slam-5XXB-exam-occ60-reloc-r2` | 6.04 (9.85)<br>`runs/track-v2map-5XXB-exam-occ60` |
| Rearr-P2 | none | 2.12 (2.57)<br>`runs/paper_final/slam-5XXC-exam-loc` | 2.25 (2.56)<br>`runs/paper_final/slam-5XXC-exam-reloc` | 2.49 (4.95)<br>`runs/track-v2map-5XXC-exam` |
| Rearr-P2 | 30 % | 2.27 (2.56)<br>`runs/paper_final/slam-5XXC-exam-occ30-loc` | 2.04 (2.72)<br>`runs/paper_final/slam-5XXC-exam-occ30-reloc` | 2.97 (5.82)<br>`runs/track-v2map-5XXC-exam-occ30` |
| Rearr-P2 | 60 % | 2.41 (2.74)<br>`runs/slam-5XXC-exam-occ60-loc-r4` | 1.95 (2.80)<br>`runs/slam-5XXC-exam-occ60-reloc-r2` | 3.45 (7.16)<br>`runs/track-v2map-5XXC-exam-occ60` |

The three settings whose original run stopped early use their complete replacement.

## Table 1: absolute and shape error per setting

Absolute error: mean over the runs of the run means (mm), SD between the run means, worst sweep over all runs. Shape error: mean over the runs of the run means. n = complete runs.

| System | Set | Occluder | n | Absolute, mean (SD) | Worst sweep | Shape |
|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | Rearr-P1 | none | 4 | 1.55 (0.04) | 2.74 | 1.15 |
| ORB-SLAM3, localisation only | Rearr-P1 | 30 % | 4 | 17.22 (0.80) | 132.06 | 6.25 |
| ORB-SLAM3, localisation only | Rearr-P1 | 60 % | 4 | 2.92 (0.57) | 14.19 | 6.39 |
| ORB-SLAM3, localisation only | Rearr-P2 | none | 4 | 1.97 (0.09) | 2.52 | 1.13 |
| ORB-SLAM3, localisation only | Rearr-P2 | 30 % | 4 | 1.99 (0.19) | 2.57 | 1.36 |
| ORB-SLAM3, localisation only | Rearr-P2 | 60 % | 4 | 2.28 (0.21) | 4.73 | 2.49 |
| ORB-SLAM3, localisation only | Arm-F | real arm | 2 | 5.81 (5.20) | 29.53 | 6.57 |
| ORB-SLAM3, each image relocalised | Rearr-P1 | none | 1 | 1.51 (–) | 2.62 | 1.15 |
| ORB-SLAM3, each image relocalised | Rearr-P1 | 30 % | 4 | 1.73 (0.05) | 3.00 | 1.53 |
| ORB-SLAM3, each image relocalised | Rearr-P1 | 60 % | 4 | 1.81 (0.05) | 3.19 | 1.47 |
| ORB-SLAM3, each image relocalised | Rearr-P2 | none | 1 | 2.25 (–) | 2.56 | 1.10 |
| ORB-SLAM3, each image relocalised | Rearr-P2 | 30 % | 4 | 1.99 (0.18) | 2.72 | 1.30 |
| ORB-SLAM3, each image relocalised | Rearr-P2 | 60 % | 4 | 2.06 (0.15) | 2.80 | 1.47 |
| ORB-SLAM3, each image relocalised | Arm-F | real arm | 1 | 2.02 (–) | 3.20 | 1.54 |
| proposed system | Rearr-P1 | none | 1 | 5.06 (–) | 7.78 | 2.93 |
| proposed system | Rearr-P1 | 30 % | 1 | 5.78 (–) | 8.68 | 3.51 |
| proposed system | Rearr-P1 | 60 % | 1 | 6.04 (–) | 9.85 | 4.06 |
| proposed system | Rearr-P2 | none | 1 | 2.49 (–) | 4.95 | 1.96 |
| proposed system | Rearr-P2 | 30 % | 1 | 2.97 (–) | 5.82 | 2.47 |
| proposed system | Rearr-P2 | 60 % | 1 | 3.45 (–) | 7.16 | 2.95 |
| proposed system | Arm-F | real arm | 1 | 5.59 (–) | 9.74 | 3.25 |

## Table 2: failed sweeps over the 4 occluded settings

Failed: absolute error above the threshold (10 mm is the main threshold, fixed in advance). Lost: under 50 % of the images with a pose before smoothing (counted separately). Silent: failed at 10 mm with at least 95 % of the images reported as tracked. The runs share the sweeps, so the interval resamples sweeps and keeps the runs of a sweep together (10 000 resamples, seed 0).

| System | Threshold | Failed / sweep-runs (95 % CI) | Sweeps failed at least once | Runs with a failure | 30 % | 60 % | No occluder | Lost | Silent |
|---|---|---|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | 5 mm | 8 / 128 (6.2 %) (0.0–15.6 %) | 2 / 32 | 8 / 16 | 4 / 64 | 4 / 64 | 0 / 64 | 0 / 128 | – |
| ORB-SLAM3, localisation only | 10 mm (main) | 6 / 128 (4.7 %) (0.0–12.5 %) | 2 / 32 | 6 / 16 | 4 / 64 | 2 / 64 | 0 / 64 | 0 / 128 | 6 |
| ORB-SLAM3, localisation only | 20 mm | 4 / 128 (3.1 %) (0.0–9.4 %) | 1 / 32 | 4 / 16 | 4 / 64 | 0 / 64 | 0 / 64 | 0 / 128 | – |
| ORB-SLAM3, each image relocalised | 5 mm | 0 / 128 (0.0 %) | 0 / 32 | 0 / 16 | 0 / 64 | 0 / 64 | 0 / 16 | 0 / 128 | – |
| ORB-SLAM3, each image relocalised | 10 mm (main) | 0 / 128 (0.0 %) | 0 / 32 | 0 / 16 | 0 / 64 | 0 / 64 | 0 / 16 | 0 / 128 | 0 |
| ORB-SLAM3, each image relocalised | 20 mm | 0 / 128 (0.0 %) | 0 / 32 | 0 / 16 | 0 / 64 | 0 / 64 | 0 / 16 | 0 / 128 | – |
| proposed system | 5 mm | 13 / 32 (40.6 %) (25.0–56.2 %) | 13 / 32 | 4 / 4 | 6 / 16 | 7 / 16 | 3 / 16 | 0 / 32 | – |
| proposed system | 10 mm (main) | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | 0 |
| proposed system | 20 mm | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | – |

F2-arm (real arm in view, block E), failed at 10 mm:
- ORB-SLAM3, localisation only: 1 / 8 sweep-runs (2 runs)
- ORB-SLAM3, each image relocalised: 0 / 4 sweep-runs (1 runs)
- proposed system: 0 / 4 sweep-runs (1 runs)

## Table 3: every failed sweep (absolute error above 10 mm)

| System | Set | Occluder | Run | Sweep | Absolute | Shape | Share posed | Silent |
|---|---|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | Rearr-P1 | 30 % | 1 | run-512 | 132.06 | 40.07 | 99.8 % | yes |
| ORB-SLAM3, localisation only | Rearr-P1 | 30 % | 2 | run-512 | 127.97 | 41.47 | 99.9 % | yes |
| ORB-SLAM3, localisation only | Rearr-P1 | 30 % | 3 | run-512 | 117.55 | 39.58 | 99.9 % | yes |
| ORB-SLAM3, localisation only | Rearr-P1 | 30 % | 4 | run-512 | 130.71 | 43.75 | 99.9 % | yes |
| ORB-SLAM3, localisation only | Rearr-P1 | 60 % | 1 | run-512 | 12.89 | 26.91 | 99.7 % | yes |
| ORB-SLAM3, localisation only | Rearr-P1 | 60 % | 2 | run-512 | 14.19 | 9.41 | 98.8 % | yes |
| ORB-SLAM3, localisation only | Arm-F | real arm | 2 | run-426 | 29.53 | 25.50 | 99.0 % | yes |

Lost sweeps (under 50 % posed): none

## Largest share of images above 10 mm in a sweep, per ORB-SLAM3 run

The median of a sweep can hide a partial failure; this is the largest share over the sweeps of each run.

| Set | Occluder | Mode | Run | folder | largest share above 10 mm | its sweep |
|---|---|---|---|---|---|---|
| Rearr-P1 | none | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-5XXB-exam-loc-r2` | 0 % | run-509 |
| Rearr-P1 | none | ORB-SLAM3, localisation only | 2 | `runs/paper_final/slam-5XXB-exam-loc-r3` | 0 % | run-509 |
| Rearr-P1 | none | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXB-exam-loc-rep1` | 0 % | run-509 |
| Rearr-P1 | none | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXB-exam-loc-rep2` | 1 % | run-512 |
| Rearr-P1 | none | ORB-SLAM3, each image relocalised | 1 | `runs/paper_final/slam-5XXB-exam-reloc` | 0 % | run-509 |
| Rearr-P1 | 30 % | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-5XXB-exam-occ30-loc` | 92 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, localisation only | 2 | `runs/slam-5XXB-exam-occ30-loc-r2` | 92 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXB-exam-occ30-loc-rep1` | 91 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXB-exam-occ30-loc-rep4` | 92 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, each image relocalised | 1 | `runs/paper_final/slam-5XXB-exam-occ30-reloc` | 3 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, each image relocalised | 2 | `runs/slam-5XXB-exam-occ30-reloc-rep1` | 3 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, each image relocalised | 3 | `runs/slam-5XXB-exam-occ30-reloc-rep2` | 5 % | run-512 |
| Rearr-P1 | 30 % | ORB-SLAM3, each image relocalised | 4 | `runs/slam-5XXB-exam-occ30-reloc-rep3` | 4 % | run-512 |
| Rearr-P1 | 60 % | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-5XXB-exam-occ60-loc` | 58 % | run-512 |
| Rearr-P1 | 60 % | ORB-SLAM3, localisation only | 2 | `runs/slam-5XXB-exam-occ60-loc-rep1` | 55 % | run-512 |
| Rearr-P1 | 60 % | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXB-exam-occ60-loc-rep2` | 41 % | run-512 |
| Rearr-P1 | 60 % | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXB-exam-occ60-loc-rep3` | 42 % | run-512 |
| Rearr-P1 | 60 % | ORB-SLAM3, each image relocalised | 1 | `runs/slam-5XXB-exam-occ60-reloc-r2` | 2 % | run-510 |
| Rearr-P1 | 60 % | ORB-SLAM3, each image relocalised | 2 | `runs/slam-5XXB-exam-occ60-reloc-rep1` | 7 % | run-510 |
| Rearr-P1 | 60 % | ORB-SLAM3, each image relocalised | 3 | `runs/slam-5XXB-exam-occ60-reloc-rep2` | 3 % | run-510 |
| Rearr-P1 | 60 % | ORB-SLAM3, each image relocalised | 4 | `runs/slam-5XXB-exam-occ60-reloc-rep3` | 5 % | run-510 |
| Rearr-P2 | none | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-5XXC-exam-loc-r2` | 0 % | run-519 |
| Rearr-P2 | none | ORB-SLAM3, localisation only | 2 | `runs/paper_final/slam-5XXC-exam-loc-r3` | 0 % | run-519 |
| Rearr-P2 | none | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXC-exam-loc-rep1` | 0 % | run-519 |
| Rearr-P2 | none | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXC-exam-loc-rep2` | 0 % | run-519 |
| Rearr-P2 | none | ORB-SLAM3, each image relocalised | 1 | `runs/paper_final/slam-5XXC-exam-reloc` | 0 % | run-519 |
| Rearr-P2 | 30 % | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-5XXC-exam-occ30-loc` | 1 % | run-520 |
| Rearr-P2 | 30 % | ORB-SLAM3, localisation only | 2 | `runs/slam-5XXC-exam-occ30-loc-rep2` | 2 % | run-520 |
| Rearr-P2 | 30 % | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXC-exam-occ30-loc-rep3` | 1 % | run-520 |
| Rearr-P2 | 30 % | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXC-exam-occ30-loc-rep4` | 2 % | run-520 |
| Rearr-P2 | 30 % | ORB-SLAM3, each image relocalised | 1 | `runs/paper_final/slam-5XXC-exam-occ30-reloc` | 0 % | run-519 |
| Rearr-P2 | 30 % | ORB-SLAM3, each image relocalised | 2 | `runs/slam-5XXC-exam-occ30-reloc-rep1` | 0 % | run-519 |
| Rearr-P2 | 30 % | ORB-SLAM3, each image relocalised | 3 | `runs/slam-5XXC-exam-occ30-reloc-rep2` | 0 % | run-519 |
| Rearr-P2 | 30 % | ORB-SLAM3, each image relocalised | 4 | `runs/slam-5XXC-exam-occ30-reloc-rep3` | 0 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, localisation only | 1 | `runs/slam-5XXC-exam-occ60-loc-r4` | 18 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, localisation only | 2 | `runs/slam-5XXC-exam-occ60-loc-rep2` | 18 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, localisation only | 3 | `runs/slam-5XXC-exam-occ60-loc-rep3` | 11 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, localisation only | 4 | `runs/slam-5XXC-exam-occ60-loc-rep4` | 42 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, each image relocalised | 1 | `runs/slam-5XXC-exam-occ60-reloc-r2` | 0 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, each image relocalised | 2 | `runs/slam-5XXC-exam-occ60-reloc-rep1` | 4 % | run-519 |
| Rearr-P2 | 60 % | ORB-SLAM3, each image relocalised | 3 | `runs/slam-5XXC-exam-occ60-reloc-rep2` | 2 % | run-517 |
| Rearr-P2 | 60 % | ORB-SLAM3, each image relocalised | 4 | `runs/slam-5XXC-exam-occ60-reloc-rep3` | 4 % | run-517 |
| Arm-F | real arm | ORB-SLAM3, localisation only | 1 | `runs/paper_final/slam-4XXE-loc-r2` | 27 % | run-426 |
| Arm-F | real arm | ORB-SLAM3, localisation only | 2 | `runs/paper_final/slam-4XXE-loc-r3` | 51 % | run-426 |
| Arm-F | real arm | ORB-SLAM3, each image relocalised | 1 | `runs/paper_final/slam-4XXE-reloc` | 0 % | run-428 |

## Incomplete runs and their replacements

- `runs/slam-5XXB-exam-occ30-loc-rep2`: INTERRUPTED, ? / ? frames, exit ?. Replaced by the next run number of the same setting.
- `runs/slam-5XXB-exam-occ30-loc-rep3`: INTERRUPTED, ? / ? frames, exit ?. Replaced by the next run number of the same setting.
- `runs/slam-5XXC-exam-occ30-loc-rep1`: INTERRUPTED, ? / ? frames, exit ?. Replaced by the next run number of the same setting.
- `runs/slam-5XXC-exam-occ60-loc-rep1`: INTERRUPTED, ? / ? frames, exit ?. Replaced by the next run number of the same setting.

Complete, scored ORB-SLAM3 runs counted: 45 (earlier runs of the current build included: --count-existing): `runs/paper_final/slam-4XXE-loc-r2`, `runs/paper_final/slam-4XXE-loc-r3`, `runs/paper_final/slam-4XXE-reloc`, `runs/paper_final/slam-5XXB-exam-loc-r2`, `runs/paper_final/slam-5XXB-exam-loc-r3`, `runs/paper_final/slam-5XXB-exam-occ30-loc`, `runs/paper_final/slam-5XXB-exam-occ30-reloc`, `runs/paper_final/slam-5XXB-exam-occ60-loc`, `runs/paper_final/slam-5XXB-exam-reloc`, `runs/paper_final/slam-5XXC-exam-loc-r2`, `runs/paper_final/slam-5XXC-exam-loc-r3`, `runs/paper_final/slam-5XXC-exam-occ30-loc`, `runs/paper_final/slam-5XXC-exam-occ30-reloc`, `runs/paper_final/slam-5XXC-exam-reloc`, `runs/slam-5XXB-exam-loc-rep1`, `runs/slam-5XXB-exam-loc-rep2`, `runs/slam-5XXB-exam-occ30-loc-r2`, `runs/slam-5XXB-exam-occ30-loc-rep1`, `runs/slam-5XXB-exam-occ30-loc-rep4`, `runs/slam-5XXB-exam-occ30-reloc-rep1`, `runs/slam-5XXB-exam-occ30-reloc-rep2`, `runs/slam-5XXB-exam-occ30-reloc-rep3`, `runs/slam-5XXB-exam-occ60-loc-rep1`, `runs/slam-5XXB-exam-occ60-loc-rep2`, `runs/slam-5XXB-exam-occ60-loc-rep3`, `runs/slam-5XXB-exam-occ60-reloc-r2`, `runs/slam-5XXB-exam-occ60-reloc-rep1`, `runs/slam-5XXB-exam-occ60-reloc-rep2`, `runs/slam-5XXB-exam-occ60-reloc-rep3`, `runs/slam-5XXC-exam-loc-rep1`, `runs/slam-5XXC-exam-loc-rep2`, `runs/slam-5XXC-exam-occ30-loc-rep2`, `runs/slam-5XXC-exam-occ30-loc-rep3`, `runs/slam-5XXC-exam-occ30-loc-rep4`, `runs/slam-5XXC-exam-occ30-reloc-rep1`, `runs/slam-5XXC-exam-occ30-reloc-rep2`, `runs/slam-5XXC-exam-occ30-reloc-rep3`, `runs/slam-5XXC-exam-occ60-loc-r4`, `runs/slam-5XXC-exam-occ60-loc-rep2`, `runs/slam-5XXC-exam-occ60-loc-rep3`, `runs/slam-5XXC-exam-occ60-loc-rep4`, `runs/slam-5XXC-exam-occ60-reloc-r2`, `runs/slam-5XXC-exam-occ60-reloc-rep1`, `runs/slam-5XXC-exam-occ60-reloc-rep2`, `runs/slam-5XXC-exam-occ60-reloc-rep3`.
The proposed system has one run per setting: `scr_anchor.py track` has no seed option and samples RANSAC with a fixed seed per image row, so a repeat gives the same result (orb_slam3_repeats.md, section 3: question to the user).

