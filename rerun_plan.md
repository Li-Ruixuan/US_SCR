# Clean re-run plan for the paper numbers (v8)

**Status:** Tier 0 and Tier 1 are finished. **No further ORB-SLAM3 runs are planned.** What remains is writing: edit `main.tex` and `supp.tex` from section 5. **The F1-test ablation block (section H.2) finished on 23 Nov. 2026; no run is open.**

**Update 2 Dec. 2026: superseded as handoff by `paper_runs.md`** (all paper numbers checked against their runs: 57 ok, 2 differences, 15 kept by decision; oracle map trained for every phantom set; edit list for `main.tex` / `supp.tex` in its section 5). This file stays as the record of the earlier steps.

## H. Handoff for the writing session (23 Nov. 2026)

Read this first. Sections 0 to 7 below are the full record; this section says what is settled, where each number is, and what is still open.

### H.1 Settled numbers and where they are

| What | Source file | Use |
|---|---|---|
| All headline values at 2 s (F1-test 2.34 ± 0.47; F2 7.92 ± 2.56 over 5 sets; phantom 2.26 / 4.41 / 3.09 / 2.19 / 5.86, mean 3.56 ± 1.57; P-ref generic 13.57; Wilcoxon exam vs generic p = 0.0078, 8 / 8) | `runs/paper_final/numbers/missing_numbers_report.md` (`.json` for unrounded values) | already in `main.tex` (5.1) |
| ORB-SLAM3 paired comparison, 63 sweeps, 2 s: each frame relocalised lower on 51 / 63, 1.95 mm [1.28, 2.61], p < 0.001; full SLAM 50 / 63; localisation only 49 / 63, 0.68 [−2.14, 2.38], three runs 3.09–4.46 mm | same report, item M7 | already in `main.tex`; supplement still to do (5.5) |
| Per-sweep table, 63 sweeps | `runs/paper_final/numbers/persweep_orbslam.tex` (`.csv`) | supplement, placeholder at `supp.tex` line ~310 |
| Occlusion (complete runs, section 3) | report item M11; `runs/paper_final/shape-occ-ours.md` | applied (5.2) |
| Anchor near / far, Kabsch: same session 1.8–4.5 / 2.7–6.0; pooled 2.8 / 6.6 mm | `runs/paper_final/coverage_error.md` | applied (5.3). **Report item M4 still shows the old PnP 4.1 / 13.4: do not cite it** |
| Old (1 s) values that were replaced | section 7.1 of v3 history / `content.tex` | `content.tex` is not yet in `paper/` (5.5) |
| Gaps filled from existing files | `runs/paper_final/numbers/gap_check.md` | applied (5.6) |

### H.2 F1-test ablations: finished (`supp.tex`, `tab:s_ablation`, rows 120–125)

All five variants finished on 2026-11-23 (`tools/paper/run_ablations.py --only <name>`, one after the other, conda env `free`, same versions as `runs/paper_final/ENV.txt`). Every step has its `.done_<step>` marker (date, minutes) and its `<step>.cmd`. First complete result of each (rule 2); nothing was repeated.

**Checks done:** n = 5 sweeps (run-313 to run-317) and 100 % coverage in every variant. The training config differs from `runs/repro/v2map-3XX/config.json` only in the intended argument (plus `out`). `label_poses` is listed twice (relative + absolute path of the same two files) because `--map` appends them again; `label_with_estimates` then writes the same labels twice, so training is unchanged. The tracking args equal `runs/repro/track-v2map-3XX` except `ckpt` / `out` and the defaults of options added later (`occlude 0`, no effect). Full-system row reproduces 2.34 ± 0.47 / 1.72 ± 0.35 from the same reader.

**Results (2 s, per-sweep `us_median` from `runs/track-abl-3XX-<name>/scr_track.json`; shape from `runs/track-abl-3XX-<name>/shape.json`; mean ± SD, ddof = 1, n = 5):**

| Row | Variant | Abs. (mm) | Shape (mm) | Δ abs. vs full [95 % CI], p | Δ shape [95 % CI], p | Train time |
|---|---|---|---|---|---|---|
| ref | Full system (120 epochs) | 2.34 ± 0.47 | 1.72 ± 0.35 | – | – | – |
| 120 | 20 epochs (`e20`) | 2.52 ± 0.59 | 1.83 ± 0.34 | +0.18 [+0.02, +0.33], p = 0.19 | +0.11 [+0.05, +0.16], p = 0.13 | 7.5 min |
| 121 | 40 epochs (`e40`) | 2.45 ± 0.57 | 1.81 ± 0.33 | +0.11 [−0.01, +0.23], p = 0.31 | +0.09 [−0.11, +0.28], p = 0.63 | 13.2 min |
| 122 | 80 epochs (`e80`) | 2.36 ± 0.59 | 1.72 ± 0.38 | +0.02 [−0.13, +0.17], p = 0.81 | −0.01 [−0.15, +0.14], p = 1.00 | 26.3 min |
| 124 | Geometric augmentation (`aug`: scale 0.67–1.5, rot 15°) | 3.25 ± 0.55 | 2.10 ± 0.69 | +0.91 [+0.46, +1.40], p = 0.063 (worse on 5 / 5) | +0.37 [+0.07, +0.65], p = 0.19 | 44.5 min |
| 125 | Full resolution (`fullres`: 720 × 1280, 120 epochs) | 2.53 ± 0.51 | 1.72 ± 0.40 | +0.19 [+0.11, +0.27], p = 0.063 (worse on 5 / 5) | −0.01 [−0.11, +0.10], p = 1.00 | 131.0 min (track 12.1 min vs 4.2) |

Δ = variant − full system, paired over the 5 sweeps; bootstrap 10 000 × `default_rng(0)` and Wilcoxon exact, as `tools/compare_stats.py paired`. With n = 5 the smallest possible two-sided Wilcoxon p is 0.0625, so no row can be "significant" by p; report the CI and "5 / 5 sweeps" instead.

**Per sweep, abs. 2 s (mm), run-313 / 314 / 315 / 316 / 317:** full 2.97 / 2.52 / 2.10 / 1.72 / 2.38; e20 3.30 / 2.55 / 2.48 / 1.63 / 2.61; e40 3.24 / 2.55 / 2.03 / 1.78 / 2.66; e80 3.26 / 2.50 / 1.86 / 1.78 / 2.39; aug 3.12 / 3.38 / 3.91 / 2.40 / 3.41; fullres 3.13 / 2.82 / 2.38 / 1.76 / 2.53.

**Reading for the writing session:** error falls slowly with training length and is flat from 80 epochs (80 ≈ 120). Geometric augmentation hurts (+0.9 mm, every sweep): the probe-mounted views do not change in scale or roll the way the augmentation assumes. Full resolution gives no gain (+0.2 mm absolute, shape equal) at 7× the training time and 3× the tracking time. On P-ref the epoch rows agree (2.53, 2.31, 2.34 vs 2.26 at 120, n = 8). The augmentation and full-resolution rows change one setting at 120 epochs; say so in the table note.

**Still open in this table:** row 123 ("PnP instead of Kabsch") cannot be a tracking row: `scr_anchor.py track` has no PnP option (only `eval --solver pnp`, single-image anchors). Drop it or report the anchor value in the text. Old attempts (`runs/paper_final/abl_3XX.{sh,log,failed.log,stopped.log}`) are not used; nothing was deleted.

### H.3 Ablation table: all rows from existing files (`tools/paper/table_stats.py`, written 23 Nov.)

No training, no tracking; reads `runs/` only, takes about a minute. Command (repo root, env `free` or `usrgbd`):

```bash
python tools/paper/table_stats.py --out runs/paper_final/tables
```

Writes `runs/paper_final/tables/stats_long.csv` (row × sweep), `s_ablation_rows.tex` (LaTeX rows for `tab:s_ablation`, same order as `supp.tex`) and `s_ablation.md` (n, paired Δ vs the reference row with CI and p, per-sweep values, sources). Absolute = per-sweep `us_median` from `scr_track.json`; shape = after the best rigid fit (`us_analysis.py` `sweep_metrics`). For real-time, causal and no smoothing the raw poses (`poses.npz` × camera calibration) are smoothed again with `scr_anchor.smooth_poses`; the script first checks that this reproduces the exported 2 s shape (difference 0.00 mm in the test run). Real time = `real time 1 s, delay 0.25 s`; causal = `real time 0.25 s, delay 0 s` (as `main.tex` l. 254).

**Values (test run, 2 s, mean ± SD; Δ = row − full system, paired):**

| Configuration | Data | n | Abs. | Shape | Δ abs. [95 % CI] |
|---|---|---|---|---|---|
| Full system | F1-test | 5 | 2.34 ± 0.47 | 1.72 ± 0.35 | – |
| Scan before the sweeps only | F1-test | **3** | 2.94 ± 0.67 | 2.18 ± 0.41 | +0.87 [+0.50, +1.44] (3 common sweeps) |
| Real-time smoothing | F1-test | 5 | 2.34 ± 0.47 | 1.74 ± 0.36 | −0.00 [−0.02, +0.02] |
| Causal smoothing | F1-test | 5 | 2.42 ± 0.41 | 1.89 ± 0.34 | +0.09 [+0.01, +0.18] |
| No smoothing | F1-test | 5 | 2.50 ± 0.43 | 1.91 ± 0.40 | +0.16 [+0.03, +0.31] |
| Without loop closures | F1-test | 5 | 5.76 ± 1.42 | 3.18 ± 0.75 | +3.42 [+2.67, +4.41] |
| Without correction Tcorr | F1-test | 5 | 11.49 ± 0.79 | 4.08 ± 2.80 | +9.15 [+8.66, +9.70] |
| 20 / 40 / 80 epochs, augmentation, full resolution | F1-test | 5 | see H.2 | see H.2 | see H.2 |
| PnP instead of Kabsch | F1-test | – | no source | | drop the row or give the anchor value in the text |
| Tcorr from F1-test | F2-large | 4 | 9.40 ± 1.62 | 2.05 ± 0.55 | – |
| Tcorr refitted | F2-large | 4 | **7.84** ± 1.23 | 2.17 ± 0.43 | −1.57 [−2.01, −1.30] vs from F1-test, lower on 4 / 4 |
| Tcorr from F1-test | F2-subj2 | 6 | 11.54 ± 2.30 | 3.10 ± 1.19 | – |
| Tcorr refitted | F2-subj2 | 6 | 9.58 ± 2.12 | 3.13 ± 1.29 | −1.96 vs from F1-test (see `s_ablation.md`) |

**Corrections for `supp.tex`:** (1) "Scan before the sweeps only" has n = 3 (run-315 to run-317), not 5. (2) "Tcorr refitted, F2-large" is **7.84** at 2 s; the 7.87 in the table (and in `note.md` / `summary.md`, 5 Nov) is the 1 s value (7.866). F2-subj2 9.58 is the same at both. (3) The no-smoothing absolute is new: 2.50 ± 0.43. All other existing values in the table match.

### H.5 Paper check and oracle maps (2 Dec. 2026, `paper_runs.md`)

- `tools/paper/paper_runs.py --check` checks every number of E1–E6 against its run (`runs/paper/check/check.md`): 57 ok, 2 DIFF (P-empty generic 13.08 → 13.07; P-ref's map on P-rearr2: 2 of 8 sweeps posed), 15 kept as files (baselines, ORB-SLAM3).
- Job `oracle-phantom` (2 Dec.): oracle maps for P-rearr1, P-rearr2, P-empty (P-people uses P-rearr2's), in `runs/paper/`. Oracle 2.83 / 1.60 / 2.59 / 3.43 mm; phantom mean 2.45 ± 0.75 vs self-made 3.56 ± 1.57. **The cost of self-mapping is 0.45–0.48 mm only on P-ref and F1-test; 1.5–2.4 mm on P-rearr1, P-rearr2, P-empty, −0.40 on P-people.** Mostly placement (shape +0.2–0.4 mm). The paper's "0.3–0.5 mm" must change (`paper_runs.md` 5.1–5.2).
- Decisions: no seed test, seeds removed from the paper; baselines and ORB-SLAM3 frozen; F1-val design studies in the supplement only.

### H.4 Other open points (none needs a run)

- `rerun_plan.md` 5.9 table "Runs needed" lists R1–R6; R1–R3 = H.2 (done), R4 = not possible (H.2), R5 = H.3 (done, `table_stats.py`); R6 (Table V shape and SD for all systems) not covered by `table_stats.py` yet.
- Decision open (section 3): keep or remove the three stopped ORB-SLAM3 originals (`runs/slam-5XXC-exam-occ60-{loc,reloc}`, `runs/slam-5XXB-exam-occ60-reloc`) and their copies in `runs/paper_final/`. **Nothing has been deleted.**
- Clean-up proposal, not done: (A) the three stopped runs above (`git rm`, reversible); (B) `runs/slam-*/seq/`, 23 GB of 28 GB, git-ignored, so not reversible from git but regenerable with `slam_baseline.py export`; after submission; (C) study runs cited only in `summary.md`, to be listed one by one first (name search misses pattern references).
- Figures are deferred. A check of `figures_plan.md` and the photos was done in the session (summary: existing figures use old names and 1 s values; room photos have no phantom on the table and show the handwritten sign; the probe photo has no camera; Fig. 5 shades from 80 % while the text says 90 %; Fig. 7 needs per-frame errors from `poses/*.json` and the tracked flags from `runs/slam-5XXB-exam-occ30-loc/times.txt`).
**Scope:** results and tables only. No change to the method code or to existing analysis scripts. New analysis code only under `tools/paper/`. No new experiments, no tuning on test sets.

## 0. Goal of the re-run

**Paper objective.** Show when a probe-mounted RGB-D camera alone is good enough for 3D compounding. The paper is not about better accuracy and never says the system beats ORB-SLAM3.

**Goal of the re-run.** Make every number in the paper come from one protocol, so that each claim can be checked and none depends on a mixed setting. It is not a search for better values.

**What it means in practice**
1. One protocol: 2 s smoothing window, the same error definition, the same sweeps for every system (D1, D2, D4).
2. Existing runs only. ORB-SLAM3 is re-scored, not re-run; the three incomplete occlusion runs are replaced by complete runs that already exist (section 3).
3. Report what comes out. A value that gets worse stays, and the claim is changed instead (rule 6).
4. Old values go to `content.tex`, so nothing is lost and `main.tex` stays free of defensive text.

**What is not part of it:** new ORB-SLAM3 runs, new experiments, tuning, changes to the method code.

**State.** The re-scoring and the anchor analysis are done. Sections 5.2 to 5.4 and the filled cells of 5.6 are applied to `main.tex` (v7). Left: `supp.tex`, the open decisions in 5.6 and 5.7.

## 1. What the numbers are for

The paper does not claim a more accurate tracker. It asks when a probe-mounted RGB-D camera alone is good enough for 3D compounding. The numbers support these claims, and the plan only repairs what a claim needs.

| Claim | Evidence | Status |
|---|---|---|
| Accuracy is bounded with a covering room scan | Table III upper block, Table IV | Done: all values at 2 s are in `main.tex` |
| Coverage, not mapping, sets the error | Table IV, anchor near / far | B1 done (Kabsch). Text still to be edited (5.3) |
| A scene change is detected by the inlier count | Table IV middle block | Done |
| Occlusion keeps the error bounded | Table IV lower block | Our side done. The "87--100 % posed" wording and the ORB-SLAM3 side still to be edited (5.2) |
| The per-frame approach fails differently from SLAM | Existing ORB-SLAM3 runs | **No new runs.** Existing runs are enough (section 3) |
| ORB-SLAM3 is more accurate on most sweeps | Paired test, 63 sweeps, 2 s | Done: 51 of 63, 1.95 mm [1.28, 2.61] |
| Ablations | Table III lower block | B2 done. B3: SD over sweeps available (5.4) |

## 2. Decisions (final)

| # | Decision |
|---|---|
| D1 | **2 s offline window everywhere**, for the proposed system and for ORB-SLAM3. |
| D2 | Keep "mean over the five sets" for F2 and the phantom. The over-sweeps values (F2 7.75 ± 3.15, n = 26; phantom 3.45 ± 1.46, n = 32) go to the supplement. |
| D3 | **No ORB-SLAM3 repeats beyond what exists.** The occluded ORB-SLAM3 values are reported as single runs, and the text says so. |
| D4 | Anchor analysis with Kabsch, the final system. The old PnP values are replaced. |

## 3. ORB-SLAM3: policy and what exists

No new ORB-SLAM3 runs. The claims use only complete runs that are already on disk.

- **Paired comparison (63 sweeps):** the 89 existing runs re-scored at 2 s (done, `runs/paper_final/slam-*`). All 89 end with their sequence except the three originals in the table below (the two stopped runs listed after it were removed and are not among the 89).
- **Run-to-run spread:** `loc`, `loc-r2`, `loc-r3` on the 11 main splits (existing); the F2-arm sweep (81.5 and 28.2 mm in two runs); P-rearr1 30 % `loc-r2`, where the 132 mm failure repeats on the same sweep (127.7 mm).
- **Occlusion:** one run per setting. Where the original run is incomplete, a complete run already exists:

| Setting | Original run (do not use) | Complete run (use) |
|---|---|---|
| P-rearr2, 60 %, localisation only | stops at 268 of 579 s | `loc-r4`: 8 / 8 sweeps, mean 2.40, worst 2.7 |
| P-rearr2, 60 %, each frame relocalised | stops at 261 of 579 s ("3 of 8 sweeps") | `reloc-r2`: 8 / 8, mean 1.81, worst 2.2 |
| P-rearr1, 60 %, each frame relocalised | stops at 504 of 549 s (39.7 mm is its last sweep) | `reloc-r2`: 8 / 8, mean 1.83, worst 2.9 |

- **Stopped runs, not used:** P-rearr1 30 % `loc-r3` (242 of 549 s) and P-rearr1 60 % `loc-r2` (24 s). They are not repeated. **Removed** from `runs/` (still in git history).
- **`runs/abl/`:** no usable result, and nothing in the paper depends on it. **Removed** from `runs/` (still in git history).
- **Kept for now (decision open):** the three stopped originals in the table above and their re-scored copies in `runs/paper_final/`; `runs/paper_final/b4_orbslam.{sh,log}`.

## 4. Rules

1. Same rule for every row: a whole table or block, never only the rows that look odd.
2. Report the first complete result. If a number gets worse, it stays.
3. Settings are chosen on F1-val only.
4. Every replaced number goes to `paper/content.tex` with its old value.
5. Old results are not overwritten (re-scored copies are in `runs/paper_final/`).
6. If a claim no longer holds, change the claim, not the run.

## 5. Remaining work (writing only)

### 5.1 Already applied to `main.tex`
All 1 s to 2 s replacements: phantom rows in Tables III and IV, seeds, epochs, scene changes, occlusion means, ORB-SLAM3 paired values, abstract and Discussion numbers. The old values are in `content.tex`.

### 5.2 Occlusion text (**applied** to `main.tex`)
- Replace the red placeholder: "87--100 % of the frames passed the inlier gate before smoothing; after smoothing, every frame had a pose." Source: raw share per sweep set, P-rearr1 30 % 99.6, 60 % 86.5; P-rearr2 30 % 100, 60 % 97.6 (`per_sweep["raw"]["coverage_pct"]`).
- ORB-SLAM3, P-rearr2 60 %: localisation only 2.40 (`loc-r4`), each frame relocalised 1.81 with 8 of 8 sweeps. **Remove "3 of 8 sweeps".**
- **Remove "39.7 mm"** (it was the last sweep of a stopped run; it occurs in Results only). The 13.0 (localisation only) is already in the preceding sentence of the text, so it is not an "other mode". The sentence now reads: full SLAM failed on a single sweep (38.7 mm, 60 %), whereas the worst sweep with each frame relocalised was 2.9 mm (`reloc-r2`).
- State that the occluded ORB-SLAM3 values are single runs.
- "ORB-SLAM3 had the lower mean in three of the four occluded settings" holds. Order: P-rearr1 30 %, P-rearr1 60 %, P-rearr2 30 %, P-rearr2 60 %. Ours 5.15, 5.25, 3.53, 3.86; ORB-SLAM3 17.88, 3.34, 2.46, 2.40 (`loc-r4`). The proposed system is lower only on P-rearr1 at 30 %.

### 5.3 Coverage text (B1, Kabsch; **applied** to `main.tex`, Results and Discussion)
- Same-session anchor error, covered / not covered: **1.8--4.5 / 2.7--6.0 mm** (F1-val, F1-test, F2-new, F2-small); replaces 2.3--5.6 / 5.7--9.1.
- Pooled over all evaluations (median): **2.8 / 6.6 mm**; replaces 4.1 / 13.4 in the supplement.
- Discussion, "Coverage Sets the Accuracy": the sentence "anchor error was higher away from the room-scan poses (5.7--9.1 vs. 2.3--5.6 mm)" holds pooled (6.6 vs. 2.8) and across sessions, but **not within F1-val and F1-test** (only 6 and 19 frames not covered). State it pooled, not per session.
- State in the text that the anchors use Kabsch.

### 5.4 Open reads (read-only, no run; **all applied** to `main.tex`)
- Table V jitter of ORB-SLAM3 on F1-test: **checked.** `runs/slam-3XX-loc` (1 s) gives 0.68, `runs/paper_final/slam-3XX-loc` (2 s) gives 0.75. Replace 0.68 by **0.75** (D1).
- Table V "Classical, self-made map 3.65 / 2.66; proposed 2.35 / 1.73 on the same frames": **checked.** The proposed poses (`runs/volume3d-classical-ourmap/3XX/poses/*scr-track.json`) are "SCR alone on every frame, smoothed 2 s"; the classical rows use their pose graph. Already on one protocol: no change.
- Table III, "without loop closures": **checked.** Track means (`runs/repro/track-v2map-3XX-noloops`): 5.84 at 1 s, **5.76 at 2 s**. The 5.77 in the table is not from another window (it comes from the shape script on the 2 s exports, `runs/repro/shape-3XX-ablations.md`). Use 5.76 ± 1.42. "Without correction": 11.49 at 2 s (`runs/repro/track-v2map-3XX-nocalib`), as in the table; add ± 0.79. B3 with three seeds is **not** needed.
- Experiment 6, ORB-SLAM3: "Its poses are smoothed over 1 s" becomes **2 s**.
- State the smoothing of the odometry, classical, hybrid and SCR rows of Table V (pose graph; oracle map at 2 s).
- Extend `missing_numbers.py` to read the three complete runs above: **done** (item M11, training PC, all checks ok, `runs/paper_final/numbers/missing_numbers_report.md`). M11 confirms every number in 5.2: 3 of 4 settings, ours +0.44--0.84 mm, worst sweep 8.4 mm, 86.5--100 % passed the gate; ORB-SLAM3 at 60 % on P-rearr1: worst 38.7 (full SLAM), 13.0 (localisation only), 2.9 (each frame relocalised, `reloc-r2`); 8 / 8 sweeps posed in every ORB-SLAM3 setting.
- **Note:** M4 in the same report is still the old PnP lookup (pooled 4.1 / 13.4). The Kabsch values of 5.3 are in `runs/paper_final/coverage_error.md`, not in the report. The paper cites `coverage_error.md`; M4 should be updated or marked as superseded so the two files do not disagree.

### 5.5 Files
- Copy `content.tex` into `paper/` (it is not in the repository yet).
- `supp.tex`: still the old names and "we". Update with the new names, the M7 localisation-only paired difference written exactly (the interval crosses zero: 0.68 [-2.14, 2.38]; not the jitter 0.68, which is now 0.75), the ORB-SLAM3 code change in `Tracking.cc`, the per-sweep table `persweep_orbslam.tex` (M8), the pooled anchors 2.8 / 6.6, and the over-sweeps values from D2.

### 5.6 Empty cells (`--`) in Tables III to V

About 60 cells are `--`. They fall into three groups. No group needs an ORB-SLAM3 run.

**A. Not applicable: fix by layout, no run.**
- Table III ablation rows: Ref., Map err. and Seeds exist only for the headline rows. Move them to the upper block or drop them from the lower block.
- Table IV: the Oracle column in the scene-change and occlusion blocks, and Cov. / Map err. where they do not apply. Drop the column or split the block.
- Table V: columns where a system has no value by design.
- Aim: no `--` cell left, as in the example papers.

**B. Probably computable from existing files, no new run.**
| Cell | Source | Check |
|---|---|---|
| Table IV, Map err. of the F2 rows | self-mapping output vs tracker poses of the scans | was it logged? |
| Table IV, Cov. of scene-change and occlusion rows | existing poses | none |
| Table V, jitter on F2, strict column (proposed) | existing predictions | none |
| Table V, ORB-SLAM3 F1-val, strict, jitter on F2 | the 89 re-scored runs | is F1-val among the 11 main splits? |

Step: write `tools/paper/gap_check.py`. It lists every `--` cell and says whether its source file exists. Then fill the cells that exist.

**Done:** `tools/paper/gap_check.py` written and run on the `main.tex` in the repository (`runs/paper_final/numbers/gap_check.md`). 86 cells: A 40, B 10, C 27, no rule 9.
- B, values found: Table IV Map err. of the F2 rows 4.8 (F2-new), 3.0 (F2-small), 3.4 (F2-large; F2-subj2 and F2-arm use its scans), mean 3.6 (`runs/map-4XX{A,B,C}/map_report.md`, pose graph, camera position, the same measure as P-ref's 2.7). Table V jitter on F2: proposed 1.09, ORB-SLAM3 localisation only 0.82 (step over 8 rows, 2 s, mean of the 5 sets). Table V proposed on F1-val: 8.06 (`runs/track-v2map-2XX`, 2 s).
- **Applied to `main.tex` (v7):** Table IV Map err. of the F2 rows (4.8, 3.0, 3.4, 3.4, 3.4; mean 3.6); Table V jitter on F2 (proposed 1.09, ORB-SLAM3 0.82) and ORB-SLAM3 jitter 0.75. **Table V: the F1-val column was removed.** It is the tuning split (n = 2), ORB-SLAM3 has no F1-val run, and the values stay in the text (3.35 vs. 4.2). The old cells are in `content.tex`; say if the column should come back.
- B, not yet: Cov. of "P-ref, scanned after the sweeps": poses exist, the coverage needs the coverage script (`rgbd-us/tools/check_coverage.py`, not in this repository).
- Answers to the checks in the table above: the F2 map errors were logged. F1-val is **not** among the ORB-SLAM3 splits (no `runs/slam-2XX*`): those cells are group C, dropped under D3.
- C: only P-ref has oracle networks (`v2-5XXA-exam`, `v2-5XXA-generic`). The oracle cells of the other phantom sets would need training, not only inference.
- No rule (9 cells, Table V): odometry jitter; pose regression F1-val, shape, strict, jitter (`runs/sys-learned-2XX` exists, not checked); hybrid shape, strict; classical self-made map strict, jitter.

**C. Real gaps (a run is needed, never ORB-SLAM3).**
| Gap | Run | Decision |
|---|---|---|
| Oracle on scene-change and occlusion rows | inference with existing oracle checkpoints | optional; the key coverage rows already have an oracle |
| Pose regression, hybrid, odometry, classical on sets that show `--` | own implementations, training PC | not needed for Experiment 6 (the claim is the failure behaviour, not a ranking); remove the cells or rows |
| Anchor ablations on F1-val only (n = 2) | none | leave; settings were chosen on F1-val on purpose |

### 5.7 New failure table (no run; **waiting for the threshold**)

Sweeps by outcome for the proposed system and ORB-SLAM3 per mode, as `n (%)`: bounded, large error, no pose. Source: existing per-sweep errors, including the 89 re-scored runs. The threshold for "large error" is fixed before counting and is not tuned on the test sets. Script: `tools/paper/failure_table.py`, which writes the LaTeX rows. Keep the total at 5 tables, so it replaces rows of Table V rather than adding a sixth table.

**Decision needed: the threshold.** It must be fixed before the counts are seen. Facts that bear on it, all from existing numbers: the proposed system's worst occluded sweep is 8.4 mm; ORB-SLAM3's silent failures are 13 to 132 mm; but the proposed system's absolute error without covering scans is also large (F2-large 9.40, F2-subj2 11.54 mm mean), so a threshold near 10 mm would count many uncovered-scan sweeps of the proposed system as failures. That is a true result, but it must be stated: the table then shows bounded and detectable failure only for the occlusion block, and coverage failures remain silent (as the Discussion already says). Options: (a) one threshold, for example 10 mm, for all blocks; (b) a threshold relative to the covered-scan error of the same set, with the rule written in the text. Whichever is chosen, report both systems with the same rule.

**State:** `tools/paper/failure_table.py` written; tested only with a meaningless threshold and the counts hidden. **Waiting for the threshold** (no default; `--threshold` is required). Blocks: the 63 test sweeps (ours; ORB-SLAM3 full SLAM refined and as tracked, localisation only, each frame relocalised) and occlusion (P-rearr1 + P-rearr2, none / 30 % / 60 %, with the complete runs of section 3). Command: `python tools/paper/failure_table.py --threshold <mm> --out runs/paper_final/numbers`.

### 5.8 Still open in `main.tex`
- Remaining `--` cells: Table V (odometry jitter; pose regression shape, strict, jitter; hybrid shape, strict; classical self-made strict, jitter; ORB-SLAM3 strict), Table IV (Oracle column except P-ref and F2; Cov. of "P-ref, scanned after the sweeps"), Table III (Ref., Map err., Seeds in the ablation block). Fix by layout or by removing the cell or row (5.6 A and C); not done yet because it changes the tables, not only numbers.
- Red items for the user: Experiment 6 fairness labels `\tbd`, phantom manufacturer, sweep direction and length, ethics approval, TODO bib entries, `\NUMQ` and `\tbd` before submission.

## 5.9 One reporting rule for every table (v8, new)

**Rule.** Every outcome row reports, over the same sweeps, `absolute error m ± s` and `shape error m ± s`, with `n`. Mean of per-sweep medians, SD between sweeps (ddof = 1). Over-set headline (F2): mean ± SD over the five sets.

**Diagnostics are not outcome columns.** Map error, anchor error, jitter, relative motion, coverage and median inliers describe the map or the signal. They go in their own tables or text, never in the same column as an outcome.

**Ablation table `tab:s_ablation` (supplement S2).** Every row = full system with one change, on F1-test (n = 5), self-made map, 2 s. Columns: Configuration | Data | n | Abs. | Shape. Noise floor: seed SD about 0.06 mm (F1-test, three seeds). Camera-correction block uses F2-large and F2-subj2. Skeleton is in `supp.tex`; red `[?]` = not yet computed.

### Runs needed (no ORB-SLAM3)

| # | What | Type | Output |
|---|------|------|--------|
| R1 | Train 20, 40, 80 epochs (self-made F1-test labels) | 3 trainings | rows "20/40/80 epochs" |
| R2 | Train with geometric augmentation | 1 training | row |
| R3 | Train with full-resolution input (30 epochs is not comparable; use 120 or state it) | 1 training | row |
| R4 | PnP instead of Kabsch | test time only | row |
| R5 | Re-score only: scan-before-only, real-time, causal, no smoothing, no loop closures, no Tcorr, Tcorr refit on F2-large / F2-subj2 | no training | rows |
| R6 | Re-score shape and SD for all systems of Table V (F1-test, F2) from existing exports; retrain only if an export is missing | no training | Table V and S7 |

### Script `tools/paper/table_stats.py` (new analysis code only)

Reads all `runs/` exports and writes one long table `runs/paper_final/stats_long.csv`: system, variant, set, sweep, abs median, shape median. Then writes every LaTeX row as `m ± s` (one function, one format). Commands (conda env `usrgbd`):

```
python tools/paper/table_stats.py --runs runs --out runs/paper_final/stats_long.csv
python tools/paper/table_stats.py --latex runs/paper_final/stats_long.csv --out runs/paper_final/tables/
```

### Moved out of the ablation table
- Jitter rows: supplement S7, own table (system | set | jitter).
- Anchor rows (single-frame): text in S3 only, with Kabsch anchors from `coverage_error.md`.
- Old values 6.3 / 5.4 / 5.1 / 3.4 / 15.8 / 6.5 / 7.3 (anchor error on F1-val) are not outcome values; they go to `content.tex`.

## 6. Where to run

Nothing is required on the training PC. Tier 1 (B1, B2, B3) is closed. Analysis machine only: `gap_check.py`, `failure_table.py`, the optional M10 figure and, if wanted, the oracle inference from 5.6 C. Plain `python ...` commands in the conda env `usrgbd`.

## 7. Outputs to keep

```
runs/paper_final/
  README.md              decisions D1-D4, dates
  CODE_HASH  GIT_STATUS_AT_RUN.txt  ENV.txt  ORBSLAM3_BUILD.txt
  slam-<split>[-mode]/   ORB-SLAM3 re-scored at 2 s (89 runs)
  numbers/               missing_numbers.json, missing_numbers_report.md, persweep_orbslam.{csv,tex}
  coverage_error.md
  shape-occ-ours.md
```