# Supplement numbers (tools/paper/supp_numbers.py)

Read only. Every item first reproduces a printed number from the same file; CHECK FAILED or SOURCE MISSING stops the item. Paste the LaTeX below; full values in `supp_numbers.json`.

| id | check | expected | got | n | sources | note |
|---|---|---|---|---|---|---|
| G1 | ok | {"rho_1s": {"F1-test": "-0.09", "P-rearr2": "+0.11", "P-people": "+0.06", "P-empty": "+0.30"}, "paper_means_2s": {"F1-test": "2.34", "F2-new": "5.04", "F2-small": "6.55", "F2-large": "9.40", "F2-subj2": "11.54", "F2-arm": "7.07", "P-ref": "2.26", "P-rearr1": "4.41", "P-rearr2": "3.09", "P-people": " ... | {"rho_1s": {"F1-test": "-0.09", "P-rearr2": "+0.11", "P-people": "+0.06", "P-empty": "+0.30"}, "means_2s": {"F1-test": "2.34", "F2-new": "5.04", "F2-small": "6.55", "F2-large": "9.40", "F2-subj2": "11.54", "F2-arm": "7.07", "P-ref": "2.26", "P-rearr1": "4.41", "P-rearr2": "3.09", "P-people": "2.19", ... | 13 | `/data2/u0137815/US_SCR/runs/polaris-check.md`<br>`/data2/u0137815/US_SCR/runs/polaris-track.md`<br>`runs/repro/track-v2map-3XX`<br>`runs/track-v2map-4XXA`<br>`runs/track-v2map-4XXB`<br>`runs/track-v2map-4XXC` ... | 2 s window. Distance = marker origin along the tracker axis (the tracker volume starts at about 0.95 m). All runs = the 11 headline runs and P-ref, scan after the sweeps, P-rearr1, generic scan (the runs of runs/polaris-track.md that are not headline runs). The printed -0.23 of supp.tex is P-rearr1 with the generic scan at 1 s. Median distance and tracker noise per dataset are from the raw tracker stream of all recordings (runs/polaris-check.md, column 'noise US image mm'). |
| G2a | ok | {"s1-base-2XX PnP": "15.8 / 31.3", "s1-2XX PnP": "6.3", "s1-e60-2XX PnP": "5.4", "s1-e120-2XX PnP": "5.1", "s3-full-2XX PnP": "7.3 / 14.5", "s1-e120-2XX Kabsch": "3.4 / 8.7"} | {"s1-base-2XX PnP": "15.82 / 31.25", "s1-2XX PnP": "6.27 / 13.14", "s1-e60-2XX PnP": "5.44 / 11.29", "s1-e120-2XX PnP": "5.10 / 11.35", "s3-full-2XX PnP": "7.25 / 14.45", "s1-e120-2XX Kabsch": "3.40 / 8.72"} | 6 | `runs/s1-base-2XX/eval_train_2XX_run-205+run-211/scr_eval.json`<br>`runs/s1-base-2XX/config.json`<br>`git 27adf4c3~1:runs/s1-2XX/eval_train_2XX_run-205+run-211/scr_eval.json`<br>`git 27adf4c3~1:runs/s1-2XX/config.json`<br>`git 27adf4c3~1:runs/s1-e60-2XX/eval_train_2XX_run-205+run-211/scr_eval.json`<br>`git 27adf4c3~1:runs/s1-e60-2XX/config.json` ... | medians are the mean of the per-sweep medians (the printed 6.3 / 5.4 / 7.3 are this, not the pooled median); p90 pooled over all frames. Three runs (s1-2XX, s1-e60-2XX, s3-full-2XX) are read from git (27adf4c3~1). |
| G2b | ok | F1-val oracle 2 s = 3.35 (supp l. 163) | 3.35 | 17 | `runs/track-2XX/scr_track.json` | checkpoint runs/bigclean-2XX/best.pt; no camera correction (oracle map) |
| G3 | ok | {"A14d": "3.6", "A16": "2.0", "B1": "1.8--4.5", "B2": "2.7--6.0", "B3": "2.8; 6.6", "B4a": "1.8; 6.0", "B4b": "15.3; 49.0", "B5": "2.6; 5.3", "B8": "5.6; 2.0", "B9": "5.9; 3.7", "B10": "8.6; 3.3", "B11": "5.3; 5.0", "C1A": "15.1", "C1B": "11.3", "C1C": "8.9", "C1D": "12.7", "C1E": "12.9", "C1v": "37 ... | {"A14d": "3.58", "A16": "1.95", "B1": "1.81--4.52", "B2": "2.66--5.98", "B3": "2.76; 6.62", "B4a": "1.84; 6.02", "B4b": "", "B5": "2.64; 5.34", "B8": "5.99; 1.96", "B9": "5.89; 3.69", "B10": "8.64; 3.33", "B11": "5.29; 5.00", "C1A": "15.09", "C1B": "11.28", "C1C": "8.89", "C1D": "12.74", "C1E": "12. ... | 47 | `tools/paper/two_decimals.py (rows imported)`<br>`Li et al. 2024`<br>`rgbd-us (RPR anchor network)`<br>`runs/li-repro-M2/li_repro_eval.json`<br>`runs/map-4XX{A,B,C}/map.json`<br>`runs/map-5XXA-after/map.json` ... | totals DIFF 4, external 2, ok 41. DIFF = the printed value is not the new one rounded; the row note says why. Rows: B8 DIFF; D4 DIFF; D5 DIFF; S5b DIFF |
| G4 | ok | {"rows": 63, "F1-test loc": "1.85", "F2 loc": "8.37", "F1-test": "2.34", "F2-new": "5.04", "F2-small": "6.55", "F2-large": "9.40", "F2-subj2": "11.54", "F2-arm": "7.07", "P-ref": "2.26", "P-rearr1": "4.41", "P-rearr2": "3.09", "P-people": "2.19", "P-empty": "5.86"} | {"rows": 63, "F1-test loc": "1.85", "F2 loc": "8.37", "F1-test": "2.34", "F2-new": "5.04", "F2-small": "6.55", "F2-large": "9.40", "F2-subj2": "11.54", "F2-arm": "7.07", "P-ref": "2.26", "P-rearr1": "4.41", "P-rearr2": "3.09", "P-people": "2.19", "P-empty": "5.86"} | 63 | `runs/paper_final/numbers/persweep_orbslam.tex`<br>`runs/paper_final/numbers/persweep_orbslam.csv` | copied unchanged. It is a full longtable environment (2 s window for all columns). supp.tex does not load longtable: add \usepackage{longtable}. Put the caption after \begin{longtable}{...} and end it with \\. |
| P1 | ok | the 24 cells of the spec | all equal | 24 | `runs/paper_final/numbers/missing_numbers.json (M11)` | 2 s window for every column; ORB-SLAM3 single runs; 'Full SLAM, online poses' = as tracked |
| P2 | ok | {"e4-a-on-b": "100 / 1126", "e4-a-on-c": "5 / 23", "e4-b-on-c": "18 / 102", "e4-c-on-e": "56 / 450"} | {"e4-a-on-b": "100 / 1126", "e4-a-on-c": "5 / 23", "e4-b-on-c": "18 / 102", "e4-c-on-e": "56 / 450"} | 4 | `runs/paper/check/check.json`<br>`runs/paper_final/numbers/scene_change.json` | Passed = share of sweep frames passing the 400-inlier gate before smoothing (check.json 'posed_raw'); the median inliers are over all sweep frames of the set. Changed = share of the sweep-view surface more than 20 mm from the earlier scan (scene_change.json), as an integer. The per-sweep values in the error cell are rounded to two decimals in check.json; their unrounded values are in two_decimals_supp.md, row S3a. Cov.: SOURCE MISSING, kept as printed. |

## G1

| run | group | headline | frames | median distance (m) | Spearman rho | mean error (mm) |
|---|---|---|---|---|---|---|
| F1-test | F1-test | yes | 2054 | 0.93 | -0.09 | 2.34 |
| F2-new | F2 | yes | 5163 | 0.88 | +0.16 | 5.04 |
| F2-small | F2 | yes | 2299 | 0.83 | +0.31 | 6.55 |
| F2-large | F2 | yes | 2299 | 0.85 | +0.23 | 9.40 |
| F2-subj2 | F2 | yes | 3459 | 0.94 | +0.44 | 11.54 |
| F2-arm | F2 | yes | 2289 | 0.91 | +0.65 | 7.07 |
| P-ref | Phantom | yes | 7145 | 0.90 | +0.11 | 2.26 |
| P-rearr1 | Phantom | yes | 7103 | 0.92 | +0.19 | 4.41 |
| P-rearr2 | Phantom | yes | 7094 | 0.91 | +0.11 | 3.09 |
| P-people | Phantom | yes | 3559 | 0.89 | +0.06 | 2.19 |
| P-empty | Phantom | yes | 3343 | 0.91 | +0.30 | 5.86 |
| P-ref, scan after the sweeps | Phantom | no | 7145 | 0.90 | +0.22 | 2.48 |
| P-rearr1, generic scan | Phantom | no | 7103 | 0.92 | -0.23 | 3.35 |

```latex
% median_distance: 0.93 / 0.88 / 0.90\,m
% tracker_noise: 0.24 / 0.25 / 0.12\,mm
% rho_range_all_runs: $-0.23$ to ${+}0.65$
% rho_range_headline_runs: $-0.09$ to ${+}0.65$
% per_run:
%   F1-test: $\rho=-0.09$, 2054 frames, median distance 0.93\,m
%   F2-new: $\rho=+0.16$, 5163 frames, median distance 0.88\,m
%   F2-small: $\rho=+0.31$, 2299 frames, median distance 0.83\,m
%   F2-large: $\rho=+0.23$, 2299 frames, median distance 0.85\,m
%   F2-subj2: $\rho=+0.44$, 3459 frames, median distance 0.94\,m
%   F2-arm: $\rho=+0.65$, 2289 frames, median distance 0.91\,m
%   P-ref: $\rho=+0.11$, 7145 frames, median distance 0.90\,m
%   P-rearr1: $\rho=+0.19$, 7103 frames, median distance 0.92\,m
%   P-rearr2: $\rho=+0.11$, 7094 frames, median distance 0.91\,m
%   P-people: $\rho=+0.06$, 3559 frames, median distance 0.89\,m
%   P-empty: $\rho=+0.30$, 3343 frames, median distance 0.91\,m
%   P-ref, scan after the sweeps: $\rho=+0.22$, 7145 frames, median distance 0.90\,m
%   P-rearr1, generic scan: $\rho=-0.23$, 7103 frames, median distance 0.92\,m
```

## G2a

```latex
% generated by tools/paper/supp_numbers.py (G2); F1-val, oracle map, anchors once per 30 rows (77 frames, 2 sweeps); median = mean of the per-sweep medians, p90 over all frames
\begin{tabular}{@{}lcccc@{}}
\toprule
Model & Input & Solver & Epochs & Anchor error, median / p90 (mm)\\
\midrule
First recipe & $360\times640$ & PnP & 15 & 15.82 / 31.25\\
Fixed recipe & $360\times640$ & PnP & 30 & 6.27 / 13.14\\
Fixed recipe & $360\times640$ & PnP & 60 & 5.44 / 11.29\\
Fixed recipe & $360\times640$ & PnP & 120 & 5.10 / 11.35\\
Fixed recipe, full resolution & $720\times1280$ & PnP & 30 & 7.25 / 14.45\\
Fixed recipe & $360\times640$ & Kabsch & 120 & 3.40 / 8.72\\
\bottomrule
\end{tabular}
```

## G2b

```latex
% generated by tools/paper/supp_numbers.py (G2); F1-val, oracle map (runs/track-2XX), 2 sweeps; error = mean over sweeps of the median US-image error; jitter = mean change of the error over 8 rows
\begin{tabular}{@{}lccc@{}}
\toprule
Smoothing & Window, delay (s) & Error (mm) & Jitter (mm)\\
\midrule
none & -- & 3.59 & 2.72\\
offline & 0.25 & 3.36 & 1.96\\
offline & 0.5 & 3.40 & 2.03\\
offline & 1 & 3.39 & 1.56\\
offline & 2 & 3.35 & 1.20\\
causal & 0.25, 0 & 3.26 & 1.82\\
causal & 0.5, 0 & 3.44 & 2.33\\
causal & 1, 0 & 3.44 & 1.89\\
causal & 2, 0 & 3.54 & 1.59\\
real time & 0.25, 0.25 & 3.61 & 2.01\\
real time & 0.5, 0.25 & 3.33 & 1.34\\
real time & 1, 0.25 & 3.32 & 1.30\\
real time & 2, 0.25 & 3.37 & 1.19\\
real time & 0.25, 0.5 & 5.21 & 2.80\\
real time & 0.5, 0.5 & 3.43 & 2.41\\
real time & 1, 0.5 & 3.31 & 1.13\\
real time & 2, 0.5 & 3.30 & 1.15\\
\bottomrule
\end{tabular}
```

## G3

| row | new LaTeX |
|---|---|
| A14d | 3.58 |
| A16 | 1.95 |
| B1 | 1.81--4.52 |
| B2 | 2.66--5.98 |
| B3 | 2.76; 6.62 |
| B4a | 1.84; 6.02 |
| B5 | 2.64; 5.34 |
| B8 | 5.99; 1.96 |
| B9 | 5.89; 3.69 |
| B10 | 8.64; 3.33 |
| B11 | 5.29; 5.00 |
| C1A | 15.09 |
| C1B | 11.28 |
| C1C | 8.89 |
| C1D | 12.74 |
| C1E | 12.93 |
| C1v | 36.98; 9.77 |
| C1t | 9.43 |
| C3A | 4.99 |
| C3B | 5.75 |
| C3C | 5.94 |
| C3D | 9.63 |
| C3E | 6.55 |
| C4 | 4.24; 4.15 |
| C5 | 2.98 |
| C5t | 3.12 |
| C5A | 4.24 |
| C5B | 3.41 |
| C5C | 4.90 |
| C5D | 6.32 |
| C5E | 4.95 |
| C7B | 5.46 |
| C7C | 21.07 |
| C7D | 18.87 |
| C7E | 10.18 |
| C6a | 21.36 |
| D1 | 40.70 |
| D1b | 58.72 |
| D2 | 13.61; 46.42 |
| D4 | 81.59; 4.60; 25.40 |
| D5 | 24.00; 4.92; 10.15 |
| D6 | 5.03 |
| S3a | 32.46; 84.98 |
| S5a | 4.90 |
| S5b | 13.89 |

## G4

```latex
\caption{Per-sweep US-image error (mm, median per sweep, 2\,s smoothing) and share of frames with a pose (\%) of the proposed system and of ORB-SLAM3 in three modes: full SLAM (trajectory refined at shutdown), localisation only (run 1) and each frame relocalised.}
```

## P1

```latex
\begin{table*}[!tb]
  \caption{Occlusion by a synthetic occluder, all ORB-SLAM3 modes (phantom, exam-view scan): absolute error, mean (worst sweep) / shape error (mm, lower is better), 2\,s smoothing. ORB-SLAM3 values are single runs.}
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

## P2

```latex
    \Prearra{} & \Pref{}'s & 12 & 91 & 100 & 1126 & 4.23 / 3.00\\
    \Prearrb{} & \Pref{}'s & 45 & 84 & 5 & 23 & 58.72 (2 of 8 sweeps posed: 32.46 and 84.98)\\
    \Prearrb{} & \Prearra{}'s & 46 & 94 & 18 & 102 & 40.70\\
    \Pempty{} & \Prearrb{}'s & 8 & 96 & 56 & 450 & 13.61 (90th percentile 46.42)\\
```
