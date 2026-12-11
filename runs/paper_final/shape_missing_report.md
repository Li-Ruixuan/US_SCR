# Missing shape numbers and the ORB-SLAM3 generic-scan row

Written by `tools/paper/shape_missing.py` from stored results only (no new runs). mm, 2 s smoothing. Absolute: per-sweep `us_median` ('smoothed 2 s') of `scr_track.json` / `slam_eval.json`. Shape: `us_analysis.sweep_metrics` on the exports (frames with a US image), or the stored per-sweep shape of `runs/shape-final.json` where a track has no exports (oracle F1-test and F2). Mean ± SD (ddof = 1) over the sweeps; F2 mean: over the five set means. Every value the paper prints was checked at two decimals; the printed checks are at the end.

## 1. ORB-SLAM3 on the generic P-ref scan

2.88 mm is **localisation only (run 1)**, run `runs/paper_final/slam-5XXA-generic-loc` (the generic scan has no repeat runs r2 / r3). It is the same mode as the "localisation only" column elsewhere, so the comparison with 13.57 is like for like.

| Mode | n | Absolute mean ± SD | Shape mean ± SD | Frames posed | Source |
|---|---|---|---|---|---|
| localisation only (run 1) | 8 | 2.88 ± 0.45 | 1.18 ± 0.20 | 100.0 % | `runs/paper_final/slam-5XXA-generic-loc/slam_eval.json`; `runs/paper_final/slam-5XXA-generic-loc/poses/*.json (8 exports)` |
| each frame relocalised | 8 | 2.76 ± 0.40 | 1.16 ± 0.20 | 100.0 % | `runs/paper_final/slam-5XXA-generic-reloc/slam_eval.json`; `runs/paper_final/slam-5XXA-generic-reloc/poses/*.json (8 exports)` |
| full SLAM, online poses | 8 | 3.16 ± 0.20 | 1.09 ± 0.20 | 100.0 % | `runs/paper_final/slam-5XXA-generic-online/slam_eval.json`; `runs/paper_final/slam-5XXA-generic-online/poses/*.json (8 exports)` |

## 2. Oracle map for the scans without a value

| Set | Scan | Oracle absolute / shape |
|---|---|---|
| P-ref | both scans in one map | not stored (no `runs/track-v2-5XXA-both`; no oracle network was trained on this scan) |
| P-rearr1 | generic | not stored (no `runs/track-v2-5XXB-generic`; no oracle network was trained on this scan) |
| P-rearr2 | generic | not stored (no `runs/track-v2-5XXC-generic`; no oracle network was trained on this scan) |
| P-people | generic | not stored (no `runs/track-v2-5XXD-generic`; no oracle network was trained on this scan) |
| P-empty | generic | not stored (no `runs/track-v2-5XXE-generic`; no oracle network was trained on this scan) |

For reference, P-ref generic (stored): 10.93 ± 2.37 / 3.93 ± 1.26, n 8 (`runs/track-v2-5XXA-generic`).

## 3. Shape mean ± SD

### Accuracy with covering scans: self-made map

| Row | n | Absolute mean ± SD | Shape mean ± SD | Source (absolute; shape) |
|---|---|---|---|---|
| P-ref | 8 | 2.26 ± 0.38 | 1.90 ± 0.47 | `runs/track-v2map-5XXA-exam/scr_track.json`; `runs/track-v2map-5XXA-exam/poses/*.json (8 exports)` |
| P-rearr1 | 8 | 4.41 ± 0.92 | 2.81 ± 0.85 | `runs/track-v2map-5XXB-exam/scr_track.json`; `runs/track-v2map-5XXB-exam/poses/*.json (8 exports)` |
| P-rearr2 | 8 | 3.09 ± 0.93 | 1.76 ± 0.77 | `runs/track-v2map-5XXC-exam/scr_track.json`; `runs/track-v2map-5XXC-exam/poses/*.json (8 exports)` |
| P-people | 4 | 2.19 ± 0.25 | 1.70 ± 0.21 | `runs/track-v2map-5XXD-exam/scr_track.json`; `runs/track-v2map-5XXD-exam/poses/*.json (4 exports)` |
| P-empty | 4 | 5.86 ± 1.06 | 3.04 ± 0.79 | `runs/track-v2map-5XXE-exam/scr_track.json`; `runs/track-v2map-5XXE-exam/poses/*.json (4 exports)` |
| F1-test | 5 | 2.34 ± 0.47 | 1.72 ± 0.35 | `runs/repro/track-v2map-3XX/scr_track.json`; `runs/repro/track-v2map-3XX/poses/*.json (5 exports)` |

### Accuracy with covering scans: oracle map

| Row | n | Absolute mean ± SD | Shape mean ± SD | Source (absolute; shape) |
|---|---|---|---|---|
| P-ref | 8 | 1.81 ± 0.51 | 1.67 ± 0.45 | `runs/track-v2-5XXA-exam/scr_track.json`; `runs/track-v2-5XXA-exam/poses/*.json (8 exports)` |
| P-rearr1 | 8 | 2.83 ± 0.55 | 2.55 ± 0.66 | `runs/paper/track-v2-5XXB-exam/scr_track.json`; `runs/paper/track-v2-5XXB-exam/poses/*.json (8 exports)` |
| P-rearr2 | 8 | 1.60 ± 0.58 | 1.38 ± 0.49 | `runs/paper/track-v2-5XXC-exam/scr_track.json`; `runs/paper/track-v2-5XXC-exam/poses/*.json (8 exports)` |
| P-people | 4 | 2.59 ± 0.40 | 1.47 ± 0.14 | `runs/paper/track-v2-5XXD-exam/scr_track.json`; `runs/paper/track-v2-5XXD-exam/poses/*.json (4 exports)` |
| P-empty | 4 | 3.43 ± 0.58 | 2.83 ± 0.40 | `runs/paper/track-v2-5XXE-exam/scr_track.json`; `runs/paper/track-v2-5XXE-exam/poses/*.json (4 exports)` |
| F1-test | 5 | 1.85 ± 0.32 | 1.57 ± 0.32 | `runs/track-3XX/scr_track.json`; `runs/shape-final.json ['3XX|scr-track']` |

### Coverage on the phantom

Exam-view rows: the self-made rows of the accuracy table above (same runs). Other rows:

| Row | n | Absolute mean ± SD | Shape mean ± SD | Source (absolute; shape) |
|---|---|---|---|---|
| P-ref, generic | 8 | 13.57 ± 2.16 | 3.79 ± 1.42 | `runs/track-v2map-5XXA-generic/scr_track.json`; `runs/track-v2map-5XXA-generic/poses/*.json (8 exports)` |
| P-ref, both in one map | 8 | 3.11 ± 0.39 | 1.81 ± 0.38 | `runs/track-v2map-5XXA-both/scr_track.json`; `runs/track-v2map-5XXA-both/poses/*.json (8 exports)` |
| P-rearr1, generic | 8 | 3.35 ± 0.57 | 2.46 ± 0.83 | `runs/track-v2map-5XXB-generic/scr_track.json`; `runs/track-v2map-5XXB-generic/poses/*.json (8 exports)` |
| P-rearr2, generic | 8 | 6.32 ± 0.88 | 1.76 ± 0.46 | `runs/track-v2map-5XXC-generic/scr_track.json`; `runs/track-v2map-5XXC-generic/poses/*.json (8 exports)` |
| P-people, generic | 4 | 5.09 ± 0.48 | 1.28 ± 0.33 | `runs/track-v2map-5XXD-generic/scr_track.json`; `runs/track-v2map-5XXD-generic/poses/*.json (4 exports)` |
| P-empty, generic | 4 | 13.07 ± 1.59 | 2.83 ± 1.15 | `runs/track-v2map-5XXE-generic/scr_track.json`; `runs/track-v2map-5XXE-generic/poses/*.json (4 exports)` |
| P-ref, generic (oracle) | 8 | 10.93 ± 2.37 | 3.93 ± 1.26 | `runs/track-v2-5XXA-generic/scr_track.json`; `runs/track-v2-5XXA-generic/poses/*.json (8 exports)` |

### F2 with the short generic scan: proposed (self-made map)

| Row | n | Absolute mean ± SD | Shape mean ± SD | Source (absolute; shape) |
|---|---|---|---|---|
| F2-new | 8 | 5.04 ± 1.51 | 2.94 ± 1.48 | `runs/track-v2map-4XXA/scr_track.json`; `runs/track-v2map-4XXA/poses/*.json (8 exports)` |
| F2-small | 4 | 6.55 ± 0.79 | 2.40 ± 0.80 | `runs/track-v2map-4XXB/scr_track.json`; `runs/track-v2map-4XXB/poses/*.json (4 exports)` |
| F2-large | 4 | 9.40 ± 1.62 | 2.05 ± 0.55 | `runs/track-v2map-4XXC/scr_track.json`; `runs/track-v2map-4XXC/poses/*.json (4 exports)` |
| F2-subj2 | 6 | 11.54 ± 2.30 | 3.10 ± 1.19 | `runs/track-v2map-4XXD/scr_track.json`; `runs/track-v2map-4XXD/poses/*.json (6 exports)` |
| F2-arm | 4 | 7.07 ± 3.27 | 2.98 ± 0.59 | `runs/track-v2map-4XXE/scr_track.json`; `runs/track-v2map-4XXE/poses/*.json (4 exports)` |
| F2 mean, self-made | 5 | 7.92 ± 2.56 | 2.69 ± 0.45 | `mean of the set rows`; `mean of the set rows` |

### F2 with the short generic scan: oracle map

| Row | n | Absolute mean ± SD | Shape mean ± SD | Source (absolute; shape) |
|---|---|---|---|---|
| F2-new | 8 | 5.14 ± 1.89 | 2.92 ± 0.56 | `runs/track-4XXA/scr_track.json`; `runs/shape-final.json ['4XXA|scr-track']` |
| F2-small | 4 | 5.77 ± 1.25 | 2.66 ± 0.67 | `runs/track-4XXB/scr_track.json`; `runs/shape-final.json ['4XXB|scr-track']` |
| F2-large | 4 | 5.63 ± 1.60 | 2.96 ± 1.07 | `runs/track-4XXC/scr_track.json`; `runs/shape-final.json ['4XXC|scr-track']` |
| F2-subj2 | 6 | 9.63 ± 2.23 | 3.16 ± 1.13 | `runs/track-4XXD/scr_track.json`; `runs/shape-final.json ['4XXD|scr-track']` |
| F2-arm | 4 | 6.25 ± 2.46 | 4.16 ± 0.79 | `runs/track-4XXE/scr_track.json`; `runs/shape-final.json ['4XXE|scr-track']` |
| F2 mean, oracle | 5 | 6.48 ± 1.80 | 3.17 ± 0.58 | `mean of the set rows`; `mean of the set rows` |

### F2: classical pipeline, self-made map (stored)

Shape from the stored exports. The absolute here is the export median and is **not** the table value (the tables use the pose-graph `us_median` of `anchor_eval_*.json`: 5.78 self-made map, 4.76 tracker-made map); quote only the shape from this table.

| Set | n | Export absolute mean ± SD | Shape mean ± SD | Source |
|---|---|---|---|---|
| F2-new | 8 | 6.49 ± 2.21 | 4.27 ± 4.03 | `runs/shape-classical-ourmap.json ['4XXA|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXA-recover3-startanchor-trackerfree-map-4XXA-test_4XXA']` |
| F2-small | 4 | 4.27 ± 0.79 | 2.58 ± 0.70 | `runs/shape-classical-ourmap.json ['4XXB|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXB-recover3-startanchor-trackerfree-map-4XXB-test_4XXB']` |
| F2-large | 4 | 4.94 ± 0.94 | 3.75 ± 1.10 | `runs/shape-classical-ourmap.json ['4XXC|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXC-recover3-startanchor-trackerfree-map-4XXC-test_4XXC']` |
| F2-subj2 | 6 | 7.41 ± 1.58 | 4.32 ± 1.59 | `runs/shape-classical-ourmap.json ['4XXD|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXD-recover3-startanchor-trackerfree-map-4XXC-test_4XXD']` |
| F2-arm | 4 | 5.60 ± 1.42 | 4.53 ± 2.39 | `runs/shape-classical-ourmap.json ['4XXE|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXE-recover3-startanchor-trackerfree-map-4XXC-test_4XXE']` |
| classical, self-made map, F2 mean | 5 | 5.74 ± 1.24 | 3.89 ± 0.79 | `mean of the set rows` |

### F2: classical pipeline, tracker-made map (stored)

Shape from the stored exports. The absolute here is the export median and is **not** the table value (the tables use the pose-graph `us_median` of `anchor_eval_*.json`: 5.78 self-made map, 4.76 tracker-made map); quote only the shape from this table.

| Set | n | Export absolute mean ± SD | Shape mean ± SD | Source |
|---|---|---|---|---|
| F2-new | 8 | 4.22 ± 1.09 | 3.10 ± 1.05 | `runs/shape-final.json ['4XXA|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXA-recover3-startanchor-test_4XXA']` |
| F2-small | 4 | 3.38 ± 0.89 | 2.47 ± 0.78 | `runs/shape-final.json ['4XXB|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXB-recover3-startanchor-test_4XXB']` |
| F2-large | 4 | 4.85 ± 0.43 | 3.36 ± 1.02 | `runs/shape-final.json ['4XXC|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXC-recover3-startanchor-test_4XXC']` |
| F2-subj2 | 6 | 6.32 ± 1.65 | 3.61 ± 1.21 | `runs/shape-final.json ['4XXD|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXD-recover3-startanchor-test_4XXD']` |
| F2-arm | 4 | 4.99 ± 1.58 | 4.15 ± 2.15 | `runs/shape-final.json ['4XXE|anchored-pgo-classical-odometry-odo-classical-vo-test_4XXE-recover3-startanchor-test_4XXE']` |
| classical, tracker-made map, F2 mean | 5 | 4.75 ± 1.08 | 3.34 ± 0.62 | `mean of the set rows` |

### Synthetic occlusion: proposed

| Row | n | Absolute mean ± SD | Shape mean ± SD | Worst sweep | Source (absolute; shape) |
|---|---|---|---|---|---|
| P-rearr1, none | 8 | 4.41 ± 0.92 | 2.81 ± 0.85 | 6.34 | `runs/track-v2map-5XXB-exam/scr_track.json`; `runs/track-v2map-5XXB-exam/poses/*.json (8 exports)` |
| P-rearr1, 30 % | 8 | 5.15 ± 1.14 | 3.38 ± 0.79 | 7.46 | `runs/track-v2map-5XXB-exam-occ30/scr_track.json`; `runs/track-v2map-5XXB-exam-occ30/poses/*.json (8 exports)` |
| P-rearr1, 60 % | 8 | 5.25 ± 1.43 | 3.88 ± 0.78 | 8.38 | `runs/track-v2map-5XXB-exam-occ60/scr_track.json`; `runs/track-v2map-5XXB-exam-occ60/poses/*.json (8 exports)` |
| P-rearr2, none | 8 | 3.09 ± 0.93 | 1.76 ± 0.77 | 5.00 | `runs/track-v2map-5XXC-exam/scr_track.json`; `runs/track-v2map-5XXC-exam/poses/*.json (8 exports)` |
| P-rearr2, 30 % | 8 | 3.53 ± 1.13 | 2.27 ± 0.75 | 6.03 | `runs/track-v2map-5XXC-exam-occ30/scr_track.json`; `runs/track-v2map-5XXC-exam-occ30/poses/*.json (8 exports)` |
| P-rearr2, 60 % | 8 | 3.86 ± 1.28 | 2.80 ± 0.88 | 6.58 | `runs/track-v2map-5XXC-exam-occ60/scr_track.json`; `runs/track-v2map-5XXC-exam-occ60/poses/*.json (8 exports)` |

### Synthetic occlusion: ORB-SLAM3, localisation only (single runs)

| Row | n | Absolute mean ± SD | Shape mean ± SD | Worst sweep | Frames posed | Source (absolute; shape) |
|---|---|---|---|---|---|---|
| P-rearr1, none | 8 | 1.70 ± 0.49 | 1.18 ± 0.27 | 2.76 | 100.0 % | `runs/paper_final/slam-5XXB-exam-loc/slam_eval.json`; `runs/paper_final/slam-5XXB-exam-loc/poses/*.json (8 exports)` |
| P-rearr1, 30 % | 8 | 17.88 ± 46.08 | 6.17 ± 13.86 | 131.92 | 100.0 % | `runs/paper_final/slam-5XXB-exam-occ30-loc/slam_eval.json`; `runs/paper_final/slam-5XXB-exam-occ30-loc/poses/*.json (8 exports)` |
| P-rearr1, 60 % | 8 | 3.34 ± 3.95 | 8.41 ± 9.64 | 13.02 | 100.0 % | `runs/paper_final/slam-5XXB-exam-occ60-loc/slam_eval.json`; `runs/paper_final/slam-5XXB-exam-occ60-loc/poses/*.json (8 exports)` |
| P-rearr2, none | 8 | 2.04 ± 0.13 | 1.09 ± 0.52 | 2.22 | 100.0 % | `runs/paper_final/slam-5XXC-exam-loc/slam_eval.json`; `runs/paper_final/slam-5XXC-exam-loc/poses/*.json (8 exports)` |
| P-rearr2, 30 % | 8 | 2.46 ± 0.25 | 1.35 ± 0.44 | 2.90 | 100.0 % | `runs/paper_final/slam-5XXC-exam-occ30-loc/slam_eval.json`; `runs/paper_final/slam-5XXC-exam-occ30-loc/poses/*.json (8 exports)` |
| P-rearr2, 60 % | 8 | 2.40 ± 0.16 | 2.21 ± 1.83 | 2.74 | 100.0 % | `runs/slam-5XXC-exam-occ60-loc-r4/slam_eval.json`; `runs/slam-5XXC-exam-occ60-loc-r4/poses/*.json (8 exports)` |

## 4. Self-mapping cost, unrounded

| Set | Self-made absolute | Oracle absolute | Difference (unrounded) | Difference of the rounded table values | Text now | Source |
|---|---|---|---|---|---|---|
| P-ref | 2.262 | 1.808 | 0.453 | 0.45 | 0.45 | `runs/track-v2map-5XXA-exam/scr_track.json; runs/track-v2-5XXA-exam/scr_track.json` |
| F1-test | 2.339 | 1.855 | 0.485 | 0.49 | 0.48 | `runs/repro/track-v2map-3XX/scr_track.json; runs/track-3XX/scr_track.json` |

Use the difference of the table values in the text, so that it matches the table (see the prompt in `number_fixes.md` if it differs from the text).

## Printed checks

```

[acc_self] P-ref  (runs/track-v2map-5XXA-exam)
  [ok] P-ref: same sweeps for absolute and shape: n = 8
  [ok] P-ref absolute mean: got 2.26, expected 2.26
  [ok] P-ref absolute SD: got 0.38, expected 0.38
  [ok] P-ref shape mean: got 1.90, expected 1.90
  absolute 2.2619 +- 0.3773 (n 8); shape 1.8995 +- 0.4717 (n 8); worst 2.78
  per sweep abs / shape: run-501 2.24 / 1.95; run-502 1.96 / 1.59; run-503 2.22 / 2.37; run-504 2.74 / 2.41; run-505 2.78 / 1.88; run-506 2.32 / 1.60; run-507 2.20 / 2.34; run-508 1.63 / 1.07

[acc_self] P-rearr1  (runs/track-v2map-5XXB-exam)
  [ok] P-rearr1: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1 absolute mean: got 4.41, expected 4.41
  [ok] P-rearr1 absolute SD: got 0.92, expected 0.92
  [ok] P-rearr1 shape mean: got 2.81, expected 2.81
  absolute 4.4129 +- 0.9182 (n 8); shape 2.8066 +- 0.8529 (n 8); worst 6.34
  per sweep abs / shape: run-509 4.28 / 3.87; run-510 4.39 / 2.36; run-511 3.11 / 1.55; run-512 6.34 / 2.79; run-513 3.89 / 1.92; run-514 4.49 / 2.85; run-515 4.71 / 3.92; run-516 4.10 / 3.19

[acc_self] P-rearr2  (runs/track-v2map-5XXC-exam)
  [ok] P-rearr2: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2 absolute mean: got 3.09, expected 3.09
  [ok] P-rearr2 absolute SD: got 0.93, expected 0.93
  [ok] P-rearr2 shape mean: got 1.76, expected 1.76
  absolute 3.0858 +- 0.9284 (n 8); shape 1.7583 +- 0.7704 (n 8); worst 5.00
  per sweep abs / shape: run-517 3.58 / 2.17; run-518 2.49 / 0.86; run-519 2.59 / 1.64; run-520 5.00 / 3.08; run-521 2.70 / 0.97; run-522 1.96 / 1.12; run-523 3.38 / 2.36; run-524 2.98 / 1.86

[acc_self] P-people  (runs/track-v2map-5XXD-exam)
  [ok] P-people: same sweeps for absolute and shape: n = 4
  [ok] P-people absolute mean: got 2.19, expected 2.19
  [ok] P-people absolute SD: got 0.25, expected 0.25
  [ok] P-people shape mean: got 1.70, expected 1.70
  absolute 2.1886 +- 0.2465 (n 4); shape 1.6981 +- 0.2140 (n 4); worst 2.47
  per sweep abs / shape: run-525 2.32 / 1.81; run-526 1.98 / 1.58; run-527 1.98 / 1.46; run-528 2.47 / 1.94

[acc_self] P-empty  (runs/track-v2map-5XXE-exam)
  [ok] P-empty: same sweeps for absolute and shape: n = 4
  [ok] P-empty absolute mean: got 5.86, expected 5.86
  [ok] P-empty absolute SD: got 1.06, expected 1.06
  [ok] P-empty shape mean: got 3.04, expected 3.04
  absolute 5.8618 +- 1.0632 (n 4); shape 3.0381 +- 0.7850 (n 4); worst 7.44
  per sweep abs / shape: run-529 5.15 / 4.20; run-530 5.52 / 2.78; run-531 7.44 / 2.72; run-532 5.33 / 2.46

[acc_self] F1-test  (runs/repro/track-v2map-3XX)
  [ok] F1-test: same sweeps for absolute and shape: n = 5
  [ok] F1-test absolute mean: got 2.34, expected 2.34
  [ok] F1-test absolute SD: got 0.47, expected 0.47
  [ok] F1-test shape mean: got 1.72, expected 1.72
  absolute 2.3392 +- 0.4675 (n 5); shape 1.7241 +- 0.3461 (n 5); worst 2.97
  per sweep abs / shape: run-313 2.97 / 1.28; run-314 2.52 / 1.82; run-315 2.10 / 2.07; run-316 1.72 / 1.44; run-317 2.38 / 2.00

[acc_oracle] P-ref  (runs/track-v2-5XXA-exam)
  [ok] P-ref: same sweeps for absolute and shape: n = 8
  [ok] P-ref absolute mean: got 1.81, expected 1.81
  [ok] P-ref shape mean: got 1.67, expected 1.67
  absolute 1.8085 +- 0.5060 (n 8); shape 1.6693 +- 0.4527 (n 8); worst 2.42
  per sweep abs / shape: run-501 2.42 / 2.20; run-502 1.82 / 1.66; run-503 2.26 / 1.97; run-504 1.81 / 1.69; run-505 2.20 / 2.08; run-506 1.74 / 1.72; run-507 1.29 / 1.16; run-508 0.92 / 0.88

[acc_oracle] P-rearr1  (runs/paper/track-v2-5XXB-exam)
  [ok] P-rearr1: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1 absolute mean: got 2.83, expected 2.83
  [ok] P-rearr1 shape mean: got 2.55, expected 2.55
  absolute 2.8258 +- 0.5452 (n 8); shape 2.5471 +- 0.6591 (n 8); worst 3.29
  per sweep abs / shape: run-509 3.02 / 2.62; run-510 2.62 / 2.01; run-511 1.70 / 1.49; run-512 3.29 / 3.56; run-513 2.45 / 2.27; run-514 3.23 / 3.02; run-515 3.17 / 3.06; run-516 3.12 / 2.36

[acc_oracle] P-rearr2  (runs/paper/track-v2-5XXC-exam)
  [ok] P-rearr2: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2 absolute mean: got 1.60, expected 1.60
  [ok] P-rearr2 shape mean: got 1.38, expected 1.38
  absolute 1.5987 +- 0.5834 (n 8); shape 1.3831 +- 0.4906 (n 8); worst 2.66
  per sweep abs / shape: run-517 1.29 / 1.20; run-518 1.16 / 0.78; run-519 1.62 / 1.52; run-520 1.57 / 1.95; run-521 1.12 / 1.06; run-522 1.09 / 0.86; run-523 2.66 / 2.11; run-524 2.29 / 1.57

[acc_oracle] P-people  (runs/paper/track-v2-5XXD-exam)
  [ok] P-people: same sweeps for absolute and shape: n = 4
  [ok] P-people absolute mean: got 2.59, expected 2.59
  [ok] P-people shape mean: got 1.47, expected 1.47
  absolute 2.5893 +- 0.4045 (n 4); shape 1.4674 +- 0.1425 (n 4); worst 3.02
  per sweep abs / shape: run-525 3.02 / 1.44; run-526 2.48 / 1.34; run-527 2.08 / 1.42; run-528 2.78 / 1.67

[acc_oracle] P-empty  (runs/paper/track-v2-5XXE-exam)
  [ok] P-empty: same sweeps for absolute and shape: n = 4
  [ok] P-empty absolute mean: got 3.43, expected 3.43
  [ok] P-empty shape mean: got 2.83, expected 2.83
  absolute 3.4305 +- 0.5755 (n 4); shape 2.8253 +- 0.4026 (n 4); worst 4.27
  per sweep abs / shape: run-529 3.07 / 3.31; run-530 3.34 / 2.93; run-531 4.27 / 2.71; run-532 3.04 / 2.35

[acc_oracle] F1-test  (runs/track-3XX)
  [ok] F1-test: same sweeps for absolute and shape: n = 5
  [ok] F1-test absolute mean: got 1.85, expected 1.85
  [ok] F1-test shape mean: got 1.57, expected 1.57
  absolute 1.8547 +- 0.3183 (n 5); shape 1.5653 +- 0.3208 (n 5); worst 2.11
  per sweep abs / shape: run-313 1.67 / 1.23; run-314 2.08 / 1.72; run-315 2.04 / 1.72; run-316 1.38 / 1.22; run-317 2.11 / 1.93

[coverage] P-ref, generic  (runs/track-v2map-5XXA-generic)
  [ok] P-ref, generic: same sweeps for absolute and shape: n = 8
  [ok] P-ref, generic absolute mean: got 13.57, expected 13.57
  [ok] P-ref, generic shape mean: got 3.79, expected 3.79
  absolute 13.5745 +- 2.1585 (n 8); shape 3.7918 +- 1.4239 (n 8); worst 16.25
  per sweep abs / shape: run-501 13.51 / 3.22; run-502 15.42 / 3.57; run-503 16.25 / 6.66; run-504 9.77 / 5.06; run-505 12.42 / 3.82; run-506 11.92 / 3.04; run-507 15.41 / 2.46; run-508 13.89 / 2.50

[coverage] P-ref, both in one map  (runs/track-v2map-5XXA-both)
  [ok] P-ref, both in one map: same sweeps for absolute and shape: n = 8
  [ok] P-ref, both in one map absolute mean: got 3.11, expected 3.11
  [ok] P-ref, both in one map shape mean: got 1.81, expected 1.81
  absolute 3.1102 +- 0.3939 (n 8); shape 1.8132 +- 0.3776 (n 8); worst 3.67
  per sweep abs / shape: run-501 3.24 / 1.72; run-502 2.69 / 1.65; run-503 3.46 / 2.06; run-504 3.21 / 2.46; run-505 3.67 / 1.79; run-506 3.25 / 1.63; run-507 2.87 / 2.01; run-508 2.50 / 1.17

[coverage] P-rearr1, generic  (runs/track-v2map-5XXB-generic)
  [ok] P-rearr1, generic: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, generic absolute mean: got 3.35, expected 3.35
  [ok] P-rearr1, generic shape mean: got 2.46, expected 2.46
  absolute 3.3546 +- 0.5685 (n 8); shape 2.4603 +- 0.8278 (n 8); worst 4.27
  per sweep abs / shape: run-509 4.27 / 2.02; run-510 2.47 / 1.96; run-511 2.69 / 1.35; run-512 3.25 / 3.38; run-513 3.45 / 1.71; run-514 3.46 / 2.90; run-515 3.74 / 3.67; run-516 3.51 / 2.68

[coverage] P-rearr2, generic  (runs/track-v2map-5XXC-generic)
  [ok] P-rearr2, generic: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, generic absolute mean: got 6.32, expected 6.32
  [ok] P-rearr2, generic shape mean: got 1.76, expected 1.76
  absolute 6.3225 +- 0.8824 (n 8); shape 1.7631 +- 0.4564 (n 8); worst 7.42
  per sweep abs / shape: run-517 7.42 / 1.84; run-518 6.98 / 1.09; run-519 6.34 / 1.95; run-520 6.88 / 2.54; run-521 6.78 / 1.51; run-522 5.80 / 1.39; run-523 5.69 / 2.15; run-524 4.70 / 1.64

[coverage] P-people, generic  (runs/track-v2map-5XXD-generic)
  [ok] P-people, generic: same sweeps for absolute and shape: n = 4
  [ok] P-people, generic absolute mean: got 5.09, expected 5.09
  [ok] P-people, generic shape mean: got 1.28, expected 1.28
  absolute 5.0908 +- 0.4778 (n 4); shape 1.2779 +- 0.3283 (n 4); worst 5.45
  per sweep abs / shape: run-525 4.43 / 1.09; run-526 5.44 / 1.03; run-527 5.45 / 1.23; run-528 5.04 / 1.75

[coverage] P-empty, generic  (runs/track-v2map-5XXE-generic)
  [ok] P-empty, generic: same sweeps for absolute and shape: n = 4
  [ok] P-empty, generic absolute mean: got 13.07, expected 13.07
  [ok] P-empty, generic shape mean: got 2.83, expected 2.83
  absolute 13.0734 +- 1.5909 (n 4); shape 2.8287 +- 1.1516 (n 4); worst 15.05
  per sweep abs / shape: run-529 15.05 / 4.16; run-530 11.72 / 1.50; run-531 11.85 / 3.30; run-532 13.67 / 2.36

[oracle_generic] P-ref, generic (oracle)  (runs/track-v2-5XXA-generic)
  [ok] P-ref, generic (oracle): same sweeps for absolute and shape: n = 8
  [ok] P-ref, generic (oracle) absolute mean: got 10.93, expected 10.93
  [ok] P-ref, generic (oracle) shape mean: got 3.93, expected 3.93
  absolute 10.9276 +- 2.3705 (n 8); shape 3.9320 +- 1.2560 (n 8); worst 13.79
  per sweep abs / shape: run-501 11.51 / 3.69; run-502 13.02 / 3.08; run-503 13.79 / 6.81; run-504 7.88 / 3.68; run-505 8.44 / 4.29; run-506 8.63 / 3.72; run-507 13.32 / 3.50; run-508 10.84 / 2.69

[f2_self] F2-new  (runs/track-v2map-4XXA)
  [ok] F2-new: same sweeps for absolute and shape: n = 8
  [ok] F2-new absolute mean: got 5.04, expected 5.04
  [ok] F2-new shape mean: got 2.94, expected 2.94
  absolute 5.0350 +- 1.5120 (n 8); shape 2.9364 +- 1.4847 (n 8); worst 7.02
  per sweep abs / shape: run-401 4.36 / 2.37; run-402 7.02 / 2.15; run-403 4.02 / 2.15; run-404 6.63 / 3.67; run-405 6.50 / 3.89; run-406 2.82 / 1.91; run-407 4.09 / 1.41; run-408 4.84 / 5.94

[f2_self] F2-small  (runs/track-v2map-4XXB)
  [ok] F2-small: same sweeps for absolute and shape: n = 4
  [ok] F2-small absolute mean: got 6.55, expected 6.55
  [ok] F2-small shape mean: got 2.40, expected 2.40
  absolute 6.5474 +- 0.7897 (n 4); shape 2.3956 +- 0.7954 (n 4); worst 7.49
  per sweep abs / shape: run-409 6.90 / 1.93; run-410 5.92 / 1.68; run-411 5.87 / 2.49; run-412 7.49 / 3.48

[f2_self] F2-large  (runs/track-v2map-4XXC)
  [ok] F2-large: same sweeps for absolute and shape: n = 4
  [ok] F2-large absolute mean: got 9.40, expected 9.40
  [ok] F2-large shape mean: got 2.05, expected 2.05
  absolute 9.4048 +- 1.6174 (n 4); shape 2.0532 +- 0.5466 (n 4); worst 11.69
  per sweep abs / shape: run-413 7.89 / 1.24; run-414 11.69 / 2.27; run-415 9.15 / 2.43; run-416 8.89 / 2.27

[f2_self] F2-subj2  (runs/track-v2map-4XXD)
  [ok] F2-subj2: same sweeps for absolute and shape: n = 6
  [ok] F2-subj2 absolute mean: got 11.54, expected 11.54
  [ok] F2-subj2 shape mean: got 3.10, expected 3.10
  absolute 11.5399 +- 2.3016 (n 6); shape 3.1031 +- 1.1876 (n 6); worst 15.08
  per sweep abs / shape: run-418 11.84 / 3.03; run-419 11.70 / 2.40; run-420 15.08 / 3.77; run-421 12.16 / 3.51; run-423 8.05 / 4.67; run-424 10.40 / 1.24

[f2_self] F2-arm  (runs/track-v2map-4XXE)
  [ok] F2-arm: same sweeps for absolute and shape: n = 4
  [ok] F2-arm absolute mean: got 7.07, expected 7.07
  [ok] F2-arm shape mean: got 2.98, expected 2.98
  absolute 7.0747 +- 3.2653 (n 4); shape 2.9760 +- 0.5869 (n 4); worst 11.69
  per sweep abs / shape: run-425 5.28 / 3.09; run-426 6.97 / 3.61; run-427 11.69 / 3.01; run-428 4.35 / 2.19

[f2_oracle] F2-new  (runs/track-4XXA)
  [ok] F2-new: same sweeps for absolute and shape: n = 8
  [ok] F2-new absolute mean: got 5.14, expected 5.14
  [ok] F2-new shape mean: got 2.92, expected 2.92
  absolute 5.1449 +- 1.8921 (n 8); shape 2.9207 +- 0.5611 (n 8); worst 8.72
  per sweep abs / shape: run-401 4.03 / 2.85; run-402 6.32 / 2.47; run-403 5.51 / 2.84; run-404 8.72 / 3.77; run-405 6.02 / 3.15; run-406 2.76 / 2.20; run-407 3.89 / 2.47; run-408 3.92 / 3.62

[f2_oracle] F2-small  (runs/track-4XXB)
  [ok] F2-small: same sweeps for absolute and shape: n = 4
  [ok] F2-small absolute mean: got 5.77, expected 5.77
  [ok] F2-small shape mean: got 2.66, expected 2.66
  absolute 5.7736 +- 1.2513 (n 4); shape 2.6601 +- 0.6703 (n 4); worst 6.80
  per sweep abs / shape: run-409 6.80 / 1.86; run-410 5.33 / 2.36; run-411 4.20 / 3.15; run-412 6.76 / 3.27

[f2_oracle] F2-large  (runs/track-4XXC)
  [ok] F2-large: same sweeps for absolute and shape: n = 4
  [ok] F2-large absolute mean: got 5.63, expected 5.63
  [ok] F2-large shape mean: got 2.96, expected 2.96
  absolute 5.6274 +- 1.5986 (n 4); shape 2.9611 +- 1.0730 (n 4); worst 7.87
  per sweep abs / shape: run-413 4.14 / 1.53; run-414 7.87 / 3.86; run-415 4.98 / 2.74; run-416 5.52 / 3.71

[f2_oracle] F2-subj2  (runs/track-4XXD)
  [ok] F2-subj2: same sweeps for absolute and shape: n = 6
  [ok] F2-subj2 absolute mean: got 9.63, expected 9.63
  [ok] F2-subj2 shape mean: got 3.16, expected 3.16
  absolute 9.6286 +- 2.2334 (n 6); shape 3.1648 +- 1.1349 (n 6); worst 12.80
  per sweep abs / shape: run-418 7.42 / 3.09; run-419 7.66 / 2.49; run-420 12.80 / 4.29; run-421 9.09 / 4.35; run-423 11.93 / 3.40; run-424 8.88 / 1.36

[f2_oracle] F2-arm  (runs/track-4XXE)
  [ok] F2-arm: same sweeps for absolute and shape: n = 4
  [ok] F2-arm absolute mean: got 6.25, expected 6.25
  [ok] F2-arm shape mean: got 4.16, expected 4.16
  absolute 6.2454 +- 2.4635 (n 4); shape 4.1630 +- 0.7905 (n 4); worst 8.12
  per sweep abs / shape: run-425 6.93 / 3.83; run-426 7.31 / 4.45; run-427 8.12 / 5.10; run-428 2.62 / 3.27

[occ_prop] P-rearr1, none  (runs/track-v2map-5XXB-exam)
  [ok] P-rearr1, none: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, none absolute mean: got 4.41, expected 4.41
  [ok] P-rearr1, none shape mean: got 2.81, expected 2.81
  [ok] P-rearr1, none worst sweep (absolute): got 6.34, expected 6.34
  absolute 4.4129 +- 0.9182 (n 8); shape 2.8066 +- 0.8529 (n 8); worst 6.34
  per sweep abs / shape: run-509 4.28 / 3.87; run-510 4.39 / 2.36; run-511 3.11 / 1.55; run-512 6.34 / 2.79; run-513 3.89 / 1.92; run-514 4.49 / 2.85; run-515 4.71 / 3.92; run-516 4.10 / 3.19

[occ_prop] P-rearr1, 30 %  (runs/track-v2map-5XXB-exam-occ30)
  [ok] P-rearr1, 30 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, 30 % absolute mean: got 5.15, expected 5.15
  [ok] P-rearr1, 30 % shape mean: got 3.38, expected 3.38
  [ok] P-rearr1, 30 % worst sweep (absolute): got 7.46, expected 7.46
  absolute 5.1464 +- 1.1388 (n 8); shape 3.3785 +- 0.7875 (n 8); worst 7.46
  per sweep abs / shape: run-509 4.67 / 3.85; run-510 5.46 / 2.92; run-511 3.65 / 2.55; run-512 7.46 / 3.24; run-513 4.17 / 2.45; run-514 5.21 / 3.22; run-515 5.59 / 4.74; run-516 4.97 / 4.05

[occ_prop] P-rearr1, 60 %  (runs/track-v2map-5XXB-exam-occ60)
  [ok] P-rearr1, 60 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, 60 % absolute mean: got 5.25, expected 5.25
  [ok] P-rearr1, 60 % shape mean: got 3.88, expected 3.88
  [ok] P-rearr1, 60 % worst sweep (absolute): got 8.38, expected 8.38
  absolute 5.2503 +- 1.4319 (n 8); shape 3.8761 +- 0.7838 (n 8); worst 8.38
  per sweep abs / shape: run-509 4.60 / 4.04; run-510 5.29 / 3.33; run-511 3.51 / 2.59; run-512 8.38 / 4.23; run-513 4.25 / 3.31; run-514 5.32 / 3.83; run-515 5.56 / 4.95; run-516 5.09 / 4.72

[occ_prop] P-rearr2, none  (runs/track-v2map-5XXC-exam)
  [ok] P-rearr2, none: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, none absolute mean: got 3.09, expected 3.09
  [ok] P-rearr2, none shape mean: got 1.76, expected 1.76
  [ok] P-rearr2, none worst sweep (absolute): got 5.00, expected 5.00
  absolute 3.0858 +- 0.9284 (n 8); shape 1.7583 +- 0.7704 (n 8); worst 5.00
  per sweep abs / shape: run-517 3.58 / 2.17; run-518 2.49 / 0.86; run-519 2.59 / 1.64; run-520 5.00 / 3.08; run-521 2.70 / 0.97; run-522 1.96 / 1.12; run-523 3.38 / 2.36; run-524 2.98 / 1.86

[occ_prop] P-rearr2, 30 %  (runs/track-v2map-5XXC-exam-occ30)
  [ok] P-rearr2, 30 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, 30 % absolute mean: got 3.53, expected 3.53
  [ok] P-rearr2, 30 % shape mean: got 2.27, expected 2.27
  [ok] P-rearr2, 30 % worst sweep (absolute): got 6.03, expected 6.03
  absolute 3.5254 +- 1.1256 (n 8); shape 2.2729 +- 0.7480 (n 8); worst 6.03
  per sweep abs / shape: run-517 3.90 / 2.51; run-518 2.79 / 1.40; run-519 2.99 / 2.17; run-520 6.03 / 3.39; run-521 3.04 / 1.48; run-522 2.46 / 1.58; run-523 3.84 / 3.05; run-524 3.15 / 2.61

[occ_prop] P-rearr2, 60 %  (runs/track-v2map-5XXC-exam-occ60)
  [ok] P-rearr2, 60 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, 60 % absolute mean: got 3.86, expected 3.86
  [ok] P-rearr2, 60 % shape mean: got 2.80, expected 2.80
  [ok] P-rearr2, 60 % worst sweep (absolute): got 6.58, expected 6.58
  absolute 3.8637 +- 1.2782 (n 8); shape 2.8013 +- 0.8794 (n 8); worst 6.58
  per sweep abs / shape: run-517 4.64 / 3.47; run-518 3.06 / 1.90; run-519 3.21 / 2.57; run-520 6.58 / 4.12; run-521 3.18 / 2.07; run-522 2.66 / 1.76; run-523 4.27 / 3.67; run-524 3.32 / 2.85

[occ_orb] P-rearr1, none  (runs/paper_final/slam-5XXB-exam-loc)
  [ok] P-rearr1, none: shape from the exports = runs/paper_final/slam-5XXB-exam-loc/shape.json: 8 sweeps
  [ok] P-rearr1, none: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, none absolute mean: got 1.70, expected 1.70
  [ok] P-rearr1, none shape mean: got 1.18, expected 1.18
  [ok] P-rearr1, none worst sweep (absolute): got 2.76, expected 2.76
  absolute 1.6952 +- 0.4938 (n 8); shape 1.1821 +- 0.2656 (n 8); worst 2.76; frames with a pose 100.0 %
  per sweep abs / shape: run-509 1.30 / 1.08; run-510 1.74 / 1.24; run-511 1.41 / 0.86; run-512 2.76 / 1.56; run-513 1.22 / 0.83; run-514 1.46 / 1.22; run-515 1.88 / 1.50; run-516 1.79 / 1.16

[occ_orb] P-rearr1, 30 %  (runs/paper_final/slam-5XXB-exam-occ30-loc)
  [ok] P-rearr1, 30 %: shape from the exports = runs/paper_final/slam-5XXB-exam-occ30-loc/shape.json: 8 sweeps
  [ok] P-rearr1, 30 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, 30 % absolute mean: got 17.88, expected 17.88
  [ok] P-rearr1, 30 % shape mean: got 6.17, expected 6.17
  [ok] P-rearr1, 30 % worst sweep (absolute): got 131.92, expected 131.92
  absolute 17.8842 +- 46.0772 (n 8); shape 6.1660 +- 13.8585 (n 8); worst 131.92; frames with a pose 100.0 %
  per sweep abs / shape: run-509 1.45 / 1.20; run-510 1.73 / 1.40; run-511 1.58 / 1.15; run-512 131.92 / 40.46; run-513 1.33 / 1.08; run-514 1.50 / 1.32; run-515 1.79 / 1.52; run-516 1.77 / 1.19

[occ_orb] P-rearr1, 60 %  (runs/paper_final/slam-5XXB-exam-occ60-loc)
  [ok] P-rearr1, 60 %: shape from the exports = runs/paper_final/slam-5XXB-exam-occ60-loc/shape.json: 8 sweeps
  [ok] P-rearr1, 60 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr1, 60 % absolute mean: got 3.34, expected 3.34
  [ok] P-rearr1, 60 % shape mean: got 8.41, expected 8.41
  [ok] P-rearr1, 60 % worst sweep (absolute): got 13.02, expected 13.02
  absolute 3.3354 +- 3.9457 (n 8); shape 8.4122 +- 9.6445 (n 8); worst 13.02; frames with a pose 100.0 %
  per sweep abs / shape: run-509 1.62 / 1.24; run-510 2.65 / 8.34; run-511 1.52 / 1.57; run-512 13.02 / 26.98; run-513 1.45 / 2.25; run-514 1.62 / 1.94; run-515 2.70 / 5.59; run-516 2.11 / 19.39

[occ_orb] P-rearr2, none  (runs/paper_final/slam-5XXC-exam-loc)
  [ok] P-rearr2, none: shape from the exports = runs/paper_final/slam-5XXC-exam-loc/shape.json: 8 sweeps
  [ok] P-rearr2, none: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, none absolute mean: got 2.04, expected 2.04
  [ok] P-rearr2, none shape mean: got 1.09, expected 1.09
  [ok] P-rearr2, none worst sweep (absolute): got 2.22, expected 2.22
  absolute 2.0367 +- 0.1289 (n 8); shape 1.0932 +- 0.5160 (n 8); worst 2.22; frames with a pose 100.0 %
  per sweep abs / shape: run-517 2.02 / 0.78; run-518 2.04 / 0.59; run-519 1.78 / 0.83; run-520 2.08 / 1.45; run-521 2.22 / 0.80; run-522 2.01 / 0.71; run-523 1.99 / 2.00; run-524 2.14 / 1.60

[occ_orb] P-rearr2, 30 %  (runs/paper_final/slam-5XXC-exam-occ30-loc)
  [ok] P-rearr2, 30 %: shape from the exports = runs/paper_final/slam-5XXC-exam-occ30-loc/shape.json: 8 sweeps
  [ok] P-rearr2, 30 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, 30 % absolute mean: got 2.46, expected 2.46
  [ok] P-rearr2, 30 % shape mean: got 1.35, expected 1.35
  [ok] P-rearr2, 30 % worst sweep (absolute): got 2.90, expected 2.90
  absolute 2.4633 +- 0.2491 (n 8); shape 1.3527 +- 0.4422 (n 8); worst 2.90; frames with a pose 100.0 %
  per sweep abs / shape: run-517 2.33 / 0.99; run-518 2.61 / 0.86; run-519 2.47 / 1.29; run-520 2.13 / 1.59; run-521 2.90 / 1.18; run-522 2.62 / 0.99; run-523 2.45 / 2.07; run-524 2.20 / 1.86

[occ_orb] P-rearr2, 60 %  (runs/slam-5XXC-exam-occ60-loc-r4)
  [ok] P-rearr2, 60 %: shape from the exports = runs/slam-5XXC-exam-occ60-loc-r4/shape.json: 8 sweeps
  [ok] P-rearr2, 60 %: same sweeps for absolute and shape: n = 8
  [ok] P-rearr2, 60 % absolute mean: got 2.40, expected 2.40
  [ok] P-rearr2, 60 % shape mean: got 2.21, expected 2.21
  [ok] P-rearr2, 60 % worst sweep (absolute): got 2.74, expected 2.74
  absolute 2.3969 +- 0.1609 (n 8); shape 2.2097 +- 1.8300 (n 8); worst 2.74; frames with a pose 100.0 %
  per sweep abs / shape: run-517 2.30 / 1.25; run-518 2.39 / 0.86; run-519 2.52 / 6.54; run-520 2.31 / 2.25; run-521 2.74 / 1.26; run-522 2.29 / 1.22; run-523 2.32 / 2.21; run-524 2.30 / 2.08

[orb_generic] ORB-SLAM3 loc  (runs/paper_final/slam-5XXA-generic-loc)
  [ok] ORB-SLAM3 loc: shape from the exports = runs/paper_final/slam-5XXA-generic-loc/shape.json: 8 sweeps
  [ok] ORB-SLAM3 loc: same sweeps for absolute and shape: n = 8
  [ok] ORB-SLAM3 loc absolute mean: got 2.88, expected 2.88
  absolute 2.8755 +- 0.4537 (n 8); shape 1.1826 +- 0.2049 (n 8); worst 3.44; frames with a pose 100.0 %
  per sweep abs / shape: run-501 3.09 / 1.05; run-502 3.44 / 1.18; run-503 3.43 / 1.34; run-504 3.08 / 1.48; run-505 2.57 / 1.42; run-506 2.50 / 0.94; run-507 2.70 / 1.01; run-508 2.19 / 1.05

[orb_generic] ORB-SLAM3 reloc  (runs/paper_final/slam-5XXA-generic-reloc)
  [ok] ORB-SLAM3 reloc: shape from the exports = runs/paper_final/slam-5XXA-generic-reloc/shape.json: 8 sweeps
  [ok] ORB-SLAM3 reloc: same sweeps for absolute and shape: n = 8
  absolute 2.7639 +- 0.3996 (n 8); shape 1.1640 +- 0.2002 (n 8); worst 3.32; frames with a pose 100.0 %
  per sweep abs / shape: run-501 2.89 / 1.02; run-502 3.32 / 1.27; run-503 3.20 / 1.15; run-504 2.92 / 1.44; run-505 2.76 / 1.42; run-506 2.44 / 1.01; run-507 2.17 / 0.87; run-508 2.42 / 1.13

[orb_generic] ORB-SLAM3 online  (runs/paper_final/slam-5XXA-generic-online)
  [ok] ORB-SLAM3 online: shape from the exports = runs/paper_final/slam-5XXA-generic-online/shape.json: 8 sweeps
  [ok] ORB-SLAM3 online: same sweeps for absolute and shape: n = 8
  absolute 3.1591 +- 0.1970 (n 8); shape 1.0916 +- 0.2043 (n 8); worst 3.42; frames with a pose 100.0 %
  per sweep abs / shape: run-501 3.29 / 1.01; run-502 3.42 / 1.23; run-503 3.40 / 1.00; run-504 3.19 / 1.47; run-505 2.89 / 1.21; run-506 3.05 / 0.85; run-507 3.02 / 0.89; run-508 3.00 / 1.07

F2 mean, self-made: mean of 5 set means: absolute 7.9203 +- 2.5607; shape 2.6929 +- 0.4487
  [ok] F2 mean, self-made absolute: got 7.92, expected 7.92
  [ok] F2 mean, self-made absolute SD: got 2.56, expected 2.56
  [ok] F2 mean, self-made shape: got 2.69, expected 2.69

F2 mean, oracle: mean of 5 set means: absolute 6.4840 +- 1.8012; shape 3.1739 +- 0.5813
  [ok] F2 mean, oracle absolute: got 6.48, expected 6.48
  [ok] F2 mean, oracle shape: got 3.17, expected 3.17

Classical pipeline on F2 (shape from the stored exports)
  classical, self-made map, F2-new: export absolute 6.4923 +- 2.2097; shape 4.2720 +- 4.0298 (n 8)
  classical, self-made map, F2-small: export absolute 4.2708 +- 0.7942; shape 2.5776 +- 0.7033 (n 4)
  classical, self-made map, F2-large: export absolute 4.9370 +- 0.9367; shape 3.7488 +- 1.1019 (n 4)
  classical, self-made map, F2-subj2: export absolute 7.4070 +- 1.5778; shape 4.3159 +- 1.5884 (n 6)
  classical, self-made map, F2-arm: export absolute 5.5986 +- 1.4186; shape 4.5341 +- 2.3926 (n 4)

classical, self-made map, F2 mean: mean of 5 set means: absolute 5.7411 +- 1.2418; shape 3.8897 +- 0.7881
  classical, tracker-made map, F2-new: export absolute 4.2245 +- 1.0908; shape 3.1011 +- 1.0541 (n 8)
  classical, tracker-made map, F2-small: export absolute 3.3849 +- 0.8870; shape 2.4741 +- 0.7772 (n 4)
  classical, tracker-made map, F2-large: export absolute 4.8537 +- 0.4299; shape 3.3620 +- 1.0162 (n 4)
  classical, tracker-made map, F2-subj2: export absolute 6.3151 +- 1.6459; shape 3.6078 +- 1.2087 (n 6)
  classical, tracker-made map, F2-arm: export absolute 4.9890 +- 1.5763; shape 4.1512 +- 2.1520 (n 4)

classical, tracker-made map, F2 mean: mean of 5 set means: absolute 4.7534 +- 1.0790; shape 3.3392 +- 0.6199

Section 2: oracle runs asked for
  P-ref, both scans in one map: not stored (runs/track-v2-5XXA-both)
  P-rearr1, generic: not stored (runs/track-v2-5XXB-generic)
  P-rearr2, generic: not stored (runs/track-v2-5XXC-generic)
  P-people, generic: not stored (runs/track-v2-5XXD-generic)
  P-empty, generic: not stored (runs/track-v2-5XXE-generic)
  [ok] no oracle run asked for in section 2 is stored except P-ref generic

Section 4: self-mapping cost, unrounded
  P-ref: self 2.262, oracle 1.808, difference 0.453 (of the rounded table values 0.45; text prints 0.45)
  F1-test: self 2.339, oracle 1.855, difference 0.485 (of the rounded table values 0.49; text prints 0.48)
```

CHECK FAILED: none
