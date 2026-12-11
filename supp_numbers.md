# Spec: numbers for the supplement (`supp.tex`)

For the coding session. Writing is finished for these items; only numbers, one figure and one table file are missing.

**Command (repo root, conda env `usrgbd`, plain `python`):**

```
python tools/paper/supp_numbers.py --out runs/paper_final/numbers --check
```

## 1. Rules

- **Read only.** Use existing results in `runs/`. No training, no mapping, no ORB-SLAM3 run, no change to method code or to existing scripts. New code only in `tools/paper/supp_numbers.py`.
- **Reproduce before you report.** For every item, first recompute a number that is already printed in `main.tex` from the same file. If it does not match at the printed precision, write `CHECK FAILED` with both values and stop that item.
- **If a source file does not exist, stop and report it.** Do not recompute from poses.
- **Format.** Every error in mm has two decimals. Counts and percentages are integers. Use the paper names (P-ref, F1-test, ...), never repo codes. Give every value as a LaTeX string ready to paste.
- **Windows.** 2 s smoothing for the proposed system, as in the paper. State the window of every ORB-SLAM3 number.

## 2. Status of every open point in `supp.tex`

| Point | Numbers exist? | Where | What to do |
|---|---|---|---|
| `\tbd` per-sweep ORB-SLAM3 table (S6) | **Yes** (63 rows, check passed) | `runs/paper_final/numbers/persweep_orbslam.{csv,tex}` (item M8) | G4: copy and check only |
| `\tbd` error against marker distance (S5) | **No** (item M10 "not run") | partial: `runs/polaris-track.md` | **G1: generate** |
| Settings chosen on F1-val (not in the supplement) | Partly (item M5) | `summary.md` Sec. 4.1, configs from git | **G2: generate** |
| One-decimal and outdated values in `supp.tex` | Partly | `two_decimals.md` (73 rows, supplement rows missing) | **G3: add rows** |
| Occlusion, all ORB-SLAM3 modes | **Yes** | `missing_numbers.json`, item M11 | P1: paste-ready table below |
| Table S3: passed share and median inliers | **Yes** | `paper_runs.md`, Sec. 5.9 | P2: paste-ready rows below |

## 3. Items to generate

### G1 – Error against marker distance (supplement S5)
- **Compute:** per run, the per-frame tracking error (5 US-image points, one alignment per session, 2 s window) against the distance of the probe marker to the tracker, in bands of 50 mm (as in `runs/polaris-track.md`). Runs: F1-test, all five F2 blocks, P-ref, P-rearr1, P-rearr2, P-people, P-empty (exam-view scans). Also report per run: n frames, median distance, Spearman rho (two decimals).
- **Check:** median distances 0.93 / 0.88 / 0.90 m (F1-test / F2 / phantom); Spearman per run for the runs in `polaris-track.md` (F1-test -0.09, P-rearr2 +0.11, P-people +0.06, P-empty +0.30).
- **Decision to report, not to take:** `supp.tex` says the correlation lies between -0.23 and +0.30. The low end is P-rearr1 with the generic scan, which is not a headline run. Give both ranges (all runs; headline runs only: -0.09 to +0.30) and say which runs enter each.
- **Also report:** the tracker noise at the US image per dataset (0.24 / 0.25 / 0.12 mm) with its source file, so the sentence in S5 has one.
- **Output:** `fig_s_gt_distance.png` (paper figure style, one panel per dataset group, error bands against distance) and `gt_distance.json` with the LaTeX strings.

### G2 – Settings chosen on F1-val (supplement S1, new table)
- **Why:** `main.tex` says the tracking settings and the smoothing windows were chosen on F1-val; the supplement has no table for it.
- **Compute (existing runs only):** a table of the F1-val design studies with the oracle map. Rows from item M5: first recipe (15 epochs), fixed recipe (30), 60 and 120 epochs, full-resolution input (720x1280), PnP against Kabsch at 120 epochs. Columns: input size, solver, epochs, anchor median / p90 (mm).
- **Check:** 15.8 / 31.3, 6.3, 7.3 / 14.5, 5.4, 5.1, 3.4 / 8.7 (the printed values; they become two decimals in the output).
- **Smoothing windows:** if a per-window result file exists (error against delay for offline, real-time and causal), add a second table. If none exists, report this and stop; do not recompute.
- **Output:** `f1val_settings.tex` (booktabs, paper names, two decimals) and `f1val_settings.json`.

### G3 – Two decimals for the supplement
- **What:** add the rows below to `tools/paper/two_decimals.py` (same output format as `two_decimals.md`), so that every value comes from one run. Do not retype anything.
- **Rows** (line numbers of the current `supp.tex`; printed value, and the new value where `two_decimals.md` already has it):

| Where | Printed | New |
|---|---|---|
| S1 text, strict protocol, classical pipeline | 3.0 | 2.98 |
| Table S2, "Map err." column | 2.7, 6.5, 2.0, 4.8, 3.0, 3.4, 3.4, 3.4, 3.6 | from the map-error files (main has 2.65, 6.46, 1.96) |
| S2 text, frame level | 2.8 / 6.6; 1.8--4.5 / 2.7--6.0 | 2.76 / 6.62; 1.81--4.52 / 2.66--5.98 |
| S2 text, F2-new anchors with earlier sweeps | 5.6 to 2.0; 5.9 to 3.7; 8.6 to 3.3; 5.3 to 5.0 | 5.99 to 1.96 (others from the run) |
| S3 text and Table S3 | 58.7; 40.7; 13.6; 46.4 | 58.7 needs its source (mean of two sweeps); 40.70; 13.61; 46.42 |
| S4 text | 1.8 vs 15.3; 6.0 vs 49.0; 2.6; 5.3; 4.2; 2.6; 6.54; 3.1; 4.2 | 1.84; 6.02; 2.64; 5.34; 4.24 / 4.15; 2.57; **6.57**; 3.11 |
| Table S4, all one-decimal cells | rows 1, 2, 3, 4 | from the per-set files; hybrid F2 mean **6.57** (not 6.54) |
| Table S5, all one-decimal cells | 3.4, 4.9, 6.3, 5.0, 5.5, 21.1, 18.9, 10.2 | from the per-set files |
| S6 text, ORB-SLAM3 repeated runs | 81.5, 4.65, 28.2; 24.0, 5.0, 10.9; 5.03 | 81.59, 4.60, 25.40; 24.00, 4.92, 10.15; "4.36 (set mean 5.03)" |

- **Keep as printed** (external values): Li et al. 21.4 and 22.8 mm; pose-regression 15.3 and 49.0 (name them as external, as in `main.tex`).
- **Check:** `--check` compares at the printed precision and prints every DIFF.

### G4 – Per-sweep ORB-SLAM3 table (supplement S6)
- **Do not recompute.** Copy `persweep_orbslam.tex` from `runs/paper_final/numbers/`. Check that (a) it has 63 rows, (b) the column means per set reproduce the paper's means, (c) it uses paper names, and (d) it is a `longtable` body. `supp.tex` needs `\usepackage{longtable}`; it is not loaded now.
- **Modes in the table:** full SLAM (refined poses), localisation only (run 1) and each frame relocalised. Say so in its caption.

## 4. Paste-ready (numbers already exist; no code)

### P1 – Occlusion, all ORB-SLAM3 modes (new Table in S1 or S6)
Source: `missing_numbers.json`, item M11; 2 s window; ORB-SLAM3 single runs. The values for the proposed system and for localisation only match Table 3 of `main.tex`; 38.65 and 2.92 match the Results text.

```latex
\begin{table*}[!tb]
  \caption{Occlusion by a synthetic occluder, all ORB-SLAM3 modes (phantom, exam-view scan): absolute error, mean (worst sweep) / shape error (mm, lower is better). ORB-SLAM3 values are single runs.}
  \label{tab:s_occlusion}
  \centering
  \scriptsize
  \setlength{\tabcolsep}{4pt}
  \begin{tabular}{@{}llcccc@{}}
    \toprule
    Set & Occluder & Proposed & Full SLAM, online poses & Localisation only & Each frame relocalised\\
    \midrule
    \Prearra{} & none & 4.41 (6.34) / 2.81 & 1.79 (3.00) / 1.22 & 1.70 (2.76) / 1.18 & 1.62 (2.69) / 1.20\\
     & 30\,\% & 5.15 (7.46) / 3.38 & 1.76 (2.87) / 1.45 & 17.88 (131.92) / 6.17 & 1.78 (2.87) / 1.59\\
     & 60\,\% & 5.25 (8.38) / 3.88 & 6.89 (38.65) / 7.41 & 3.34 (13.02) / 8.41 & 1.83 (2.92) / 1.50\\
    \Prearrb{} & none & 3.09 (5.00) / 1.76 & 1.66 (2.02) / 1.08 & 2.04 (2.22) / 1.09 & 2.27 (2.66) / 1.04\\
     & 30\,\% & 3.53 (6.03) / 2.27 & 2.11 (2.57) / 1.15 & 2.46 (2.90) / 1.35 & 2.00 (2.24) / 1.30\\
     & 60\,\% & 3.86 (6.58) / 2.80 & 2.66 (3.29) / 1.82 & 2.40 (2.74) / 2.21 & 1.81 (2.20) / 1.35\\
    \bottomrule
  \end{tabular}
\end{table*}
```

### P2 – Table S3, passed share and median inliers
Source: `paper_runs.md`, Sec. 5.9. "Passed": share of sweep frames passing the 400-inlier gate before smoothing. The median is over all sweep frames of the set. Current maps: 1371--2213.

| Set | Map | Changed (%) | Cov. (%) | Passed (%) | Median inliers | Error |
|---|---|---|---|---|---|---|
| P-rearr1 | P-ref's | 11.7 | 91 | 100 | 1126 | 4.23 / 3.00 |
| P-rearr2 | P-ref's | 44.5 | 84 | 5 | 23 | 58.7 (2 of 8 sweeps posed) |
| P-rearr2 | P-rearr1's | 45.7 | 94 | 18 | 102 | 40.70 |
| P-empty | P-rearr2's | 8.3 | 96 | 56 | 450 | 13.61 (90th percentile 46.42) |

The "58.7" is the mean of two sweeps (32.5 and 85.0); G3 must give its two-decimal value.

## 5. Output

`runs/paper_final/numbers/` gets `supp_numbers.json` (one entry per item: `id`, `value(s)`, `n`, `check_expected`, `check_got`, `check_ok`, `source_files`, `latex`), `supp_numbers_report.md` (the same as a table, for pasting into the chat), `fig_s_gt_distance.png`, `f1val_settings.tex` and the updated `two_decimals.md`.
