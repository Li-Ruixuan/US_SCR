# Comparison with ACE0

**Goal:** compare the proposed system with the closest published method. ACE0 also builds a scene coordinate network from images without known poses, and also localizes every image independently.

**Question for the paper:** is the proposed self-mapping needed, or does ACE0 with the same RGB-D room scan give the same accuracy?

**When:** start only when no ORB-SLAM3 process is running, and after the inlier gate check of `tasks_tomorrow.md`.

## 0. Rules

1. New code only in `tools/paper/`. Install ACE0 **outside** the repository, in its own conda environment. Do not change the proposed system.
2. No git commit or push. Do not overwrite or delete existing runs.
3. Do not change the ACE0 code or tune its settings. Use the settings of section 3 for every map.
4. **One run per map, with the default seed 1305.** Do not repeat a run because its result looks bad. Repeat only after a technical crash, and report it.
5. Report the result whatever it shows, including failed maps.
6. If a check fails, print `CHECK FAILED`, stop and ask the user.

## 1. Code

- Repository: `https://github.com/nianticlabs/acezero`, commit `450bfe2` (10 Nov 2025)
- Installation: `environment.yml` and the `dsacstar` package, as described in the README
- License: non-commercial use only. Tell the user, so that he can check that it fits.
- The first start may ask to download ZoeDepth. It is not used here, because measured depth is given.

Use the **RGB-D version** of ACE0. It gets the same input as the proposed system: color, measured depth and known camera intrinsics.

## 2. Prepare the images

Use exactly the images that the proposed system used: the same room-scan rows for the maps, and the same sweep rows for localization.

- **Color:** full resolution, one file per image.
- **Depth:** aligned to color, 16-bit PNG in **millimeters**, same size and same file name stem as the color image. ACE0 matches both by alphabetical order. Set depth outside 0.1 to 2 m to 0.
- **Principal point:** ACE0 assumes that it is in the image center. Crop color and depth so that this is true. Cropping does not change the focal length.
- **Focal length:** ACE0 uses one value. Use the mean of fx and fy of the full-resolution color camera, and print both.
- **Distortion:** print the coefficients of the color camera. If they are not close to 0, undistort the images first.

**Check:** the number of color and depth files is equal and matches the number of rows used by the proposed system. Print the numbers for every map.

## 3. Commands

Mapping, from the ACE0 folder:

```bash
python ace_zero.py "<MAP>/rgb/*.png" <OUT> \
  --depth_files "<MAP>/depth/*.png" --depth_use_always True \
  --loss_structure probabilistic --prior_loss_type rgbd_laplace_nll \
  --prior_loss_weight 1.0 --prior_loss_bandwidth 0.1 \
  --use_external_focal_length <F> --refine_calibration False
```

These are the RGB-D settings recommended in the ACE0 README. Everything else stays at its default.

Localization of the sweeps, with the network of the **last** iteration (`iterationX.pt` with the highest X):

```bash
python register_mapping.py "<SWEEPS>/rgb/*.png" <OUT>/iterationX.pt \
  --use_external_focal_length <F> --session sweeps
```

Output: `poses_final.txt` for the room scan and `poses_sweeps.txt` for the sweeps.

**Read the poses with care:**

- line format: `filename qw qx qy qz x y z focal_length confidence`
- the poses are **world-to-camera**, so invert them
- the unit is meters, so convert to mm
- the sweep images are written in random order, so sort them by file name

## 4. Maps to run

| Block | Room scan | Sweeps | Needed? |
|---|---|---|---|
| **0, pilot** | room-503 | none | yes, first |
| **A, phantom, exam-view** | room-502 | Ref-P: run-501 to 508 | yes |
| | room-505 | Rearr-P1: run-509 to 516 | yes |
| | room-507 | Rearr-P2: run-517 to 524, Arm-P: run-525 to 528 | yes |
| | room-509 | Empty-P: run-529 to 532 | yes |
| **B, forearm** | room-301 + 302 | Ref-F1: run-313 to 317 | yes |
| | room-401 + 402 | Ref-F2: run-401 to 408 | yes |
| | room-403 + 404 | Rearr-F1: run-409 to 412 | yes |
| | room-405 + 406 | Rearr-F2: run-413 to 416, 418 to 421, 423, 424, Arm-F: run-425 to 428 | yes |
| **C, phantom, generic** | room-501, 504, 506, 508 | same sweeps as block A | optional, ask first |

Block B is needed for the comparison table on the forearm. Block A shows the result on the sets recorded after the development of the proposed system.

**Pilot:** room-503 is not used as a map in the main results, so it can be used to test the installation and the file formats. After it, print:

- mapping time and expected total time for blocks A and B
- share of room-scan images with a confidence of at least 1000
- median camera-position error against the tracker after a rigid alignment

Show this to the user **before** starting block A.

## 5. Scoring

Use the same evaluation as for the proposed system and ORB-SLAM3.

1. **Camera correction:** fit it once on the ACE0 map of room-503, jointly with the robust alignment. Use it unchanged for all other maps.
2. **Alignment:** robust rigid fit (`robust_A`) for each map, on its room-scan images with a confidence of at least 1000.
3. **Localization gate:** a sweep image has a pose if its confidence is at least **1000**. The ACE0 README calls lower values unreliable. Also report 500 and no gate.
4. **Smoothing:** the same 2 s offline smoothing, with the ACE0 confidence in place of the inlier count.
5. **Errors:** absolute and shape error with the same code as in the paper.
6. **Scale:** also fit one scale factor per map between ACE0 and the tracker. Report it, but do **not** use it for the main errors.

A map is called **failed** if fewer than 50 % of its room-scan images reach a confidence of 1000. Report its errors anyway.

**Check:** score the proposed system with the same script. It must give the values of `report_step2.md`, section B, for example 2.04 mm for Ref-P with the exam-view scan.

## 6. Report

Folder `runs/paper_final/ace0/`, with `per_sweep.csv` and `report.md`:

**Table 1, maps:** set, number of images, share with a confidence of at least 1000, map error of ACE0 and of the proposed system, scale factor, mapping time.

**Table 2, sweeps:** set, scan, for both systems: absolute error (mean, SD, worst sweep), shape error (mean, SD), share of sweep images with a pose. Add the mean over the four forearm sets with a generic scan (Ref-F2, Rearr-F1, Rearr-F2, Arm-F).

**Table 3:** number of sweeps on which ACE0 has the lower absolute error, per set and in total.

**Also list:** all failed maps, all technical crashes, the localization time per image, and `CHECK FAILED: none` or the list of failed checks.

Do not explain the result in the report. ACE0 and the proposed system differ in the mapping, the network and the pose solver (PnP on color against a rigid fit on depth), so the sweep errors alone do not show which part causes a difference. The map error in Table 1 compares the mapping.

## 7. Bring back to the writing chat

`report.md` and `per_sweep.csv`.
