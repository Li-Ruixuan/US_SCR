# The 15 "file" entries of the paper test (runs/paper/check/check.json, 2 Dec 2026)

The 2 Dec paper test marked these entries "file": it pointed to a report and did not recompute the values. Each
number below was checked on 11 Dec against the stored result files, either by a later script or by a read-only
computation. Nothing was trained or tracked.

| # | Entry | Paper numbers | Verdict | How it was checked |
|---|---|---|---|---|
| 1 | e1-strict-cl | strict protocol, classical 2.98; SCR (oracle) 2.98 | ok | two_decimals C5 (pose graph); check.json e1-strict-or |
| 2 | e1-time | proposed 60–70 ms per frame (GPU) | **not reproduced** | stored per-frame times (`scr_eval.json` "ms", 10 evaluations): median 45.2–72.3 ms; on F1-test and F2: 52.0–72.3 ms. Measured at different times on a shared GPU → **re-run** (see below) |
| 2 | e1-time | ORB-SLAM3 relocalising 25–41 ms (CPU, median) | ok | `times.txt` of runs/slam-*-reloc, sweep frames only: 24.9–40.6 ms on the unoccluded sets (occluded: 105–109 ms, not in the paper) |
| 3 | e2-map | 3356 frames, 92 % / 100 %, 1.96, 2.64, 0.19°, 1.48 | ok | runs/repro/map-3XX/map.json: 3356, 92.3 % / 100 %, 1.963, 2.637, 0.187°, 1.478 |
| 4 | e2-tc-scan | per scan 1.88 mm, 0.04°, 2.86–2.93 mm | ok | two_decimals B7 (paper already updated) |
| 4 | e2-tc-scan | refit on F2-large: 9.40 → 7.84, 11.54 → 9.58 | ok | track-v2map-4XXC / -4XXD, with and without -owncalib, 2 s |
| 4 | e2-tc-scan | "fitted on F2, its rotation differed by about 0.5°" | **definition** | sizes of the two rotations differ by 0.40° (1.91 vs. 1.51°; per F2 scan 1.97–2.02°, i.e. 0.46–0.51°); the rotation *between* the two fits is 0.85° (map.json cam_calib). Say which is meant |
| 5 | e2-fval | 5.10 → 3.40, 11.05 → 6.43, 15.82 → 5.10; hybrid 6.57 vs. 6.48 | ok | two_decimals B6a–c, C3m |
| 6 | e3-cov | Table I / III coverage | ok except F1-test | fig_coverage_error.py: 11 phantom values ok; F2 0–13.8 % ok; **F1-test 93.6 % → 94, not 93–96** |
| 7 | e3-anchor | 1.81–4.52, 2.66–5.98, 2.76 / 6.62 | ok | two_decimals B1–B3 |
| 8 | e4-inliers | current maps 1371–2213; 1126; failing 23–450 | ok | check.json inlier medians (computed by paper_runs.py). 1371–2213 is the range of the five phantom exam-view maps; F1-test's is 2654 |
| 9 | e5-orb | occlusion table, 131.92, 13.02, 38.65, 2.92 | ok | supp_numbers.py P1 (24 cells); fig_occlusion.py (131.92) |
| 10 | e5-arm | 81.59 / 25.40, proposed 6.97 | ok | two_decimals D4, D7 (paper already updated) |
| 11 | e6-baselines | odometry 9.43 / 12.19; classical 3.12 / 4.76; hybrid 2.57 / 6.57 | ok | two_decimals C1, C5, C3 |
| 11 | e6-baselines | pose regression 8.5 / 44.2 | **external, no file** | no result file in this repository (the `sys-learned-*` folders are SCR anchors + learned odometry, not pose regression). Keep as printed with one decimal, or re-run in rgbd-us |
| 12 | e6-classical-self | classical on the self-made map 3.65 / 2.66 (F1-test), 5.78 (F2); proposed 2.35 / 1.73 | **mixed sources** | 5.78 = pose-graph output of runs/sys-classical-trackerfree-4XX* (the definition of every other classical row); on that definition F1-test is **3.71**, not 3.65. 3.65 / 2.66 and 2.35 / 1.73 come from exported poses (runs/shape-classical-ourmap.json, 5 Nov), where F2 would be 5.74 |
| 13 | e6-us | zero-shot 129, fine-tuned 75–125, scratch 49–56, zero motion 49–58 | ok | runs/li-transfer/*/li_transfer.md: 128.96; 75.22–125.43; 49.10–56.04; 49.33–57.80 |
| 13 | e6-us | camera 0.07 / 0.19 / 0.24 vs. speckle 0.19 / 0.78 / 1.83 mm | ok, older run | runs/us-speckle-3XX/us_speckle.md (F1-test) reproduces; the file is from 27 Oct, before the final code (optional re-run) |
| 14 | e6-pooled | SCR 6.82 → 5.53; classical 4.90 → 13.89 | ok | track-4XX{B..E} (tracker labels, own scans) 6.82; track-v2pool-4XX{B..E} (tracker labels, pooled) 5.53; two_decimals C7, S5a/b |
| 15 | e6-orb | 1.85 / 8.37 / 2.35; 51 of 63, 1.95 [1.28, 2.61]; 4.46 / 3.09 / 3.51; 4.46 (F2 without F2-arm); 2.88 | ok | missing_numbers.py M7 (2 s); persweep_orbslam.csv (F2-new to F2-subj2 mean 4.459) |

## Result

- **Reproduced:** 12 of 15 entries fully. Entries 3, 4 (except the 0.5° wording), 6 (except F1-test) and 13 are
  reproduced from the stored files.
- **Not reproduced: proposed timing (60–70 ms).** Re-run (below).
- **Wrong definition: classical on the self-made map, F1-test.** 3.71 is the value comparable with the other rows
  and with 5.78. Fix in the text; no re-run needed.
- **Wording only: F2 Tcorr rotation "about 0.5°".**
- **No file: pose regression 8.5 / 44.2.** Keep as printed (marked external), or re-run in rgbd-us.
- **Optional re-run: speckle.** It reproduces, but from an older system version; the margin is large (0.07 vs. 0.19 mm).

## Re-run: timing of the proposed system

Final F1-test and F2-new networks, one frame per second, Kabsch localisation. The per-frame time (network +
Kabsch on the GPU, without loading) is stored as "ms" in `scr_eval.json`. Run with nothing else on the GPU
(NVIDIA RTX PRO 4500 Blackwell).
```bash
cd /data2/u0137815/US_SCR
/data2/u0137815/conda/envs/free/bin/python scr_anchor.py eval --ckpt runs/repro/v2map-3XX/best.pt \
    --test-root /data2/u0137815/rgbd-us/data/train_3XX --test-runs run-313 run-314 run-315 run-316 run-317 \
    --out runs/paper_final/timing/F1-test
/data2/u0137815/conda/envs/free/bin/python scr_anchor.py eval --ckpt runs/v2map-4XXA/best.pt \
    --test-root /data2/u0137815/rgbd-us/data/test_4XXA --out runs/paper_final/timing/F2-new
```
