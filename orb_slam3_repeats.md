# ORB-SLAM3 repeats under occlusion: failure rate

**Update, 24 Dec: full SLAM is no longer needed.** It was removed from the paper. Only two modes are repeated: *localisation only* and *each image relocalised*. Needed: blocks A, B and C, about 8 h of playback. If full SLAM runs already exist, keep them, but do not start new ones.

Set names in the paper now: Rearr-P1 = 5XXB (was P-rearr1), Rearr-P2 = 5XXC (was P-rearr2), Arm-F = 4XXE (was F2-arm).

For the coding session. Goal: replace the single ORB-SLAM3 runs in the occlusion table by 5 repeated runs and report how often a sweep fails.

Reason (co-author comment): ORB-SLAM3 varies between runs, e.g. 81.59, 4.60 and 25.40 mm on the same Arm-F sweep. With one run per setting, the occlusion result looks anecdotal.

## 0. Rules

1. Put new code in `tools/paper/` only. Do not change ORB-SLAM3, `tools/slam_baseline.py` or the proposed system.
2. No git commit or push. Print the commands for the user at the end.
3. Keep every existing run. Never overwrite or delete a folder; use new names.
4. **Use the same settings as the runs in the paper.** Only the output name and the run number change.
5. **Run one ORB-SLAM3 process at a time**, with no training or other heavy job on the PC. The sequences are played in real time, so CPU load can change the result.
6. Report every complete run. Do not repeat a run because its result looks bad.
7. The folder names below come from notes of November. The code was cleaned and re-run since then. **Check the current names first and stop with a question if something does not match.**

## 1. Before the first run

Print and show the user:

- the current folder of each existing occluded run and its full command
- the ORB-SLAM3 commit (expected `4452a3c`) and whether the one-line relocalisation patch is active
- the settings: RGB-D, 1250 features, 8 levels, scale 1.2, viewer off
- the length of each sequence (expected about 549 s for 5XXB and 579 s for 5XXC)
- the free disk space. Reuse the exported `seq/` folders; do not export them again for each run.

**Reproduction check.** Re-score the existing runs with the script of section 4. It must give these table values (mm, 2 s smoothing). Otherwise print `CHECK FAILED` and stop.

| Set | Occluder | Loc. only: mean (worst) | Each image relocalised |
|---|---|---|---|
| Rearr-P1 | none | 1.70 (2.76) | 1.62 (2.69) |
| Rearr-P1 | 30 % | 17.88 (131.92) | 1.78 (2.87) |
| Rearr-P1 | 60 % | 3.34 (13.02) | 1.83 (2.92) |
| Rearr-P2 | none | 2.04 (2.22) | 2.27 (2.66) |
| Rearr-P2 | 30 % | 2.46 (2.90) | 2.00 (2.24) |
| Rearr-P2 | 60 % | 2.40 (2.74) | 1.81 (2.20) |

Known traps:

- Some old runs stopped before the end of the sequence. The paper uses the complete ones: Rearr-P2 60 % `loc-r4`, Rearr-P2 60 % `reloc-r2`, Rearr-P1 60 % `reloc-r2`.

## 2. Runs

Rearr-P1 = `5XXB`, Rearr-P2 = `5XXC`, both with the exam-view room scan. 8 sweeps per set.

Make **5 new runs per setting**, named `rep1` to `rep5`, e.g. `runs/slam-5XXB-exam-occ30-loc-rep1`. Do not mix them with the old single runs, so that all 5 come from the same code version.

Work in this order, so that the night can be stopped after any block:

| Block | Mode | Settings | Runs | Playback time |
|---|---|---|---|---|
| **A** (needed) | localisation only | both sets, 30 % and 60 % | 20 | about 3.1 h |
| **B** (needed) | localisation only | both sets, no occluder | 10 | about 1.6 h |
| **C** (needed) | each image relocalised | both sets, 30 % and 60 % | 20 | about 3.1 h |
| **D** (optional) | each image relocalised | both sets, no occluder | 10 | about 1.6 h |
| **E** (optional) | localisation only | Arm-F (`4XXE`) | 5 | check the sequence length |

The times are playback only; start-up and scoring come on top. Block B shows whether failures also occur without the occluder. Without it, a failure cannot be attributed to the occlusion.

### Runner: `tools/paper/slam_repeats.py`

- `--block A` to `--block E`, `--reps 5`, `--dry-run` (prints all commands and output folders, runs nothing)
- takes the command of the existing run and changes only the output folder
- runs one command after the other and writes `<folder>/.done` with date, minutes and exit code
- skips folders with `.done`, so it can be restarted after an interruption
- writes the full log of each run into its folder

Show the user the `--dry-run` output of block A before the first real run.

### Complete or stopped?

After each run, compare the end time of the trajectory with the end time of the sequence.

- **Process crashed or stopped early:** mark the run `INCOMPLETE`, keep the folder, and make one replacement run with the next number (`rep6`, ...). List all of these in the report.
- **Run reached the end but some images have no pose:** this is a result, not a technical fault. Do not repeat it.

## 3. Proposed system

Its tracking uses random RANSAC samples, so it should be treated in the same way. Repeat only the tracking on the occluded sweeps with 5 different RANSAC seeds, with the existing networks (no mapping, no training). If the seed cannot be set from the command line, tell the user instead of changing the code.

Expected with the current run (mean, worst): Rearr-P1 30 % 5.15 (7.46), 60 % 5.25 (8.38); Rearr-P2 30 % 3.53 (6.03), 60 % 3.86 (6.58).

## 4. Scoring: `tools/paper/slam_failure_rate.py`

`tools/paper/failure_table.py` may already do part of this. Read it first and reuse it if it fits.

- **Absolute error:** as in the paper. Mean distance over the 5 US-image points, median over the sweep, 2 s smoothing, one alignment per map from the room-scan images.
- **Shape error:** the same after the best rigid fit of each sweep.
- **Failed sweep:** absolute error above **10 mm**. This is the main threshold and must not be changed after the counts are seen.
- **Also report 5 mm and 20 mm.** The worst sweep of the proposed system is 8.38 mm, just below 10 mm, so a reviewer may ask whether the threshold was chosen to suit it.
- **Lost sweep:** fewer than 50 % of its images have a pose before smoothing. Count these separately and do not drop them silently.
- **Silent failure:** a failed sweep in which ORB-SLAM3 reported tracking for at least 95 % of the images.

The 5 runs use the same sweeps, so 160 sweep results are **not** 160 independent samples. Therefore report for each system and mode, over the 4 occluded settings:

1. failed sweeps out of 160 (32 sweeps x 5 runs), with a 95 % bootstrap interval that resamples **sweeps** and keeps the 5 runs of a sweep together (10 000 resamples, seed 0). If the count is 0, the bootstrap gives no useful interval; report only the count.
2. number of different sweeps that failed at least once, out of 32
3. number of runs with at least one failed sweep, out of 20
4. failed sweeps out of 80 for 30 % and for 60 %, and out of 80 without occluder

## 5. Output

Folder `runs/paper_final/slam_repeats/`:

- `per_sweep.csv`: system, mode, set, occluder, run, sweep, absolute error, shape error, share of images with a pose, failed at 5 / 10 / 20 mm, lost, silent
- `report.md` with:
  - the reproduction check of section 1
  - **Table 1**, one row per set and occluder, for each system and mode: absolute error (mean of the 5 run means, and the SD between the 5 runs), worst sweep over all runs, shape error
  - **Table 2**, the failure counts of section 4
  - **Table 3**, every failed sweep: set, occluder, mode, run, sweep, error, silent or not
  - all incomplete runs and their replacements
  - `CHECK FAILED: none`, or the list of failed checks

All values in mm with two decimals.

## 6. Do not decide in advance

Report what comes out. If ORB-SLAM3 fails rarely, or also fails without the occluder, or the proposed system fails too, say so clearly. The text of the paper will then be changed, not the runs.

## 7. Bring back to the writing chat

`report.md` and `per_sweep.csv`.
