# Two decimals for every error in the paper

Written by `tools/paper/two_decimals.py`. 'printed now' = `main.tex` / `supp.tex` on 3 Dec. 2026. ok = the printed value is the new one rounded; DIFF = it is not (do not round back: tell the writing session); external / no source = keep as printed. Unrounded values in the `.json`.

Totals: DIFF 8, external 4, no source 1, ok 63

| id | where | quantity | printed now | new value | unrounded | source | n | status | note |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Table II, III, S2; l. 496 | Map err., P-ref exam-view | 2.7 | 2.65 | 2.6531 | `runs/map-5XXA-exam/map.json` | 1 | ok |  |
| A2 | Table II, III | Map err., P-rearr1 exam-view | 2.4 | 2.41 | 2.4096 | `runs/map-5XXB-exam/map.json` | 1 | ok |  |
| A3 | Table II, III | Map err., P-rearr2 exam-view (also P-people) | 2.2 | 2.17 | 2.1698 | `runs/map-5XXC-exam/map.json` | 1 | ok |  |
| A4 | Table II, III; l. 498 | Map err., P-empty exam-view | 4.3 | 4.32 | 4.3163 | `runs/map-5XXE-exam/map.json` | 1 | ok |  |
| A5 | Table II, S2; l. 463 | Map err., F1-test (camera centre) | 2.0 | 1.96 | 1.9630 | `runs/repro/map-3XX/map.json` | 1 | ok |  |
| A6 | Table III, S2 | Map err., P-ref generic | 6.5 | 6.46 | 6.4608 | `runs/map-5XXA-generic/map.json` | 1 | ok |  |
| A7 | Table III; l. 496 | Map err., P-ref both scans | 3.4 | 3.45 | 3.4459 | `runs/map-5XXA-both/map.json` | 1 | ok |  |
| A8 | Table III | Map err., P-rearr1 generic | 2.2 | 2.17 | 2.1658 | `runs/map-5XXB-generic/map.json` | 1 | ok |  |
| A9 | Table III | Map err., P-rearr2 generic (also P-people: same map, A10) | 5.2 | 5.16 | 5.1576 | `runs/map-5XXC-generic/map.json` | 1 | ok |  |
| A11 | Table III; l. 498 | Map err., P-empty generic | 10.9 | 10.90 | 10.9035 | `runs/map-5XXE-generic/map.json` | 1 | ok |  |
| A12 | l. 463 | F1-test map: scene points 1 m in front | 2.6 | 2.64 | 2.6370 | `runs/repro/map-3XX/map.json` | 1 | ok |  |
| A13 | l. 463 | F1-test map: relative motion over 1 s | 1.5 | 1.48 | 1.4779 | `runs/repro/map-3XX/map.json` | 1 | ok |  |
| A14a | Table IV, S2 | Map err., F2-new | 4.8 | 4.82 | 4.8206 | `runs/map-4XXA/map.json` | 1 | ok |  |
| A14b | Table IV, S2 | Map err., F2-small | 3.0 | 2.99 | 2.9931 | `runs/map-4XXB/map.json` | 1 | ok |  |
| A14c | Table IV, S2 | Map err., F2-large (also F2-subj2, F2-arm) | 3.4 | 3.36 | 3.3595 | `runs/map-4XXC/map.json` | 1 | ok |  |
| A14d | Table IV, S2 (supp l. 125) | Map err., F2 mean of 5 sets (D, E use C's map) | 3.6 | 3.58 | 3.5784 | `runs/map-4XX{A,B,C}/map.json` | 5 | ok |  |
| A16 | l. 518; supp l. 137 | Map err., P-ref scanned after the sweeps | 2.0 | 1.95 | 1.9544 | `runs/map-5XXA-after/map.json` | 1 | ok |  |
| A15 | l. 602 | Joint refinement (ACE0-style), F1-test map camera | 8.4 to 8.9 | – | – | `summary.md Table E` | – | no source | run removed (earlier code, 2 Nov.); keep one decimal or drop the sentence |
| R1 | abstract l. 63; l. 446 | Furnished-room range, abs (P-ref, P-rearr2, P-people, F1-test) | 2.2--3.1 | 2.19--3.09 | 2.1886; 3.0858 | `track-v2map-5XX{A,C,D}-exam, repro/track-v2map-3XX` | 4 | ok |  |
| R2 | abstract l. 63 | Furnished-room range, shape (same sets) | 1.7--1.9 | 1.70--1.90 | 1.6981; 1.8995 | `same, poses/*_scr-track.json` | 4 | ok |  |
| B1 | l. 498; supp l. 131 | Anchors, same session, covered (F1-val, F1-test, F2-new, F2-small) | 1.8--4.5 | 1.81--4.52 | 1.8123; 4.5230 | `runs/{bigclean-2XX,v2-3XX,v2-4XXA,v2-4XXB}/eval_*_kabsch` | 4 | ok |  |
| B2 | l. 498; supp l. 131 | Anchors, same session, not covered | 2.7--6.0 | 2.66--5.98 | 2.6626; 5.9785 | `same` | 4 | ok |  |
| B3 | l. 498, 605; supp l. 131 | Anchors, pooled over 10 evaluations: covered; not covered | 2.8; 6.6 | 2.76; 6.62 | 2.7552; 6.6216 | `the 10 eval files of runs/paper_final/coverage_error.md` | 1711 | ok |  |
| B4a | l. 585; supp l. 161 | SCR anchors (v2, Kabsch): F1-test; F2 mean of 5 sets | 1.8; 6.0 | 1.84; 6.02 | 1.8399; 6.0201 | `runs/v2-3XX, v2-4XX{A,B,C}/eval_*_kabsch` | 140 | ok |  |
| B4b | l. 585; supp l. 161 | Pose-regression anchors: F1-test; F2 mean | 15.3; 49.0 | – | – | `rgbd-us (RPR anchor network)` | – | external | no per-frame file in this repository; keep one decimal |
| B5 | l. 585; supp l. 161 | Classical anchors: F1-test; F2 mean of 5 sets | 2.6; 5.3 | 2.64; 5.34 | 2.6432; 5.3438 | `runs/sys-classical-r-*/anchor_eval_*.json (anchors)` | 130 | ok | mean of sweep medians of the classical system's anchors (summary 4.2 values: 2.6; 5.3, 3.2, 5.9, 7.1, 5.2) |
| B6a | l. 465, 620 | F1-val, 120 epochs: PnP; Kabsch | 5.1; 3.4 | 5.10; 3.40 | 5.1010; 3.4016 | `runs/s1-e120-2XX/eval_*` | 77 | ok | design study, old code (D3: supplement) |
| B6b | l. 465 | F2 (v1): PnP; Kabsch, mean of 5 sets | 11.1; 6.4 | 11.05; 6.43 | 11.0538; 6.4339 | `runs/v1-4XX{A,B,C}/eval_*` | 5 | ok | design study, old code |
| B6c | l. 465 | F1-val, first recipe (15 epochs), PnP | 15.8 | 15.82 | 15.8200 | `runs/s1-base-2XX/eval_*` | 77 | ok | design study, old code |
| B7 | l. 467 | Tcorr per F1-test scan: difference of translation norms; of angles (deg); scene points scan 1; scan 2 | 1.8; 0.05; 2.9; 2.9 | 1.88; 0.04; 2.93; 2.86 | 1.8761; 0.0432; 2.9257; 2.8563 | `runs/repro/map-3XX/map.json checks.calib_per_scan` | 2 | **DIFF** | computed: difference of the translation norms and of the angles; the printed 1.8 may be the norm of the translation difference (per-scan transforms not stored): confirm the definition |
| B8 | supp l. 131 | F2-new anchors, sweeps 405-408: room scans; + earlier sweeps (tracker labels) | 5.6; 2.0 | 5.99; 1.96 | 5.9910; 1.9609 | `runs/v1-4XXA, v1-4XXA-plus4` | 155 | **DIFF** | median over frames (summary 4.3). The 2.0 reproduces; no file found that gives the 5.6 (v1-4XXA on these sweeps: median 5.99, mean of sweep medians 5.29) |
| B9 | supp l. 131 | Classical anchors, same: room scans; + earlier sweeps | 5.9; 3.7 | 5.89; 3.69 | 5.8936; 3.6894 | `runs/sys-classical-r-4XXA, sys-classical-4XXA-plus4` | 148 | ok | source inferred |
| B10 | supp l. 131 | F2-subj2 anchors, sweeps 421, 423, 424: C's scans; + earlier sweeps | 8.6; 3.3 | 8.64; 3.33 | 8.6373; 3.3289 | `runs/v1-4XXC, v1-4XXD-plus3` | 117 | ok | median over frames (summary 4.3) |
| B11 | supp l. 131 | F2-new, self-labelled added views: before; after | 5.3; 5.0 | 5.29; 5.00 | 5.2853; 5.0020 | `runs/v1-4XXA (room scans), v1-4XXA-plus2-est (+ 2 sweeps, own poses)` | 155 | ok | mean of sweep medians; same definition gives F2-subj2 8.96 -> 7.85 (summary 9.0 -> 7.9) |
| C1 | Table V; S4 | Odometry only, F2 mean (5 sets) | 12.2 | 12.19 | 12.1876 | `runs/shape-final.json (classical-vo)` | 5 | ok |  |
| C1A | Table S4 | Odometry only, 4XXA | 15.1 | 15.09 | 15.0931 | `runs/shape-final.json` | 8 | ok |  |
| C1B | Table S4 | Odometry only, 4XXB | 11.3 | 11.28 | 11.2795 | `runs/shape-final.json` | 4 | ok |  |
| C1C | Table S4 | Odometry only, 4XXC | 8.9 | 8.89 | 8.8942 | `runs/shape-final.json` | 4 | ok |  |
| C1D | Table S4 | Odometry only, 4XXD | 12.7 | 12.74 | 12.7402 | `runs/shape-final.json` | 6 | ok |  |
| C1E | Table S4 | Odometry only, 4XXE | 12.9 | 12.93 | 12.9311 | `runs/shape-final.json` | 4 | ok |  |
| C1v | supp l. 161 | Odometry only, F1-val; strict protocol | 37.0; 9.8 | 36.98; 9.77 | 36.9802; 9.7666 | `runs/shape-final.json` | 2 | ok |  |
| C1t | Table S4 | Odometry only, F1-test | 9.4 | 9.43 | 9.4264 | `runs/shape-final.json` | 5 | ok | Table V already prints 9.43 |
| C2 | Table V; S4 | Pose regression (anchors + odometry): F1-test; F2 per set and mean | 8.5; 43.6; 30.0; 41.3; 57.8; 48.3; 44.2 | – | – | `rgbd-us/note_RPR.md` | – | external | medians from removed exports (note_RPR.md: 'the export was removed'); keep one decimal |
| C3 | Table V; S4; l. 585 | Hybrid (SCR anchors + odometry, pose graph), F1-test | 2.6 | 2.57 | 2.5729 | `runs/sys-v2r-3XX` | 5 | ok |  |
| C3A | Table S4 | Hybrid, 4XXA | 5.0 | 4.99 | 4.9866 | `runs/sys-v2r-4XXA` | 8 | ok |  |
| C3B | Table S4 | Hybrid, 4XXB | 5.7 | 5.75 | 5.7494 | `runs/sys-v2r-4XXB` | 4 | ok |  |
| C3C | Table S4 | Hybrid, 4XXC | 5.9 | 5.94 | 5.9420 | `runs/sys-v2r-4XXC` | 4 | ok |  |
| C3D | Table S4 | Hybrid, 4XXD | 9.6 | 9.63 | 9.6323 | `runs/sys-v2r-4XXD` | 6 | ok |  |
| C3E | Table S4 | Hybrid, 4XXE | 6.5 | 6.55 | 6.5481 | `runs/sys-v2r-4XXE` | 4 | ok |  |
| C3m | Table V; S4 | Hybrid, F2 mean | 6.54 | 6.57 | 6.5717 | `runs/sys-v2r-4XX*` | 5 | **DIFF** | mean of the 5 set means (6.56 over the 26 sweeps); the printed 6.54 is not reproduced by the current files |
| C4 | l. 585, 587; supp l. 161, 163 | F1-val: hybrid; classical | 4.2; 4.2 | 4.24; 4.15 | 4.2397; 4.1529 | `runs/sys-v2r-2XX (no scrframes), sys-classical-final-2XX` | 2 | ok | Table V has no F1-val column any more: decide whether the text keeps F1-val |
| C5 | l. 450, 587; supp l. 91, 163 | Classical system, strict protocol | 3.0 | 2.98 | 2.9781 | `runs/sys-classical-3XX-room301` | 3 | ok |  |
| C5t | Table S4; supp l. 163 | Classical system, F1-test | 3.1 | 3.12 | 3.1195 | `runs/sys-classical-r-3XX` | 5 | ok | Table V already prints 3.11 |
| C5A | Table S4, S5 | Classical system, 4XXA | 4.2 | 4.24 | 4.2413 | `runs/sys-classical-r-4XXA` | 8 | ok |  |
| C5B | Table S4, S5 | Classical system, 4XXB | 3.4 | 3.41 | 3.4100 | `runs/sys-classical-r-4XXB` | 4 | ok |  |
| C5C | Table S4, S5 | Classical system, 4XXC | 4.9 | 4.90 | 4.8994 | `runs/sys-classical-r-4XXC` | 4 | ok |  |
| C5D | Table S4, S5 | Classical system, 4XXD | 6.3 | 6.32 | 6.3186 | `runs/sys-classical-r-4XXD` | 6 | ok |  |
| C5E | Table S4, S5 | Classical system, 4XXE | 5.0 | 4.95 | 4.9529 | `runs/sys-classical-r-4XXE` | 4 | ok |  |
| C7B | Table S5 | Classical system, pooled scans, 4XXB | 5.5 | 5.46 | 5.4573 | `runs/sys-classical-pool-4XXB` | 4 | ok |  |
| C7C | Table S5 | Classical system, pooled scans, 4XXC | 21.1 | 21.07 | 21.0657 | `runs/sys-classical-pool-4XXC` | 4 | ok |  |
| C7D | Table S5 | Classical system, pooled scans, 4XXD | 18.9 | 18.87 | 18.8716 | `runs/sys-classical-pool-4XXD` | 6 | ok |  |
| C7E | Table S5 | Classical system, pooled scans, 4XXE | 10.2 | 10.18 | 10.1775 | `runs/sys-classical-pool-4XXE` | 4 | ok |  |
| C6a | l. 589; supp l. 225 | Li et al. reproduced on its own data (mean accumulated error) | 21.4 | 21.36 | 21.3614 | `runs/li-repro-M2/li_repro_eval.json` | 45 | ok |  |
| C6b | l. 589; supp l. 225 | Li et al. published | 22.8 | – | – | `Li et al. 2024` | – | external | published value; no second decimal exists |
| D1 | l. 518; Table S3 | P-rearr1's map on P-rearr2 (8 sweeps) | 40.7 | 40.70 | 40.6983 | `runs/track-v2map-5XXC-oldB` | 8 | ok |  |
| D1b | l. 518; Table S3 | P-ref's map on P-rearr2 (2 of 8 sweeps posed) | 58.7 | 58.72 | 58.7197 | `runs/track-v2map-5XXC-oldA` | 2 | ok | rewrite as '2 of 8 sweeps posed' (paper_runs.md 5.9) |
| D2 | l. 518; Table S3 | P-rearr2's map on P-empty: mean; 90th percentile (mean of per-sweep p90) | 13.6; 46.4 | 13.61; 46.42 | 13.6110; 46.4162 | `runs/track-v2map-5XXE-oldC` | 4 | ok |  |
| D3 | Fig. 6 caption (l. 523) | Figure sweep run-517: own map; P-rearr1's map | 3.6; 34.9 | 3.58; 34.96 | 3.5823; 34.9608 | `runs/track-v2map-5XXC-exam, -oldB` | 1 | **DIFF** | 34.96 at 2 s (35.48 at 1 s): 34.9 was truncated |
| D4 | l. 531, 615; supp l. 241 | F2-arm sweep run-426, ORB-SLAM3 localisation only: run 1; run 2; run 3 | 81.5; 4.65; 28.2 | 81.59; 4.60; 25.40 | 81.5877; 4.5977; 25.3962 | `runs/paper_final/slam-4XXE-loc{,-r2,-r3}/slam_eval.json (2 s)` | 3 | **DIFF** | the printed values are the original 1 s runs (runs/slam-4XXE-loc*: 81.54, 4.65, 28.24); at 2 s as everywhere else: see new value |
| D5 | supp l. 241 | F2-arm set mean, ORB-SLAM3 localisation only: run 1; run 2; run 3 | 24.0; 5.0; 10.9 | 24.00; 4.92; 10.15 | 23.9967; 4.9204; 10.1522 | `same` | 4 | **DIFF** | printed = 1 s originals (24.03, 5.00, 10.87) |
| D6 | supp l. 241 | F2-arm, ORB-SLAM3 each frame relocalised: set mean (the text calls it the sweep) | 5.03 | 5.03 | 5.0337 | `runs/paper_final/slam-4XXE-reloc/slam_eval.json` | 4 | ok | 5.03 is the set mean; the arm sweep run-426 itself gave 4.36 at 2 s (4.32 at 1 s): fix the wording |
| D7 | l. 531, 610 | F2-arm sweep run-426, proposed system | 6.9 | 6.97 | 6.9724 | `runs/track-v2map-4XXE` | 1 | **DIFF** | 6.97 at 2 s (6.92-6.97 at every window): 6.9 was truncated, not rounded |
| E1 | l. 322 | Camera calibration, error at the ChArUco board corners | 3.5 | – | – | `calibration session (rgbd-us)` | – | external | calibration result, not in runs/; keep, or add the second decimal from the calibration log |
| S3a | Table S3; supp l. 150 | P-ref's map on P-rearr2: the two posed sweeps (run-523; run-524) | 32.5; 85.0 | 32.46; 84.98 | 32.4571; 84.9822 | `runs/track-v2map-5XXC-oldA` | 1 | ok | the 58.7 (row D1b) is the mean of these two; 6 sweeps have no pose |
| S5a | Table S5 (supp l. 194) | Classical system, own scans, mean of F2-small to F2-arm | 4.90 | 4.90 | 4.8952 | `runs/sys-classical-r-4XX{B,C,D,E}` | 4 | ok |  |
| S5b | Table S5 (supp l. 195); supp l. 163 | Classical system, pooled scans, mean of F2-small to F2-arm | 13.93 | 13.89 | 13.8930 | `runs/sys-classical-pool-4XX{B,C,D,E}` | 4 | **DIFF** |  |
