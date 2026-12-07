# Two decimals for every error in the paper (3 Dec. 2026, revised)

**Rule.** Every error in mm is printed with two decimals in the abstract, the text, the tables and the figure captions.
- Counts, percentages, minutes, angles and design parameters keep their own format. Design parameters include the 0.4 mm grid and the 0.1–2 m depth range.
- Exceptions, kept as printed and named in the text if needed:
  - published values of other papers (Li et al. 22.8 mm);
  - values whose per-sweep source is not in this repository (section 4).
- Nothing is retyped by hand: every new value comes from one script run, with the LaTeX string ready to paste.

**Scope.** Writing session only.
- No change to method code or to existing analysis scripts.
- New code only in `tools/paper/two_decimals.py`; it imports the readers of `tools/coverage_error.py` and `tools/us_analysis.py`.
- No training, no ORB-SLAM3 run. Existing runs only.

## 0. Status (3 Dec. 2026, 12:04): run finished, output checked

`runs/paper_final/numbers/two_decimals.md` and `.json` are written. They are identical to the test run: 73 rows, 61 ok, 7 DIFF, 4 external, 1 no source, no ERROR. They are ready for the writing session, with the points below.

**`main.tex` was edited after the table was made** (uncommitted, about 26 lines). Already applied: the new abstract, Table II with an Oracle column instead of Seeds, the Results A oracle sentences, the strict protocol on the same sweeps, and "Passed" instead of "Posed".
- **Line numbers have moved.** The "where" column gives line numbers from before these edits, now off by about one line. Every printed value except those below is still in `main.tex` / `supp.tex`, so search for the printed value, not the line number.
- **B6b, B6c no longer apply:** "11.1 to 6.4 on F2" and "15.8 to 5.1" were removed from Results B. The edit list (`paper_runs.md` 5.7) said to move them to the supplement, but they are not in `supp.tex` either. If they are dropped on purpose, skip these rows. If they move to the supplement, use 11.05 → 6.43 and 15.82 → 5.10.
- **R1 is already applied:** the abstract says "2.19--3.09 mm".
- **R2:** the abstract now says "the shape error of the compounded volume within 2.00 mm". The four furnished-room sets give 1.70--1.90 mm (row R2). Write "1.70--1.90 mm" rather than a bound the data do not reach.
- **The two-decimal pass is still to do for every other row:** map errors in Tables II–IV and S2 (e.g. 2.65, 2.41, 2.17, 4.32, 1.96), anchors, systems, and so on.

**The seven DIFFs** (details and reasons in section 5):

| Row | Where | Printed | New | What to write |
|---|---|---|---|---|
| D3 | Fig. 6 caption | 3.6; 34.9 | 3.58; 34.96 | 3.58 and 34.96 (34.9 was truncated) |
| D7 | Results E, Discussion: F2-arm arm sweep, proposed | 6.9 | 6.97 | 6.97 (truncated) |
| D4 | Results E, Discussion, supp "Repeated runs": ORB-SLAM3 arm sweep, three runs | 81.5; 4.65; 28.2 | 81.59; 4.60; 25.40 | the 2 s values; the printed ones are from the 1 s runs |
| D5 | supp "Repeated runs": F2-arm set means | 24.0; 5.0; 10.9 | 24.00; 4.92; 10.15 | same |
| D6 | supp "Repeated runs": "with each frame relocalised it gave 5.03 mm" | 5.03 | sweep 4.36, set mean 5.03 | "4.36\,mm (set mean 5.03\,mm)" |
| C3m | Table V, S4, Results F: hybrid F2 mean | 6.54 | 6.57 | 6.57; "slightly better on the F2 mean (6.48 vs.\ 6.57)" still holds |
| B8 | supp coverage section: F2-new anchors with earlier sweeps | 5.6 → 2.0 | 5.99 → 1.96 | 5.99 → 1.96, or drop the sentence (design study) |
| B7 | Results B, camera correction | 1.8 mm; 0.05°; 2.9 mm | 1.88; 0.04; 2.86–2.93 | "differed by 1.88\,mm in translation and $0.04^\circ$ in rotation; scene-point error 2.86--2.93\,mm" |

**Still open (section 6, item 1):** the text compares on F1-val (hybrid 4.24, classical 4.15, SCR 3.35), but Table V has no F1-val column. Decide whether those sentences stay.

## 1. Command (repo root, conda env `usrgbd` or `free`, plain `python`, about 1 min)

```
python tools/paper/two_decimals.py --out runs/paper_final/numbers/two_decimals.md --check
```

- Writes `two_decimals.md` and `two_decimals.json` (the json has unrounded values and every note).
- Shows a progress bar over the rows.
- With `--check` it also prints every `DIFF` and `ERROR` row on screen.
- `--check` compares the new value with the printed one **at the printed precision**: each number of a range or list separately, in order.
- A `DIFF` is never rounded back. It means the printed number was wrong or came from another protocol; the note of the row says which.
- Send `two_decimals.md` to the writing session.

## 2. Output (one row per number or group of numbers)

`id | where | quantity | printed now | new value (LaTeX, two decimals) | unrounded | source | n | status | note`

| Status | Meaning | Writing session |
|---|---|---|
| ok | the printed value is the new one rounded | paste the new value |
| DIFF | it is not | decide from the note (section 5) |
| external | no per-sweep source in this repository | keep as printed |
| no source | the run was removed | keep as printed or drop the sentence |
| ERROR | the reader failed | tell me |

## 3. What the script reads

Same conventions as `paper_runs.py`:
- tracks: mean of per-sweep medians, 2 s window;
- shape from the 2 s exports;
- SD with ddof = 1.

| Group | Rows | Source | Definition |
|---|---|---|---|
| A. Map error | A1–A16 | `runs/map-*/map.json`, field `final` (pose-graph stage; there is no `map_report.json`) | camera position `pos_mm_median`; scene points at 1 m `view_mm_median` (A12); 1 s motion `rel1s_mm_median` (A13) |
| R. Ranges | R1, R2 | `track-v2map-5XX{A,C,D}-exam`, `repro/track-v2map-3XX` | min / max of the set means, absolute and shape: "2.2–3.1 (shape 1.7–1.9)" in the abstract and l. 446 |
| B. Anchors | B1–B11 | `runs/*/eval_*/scr_eval.json` (`scr_anchor.py eval`); `runs/sys-classical-*/anchor_eval_*.json` | mean of per-sweep medians, as in summary 4.2. B1–B3: per-frame coverage from `coverage_error.frame_coverage`, then medians, unrounded. B8, B10: median over frames, as in summary 4.3 |
| C. Systems | C1–C7 | `runs/shape-final.json` (odometry only); `runs/sys-v2r-*` (hybrid), `runs/sys-classical-r-*`, `-3XX-room301`, `-final-2XX`, `-pool-*` (classical) | mean over sweeps of the US-image median, pose graph (`pgo`); F2 = mean of the 5 set means |
| C6 | C6a, C6b | `runs/li-repro-M2/li_repro_eval.json` | mean accumulated error over 45 scans; 22.8 is the published value |
| D. Scene changes, F2-arm | D1–D7 | `track-v2map-5XXC-oldA/-oldB`, `5XXE-oldC`, `5XXC-exam`, `4XXE`; `runs/paper_final/slam-4XXE-*/slam_eval.json` (2 s) | figure sweep = run-517; arm sweep = run-426; D2 90th percentile = mean of per-sweep p90 |

**Notes on the sources:**
- **A10 (P-people generic):** P-people has no map of its own. It uses P-rearr2's maps, so A10 = A9, and the script has no separate A10 row.
- **A14d:** F2 mean map error over the 5 sets; F2-subj2 and F2-arm use F2-large's map.
- **A16:** P-ref scanned after the sweeps (l. 518, supp l. 137). It was missing from the first plan.
- **C6:** in the first plan the labels were the wrong way round. 21.4 is the reproduced value, 22.8 the published one; the paper has it right.

## 4. Not recomputed (status external / no source)

| id | Value | Why |
|---|---|---|
| A15 | joint refinement 8.4 to 8.9 (l. 602) | run removed (2 Nov., earlier code); keep or drop the sentence |
| B4b | pose-regression anchors 15.3; 49.0 | rgbd-us, no per-frame file here |
| C2 | pose-regression system 8.5; 43.6; 30.0; 41.3; 57.8; 48.3; 44.2 (Table V, S4) | rgbd-us `note_RPR.md`: "the export was removed" |
| C6b | Li et al. published 22.8 | published value |
| E1 | calibration error 3.5 mm at the board corners (l. 322) | calibration session, not in `runs/`; add a second decimal only if the calibration log has it |

## 5. Result: 61 ok, 7 DIFF, 4 external, 1 no source

All map errors, ranges, coverage anchors, odometry, classical and hybrid per set, pooled classical, Li et al. and scene-change values reproduce. Examples of the new values:
- **Map errors:** 2.65, 2.41, 2.17, 4.32, 1.96, 6.46, 3.45, 10.90; F2 4.82, 2.99, 3.36, mean 3.58.
- **Ranges:** 2.19–3.09 (shape 1.70–1.90).
- **Anchors:** 1.81–4.52, 2.66–5.98, pooled 2.76 / 6.62.
- **Systems:** classical strict 2.98, hybrid F1-test 2.57.

The seven DIFFs, for the writing session:

| id | Printed | Recomputed | Reading |
|---|---|---|---|
| D3 | Fig. 6: 3.6; 34.9 | 3.58; 34.96 | 34.96 rounds to 35.0: 34.9 was truncated. Use 34.96 |
| D7 | F2-arm arm sweep, proposed 6.9 (l. 531, 610) | 6.97 | 6.92–6.97 at every window: truncated. Use 6.97 |
| D4 | ORB-SLAM3 arm sweep, three runs: 81.5; 4.65; 28.2 (l. 531, 615; supp l. 241) | 81.59; 4.60; 25.40 at 2 s | The printed values are the original **1 s** runs (`runs/slam-4XXE-loc*`: 81.54, 4.65, 28.24). All other ORB-SLAM3 values are at 2 s, so use 81.59, 4.60, 25.40 |
| D5 | set means 24.0; 5.0; 10.9 (supp l. 241) | 24.00; 4.92; 10.15 at 2 s | same: printed = 1 s |
| D6 | "with each frame relocalised it gave 5.03 mm" | set mean 5.03 (ok) | 5.03 is the **set mean**; the arm sweep itself gave 4.36 at 2 s. Fix the wording, e.g. "4.36 mm (set mean 5.03)" |
| C3m | hybrid F2 mean 6.54 (Table V, S4; l. 585) | 6.57 (mean of set means; 6.56 over the 26 sweeps) | not reproduced by the current files. The per-set values (4.99, 5.75, 5.94, 9.63, 6.55) all round to the printed ones. Use 6.57. Then "slightly better on the F2 mean (6.48 vs. 6.57)" still holds |
| B8 | F2-new anchors, room scans 5.6 → with earlier sweeps 2.0 (supp l. 131) | 5.99 → 1.96 | 2.0 reproduces; no file gives the 5.6 (same sweeps, same model: median 5.99, mean of sweep medians 5.29). Use 5.99 → 1.96 (median over frames, like the rest of that sentence), or drop the sentence (D3: design study) |
| B7 | Tcorr: the two F1-test fits agree within 1.8 mm and 0.05°; scene-point error 2.9 mm (l. 467) | 1.88; 0.04; 2.93 / 2.86 | Computed as the difference of the translation norms and of the angles. The per-scan transforms are not stored, so the "1.8" (maybe the norm of the translation difference) cannot be checked. Suggest: "differed by 1.88 mm in translation and 0.04° in rotation; scene-point error 2.86–2.93 mm" |

## 6. Other points found while checking

1. **F1-val in the text:** the text (l. 585, 587; supp l. 161, 163) still compares on F1-val (hybrid 4.24, classical 4.15, SCR 3.35), but Table V no longer has an F1-val column. Decide whether these sentences stay. If yes, use the two-decimal values of row C4.
2. **The 58.7 (row D1b):** it is the mean of only 2 of 8 sweeps. Write it as "2 of 8 sweeps posed" (`paper_runs.md` 5.9), not as 58.72.
3. **Design studies (B6, B8–B11):** these old values (v1 or first recipe, PnP) reproduce at two decimals: 5.10 → 3.40, 11.05 → 6.43, 15.82, classical 5.89 → 3.69, 8.64 → 3.33, 5.29 → 5.00. Under D3 they belong in the supplement.
4. **Values that already had two decimals were not re-listed:** all track means, shapes and Table S5 SCR rows. `paper_runs.py --check` covers them.

## 7. What the writing session does afterwards

- Replace every `ok` value with its "new value" column, in `main.tex` and `supp.tex`, including tables, figure captions and the abstract.
- Settle each `DIFF` with section 5, and section 6 item 1.
- Then check that no error in mm is left with one decimal (a search for `\d+\.\d\\,mm` and one-decimal table cells). The exceptions are the rows of section 4, and parameters, counts, percentages, minutes and angles.
