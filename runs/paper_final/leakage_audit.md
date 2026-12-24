# Data leakage audit (read only, 24 Dec 2026)

Sources: git history of this repository (`git log`, commit hashes and dates below), `summary.md`, `note.md`, `README.md`,
`/data2/u0137815/rgbd-us/note_RPR.md`, the stored configs (`runs/*/config.json`, `runs/*/map.json`,
`runs/*/scr_track.json`, `runs/*/slam_eval.json`) and the code. Nothing was run or changed for this audit except
read-only listings (image lists, frame counts). "Not documented" = no source found.

Set names: Val-F = 2XX (validation), Ref-F1 = 3XX, Ref-F2 / Rearr-F1 / Rearr-F2 / second volunteer / Arm-F = 4XX A–E,
Ref-P / Rearr-P1 / Rearr-P2 / Arm-P / Empty-P = 5XX A–E.

## Timeline (the frame for every answer)

| Date | Event | Source |
|---|---|---|
| 9 Oct | 2XX and 3XX recorded (same afternoon) | `frames.csv` timestamps; `note_RPR.md` l.95–96 |
| 14 Oct | 4XX recorded | `frames.csv`; `note_RPR.md` l.97–105 |
| Oct (rgbd-us) | classical pipeline, odometry, learned baselines developed; 3XX and 4XX evaluated ("held-out test") | `note_RPR.md` l.7, 75, 97, 198–199 |
| 21–31 Oct | SCR network and solver developed in this repo (`scr_anchor.py`), 3XX and 4XX results produced throughout | commits `1ceece42` (21 Oct) … `b2ad05f1` (28 Oct, smoothing), `e44e9a57` (29 Oct, real time); `summary.md` Table E |
| 2–3 Nov | self-mapping (`scr_map.py`) written: ICP seed, rounds, pose graph, loop closures, camera correction; final 3XX and 4XX maps | commits `8990db8e`, `7cac83e8`, `c5e92f5c`, `d6b39372`, `5c52703d`, `ebd87b2f` (all 2 Nov); `note.md` l.40–75 ("Results without a tracker (3 Nov)") |
| 5 Nov | 5XX recorded (13:46–15:34); recording plan written the same day | `frames.csv`; commit `a06c4b5e` (5 Nov 16:13) |
| 6 Nov | 5XX reporting rule fixed (exam-view scan = protocol); `scr_map.py` seed fix after the room-504 mapping failed; 5XX maps and tracks | `note.md` l.77, 209; commit `c601104c` (6 Nov) |
| 7–11 Nov | ORB-SLAM3 baseline (settings, relocalisation patch, modes), occlusion test, seeds, leakage check | commits `f5a8e0b5` (7 Nov) … `e0840f12` (11 Nov); `summary.md` §4.10–4.11 |
| 24 Dec | camera correction refitted on room-503; robust alignment for all maps (decided after the refit results) | `camera_correction_step2.md`; `runs/paper_final/refit_correction/` |

After 2 Nov, `scr_anchor.py` changed only for the synthetic occluder (`d644fc37`, 9 Nov; `8c75ebdb`, 11 Nov) and
`scr_map.py` only for the seed fix (`c601104c`, 6 Nov): `git log --after=2026-11-04 -- scr_anchor.py scr_map.py dataloader.py geometry.py scr.py`.

## Summary table

| Item | Data used | Risk | Source | What the paper must say |
|---|---|---|---|---|
| Network and training recipe (v2: big head, clean labels, 120 epochs, AdamW, photometric augmentation) | 2XX (Polaris labels) | low | `summary.md` Table E l.144–147, §4.1, §4.5 l.402; `paper_runs.py` l.107 | chosen on Val-F |
| Training variants rejected (frozen encoder, rendered views, 240 epochs, confidence head) | **4XX A** | low (nothing adopted) | `summary.md` l.410–420 (rule fixed in advance, 29 Oct) | Ref-F2 served as validation for rejected training variants |
| Pose solver: Kabsch on depth instead of PnP; 256 samples, 20 mm | 2XX | low | `summary.md` Table E l.156; §2.2 l.290 | chosen on Val-F |
| SCR instead of pose regression | 3XX and 4XX anchors | low (method choice, large margin) | `summary.md` Table E l.155 | — (design, not tuning) |
| **Inlier gate 400** | all splits incl. 3XX, 4XX | **high (documented)** | `summary.md` §4.5 l.406: "kept (chosen after seeing the tests: report ungated too)"; Table E l.158 | state that the gate was chosen after the 3XX/4XX results; report ungated values (not documented as done) |
| Single network instead of SIFT odometry + pose graph | **4XX mean** (6.54 vs 6.48) | **high** | `summary.md` Table E l.161 ("odometry dropped") | the system design (odometry dropped) was decided on the 4XX test results |
| Smoothing window 2 s; real-time windows (0.25 s causal, 1 s with 0.25 s delay) | 2XX | low | `summary.md` l.296, 335; code `b2ad05f1` (28 Oct), `e44e9a57` (29 Oct) | chosen on Val-F (adoption check shown on 3XX) |
| Smoothing internals (Tukey scale, degree, min. poses, rotation weight) | not documented | low–not documented | `scr_anchor.py smooth_poses` (from `b2ad05f1`, 28 Oct) | not documented on which data |
| Self-mapping: seed, rounds, join gates 60 / 400, reach, ICP thresholds | **3XX** (2XX failed to map) | **high** | `scr_map.py` defaults in `8990db8e`, `7cac83e8` (2 Nov); `summary.md` §8.1 l.663–667 (3XX); `note.md` l.64 (2XX fails) | self-mapping was developed on Ref-F1, a test set |
| Pose graph: edges 1/5/15/30, σ_p 10 mm (σ 30 mm tried), loop closures (radius 150 mm, k 3), edge rejection 50 mm | **3XX** | **high** | `d6b39372`, `ebd87b2f` (2 Nov); `summary.md` l.665 (prior 10 vs 30 mm on 3XX); `note.md` l.48 ("Loop closures … Adopted", 3XX); edge rejection: date not documented separately | developed on Ref-F1 |
| Seed fix (move the seed 1 s later if its ICP fails) | **5XX room-504** (mapping failure, before any 5XX test error of that map) | low–medium | commit `c601104c` (6 Nov), its `note.md` diff (room-504 instructions) | one mapping fix was made after a 5XX scan failed to map |
| Camera correction (paper at present) | fitted on **3XX** room scans against the tracker | **high** (for 3XX) | `runs/repro/map-3XX/map.json`; every other map `--cam-calib-from runs/repro/map-3XX/map.json` | now replaced: fitted on room-503 (Ref-P session) — state this; Ref-P is not independent of it |
| Robust alignment for all maps (new) | decided **after** seeing the refit results on all sets (incl. 5XX) | medium | `camera_correction_step2.md` (24 Dec); justification in `report_step2_A.md` | method chosen after results; Kabsch values in the supplement |
| Coverage limit 80 % | 2XX/3XX (86–93 %) and 4XX (0–14 %) known; fixed before 5XX | low | `note_RPR.md` l.117 (protocol "lessons from 4XX"); `note.md` 5XX plan (5 Nov) | fixed before Experiment 5XX, from 2XX–4XX experience |
| 5XX reporting rule (exam-view = headline) | fixed 6 Nov, before the 5XX analysis | low | `note.md` l.77, 209; `summary.md` l.445 | as stated |
| Sweeps in training/mapping | none (44 networks, 16+ maps: room scans only) | none | listing of `runs/*/config.json` `runs` and `map.json` `scan_runs` (this audit) | — |
| Tracker in the tracker-free system | image selection, segment breaks, seed choice, hand–eye and US calibration, camera correction and alignment fit | medium | `dataloader.py` (usable rows, segments), `scr_map.py` l.680–681, seed l.718–719; `scr_map.align_calib`; `T_marker_cam.npy` | list these uses (section 4) |
| Alignment and correction on room-scan images only | room scans only | none | `scr_map.map_errors` (items = scan rows, l.680–681); `slam_baseline.py evaluate` l.183–188; `refit_correction.py load_map` | as stated |
| Classical pipeline settings | 2XX (rgbd-us); **gate recovery on run-404 (4XX)** | medium (favours the baseline) | `note_RPR.md` l.75; `summary.md` Table E l.166 | gate recovery of the hybrid was chosen on a 4XX sweep |
| ORB-SLAM3 settings | defaults + 1250 features; relocalisation patch after failures seen on test runs | medium (less tuning than ours) | `summary.md` l.502; `README.md` l.194–199; `slam_baseline.py` l.257 | ORB-SLAM3 was not tuned; patch added after observing lost tracking |

## 1. Settings

See the summary table. Additional points:
- **Data each value was chosen on:** the training recipe, solver, smoothing windows and real-time windows on 2XX
  (rule "every setting is chosen on 2XX validation", `note.md` l.106; `summary.md` l.263, 281). Exceptions:
  the inlier gate (chosen after the tests, `summary.md` l.406), the odometry decision (4XX mean, Table E l.161),
  rejected training variants (4XX A, l.410), and every self-mapping value (3XX, 2 Nov).
- **Changed after a 3XX/4XX/5XX result:** the self-mapping and pose-graph values were set while 3XX results were
  looked at (first map 12.78 mm → pose graph → loop closures → final 2.34 mm on 3XX; `summary.md` §8.1 l.663–667,
  `note.md` l.40–48). The 3XX camera correction is part of that loop. After 3 Nov nothing in the pipeline changed
  except the seed fix (6 Nov) and, today, the correction (room-503) and the robust alignment.
- Seed of training: default `--seed 0` (`scr_anchor.py` l.875); seeds 1 and 2 only as repeats (section 6).
- Rounds: fixed number of steps per round (2000 / 1500) and stop rule 0.5 %: in `scr_map.py` from 2 Nov
  (`8990db8e`); data: not documented beyond 3XX.

## 2. Self-mapping

- Developed on **3XX**, 2 Nov: first map (`runs/map-3XX`, 15.3 mm camera, 12.78 mm tracking), pose graph
  (`runs/map-3XX-graph`), loop closures and camera correction (`runs/repro/map-3XX`, 1.96 mm, 2.34 mm tracking)
  (`summary.md` §8.1 l.661–667; `note.md` l.40–48). 2XX was tried as validation and failed to map well (`note.md`
  l.64, 73; this audit's refit check: 5.23 mm median, 1 s motion p90 32 mm).
- **Before 4XX evaluation?** No: 4XX had been recorded (14 Oct) and evaluated with Polaris labels and the classical
  pipeline before (`note_RPR.md`); its tracker-free maps were made on 3 Nov with the settings fixed on 3XX the day
  before (`note.md` l.40–55), not retuned on 4XX (only a diagnostic correction refit on 4XX C, `note.md` l.69, not
  used in the paper).
- **Before 5XX?** Yes, except the seed fix (6 Nov, triggered by the room-504 mapping failure, commit `c601104c`).

## 3. Images

No training, mapping or label step reads a sweep. The 44 networks in `runs/v2map-*`, `runs/repro/v2map-*`,
`runs/abl-3XX-*` train on `room-*` only (their `config.json` `runs`), and every map's `map.json` lists only
`room-*` in `scan_runs` (listing in this audit). The 3XX map uses room-302, recorded **after** all 3XX sweeps, and
room-301, recorded after run-313/314 (`runs/paper_final/recompute/report.md` §D1, §G); Ref-P's exam-view map
(room-502) was recorded after run-508 and run-507 (§G). Room scans recorded after sweeps are images of the same
session, not sweep images.

## 4. Tracker in the tracker-free system

| Use | Effect | Source |
|---|---|---|
| Room-scan images without a tracker pose are dropped before mapping ("usable" rows) | images lost per map: 3XX 235 of 3591 (6.5 %), 4XX A 0, B 18 (0.8 %), C 0; 5XX A exam 0, A generic 0, B exam 0, **B generic 133 (4.9 %)**, C exam 0, C generic 0, E exam 0, E generic 32 (1.2 %); room-503 33 (1.8 %); 2XX 20 (0.4 %) | `dataloader.py` (`RPRDataset` usable rows); counts from this audit (`frames.csv` empty pose) |
| Tracker dropouts split the scans and sweeps into segments | mapping items and the smoothing restart at segment breaks; smoothing across the breaks gives identical results (leakage check) | `summary.md` l.599 (11 Nov); `scr_anchor.py` track (segments) |
| Start (seed) image | the first usable row of the first scan, i.e. the first image **with a tracker pose** | `scr_map.py` l.718–719 |
| Hand–eye calibration (marker → camera) | places the US image relative to the camera (`T_cam_us = T_mc^-1 · rigid`); from two calibration sessions with the tracker (9 Oct) | `scr_anchor.py` track (P = inv(T_mc) @ rigid @ scaling); `note_RPR.md` l.81 |
| US calibration | from TUS-REC (pinhead method) | `paper/main.tex` l.328 |
| Camera correction X | fitted against the tracker poses of one room scan (paper: 3XX; new: room-503) | `scr_map.align_calib`; `runs/repro/map-3XX/map.json`; `refit_correction.py` |
| Scale and units | metric depth of the RGB-D camera (mm), no scale from the tracker | `dataloader.py`, `slam_baseline.py` (depth in mm) |
| Sweep images without a tracker pose | not tracked/evaluated (usable rows need a pose) | `dataloader.py`; `scr_anchor.py` track |

## 5. Evaluation

The alignment A and the correction X are fitted on room-scan images only: `scr_map.map_errors` uses
`items` = rows of `scan_runs` (`scr_map.py` l.680–685); `slam_baseline.py evaluate` fits "alignment + camera
calibration on the room scan only" (l.183–188); the refit (`refit_correction.py`, `refit_step2.py`) uses
`load_map` (room-scan items). No sweep enters A or X.

## 6. Selection

| Result | Runs made | In the paper | First complete run? |
|---|---|---|---|
| Ref-F1 seeds | seed 0, 1, 2 (`runs/repro/track-v2map-3XX(-seed1/2)`) | seed 0 | yes (default) |
| 5XX seeds | seed 0, 1, 2 per exam-view set | seed 0 | yes |
| ORB-SLAM3 localisation | runs 1–3 per split (`-loc`, `-loc-r2`, `-loc-r3`) | run 1 | yes |
| ORB-SLAM3 occlusion, stopped runs | Rearr-P2 60 % loc (original stopped) → `loc-r4`; reloc → `reloc-r2` (two cases) | the complete replacements | first **complete** run; `loc-r2`, `loc-r3` of Rearr-P2 60 % were not completed (`b4_orbslam.log`: r2 started 20 Nov 23:24, no completion line) |
| ORB-SLAM3 repeats, removed folders | `slam-5XXB-exam-occ30-loc-r3` existed (`b4_orbslam.log`: "SKIP … exists") but is absent now; commit `6e450128` (20 Nov) "Remove … two stopped ORB-SLAM3 runs" | — | removal reason for `occ30-loc-r3` not documented |
| Ref-F1 map | `runs/map-3XX` (2 Nov, first code), `map-3XX-graph`, then `runs/repro/map-3XX` (final code, 3 Nov) | repro | not the first run: the final map is the result of developing the method on 3XX (section 2) |
| Ablation runs on Ref-F1 | failed/stopped attempts logged (`runs/paper_final/abl_3XX.failed.log`, `abl_3XX.stopped.log`, removed 11 Dec from the working tree, in git history) | the complete runs | first complete runs (reruns after technical failures) |
| Volume-figure sweeps | chosen by rank (median / middle sweep) | as the rule | yes (rule) — with the new correction Ref-F1 run-317 is no longer the median |
| Camera correction | 3XX (paper), 4XX C own refit (diagnostic, not used), room-503 (new) | room-503 | chosen by the rule fixed before the test errors (`camera_correction_refit.md` §2) |

## 7. Baselines

- **Classical pipeline:** settings chosen on 2XX (`note_RPR.md` l.75: "settings chosen on validation (2XX run-205,
  run-211)"); the hybrid's **gate recovery** was chosen on run-404, a 4XX test sweep (`summary.md` Table E l.166).
  Pose-graph σ checked on 2XX (l.167). Care comparable to ours for the anchors, but the gate recovery uses a test sweep.
- **ORB-SLAM3:** default RGB-D settings with 1250 features and the viewer off (`summary.md` l.502; `slam_baseline.py`
  l.257); why 1250 instead of another value: not documented. The localisation-mode relocalisation patch was added
  after observing that "every sweep after the first one or two was 0 % posed" (`README.md` l.196); on which split this
  was seen: not documented (runs of 8–9 Nov were on the test splits). The correction for ORB-SLAM3 was fitted the same
  way as ours (3XX at present; room-503 in the refit). **ORB-SLAM3 was not tuned on any data**, while our system was
  tuned on 2XX and developed on 3XX: less care for the baseline, which makes the comparison conservative for
  ORB-SLAM3's result (it is better despite no tuning).

## Which test sets are fully independent of all choices?

- **Ref-F1 (3XX): not independent.** Self-mapping, pose graph, loop closures and the paper's camera correction were
  developed and fitted on it; the gate was chosen after its results.
- **4XX (Ref-F2, Rearr-F1, Rearr-F2, second volunteer, Arm-F): not fully independent.** The odometry decision used the
  4XX mean, the gate was chosen after the 4XX results, and Ref-F2 served as validation for (rejected) training
  variants. The self-mapping settings were not tuned on 4XX.
- **Ref-P (5XX A): not independent of the new correction** (fitted on room-503 of the same session).
- **Rearr-P1, Rearr-P2, Arm-P, Empty-P (5XX B–E): the most independent.** Recorded after the pipeline was fixed (2–3
  Nov); reporting rule fixed before their analysis. Remaining dependencies: the robust alignment was chosen after
  seeing all refit results (24 Dec), the gate (chosen before 5XX, on 3XX/4XX), and for Rearr-P1 generic the seed fix
  made after its mapping failed (no test error involved). No set is fully independent of every choice; 5XX B–E come
  closest, and Rearr-P2, Arm-P and Empty-P have none of the set-specific exceptions above.
