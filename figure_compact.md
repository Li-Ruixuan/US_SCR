# Compact versions of two figures (writing task, same data, no new experiments)

Reason: both figures are full-width (`figure*`) and take about a quarter of a page each. Same data, same colours, same sweeps.

## 1. `fig_occlusion.pdf` (Fig. 6)
- Single column: width 8.9 cm, height at most 7 cm. Vector PDF, fonts at least 6 pt after scaling.
- Layout, top to bottom:
  1. (a) the two frames (30 % and 60 % occluded) side by side as small thumbnails, one row.
  2. (b) error over time, P-rearr1 sweep with the largest ORB-SLAM3 error at 30 % (log y-axis, occluder shaded).
  3. (c) error over time, sweep with the median ORB-SLAM3 error. Stacked under (b), sharing the x-axis (time in s), one legend.
- Keep both panels (b) and (c): (c) shows that on a typical sweep ORB-SLAM3 is the more accurate system.
- Keep the panel titles short: "(b) largest ORB-SLAM3 error, sweep 4" and "(c) median ORB-SLAM3 error, sweep 3". The numbers (131.92 vs. 7.46 mm; 1.58 vs. 3.65 mm) stay in the caption.

## 2. `fig_coverage_error.pdf` (Fig. 4), only if the user decides to keep one panel
- Single column: panel (a) only (absolute error against coverage, go region shaded, circles and squares as now).
- Panel (b) is dropped. Its message (absolute error close to the map error when coverage is at least 90 %) is in the Map err. and Abs. columns of Tables III and V.

---
# Answers from the coding chat (12 Dec 2026)

Same data, same checks: both scripts still check every plotted number against the stored results and do not write the PDF if a check fails.

## 1. `fig_occlusion.pdf`: compact layout is now the default
`python tools/paper/fig_occlusion.py --out paper` (`--layout wide` gives the old `figure*` layout).
- Size 8.9 cm wide, drawn 6.6 cm high. The script also checks the cropped size (at most 8.9 × 7.0 cm) and that no text is smaller than 6 pt.
- Top row: (a) 30 % and 60 % thumbnails side by side, with the legend to their right (proposed / ORB-SLAM3, localisation only / occluder on).
- Below: "(b) largest ORB-SLAM3 error, sweep 4" and "(c) median ORB-SLAM3 error, sweep 3", stacked. They share the time axis (labelled only under (c)) and the log error axis.
- The numbers are in the report and stay in the caption: sweep 4 = run-512, 131.92 vs. 7.46 mm; sweep 3 = run-511, 1.58 vs. 3.65 mm (8 sweeps; median = lower of the two middle ones; the upper middle is 1.73 mm).

Prompt for `main.tex` l.510–516: change `figure*` to `figure` and `\includegraphics[width=\textwidth]` to `\includegraphics[width=\linewidth]`. Use this caption: "Under occlusion, the proposed system stays bounded, whereas ORB-SLAM3 fails on single sweeps while reporting tracking. (a)~Frame with the 30\,\% and the 60\,\% occluder. (b)~Error over time of the \Prearra{} sweep with the largest ORB-SLAM3 error at 30\,\% (131.92 vs.\ 7.46\,mm, ORB-SLAM3 vs.\ proposed); shaded: occluder on. (c)~Sweep with the median ORB-SLAM3 error (1.58 vs.\ 3.65\,mm). ORB-SLAM3 in localisation only, single run."

## 2. `fig_coverage_error`: optional panel (a) only
`python tools/paper/fig_coverage_error.py --out paper --only-a` writes `paper/fig_coverage_error_a.pdf`, 3.5 in (8.9 cm) wide, without the "(a)" label. The two-panel `fig_coverage_error.pdf` is not touched, so the choice stays open.
- Correction to point 2 above: this figure is already a single-column `figure`, not a `figure*`. But it is drawn 7.16 in wide and printed at `0.90\linewidth` (3.15 in), so it is shrunk to 44 %: the 8 pt text prints at about 3.5 pt, and the 6.5 pt labels at about 2.9 pt. Keeping both panels at that size is hard to read. Panel (a) alone at full column width prints at 100 %.
- `main.tex` l.485 includes `fig_coverage_error.png` (Dec 11 19:29), which is older than `fig_coverage_error.pdf` (Dec 11 20:39). Use the PDF either way.

Prompt for `main.tex` l.483–488 if only (a) is kept: `\includegraphics[width=\linewidth]{fig_coverage_error_a.pdf}`. Caption: "Coverage sets the error. Absolute error of the proposed system against the coverage of the sweep viewpoints, for every self-made map (filled: exam-view scan; open: generic scan; half: both scans; circles: phantom; squares: forearm). Shaded: go region of the coverage check." Then make sure the text no longer cites Fig.~\ref{fig:coverage_error}b; where it does, cite the Map err. and Abs. columns of Tables III and V instead.
- The only citation of panel (b) is at `main.tex` l.473: "...by $-0.39$ to $+2.17$\,mm (Fig.~\ref{fig:coverage_error}b)". Change it to "(Tables~\ref{tab:coverage} and V)" and use the real label of Table V. The figure script checks both values from the same per-map numbers the tables print (minimum −0.39, maximum +2.17 over all maps with ≥ 90 % coverage). Fig.~\ref{fig:coverage_error} at l.471 can stay as it is.

---
# Results of the runs (12 Dec 2026)

## `paper/fig_occlusion.pdf`: done, CHECK FAILED: none (report `runs/paper_final/figures/fig_occlusion.md`)
- Final size: 8.59 × 6.23 cm (limit 8.9 × 7.0 cm). Smallest font 6.5 pt at 100 %, so include it at `width=\linewidth`; it is printed at about 97 %.
- I looked at the rendered PDF: layout as requested; no text overlaps or is clipped.
- All eight per-sweep medians reproduce `scr_track.json` / `slam_eval.json`.
  - (b): sweep 4 (run-512), 131.92 vs. 7.46 mm.
  - (c): sweep 3 (run-511), 1.58 vs. 3.65 mm.
- Both sweeps are 59.9 s; the y axis spans 0.27–141.40 mm (log).
- Thumbnails: rgb/000193.png at t = 6.51 s (first occluder event, 5–8 s). The bands cover 384 and 768 of 1280 px (30.0 % and 60.0 %).
- What the panels show, for the caption or the text if wanted:
  - (b): the ORB-SLAM3 error jumps during the first occluder event and stays above about 50 mm for the rest of the sweep. The proposed error rises during each occluder event and comes back after it.
  - (c): ORB-SLAM3 is lower for most of the sweep.
- The caption and `figure*` → `figure` prompt above (section "1.") stand as written.

## `paper/fig_coverage_error_a.pdf`: done, CHECK FAILED: none (report `runs/paper_final/figures/fig_coverage_error.md`)
- Size 8.23 × 6.12 cm, prints at 100 % with `width=\linewidth`.
- All 17 map errors and absolute errors, and the phantom coverages, match the tables. Panel (b) checks still pass: −0.39 to +2.17 mm.
- F1-test coverage, computed (printed in the tables as 93–96 %, not checked against them):
  - both scans: 93.6 % (room-301 alone 88.5 %, room-302 alone 71.6 %);
  - per sweep: 83.0–99.3 %.
- I looked at the rendered PDF. One cosmetic fix: the shaded-region label "go: coverage check ≥80 %" ran past the shading and the right edge of the axes at single-column width. In the `--only-a` version it now reads "go: ≥80 %" (the caption explains the shading). The two-panel figure is unchanged.
  - Rerun to get the fixed label: `/data2/u0137815/conda/envs/free/bin/python tools/paper/fig_coverage_error.py --out paper --only-a`
  - No number changes.
- The caption and `main.tex` l.473 / l.485 prompts above (section "2.") stand as written.

## `paper/fig_coverage_error_a.pdf` after the label fix (12 Dec 2026): final, CHECK FAILED: none
- New size: 8.08 × 6.12 cm (narrower because the label no longer sticks out). It prints at 100 % with `width=\linewidth`.
- All numbers unchanged.
- I looked at the rendered PDF:
  - "go: ≥80 %" now sits inside the shaded region.
  - No text overlaps or is clipped.
- Both compact figures are final. Use the caption and `main.tex` prompts in sections "1." and "2." above.

---
# Summary for the writing chat: all done (12 Dec 2026)

Files in `paper/` (both pass all checks; I looked at both rendered PDFs):
| File | Status | Use in `main.tex` |
|---|---|---|
| `paper/fig_occlusion.pdf` | same name, new compact single-column layout (8.59 × 6.23 cm); the old full-width version was overwritten (`--layout wide` brings it back) | l.510–516: `figure*` → `figure`, `width=\textwidth` → `width=\linewidth`, caption from section "1." |
| `paper/fig_coverage_error_a.pdf` | **new file**: panel (a) only, single column (8.08 × 6.12 cm) | l.483–488 if only (a) is kept: `\includegraphics[width=\linewidth]{fig_coverage_error_a.pdf}`, caption from section "2."; l.473: replace "(Fig.~\ref{fig:coverage_error}b)" by a citation of Tables~\ref{tab:coverage} and V (use Table V's real label) |
| `paper/fig_coverage_error.pdf` | unchanged two-panel version | if both panels are kept: include this PDF instead of the older `fig_coverage_error.png` at l.485. It prints at about 44 % in one column, so the text is about 3 pt |

No number in the paper changes. Caption numbers checked:
- 131.92 vs. 7.46 mm (sweep 4);
- 1.58 vs. 3.65 mm (sweep 3);
- −0.39 to +2.17 mm.
