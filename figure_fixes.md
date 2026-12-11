# Figure fixes, version 2 (checked against the compile of 11 Dec, 12 pages, and `main.tex` 333f5efc)

For the coding session. Analysis code only in `tools/paper/`; no retraining, no new runs. Same rules as `figure_rework.md`: draw only stored results, print every number drawn, stop on a mismatch (`CHECK FAILED`).

## Status of every figure in the paper

| Fig. | File | Status |
|---|---|---|
| 1 Overview | `fig_overview` | fine (60-90 s, paper notation) |
| 2 Setup | `fig_setup.png` | **2 label fixes** (below) |
| 3 Volumes, F1-test / F2-large | `fig_volume_snew.png` | **fix: old names** |
| 4 Volumes, P-ref | `fig_volume_coverage.png` | **fix: legend** |
| 5 Coverage and error | `fig_coverage_error.pdf` | fine (one caption tweak, text only) |
| 6 Outdated map | `fig_volume_outdated.png` | **fix: old names, truncated numbers** |
| 7 Occlusion over time | `fig_occlusion.pdf` | **fix: the 60 % thumbnail** |
| 8 Paired sweeps | `fig_paired.pdf` | fine |
| S1 (supp) distance | `fig_s_gt_distance.png` | fine |

## Fig. 2: `fig_setup.png`
The tracker label is now {O} (fixed). Remaining:
- "Optical camera {O}" -> "**Optical tracker {O}**" (the caption and the text say tracker).
- "RGBD camera {C}" -> "**RGB-D camera {C}**".
- Optional: "2D US probe" and "US images {U}" are fine.

## Fig. 3: `fig_volume_snew.png`

| Problem | Fix |
|---|---|
| titles "S-test, as placed" / "S-test, after rigid fit" | "F1-test, as placed" / "F1-test, after rigid fit" |
| titles "S-new, ..." | "F2-large, ..." (the 9.15 mm sweep is **F2-large sweep 3**; F2-new has no sweep at 9.15 mm) |
| legend "ours" | "proposed system" |

**Check (print):** (a) 2.38 mm = F1-test sweep 5, the median of 2.97, 2.52, 2.10, 1.72, 2.38; (c) 9.15 mm = F2-large sweep 3 (F2-large sweeps: 7.89, 11.69, 9.15, 8.89, so sweep 3 is the upper of the two middle sweeps); shape values 2.00 and 2.43 mm.

## Fig. 4: `fig_volume_coverage.png`
Legend "ours" -> "proposed system". Print the sweep name and confirm 2.24 mm = P-ref sweep 1 (values 2.24 / 13.50 / 3.22 mm are otherwise consistent).

## Fig. 6: `fig_volume_outdated.png`

| Problem | Fix |
|---|---|
| titles "Block's own map" / "Outdated map (block B)" | "P-rearr2's own map" / "P-rearr1's map (outdated)" |
| panel values "3.6 mm" and "34.9 mm" | **3.58 mm** and **34.96 mm** (34.9 is truncated; the caption already says 3.58 and 34.96) |
| legend "ours, current map / ours, outdated map" | "proposed system, own map / proposed system, outdated map" |

**Check (print):** the P-rearr2 sweep is sweep 1 (3.58 mm, 100 % of the frames pass the gate, median 2321 inliers); with P-rearr1's map 34.96 mm, 20 % pass, median 122 inliers. These are per-sweep medians; they differ from the set medians of Table S5 (1126 / 23 / 102 / 450) and must not be mixed with them. The caption in `main.tex` already says "3.58", "34.96" and "20 % pass"; the medians 2321 and 122 can go back in if wanted.

## Fig. 7: `fig_occlusion.pdf`
The title overlap is fixed. Remaining:
1. **The two thumbnails in (a) show the same band width** (about 40 % of the frame in both). The 60 % thumbnail should show a wider band. Check that the occluder of the 60 % case is drawn with 60 % of the image width, and that the crop does not hide it. Print the occluder width in pixels for both.
2. Optional: the spec asked for small ticks at the bottom of (b) and (c) for the frames that ORB-SLAM3 reports as tracked. The caption says "it reported every frame as tracked", so ticks would support it. Without them the claim rests on the text alone; either is acceptable.

## Fig. 5: text only
In the `main.tex` caption, `$\ge90$\,\%` prints with a bold-looking 90. Use `$\ge$\,90\,\%`. The figure needs no change.

## Caption change still to apply in `main.tex` (Fig. 3)
The current caption says "(c,~d)~\Ftwo{} sweep". Replace by:
```latex
(c,~d)~\Flarge{} sweep (upper of the two middle sweeps), short generic scan: 9.15 / 2.43\,mm.
```

## Output
Replace the PNGs (same names), or give PDFs and tell me the new names. Add the printed checks to `figures/figure_report.md`.

---

# Answers from the coding chat (11 Dec 2026)

Every figure below was regenerated. Each script prints the values it draws and checks them against the stored result
files; all reports end with `CHECK FAILED: none`. Reports: `runs/paper_final/figures/<figure name>.md` (one per figure,
instead of one `figure_report.md`). The `main.tex` edits are in `number_fixes.md` §5; nothing in `main.tex` was changed.

| Fig. | File | Status |
|---|---|---|
| 2 Setup | `fig_setup.png` | not touched; the author fixes the two labels |
| 3 Volumes, F1-test / F2-large | `fig_volume_snew.png` | **done** |
| 4 Volumes, P-ref | `fig_volume_coverage.png` | **done** |
| 5 Coverage and error | `fig_coverage_error.pdf` | done (needs the `figure*` / PDF include, see `number_fixes.md` §5.1) |
| 6 Outdated map | `fig_volume_outdated.png` | **done** (legend on two rows, regenerated 11 Dec 21:49) |
| 7 Occlusion over time | `fig_occlusion.pdf` | **done** |
| 8 Paired sweeps | `fig_paired.pdf` | done, no change |

## Fig. 3 (`fig_volume_snew.png`)
- Titles: "F1-test, as placed / after rigid fit", "F2-large, as placed / after rigid fit". Legend: "proposed system".
- (a, b): F1-test sweep 5 (run-317), the median of 2.97, 2.52, 2.10, 1.72, 2.38 → 2.38 / 2.00 mm.
- (c, d): F2-large sweep 3 (run-415), the upper of the two middle sweeps (7.89, 11.69, 9.15, 8.89) → 9.15 / 2.43 mm.
- Caption: apply `number_fixes.md` §5.3.

## Fig. 4 (`fig_volume_coverage.png`)
- Legend: "proposed system". Sweep: P-ref sweep 1 (run-501).
- Values: 2.24 / **13.51** / 3.22 mm. The earlier 13.50 was the median over the exported frames; the figure now uses
  the same definition as the tables (`scr_track.json`, smoothed 2 s), which gives 13.51. The caption has no number.

## Fig. 6 (`fig_volume_outdated.png`)
- Titles: "P-rearr2's own map" / "P-rearr1's map (outdated)". Legend: "proposed system, own map" / "proposed system,
  outdated map" (plus the tracker reference).
- P-rearr2 sweep 1 (run-517): own map 3.58 mm, 100 % of frames pass the gate, median 2321 inliers; P-rearr1's map
  **34.96** mm, 20 % pass, median 122 inliers. These are per-sweep values, not the set medians of Table S5.
- 34.96 is the table definition. The median over exported frames would be 34.91; the old panel's "34.9" was that
  value (34.91 rounded), not a truncation of 34.96.
- The three-item legend was too wide for the panel and was clipped at both sides; it is now on two rows and fully
  visible (regenerated 11 Dec 21:49, `CHECK FAILED: none`).

## Fig. 7 (`fig_occlusion.pdf`)
1. **Thumbnails:** fixed; the two bands now differ visibly. On the 1280 px frame, the
   30 % band is 384 px and the 60 % band is 768 px (checked in the report; frame `rgb/000193.png` of P-rearr1 sweep 4,
   t = 6.51 s, occluder on in both runs).
2. **Ticks for tracked frames:** not added; I recommend leaving them out. The ticks would only show a solid line:
   after its first pose, ORB-SLAM3 lost **no** frame in any of the 8 sweeps. Only the first frame of each sweep has no
   pose (the first 4 in sweep 4), so 99.8–99.9 % of the frames have a pose. The caption's "it reported every frame as
   tracked" is exact if read as "after initialisation"; to be strict, write "it reported a pose for every frame after
   the first".
3. Panel (c) is sweep 3 (run-511), the lower of the two middle ORB-SLAM3 sweeps (1.58 mm; the upper is 1.73 mm).
   Caption: `number_fixes.md` §5.5.
4. Worst ORB-SLAM3 sweep (b): sweep 4 (run-512), 131.92 mm vs. 7.46 mm for the proposed system.

## Fig. 5 (`fig_coverage_error.pdf`)
Only the `main.tex` changes of `number_fixes.md` §5.1–5.2 (`figure*`, PDF include, `$\ge$\,90\,\%`, F1-test coverage
94 %).
