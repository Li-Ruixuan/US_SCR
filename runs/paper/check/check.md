# Paper test list: check of every number against its run (tools/paper/paper_runs.py --check)

2026-12-02 15:33. Protocol: 2 s offline window unless the key says otherwise; mean of per-sweep medians, SD between sweeps (ddof = 1); shape after the best rigid fit of each sweep. 'paper → here' per quantity; ok = equal at the paper's printed precision. Model code: `code` of the checkpoint's config.json.

## E1 Accuracy with covering room scans (Table II, Results A)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e1-pref | P-ref, exam-view, self-made | ok | n 8 → 8; abs 2.26 → 2.26; sd 0.38 → 0.38; shape 1.90 → 1.90 | 8 | 1818 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXA-exam` |
| e1-rearr1 | P-rearr1, exam-view, self-made | ok | n 8 → 8; abs 4.41 → 4.41; sd 0.92 → 0.92; shape 2.81 → 2.81; worst 6.34 → 6.34 | 8 | 1846 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXB-exam` |
| e1-rearr2 | P-rearr2, exam-view, self-made | ok | n 8 → 8; abs 3.09 → 3.09; sd 0.93 → 0.93; shape 1.76 → 1.76; worst 5.00 → 5.00 | 8 | 2213 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXC-exam` |
| e1-people | P-people, P-rearr2's exam-view map | ok | n 4 → 4; abs 2.19 → 2.19; sd 0.25 → 0.25; shape 1.70 → 1.70 | 4 | 1823 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXD-exam` |
| e1-empty | P-empty, exam-view, self-made | ok | n 4 → 4; abs 5.86 → 5.86; sd 1.06 → 1.06; shape 3.04 → 3.04 | 4 | 1371 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXE-exam` |
| e1-phantom | Phantom, mean over the five sets | ok | abs 3.56 → 3.56; sd 1.57 → 1.57 | 5 | – | – |  | `` |
| e1-f1test | F1-test, self-made (final code, runs/repro) | ok | n 5 → 5; abs 2.34 → 2.34; sd 0.47 → 0.47; shape 1.72 → 1.72; jitter 0.90 → 0.90; out8 0.37 → 0.37; out30 0.62 → 0.62 | 5 | 2654 | 100 | ebd87b2 (2026-11-03) | `runs/repro/track-v2map-3XX` |
| e1-pref-or | P-ref, exam-view, oracle map | ok | n 8 → 8; abs 1.81 → 1.81; shape 1.67 → 1.67 | 8 | 1818 | 100 | ad7dee36 (2026-11-07) | `runs/track-v2-5XXA-exam` |
| e1-rearr1-or | P-rearr1, exam-view, oracle map (NEW) — job oracle-phantom | new | abs 2.83 ± 0.55, shape 2.55 | 8 | 1830 | 100 | 7431cfba (2026-12-02) | `runs/paper/track-v2-5XXB-exam` |
| e1-rearr2-or | P-rearr2, exam-view, oracle map (NEW) — job oracle-phantom | new | abs 1.60 ± 0.58, shape 1.38 | 8 | 2206 | 100 | 7431cfba (2026-12-02) | `runs/paper/track-v2-5XXC-exam` |
| e1-people-or | P-people, P-rearr2's oracle map (NEW) — job oracle-phantom | new | abs 2.59 ± 0.40, shape 1.47 | 4 | 1813 | 100 | 7431cfba (2026-12-02) | `runs/paper/track-v2-5XXD-exam` |
| e1-empty-or | P-empty, exam-view, oracle map (NEW) — job oracle-phantom | new | abs 3.43 ± 0.58, shape 2.83 | 4 | 1376 | 100 | 7431cfba (2026-12-02) | `runs/paper/track-v2-5XXE-exam` |
| e1-f1test-or | F1-test, oracle map | ok | n 5 → 5; abs 1.85 → 1.85; shape 1.57 → 1.57; jitter 0.93 → 0.93 | 5 | 2644 | 100 | d993558 (2026-10-24) | `runs/track-3XX` |
| e1-strict | F1-test strict protocol (room-301 only), self-made | ok | n 3 → 3; abs 2.94 → 2.94; sd 0.67 → 0.67; shape 2.18 → 2.18 | 3 | 2543 | 100 | 8a03668 (2026-11-03) | `runs/track-v2map-3XX-room301` |
| e1-strict-or | F1-test strict protocol, oracle map | ok | n 3 → 3; abs 2.98 → 2.98 | 3 | 2531 | 100 | 948da33 (2026-10-28) | `runs/track-3XX-room301` |
| e1-strict-cl | F1-test strict protocol, classical pipeline 3.0 | file | 3.0 | | | | | runs/sys-classical-3XX-room301 |
| e1-rt | F1-test real-time smoothing (1 s, delay 0.25 s) | ok | abs 2.34 → 2.34; sd 0.47 → 0.47; shape 1.74 → 1.74 | 5 | 2654 | 100 | ebd87b2 (2026-11-03) | `runs/repro/track-v2map-3XX` (real time 1 s, delay 0.25 s) |
| e1-causal | F1-test causal smoothing (0.25 s, no delay) | ok | abs 2.42 → 2.42; sd 0.41 → 0.41; shape 1.89 → 1.89 | 5 | 2654 | 100 | ebd87b2 (2026-11-03) | `runs/repro/track-v2map-3XX` (real time 0.25 s, delay 0 s) |
| e1-1s | F1-test, 1 s instead of 2 s window | ok | abs 2.36 → 2.36 | 5 | 2654 | 100 | ebd87b2 (2026-11-03) | `runs/repro/track-v2map-3XX` (smoothed 1 s) |
| e1-time | Localising one frame 60-70 ms (GPU) | file | 60-70 ms | | | | | tracking logs |

## E2 Ablations (Table S1, Results B)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e2-map | Self-mapping F1-test: 3356 frames, 92 % / 100 %, map error 2.0 / 2.6 mm, 0.19 deg, 1.5 mm | file | see report | | | | | runs/repro/map-3XX/map_report.md |
| e2-noloops | Without loop closures | ok | n 5 → 5; abs 5.76 → 5.76; sd 1.42 → 1.42; shape 3.18 → 3.18 | 5 | 2640 | 100 | 6bc268c (2026-11-04) | `runs/repro/track-v2map-3XX-noloops` |
| e2-nocalib | Without camera correction Tcorr | ok | n 5 → 5; abs 11.49 → 11.49; sd 0.79 → 0.79; shape 4.08 → 4.08 | 5 | 2656 | 100 | 6bc268c (2026-11-04) | `runs/repro/track-v2map-3XX-nocalib` |
| e2-e20 | 20 epochs | ok | n 5 → 5; abs 2.52 → 2.52; sd 0.59 → 0.59; shape 1.83 → 1.83 | 5 | 2594 | 100 | 7431cfba (2026-11-23) | `runs/track-abl-3XX-e20` |
| e2-e40 | 40 epochs | ok | n 5 → 5; abs 2.45 → 2.45; sd 0.57 → 0.57; shape 1.81 → 1.81 | 5 | 2636 | 100 | 7431cfba (2026-11-23) | `runs/track-abl-3XX-e40` |
| e2-e80 | 80 epochs | ok | n 5 → 5; abs 2.36 → 2.36; sd 0.59 → 0.59; shape 1.72 → 1.72 | 5 | 2648 | 100 | 7431cfba (2026-11-23) | `runs/track-abl-3XX-e80` |
| e2-aug | Geometric augmentation | ok | n 5 → 5; abs 3.25 → 3.25; sd 0.55 → 0.55; shape 2.10 → 2.10 | 5 | 2617 | 100 | 7431cfba (2026-11-23) | `runs/track-abl-3XX-aug` |
| e2-fullres | Full-resolution input | ok | n 5 → 5; abs 2.53 → 2.53; sd 0.51 → 0.51; shape 1.72 → 1.72 | 5 | 10595 | 100 | 7431cfba (2026-11-23) | `runs/track-abl-3XX-fullres` |
| e2-raw | No smoothing (shape on tracked frames) | ok | abs 2.50 → 2.50; sd 0.43 → 0.43; shape 1.91 → 1.91 | 5 | 2654 | 100 | ebd87b2 (2026-11-03) | `runs/repro/track-v2map-3XX` (raw) |
| e2-smooth-or | Oracle map, no smoothing (paper: 2.03, jitter 1.67) — Results B sentence uses the oracle map, Table S1 the self-made map: one of them | ok | abs 2.03 → 2.03; jitter 1.67 → 1.67 | 5 | 2644 | 100 | d993558 (2026-10-24) | `runs/track-3XX` (raw) |
| e2-tc-large | Tcorr from F1-test, on F2-large | ok | n 4 → 4; abs 9.40 → 9.40; sd 1.62 → 1.62; shape 2.05 → 2.05 | 4 | 1794 | 100 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXC` |
| e2-tc-large-re | Tcorr refitted on F2-large, on F2-large | ok | n 4 → 4; abs 7.84 → 7.84; sd 1.23 → 1.23; shape 2.17 → 2.17 | 4 | 1797 | 100 | 7adc9b9 (2026-11-05) | `runs/track-v2map-4XXC-owncalib` |
| e2-tc-subj | Tcorr from F1-test, on F2-subj2 | ok | n 6 → 6; abs 11.54 → 11.54; sd 2.30 → 2.30; shape 3.10 → 3.10 | 6 | 1589 | 97 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXD` |
| e2-tc-subj-re | Tcorr refitted on F2-large, on F2-subj2 | ok | n 6 → 6; abs 9.58 → 9.58; sd 2.12 → 2.12; shape 3.13 → 3.13 | 6 | 1576 | 97 | 7adc9b9 (2026-11-05) | `runs/track-v2map-4XXD-owncalib` |
| e2-tc-scan | Tcorr per F1-test scan: 1.8 mm, 0.05 deg, scene points 2.9 mm; F2 rotation ~0.5 deg | file | see reports | | | | | runs/map-3XX-room301, runs/map-4XXC-owncalib (map_report.md) |
| e2-fval | F1-val design studies: Kabsch vs PnP 5.1 -> 3.4, 11.1 -> 6.4; 15 vs 120 epochs 15.8 -> 5.1; odometry 6.48 -> 6.54 | file | kept in the supplement | | | | | summary.md section 4, runs/bigclean-2XX, runs/s1-* |

## E3 Coverage (Table III, Fig. 5, Table S2, Results C)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e3-pref-gen | P-ref, generic scan, self-made | ok | n 8 → 8; abs 13.57 → 13.57; shape 3.79 → 3.79 | 8 | 1456 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXA-generic` |
| e3-pref-gen-or | P-ref, generic scan, oracle map | ok | n 8 → 8; abs 10.93 → 10.93; shape 3.93 → 3.93 | 8 | 1424 | 100 | ad7dee36 (2026-11-07) | `runs/track-v2-5XXA-generic` |
| e3-pref-both | P-ref, both scans in one map | ok | n 8 → 8; abs 3.11 → 3.11; shape 1.81 → 1.81 | 8 | 1824 | 100 | ad7dee36 (2026-11-07) | `runs/track-v2map-5XXA-both` |
| e3-pref-paired | P-ref exam-view vs generic (Wilcoxon) | ok | p 0.0078 → 0.007812; lower 8 → 8 | 8 | – | – |  | `` |
| e3-rearr1-gen | P-rearr1, generic | ok | n 8 → 8; abs 3.35 → 3.35; shape 2.46 → 2.46 | 8 | 1889 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXB-generic` |
| e3-rearr2-gen | P-rearr2, generic | ok | n 8 → 8; abs 6.32 → 6.32; shape 1.76 → 1.76 | 8 | 2166 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXC-generic` |
| e3-people-gen | P-people, generic | ok | n 4 → 4; abs 5.09 → 5.09; shape 1.28 → 1.28 | 4 | 1857 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXD-generic` |
| e3-empty-gen | P-empty, generic | DIFF | n 4 → 4; abs 13.08 → 13.07 **DIFF**; shape 2.83 → 2.83 | 4 | 1439 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXE-generic` |
| e3-cov | Coverage % and map errors of Table III / Table I | file | see files | | | | | rgbd-us/tools/check_coverage.py; runs/map-5XX*/map_report.md |
| e3-anchor | Anchor error near / far: 1.8-4.5 / 2.7-6.0, pooled 2.8 / 6.6 (Kabsch) | file | see file | | | | | runs/paper_final/coverage_error.md |
| e3-scan20 | F1-test, first 20 s of each scan, oracle map | ok | n 5 → 5; abs 3.00 → 3.00 | 5 | 2507 | 100 | e44e9a5 (2026-10-29) | `runs/track-v2-3XX-scan20` |
| e3-scan40 | F1-test, first 40 s of each scan, oracle map | ok | n 5 → 5; abs 2.03 → 2.03 | 5 | 2627 | 100 | e44e9a5 (2026-10-29) | `runs/track-v2-3XX-scan40` |
| e3-scan60 | F1-test, 'first 60 s' = the full scans (~56 s each), oracle map — not a separate run: the text should say 'full scans (about 60 s)' | ok | n 5 → 5; abs 1.85 → 1.85 | 5 | 2644 | 100 | d993558 (2026-10-24) | `runs/track-3XX` |
| e3-f2new | F2-new, self-made | ok | n 8 → 8; abs 5.04 → 5.04; shape 2.94 → 2.94 | 8 | 1863 | 100 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXA` |
| e3-f2small | F2-small, self-made | ok | n 4 → 4; abs 6.55 → 6.55; shape 2.40 → 2.40 | 4 | 1486 | 100 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXB` |
| e3-f2large | F2-large, self-made | ok | n 4 → 4; abs 9.40 → 9.40; shape 2.05 → 2.05 | 4 | 1794 | 100 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXC` |
| e3-f2subj | F2-subj2, F2-large's map | ok | n 6 → 6; abs 11.54 → 11.54; shape 3.10 → 3.10 | 6 | 1589 | 97 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXD` |
| e3-f2arm | F2-arm, F2-large's map | ok | n 4 → 4; abs 7.07 → 7.07; shape 2.98 → 2.98 | 4 | 1477 | 95 | ebd87b2 (2026-11-03) | `runs/track-v2map-4XXE` |
| e3-f2 | F2, mean over the five sets, self-made | ok | abs 7.92 → 7.92; sd 2.56 → 2.56; shape 2.69 → 2.69; jitter 1.09 → 1.09 | 5 | – | – |  | `` |
| e3-f2new-or | F2-new, oracle map | ok | n 8 → 8; abs 5.14 → 5.14; shape 2.92 → 2.92 | 8 | 1822 | 100 | d993558 (2026-10-24) | `runs/track-4XXA` |
| e3-f2small-or | F2-small, oracle map | ok | n 4 → 4; abs 5.77 → 5.77; shape 2.66 → 2.66 | 4 | 1377 | 100 | d993558 (2026-10-24) | `runs/track-4XXB` |
| e3-f2large-or | F2-large, oracle map | ok | n 4 → 4; abs 5.63 → 5.63; shape 2.96 → 2.96 | 4 | 1744 | 100 | d993558 (2026-10-24) | `runs/track-4XXC` |
| e3-f2subj-or | F2-subj2, oracle map | ok | n 6 → 6; abs 9.63 → 9.63; shape 3.16 → 3.16 | 6 | 1541 | 96 | d993558 (2026-10-24) | `runs/track-4XXD` |
| e3-f2arm-or | F2-arm, oracle map | ok | n 4 → 4; abs 6.25 → 6.25; shape 4.16 → 4.16 | 4 | 1417 | 94 | d993558 (2026-10-24) | `runs/track-4XXE` |
| e3-f2-or | F2, mean over the five sets, oracle map | ok | abs 6.48 → 6.48; shape 3.17 → 3.17 | 5 | – | – |  | `` |

## E4 Scene changes (Table S3, Fig. 6, Results D)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e4-after | P-ref, room scan after the sweeps | ok | n 8 → 8; abs 2.48 → 2.48; shape 1.96 → 1.96 | 8 | 1732 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXA-after` |
| e4-a-on-b | P-ref's map on P-rearr1 | ok | n 8 → 8; abs 4.23 → 4.23; shape 3.00 → 3.00 | 8 | 1126 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXB-oldA` |
| e4-a-on-c | P-ref's map on P-rearr2 (21 % posed) | DIFF | n 8 → 2 **DIFF**; abs 58.7 → 58.72; 6 sweep(s) without any pose, left out of the mean | 2 | 23 | 5 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXC-oldA` |
| e4-b-on-c | P-rearr1's map on P-rearr2 (96 % posed) | ok | n 8 → 8; abs 40.7 → 40.70 | 8 | 102 | 18 | c601104c (2026-11-06) | `runs/track-v2map-5XXC-oldB` |
| e4-c-on-e | P-rearr2's map on P-empty (p90 46.4) | ok | n 4 → 4; abs 13.6 → 13.61 | 4 | 450 | 56 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXE-oldC` |
| e4-inliers | Median inliers: current 1371-2213, P-ref's map on P-rearr1 1126, failing 23-450; Fig. 6 2321 / 122 | file | compare by eye | | | | | column 'inliers' of this check (median over the tracked sweep frames of a set) |

## E5 Occlusion (Table IV, Results E)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e5-r1-30 | P-rearr1, 30 % occluder | ok | n 8 → 8; abs 5.15 → 5.15; worst 7.46 → 7.46; shape 3.38 → 3.38 | 8 | 1705 | 100 | c601104c (2026-11-06) | `runs/track-v2map-5XXB-exam-occ30` |
| e5-r1-60 | P-rearr1, 60 % occluder | ok | n 8 → 8; abs 5.25 → 5.25; worst 8.38 → 8.38; shape 3.88 → 3.88 | 8 | 1692 | 87 | c601104c (2026-11-06) | `runs/track-v2map-5XXB-exam-occ60` |
| e5-r2-30 | P-rearr2, 30 % occluder | ok | n 8 → 8; abs 3.53 → 3.53; worst 6.03 → 6.03; shape 2.27 → 2.27 | 8 | 2029 | 100 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXC-exam-occ30` |
| e5-r2-60 | P-rearr2, 60 % occluder | ok | n 8 → 8; abs 3.86 → 3.86; worst 6.58 → 6.58; shape 2.80 → 2.80 | 8 | 2029 | 98 | 5c44c5df (2026-11-06) | `runs/track-v2map-5XXC-exam-occ60` |
| e5-orb | ORB-SLAM3 under occlusion (single runs) | file | frozen (D5) | | | | | runs/paper_final/slam-5XX*-occ*, numbers/missing_numbers_report.md M11 |
| e5-arm | F2-arm sweep with the arm: proposed 6.9, ORB-SLAM3 81.5 / 28.2 | file | see per sweep | | | | | per-sweep list of e3-f2arm; paper_final/slam-4XXE-loc* |

## E6 Comparison with other trackers (Table V, Tables S4-S6, Results F)

| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |
|---|---|---|---|---|---|---|---|---|
| e6-baselines | Odometry 9.43 / 12.2, pose regression 8.5 / 44.2, classical 3.11 / 4.76, hybrid 2.6 / 6.54 | file | kept (D2) | | | | | runs/sys-classical-r-*, sys-learned-*, sys-v2r-*, shape-final.json |
| e6-classical-self | Classical on the self-made map 3.65 / 2.66 (F1-test), 5.78 (F2); proposed same frames 2.35 / 1.73 | file | kept (D2) | | | | | runs/shape-classical-ourmap.json, runs/sys-classical-trackerfree-* |
| e6-us | US-only (Li et al.), speckle, US networks | file | kept (D2) | | | | | runs/li-*, runs/us-* |
| e6-pooled | Pooled room scans (Table S5) | file | kept (D2) | | | | | runs/track-v2pool-4XX*, runs/sys-classical-pool-4XX* |
| e6-orb | ORB-SLAM3: 1.85 / 8.37 / 2.35; paired 51 / 63, 1.95 [1.28, 2.61] | file | frozen (D5) | | | | | runs/paper_final/numbers/missing_numbers_report.md |

## Per sweep (absolute / shape, mm)

- e1-pref: run-501 2.24 / 1.95; run-502 1.96 / 1.59; run-503 2.22 / 2.37; run-504 2.74 / 2.41; run-505 2.78 / 1.88; run-506 2.32 / 1.60; run-507 2.20 / 2.34; run-508 1.63 / 1.07
- e1-rearr1: run-509 4.28 / 3.87; run-510 4.39 / 2.36; run-511 3.11 / 1.55; run-512 6.34 / 2.79; run-513 3.89 / 1.92; run-514 4.49 / 2.85; run-515 4.71 / 3.92; run-516 4.10 / 3.19
- e1-rearr2: run-517 3.58 / 2.17; run-518 2.49 / 0.86; run-519 2.59 / 1.64; run-520 5.00 / 3.08; run-521 2.70 / 0.97; run-522 1.96 / 1.12; run-523 3.38 / 2.36; run-524 2.98 / 1.86
- e1-people: run-525 2.32 / 1.81; run-526 1.98 / 1.58; run-527 1.98 / 1.46; run-528 2.47 / 1.94
- e1-empty: run-529 5.15 / 4.20; run-530 5.52 / 2.78; run-531 7.44 / 2.72; run-532 5.33 / 2.46
- e1-f1test: run-313 2.97 / 1.28; run-314 2.52 / 1.82; run-315 2.10 / 2.07; run-316 1.72 / 1.44; run-317 2.38 / 2.00
- e1-pref-or: run-501 2.42 / 2.20; run-502 1.82 / 1.66; run-503 2.26 / 1.97; run-504 1.81 / 1.69; run-505 2.20 / 2.08; run-506 1.74 / 1.72; run-507 1.29 / 1.16; run-508 0.92 / 0.88
- e1-rearr1-or: run-509 3.02 / 2.62; run-510 2.62 / 2.01; run-511 1.70 / 1.49; run-512 3.29 / 3.56; run-513 2.45 / 2.27; run-514 3.23 / 3.02; run-515 3.17 / 3.06; run-516 3.12 / 2.36
- e1-rearr2-or: run-517 1.29 / 1.20; run-518 1.16 / 0.78; run-519 1.62 / 1.52; run-520 1.57 / 1.95; run-521 1.12 / 1.06; run-522 1.09 / 0.86; run-523 2.66 / 2.11; run-524 2.29 / 1.57
- e1-people-or: run-525 3.02 / 1.44; run-526 2.48 / 1.34; run-527 2.08 / 1.42; run-528 2.78 / 1.67
- e1-empty-or: run-529 3.07 / 3.31; run-530 3.34 / 2.93; run-531 4.27 / 2.71; run-532 3.04 / 2.35
- e1-f1test-or: run-313 1.67 / 1.23; run-314 2.08 / 1.72; run-315 2.04 / 1.72; run-316 1.38 / 1.22; run-317 2.11 / 1.93
- e1-strict: run-315 3.54 / 2.29; run-316 2.22 / 1.73; run-317 3.07 / 2.53
- e1-strict-or: run-315 3.66 / 2.66; run-316 2.35 / 1.62; run-317 2.93 / 2.49
- e1-rt: run-313 2.97 / 1.27; run-314 2.55 / 1.84; run-315 2.07 / 2.09; run-316 1.73 / 1.46; run-317 2.38 / 2.02
- e1-causal: run-313 3.00 / 1.32; run-314 2.57 / 2.02; run-315 2.08 / 2.10; run-316 1.99 / 1.83; run-317 2.48 / 2.17
- e1-1s: run-313 2.96 / 1.23; run-314 2.52 / 1.87; run-315 2.12 / 2.14; run-316 1.78 / 1.49; run-317 2.42 / 2.00
- e2-noloops: run-313 6.80 / 2.16; run-314 7.73 / 2.98; run-315 4.71 / 3.91; run-316 4.54 / 2.94; run-317 5.04 / 3.93
- e2-nocalib: run-313 11.95 / 1.63; run-314 10.86 / 2.42; run-315 11.48 / 3.81; run-316 10.63 / 3.74; run-317 12.56 / 8.82
- e2-e20: run-313 3.30 / 1.42; run-314 2.55 / 2.01; run-315 2.48 / 2.20; run-316 1.63 / 1.53; run-317 2.61 / 1.99
- e2-e40: run-313 3.24 / 1.41; run-314 2.55 / 2.27; run-315 2.03 / 1.87; run-316 1.78 / 1.59; run-317 2.66 / 1.90
- e2-e80: run-313 3.26 / 1.13; run-314 2.50 / 2.06; run-315 1.86 / 1.86; run-316 1.78 / 1.56; run-317 2.39 / 1.97
- e2-aug: run-313 3.12 / 1.18; run-314 3.38 / 2.61; run-315 3.91 / 2.65; run-316 2.40 / 1.54; run-317 3.41 / 2.51
- e2-fullres: run-313 3.13 / 1.32; run-314 2.82 / 1.62; run-315 2.38 / 2.10; run-316 1.76 / 1.39; run-317 2.53 / 2.17
- e2-raw: run-313 2.96 / 1.42; run-314 2.52 / 2.00; run-315 2.34 / 2.35; run-316 1.87 / 1.60; run-317 2.81 / 2.19
- e2-smooth-or: run-313 1.80; run-314 2.28; run-315 2.16; run-316 1.61; run-317 2.28
- e2-tc-large: run-413 7.89 / 1.24; run-414 11.69 / 2.27; run-415 9.15 / 2.43; run-416 8.89 / 2.27
- e2-tc-large-re: run-413 6.46 / 1.70; run-414 9.46 / 1.91; run-415 7.82 / 2.57; run-416 7.62 / 2.49
- e2-tc-subj: run-418 11.84 / 3.03; run-419 11.70 / 2.40; run-420 15.08 / 3.77; run-421 12.16 / 3.51; run-423 8.05 / 4.67; run-424 10.40 / 1.24
- e2-tc-subj-re: run-418 10.01 / 3.10; run-419 10.58 / 2.43; run-420 12.61 / 3.56; run-421 8.98 / 3.48; run-423 6.21 / 5.03; run-424 9.08 / 1.17
- e3-pref-gen: run-501 13.51 / 3.22; run-502 15.42 / 3.57; run-503 16.25 / 6.66; run-504 9.77 / 5.06; run-505 12.42 / 3.82; run-506 11.92 / 3.04; run-507 15.41 / 2.46; run-508 13.89 / 2.50
- e3-pref-gen-or: run-501 11.51 / 3.69; run-502 13.02 / 3.08; run-503 13.79 / 6.81; run-504 7.88 / 3.68; run-505 8.44 / 4.29; run-506 8.63 / 3.72; run-507 13.32 / 3.50; run-508 10.84 / 2.69
- e3-pref-both: run-501 3.24 / 1.72; run-502 2.69 / 1.65; run-503 3.46 / 2.06; run-504 3.21 / 2.46; run-505 3.67 / 1.79; run-506 3.25 / 1.63; run-507 2.87 / 2.01; run-508 2.50 / 1.17
- e3-rearr1-gen: run-509 4.27 / 2.02; run-510 2.47 / 1.96; run-511 2.69 / 1.35; run-512 3.25 / 3.38; run-513 3.45 / 1.71; run-514 3.46 / 2.90; run-515 3.74 / 3.67; run-516 3.51 / 2.68
- e3-rearr2-gen: run-517 7.42 / 1.84; run-518 6.98 / 1.09; run-519 6.34 / 1.95; run-520 6.88 / 2.54; run-521 6.78 / 1.51; run-522 5.80 / 1.39; run-523 5.69 / 2.15; run-524 4.70 / 1.64
- e3-people-gen: run-525 4.43 / 1.09; run-526 5.44 / 1.03; run-527 5.45 / 1.23; run-528 5.04 / 1.75
- e3-empty-gen: run-529 15.05 / 4.16; run-530 11.72 / 1.50; run-531 11.85 / 3.30; run-532 13.67 / 2.36
- e3-scan20: run-313 2.73; run-314 2.88; run-315 3.81; run-316 2.68; run-317 2.92
- e3-scan40: run-313 1.81; run-314 2.62; run-315 1.87; run-316 1.64; run-317 2.22
- e3-scan60: run-313 1.67; run-314 2.08; run-315 2.04; run-316 1.38; run-317 2.11
- e3-f2new: run-401 4.36 / 2.37; run-402 7.02 / 2.15; run-403 4.02 / 2.15; run-404 6.63 / 3.67; run-405 6.50 / 3.89; run-406 2.82 / 1.91; run-407 4.09 / 1.41; run-408 4.84 / 5.94
- e3-f2small: run-409 6.90 / 1.93; run-410 5.92 / 1.68; run-411 5.87 / 2.49; run-412 7.49 / 3.48
- e3-f2large: run-413 7.89 / 1.24; run-414 11.69 / 2.27; run-415 9.15 / 2.43; run-416 8.89 / 2.27
- e3-f2subj: run-418 11.84 / 3.03; run-419 11.70 / 2.40; run-420 15.08 / 3.77; run-421 12.16 / 3.51; run-423 8.05 / 4.67; run-424 10.40 / 1.24
- e3-f2arm: run-425 5.28 / 3.09; run-426 6.97 / 3.61; run-427 11.69 / 3.01; run-428 4.35 / 2.19
- e3-f2new-or: run-401 4.03 / 2.85; run-402 6.32 / 2.47; run-403 5.51 / 2.84; run-404 8.72 / 3.77; run-405 6.02 / 3.15; run-406 2.76 / 2.20; run-407 3.89 / 2.47; run-408 3.92 / 3.62
- e3-f2small-or: run-409 6.80 / 1.86; run-410 5.33 / 2.36; run-411 4.20 / 3.15; run-412 6.76 / 3.27
- e3-f2large-or: run-413 4.14 / 1.53; run-414 7.87 / 3.86; run-415 4.98 / 2.74; run-416 5.52 / 3.71
- e3-f2subj-or: run-418 7.42 / 3.09; run-419 7.66 / 2.49; run-420 12.80 / 4.29; run-421 9.09 / 4.35; run-423 11.93 / 3.40; run-424 8.88 / 1.36
- e3-f2arm-or: run-425 6.93 / 3.83; run-426 7.31 / 4.45; run-427 8.12 / 5.10; run-428 2.62 / 3.27
- e4-after: run-501 1.94 / 1.52; run-502 1.76 / 1.24; run-503 2.60 / 2.86; run-504 3.96 / 2.77; run-505 2.63 / 2.43; run-506 1.62 / 1.35; run-507 3.20 / 1.88; run-508 2.15 / 1.66
- e4-a-on-b: run-509 4.69 / 3.90; run-510 3.28 / 2.33; run-511 2.70 / 1.62; run-512 7.22 / 3.47; run-513 3.29 / 2.74; run-514 4.02 / 3.13; run-515 4.77 / 3.95; run-516 3.85 / 2.89
- e4-a-on-c: run-523 32.46 / 26.05; run-524 84.98 / 69.26
- e4-b-on-c: run-517 34.96 / 33.86; run-518 63.94 / 28.68; run-519 26.88 / 31.76; run-520 44.41 / 41.28; run-521 67.77 / 32.00; run-522 61.94 / 34.93; run-523 13.24 / 10.69; run-524 12.44 / 20.74
- e4-c-on-e: run-529 9.83 / 5.65; run-530 15.63 / 17.62; run-531 10.52 / 18.23; run-532 18.47 / 16.92
- e5-r1-30: run-509 4.67 / 3.85; run-510 5.46 / 2.92; run-511 3.65 / 2.55; run-512 7.46 / 3.24; run-513 4.17 / 2.45; run-514 5.21 / 3.22; run-515 5.59 / 4.74; run-516 4.97 / 4.05
- e5-r1-60: run-509 4.60 / 4.04; run-510 5.29 / 3.33; run-511 3.51 / 2.59; run-512 8.38 / 4.23; run-513 4.25 / 3.31; run-514 5.32 / 3.83; run-515 5.56 / 4.95; run-516 5.09 / 4.72
- e5-r2-30: run-517 3.90 / 2.51; run-518 2.79 / 1.40; run-519 2.99 / 2.17; run-520 6.03 / 3.39; run-521 3.04 / 1.48; run-522 2.46 / 1.58; run-523 3.84 / 3.05; run-524 3.15 / 2.61
- e5-r2-60: run-517 4.64 / 3.47; run-518 3.06 / 1.90; run-519 3.21 / 2.57; run-520 6.58 / 4.12; run-521 3.18 / 2.07; run-522 2.66 / 1.76; run-523 4.27 / 3.67; run-524 3.32 / 2.85

Totals: DIFF 2, file 15, new 4, ok 57
