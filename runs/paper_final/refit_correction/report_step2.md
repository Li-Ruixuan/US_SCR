# Camera correction, step 2: final numbers (tools/paper/refit_step2.py)

Re-scoring of stored results only. New correction: fitted on room-503 (Val-F failed the rule fixed before any test error was seen). Alignment: robust for every map (section A, accepted).

**CHECK FAILED: none.** The ORB-SLAM3 reproduction (section C) recomputes all stored values; four values of the 3XX runs, whose correction is fitted jointly by an optimiser, differ by less than 0.0001 mm from the stored ones (equal at four decimals), which the script's 1e-6 tolerance listed; they are not real differences.

Section A (robust alignment justified, stop rule not triggered): `report_step2_A.md`.


## B. Proposed system, new correction (room-503) and robust alignment: tables for the paper

Absolute and shape error per set: mean ± SD over sweeps (ddof = 1), worst sweep, n; current = the paper's present values (correction from Ref-F1, Kabsch alignment except the Ref-F1 maps). Shape from the 2 s exports.

| Set | Scan | n | absolute, new | shape, new | worst, new | absolute, current | shape, current | worst, current |
|---|---|---|---|---|---|---|---|---|
| Ref-P | exam-view | 8 | 2.04 ± 0.46 | 2.09 ± 0.53 | 2.60 | 2.26 ± 0.38 | 1.90 ± 0.47 | 2.78 |
| Ref-P | generic | 8 | 11.85 ± 1.96 | 3.87 ± 1.41 | 14.76 | 13.57 ± 2.16 | 3.79 ± 1.42 | 16.25 |
| Ref-F1 | exam-view | 5 | 2.37 ± 0.80 | 1.84 ± 0.51 | 3.69 | 2.34 ± 0.47 | 1.72 ± 0.35 | 2.97 |
| Ref-F2 | generic | 8 | 5.75 ± 1.71 | 3.02 ± 1.34 | 8.01 | 5.04 ± 1.51 | 2.94 ± 1.48 | 7.02 |
| Rearr-P1 | exam-view | 8 | 5.06 ± 1.22 | 2.93 ± 1.07 | 7.78 | 4.41 ± 0.92 | 2.81 ± 0.85 | 6.34 |
| Rearr-P1 | generic | 8 | 3.13 ± 0.94 | 2.61 ± 0.98 | 4.93 | 3.35 ± 0.57 | 2.46 ± 0.83 | 4.27 |
| Rearr-P2 | exam-view | 8 | 2.49 ± 1.26 | 1.96 ± 1.07 | 4.95 | 3.09 ± 0.93 | 1.76 ± 0.77 | 5.00 |
| Rearr-P2 | generic | 8 | 3.23 ± 0.87 | 1.77 ± 0.49 | 4.63 | 6.32 ± 0.88 | 1.76 ± 0.46 | 7.42 |
| Rearr-F1 | generic | 4 | 5.91 ± 0.81 | 2.55 ± 0.72 | 6.89 | 6.55 ± 0.79 | 2.40 ± 0.80 | 7.49 |
| Rearr-F2 + second volunteer | generic | 10 | 8.74 ± 2.68 | 2.99 ± 1.10 | 14.05 | 10.69 ± 2.24 | 2.68 ± 1.08 | 15.08 |
| Empty-P | exam-view | 4 | 6.25 ± 1.27 | 2.95 ± 0.73 | 7.73 | 5.86 ± 1.06 | 3.04 ± 0.79 | 7.44 |
| Empty-P | generic | 4 | 4.35 ± 1.66 | 2.78 ± 1.23 | 6.51 | 13.07 ± 1.59 | 2.83 ± 1.15 | 15.05 |
| Arm-P | exam-view | 4 | 1.91 ± 0.61 | 1.64 ± 0.34 | 2.52 | 2.19 ± 0.25 | 1.70 ± 0.21 | 2.47 |
| Arm-P | generic | 4 | 2.09 ± 0.43 | 1.32 ± 0.34 | 2.47 | 5.09 ± 0.48 | 1.28 ± 0.33 | 5.45 |
| Arm-F | generic | 4 | 5.59 ± 2.92 | 3.25 ± 0.54 | 9.74 | 7.07 ± 3.27 | 2.98 ± 0.59 | 11.69 |
| Ref-F1, without loop closures | exam-view | 5 | 5.43 ± 1.53 | 3.14 ± 0.58 | 7.93 | 5.76 ± 1.42 | 3.18 ± 0.75 | 7.73 |
| Ref-F1, full-resolution input | exam-view | 5 | 2.48 ± 0.64 | 1.85 ± 0.41 | 3.51 | 2.53 ± 0.51 | 1.72 ± 0.40 | 3.13 |
| Ref-F1, last 3 sweeps, room-301 only | exam-view | 3 | 3.52 ± 1.11 | 2.47 ± 0.82 | 4.51 | 2.94 ± 0.67 | 2.18 ± 0.41 | 3.54 |
| Ref-F1, last 3 sweeps, both scans | exam-view | 3 | 2.52 ± 1.09 | 2.01 ± 0.53 | 3.69 | 2.07 ± 0.33 | 1.84 ± 0.34 | 2.38 |
| Ref-P, both scans in one map | both | 8 | 2.69 ± 0.52 | 1.84 ± 0.38 | 3.60 | 3.11 ± 0.39 | 1.81 ± 0.38 | 3.67 |
| Rearr-P1, 30 % | exam-view | 8 | 5.78 ± 1.30 | 3.51 ± 0.96 | 8.68 | 5.15 ± 1.14 | 3.38 ± 0.79 | 7.46 |
| Rearr-P1, 60 % | exam-view | 8 | 6.04 ± 1.66 | 4.06 ± 0.95 | 9.85 | 5.25 ± 1.43 | 3.88 ± 0.78 | 8.38 |
| Rearr-P2, 30 % | exam-view | 8 | 2.97 ± 1.47 | 2.47 ± 0.99 | 5.82 | 3.53 ± 1.13 | 2.27 ± 0.75 | 6.03 |
| Rearr-P2, 60 % | exam-view | 8 | 3.45 ± 1.84 | 2.95 ± 1.04 | 7.16 | 3.86 ± 1.28 | 2.80 ± 0.88 | 6.58 |
| Rearr-P2 with Rearr-P1's (generic) map | outdated | 8 | 41.05 ± 22.80 | 29.20 ± 9.30 | 69.04 | 40.70 ± 22.41 | 29.24 ± 9.48 | 67.77 |
| Rearr-P2 with Rearr-P1's map, run-517 | outdated | 1 | 34.10 ± – | 33.66 ± – | 34.10 | 34.96 ± – | 33.86 ± – | 34.96 |
| Arm-F sweep 1 (run-425) | generic | 1 | 3.93 ± – | 3.32 ± – | 3.93 | 5.28 ± – | 3.09 ± – | 5.28 |
| Arm-F sweep 2 (run-426) | generic | 1 | 5.44 ± – | 3.70 ± – | 5.44 | 6.97 ± – | 3.61 ± – | 6.97 |
| Ref-F1, 20 epochs | exam-view | 5 | 2.61 ± 0.79 | 2.11 ± 0.49 | 3.63 | 2.52 ± 0.59 | 1.83 ± 0.34 | 3.30 |
| Ref-F1, 40 epochs | exam-view | 5 | 2.61 ± 0.86 | 1.99 ± 0.48 | 3.91 | 2.45 ± 0.57 | 1.81 ± 0.33 | 3.24 |
| Ref-F1, 80 epochs | exam-view | 5 | 2.44 ± 0.73 | 1.88 ± 0.45 | 3.64 | 2.36 ± 0.59 | 1.72 ± 0.38 | 3.26 |
| Ref-F1, geometric augmentation | exam-view | 5 | 3.43 ± 0.92 | 2.28 ± 0.85 | 4.53 | 3.25 ± 0.55 | 2.10 ± 0.69 | 3.91 |
| Ref-F1, training seed 1 | exam-view | 5 | 2.23 ± 0.72 | 1.83 ± 0.45 | 3.37 | 2.22 ± 0.33 | 1.75 ± 0.37 | 2.49 |
| Ref-F1, training seed 2 | exam-view | 5 | 2.19 ± 0.66 | 1.83 ± 0.43 | 3.32 | 2.25 ± 0.35 | 1.70 ± 0.35 | 2.59 |
| Ref-P, training seed 1 | exam-view | 8 | 2.09 ± 0.56 | 2.13 ± 0.61 | 2.95 | 2.24 ± 0.43 | 1.94 ± 0.50 | 2.84 |
| Ref-P, training seed 2 | exam-view | 8 | 1.99 ± 0.45 | 2.06 ± 0.53 | 2.61 | 2.20 ± 0.37 | 1.89 ± 0.50 | 2.70 |
| Rearr-P1, training seed 1 | exam-view | 8 | 4.77 ± 1.15 | 2.88 ± 1.03 | 7.33 | 4.18 ± 0.86 | 2.83 ± 0.77 | 6.00 |
| Rearr-P1, training seed 2 | exam-view | 8 | 4.60 ± 1.23 | 2.94 ± 1.04 | 7.38 | 3.97 ± 0.86 | 2.85 ± 0.83 | 5.79 |
| Rearr-P2, training seed 1 | exam-view | 8 | 2.53 ± 1.32 | 1.90 ± 1.11 | 4.97 | 3.06 ± 0.93 | 1.71 ± 0.79 | 4.94 |
| Rearr-P2, training seed 2 | exam-view | 8 | 2.65 ± 1.31 | 1.95 ± 1.05 | 5.23 | 3.27 ± 0.93 | 1.80 ± 0.78 | 5.12 |
| Arm-P, training seed 1 | exam-view | 4 | 1.87 ± 0.62 | 1.62 ± 0.36 | 2.46 | 2.16 ± 0.26 | 1.69 ± 0.26 | 2.44 |
| Arm-P, training seed 2 | exam-view | 4 | 1.91 ± 0.60 | 1.65 ± 0.37 | 2.57 | 2.21 ± 0.23 | 1.72 ± 0.21 | 2.51 |
| Empty-P, training seed 1 | exam-view | 4 | 6.76 ± 1.56 | 3.24 ± 0.82 | 8.82 | 6.29 ± 1.36 | 3.34 ± 0.87 | 8.31 |
| Empty-P, training seed 2 | exam-view | 4 | 6.18 ± 1.24 | 3.13 ± 0.72 | 7.68 | 5.86 ± 0.99 | 3.18 ± 0.79 | 7.32 |
| Ref-P, map of room-503 (correction fitted on the same scan) | exam-view (after) | 8 | 2.13 ± 0.74 | 1.84 ± 0.64 | 3.39 | 2.48 ± 0.80 | 1.96 ± 0.64 | 3.96 |
| Rearr-P1 with Ref-P's map | outdated | 8 | 3.74 ± 1.58 | 3.04 ± 0.83 | 7.33 | 4.23 ± 1.40 | 3.00 ± 0.79 | 7.22 |
| Rearr-P2 with Ref-P's map | outdated | 2 | 59.10 ± 37.72 | 47.98 ± 30.81 | 85.77 | 58.72 ± 37.14 | 47.65 ± 30.56 | 84.98 |
| Empty-P with Rearr-P2's map | outdated | 4 | 13.73 ± 4.39 | 14.52 ± 5.89 | 18.26 | 13.61 ± 4.14 | 14.61 ± 6.00 | 18.47 |

Forearm mean over 4 sets (new): absolute 6.50 ± 1.50, shape 2.95 ± 0.29 (mean of the set means ± SD between them).

Forearm mean over 4 sets (current): absolute 7.34 ± 2.39, shape 2.75 ± 0.27 (mean of the set means ± SD between them).

### B2. Ref-F1: absolute and shape without smoothing, real time and causal

| Variant | absolute, new | shape, new | absolute, current | shape, current (recomputed here) |
|---|---|---|---|---|
| no smoothing | 2.54 ± 0.77 | 2.03 ± 0.45 | 2.50 ± 0.43 | 1.91 ± 0.40 |
| real time (1 s, delay 0.25 s) | 2.38 ± 0.77 | 1.83 ± 0.47 | 2.34 ± 0.47 | 1.73 ± 0.36 |
| causal (0.25 s) | 2.29 ± 0.65 | 1.83 ± 0.46 | 2.42 ± 0.41 | 1.83 ± 0.34 |
| smoothed 2 s (check: tracked frames, not the export) | 2.37 ± 0.80 | 1.84 ± 0.51 | 2.34 ± 0.47 | 1.73 ± 0.35 |
Shapes on the tracked frames (every 2nd row with a US image), as the paper's "no smoothing (shape on tracked frames)"; the current column checks the method against the paper's 1.91 (no smoothing), 1.74 (real time) and 1.89 (causal).

### B3. Ref-F1 without camera correction, robust alignment
- robust alignment, no correction: absolute 6.36 ± 1.77, shape 4.08 ± 2.80 (n 5); stored (Kabsch alignment): 11.49 ± 0.79, shape 4.08 ± 2.80

### B5. Statistics (new)
- Spearman, path length (tracker, 1 s smoothing; `runs/paper_final/recompute/sweeps.csv`) against the shape error, 63 sweeps: rho = -0.06, p = 0.624
- Ref-P, exam-view against generic scan, exact two-sided Wilcoxon (new): p = 0.0078 (n 8)
- Ref-P, exam-view against generic scan, exact two-sided Wilcoxon (current): p = 0.0078 (n 8)

### B6. Exam-view against generic scan per sweep (absolute, new / current)

| Set | exam-view better on | mean exam-view | mean generic |
|---|---|---|---|
| Ref-P | 8 / 8 of 8 | 2.04 / 2.26 | 11.85 / 13.57 |
| Rearr-P1 | 0 / 0 of 8 | 5.06 / 4.41 | 3.13 / 3.35 |
| Rearr-P2 | 5 / 8 of 8 | 2.49 / 3.09 | 3.23 / 6.32 |
| Arm-P | 2 / 4 of 4 | 1.91 / 2.19 | 2.09 / 5.09 |
| Empty-P | 1 / 4 of 4 | 6.25 / 5.86 | 4.35 / 13.07 |


## C. ORB-SLAM3

**C1. Stored runs:** the ORB-SLAM3 correction comes from `runs/slam-3XX` (full SLAM of Ref-F1's room-301 + room-302, trajectory refined at shutdown), fitted jointly with the alignment (robust, `align_calib`) on 3XX; every other set takes it fixed (`--cam-calib-from runs/slam-3XX/slam_eval.json`) with a **Kabsch** alignment (`scr_map.align`, the code path for a fixed correction) on its own room-scan frames.

**C2, C3. room-503 map:** `runs/slam-5XXA-after-map` (one ORB-SLAM3 mapping run of the 60 s scan, `rgbd_online` mode slam, settings of the paper's runs; 1796 / 1796 images tracked, one map; sequence `runs/slam-5XXA-after/seq`). Correction fitted jointly with the robust alignment on its refined trajectory: map error 1.68 / 3.31 mm (median / p90; current Ref-F1 map 2.21 / 4.39); correction 7.67 mm, 1.72 deg (current 9.45 mm, 0.61 deg).

Reproduction: the stored ORB-SLAM3 absolute errors of 57 runs are recomputed with the stored correction and alignment: 4 differences.

### C5. Per set (absolute: mean ± SD, worst sweep; shape: mean ± SD), current / new, mm

| Set | Mode / run | n | absolute, current | absolute, new | worst, current / new | shape, current | shape, new |
|---|---|---|---|---|---|---|---|
| 3XX | loc | 5 | 1.85 ± 0.50 | 2.15 ± 0.51 | 2.60 / 3.04 | 1.29 ± 0.57 | 1.35 ± 0.46 |
| 3XX | loc-r2 | 5 | 1.64 ± 0.39 | 2.13 ± 0.44 | 2.15 / 2.89 | 1.24 ± 0.49 | 1.35 ± 0.40 |
| 3XX | loc-r3 | 5 | 1.76 ± 0.59 | 2.23 ± 0.48 | 2.61 / 3.05 | 1.25 ± 0.47 | 1.34 ± 0.40 |
| 3XX | reloc | 5 | 1.74 ± 0.51 | 1.98 ± 0.40 | 2.39 / 2.63 | 1.41 ± 0.55 | 1.47 ± 0.46 |
| 4XXA | loc | 8 | 4.47 ± 1.21 | 2.86 ± 0.92 | 6.37 / 4.60 | 1.44 ± 0.34 | 1.52 ± 0.32 |
| 4XXA | loc-r2 | 8 | 4.01 ± 1.00 | 2.93 ± 0.72 | 5.79 / 4.47 | 1.53 ± 0.30 | 1.63 ± 0.30 |
| 4XXA | loc-r3 | 8 | 4.96 ± 1.30 | 2.98 ± 1.17 | 7.25 / 5.12 | 1.47 ± 0.38 | 1.57 ± 0.37 |
| 4XXA | reloc | 8 | 4.13 ± 0.78 | 2.80 ± 0.53 | 5.53 / 3.41 | 1.57 ± 0.32 | 1.64 ± 0.33 |
| 4XXB | loc | 4 | 3.80 ± 1.03 | 2.51 ± 0.59 | 4.66 / 2.98 | 1.09 ± 0.19 | 1.11 ± 0.17 |
| 4XXB | loc-r2 | 4 | 3.69 ± 1.08 | 2.43 ± 0.57 | 4.43 / 2.74 | 1.18 ± 0.10 | 1.16 ± 0.09 |
| 4XXB | loc-r3 | 4 | 3.46 ± 1.06 | 2.47 ± 0.42 | 4.20 / 2.82 | 1.07 ± 0.15 | 1.08 ± 0.17 |
| 4XXB | reloc | 4 | 3.70 ± 1.03 | 2.77 ± 0.25 | 4.44 / 2.93 | 1.28 ± 0.27 | 1.25 ± 0.27 |
| 4XXC | loc | 4 | 4.91 ± 0.62 | 2.85 ± 0.55 | 5.71 / 3.64 | 1.28 ± 0.35 | 1.29 ± 0.34 |
| 4XXC | loc-r2 | 4 | 4.28 ± 0.71 | 2.36 ± 0.67 | 5.31 / 3.37 | 1.25 ± 0.28 | 1.27 ± 0.28 |
| 4XXC | loc-r3 | 4 | 4.63 ± 0.68 | 2.83 ± 0.63 | 5.63 / 3.76 | 1.24 ± 0.40 | 1.24 ± 0.41 |
| 4XXC | reloc | 4 | 4.94 ± 0.66 | 2.77 ± 0.64 | 5.88 / 3.71 | 1.39 ± 0.43 | 1.42 ± 0.45 |
| 4XXD | loc | 6 | 4.66 ± 0.82 | 2.15 ± 0.69 | 6.01 / 3.40 | 1.60 ± 0.76 | 1.66 ± 0.74 |
| 4XXD | loc-r2 | 6 | 4.67 ± 0.99 | 2.20 ± 0.87 | 6.51 / 3.80 | 1.65 ± 0.89 | 1.73 ± 0.88 |
| 4XXD | loc-r3 | 6 | 4.27 ± 1.01 | 2.21 ± 0.78 | 6.23 / 3.59 | 1.74 ± 0.93 | 1.81 ± 0.92 |
| 4XXD | reloc | 6 | 4.46 ± 0.64 | 2.03 ± 0.77 | 5.59 / 3.19 | 1.43 ± 0.41 | 1.50 ± 0.42 |
| 4XXE | loc | 4 | 24.00 ± 38.42 | 23.43 ± 42.21 | 81.59 / 86.74 | 7.47 ± 10.36 | 7.52 ± 10.42 |
| 4XXE | loc-r2 | 4 | 4.92 ± 1.19 | 2.13 ± 1.17 | 6.65 / 3.86 | 4.90 ± 5.68 | 4.90 ± 5.66 |
| 4XXE | loc-r3 | 4 | 10.15 ± 10.29 | 9.49 ± 13.42 | 25.40 / 29.53 | 8.19 ± 11.52 | 8.24 ± 11.59 |
| 4XXE | reloc | 4 | 5.03 ± 1.24 | 2.02 ± 0.87 | 6.86 / 3.20 | 1.53 ± 0.21 | 1.54 ± 0.28 |
| 5XXA-exam | loc | 8 | 3.79 ± 1.02 | 1.62 ± 0.71 | 5.81 / 3.25 | 1.34 ± 0.33 | 1.29 ± 0.38 |
| 5XXA-exam | loc-r2 | 8 | 3.43 ± 0.92 | 1.43 ± 0.61 | 5.24 / 2.76 | 1.23 ± 0.27 | 1.16 ± 0.34 |
| 5XXA-exam | loc-r3 | 8 | 3.63 ± 0.79 | 1.57 ± 0.58 | 5.11 / 2.91 | 1.17 ± 0.26 | 1.12 ± 0.29 |
| 5XXA-exam | reloc | 8 | 3.90 ± 0.78 | 1.34 ± 0.50 | 5.45 / 2.44 | 1.15 ± 0.27 | 1.09 ± 0.30 |
| 5XXB-exam | loc | 8 | 1.70 ± 0.49 | 1.55 ± 0.49 | 2.76 / 2.64 | 1.18 ± 0.27 | 1.11 ± 0.27 |
| 5XXB-exam | loc-r2 | 8 | 1.66 ± 0.56 | 1.58 ± 0.50 | 2.84 / 2.74 | 1.20 ± 0.31 | 1.13 ± 0.33 |
| 5XXB-exam | loc-r3 | 8 | 1.66 ± 0.55 | 1.56 ± 0.49 | 2.75 / 2.63 | 1.18 ± 0.26 | 1.13 ± 0.28 |
| 5XXB-exam | reloc | 8 | 1.62 ± 0.51 | 1.51 ± 0.49 | 2.69 / 2.62 | 1.20 ± 0.29 | 1.15 ± 0.32 |
| 5XXC-exam | loc | 8 | 2.04 ± 0.13 | 2.12 ± 0.25 | 2.22 / 2.57 | 1.09 ± 0.52 | 1.18 ± 0.52 |
| 5XXC-exam | loc-r2 | 8 | 2.12 ± 0.26 | 2.03 ± 0.25 | 2.49 / 2.52 | 1.13 ± 0.47 | 1.18 ± 0.50 |
| 5XXC-exam | loc-r3 | 8 | 1.82 ± 0.20 | 1.90 ± 0.31 | 2.02 / 2.49 | 1.05 ± 0.48 | 1.10 ± 0.49 |
| 5XXC-exam | reloc | 8 | 2.27 ± 0.25 | 2.25 ± 0.22 | 2.66 / 2.56 | 1.04 ± 0.54 | 1.10 ± 0.55 |
| 5XXD-exam | loc | 4 | 1.58 ± 0.25 | 2.24 ± 0.47 | 1.94 / 2.89 | 1.74 ± 1.17 | 1.79 ± 1.15 |
| 5XXD-exam | loc-r2 | 4 | 1.52 ± 0.10 | 2.10 ± 0.32 | 1.64 / 2.55 | 1.57 ± 0.89 | 1.61 ± 0.89 |
| 5XXD-exam | loc-r3 | 4 | 1.71 ± 0.28 | 2.27 ± 0.43 | 2.11 / 2.87 | 1.48 ± 0.63 | 1.53 ± 0.64 |
| 5XXD-exam | reloc | 4 | 1.64 ± 0.34 | 2.26 ± 0.51 | 2.15 / 2.97 | 1.12 ± 0.18 | 1.18 ± 0.17 |
| 5XXE-exam | loc | 4 | 2.64 ± 1.04 | 2.82 ± 1.10 | 3.80 / 4.19 | 0.98 ± 0.16 | 0.95 ± 0.19 |
| 5XXE-exam | loc-r2 | 4 | 2.81 ± 1.02 | 2.69 ± 1.16 | 3.89 / 4.03 | 0.93 ± 0.16 | 0.91 ± 0.16 |
| 5XXE-exam | loc-r3 | 4 | 2.57 ± 1.02 | 2.59 ± 1.01 | 3.42 / 3.65 | 1.07 ± 0.20 | 1.06 ± 0.25 |
| 5XXE-exam | reloc | 4 | 2.22 ± 0.76 | 2.24 ± 0.81 | 2.87 / 3.06 | 0.93 ± 0.16 | 0.89 ± 0.14 |
| 5XXA-generic | loc | 8 | 2.88 ± 0.45 | 3.51 ± 0.45 | 3.44 / 4.01 | 1.18 ± 0.20 | 1.08 ± 0.23 |
| 5XXA-generic | reloc | 8 | 2.76 ± 0.40 | 2.97 ± 0.43 | 3.32 / 3.59 | 1.16 ± 0.20 | 1.07 ± 0.21 |
| 5XXB-exam-occ30 | loc | 8 | 17.88 ± 46.08 | 17.81 ± 46.16 | 131.92 / 132.06 | 6.17 ± 13.86 | 6.07 ± 13.74 |
| 5XXB-exam-occ30 | reloc | 8 | 1.78 ± 0.51 | 1.70 ± 0.49 | 2.87 / 2.86 | 1.59 ± 0.56 | 1.55 ± 0.55 |
| 5XXB-exam-occ60 | loc | 8 | 3.34 ± 3.95 | 3.31 ± 3.90 | 13.02 / 12.89 | 8.41 ± 9.64 | 8.39 ± 9.63 |
| 5XXB-exam-occ60 | reloc | 8 | 1.83 ± 0.48 | 1.80 ± 0.48 | 2.92 / 2.95 | 1.50 ± 0.24 | 1.46 ± 0.24 |
| 5XXC-exam-occ30 | loc | 8 | 2.46 ± 0.25 | 2.27 ± 0.19 | 2.90 / 2.56 | 1.35 ± 0.44 | 1.43 ± 0.45 |
| 5XXC-exam-occ30 | reloc | 8 | 2.00 ± 0.16 | 2.04 ± 0.33 | 2.24 / 2.72 | 1.30 ± 0.48 | 1.38 ± 0.48 |
| 5XXC-exam-occ60 | loc | 8 | 2.40 ± 0.16 | 2.41 ± 0.22 | 2.74 / 2.74 | 2.21 ± 1.83 | 2.24 ± 1.78 |
| 5XXC-exam-occ60 | reloc | 8 | 1.81 ± 0.25 | 1.95 ± 0.40 | 2.20 / 2.80 | 1.35 ± 0.45 | 1.38 ± 0.43 |
| 5XXB-exam-occ30 | loc-rep1 | 8 | 16.07 ± 40.94 | 16.06 ± 41.01 | 117.38 / 117.55 | 6.12 ± 13.54 | 6.07 ± 13.54 |
| 5XXB-exam-occ60 | loc-rep1 | 8 | 3.58 ± 4.37 | 3.52 ± 4.33 | 14.32 / 14.19 | 6.25 ± 6.30 | 6.18 ± 6.24 |
| 5XXB-exam-occ60 | loc-rep2 | 8 | 2.51 ± 1.73 | 2.40 ± 1.66 | 6.64 / 6.42 | 5.40 ± 6.30 | 5.37 ± 6.26 |

### C5. Forearm mean over 4 sets (Rearr-F2 + second volunteer merged), localisation only, current / new

| Run | with run-426, current | new | without run-426, current | new |
|---|---|---|---|---|
| loc | 9.26 ± 9.83 | 7.81 ± 10.42 | 4.46 ± 0.46 | 2.53 ± 0.23 |
| loc-r2 | 4.28 ± 0.55 | 2.44 ± 0.35 | 4.31 ± 0.59 | 2.48 ± 0.31 |
| loc-r3 | 5.75 ± 3.00 | 4.35 ± 3.44 | 4.48 ± 0.74 | 2.68 ± 0.26 |
| reloc | 4.38 ± 0.59 | 2.48 ± 0.37 | 4.43 ± 0.67 | 2.53 ± 0.30 |

### C5. ORB-SLAM3 against the proposed system over the 63 test sweeps (absolute, 2 s), current / new

Difference = ORB-SLAM3 minus proposed; 95 % bootstrap over sweeps (10 000, seed 0); two-sided Wilcoxon. Current: both with their current correction and alignment; new: both with the room-503 correction and the robust alignment.

| Mode / run | ORB-SLAM3 lower (current / new) | mean difference (current / new) | 95 % CI (current / new) | p (current / new) |
|---|---|---|---|---|
| loc | 49 / 50 of 63 | -0.68 / -1.21 | -2.39 to 2.16 / -3.05 to 1.86 | 8.9e-06 / 4e-08 |
| loc-r2 | 51 / 52 of 63 | -2.04 / -2.63 | -2.68 to -1.44 / -3.29 to -2.02 | 1.1e-07 / 1.1e-09 |
| loc-r3 | 49 / 52 of 63 | -1.63 / -2.12 | -2.48 to -0.64 / -3.06 to -0.95 | 9.8e-06 / 3.6e-08 |
| reloc | 51 / 53 of 63 | -1.95 / -2.65 | -2.61 to -1.32 / -3.32 to -2.03 | 7.7e-07 / 8.6e-10 |

Ref-P exam-view, proposed better than ORB-SLAM3 localisation run 1 on 8 of 8 sweeps (current).

Ref-P exam-view, proposed better than ORB-SLAM3 localisation run 1 on 2 of 8 sweeps (new).

### C5. Arm-F sweeps 1 and 2 (run-425, run-426): absolute / share of images above 10 mm, current / new

| Sweep | run | current | new |
|---|---|---|---|
| run-425 | loc | 4.07 mm, 0 % | 2.01 mm, 0 % |
| run-425 | loc-r2 | 4.47 mm, 0 % | 1.77 mm, 0 % |
| run-425 | loc-r3 | 4.24 mm, 0 % | 2.23 mm, 0 % |
| run-425 | reloc | 4.73 mm, 0 % | 2.14 mm, 0 % |
| run-426 | loc | 81.59 mm, 82 % | 86.74 mm, 82 % |
| run-426 | loc-r2 | 4.60 mm, 27 % | 1.65 mm, 27 % |
| run-426 | loc-r3 | 25.40 mm, 51 % | 29.53 mm, 51 % |
| run-426 | reloc | 4.36 mm, 0 % | 1.40 mm, 0 % |

## D. Figures (new correction, robust alignment)

Files in `runs/paper_final/refit_correction/figures/` (the current figures in `paper/` are not touched). Same size (43 mm, 600 dpi), colours and crop rule as before; only the 10 mm scale bar in the panels.

| Figure | Panel | Sweep | value, new | value, paper at present | rank of its absolute error in the set (new) |
|---|---|---|---|---|---|
| Fig. 3 | (a) as placed | Ref-F1 sweep 5 (run-317) | absolute 3.69 | 2.38 | **5 of 5 (the worst sweep, no longer the median)** |
| Fig. 3 | (b) after the rigid fit | Ref-F1 run-317 | shape 2.57 | 2.00 | |
| Fig. 3 | (c) as placed | Rearr-F2 sweep 3 (run-415) | absolute 7.13 | 9.15 | upper middle of 4 (as before) |
| Fig. 3 | (d) after the rigid fit | Rearr-F2 run-415 | shape 2.43 | 2.43 | |
| Fig. 4 | own map | Rearr-P2 sweep 1 (run-517) | absolute 3.07 (100 % pass the gate, median 2321 inliers) | 3.58 | |
| Fig. 4 | outdated map of Rearr-P1 | Rearr-P2 run-517 | absolute 34.10 (20 % pass, median 122 inliers) | 34.96 | |

Ref-F1 run-317 is now the worst of the five Ref-F1 sweeps, so the caption cannot call it the median sweep any more: either keep it and say "the sweep with the largest error", or choose the new median sweep. The Fig. 3 panels are being drawn again with the views of the current figure (side view for (a, b), B-mode plane for (c, d)); the first export used the automatic view, which changed for (a, b). The values above do not depend on the view.
