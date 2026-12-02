# Paper test list (2 Dec. 2026)

Every number of the paper's experiments, checked against its run, in the paper's order (E1 to E6), not in the order the data were recorded. Tool: `tools/paper/paper_runs.py`. This file is the handoff to the writing session. **Nothing in `main.tex` or `supp.tex` was changed.**

## 1. Objective

The paper asks **when a probe-mounted RGB-D camera alone is good enough for freehand 3D US**. It does not claim to beat other trackers or ORB-SLAM3. The experiments support four claims:

1. With a room scan that covers the exam views, the error is bounded (E1), and each part of the method is needed (E2).
2. Coverage, not mapping, sets the error: an uncovering scan moves the volume but keeps its shape (E3).
3. Failures are bounded or detectable: an outdated map by the median inlier count (E4), occlusion with a bounded error (E5).
4. The per-frame approach fails differently from SLAM, and its place among other trackers is shown (E6).

Goal of this step: one protocol for every number (2 s window, same error definition, same sweeps per comparison), each number traceable to its folder. Report what comes out; if a claim no longer holds, change the claim, not the run. Old runs are never overwritten; new runs go to `runs/paper/`.

## 2. Decisions

| # | Decision |
|---|---|
| D1 | Check everything first; rerun only blocks that fail the check |
| D2 | Baselines (classical, pose regression, hybrid, odometry, US-only, pooled) kept as they are |
| D3 | F1-val design studies stay in the supplement, as "settings chosen on F1-val" |
| D4 | Oracle map for every phantom set: **new training** (job `oracle-phantom`) |
| D5 | ORB-SLAM3 frozen, no new runs |
| D6 | **No seed test.** The writing session removes the seed results from the paper (section 5) |

## 3. Commands (repo root, conda env `free` or `usrgbd`)

```bash
# 1. check (no GPU, a few minutes): writes runs/paper/check/check.md and check.json
python tools/paper/paper_runs.py --check

# 2. new oracle maps for P-rearr1, P-rearr2, P-empty (P-people uses P-rearr2's), in the foreground:
#    3 trainings (~40 min each) + 4 tracks (~5 min) + shape; about 2.5 h
python tools/paper/paper_runs.py --run oracle-phantom --dry-run     # print the commands only
python tools/paper/paper_runs.py --run oracle-phantom

# 3. check again: the four MISSING rows of E1 then show their values
python tools/paper/paper_runs.py --check
```

Oracle training = the set's self-made training (`runs/v2map-5XX?-exam/config.json`) without `--map` / `--label-poses`. Checked: its arguments equal those of the existing P-ref oracle (`runs/v2-5XXA-exam`) except the data set, and the tracking arguments equal `runs/track-v2-5XXA-exam` except the data set. Same runner rules as the ablations: markers `.done_<step>`, a folder without its marker stops the run (move it aside), the first failure stops the run.

## 4. Run list and check result (check of 2 Dec., 15:33, after job `oracle-phantom`)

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

## 5. For the writing session: edit list (no change made; apply in `main.tex` / `supp.tex`)

Line numbers are those of `paper/main.tex` and `paper/supp.tex` on 2 Dec. 2026 (before any edit). Items are in paper order. Every value below was recomputed from the runs (section 4, `runs/paper/check/check.md`). Each item says **why**, **where** and **what**; the wording is a proposal.

### 5.1 New result to absorb first: oracle map on every phantom set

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

### 5.2 Abstract (main l. 63)

- **Why:** oracle claim (5.1); "2.2–3.1 mm" is the self-made range of P-ref, P-rearr2, P-people, F1-test, still correct.
- **Old:** "the error was 2.2--3.1\,mm (shape 1.7--1.9\,mm), 0.3--0.5\,mm above the same network trained on tracker poses; in an emptied room it was 5.86\,mm."
- **New (proposal):** "the error was 2.2--3.1\,mm (shape 1.7--1.9\,mm); the same network trained on tracker poses reached 1.6--2.6\,mm, so self-mapping mainly displaced the volume. In an emptied room the error was 5.86\,mm."
  (Oracle on the same four sets: 1.81, 1.60, 2.59, 1.85 → 1.6–2.6 mm.)

### 5.3 Sec. III-C Datasets and Protocol (main l. 377)

- **Why:** D6, no seed test.
- **Delete:** "Seed spread was measured with three training seeds on \Ftest{} and on every phantom set."
- **Do not touch** the *seed frame* of self-mapping (l. 120, 189, 221, 299: "seed frame", "Seed: define {W}", "seed window"). It is a method term, not a training seed.

### 5.4 Sec. III-D Experiment Design (main l. 382, 384)

- **l. 382, Exp. 1:** "The results are compared with the \emph{oracle map} ..." stays; it now holds for every phantom set and F1-test.
- **l. 384, Exp. 2.** Why: the ablations are now on F1-test with the self-made map, not on F1-val with the oracle map.
  - **Old:** "The tracking settings are varied on \Fval{} with the oracle map: training length, PnP instead of Kabsch, geometric augmentation, input resolution and smoothing."
  - **New (proposal):** "The tracking settings, chosen on \Fval{} (supplementary material), are varied on \Ftest{} with the self-made map: training length, geometric augmentation, input resolution and smoothing."
  - PnP: Table S1 has no PnP row on F1-test (no run). Either drop PnP from this list or keep it as an F1-val design result in the supplement (5.8).

### 5.5 Table II `tab:test` (main l. 416–432)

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

### 5.6 Results A, accuracy (main l. 446, 448, 450)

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

### 5.7 Results B, ablation (main l. 465)

- **Training length:** keep the F1-test sentence as it is ("flat from 80 epochs"). It is now the only training-length statement in the main text (5.6 deletes the P-ref one).
- **Move to the supplement.** These are F1-val / F2 design studies with the oracle map (D3), not F1-test ablations:
  > "With the oracle map, Kabsch with the measured depth instead of PnP reduced the anchor error from 5.1 to 3.4\,mm on \Fval{} and from 11.1 to 6.4\,mm on \Ftwo{}, and 120 instead of 15 epochs, with a larger head and clean labels, from 15.8 to 5.1\,mm."

  Main text at most: "Settings chosen on \Fval{} with the oracle map are given in the supplementary material."
- **Smoothing.**
  - **Old:** "On \Ftest{}, smoothing reduced the jitter from 1.67 to 0.93\,mm and the tracking error from 2.03 to 1.85\,mm."
  - Those are oracle-map values; the self-made values are in Table S1.
  - **New:** "On \Ftest{}, smoothing reduced the jitter from 1.60 to 0.90\,mm and the error from 2.50 / 1.91 to 2.34 / 1.72\,mm (Table~S1)." (Self-made jitter over 8 rows, raw 1.60 and 2 s 0.90, from `runs/repro/track-v2map-3XX/scr_track.json`; 0.90 is the value already in Results A.)
- **Last sentence:** "Thus, longer training helped little beyond 80 epochs, geometric augmentation and full resolution did not help ..." is fine.

### 5.8 Results C, coverage (main l. 496, 498)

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

### 5.9 Results D, scene changes (main l. 518) and Table S3 (supp l. 140–155)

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

### 5.10 Discussion and Conclusion (main l. 595–630)

- **l. 598** is a commented-out paragraph; no change needed. If it is restored, its "2.2–3.1 mm" sentence needs no change, but it must not add the 0.3–0.5 mm claim.
- **l. 604–606, Coverage Sets the Accuracy:** "With perfect labels, a scan that missed the examination views still gave 10.93\,mm instead of 1.81\,mm" is correct. Proposal, one added sentence: "Self-mapping itself added 0.5--2.4\,mm over perfect labels, mostly as a displacement of the sweep (shape +0.2--0.4\,mm)." It fits the next paragraph ("the error is mostly a placement of the whole sweep").
- **Limitations (l. 617) and Conclusion (l. 624+):** search for "seed", "0.3", "oracle", "tracker poses". None was found in the current text apart from the items above; re-check after editing.

### 5.11 Supplement: section title and seeds (supp l. 47, 97)

- **l. 47:** "Ablations, Protocol Variants, Training Length and Seeds" → "Ablations, Protocol Variants and Training Length".
- **l. 97:** delete the "\emph{Seeds.}" paragraph.

### 5.12 Supplement: training length (supp l. 95)

- **Why:** "40 epochs suffice" is not supported on F1-test (40 epochs: +0.11 mm, 4 / 5 sweeps worse; Table S1).
- **Old:** "Training for 20 / 40 / 80 / 120 epochs on \Pref{} gives 2.53 / 2.31 / 2.34 / 2.26\,mm, so 40 epochs (about 13 instead of 40\,min) suffice."
- **New:** "On \Pref{}, training for 20 / 40 / 80 / 120 epochs gives 2.53 / 2.31 / 2.34 / 2.26\,mm, in line with \Ftest{} (Table~\ref{tab:s_ablation}), where the error is flat from 80 epochs."
- Also add here the F1-val / F2 design values moved out of Results B (5.7), as "settings chosen on \Fval{}".

### 5.13 Supplement: Table S2 `tab:s_oracle` (supp l. 102–127)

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

### 5.14 Unchanged by decision

- Baseline values in Table V and the supplement (D2).
- ORB-SLAM3 (D5).
- F1-val design studies stay as supplement material (D3).

## 6. Files

- `tools/paper/paper_runs.py`: manifest of all checked numbers (`EXPERIMENTS`), `--check`, `--run oracle-phantom`.
- `runs/paper/check/check.md`: full check with per-sweep values, model code and date, inliers, raw posed share (written by the check command; the test run went to a scratch folder).
- `tools/paper/table_stats.py`, `runs/paper_final/tables/`: Table S1 (ablations).
- `rerun_plan.md`: earlier record (sections H and 0–7).
