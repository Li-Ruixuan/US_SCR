# Ablation table (supp.tex, tab:s_ablation) from runs/

Mean ± SD over sweeps (mean of per-sweep medians, ddof = 1), mm. Absolute: `scr_track.json`; shape: after the best rigid fit of each sweep. Δ = row − reference, paired over the common sweeps, bootstrap 95 % CI (10 000 × `default_rng(0)`), Wilcoxon exact (smallest possible p with n = 5: 0.0625; no p below n = 5). 'ref. lower in' = sweeps where the reference row has the lower error. Written by `tools/paper/table_stats.py`.

| # | Configuration | Data | n | Abs. | Shape | Δ abs. [CI], p, ref. lower in | Δ shape [CI], p | Source (smoothing) |
|---|---|---|---|---|---|---|---|---|
| 0 | Full system | \Ftest{} | 5 | 2.34 ± 0.47 | 1.72 ± 0.35 |  |  | `runs/repro/track-v2map-3XX` (smoothed 2 s) |
| 1 | Scan before the sweeps only | \Ftest{} | 3 | 2.94 ± 0.67 | 2.18 ± 0.41 | +0.87 [+0.50, +1.44], p = –, 3 / 3 | +0.35 [+0.22, +0.53], p = – | `runs/track-v2map-3XX-room301` (smoothed 2 s) |
| 2 | Real-time smoothing | \Ftest{} | 5 | 2.34 ± 0.47 | 1.74 ± 0.36 | -0.00 [-0.02, +0.02], p = 1, 2 / 5 | +0.01 [+0.00, +0.02], p = 0.125 | `runs/repro/track-v2map-3XX` (real time 1 s, delay 0.25 s) |
| 3 | Causal smoothing | \Ftest{} | 5 | 2.42 ± 0.41 | 1.89 ± 0.34 | +0.09 [+0.01, +0.18], p = 0.125, 4 / 5 | +0.16 [+0.06, +0.27], p = 0.0625 | `runs/repro/track-v2map-3XX` (real time 0.25 s, delay 0 s) |
| 4 | No smoothing | \Ftest{} | 5 | 2.50 ± 0.43 | 1.91 ± 0.40 | +0.16 [+0.03, +0.31], p = 0.188, 4 / 5 | +0.19 [+0.15, +0.23], p = 0.0625 | `runs/repro/track-v2map-3XX` (raw) |
| 5 | Without loop closures | \Ftest{} | 5 | 5.76 ± 1.42 | 3.18 ± 0.75 | +3.42 [+2.67, +4.41], p = 0.0625, 5 / 5 | +1.46 [+1.11, +1.81], p = 0.0625 | `runs/repro/track-v2map-3XX-noloops` (smoothed 2 s) |
| 6 | Without correction $\Tcorr$ | \Ftest{} | 5 | 11.49 ± 0.79 | 4.08 ± 2.80 | +9.15 [+8.66, +9.70], p = 0.0625, 5 / 5 | +2.36 [+0.72, +4.62], p = 0.0625 | `runs/repro/track-v2map-3XX-nocalib` (smoothed 2 s) |
| 7 | 20 epochs | \Ftest{} | 5 | 2.52 ± 0.59 | 1.83 ± 0.34 | +0.18 [+0.02, +0.33], p = 0.188, 4 / 5 | +0.11 [+0.05, +0.16], p = 0.125 | `runs/track-abl-3XX-e20` (smoothed 2 s) |
| 8 | 40 epochs | \Ftest{} | 5 | 2.45 ± 0.57 | 1.81 ± 0.33 | +0.11 [-0.01, +0.23], p = 0.312, 4 / 5 | +0.09 [-0.11, +0.28], p = 0.625 | `runs/track-abl-3XX-e40` (smoothed 2 s) |
| 9 | 80 epochs | \Ftest{} | 5 | 2.36 ± 0.59 | 1.72 ± 0.38 | +0.02 [-0.13, +0.17], p = 0.812, 3 / 5 | -0.01 [-0.15, +0.14], p = 1 | `runs/track-abl-3XX-e80` (smoothed 2 s) |
| 10 | PnP instead of Kabsch | \Ftest{} | – | missing | missing | | | none: `scr_anchor.py track` has no PnP option |
| 11 | Geometric augmentation | \Ftest{} | 5 | 3.25 ± 0.55 | 2.10 ± 0.69 | +0.91 [+0.46, +1.40], p = 0.0625, 5 / 5 | +0.37 [+0.07, +0.65], p = 0.188 | `runs/track-abl-3XX-aug` (smoothed 2 s) |
| 12 | Full-resolution input | \Ftest{} | 5 | 2.53 ± 0.51 | 1.72 ± 0.40 | +0.19 [+0.11, +0.27], p = 0.0625, 5 / 5 | -0.01 [-0.11, +0.10], p = 1 | `runs/track-abl-3XX-fullres` (smoothed 2 s) |
| 13 | $\Tcorr$ from \Ftest{} | \Flarge{} | 4 | 9.40 ± 1.62 | 2.05 ± 0.55 |  |  | `runs/track-v2map-4XXC` (smoothed 2 s) |
| 14 | $\Tcorr$ refitted | \Flarge{} | 4 | 7.84 ± 1.23 | 2.17 ± 0.43 | -1.57 [-2.01, -1.30], p = –, 0 / 4 | +0.11 [-0.22, +0.38], p = – | `runs/track-v2map-4XXC-owncalib` (smoothed 2 s) |
| 15 | $\Tcorr$ from \Ftest{} | \Fsubj{} | 6 | 11.54 ± 2.30 | 3.10 ± 1.19 |  |  | `runs/track-v2map-4XXD` (smoothed 2 s) |
| 16 | $\Tcorr$ refitted | \Fsubj{} | 6 | 9.58 ± 2.12 | 3.13 ± 1.29 | -1.96 [-2.53, -1.43], p = 0.0312, 0 / 6 | +0.03 [-0.10, +0.18], p = 1 | `runs/track-v2map-4XXD-owncalib` (smoothed 2 s) |

Per sweep (absolute / shape, mm):

- [0] Full system, \Ftest{}: run-313 2.97 / 1.28; run-314 2.52 / 1.82; run-315 2.10 / 2.07; run-316 1.72 / 1.44; run-317 2.38 / 2.00
- [1] Scan before the sweeps only, \Ftest{}: run-315 3.54 / 2.29; run-316 2.22 / 1.73; run-317 3.07 / 2.53
- [2] Real-time smoothing, \Ftest{}: run-313 2.97 / 1.27; run-314 2.55 / 1.84; run-315 2.07 / 2.09; run-316 1.73 / 1.46; run-317 2.38 / 2.02
- [3] Causal smoothing, \Ftest{}: run-313 3.00 / 1.32; run-314 2.57 / 2.02; run-315 2.08 / 2.10; run-316 1.99 / 1.83; run-317 2.48 / 2.17
- [4] No smoothing, \Ftest{}: run-313 2.96 / 1.42; run-314 2.52 / 2.00; run-315 2.34 / 2.35; run-316 1.87 / 1.60; run-317 2.81 / 2.19
- [5] Without loop closures, \Ftest{}: run-313 6.80 / 2.16; run-314 7.73 / 2.98; run-315 4.71 / 3.91; run-316 4.54 / 2.94; run-317 5.04 / 3.93
- [6] Without correction $\Tcorr$, \Ftest{}: run-313 11.95 / 1.63; run-314 10.86 / 2.42; run-315 11.48 / 3.81; run-316 10.63 / 3.74; run-317 12.56 / 8.82
- [7] 20 epochs, \Ftest{}: run-313 3.30 / 1.42; run-314 2.55 / 2.01; run-315 2.48 / 2.20; run-316 1.63 / 1.53; run-317 2.61 / 1.99
- [8] 40 epochs, \Ftest{}: run-313 3.24 / 1.41; run-314 2.55 / 2.27; run-315 2.03 / 1.87; run-316 1.78 / 1.59; run-317 2.66 / 1.90
- [9] 80 epochs, \Ftest{}: run-313 3.26 / 1.13; run-314 2.50 / 2.06; run-315 1.86 / 1.86; run-316 1.78 / 1.56; run-317 2.39 / 1.97
- [11] Geometric augmentation, \Ftest{}: run-313 3.12 / 1.18; run-314 3.38 / 2.61; run-315 3.91 / 2.65; run-316 2.40 / 1.54; run-317 3.41 / 2.51
- [12] Full-resolution input, \Ftest{}: run-313 3.13 / 1.32; run-314 2.82 / 1.62; run-315 2.38 / 2.10; run-316 1.76 / 1.39; run-317 2.53 / 2.17
- [13] $\Tcorr$ from \Ftest{}, \Flarge{}: run-413 7.89 / 1.24; run-414 11.69 / 2.27; run-415 9.15 / 2.43; run-416 8.89 / 2.27
- [14] $\Tcorr$ refitted, \Flarge{}: run-413 6.46 / 1.70; run-414 9.46 / 1.91; run-415 7.82 / 2.57; run-416 7.62 / 2.49
- [15] $\Tcorr$ from \Ftest{}, \Fsubj{}: run-418 11.84 / 3.03; run-419 11.70 / 2.40; run-420 15.08 / 3.77; run-421 12.16 / 3.51; run-423 8.05 / 4.67; run-424 10.40 / 1.24
- [16] $\Tcorr$ refitted, \Fsubj{}: run-418 10.01 / 3.10; run-419 10.58 / 2.43; run-420 12.61 / 3.56; run-421 8.98 / 3.48; run-423 6.21 / 5.03; run-424 9.08 / 1.17

Notes: 'No smoothing' shape uses the tracked frames only (every 2nd row with a pose); the other rows use every frame of the export. Real time = last 1 s, output 0.25 s later; causal = last 0.25 s, no delay (main.tex). 'Scan before the sweeps only' has n = 3 (run-315 to run-317).
