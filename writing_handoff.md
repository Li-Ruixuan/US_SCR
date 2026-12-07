# Paper handoff: everything for revising the TBME paper

Updated 7 Dec. 2026. This is the **single file** for the writing session: rules, claims, edit list, numbers that
differ, checks and commands. It replaces `paper_runs.md`, `two_decimals_plan.md`, `rerun_plan.md` and
`tools/paper/writing_brief.md`, which were merged here and removed (all in git at commit `b2ddc1d8`:
`git show b2ddc1d8:<file>`). Long-term project record: `summary.md` (results), `note.md` (working notes), `README.md`.

Nothing in `paper/main.tex` or `paper/supp.tex` was changed by this file. Line numbers refer to an earlier
`main.tex`: search for the quoted text. Figure 1 is already updated in `paper/` (`fig_overview.png`,
`fig_overview.pdf`); only its text edits remain (section 2, item 5.15).

Contents: 0. Rules and framing. 1. What the paper claims. 2. Decisions and edit list. 3. Printed numbers that differ
at two decimals. 4. Checks, commands and files. Appendix 1: size of the room changes. Appendix 2: two-decimal check.

## 0. Rules and framing for the writing session

**Rules**
- Write and edit the paper only. Do not change code, run experiments or regenerate data. No git commits or pushes;
  give the user the git commands instead, and never stage `note.md`.
- Heavy jobs run on the training PC: give plain foreground `python ...` commands.
- Every number comes from the draft, the code or a result file in `runs/`. Never invent or round a number to make a
  sentence work; a missing value stays a red placeholder (`\NUMQ{...}`).
- `paper/` is the Overleaf folder: the .tex, cls/sty, bib, logo and the final figures only, flat. Figure sources,
  scripts and notes go in `tools/paper/`.
- Overleaf (pdfLaTeX) is the reference for layout and page count; a local tectonic build runs longer.

**Framing (decided, do not re-argue)**
- Not a better ORB-SLAM3: a different, data-driven solution. ORB-SLAM3 is the honest reference and is more accurate
  like for like. Never write that we "beat", "outperform" or "rival" it.
- What we offer instead: per-frame localisation with no tracking state; a bounded error under occlusion; detectable
  failures (coverage check, median-inlier check); no external hardware during the exam; explicit operating
  conditions, turned into a room-scan protocol.
- The main finding is coverage: the room scan must cover the examination views. This is a limit of scene coordinate
  regression, not of self-mapping (the oracle map fails too).
- Placement versus shape: the tracker-free error is mostly a placement of the whole sweep; the shape is preserved.

**Names and conventions (as in the current `main.tex`)**
- Sets: `\Fval`, `\Ftest` (F1), `\Fnew`, `\Fsmall`, `\Flarge`, `\Fsubj`, `\Farm` (F2); `\Pref`, `\Prearra`,
  `\Prearrb`, `\Ppeople`, `\Pempty` (phantom). Repo codes: 3XX = F1, 4XXA–E = F2-new … F2-arm,
  5XXA–E = P-ref … P-empty. Never put run numbers or folder names in the paper.
- ORB-SLAM3 modes: `\fullslam`, `\loconly`, `\reloc`.
- Maps: self-made (ours), oracle (same network on tracker poses), exam-view vs generic scan, outdated, strict protocol.
- Errors at the US image (5 points): median per sweep, then mean ± SD over sweeps, written "absolute / shape".
- Notation: `\Tf{A}{B}` = ᴬ**T**_B (pose of B in A); frames W, C, Ĉ, U, M, O; `\Tcorr`; **S** = diag(s, s, 1, 1),
  s = 0.23 mm/px; n_t inlier count, gate 400; **y** for one cell, **Ŷ** for the map.
- Style: British spelling; plain factual sentences; `2.34\,mm`, ranges with `--`; booktabs; no marketing words;
  each claim names its set and mode.

## 1. What the paper claims

The paper asks **when a probe-mounted RGB-D camera alone is good enough for freehand 3D US**. It does not claim to beat other trackers or ORB-SLAM3. The experiments support four claims:

1. With a room scan that covers the exam views, the error is bounded (E1), and each part of the method is needed (E2).
2. Coverage, not mapping, sets the error: an uncovering scan moves the volume but keeps its shape (E3).
3. Failures are bounded or detectable: an outdated map by the median inlier count (E4), occlusion with a bounded error (E5).
4. The per-frame approach fails differently from SLAM, and its place among other trackers is shown (E6).

Goal of this step: one protocol for every number (2 s window, same error definition, same sweeps per comparison), each number traceable to its folder. Report what comes out; if a claim no longer holds, change the claim, not the run. Old runs are never overwritten; new runs go to `runs/paper/`.

## 2. Decisions and edit list

### 2.1 Decisions

| # | Decision |
|---|---|
| D1 | Check everything first; rerun only blocks that fail the check |
| D2 | Baselines (classical, pose regression, hybrid, odometry, US-only, pooled) kept as they are |
| D3 | F1-val design studies stay in the supplement, as "settings chosen on F1-val" |
| D4 | Oracle map for every phantom set: **new training** (job `oracle-phantom`) |
| D5 | ORB-SLAM3 frozen, no new runs |
| D6 | **No seed test.** The writing session removes the seed results from the paper (section 5) |

### 2.2 Edit list (apply in `main.tex` / `supp.tex`; items numbered 5.x)

Line numbers are those of `paper/main.tex` and `paper/supp.tex` on 2 Dec. 2026 (before any edit). Items are in paper order. Every value below was recomputed from the runs (section 4, `runs/paper/check/check.md`). Each item says **why**, **where** and **what**; the wording is a proposal.

#### 5.1 New result to absorb first: oracle map on every phantom set

Job `oracle-phantom` (2 Dec.): 120 epochs each, same arguments as the P-ref oracle; every frame posed. 2 s window; cost = self-made minus oracle, per sweep, 95 % bootstrap CI, Wilcoxon exact.

| Set | n | Oracle abs. ± SD / shape | Self-made abs. ± SD / shape | Cost [95 % CI] | Oracle lower in | p |
|---|---|---|---|---|---|---|
| P-ref | 8 | 1.81 / 1.67 | 2.26 ± 0.38 / 1.90 | +0.45 [+0.17, +0.72] | 6 / 8 | 0.055 |
| P-rearr1 | 8 | 2.83 ± 0.55 / 2.55 | 4.41 ± 0.92 / 2.81 | +1.59 [+1.26, +2.05] | 8 / 8 | 0.0078 |
| P-rearr2 | 8 | 1.60 ± 0.58 / 1.38 | 3.09 ± 0.93 / 1.76 | +1.49 [+0.95, +2.17] | 8 / 8 | 0.0078 |
| P-people (P-rearr2's model) | 4 | 2.59 ± 0.40 / 1.47 | 2.19 ± 0.25 / 1.70 | −0.40 [−0.60, −0.20] | 0 / 4 | – (n = 4) |
| P-empty | 4 | 3.43 ± 0.58 / 2.83 | 5.86 ± 1.06 / 3.04 | +2.43 [+2.13, +2.92] | 4 / 4 | – (n = 4) |
| Phantom, mean of 5 sets | 5 | **2.45 ± 0.75 / 1.98** | **3.56 ± 1.57 / 2.24** | **+1.11** | | |
| F1-test | 5 | 1.85 / 1.57 | 2.34 ± 0.47 / 1.72 | +0.48 [+0.19, +0.91] | 5 / 5 | 0.0625 |

What it means:
- **"Self-mapping cost 0.3–0.5 mm over the oracle map" is no longer true.** It came from P-ref (0.45) and F1-test (0.48), the only sets that had an oracle. On P-rearr1, P-rearr2 and P-empty the cost is 1.5–2.4 mm, on every sweep; phantom mean 1.1 mm.
- **The cost is mostly placement, not shape:** shape cost 0.2–0.4 mm per set (2.24 vs 1.98), absolute cost 1.1 mm. This supports claim 2 (map errors move the volume, they keep its shape).
- **P-people:** the oracle model is worse than the self-made one on all 4 sweeps (2.59 vs 2.19), although on P-rearr2 itself it is better (1.60 vs 3.09). With the oracle, people moving raised the error by 1.0 mm (1.60 → 2.59); with the self-made map it did not. No cause in the data: report as observed.

#### 5.2 Abstract (main l. 63)

- **Why:** oracle claim (5.1); "2.2–3.1 mm" is the self-made range of P-ref, P-rearr2, P-people, F1-test, still correct.
- **Old:** "the error was 2.2--3.1\,mm (shape 1.7--1.9\,mm), 0.3--0.5\,mm above the same network trained on tracker poses; in an emptied room it was 5.86\,mm."
- **New (proposal):** "the error was 2.2--3.1\,mm (shape 1.7--1.9\,mm); the same network trained on tracker poses reached 1.6--2.6\,mm, so self-mapping mainly displaced the volume. In an emptied room the error was 5.86\,mm."
  (Oracle on the same four sets: 1.81, 1.60, 2.59, 1.85 → 1.6–2.6 mm.)

#### 5.3 Sec. III-C Datasets and Protocol (main l. 377)

- **Why:** D6, no seed test.
- **Delete:** "Seed spread was measured with three training seeds on \Ftest{} and on every phantom set."
- **Do not touch** the *seed frame* of self-mapping (l. 120, 189, 221, 299: "seed frame", "Seed: define {W}", "seed window"). It is a method term, not a training seed.

#### 5.4 Sec. III-D Experiment Design (main l. 382, 384)

- **l. 382, Exp. 1:** "The results are compared with the \emph{oracle map} ..." stays; it now holds for every phantom set and F1-test.
- **l. 384, Exp. 2.** Why: the ablations are now on F1-test with the self-made map, not on F1-val with the oracle map.
  - **Old:** "The tracking settings are varied on \Fval{} with the oracle map: training length, PnP instead of Kabsch, geometric augmentation, input resolution and smoothing."
  - **New (proposal):** "The tracking settings, chosen on \Fval{} (supplementary material), are varied on \Ftest{} with the self-made map: training length, geometric augmentation, input resolution and smoothing."
  - PnP: Table S1 has no PnP row on F1-test (no run). Either drop PnP from this list or keep it as an F1-val design result in the supplement (5.8).

#### 5.5 Table II `tab:test` (main l. 416–432)

- **Why:** D6 removes the Seeds column; the oracle values (5.1) fit in its place.
- **Caption:** replace "; seeds: absolute error over three training seeds." with "; oracle: the same network trained on tracker poses, absolute / shape error."
- **Header:** `Seeds` → `Oracle`.
- **Column values (abs / shape):**
  - P-ref 1.81 / 1.67
  - P-rearr1 2.83 / 2.55
  - P-rearr2 1.60 / 1.38
  - P-people 2.59 / 1.47
  - P-empty 3.43 / 2.83
  - F1-test 1.85 / 1.57
- Optional: a "Phantom mean" row with 3.56 ± 1.57 / 2.24 and oracle 2.45 ± 0.75 / 1.98.
- Alternative: drop the column and put the oracle values in Table S2 only (5.13). Either way they must appear somewhere.

#### 5.6 Results A, accuracy (main l. 446, 448, 450)

**l. 446.**
- **Old:** "On \Pref{}, the oracle map reached 1.81 / 1.67\,mm (Table~S2)."
- **New:** "With the oracle map, the five phantom sets reached 1.81, 2.83, 1.60, 2.59 and 3.43\,mm (shape 1.38--2.83\,mm; Table~\ref{tab:test})."

**l. 446, last sentence.**
- **Old:** "Thus, with a covering scan in a furnished room (\Pref{}, \Prearrb{}, \Ppeople{} and \Ftest{}), the error was 2.2--3.1\,mm, and self-mapping cost 0.3--0.5\,mm over the oracle map."
- **New (proposal):** "Thus, with a covering scan in a furnished room (\Pref{}, \Prearrb{}, \Ppeople{} and \Ftest{}), the error was 2.2--3.1\,mm. Self-mapping cost 0.45 and 0.48\,mm over the oracle map on \Pref{} and \Ftest{}, and 1.5--2.4\,mm on \Prearra{}, \Prearrb{} and \Pempty{} (phantom mean 3.56 vs.\ 2.45\,mm), mostly as a displacement: the shape error rose by only 0.2--0.4\,mm. With people moving (\Ppeople{}), the oracle map was 0.40\,mm worse than the self-made map on all 4 sweeps."

**l. 448: delete the whole paragraph.**
- It holds the seed sentences (D6).
- Its last training-length sentence ("On \Pref{}, training for 20, 40, 80 and 120 epochs gave 2.53, 2.31, 2.34 and 2.26\,mm") duplicates Results B (5.7).
- If that sentence is wanted, keep it in the supplement only (5.12).

**l. 450, strict protocol.**
- **Why:** 2.94 (n = 3) must be compared with the full system on the same 3 sweeps (Table S1 row: 2.07 ± 0.33 / 1.84).
- **Old:** "Under the strict protocol, the \Ftest{} error was 2.94\,mm, compared with 2.98\,mm for the oracle map and 3.0\,mm for the classical pipeline."
- **New:** "Under the strict protocol, the \Ftest{} error on the 3 sweeps recorded after the room-301 scan was 2.94\,mm, compared with 2.07\,mm for the full system on the same sweeps, 2.98\,mm for the oracle map and 3.0\,mm for the classical pipeline."
- Check that the "3 sweeps" description matches Sec. III-C.

#### 5.7 Results B, ablation (main l. 465)

- **Training length:** keep the F1-test sentence as it is ("flat from 80 epochs"). It is now the only training-length statement in the main text (5.6 deletes the P-ref one).
- **Move to the supplement.** These are F1-val / F2 design studies with the oracle map (D3), not F1-test ablations:
  > "With the oracle map, Kabsch with the measured depth instead of PnP reduced the anchor error from 5.1 to 3.4\,mm on \Fval{} and from 11.1 to 6.4\,mm on \Ftwo{}, and 120 instead of 15 epochs, with a larger head and clean labels, from 15.8 to 5.1\,mm."

  Main text at most: "Settings chosen on \Fval{} with the oracle map are given in the supplementary material."
- **Smoothing.**
  - **Old:** "On \Ftest{}, smoothing reduced the jitter from 1.67 to 0.93\,mm and the tracking error from 2.03 to 1.85\,mm."
  - Those are oracle-map values; the self-made values are in Table S1.
  - **New:** "On \Ftest{}, smoothing reduced the jitter from 1.60 to 0.90\,mm and the error from 2.50 / 1.91 to 2.34 / 1.72\,mm (Table~S1)." (Self-made jitter over 8 rows, raw 1.60 and 2 s 0.90, from `runs/repro/track-v2map-3XX/scr_track.json`; 0.90 is the value already in Results A.)
- **Last sentence:** "Thus, longer training helped little beyond 80 epochs, geometric augmentation and full resolution did not help ..." is fine.

#### 5.8 Results C, coverage (main l. 496, 498)

- **l. 496:** fine. Table S2 now also holds every phantom oracle (5.13).
- **l. 489, Table III, P-empty generic: 13.08 → 13.07.** 13.08 was the shape script's absolute error, which uses every exported frame; all other absolute errors come from the tracking output (13.073).
- **l. 498, "first 20, 40 and 60 s":** there is no 60 s run; 1.85 mm is the full scans (about 56 s each).
  - **Old:** "Using only the first 20, 40 and 60\,s of each \Ftest{} scan gave 3.00, 2.03 and 1.85\,mm, respectively"
  - **New:** "Using only the first 20 and 40\,s of each \Ftest{} scan gave 3.00 and 2.03\,mm, against 1.85\,mm with the full scans (about 60\,s)"
  - These three values are with the oracle map: add "with the oracle map" if not obvious from context.
  - Same fix in the supplement wherever "60 s" appears with these values.
- **Table I (main l. 354), "Forearm, exam-view room scans, 2.0–3.0 min":** the F1-test scans are 2 × about 56 s ≈ 1.9 min in total. Check the range against the data sheet.
  - The abstract says "1–2 min" for the room scan.
  - Make Table I, abstract and Limitations ("30 min of self-mapping and 13–40 min of training") consistent.

#### 5.9 Results D, scene changes (main l. 518) and Table S3 (supp l. 140–155)

- **l. 518, "People moving in the background (\Ppeople{}, 2.19\,mm) ... did not increase the error."** True for the self-made map (P-rearr2's map: 3.09 on P-rearr2, 2.19 on P-people). With the oracle map it did increase: 1.60 → 2.59 mm, 4 / 4 sweeps above P-rearr2's mean. Proposal: add "with the self-made map; with the oracle map the error rose from 1.60 to 2.59\,mm".
- **"\Pref{}'s map on \Prearrb{} gave 58.7\,mm with 21\,\% of the frames posed":** only 2 of 8 sweeps got any pose; 58.7 is the mean of those 2 (32.5, 85.0); 5 % of frames passed the gate. New: "\Pref{}'s map on \Prearrb{} posed only 2 of 8 sweeps (5\,\% of the frames passed the inlier gate; median 23 inliers)".
- **"Posed" must be defined.** In the paper it is the share after smoothing, which carries poses across frames that failed the gate. Recommended: report the share passing the gate, as the occlusion text already does (87–100 %).

  | Case | Passing the gate | After smoothing (paper's "posed") | Median inliers |
  |---|---|---|---|
  | P-ref's map on P-rearr1 | 100 % | 100 % | 1126 |
  | P-ref's map on P-rearr2 | 5 % (2 of 8 sweeps posed) | 21 % | 23 |
  | P-rearr1's map on P-rearr2 | 18 % | 96 % | 102 |
  | P-rearr2's map on P-empty | 56 % | 100 % | 450 |

  - Text: "\Prearra{}'s map on \Prearrb{} gave 40.7\,mm with 18\,\% of the frames passing the gate (96\,\% after smoothing)".
  - Table S3 rows: "58.7 (2 of 8 sweeps; 5\,\% passed)", "40.7 (18\,\% passed)", "13.6 (56\,\% passed; 90th percentile 46.4)".
  - Caption: "Passed: share of the sweep frames passing the inlier gate."
- **P-people** appears in E1 (Table II) and here; name it once as the "people moving" condition, refer back here.

#### 5.10 Discussion and Conclusion (main l. 595–630)

- **l. 598** is a commented-out paragraph; no change needed. If it is restored, its "2.2–3.1 mm" sentence needs no change, but it must not add the 0.3–0.5 mm claim.
- **l. 604–606, Coverage Sets the Accuracy:** "With perfect labels, a scan that missed the examination views still gave 10.93\,mm instead of 1.81\,mm" is correct. Proposal, one added sentence: "Self-mapping itself added 0.5--2.4\,mm over perfect labels, mostly as a displacement of the sweep (shape +0.2--0.4\,mm)." It fits the next paragraph ("the error is mostly a placement of the whole sweep").
- **Limitations (l. 617) and Conclusion (l. 624+):** search for "seed", "0.3", "oracle", "tracker poses". None was found in the current text apart from the items above; re-check after editing.

#### 5.11 Supplement: section title and seeds (supp l. 47, 97)

- **l. 47:** "Ablations, Protocol Variants, Training Length and Seeds" → "Ablations, Protocol Variants and Training Length".
- **l. 97:** delete the "\emph{Seeds.}" paragraph.

#### 5.12 Supplement: training length (supp l. 95)

- **Why:** "40 epochs suffice" is not supported on F1-test (40 epochs: +0.11 mm, 4 / 5 sweeps worse; Table S1).
- **Old:** "Training for 20 / 40 / 80 / 120 epochs on \Pref{} gives 2.53 / 2.31 / 2.34 / 2.26\,mm, so 40 epochs (about 13 instead of 40\,min) suffice."
- **New:** "On \Pref{}, training for 20 / 40 / 80 / 120 epochs gives 2.53 / 2.31 / 2.34 / 2.26\,mm, in line with \Ftest{} (Table~\ref{tab:s_ablation}), where the error is flat from 80 epochs."
- Also add here the F1-val / F2 design values moved out of Results B (5.7), as "settings chosen on \Fval{}".

#### 5.13 Supplement: Table S2 `tab:s_oracle` (supp l. 102–127)

- **l. 105:** "where an oracle map was trained: the exam-view and the generic scan of \Pref{}, ..." → "the exam-view scans of all phantom sets, the generic scan of \Pref{}, the covering scans of \Ftest{} and the short generic scans of \Ftwo{}."
- **Rows to add after `\Pref{} & exam-view ...`** (Cov. and Map err. as in Table II):
  ```
  \Prearra{} & exam-view & 75 & 2.4 & 4.41 / 2.81 & 2.83 / 2.55\\
  \Prearrb{} & exam-view & 96 & 2.2 & 3.09 / 1.76 & 1.60 / 1.38\\
  \Ppeople{} & \Prearrb{}'s exam-view & 98 & 2.2 & 2.19 / 1.70 & 2.59 / 1.47\\
  \Pempty{} & exam-view & 92 & 4.3 & 5.86 / 3.04 & 3.43 / 2.83\\
  Phantom mean (5 sets) & exam-view & & & 3.56 / 2.24 & 2.45 / 1.98\\
  ```
- **Paragraph after the table, proposal:** "Over the five phantom sets, self-mapping added 1.11\,mm on average (0.45, 1.59, 1.49, −0.40 and 2.43\,mm; lower with the oracle map on 26 of 32 sweeps), of which 0.26\,mm in shape."
  - The count 26 / 32 = 6 + 8 + 8 + 0 + 4.

#### 5.14 Unchanged by decision

- Baseline values in Table V and the supplement (D2).
- ORB-SLAM3 (D5).
- F1-val design studies stay as supplement material (D3).

#### 5.15 Figure 1 and related text (7 Dec.; the figure is already updated, the text is not)

`paper/fig_overview.png` (600 dpi) and `paper/fig_overview.pdf` (vector) are rebuilt from `tools/paper/fig_overview.tex`. In the figure: the macros of the text (ᵂT_U, ᶜT_U, bold T̂_t, T̄_t, T_k); lowercase bold **y** in the loss and label boxes, **Ŷ** only for the map; "×ᶜT_U" → ᵂT_U(t) → "Compounding ᵂT_U(t) **S**" → "3D US volume"; solver output (T̂_t, n_t); "room points" in (b) and (c); 45×80×40 and 23×40×112; gradient to a bracket over encoder and head, θ = (φ, ψ), no "120 epochs"; "RGB-D room scan, 60–90 s"; {T_k} on the arrow; the probe icon.

Text edits still needed in `main.tex`:
- l. 92 (optional): include `fig_overview.pdf` instead of `.png`, so text and lines stay vector.
- Caption l. 93: "per-frame scene coordinates" → "per-frame room points".
- l. 119: "(Fig. 1b)" → "(Fig. 2b)"; panel (b) of Fig. 1 has no probe.
- l. 142 (II-B): add "blocks 0–5 of EfficientNet-B0, 3.0 M parameters in total" (checked: `scr.py` uses `features[:4]` and `[4:6]`; checkpoint 3,032,931 parameters).
- l. 174: "photometric only as shown in Table I", but the augmentation row of Table I is commented out (l. 302). Restore the row or drop "as shown in Table I".
- l. 601: "which takes 1–2 min" → "which takes 60–90 s" (measured from the timestamps: exam-view scans 60 s on the forearm, 90 s on the phantom).
- l. 435 (III-D): "tracker noise of 0.12–0.25 mm (Sec. III-A)": III-A has no such sentence. The values are only in supp l. 231 (0.24 / 0.25 / 0.12 mm for F1-test / F2 / phantom). Add one sentence to III-A or cite the supplement.
- III-A, camera sentence (l. 277): the source of K is not stated. Proposal: "…with depth aligned to colour and the intrinsics $\mathbf{K}$ taken from the RealSense factory calibration".

#### 5.16 Size of the room changes (new measure, `runs/paper_final/numbers/scene_change.md`)

Measure (`tools/paper/scene_change.py`, from depth and tracker poses only, not from the proposed method): share of the sweep-view surface (depth 0.1–2 m, off depth edges, seen by the earlier scan) that lies more than 20 mm from the earlier room scan, both placed by the tracker. Floor (a set against its own scan): 0.1–0.6 %.

| Set (Table II label) | Against | Changed >20 mm | Per sweep |
|---|---|---|---|
| P-rearr1 ("large rearrangement") | P-ref | 11.7 % | 4.5–15.9 % |
| P-rearr2 ("very large rearrangement") | P-rearr1 / P-ref | 45.7 % / 44.5 % | 40–49 % |
| P-empty ("room emptied") | P-rearr2 / P-ref | 8.3 % / 11.6 % | 7–17 % |
| P-people | P-rearr2 | 2.3 % | 1.8–2.8 % |
| F2-small ("small room change") | F2-new | 16.5 % | 14.5–19.3 % |
| F2-large ("large room change") | F2-new | 23.4 % | 22.1–24.2 % |
| F2-subj2 / F2-arm | F2-large | 1.9 % / 1.6 % | |

What this means for the text:
- The labels conflict across datasets: F2-small (17 %) changed more than P-rearr1 (12 %, "large"). On one scale only P-rearr2 (about 45 %) is clearly "very large".
- Proposed definition, III-B: "The size of a room change is the share of the sweep-view surface (depth 0.1–2 m) that lies more than 20 mm from the earlier room scan, both placed by the tracker; for a set against its own scan it is at most 0.6 %."
- Table II "Room at sweep time", proposal: P-rearr1 "rearrangement (12 %)", P-rearr2 "large rearrangement (45 %)", P-empty "room emptied (8 %)", F2-small "room change (17 %)", F2-large "room change (23 %)". Either drop small / large for F2 or align them with these numbers.
- Do not claim that the size of the change alone makes a map outdated: P-ref's map still worked at 12 % (P-rearr1, 1126 inliers), but P-rearr2's map failed on P-empty at only 8 % (450 inliers), where the emptied room gives depth ICP little structure.
- P-rearr2's shares are a lower bound: 14–18 % of its sweep view was not seen by the older scan and is not counted.
- People, the second volunteer and the arm change only 1.6–2.3 % of the visible surface: those conditions are occlusion, not room change.

## 3. Printed numbers that differ at two decimals

### 3.1 Result of the check and what to write

`runs/paper_final/numbers/two_decimals.md` and `.json` are written. They are identical to the test run: 73 rows, 61 ok, 7 DIFF, 4 external, 1 no source, no ERROR. They are ready for the writing session, with the points below.

**`main.tex` was edited after the table was made** (uncommitted, about 26 lines). Already applied: the new abstract, Table II with an Oracle column instead of Seeds, the Results A oracle sentences, the strict protocol on the same sweeps, and "Passed" instead of "Posed".
- **Line numbers have moved.** The "where" column gives line numbers from before these edits, now off by about one line. Every printed value except those below is still in `main.tex` / `supp.tex`, so search for the printed value, not the line number.
- **B6b, B6c no longer apply:** "11.1 to 6.4 on F2" and "15.8 to 5.1" were removed from Results B. The edit list (item 5.7) said to move them to the supplement, but they are not in `supp.tex` either. If they are dropped on purpose, skip these rows. If they move to the supplement, use 11.05 → 6.43 and 15.82 → 5.10.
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

### 3.2 Other points found while checking

1. **F1-val in the text:** the text (l. 585, 587; supp l. 161, 163) still compares on F1-val (hybrid 4.24, classical 4.15, SCR 3.35), but Table V no longer has an F1-val column. Decide whether these sentences stay. If yes, use the two-decimal values of row C4.
2. **The 58.7 (row D1b):** it is the mean of only 2 of 8 sweeps. Write it as "2 of 8 sweeps posed" (item 5.9), not as 58.72.
3. **Design studies (B6, B8–B11):** these old values (v1 or first recipe, PnP) reproduce at two decimals: 5.10 → 3.40, 11.05 → 6.43, 15.82, classical 5.89 → 3.69, 8.64 → 3.33, 5.29 → 5.00. Under D3 they belong in the supplement.
4. **Values that already had two decimals were not re-listed:** all track means, shapes and Table S5 SCR rows. `paper_runs.py --check` covers them.

### 3.3 What the writing session does afterwards

- Replace every `ok` value with its "new value" column, in `main.tex` and `supp.tex`, including tables, figure captions and the abstract.
- Settle each `DIFF` with section 5, and section 6 item 1.
- Then check that no error in mm is left with one decimal (a search for `\d+\.\d\\,mm` and one-decimal table cells). The exceptions are the rows of section 4, and parameters, counts, percentages, minutes and angles.

## 4. Checks, commands and files

All from the repo root with `/data2/u0137815/conda/envs/free/bin/python` (written `python` below). All read only,
no GPU, with a progress bar.

### 4.1 Commands

```bash
python tools/paper/paper_runs.py --check            # every number vs its run -> runs/paper/check/check.md (minutes)
python tools/paper/two_decimals.py --out runs/paper_final/numbers/two_decimals.md --check   # about 1 min
python tools/paper/scene_change.py                  # size of the room changes -> runs/paper_final/numbers/scene_change.md (about 11 min)
cd tools/paper && /data2/u0137815/conda/envs/free/bin/tectonic fig_overview.tex && cp fig_overview.pdf ../../paper/   # Figure 1
python tools/paper/make_thumbnails.py thumbs --root <data>/<set> --run <run> --row <row> --ckpt <best.pt>    # Fig. 1 images
```

`two_decimals.py --check` compares at the printed precision; a DIFF is never rounded back, the row's note says why.

### 4.2 Run list and check result (check of 2 Dec., 15:33, after job `oracle-phantom`)

Status: **ok** = equal at the paper's printed precision; **DIFF** = differs; **MISSING** = run not done yet; **file** = not recomputed (kept by decision, path in `check.md`). Totals: 57 ok, 2 DIFF, 4 new (the oracle runs), 15 file. Full output: `runs/paper/check/check.md`.

| Exp. | What is checked | Folders | Result |
|---|---|---|---|
| E1 | Phantom exam-view ×5 and mean 3.56 ± 1.57; F1-test 2.34 ± 0.47 / 1.72, jitter, out-of-plane; oracle P-ref and F1-test; strict protocol (self-made, oracle); real-time, causal, 1 s | `track-v2map-5XX?-exam`, `repro/track-v2map-3XX`, `track-v2-5XXA-exam`, `track-3XX`, `*-3XX-room301` | all ok |
| E1 | **Oracle P-rearr1, P-rearr2, P-people, P-empty** | `runs/paper/track-v2-5XX?-exam` | **done** (new values, item 5) |
| E2 | No loop closures, no Tcorr; 20 / 40 / 80 epochs, augmentation, full resolution; no smoothing; Tcorr from F1-test vs refitted on F2-large / F2-subj2 | `repro/*`, `track-abl-3XX-*`, `track-v2map-4XX{C,D}[-owncalib]` | all ok |
| E3 | P-ref generic, generic oracle, both; Wilcoxon p = 0.0078, 8 / 8; generic of the other sets; F1-test 20 / 40 s scans; F2 self-made ×5 and mean 7.92 ± 2.56 / 2.69; F2 oracle ×5 and mean 6.48 / 3.17 | `track-v2map-5XX?-generic`, `track-v2-5XXA-*`, `track-v2-3XX-scan*`, `track-v2map-4XX?`, `track-4XX?` | ok, **one DIFF** (P-empty generic) |
| E4 | Scan after the sweeps; the four outdated-map cases; median inliers | `track-v2map-5XXA-after`, `track-v2map-5XX?-old?` | ok, **one DIFF** (P-ref's map on P-rearr2, wording) |
| E5 | Proposed under 30 % / 60 % occlusion: mean, worst sweep, shape, share passing the gate | `track-v2map-5XX{B,C}-exam-occ*` | all ok |
| E6 | Baselines, ORB-SLAM3 | `sys-*`, `paper_final/*` | file (D2, D5) |

Median inliers (column of `check.md`) match the paper: current maps 1371–2213, P-ref's map on P-rearr1 1126, failing maps 23 / 102 / 450.

Model code versions behind the tracks run from 24 Oct. (`d993558`, oracle F1-test and F2) to 23 Nov. (`7431cfba`, ablations). The method code is unchanged since 2 Nov. except a seed retry in `scr_map.py` (6 Nov.; acts only if the first seed frame fails) and options that are off by default. Every recomputed number matches, so no block is rerun for its code version.

### 4.3 Files

| File | What it is |
|---|---|
| `tools/paper/paper_runs.py`, `runs/paper/check/check.md` | Manifest of every checked number and the full check (per sweep, model code, inliers) |
| `tools/paper/two_decimals.py`, `runs/paper_final/numbers/two_decimals.md` / `.json` | Two decimals for every printed error (section 3, Appendix 2) |
| `tools/paper/scene_change.py`, `runs/paper_final/numbers/scene_change.md` / `.json` | Size of the room changes (item 5.16, Appendix 1) |
| `tools/paper/table_stats.py`, `runs/paper_final/tables/` | Table S1 (ablations) |
| `tools/paper/fig_overview.tex`, `tools/paper/thumbs/`, `tools/paper/make_thumbnails.py` | Figure 1 source, images (incl. `probe.png`) and thumbnail script |
| `tools/paper/{gap_check,failure_table,missing_numbers,make_b4,run_ablations}.py` | Earlier checks; their docstrings cite sections of the removed `rerun_plan.md` (in git at `b2ddc1d8`) |

## Appendix 1. Size of the room changes (`runs/paper_final/numbers/scene_change.md`)

Scan of A rendered into every 15th sweep frame of B on a 160 x 90 grid; pixels with depth 0.1-2 m, off depth edges, where the scan has a surface. Changed: no scan point within 20 / 50 mm of the sweep point. Floor: the same share for B's own scan and sweeps (A = B). Overlap: share of B's scan points within 20 mm of A's, where both scans saw the room (and the reverse).

| Scan A | Sweeps B | Frames | Seen (%) | Changed >20 mm (%) | per sweep | Changed >50 mm (%) | Floor of B (%) | Median dist. (mm) | Overlap B in A / A in B (%) |
|---|---|---|---|---|---|---|---|---|---|
| P-ref | P-ref | 955 | 99 | 0.3 | 0.0-0.7 | 0.2 | 0.3 | 2.4 | - |
| P-rearr1 | P-rearr1 | 951 | 99 | 0.2 | 0.1-0.3 | 0.0 | 0.2 | 2.4 | - |
| P-rearr2 | P-rearr2 | 951 | 99 | 0.1 | 0.0-0.2 | 0.0 | 0.1 | 2.4 | - |
| P-empty | P-empty | 449 | 97 | 0.4 | 0.2-0.7 | 0.1 | 0.4 | 2.4 | - |
| P-ref | P-rearr1 | 951 | 97 | 11.7 | 4.5-15.9 | 9.4 | 0.2 | 2.6 | 97.2 / 89.1 |
| P-ref | P-rearr2 | 951 | 82 | 44.5 | 40.0-48.9 | 32.8 | 0.1 | 10.5 | 72.1 / 71.1 |
| P-rearr1 | P-rearr2 | 951 | 86 | 45.7 | 40.7-49.2 | 33.0 | 0.1 | 12.7 | 66.4 / 76.4 |
| P-rearr2 | P-people | 477 | 97 | 2.3 | 1.8-2.8 | 2.0 | - | 2.5 | - |
| P-rearr2 | P-empty | 449 | 98 | 8.3 | 7.2-10.2 | 4.6 | 0.4 | 2.6 | 88.2 / 93.6 |
| P-ref | P-empty | 449 | 87 | 11.6 | 8.6-16.8 | 8.5 | 0.4 | 2.6 | 87.7 / 89.1 |
| F2-new | F2-new | 691 | 100 | 0.5 | 0.1-1.9 | 0.1 | 0.5 | 2.5 | - |
| F2-small | F2-small | 308 | 99 | 0.5 | 0.3-0.7 | 0.1 | 0.5 | 2.5 | - |
| F2-large | F2-large | 308 | 100 | 0.6 | 0.4-0.8 | 0.1 | 0.6 | 2.5 | - |
| F2-new | F2-small | 308 | 100 | 16.5 | 14.5-19.3 | 11.9 | 0.5 | 2.8 | 96.6 / 87.5 |
| F2-new | F2-large | 308 | 100 | 23.4 | 22.1-24.2 | 10.0 | 0.6 | 3.3 | 90.1 / 85.0 |
| F2-small | F2-large | 308 | 99 | 29.9 | 28.8-30.8 | 18.8 | 0.6 | 4.3 | 85.2 / 88.5 |
| F2-large | F2-subj2 | 463 | 99 | 1.9 | 1.3-2.8 | 0.6 | - | 2.6 | - |
| F2-large | F2-arm | 307 | 99 | 1.6 | 0.8-2.9 | 0.6 | - | 2.7 | - |

Run time 10.9 min. P-people, F2-subj2 and F2-arm have no own scan (they use P-rearr2's / F2-large's map), so they have no floor of their own.

## Appendix 2. Two-decimal check (`runs/paper_final/numbers/two_decimals.md`)

Written by `tools/paper/two_decimals.py`. 'printed now' = `main.tex` / `supp.tex` on 3 Dec. 2026. ok = the printed value is the new one rounded; DIFF = it is not (do not round back: tell the writing session); external / no source = keep as printed. Unrounded values in the `.json`.

Totals: DIFF 7, external 4, no source 1, ok 61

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
| D1b | l. 518; Table S3 | P-ref's map on P-rearr2 (2 of 8 sweeps posed) | 58.7 | 58.72 | 58.7197 | `runs/track-v2map-5XXC-oldA` | 2 | ok | rewrite as '2 of 8 sweeps posed' (item 5.9) |
| D2 | l. 518; Table S3 | P-rearr2's map on P-empty: mean; 90th percentile (mean of per-sweep p90) | 13.6; 46.4 | 13.61; 46.42 | 13.6110; 46.4162 | `runs/track-v2map-5XXE-oldC` | 4 | ok |  |
| D3 | Fig. 6 caption (l. 523) | Figure sweep run-517: own map; P-rearr1's map | 3.6; 34.9 | 3.58; 34.96 | 3.5823; 34.9608 | `runs/track-v2map-5XXC-exam, -oldB` | 1 | **DIFF** | 34.96 at 2 s (35.48 at 1 s): 34.9 was truncated |
| D4 | l. 531, 615; supp l. 241 | F2-arm sweep run-426, ORB-SLAM3 localisation only: run 1; run 2; run 3 | 81.5; 4.65; 28.2 | 81.59; 4.60; 25.40 | 81.5877; 4.5977; 25.3962 | `runs/paper_final/slam-4XXE-loc{,-r2,-r3}/slam_eval.json (2 s)` | 3 | **DIFF** | the printed values are the original 1 s runs (runs/slam-4XXE-loc*: 81.54, 4.65, 28.24); at 2 s as everywhere else: see new value |
| D5 | supp l. 241 | F2-arm set mean, ORB-SLAM3 localisation only: run 1; run 2; run 3 | 24.0; 5.0; 10.9 | 24.00; 4.92; 10.15 | 23.9967; 4.9204; 10.1522 | `same` | 4 | **DIFF** | printed = 1 s originals (24.03, 5.00, 10.87) |
| D6 | supp l. 241 | F2-arm, ORB-SLAM3 each frame relocalised: set mean (the text calls it the sweep) | 5.03 | 5.03 | 5.0337 | `runs/paper_final/slam-4XXE-reloc/slam_eval.json` | 4 | ok | 5.03 is the set mean; the arm sweep run-426 itself gave 4.36 at 2 s (4.32 at 1 s): fix the wording |
| D7 | l. 531, 610 | F2-arm sweep run-426, proposed system | 6.9 | 6.97 | 6.9724 | `runs/track-v2map-4XXE` | 1 | **DIFF** | 6.97 at 2 s (6.92-6.97 at every window): 6.9 was truncated, not rounded |
| E1 | l. 322 | Camera calibration, error at the ChArUco board corners | 3.5 | – | – | `calibration session (rgbd-us)` | – | external | calibration result, not in runs/; keep, or add the second decimal from the calibration log |
