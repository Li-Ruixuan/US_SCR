# Definitions of the map error, the anchor error and the relative motion

Written by `tools/paper/measure_definitions.py` from stored results only. Each value is recomputed from the file given and checked against the paper at two decimals (printed checks at the end).

## 1. Map error

**Code:** `scr_map.py` `map_errors()` (l. 152–182), called by `write_outputs()`; stored as `map.json` → `final` → `pos_mm_median`.

1. **Median** over the room-scan frames (`np.percentile(dt, 50)`), not the mean.
2. **Only the frames the self-mapping placed** (a finite map pose), out of all usable room-scan rows with a tracker pose. After the final pass a frame needs ≥ 400 Kabsch inliers (`--gate-far`) to get the network pose; frames placed earlier (network or depth ICP) that fail it keep their earlier pose and are still counted.
3. **Camera-centre position only** (`‖t_est − t_gt‖`, mm). Rotation is reported separately (`rot_deg_median`), not combined.
4. **One value per map**. It is computed after the alignment A **and** the camera correction Tcorr (X), fitted jointly on the same frames (`align_calib`: A on the view points 1 m in front of each camera, then a robust joint fit). So the paper's "after the alignment A" should say "after the alignment A and the camera correction $\Tcorr$".

| Set | Map | Room scans | Map error (median) | p90 | Frames placed / usable | Tcorr in the fit |
|---|---|---|---|---|---|---|
| P-ref | `runs/map-5XXA-exam/map.json` | room-502 | 2.65 | 6.90 | 2694 / 2694 (100 %) | yes |
| P-rearr1 | `runs/map-5XXB-exam/map.json` | room-505 | 2.41 | 4.35 | 1798 / 1798 (100 %) | yes |
| P-rearr2 | `runs/map-5XXC-exam/map.json` | room-507 | 2.17 | 8.39 | 2649 / 2649 (100 %) | yes |
| P-people (P-rearr2's map) | `runs/map-5XXC-exam/map.json` | room-507 | 2.17 | 8.39 | 2649 / 2649 (100 %) | yes |
| P-empty | `runs/map-5XXE-exam/map.json` | room-509 | 4.32 | 6.92 | 1795 / 1795 (100 %) | yes |
| F1-test | `runs/repro/map-3XX/map.json` | room-301, room-302 | 1.96 | 4.08 | 3356 / 3356 (100 %) | yes |

## 2. Anchor error

**Code:** SCR anchors: `scr_anchor.py` `evaluate()` (l. 512–572) with `localize_kabsch`; error `pose_err()` (l. 321). Classical anchors: `baselines/anchoring.py evaluate`, field `anchors` of `anchor_eval_*.json`. Aggregation as in `tools/paper/two_decimals.py` (`anchor`, `sys_anchors`, `cov_pooled`).

1. **Aggregation:**
   - SCR anchors 1.84 / 6.02: per-sweep **median** of the solved frames, then the **mean over the sweeps**; F2 = mean of the five set values.
   - Classical anchors 2.64 / 5.34: the same (per-sweep median, mean over sweeps; F2 = mean of the five sets). All anchors of the run enter, also those the classical system rejected.
   - Pose regression 15.3 / 49.0: **not stored** in this repository (rgbd-us, no per-frame file); the aggregation cannot be checked here.
   - Pooled 2.76 / 6.62: **median over all frames pooled** over 10 evaluations (covered 294 frames, not covered 1417); not per sweep. The 10 evaluations include cross-session ones (F2-new's network on F2-small and F2-large; F1-val's network on F1-test).
2. **Sampling:** SCR: every 30th usable row (`--every 30`, about one per second at 30 fps; dropped rows are skipped, so not exactly 1 s). Classical: every 1 s (`--interval 1.0`). Frame counts in the table below.
3. **Camera position error only** (mm, `err_mm`); rotation is stored separately (`err_deg`). Single image, no smoothing, no odometry: yes for the SCR anchors (`evaluate` localises each frame alone). The classical anchors are also single-image localisations (SIFT against room-scan keyframes), but their keyframe retrieval uses the system's odometry (`retrieval: odometry` in the stored args), so they are not fully independent of it.
   - Network: the SCR anchors use the networks trained on **tracker labels** (`runs/v2-*`, oracle map), not the self-made map. The paper should say so where it gives 1.84 / 6.02 and 2.76 / 6.62.
4. **Per-sweep values exist** for SCR and classical anchors:

| Anchors | F1-test: mean ± SD (n sweeps; frames) | F2: mean of 5 sets ± SD over sets | F2: all sweeps pooled, mean ± SD (n) |
|---|---|---|---|
| SCR | 1.84 ± 0.32 (5; 140 solved of 140) | 6.02 ± 1.46 | 6.13 ± 2.19 (26) |
| Classical | 2.64 ± 0.47 (5; 130 anchors) | 5.34 ± 1.44 | 5.47 ± 1.62 (26) |
| Pose regression | not stored | not stored | not stored |

Per F2 set (mean ± SD over its sweeps, n):

| Set | SCR anchors | Classical anchors | Sources |
|---|---|---|---|
| F2-new | 5.44 ± 1.83 (8; 348 frames) | 5.28 ± 1.47 (8; 334 anchors) | `runs/v2-4XXA/eval_test_4XXA_kabsch/scr_eval.json`; `runs/sys-classical-r-4XXA/anchor_eval_classical-odometry-odo-classical-vo-test_4XXA-recover3-startanchor-test_4XXA.json` |
| F2-small | 5.65 ± 1.21 (4; 155 frames) | 3.17 ± 0.41 (4; 150 anchors) | `runs/v2-4XXB/eval_test_4XXB_kabsch/scr_eval.json`; `runs/sys-classical-r-4XXB/anchor_eval_classical-odometry-odo-classical-vo-test_4XXB-recover3-startanchor-test_4XXB.json` |
| F2-large | 4.79 ± 1.26 (4; 155 frames) | 5.96 ± 0.26 (4; 148 anchors) | `runs/v2-4XXC/eval_test_4XXC_kabsch/scr_eval.json`; `runs/sys-classical-r-4XXC/anchor_eval_classical-odometry-odo-classical-vo-test_4XXC-recover3-startanchor-test_4XXC.json` |
| F2-subj2 | 8.56 ± 2.22 (6; 234 frames) | 7.12 ± 1.38 (6; 222 anchors) | `runs/v2-4XXC/eval_test_4XXD_kabsch/scr_eval.json`; `runs/sys-classical-r-4XXD/anchor_eval_classical-odometry-odo-classical-vo-test_4XXD-recover3-startanchor-test_4XXD.json` |
| F2-arm | 5.66 ± 2.21 (4; 152 frames) | 5.18 ± 0.73 (4; 146 anchors) | `runs/v2-4XXC/eval_test_4XXE_kabsch/scr_eval.json`; `runs/sys-classical-r-4XXE/anchor_eval_classical-odometry-odo-classical-vo-test_4XXE-recover3-startanchor-test_4XXE.json` |

SCR F1-test: `runs/v2-3XX/eval_train_3XX_kabsch/scr_eval.json`; classical F1-test: `runs/sys-classical-r-3XX/anchor_eval_classical-odometry-odo-classical-vo-train_3XX-recover3-startanchor-train_3XX.json`.

## 3. Relative motion

**Code:** `tools/us_analysis.py` `sweep_metrics()` (l. 504–528), `shape` command; speckle: `main_speckle()` (l. 327–491).

1. **What is compared:** for frames t and t + k of the same segment, the relative pose of frame t in frame t + k (`inv(T_{t+k}) T_t`) of the system against that of the tracker, applied to the 5 US-image points. "Rows" are **frame indices** (rows of `frames.csv`, 30 per second), not US-image pixel rows; both frames must have a US image and a pose. k = 8 and 30 rows (0.27 and 1 s). The speckle comparison's "1 / 4 / 8 frames" are the same kind of rows (k = 1, 4, 8).
2. **Out-of-plane error:** the component **along the US-plane normal** (z of the US frame) of the difference between the two relative motions, |Δz|, averaged over the 5 points (mm). It is not the full translation; in-plane is the norm of the x, y components and is stored separately.
3. **Aggregation:** **median over the frame pairs of each sweep, then mean over the sweeps** (5 F1-test sweeps). All values are on **F1-test**:

| System | 8 rows | 30 rows | Source |
|---|---|---|---|
| proposed, self-made map | 0.37 ± 0.09 | 0.62 ± 0.21 | `runs/repro/track-v2map-3XX/poses/*_scr-track.json (recomputed with us_analysis.sweep_metrics)` |
| oracle map (SCR, tracker-made map) | 0.37 ± 0.11 | 0.62 ± 0.23 | `runs/shape-final.json ['3XX|scr-track']` |
| classical pipeline, tracker-made map | 0.29 ± 0.10 | 0.62 ± 0.23 | `runs/shape-final.json ['3XX|anchored-pgo-classical-odometry-odo-classical-vo-train_3XX-recover3-startanchor-train_3XX']` |
| classical odometry only | 0.28 ± 0.11 | 0.54 ± 0.20 | `runs/shape-final.json ['3XX|classical-vo-train_3XX']` |

   So 0.29 / 0.62 is the classical pipeline (tracker-made map), 0.28 / 0.54 classical odometry alone, and 0.37 / 0.62 both the self-made and the oracle map.
   - Speckle comparison (camera 0.07 / 0.19 / 0.24 vs. speckle 0.19 / 0.78 / 1.83 mm): **median over all frame pairs pooled** over the F1-test sweeps (not per sweep), one pair start every 5 rows. The speckle value is the one **with the tracker's sign** (an upper bound for speckle: correlation gives only |z|).
   - The "camera" in that comparison is **not the proposed system**: it is `runs/volume3d-final/3XX/poses/*anchored-pgo-scr-*.json`, the hybrid (SCR anchors + odometry, pose graph) of an earlier run (27 Oct). The paper should say "the camera-based system" or re-run it on the proposed system's exports.
4. **Same pairs:** yes. A pair enters only if both frames have a pose in the system export, and speckle and system are scored on the same pairs:

| k (rows) | camera system (median, pairs) | speckle, tracker sign (median, pairs) |
|---|---|---|
| 1 | 0.07 (471) | 0.19 (471) |
| 4 | 0.19 (470) | 0.78 (470) |
| 8 | 0.24 (459) | 1.83 (459) |

## Where the paper's wording differs from the code

- Map error: computed after the alignment A **and** Tcorr; median over the frames the mapping placed.
- Anchor error: SCR anchors come from the networks trained with tracker labels (oracle map); the pooled 2.76 / 6.62 is a median over all frames, the per-system anchor values a mean of per-sweep medians.
- "Once per second": every 30th usable row for SCR, every 1 s for classical.
- Relative motion: "rows" are frame indices; out-of-plane is the normal component only; speckle compares against the hybrid system of 27 Oct, not the proposed system; speckle values use the tracker's sign.
- The 5 US points (all measures): centre and four inner points at ¼ and ¾ of the width, not the image corners (see `main.tex` l. 383).

## Printed checks

```

## 1. Map error: map.json 'final' (scr_map.py map_errors)
P-ref: map-5XXA-exam, scans ['room-502']: pos_mm_median 2.6531, mapped 2694 of 2694 room-scan frames (100.0 %), view points at 1 m 3.51, rotation 0.356 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] P-ref map error: got 2.65, expected 2.65
  [ok] P-ref: frames in poses_*.json = mapped frames: 2694 vs 2694
P-rearr1: map-5XXB-exam, scans ['room-505']: pos_mm_median 2.4096, mapped 1798 of 1798 room-scan frames (100.0 %), view points at 1 m 3.86, rotation 0.343 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] P-rearr1 map error: got 2.41, expected 2.41
  [ok] P-rearr1: frames in poses_*.json = mapped frames: 1798 vs 1798
P-rearr2: map-5XXC-exam, scans ['room-507']: pos_mm_median 2.1698, mapped 2649 of 2649 room-scan frames (100.0 %), view points at 1 m 3.34, rotation 0.268 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] P-rearr2 map error: got 2.17, expected 2.17
  [ok] P-rearr2: frames in poses_*.json = mapped frames: 2649 vs 2649
P-people (P-rearr2's map): map-5XXC-exam, scans ['room-507']: pos_mm_median 2.1698, mapped 2649 of 2649 room-scan frames (100.0 %), view points at 1 m 3.34, rotation 0.268 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] P-people (P-rearr2's map) map error: got 2.17, expected 2.17
  [ok] P-people (P-rearr2's map): frames in poses_*.json = mapped frames: 2649 vs 2649
P-empty: map-5XXE-exam, scans ['room-509']: pos_mm_median 4.3163, mapped 1795 of 1795 room-scan frames (100.0 %), view points at 1 m 2.92, rotation 0.244 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] P-empty map error: got 4.32, expected 4.32
  [ok] P-empty: frames in poses_*.json = mapped frames: 1795 vs 1795
F1-test: repro/map-3XX, scans ['room-301', 'room-302']: pos_mm_median 1.9630, mapped 3356 of 3356 room-scan frames (100.0 %), view points at 1 m 2.64, rotation 0.187 deg, camera correction yes (31.7 mm, 1.51 deg)
  [ok] F1-test map error: got 1.96, expected 1.96
  [ok] F1-test: frames in poses_*.json = mapped frames: 3356 vs 3356

## 2. Anchor error
SCR anchors F1-test: runs/v2-3XX/eval_train_3XX_kabsch/scr_eval.json (ckpt runs/v2-3XX/best.pt), every 30 usable rows, 140 frames, 140 solved; per-sweep medians run-313 1.70, run-314 2.17, run-315 1.91, run-316 1.37, run-317 2.04; mean 1.8399 +- 0.3161 (n 5 sweeps)
SCR anchors F2-new: runs/v2-4XXA/eval_test_4XXA_kabsch/scr_eval.json (ckpt runs/v2-4XXA/best.pt), every 30 usable rows, 348 frames, 348 solved; per-sweep medians run-401 4.05, run-402 6.51, run-403 5.85, run-404 8.98, run-405 6.19, run-406 3.55, run-407 3.75, run-408 4.66; mean 5.4417 +- 1.8294 (n 8 sweeps)
SCR anchors F2-small: runs/v2-4XXB/eval_test_4XXB_kabsch/scr_eval.json (ckpt runs/v2-4XXB/best.pt), every 30 usable rows, 155 frames, 155 solved; per-sweep medians run-409 6.08, run-410 5.59, run-411 4.02, run-412 6.90; mean 5.6481 +- 1.2120 (n 4 sweeps)
SCR anchors F2-large: runs/v2-4XXC/eval_test_4XXC_kabsch/scr_eval.json (ckpt runs/v2-4XXC/best.pt), every 30 usable rows, 155 frames, 155 solved; per-sweep medians run-413 3.82, run-414 6.58, run-415 4.03, run-416 4.73; mean 4.7895 +- 1.2557 (n 4 sweeps)
SCR anchors F2-subj2: runs/v2-4XXC/eval_test_4XXD_kabsch/scr_eval.json (ckpt runs/v2-4XXC/best.pt), every 30 usable rows, 234 frames, 234 solved; per-sweep medians run-418 6.65, run-419 6.70, run-420 11.99, run-421 7.56, run-423 10.60, run-424 7.86; mean 8.5603 +- 2.2152 (n 6 sweeps)
SCR anchors F2-arm: runs/v2-4XXC/eval_test_4XXE_kabsch/scr_eval.json (ckpt runs/v2-4XXC/best.pt), every 30 usable rows, 155 frames, 152 solved; per-sweep medians run-425 6.44, run-426 6.79, run-427 7.04, run-428 2.37; mean 5.6610 +- 2.2057 (n 4 sweeps)
SCR anchors F2: mean of the 5 set means 6.0201 +- 1.4636 (SD over sets); over the 26 sweeps pooled 6.1265 +- 2.1901
  [ok] SCR anchors F1-test: got 1.84, expected 1.84
  [ok] SCR anchors F2 (mean of set means): got 6.02, expected 6.02
classical anchors F1-test: runs/sys-classical-r-3XX/anchor_eval_classical-odometry-odo-classical-vo-train_3XX-recover3-startanchor-train_3XX.json, interval 1.0 s, 130 anchors (130 accepted by the system; all 130 enter the error); mean 2.6432 +- 0.4674 (n 5 sweeps)
classical anchors F2-new: runs/sys-classical-r-4XXA/anchor_eval_classical-odometry-odo-classical-vo-test_4XXA-recover3-startanchor-test_4XXA.json, interval 1.0 s, 334 anchors (334 accepted by the system; all 334 enter the error); mean 5.2848 +- 1.4715 (n 8 sweeps)
classical anchors F2-small: runs/sys-classical-r-4XXB/anchor_eval_classical-odometry-odo-classical-vo-test_4XXB-recover3-startanchor-test_4XXB.json, interval 1.0 s, 150 anchors (150 accepted by the system; all 150 enter the error); mean 3.1749 +- 0.4081 (n 4 sweeps)
classical anchors F2-large: runs/sys-classical-r-4XXC/anchor_eval_classical-odometry-odo-classical-vo-test_4XXC-recover3-startanchor-test_4XXC.json, interval 1.0 s, 148 anchors (148 accepted by the system; all 148 enter the error); mean 5.9591 +- 0.2625 (n 4 sweeps)
classical anchors F2-subj2: runs/sys-classical-r-4XXD/anchor_eval_classical-odometry-odo-classical-vo-test_4XXD-recover3-startanchor-test_4XXD.json, interval 1.0 s, 222 anchors (218 accepted by the system; all 222 enter the error); mean 7.1182 +- 1.3775 (n 6 sweeps)
classical anchors F2-arm: runs/sys-classical-r-4XXE/anchor_eval_classical-odometry-odo-classical-vo-test_4XXE-recover3-startanchor-test_4XXE.json, interval 1.0 s, 146 anchors (146 accepted by the system; all 146 enter the error); mean 5.1819 +- 0.7314 (n 4 sweeps)
classical anchors F2: mean of the 5 set means 5.3438 +- 1.4371; over the 26 sweeps pooled 5.4712 +- 1.6234
  [ok] classical anchors F1-test: got 2.64, expected 2.64
  [ok] classical anchors F2 (mean of set means): got 5.34, expected 5.34
pooled over 10 evaluations: covered median 2.7552 (294 frames), not covered median 6.6216 (1417 frames)
  v2-3XX/eval_train_3XX_kabsch: 140 solved frames, 134 covered
  v2-4XXA/eval_test_4XXA_kabsch: 348 solved frames, 18 covered
  v2-4XXA/eval_test_4XXB_kabsch: 155 solved frames, 7 covered
  v2-4XXA/eval_test_4XXC_kabsch: 155 solved frames, 11 covered
  v2-4XXB/eval_test_4XXB_kabsch: 155 solved frames, 19 covered
  v2-4XXC/eval_test_4XXC_kabsch: 155 solved frames, 0 covered
  v2-4XXC/eval_test_4XXD_kabsch: 234 solved frames, 0 covered
  v2-4XXC/eval_test_4XXE_kabsch: 152 solved frames, 21 covered
  bigclean-2XX/eval_train_2XX_run-205+run-211_kabsch: 77 solved frames, 58 covered
  bigclean-2XX/eval_train_3XX_kabsch: 140 solved frames, 26 covered
  [ok] pooled covered: got 2.76, expected 2.76
  [ok] pooled not covered: got 6.62, expected 6.62

## 3. Relative motion (out-of-plane error between frames 8 / 30 rows apart, F1-test)
proposed, self-made map: runs/repro/track-v2map-3XX/poses/*_scr-track.json (recomputed with us_analysis.sweep_metrics): out-of-plane 8 rows 0.3652 +- 0.0928, 30 rows 0.6231 +- 0.2131 (n 5 sweeps); in-plane 8 rows 0.4612; true out-of-plane motion 8 rows 3.02 mm
  [ok] proposed, self-made map out-of-plane 8 rows: got 0.37, expected 0.37
  [ok] proposed, self-made map out-of-plane 30 rows: got 0.62, expected 0.62
oracle map (SCR, tracker-made map): runs/shape-final.json ['3XX|scr-track']: out-of-plane 8 rows 0.3684 +- 0.1072, 30 rows 0.6231 +- 0.2293 (n 5 sweeps); in-plane 8 rows 0.4974; true out-of-plane motion 8 rows 3.01 mm
  [ok] oracle map (SCR, tracker-made map) out-of-plane 8 rows: got 0.37, expected 0.37
  [ok] oracle map (SCR, tracker-made map) out-of-plane 30 rows: got 0.62, expected 0.62
classical pipeline, tracker-made map: runs/shape-final.json ['3XX|anchored-pgo-classical-odometry-odo-classical-vo-train_3XX-recover3-startanchor-train_3XX']: out-of-plane 8 rows 0.2939 +- 0.1035, 30 rows 0.6214 +- 0.2305 (n 5 sweeps); in-plane 8 rows 0.5188; true out-of-plane motion 8 rows 3.01 mm
  [ok] classical pipeline, tracker-made map out-of-plane 8 rows: got 0.29, expected 0.29
  [ok] classical pipeline, tracker-made map out-of-plane 30 rows: got 0.62, expected 0.62
classical odometry only: runs/shape-final.json ['3XX|classical-vo-train_3XX']: out-of-plane 8 rows 0.2777 +- 0.1121, 30 rows 0.5353 +- 0.1956 (n 5 sweeps); in-plane 8 rows 0.6078; true out-of-plane motion 8 rows 3.01 mm
  [ok] classical odometry only out-of-plane 8 rows: got 0.28, expected 0.28
  [ok] classical odometry only out-of-plane 30 rows: got 0.54, expected 0.54
speckle: runs/us-speckle-3XX/us_speckle.json, args gaps [1, 4, 8], every 5, system runs/volume3d-final/3XX/poses/*anchored-pgo-scr-*.json
  error keys (first 4): 1|US, Polaris sign (upper bound), 1|system, 1|US, system sign, 1|fused, tau 1 mm

speckle values (median over pairs)
  1 rows: camera system 0.06728127859495868 (471 pairs), speckle with tracker sign 0.19067241925306086 (471 pairs)
  [ok] speckle comparison, system, 1 rows: got 0.07, expected 0.07
  [ok] speckle comparison, speckle, 1 rows: got 0.19, expected 0.19
  [ok] speckle and system on the same pairs, 1 rows: 471 vs 471
  4 rows: camera system 0.18562353024348532 (470 pairs), speckle with tracker sign 0.7754315522970799 (470 pairs)
  [ok] speckle comparison, system, 4 rows: got 0.19, expected 0.19
  [ok] speckle comparison, speckle, 4 rows: got 0.78, expected 0.78
  [ok] speckle and system on the same pairs, 4 rows: 470 vs 470
  8 rows: camera system 0.24493352320688286 (459 pairs), speckle with tracker sign 1.8325429794066828 (459 pairs)
  [ok] speckle comparison, system, 8 rows: got 0.24, expected 0.24
  [ok] speckle comparison, speckle, 8 rows: got 1.83, expected 1.83
  [ok] speckle and system on the same pairs, 8 rows: 459 vs 459
```

CHECK FAILED: none

---

## Update for the writing chat (12 Dec 2026)

All values above were reproduced (`CHECK FAILED: none`). Prompts for `main.tex` / `supp.tex` (not edited by the coding
chat):

1. **Map error** (where it is defined): "the median camera-centre error over the room-scan frames placed by the
   self-mapping, against the tracker after the alignment $\mathbf{A}$ and the camera correction $\Tcorr$". One value
   per map: P-ref 2694, P-rearr1 1798, P-rearr2 / P-people 2649, P-empty 1795, F1-test 3356 frames (all placed).
2. **Anchor error** (where it is defined): "the camera-position error of single-image localisation every 30th frame
   (about once per second), without smoothing or odometry, with the network trained on tracker labels; per-sweep
   median, mean over the sweeps". Values with SD: SCR 1.84 ± 0.32 (F1-test) and 6.02 ± 1.46 (F2, SD over the five
   sets); classical 2.64 ± 0.47 and 5.34 ± 1.44. Pose regression 15.3 / 49.0: not stored, no SD.
   - The frame-level coverage values 2.76 / 6.62 are a **median over all frames** pooled over 10 evaluations (294
     covered, 1417 not covered frames), not a mean of sweeps: say "pooled median" there.
3. **Relative motion** (table of motion between nearby frames): "out-of-plane error: the component along the US-plane
   normal of the difference between the estimated and the tracked relative motion of frames 8 or 30 frames apart
   (0.27 / 1 s), mean over the five US points; per-sweep median, mean over the five F1-test sweeps". Rows of the table:
   classical pipeline (tracker-made map) 0.29 / 0.62, classical odometry alone 0.28 / 0.54, proposed system with the
   self-made map 0.37 / 0.62 (oracle map also 0.37 / 0.62).
4. **US points** (`main.tex` l. 383): replace "(i.e., the centre and corners)" with "(the centre and four points at one
   quarter and three quarters of the image width)".

### Speckle comparison: rerun on the proposed system — DONE

The stored "camera" values 0.07 / 0.19 / 0.24 mm were from the hybrid system (SCR anchors of the tracker-labelled
network `v2-3XX` + classical odometry, run of 27 Oct), not the proposed system. Rerun on 12 Dec with the proposed
system's poses (`runs/repro/track-v2map-3XX/poses/*_scr-track.json`), the same settings (1 / 4 / 8 frames apart, a pair
every 5 frames, 12 mm patches) and the same speckle curve (fixed on F1-val, `runs/us-speckle-2XX/curve.json`). Result:
`runs/paper_final/us-speckle-3XX-proposed/us_speckle.md`.

| Frames apart | Proposed system | Speckle (tracker's sign) | Pairs | (old: hybrid / speckle) |
|---|---|---|---|---|
| 1 | **0.07** | **0.18** | 496 | 0.07 / 0.19 |
| 4 | **0.25** | **0.79** | 491 | 0.19 / 0.78 |
| 8 | **0.39** | **1.85** | 479 | 0.24 / 1.83 |

Out-of-plane error (component along the US-plane normal, mean over the 5 US points), **median over all frame pairs
pooled** over the 5 F1-test sweeps; both methods on the same pairs. Speckle correlation gives only the size of the
motion, so its sign is taken from the tracker: a best case for speckle.

Prompt for `supp.tex` l. 301: replace "but the camera is more accurate between nearby frames (0.07 / 0.19 / 0.24\,mm
vs.\ 0.19 / 0.78 / 1.83\,mm for speckle over 1 / 4 / 8 frames)" with:

```latex
but the proposed system is more accurate between nearby frames (0.07 / 0.25 / 0.39\,mm vs.\ 0.18 / 0.79 / 1.85\,mm
for speckle over 1 / 4 / 8 frames, median over frame pairs, \Ftest{}; speckle with the tracker's sign)
```

The same old numbers are also in `main.tex` l. 573: replace "Between nearby frames, the camera was more accurate than
speckle decorrelation (0.07 / 0.19 / 0.24\,mm vs.\ 0.19 / 0.78 / 1.83\,mm over 1 / 4 / 8 frames)." with:

```latex
Between nearby frames, the proposed system was more accurate than speckle decorrelation (0.07 / 0.25 / 0.39\,mm vs.\ 0.18 / 0.79 / 1.85\,mm over 1 / 4 / 8 frames, speckle with the tracker's sign).
``` Note: 0.39 at 8 frames is
a median over pooled pairs; the 0.37 of the table of motion between nearby frames is a per-sweep median averaged over
sweeps (all frame pairs). Keep the two definitions apart; do not put 0.39 in that table.
