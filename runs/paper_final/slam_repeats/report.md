# ORB-SLAM3 repeats under occlusion: failure rate (tools/paper/slam_failure_rate.py)

CHECK FAILED: none

## Reproduction check (section 1)

The paper's single runs, re-scored here: mean (worst sweep) of the absolute error, mm, 2 s smoothing.

| Set | Occluder | Loc. only | Full SLAM, online | Each image relocalised | Proposed |
|---|---|---|---|---|---|
| P-rearr1 | none | 1.70 (2.76)<br>`runs/paper_final/slam-5XXB-exam-loc` | 1.79 (3.00)<br>`runs/paper_final/slam-5XXB-exam-online` | 1.62 (2.69)<br>`runs/paper_final/slam-5XXB-exam-reloc` | 4.41 (6.34)<br>`runs/track-v2map-5XXB-exam` |
| P-rearr1 | 30 % | 17.88 (131.92)<br>`runs/paper_final/slam-5XXB-exam-occ30-loc` | 1.76 (2.87)<br>`runs/paper_final/slam-5XXB-exam-occ30-online` | 1.78 (2.87)<br>`runs/paper_final/slam-5XXB-exam-occ30-reloc` | 5.15 (7.46)<br>`runs/track-v2map-5XXB-exam-occ30` |
| P-rearr1 | 60 % | 3.34 (13.02)<br>`runs/paper_final/slam-5XXB-exam-occ60-loc` | 6.89 (38.65)<br>`runs/paper_final/slam-5XXB-exam-occ60-online` | 1.83 (2.92)<br>`runs/slam-5XXB-exam-occ60-reloc-r2` | 5.25 (8.38)<br>`runs/track-v2map-5XXB-exam-occ60` |
| P-rearr2 | none | 2.04 (2.22)<br>`runs/paper_final/slam-5XXC-exam-loc` | 1.66 (2.02)<br>`runs/paper_final/slam-5XXC-exam-online` | 2.27 (2.66)<br>`runs/paper_final/slam-5XXC-exam-reloc` | 3.09 (5.00)<br>`runs/track-v2map-5XXC-exam` |
| P-rearr2 | 30 % | 2.46 (2.90)<br>`runs/paper_final/slam-5XXC-exam-occ30-loc` | 2.11 (2.57)<br>`runs/paper_final/slam-5XXC-exam-occ30-online` | 2.00 (2.24)<br>`runs/paper_final/slam-5XXC-exam-occ30-reloc` | 3.53 (6.03)<br>`runs/track-v2map-5XXC-exam-occ30` |
| P-rearr2 | 60 % | 2.40 (2.74)<br>`runs/slam-5XXC-exam-occ60-loc-r4` | 2.66 (3.29)<br>`runs/paper_final/slam-5XXC-exam-occ60-online` | 1.81 (2.20)<br>`runs/slam-5XXC-exam-occ60-reloc-r2` | 3.86 (6.58)<br>`runs/track-v2map-5XXC-exam-occ60` |

Full SLAM is scored with the online poses (`online.txt`), not the trajectory refined at shutdown. The three settings whose original run stopped early use their complete replacement.

## Table 1: absolute and shape error per setting

Absolute error: mean over the runs of the run means (mm), SD between the run means, worst sweep over all runs. Shape error: mean over the runs of the run means. n = complete runs.

| System | Set | Occluder | n | Absolute, mean (SD) | Worst sweep | Shape |
|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | P-rearr1 | none | 2 | 1.66 (0.00) | 2.84 | 1.19 |
| ORB-SLAM3, localisation only | P-rearr1 | 30 % | 3 | 17.11 (0.94) | 131.92 | 6.21 |
| ORB-SLAM3, localisation only | P-rearr1 | 60 % | 2 | 3.46 (0.17) | 14.32 | 7.33 |
| ORB-SLAM3, localisation only | P-rearr2 | none | 2 | 1.97 (0.22) | 2.49 | 1.09 |
| ORB-SLAM3, localisation only | P-rearr2 | 30 % | 1 | 2.46 (–) | 2.90 | 1.35 |
| ORB-SLAM3, localisation only | P-rearr2 | 60 % | 1 | 2.40 (–) | 2.74 | 2.21 |
| ORB-SLAM3, localisation only | F2-arm | real arm | 2 | 7.54 (3.70) | 25.40 | 6.54 |
| ORB-SLAM3, full SLAM (online poses) | P-rearr1 | 30 % | 1 | 1.76 (–) | 2.87 | 1.45 |
| ORB-SLAM3, full SLAM (online poses) | P-rearr1 | 60 % | 1 | 6.89 (–) | 38.65 | 7.41 |
| ORB-SLAM3, full SLAM (online poses) | P-rearr2 | 30 % | 1 | 2.11 (–) | 2.57 | 1.15 |
| ORB-SLAM3, full SLAM (online poses) | P-rearr2 | 60 % | 1 | 2.66 (–) | 3.29 | 1.82 |
| ORB-SLAM3, each image relocalised | P-rearr1 | none | 1 | 1.62 (–) | 2.69 | 1.20 |
| ORB-SLAM3, each image relocalised | P-rearr1 | 30 % | 1 | 1.78 (–) | 2.87 | 1.59 |
| ORB-SLAM3, each image relocalised | P-rearr1 | 60 % | 1 | 1.83 (–) | 2.92 | 1.50 |
| ORB-SLAM3, each image relocalised | P-rearr2 | none | 1 | 2.27 (–) | 2.66 | 1.04 |
| ORB-SLAM3, each image relocalised | P-rearr2 | 30 % | 1 | 2.00 (–) | 2.24 | 1.30 |
| ORB-SLAM3, each image relocalised | P-rearr2 | 60 % | 1 | 1.81 (–) | 2.20 | 1.35 |
| ORB-SLAM3, each image relocalised | F2-arm | real arm | 1 | 5.03 (–) | 6.86 | 1.53 |
| proposed system | P-rearr1 | none | 1 | 4.41 (–) | 6.34 | 2.81 |
| proposed system | P-rearr1 | 30 % | 1 | 5.15 (–) | 7.46 | 3.38 |
| proposed system | P-rearr1 | 60 % | 1 | 5.25 (–) | 8.38 | 3.88 |
| proposed system | P-rearr2 | none | 1 | 3.09 (–) | 5.00 | 1.76 |
| proposed system | P-rearr2 | 30 % | 1 | 3.53 (–) | 6.03 | 2.27 |
| proposed system | P-rearr2 | 60 % | 1 | 3.86 (–) | 6.58 | 2.80 |
| proposed system | F2-arm | real arm | 1 | 7.07 (–) | 11.69 | 2.98 |

## Table 2: failed sweeps over the 4 occluded settings

Failed: absolute error above the threshold (10 mm is the main threshold, fixed in advance). Lost: under 50 % of the images with a pose before smoothing (counted separately). Silent: failed at 10 mm with at least 95 % of the images reported as tracked. The runs share the sweeps, so the interval resamples sweeps and keeps the runs of a sweep together (10 000 resamples, seed 0).

| System | Threshold | Failed / sweep-runs (95 % CI) | Sweeps failed at least once | Runs with a failure | 30 % | 60 % | No occluder | Lost | Silent |
|---|---|---|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | 5 mm | 5 / 56 (8.9 %) (runs differ between settings: no interval) | 2 / 32 | 5 / 7 | 3 / 32 | 2 / 24 | 0 / 32 | 0 / 56 | – |
| ORB-SLAM3, localisation only | 10 mm (main) | 5 / 56 (8.9 %) (runs differ between settings: no interval) | 2 / 32 | 5 / 7 | 3 / 32 | 2 / 24 | 0 / 32 | 0 / 56 | 5 |
| ORB-SLAM3, localisation only | 20 mm | 3 / 56 (5.4 %) (runs differ between settings: no interval) | 1 / 32 | 3 / 7 | 3 / 32 | 0 / 24 | 0 / 32 | 0 / 56 | – |
| ORB-SLAM3, full SLAM (online poses) | 5 mm | 2 / 32 (6.2 %) (0.0–15.6 %) | 2 / 32 | 1 / 4 | 0 / 16 | 2 / 16 | – | 0 / 32 | – |
| ORB-SLAM3, full SLAM (online poses) | 10 mm (main) | 1 / 32 (3.1 %) (0.0–9.4 %) | 1 / 32 | 1 / 4 | 0 / 16 | 1 / 16 | – | 0 / 32 | 1 |
| ORB-SLAM3, full SLAM (online poses) | 20 mm | 1 / 32 (3.1 %) (0.0–9.4 %) | 1 / 32 | 1 / 4 | 0 / 16 | 1 / 16 | – | 0 / 32 | – |
| ORB-SLAM3, each image relocalised | 5 mm | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | – |
| ORB-SLAM3, each image relocalised | 10 mm (main) | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | 0 |
| ORB-SLAM3, each image relocalised | 20 mm | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | – |
| proposed system | 5 mm | 11 / 32 (34.4 %) (18.8–50.0 %) | 11 / 32 | 4 / 4 | 5 / 16 | 6 / 16 | 2 / 16 | 0 / 32 | – |
| proposed system | 10 mm (main) | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | 0 |
| proposed system | 20 mm | 0 / 32 (0.0 %) | 0 / 32 | 0 / 4 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 32 | – |

F2-arm (real arm in view, block E), failed at 10 mm:
- ORB-SLAM3, localisation only: 1 / 8 sweep-runs (2 runs)
- ORB-SLAM3, each image relocalised: 0 / 4 sweep-runs (1 runs)
- proposed system: 1 / 4 sweep-runs (1 runs)

## Table 3: every failed sweep (absolute error above 10 mm)

| System | Set | Occluder | Run | Sweep | Absolute | Shape | Share posed | Silent |
|---|---|---|---|---|---|---|---|---|
| ORB-SLAM3, localisation only | P-rearr1 | 30 % | 1 | run-512 | 131.92 | 40.46 | 99.8 % | yes |
| ORB-SLAM3, localisation only | P-rearr1 | 30 % | 2 | run-512 | 127.73 | 41.76 | 99.9 % | yes |
| ORB-SLAM3, localisation only | P-rearr1 | 30 % | 3 | run-512 | 117.38 | 39.63 | 99.9 % | yes |
| ORB-SLAM3, localisation only | P-rearr1 | 60 % | 1 | run-512 | 13.02 | 26.98 | 99.7 % | yes |
| ORB-SLAM3, localisation only | P-rearr1 | 60 % | 2 | run-512 | 14.32 | 9.53 | 98.8 % | yes |
| ORB-SLAM3, full SLAM (online poses) | P-rearr1 | 60 % | 1 | run-515 | 38.65 | 20.87 | 100.0 % | yes |
| ORB-SLAM3, localisation only | F2-arm | real arm | 2 | run-426 | 25.40 | 25.33 | 99.0 % | yes |
| proposed system | F2-arm | real arm | 1 | run-427 | 11.69 | 3.01 | 80.0 % | no |

Lost sweeps (under 50 % posed): none

## Incomplete runs and their replacements

- `runs/slam-5XXC-exam-occ30-loc-rep1`: STOPPED BEFORE THE END (no .done; stopped by the user or still running), 1964 / 16880 frames, exit ?. Replaced by the next run number of the same setting.

Complete, scored ORB-SLAM3 runs counted: 24 (earlier runs of the current build included: --count-existing): `runs/paper_final/slam-4XXE-loc-r2`, `runs/paper_final/slam-4XXE-loc-r3`, `runs/paper_final/slam-4XXE-reloc`, `runs/paper_final/slam-5XXB-exam-loc-r2`, `runs/paper_final/slam-5XXB-exam-loc-r3`, `runs/paper_final/slam-5XXB-exam-occ30-loc`, `runs/paper_final/slam-5XXB-exam-occ30-online`, `runs/paper_final/slam-5XXB-exam-occ30-reloc`, `runs/paper_final/slam-5XXB-exam-occ60-loc`, `runs/paper_final/slam-5XXB-exam-occ60-online`, `runs/paper_final/slam-5XXB-exam-reloc`, `runs/paper_final/slam-5XXC-exam-loc-r2`, `runs/paper_final/slam-5XXC-exam-loc-r3`, `runs/paper_final/slam-5XXC-exam-occ30-loc`, `runs/paper_final/slam-5XXC-exam-occ30-online`, `runs/paper_final/slam-5XXC-exam-occ30-reloc`, `runs/paper_final/slam-5XXC-exam-occ60-online`, `runs/paper_final/slam-5XXC-exam-reloc`, `runs/slam-5XXB-exam-occ30-loc-r2`, `runs/slam-5XXB-exam-occ30-loc-rep1`, `runs/slam-5XXB-exam-occ60-loc-rep1`, `runs/slam-5XXB-exam-occ60-reloc-r2`, `runs/slam-5XXC-exam-occ60-loc-r4`, `runs/slam-5XXC-exam-occ60-reloc-r2`.
The proposed system has one run per setting: `scr_anchor.py track` has no seed option and samples RANSAC with a fixed seed per image row, so a repeat gives the same result (orb_slam3_repeats.md, section 3: question to the user).

