# Inlier gate and ORB-SLAM3 (tools/paper/gate_and_orb.py)

Room-503 correction and robust alignment for both systems; stored results only, nothing re-run.

## 1. Inlier gate: stopped

Poses below the gate of 400 are not stored: `scr_anchor.py track` keeps a pose only if the image has at least the gate's inliers (`scr_anchor.py:622`, `if Tn is not None and k >= args.gate`). In the stored tracks (297248 images), 16419 images have fewer than 400 inliers, and 0 of them have a stored pose. Without a gate and with a gate of 200 the values cannot be computed without tracking again, so this item stops here as instructed. (A stricter gate, 600, could be computed from the stored inlier counts; not done, as the item stops.)

## 2. ORB-SLAM3, localisation only run 1: Arm-F sweep 2 and the forearm mean

Arm-F sweep 2 (run-426): absolute 86.74 mm, **shape 22.99 mm**, 82 % of the images above 10 mm.

Forearm mean over 4 sets (Ref-F2, Rearr-F1, Rearr-F2 + second volunteer merged, Arm-F): mean of the set means ± SD between them.

| | absolute | shape |
|---|---|---|
| with run-426 | 7.81 ± 10.42 | 2.92 ± 3.08 |
| without run-426 | 2.53 ± 0.23 | 1.63 ± 0.53 |

## 3. ORB-SLAM3 per-sweep CSV

`runs/paper_final/gate_and_orb_orbslam3_persweep.csv`: 252 rows for localisation only runs 1-3 and each image relocalised on the 63 test sweeps, 88 rows for the occlusion runs (paper runs and the complete repeats so far). Columns: set, folder, mode, run folder, sweep, absolute and shape error and share of images above 10 mm (new), absolute error (current).

Occlusion runs, new (mean ± SD, worst sweep; shape mean):

| Set | Occluder | Mode, run | absolute | worst | shape |
|---|---|---|---|---|---|
| Rearr-P1 | 30 % | localisation only, paper run | 17.81 ± 46.16 | 132.06 | 6.07 |
| Rearr-P1 | 30 % | localisation only, rep1 | 16.06 ± 41.01 | 117.55 | 6.07 |
| Rearr-P1 | 30 % | each image relocalised, paper run | 1.70 ± 0.49 | 2.86 | 1.55 |
| Rearr-P1 | 60 % | localisation only, paper run | 3.31 ± 3.90 | 12.89 | 8.39 |
| Rearr-P1 | 60 % | localisation only, rep1 | 3.52 ± 4.33 | 14.19 | 6.18 |
| Rearr-P1 | 60 % | localisation only, rep2 | 2.40 ± 1.66 | 6.42 | 5.37 |
| Rearr-P1 | 60 % | each image relocalised, paper run | 1.80 ± 0.48 | 2.95 | 1.46 |
| Rearr-P2 | 30 % | localisation only, paper run | 2.27 ± 0.19 | 2.56 | 1.43 |
| Rearr-P2 | 30 % | each image relocalised, paper run | 2.04 ± 0.33 | 2.72 | 1.38 |
| Rearr-P2 | 60 % | localisation only, paper run | 2.41 ± 0.22 | 2.74 | 2.24 |
| Rearr-P2 | 60 % | each image relocalised, paper run | 1.95 ± 0.40 | 2.80 | 1.38 |
