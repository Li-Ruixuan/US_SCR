# Paper numbers recomputed from stored results (tools/paper/recompute_numbers.py)

Stored results only: no mapping, training, tracking or ORB-SLAM3 run.

CHECK FAILED: none

## A. Forearm means, generic scan

Mean of the set means (SD between the set means), mm. 4 sets = Ref-F2, Rearr-F1, Rearr-F2, Arm-F; 5 sets = the same with the second volunteer (4XXD).

| Value | 4 sets, mean (SD) | 5 sets, mean (SD) | per set (A, B, C, D, E) | source |
|---|---|---|---|---|
| Proposed, absolute | 7.0155 (1.8123) | 7.9203 (2.5607) | 5.04, 6.55, 9.40, 11.54, 7.07 | runs/track-v2map-4XX?/scr_track.json ('smoothed 2 s') |
| Proposed, shape | 2.5903 (0.4453) | 2.6929 (0.4487) | 2.94, 2.40, 2.05, 3.10, 2.98 | sweep_metrics on runs/track-v2map-4XX?/poses |
| Oracle map, absolute | 5.6978 (0.4532) | 6.4840 (1.8012) | 5.14, 5.77, 5.63, 9.63, 6.25 | runs/track-4XX?/scr_track.json |
| Oracle map, shape | 3.1762 (0.6713) | 3.1739 (0.5813) | 2.92, 2.66, 2.96, 3.16, 4.16 | runs/shape-final.json '4XX?|scr-track' |
| Map error | 3.6332 (0.8102) | 3.5784 (0.7123) | 4.82, 2.99, 3.36, 3.36, 3.36 | runs/map-4XX{A,B,C,C,C}/map.json final pos_mm_median |
| Classical pipeline, absolute | 4.3759 (0.7206) | 4.7644 (1.0697) | 4.24, 3.41, 4.90, 6.32, 4.95 | runs/sys-classical-r-4XX? (pgo us_median) |
| Hybrid, absolute | 5.8065 (0.6439) | 6.5717 (1.7995) | 4.99, 5.75, 5.94, 9.63, 6.55 | runs/sys-v2r-4XX? (pgo us_median) |
| Odometry only, absolute | 12.0495 (2.6198) | 12.1876 (2.2897) | 15.09, 11.28, 8.89, 12.74, 12.93 | runs/shape-final.json '4XX?|classical-vo' |
| Anchor error, SCR | 5.3851 (0.4096) | 6.0201 (1.4636) | 5.44, 5.65, 4.79, 8.56, 5.66 | runs/v2-4XX?/eval_test_4XX?_kabsch (mean of sweep medians) |
| Anchor error, classical | 4.9001 (1.2007) | 5.3438 (1.4371) | 5.28, 3.17, 5.96, 7.12, 5.18 | runs/sys-classical-r-4XX? anchors (mean of sweep medians) |
| ORB-SLAM3 localisation only, run 1 | 9.2945 (9.8120) | 8.3666 (8.7471) | 4.47, 3.80, 4.91, 4.66, 24.00 | runs/paper_final/slam-4XX?-loc/slam_eval.json |
| ORB-SLAM3 loc. run 1 without 4XXE run-426 | 4.4952 (0.4983) | 4.5272 (0.4374) | 4.47, 3.80, 4.91, 4.66, 4.80 | the same, Arm-F without run-426 |

The classical and hybrid absolute errors are the pose-graph `us_median` of the system runs (as in the paper); the map error of 4XXD and 4XXE is Rearr-F2's map (their map).

## B. US-only method of Li et al.

What the numbers are: Li et al.'s accumulated error `e_acc` (its paper metric: mean distance over every 4th pixel of the US image, all frames, relative to the first frame of a segment), mean over the segments of a set. It is **not** the absolute error of this paper (5 US-image points, aligned map, median over the sweep). Zero motion is the same metric for a probe that does not move. Source: `runs/li-transfer/<variant>-<set>/li_transfer.json` (`studies/li_baseline.py transfer eval`).

| Variant | Set | Weights | Segments | e_acc, US network | e_acc, zero motion |
|---|---|---|---|---|---|
| ft-3XX | train_3XX | `runs/li-transfer/ft-2XX/saved_model/best_model` | 6 | 75.2155 | 57.7974 |
| ft-4XXA | test_4XXA | `runs/li-transfer/ft-2XX/saved_model/best_model` | 8 | 125.4346 | 49.3256 |
| ft-4XXD | test_4XXD | `runs/li-transfer/ft-2XX/saved_model/best_model` | 6 | 81.7264 | 53.2608 |
| scratch-3XX | train_3XX | `runs/li-transfer/scratch-2XX/saved_model/best_model` | 6 | 56.0386 | 57.7974 |
| scratch-4XXA | test_4XXA | `runs/li-transfer/scratch-2XX/saved_model/best_model` | 8 | 49.1043 | 49.3256 |
| scratch-4XXD | test_4XXD | `runs/li-transfer/scratch-2XX/saved_model/best_model` | 6 | 52.4072 | 53.2608 |
| zeroshot-2XX-asis | train_2XX | `runs/li-repro-M2/saved_model/best_validation_dist_model` | 2 | 199.3285 | 31.8916 |
| zeroshot-2XX-swap | train_2XX | `runs/li-repro-M2/saved_model/best_validation_dist_model` | 2 | 218.3264 | 31.8916 |
| zeroshot-3XX | train_3XX | `runs/li-repro-M2/saved_model/best_validation_dist_model` | 6 | 128.9582 | 57.7974 |

The test sets are only F1-test (`train_3XX`, i.e. Ref-F1), Ref-F2 (`test_4XXA`) and the second volunteer (`test_4XXD`); zero-shot only on Ref-F1. The 2XX rows are the training session (F1-val), not test sets. Each range is over these sets, one trained model per variant (fine-tuned and from scratch: trained on 2XX). So "on all sweeps" is not right: no other set was run.

| Range over the test sets | with 4XXD (3XX, 4XXA, 4XXD) | without 4XXD (3XX, 4XXA) |
|---|---|---|
| zero-shot | 128.96–128.96 (n = 1) | 128.96–128.96 (n = 1) |
| fine-tuned | 75.22–125.43 (n = 3) | 75.22–125.43 (n = 2) |
| from scratch | 49.10–56.04 (n = 3) | 49.10–56.04 (n = 2) |
| zero motion | 49.33–57.80 (n = 3) | 49.33–57.80 (n = 2) |

## C. Missing cells

### C1. Shape error (mean (SD) over sweeps per set; F2: mean of set means (SD between set means))

| System | Ref-F1 | F2, 4 sets | F2, 5 sets | per F2 set (A, B, C, D, E) | source |
|---|---|---|---|---|---|
| Odometry only | 6.2283 (1.7735), n = 5 | 6.2386 (1.7927) | 6.6632 (1.8198) | 4.95, 6.58, 4.78, 8.36, 8.64 | runs/shape-final.json '<set>|classical-vo' |
| Classical pipeline | 2.4748 (0.6363), n = 5 | 3.2721 (0.6945) | 3.3392 (0.6199) | 3.10, 2.47, 3.36, 3.61, 4.15 | runs/shape-final.json '<set>|anchored-pgo-classical-...' (exports of runs/sys-classical-r-<set>) |
| ORB-SLAM3, localisation only (run 1) | 1.2909 (0.5723), n = 5 | 2.8192 (3.1040) | 2.5746 (2.7432) | 1.44, 1.09, 1.28, 1.60, 7.47 | runs/paper_final/slam-<set>-loc/poses |
| Hybrid | not stored | not stored | not stored | – | runs/sys-v2r-*: per-sweep errors only, no pose exports |

Note: the classical exports count frames with a US image only; their absolute error (F2, 5 sets 4.7534) differs slightly from the table's pose-graph value.

### C2. Full SLAM on Arm-F sweep 2 (run-426)
- online poses (`runs/paper_final/slam-4XXE-online`, `online.txt`): **3.7597**
- trajectory refined at shutdown (`runs/paper_final/slam-4XXE`, `CameraTrajectory.txt`): **2.7552**
- each image relocalised (`runs/paper_final/slam-4XXE-reloc`): 4.3595
The paper's 2.76 is the **refined** trajectory, not the online poses. With online poses it is 3.76.

### C3. Arm-P (5XXD)
- ORB-SLAM3 full SLAM, online poses: mean 1.5243 (SD 0.1762), worst sweep 1.7500, n = 4 (`runs/paper_final/slam-5XXD-exam-online`)
- ORB-SLAM3 localisation only, shape: 1.7354 (SD 1.1750), n = 4 (`runs/paper_final/slam-5XXD-exam-loc/poses`)

### C4. Arm-F sweep 2 (run-426), shape error
- proposed system: absolute 6.9724, shape **3.6127** (`runs/track-v2map-4XXE`)
- ORB-SLAM3 localisation only, loc: absolute 81.5877, shape **22.8554**; error of the image centre: 90th percentile 96.6 mm, 82 % of the images above 10 mm (`runs/paper_final/slam-4XXE-loc`)
- ORB-SLAM3 localisation only, loc-r2: absolute 4.5977, shape **13.2139**; error of the image centre: 90th percentile 47.6 mm, 27 % of the images above 10 mm (`runs/paper_final/slam-4XXE-loc-r2`)
- ORB-SLAM3 localisation only, loc-r3: absolute 25.3962, shape **25.3303**; error of the image centre: 90th percentile 62.6 mm, 51 % of the images above 10 mm (`runs/paper_final/slam-4XXE-loc-r3`)
Run 2 has a low median (4.60) but fails on part of the sweep: its shape error is larger than its absolute error. The median hides the failed part.

### C5. Ref-F1, oracle map from the first 20 s and 40 s of each scan
| Scan length | absolute, mean (SD) | shape | coverage of the sweep viewpoints (mean over sweeps; range) | source |
|---|---|---|---|---|
| first 20 s | 3.0043 (0.4606), n = 5 | not stored (raw poses only, no pose exports) | 83.5 % (64.8–99.3) | `runs/track-v2-3XX-scan20` |
| first 40 s | 2.0313 (0.3915), n = 5 | not stored (raw poses only, no pose exports) | 92.9 % (81.2–99.3) | `runs/track-v2-3XX-scan40` |
| full scans | 1.8547 (0.3183), n = 5 | 1.5653 | 93.6 % (83.0–99.3) | `runs/track-3XX` |
Coverage as Table I (a sweep pose is covered if a room-scan pose lies within 30 mm and 10°, both scans pooled), with the scans cut to their first 20 / 40 s of tracker poses.

## D. Facts

### D1. Recording order of Ref-F1 (3XX), 9 Oct 2026

| Run | start | end | duration (s) |
|---|---|---|---|
| run-313 | 14:19:20 | 14:19:50 | 30 |
| run-314 | 14:19:57 | 14:20:27 | 30 |
| room-301 | 14:20:53 | 14:21:53 | 60 |
| run-315 | 14:22:03 | 14:22:33 | 30 |
| run-316 | 14:22:44 | 14:23:14 | 30 |
| run-317 | 14:23:21 | 14:23:51 | 30 |
| room-302 | 14:25:24 | 14:26:24 | 60 |

room-301 was recorded after run-313 and run-314; room-302 after all sweeps. The paper's map (`runs/repro/map-3XX/map.json`) uses room-301, room-302. The strict protocol (supplement) uses room-301 only and tests run-315 to run-317.

### D2. Empty-P with the generic scan: inlier gate before smoothing

| Sweep | images | pass the 400-inlier gate | median inliers |
|---|---|---|---|
| run-529 | 886 | 100.0 % | 1545 |
| run-530 | 706 | 100.0 % | 1413 |
| run-531 | 882 | 100.0 % | 1428 |
| run-532 | 872 | 100.0 % | 1386 |
| **all** | 3346 | **100.0 %** | **1439** |
Source: `runs/track-v2map-5XXE-generic/poses.npz` (inliers of every tracked image); the mean over sweeps of scr_track.json 'raw' coverage is 100.0 %.

### D3. Arm-P (5XXD): example images
- `runs/paper_final/recompute/armP_run-525.jpg`: 12 RGB frames, evenly spaced over the sweep
- `runs/paper_final/recompute/armP_run-526.jpg`: 12 RGB frames, evenly spaced over the sweep
- `runs/paper_final/recompute/armP_run-527.jpg`: 12 RGB frames, evenly spaced over the sweep
- `runs/paper_final/recompute/armP_run-528.jpg`: 12 RGB frames, evenly spaced over the sweep
Visual check of the sheets (coding chat): in **all 4 sweeps** a person's arm (dark red sleeve) reaches into the view several times, mostly from the right edge, covering a small part of the image (roughly the right fifth or less) for a few seconds at a time; at the very start of run-526, run-527 and run-528 (probe placed, before the sweep) it covers about half of the image. No person is seen moving in the background: the set is an arm in view, as the new name Arm-P says.

## E. Sweep length (tracker poses)

US-image centre (pixel 320, 240) placed with the tracker pose of every exported image (the proposed system's exports, every 2nd row); path length on the positions smoothed by a centred moving average (1 s main; 0.5 and 2 s for comparison), summed within tracker segments (no length across marker loss); straight distance between the first and the last centre; duration from the first to the last exported image.

| Set | n | path length, mm (1 s) | 0.5 s | 2 s | straight, mm | duration, s | Spearman ρ (length, shape), p |
|---|---|---|---|---|---|---|---|
| Ref-F1 | 5 | 292.2 (276.7–468.9) | 320.9 (282.2–494.0) | 277.1 (263.7–432.4) | 25.3 (17.5–117.3) | 29.0 (28.4–29.5) | 0.10, 0.873 |
| Ref-F2 | 8 | 341.2 (250.3–1012.0) | 355.0 (262.5–1044.8) | 320.4 (231.1–955.5) | 18.0 (13.2–116.7) | 38.6 (37.2–59.0) | 0.12, 0.779 |
| Rearr-F1 | 4 | 316.9 (308.1–347.5) | 337.4 (325.9–364.8) | 296.0 (279.4–329.1) | 25.2 (18.4–28.6) | 38.5 (38.0–39.5) | 0.20, 0.800 |
| Rearr-F2 | 4 | 281.5 (216.3–315.3) | 294.3 (241.0–328.8) | 266.9 (185.1–302.7) | 20.4 (16.8–22.8) | 38.7 (38.0–38.9) | -0.40, 0.600 |
| second volunteer | 6 | 306.2 (276.2–329.7) | 317.9 (296.5–349.1) | 291.8 (254.3–303.7) | 11.7 (9.8–16.1) | 38.7 (38.7–39.2) | 0.89, 0.019 |
| Arm-F | 4 | 422.0 (264.6–527.8) | 446.3 (282.5–560.8) | 385.1 (242.3–490.4) | 77.1 (16.3–139.8) | 38.7 (37.4–38.9) | 0.80, 0.200 |
| Ref-P | 8 | 383.0 (351.0–457.7) | 392.1 (359.7–470.4) | 364.0 (314.8–429.9) | 45.3 (28.8–109.2) | 59.9 (59.9–60.0) | -0.29, 0.493 |
| Rearr-P1 | 8 | 444.3 (353.4–506.4) | 461.1 (361.1–519.5) | 409.6 (341.9–479.3) | 78.4 (18.9–127.5) | 59.8 (59.6–60.0) | 0.48, 0.233 |
| Rearr-P2 | 8 | 412.2 (304.2–490.3) | 419.9 (309.1–497.6) | 394.9 (291.1–475.7) | 76.7 (5.9–149.7) | 59.8 (59.6–59.9) | 0.19, 0.651 |
| Arm-P | 4 | 490.7 (332.4–610.4) | 507.8 (347.0–640.3) | 465.7 (309.0–567.9) | 37.7 (6.8–82.2) | 59.9 (59.9–59.9) | 0.20, 0.800 |
| Empty-P | 4 | 410.7 (259.4–483.7) | 420.0 (265.4–508.1) | 393.2 (248.4–449.6) | 83.9 (33.5–119.4) | 59.4 (58.9–59.9) | -0.60, 0.400 |
| all sweeps | 63 | 363.6 (216.3–1012.0) | 380.6 (241.0–1044.8) | 342.8 (185.1–955.5) | 28.8 (5.9–149.7) | 59.0 (28.4–60.0) | -0.01, 0.921 |

Values: median (minimum–maximum). Per set n is 4–8 sweeps, so the per-set ρ are weak evidence.

## F. Proposed against ORB-SLAM3 (supplement)

Absolute error, 2 s smoothing (ORB-SLAM3 from `runs/paper_final/slam-<set><mode>`). Difference = ORB-SLAM3 minus proposed; bootstrap over sweeps (10 000 resamples, seed 0, fresh for each row); two-sided Wilcoxon. Sweeps without a pose in either system are left out (n).

| Mode | Sweeps | n | ORB-SLAM3 lower | mean difference | 95 % CI | Wilcoxon p |
|---|---|---|---|---|---|---|
| full SLAM, refined at shutdown | with 4XXD (63) | 63 | 50 | -2.2849 | -2.9901 to -1.6181 | 1.3e-07 |
| full SLAM, refined at shutdown | without 4XXD (57) | 57 | 44 | -1.6934 | -2.2679 to -1.1274 | 2.8e-06 |
| full SLAM, online poses | with 4XXD (63) | 63 | 51 | -2.0096 | -2.6369 to -1.4032 | 2.8e-07 |
| full SLAM, online poses | without 4XXD (57) | 57 | 45 | -1.4992 | -2.0059 to -0.9784 | 6.3e-06 |
| localisation only, run 1 | with 4XXD (63) | 63 | 49 | -0.6783 | -2.3881 to 2.1603 | 8.9e-06 |
| localisation only, run 1 | without 4XXD (57) | 57 | 43 | -0.0250 | -1.7576 to 2.9790 | 0.00016 |
| localisation only, run 2 | with 4XXD (63) | 63 | 51 | -2.0434 | -2.6794 to -1.4386 | 1.1e-07 |
| localisation only, run 2 | without 4XXD (57) | 57 | 45 | -1.5357 | -2.0462 to -1.0071 | 2.3e-06 |
| localisation only, run 3 | with 4XXD (63) | 63 | 49 | -1.6292 | -2.4832 to -0.6367 | 9.8e-06 |
| localisation only, run 3 | without 4XXD (57) | 57 | 43 | -1.0356 | -1.7944 to -0.0474 | 0.00018 |
| each image relocalised | with 4XXD (63) | 63 | 51 | -1.9465 | -2.6090 to -1.3202 | 7.7e-07 |
| each image relocalised | without 4XXD (57) | 57 | 45 | -1.4058 | -1.9232 to -0.8771 | 1.8e-05 |

## G. Scan order of all sets

Room scans of the paper map and the sweeps of each set, sorted by the time of their first frame (`frames.csv`). The map's scans come from `runs/<map>/map.json` (args `root`, `scan_runs`), the sweeps from the proposed system's track (`scr_track.json`). 4XXD and 4XXE use Rearr-F2's map (4XXC), 5XXD uses Rearr-P2's map (5XXC).

| Set | Scan | Map | Order (start time) | All scans before all sweeps? |
|---|---|---|---|---|
| Ref-F1 (3XX) | exam-view | `repro/map-3XX` | 09 Oct: run-313 14:19:20, run-314 14:19:57, **room-301** 14:20:53, run-315 14:22:03, run-316 14:22:44, run-317 14:23:21, **room-302** 14:25:24 | **no** |
| Ref-F2 (4XXA) | generic | `map-4XXA` | 14 Oct: **room-401** 15:02:08, **room-402** 15:04:52, run-401 15:10:15, run-402 15:12:27, run-403 15:13:19, run-404 15:14:44, run-405 15:15:34, run-406 15:16:58, run-407 15:17:47, run-408 15:18:34 | yes |
| Rearr-F1 (4XXB) | generic | `map-4XXB` | 14 Oct: **room-403** 15:26:31, **room-404** 15:27:19, run-409 15:30:05, run-410 15:30:54, run-411 15:31:42, run-412 15:32:29 | yes |
| Rearr-F2 (4XXC) | generic | `map-4XXC` | 14 Oct: **room-405** 15:37:13, **room-406** 15:38:00, run-413 15:39:08, run-414 15:39:56, run-415 15:40:43, run-416 15:41:30 | yes |
| second volunteer (4XXD) | generic | `map-4XXC` | 14 Oct: **room-405** 15:37:13, **room-406** 15:38:00, run-418 15:52:37, run-419 15:53:24, run-420 15:54:12, run-421 15:55:18, run-423 15:57:49, run-424 15:58:37 | yes |
| Arm-F (4XXE) | generic | `map-4XXC` | 14 Oct: **room-405** 15:37:13, **room-406** 15:38:00, run-428 15:51:46, run-427 15:56:05, run-425 16:00:16, run-426 16:01:35 | yes |
| Ref-P (5XXA) | exam | `map-5XXA-exam` | 05 Nov: run-508 14:11:22, run-507 14:12:51, **room-502** 14:14:36, run-506 14:16:47, run-501 14:17:59, run-502 14:19:20, run-503 14:20:35, run-504 14:22:00, run-505 14:23:09 | **no** |
| Ref-P (5XXA) | generic | `map-5XXA-generic` | 05 Nov: **room-501** 13:46:08, run-508 14:11:22, run-507 14:12:51, run-506 14:16:47, run-501 14:17:59, run-502 14:19:20, run-503 14:20:35, run-504 14:22:00, run-505 14:23:09 | yes |
| Rearr-P1 (5XXB) | exam | `map-5XXB-exam` | 05 Nov: **room-505** 14:33:10, run-509 14:36:49, run-510 14:38:27, run-511 14:39:44, run-512 14:41:03, run-513 14:42:49, run-514 14:43:55, run-515 14:45:27, run-516 14:46:35 | yes |
| Rearr-P1 (5XXB) | generic | `map-5XXB-generic` | 05 Nov: **room-504** 14:31:13, run-509 14:36:49, run-510 14:38:27, run-511 14:39:44, run-512 14:41:03, run-513 14:42:49, run-514 14:43:55, run-515 14:45:27, run-516 14:46:35 | yes |
| Rearr-P2 (5XXC) | exam | `map-5XXC-exam` | 05 Nov: **room-507** 14:58:19, run-517 15:01:18, run-518 15:02:28, run-519 15:03:35, run-520 15:05:03, run-521 15:06:09, run-522 15:07:25, run-523 15:08:39, run-524 15:10:00 | yes |
| Rearr-P2 (5XXC) | generic | `map-5XXC-generic` | 05 Nov: **room-506** 14:55:43, run-517 15:01:18, run-518 15:02:28, run-519 15:03:35, run-520 15:05:03, run-521 15:06:09, run-522 15:07:25, run-523 15:08:39, run-524 15:10:00 | yes |
| Arm-P (5XXD) | exam | `map-5XXC-exam` | 05 Nov: **room-507** 14:58:19, run-525 15:15:25, run-526 15:16:35, run-527 15:17:59, run-528 15:19:07 | yes |
| Arm-P (5XXD) | generic | `map-5XXC-generic` | 05 Nov: **room-506** 14:55:43, run-525 15:15:25, run-526 15:16:35, run-527 15:17:59, run-528 15:19:07 | yes |
| Empty-P (5XXE) | exam | `map-5XXE-exam` | 05 Nov: **room-509** 15:27:51, run-529 15:29:38, run-530 15:30:45, run-531 15:32:20, run-532 15:33:32 | yes |
| Empty-P (5XXE) | generic | `map-5XXE-generic` | 05 Nov: **room-508** 15:25:35, run-529 15:29:38, run-530 15:30:45, run-531 15:32:20, run-532 15:33:32 | yes |

Room scans in bold. Times are local clock times of the recording PC.

## H. Second volunteer merged (4XXC + 4XXD = one set of 10 sweeps)

Four sets: Ref-F2 (4XXA), Rearr-F1 (4XXB), Rearr-F2 + second volunteer (4XXC + 4XXD, 4 + 6 = 10 sweeps, the same map) and Arm-F (4XXE). Merged set: mean (SD) over its 10 sweeps. Over the 4 sets: mean of the set means (SD between the set means). The other sets' means are those of section A. Same sources as section A.

| System | Absolute: merged set, mean (SD), n | Absolute: 4 sets, mean (SD) | Shape: merged set, mean (SD), n | Shape: 4 sets, mean (SD) |
|---|---|---|---|---|
| Proposed | 10.6858 (2.2429), n = 10 | 7.3357 (2.3949) | 2.6831 (1.0849), n = 10 | 2.7478 (0.2683) |
| Oracle map | 8.0281 (2.8093), n = 10 | 6.2980 (1.2384) | 3.0833 (1.0538), n = 10 | 3.2068 (0.6609) |
| Classical pipeline | 5.7509 (1.4436), n = 10 | 4.5888 (0.9989) | 3.5095 (1.0826), n = 10 | 3.3090 (0.7047) |
| Hybrid | 8.1562 (2.9410), n = 10 | 6.3601 (1.3566) | not stored | not stored |
| Odometry only | 11.2018 (4.4038), n = 10 | 12.6264 (1.8277) | 6.9305 (3.6905), n = 10 | 6.7752 (1.5114) |
| Anchor error, SCR | 7.0520 (2.6539), n = 10 | 5.9507 (0.7410) | not stored | not stored |
| Anchor error, classical | 6.6546 (1.1981), n = 10 | 5.0740 (1.4331) | not stored | not stored |
| ORB-SLAM3 localisation only, run 1 | 4.7562 (0.7178), n = 10 | 9.2566 (9.8349) | 1.4684 (0.6234), n = 10 | 2.8671 (3.0735) |
| ORB-SLAM3 loc. run 1 without 4XXE run-426 | 4.7562 (0.7178), n = 10 | 4.4573 (0.4608) | 1.4684 (0.6234), n = 10 | 1.5850 (0.5324) |
| Map error | merged set: one map, 3.3595 | 3.6332 (0.8102) | – | – |

Anchor errors: per sweep the median over its anchors, as in section A. The hybrid's shape is not stored. Check: with the sweeps kept per set, these readers give the section-A set means.
