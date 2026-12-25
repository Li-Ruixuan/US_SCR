# Tasks for the coding session: last checks for the paper

Set names: Ref-F1 = 3XX, Ref-F2 = 4XXA, Rearr-F1 = 4XXB, Rearr-F2 = 4XXC + 4XXD (one set, 10 sweeps), Arm-F = 4XXE, Ref-P = 5XXA, Rearr-P1 = 5XXB, Rearr-P2 = 5XXC, Arm-P = 5XXD, Empty-P = 5XXE.

| Order | Task | Type | Needed? |
|---|---|---|---|
| 1 | ORB-SLAM3 repeats: check, finish, score | already started, real-time playback | yes |
| 2 | Inlier gate check | localization only, about 2 to 4 h | yes |
| 3 | Fig. 3 and Fig. 4 panels | export only | yes |
| 4 | Distance figure for the supplement | re-scoring only | supplement |
| 5 | Coverage check without the tracker | stored results only | yes |
| 6 | SCR as a check for ORB-SLAM3 | stored results only | yes, the user decides later if it goes into the paper |
| 7 | Length measurement | stored results, part B needs the user | part A yes, part B optional |
| 8 | Rearr-P2 without loop closures | one map and one training, about 70 min plus tracking | optional, ask the user first |

## 0. Rules

1. New code only in `tools/paper/`. Do not change the proposed system or ORB-SLAM3.
2. No git commit or push.
3. Never overwrite or delete an existing run. Use new folder names.
4. **Never run anything else while ORB-SLAM3 is running.** It plays the sequences in real time, so other load can change its result. Start tasks 2 and 8 only when no ORB-SLAM3 process is running.
5. For every error, use the **room-503 correction and the robust alignment** (`refit_correction.robust_A`). Do not use the old correction from Ref-F1.
6. Report every result as it is. Do not repeat a run because its result looks bad.
7. If a check fails, print `CHECK FAILED`, stop that task and report it.

## 1. ORB-SLAM3 repeats under occlusion

The full instructions are in `orb_slam3_repeats.md` (blocks A, B and C). Two things are new:

- The table values in its sections 1 and 3 use the **old** correction. Score with rule 5 and compare the first runs with these values instead (mm):

| Set | Occluder | Localization only: mean (worst) | Each image relocalized: mean (worst) |
|---|---|---|---|
| Rearr-P1 | none | 1.55 (2.64) | 1.51 (2.62) |
| Rearr-P1 | 30 % | 17.81 (132.06) | 1.70 (2.86) |
| Rearr-P1 | 60 % | 3.31 (12.89) | 1.80 (2.95) |
| Rearr-P2 | none | 2.12 (2.57) | 2.25 (2.56) |
| Rearr-P2 | 30 % | 2.27 (2.56) | 2.04 (2.72) |
| Rearr-P2 | 60 % | 2.41 (2.74) | 1.95 (2.80) |

- The threshold for a failed sweep stays at 10 mm, and 5 and 20 mm are also reported. The worst sweep of the proposed system is now 9.85 mm, just below 10 mm, so all three thresholds must be in the report.

Steps:

1. List which runs of blocks A, B and C are complete, incomplete or missing.
2. Finish the missing runs, one at a time.
3. Score them as described in sections 4 and 5 of `orb_slam3_repeats.md`.
4. Also give, per run, the largest share of images above 10 mm in a sweep, because the median can hide a partial failure.

Output: `runs/paper_final/slam_repeats/report.md` and `per_sweep.csv`.

## 2. Inlier gate check

**Why:** the gate of 400 inliers was chosen after test results were known. The paper says so. This check shows how much the results depend on it. Poses below 400 inliers were never stored, so the images must be localized again.

Use the existing networks and self-made maps. **No training and no mapping.** Set only the gate for the sweep images to 0. Do not change the gate inside self-mapping.

Track these again:

- all sets with their exam-view map: Ref-F1, Ref-P, Rearr-P1, Rearr-P2, Arm-P, Empty-P
- all sets with their generic map: Ref-F2, Rearr-F1, Rearr-F2, Arm-F, Ref-P, Rearr-P1, Rearr-P2, Arm-P, Empty-P
- the occluded sweeps: Rearr-P1 and Rearr-P2, 30 % and 60 %, exam-view map
- the outdated map: Rearr-P2 with the generic map of Rearr-P1

Steps:

1. Before the long run, test one sweep and print the expected total time.
2. Store every pose with its inlier count. Count the images for which the solver gives no pose at all.
3. **Check:** apply the gate of 400 to the new poses, then smooth. The errors must agree with `report_step2.md`, section B. If RANSAC is not seeded identically, small differences are possible: report the largest one, and stop if it is above 0.05 mm for a set mean.
4. Apply no gate and gates of 200, 400 and 600. Apply the gate **before** the smoothing, as in the system.

Report, for every set and gate:

- absolute error and shape error: mean, SD and worst sweep
- share of images that pass the gate
- share of images without a pose after smoothing

Output: `runs/paper_final/gate_sensitivity.md`. Start with one summary table: set, scan, absolute error for no gate / 200 / 400 / 600.

## 3. Figure panels

Same size, view and colors as the current figures. Only the 10 mm scale bar inside the images.

- **Fig. 3 (a), (b):** Ref-F1, run-314. It is now the median sweep. run-317, used before, is now the worst one.
- **Fig. 3 (c), (d):** Rearr-F2, run-415. Expected: absolute 7.13 mm, shape 2.43 mm.
- **Fig. 4:** Rearr-P2, run-517, with its own exam-view map and with the outdated generic map of Rearr-P1. Expected: 3.07 and 34.10 mm.

Print the error values of every panel. Expected for run-314: absolute 2.19 mm.

## 4. Distance figure for the supplement (section S8)

Use stored results. Draw the figure of the error against the distance of the probe marker to the tracker again, and recalculate:

- the rank correlation between error and distance, for each set and scan
- the error at the near and the far end of the distance range

## 5. Coverage check without the tracker

**Why:** the paper says that missing coverage can be found with the poses of the system itself. So far, coverage was computed only from tracker poses.

Compute the coverage again for every set and scan, with the same rule (a room-scan pose within 30 mm and 10 degrees), but only with poses of the system: self-mapped poses of the room scan and localized poses of the sweep. Use the smoothed sweep poses. No tracker pose and no alignment to the tracker may enter.

Report for every set and scan: coverage from the tracker, coverage from the system, and whether each is below the limit of 80 %. State clearly every case in which the tracker shows missing coverage and the system does not.

## 6. SCR as a check for ORB-SLAM3

**Question:** does the proposed system flag the sweeps on which ORB-SLAM3 fails?

Use stored poses only. No new tracking.

1. **Bring both systems into one frame without the tracker.** Both maps were made from the same room-scan images. Fit one rigid transformation between the ORB-SLAM3 poses and the self-mapped poses of these images, with the robust fit of `robust_A`. Report the median remaining difference in mm.
2. For every sweep image, compute the distance between the two smoothed poses at the US image center. Use the same camera correction as in the paper for each system.
3. **Main rule, fixed now:** an image is flagged if the distance is above 20 mm. A sweep is flagged if more than 10 % of its images are flagged. Also report image limits of 10, 15 and 30 mm. Do not choose the rule after seeing the results.
4. Ground truth from the tracker, only for scoring: an ORB-SLAM3 sweep has failed if its absolute error is above 10 mm, or if more than 10 % of its images are above 10 mm. Report both definitions separately.
5. Use all ORB-SLAM3 runs in localization only: runs 1 to 3, all occlusion runs and all finished repeats.

Report, separately for scans with at least 90 % coverage and for the others:

- failed sweeps that were flagged, and failed sweeps that were missed
- correct sweeps that were flagged (false alarms)
- the number of **different** sweeps that failed, because the runs repeat the same sweeps
- for each failed sweep: errors of both systems, share of flagged images, inlier count of the proposed system

False alarms are expected with poor coverage, because the proposed system is then displaced itself. Report them. A disagreement does not show which system is wrong, so do not claim this.

## 7. Length measurement

**Why:** a co-author asks for one measure with clinical meaning. A vessel diameter lies almost within one US image, so it hardly depends on the pose. A length along the sweep does.

**Part A, automatic (no annotation).** For each sweep, take pairs of images whose centers are 50, 100 and 150 mm apart according to the tracker. Skip a distance if the sweep is too short. Compute the distance between the two image centers with the tracker poses and with the poses of the system. Report the absolute difference in mm and in percent: median per sweep, then mean and SD per set. Use every set with its exam-view and generic scan.

**Part B, with anatomy (needs the user, ask first).** Print US images of Ref-F1 and of one phantom set in which two bone landmarks at different positions along the sweep are visible. The user marks each landmark once, as image number and pixel. Place the same pixels with the tracker poses and with the system poses, and compare the two lengths. Since both use the same marks, the annotation does not favor one of them. Repeat the marking once, to report how much it varies.

## 8. Optional: Rearr-P2 without loop closures

Ask the user before starting. All ablations are on Ref-F1, on which self-mapping was developed. This run tests the loop closures on an independent set.

- exam-view scan of Rearr-P2 (room-507), self-mapping without loop closures, then the final network with the standard settings and seed 0
- track run-517 to run-524
- report absolute and shape error (mean, SD, worst sweep) and the map error
- compare with the full system: absolute 2.49 ± 1.26, shape 1.96 ± 1.07, map error 1.88 mm

## 9. Bring back to the writing chat

1. `runs/paper_final/slam_repeats/report.md` and `per_sweep.csv`
2. `runs/paper_final/gate_sensitivity.md`
3. one short `tasks_report.md` with the values of tasks 3 to 8 and all failed checks
