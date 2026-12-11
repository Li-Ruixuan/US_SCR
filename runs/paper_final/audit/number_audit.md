# Audit of every decimal number in Claude's replies (20 Nov - 11 Dec 2026)

Source: the session transcript (263 replies). For every decimal number in a reply, the check looks for the same value
(at the printed precision; longer values rounded) in an earlier tool output, file read, or user message. If the sentence
names a set or sweep (P-ref, F2-arm, run-512, 5XXB, ...), the value must appear within the same ~40 lines of output as
that set or sweep. The conversation summary is not counted as a source.

## Result

- 1236 decimal numbers; 170 whole-number percentages (all found in earlier outputs).
- No source: 11 occurrences = 3.3549 and 4.3150 (made up, already reported and corrected), plus 3 non-results (5.10, 5.13 section numbers; 0.010 a formatting remark).
- Value found but not next to the named set/sweep: 1 (0.67, an augmentation setting, not a result).

## Limits

- "verified" means the value came from an earlier output, not that it was used in the right sense. For the 1026 numbers whose sentence names no set or sweep, only the value is checked; a real number in a wrong context would pass.
- Claims without a new number are not checked. The wrong sentence "distance bands lie within about 1.5 mm" (11 Dec) was of this kind: its numbers were real, the summary of them was not.
- Before the conversation summaries, replies were checked against the outputs in the transcript; the summaries themselves were not used as evidence.

## Every number

| reply | time | number | status | sentence |
|---|---|---|---|---|
| 0 | 2026-11-20T11:33 | 4.1 | verified (value seen earlier) | Anchor error near/far from the room scan (4.1 / 13.4 mm), per set, and which sets were pooled / |
| 0 | 2026-11-20T11:33 | 13.4 | verified (value seen earlier) | Anchor error near/far from the room scan (4.1 / 13.4 mm), per set, and which sets were pooled / |
| 0 | 2026-11-20T11:33 | 6.3 | verified (value seen earlier) | Settings of the 6.3 mm baseline run (resolution, PnP or Kabsch, epochs), plus a check of footnote a / |
| 0 | 2026-11-20T11:33 | 6.3 | verified (value seen earlier) | - Some items need things the spec doesn't give: the file M4 relies on, and the run for M5 that compared full-resolution input with 6.3 mm. |
| 5 | 2026-11-20T11:36 | 7.92 | verified with its set/sweep | Window inconsistency: F1-test and the seeds match only at 2 s, the phantom sets match only at 1 s, and F2's 7.92 matches neither. |
| 5 | 2026-11-20T11:36 | 7.92 | verified (value seen earlier) | I'll check 7.92 next, then M4, M5, M9 and M10. |
| 8 | 2026-11-20T11:40 | 2.34 | verified with its set/sweep | F1-test 2.34 / |
| 8 | 2026-11-20T11:40 | 2.36 | verified (value seen earlier) | 2.36 / |
| 8 | 2026-11-20T11:40 | 2.34 | verified (value seen earlier) | **2.34** ± 0.47 / |
| 8 | 2026-11-20T11:40 | 0.47 | verified (value seen earlier) | **2.34** ± 0.47 / |
| 8 | 2026-11-20T11:40 | 7.92 | verified (value seen earlier) | F2 7.92 / |
| 8 | 2026-11-20T11:40 | 7.74 | verified (value seen earlier) | 7.74 / |
| 8 | 2026-11-20T11:40 | 7.75 | verified (value seen earlier) | 7.75 / |
| 8 | 2026-11-20T11:40 | 7.92 | verified (value seen earlier) | 7.92 is the **mean of the 5 block means** at 2 s; |
| 8 | 2026-11-20T11:40 | 7.75 | verified (value seen earlier) | the mean over all 26 sweeps is 7.75 ± 3.15 / |
| 8 | 2026-11-20T11:40 | 3.15 | verified (value seen earlier) | the mean over all 26 sweeps is 7.75 ± 3.15 / |
| 8 | 2026-11-20T11:40 | 2.28 | verified (value seen earlier) | Phantom A–E: 2.28, 4.43, 3.11, 2.24, 5.85 / |
| 8 | 2026-11-20T11:40 | 4.43 | verified (value seen earlier) | Phantom A–E: 2.28, 4.43, 3.11, 2.24, 5.85 / |
| 8 | 2026-11-20T11:40 | 3.11 | verified (value seen earlier) | Phantom A–E: 2.28, 4.43, 3.11, 2.24, 5.85 / |
| 8 | 2026-11-20T11:40 | 2.24 | verified (value seen earlier) | Phantom A–E: 2.28, 4.43, 3.11, 2.24, 5.85 / |
| 8 | 2026-11-20T11:40 | 5.85 | verified (value seen earlier) | Phantom A–E: 2.28, 4.43, 3.11, 2.24, 5.85 / |
| 8 | 2026-11-20T11:40 | 2.26 | verified (value seen earlier) | 2.26, 4.41, 3.09, 2.19, 5.86 / |
| 8 | 2026-11-20T11:40 | 4.41 | verified (value seen earlier) | 2.26, 4.41, 3.09, 2.19, 5.86 / |
| 8 | 2026-11-20T11:40 | 3.09 | verified (value seen earlier) | 2.26, 4.41, 3.09, 2.19, 5.86 / |
| 8 | 2026-11-20T11:40 | 2.19 | verified (value seen earlier) | 2.26, 4.41, 3.09, 2.19, 5.86 / |
| 8 | 2026-11-20T11:40 | 5.86 | verified (value seen earlier) | 2.26, 4.41, 3.09, 2.19, 5.86 / |
| 8 | 2026-11-20T11:40 | 3.58 | verified (value seen earlier) | Phantom 3.58 / |
| 8 | 2026-11-20T11:40 | 3.47 | verified (value seen earlier) | over all 32 sweeps it is 3.47 / |
| 8 | 2026-11-20T11:40 | 13.57 | verified with its set/sweep | P-ref generic 13.57 / |
| 8 | 2026-11-20T11:40 | 13.57 | verified (value seen earlier) | 13.57 / |
| 8 | 2026-11-20T11:40 | 13.57 | verified (value seen earlier) | 13.57 / |
| 8 | 2026-11-20T11:40 | 2.34 | verified (value seen earlier) | Self-mapped seeds 2.34 / 2.22 / 2.25 (mean 2.27) / |
| 8 | 2026-11-20T11:40 | 2.22 | verified (value seen earlier) | Self-mapped seeds 2.34 / 2.22 / 2.25 (mean 2.27) / |
| 8 | 2026-11-20T11:40 | 2.25 | verified (value seen earlier) | Self-mapped seeds 2.34 / 2.22 / 2.25 (mean 2.27) / |
| 8 | 2026-11-20T11:40 | 2.27 | verified (value seen earlier) | Self-mapped seeds 2.34 / 2.22 / 2.25 (mean 2.27) / |
| 8 | 2026-11-20T11:40 | 1.85 | verified (value seen earlier) | Oracle seeds 1.85 / 1.95 / 2.12 / |
| 8 | 2026-11-20T11:40 | 1.95 | verified (value seen earlier) | Oracle seeds 1.85 / 1.95 / 2.12 / |
| 8 | 2026-11-20T11:40 | 2.12 | verified (value seen earlier) | Oracle seeds 1.85 / 1.95 / 2.12 / |
| 8 | 2026-11-20T11:40 | 2.36 | verified (value seen earlier) | The ORB-SLAM3 comparison (`runs/stats-orbslam.md`) uses 1 s throughout, so its "ours" values are 2.36 and 7.74. |
| 8 | 2026-11-20T11:40 | 7.74 | verified (value seen earlier) | The ORB-SLAM3 comparison (`runs/stats-orbslam.md`) uses 1 s throughout, so its "ours" values are 2.36 and 7.74. |
| 8 | 2026-11-20T11:40 | 2.34 | verified with its set/sweep | - F1-test (2 s): 2.34 ± 0.47. |
| 8 | 2026-11-20T11:40 | 0.47 | verified with its set/sweep | - F1-test (2 s): 2.34 ± 0.47. |
| 8 | 2026-11-20T11:40 | 0.38 | verified (value seen earlier) | - Phantom sets A–E (1 s): ± 0.38, 0.92, 0.96, 0.25, 1.06. |
| 8 | 2026-11-20T11:40 | 0.92 | verified (value seen earlier) | - Phantom sets A–E (1 s): ± 0.38, 0.92, 0.96, 0.25, 1.06. |
| 8 | 2026-11-20T11:40 | 0.96 | verified (value seen earlier) | - Phantom sets A–E (1 s): ± 0.38, 0.92, 0.96, 0.25, 1.06. |
| 8 | 2026-11-20T11:40 | 0.25 | verified (value seen earlier) | - Phantom sets A–E (1 s): ± 0.38, 0.92, 0.96, 0.25, 1.06. |
| 8 | 2026-11-20T11:40 | 1.06 | verified (value seen earlier) | - Phantom sets A–E (1 s): ± 0.38, 0.92, 0.96, 0.25, 1.06. |
| 8 | 2026-11-20T11:40 | 2.28 | verified (value seen earlier) | - **M3:** The pairs exist (8 sweeps, exam-view 2.28 vs. |
| 8 | 2026-11-20T11:40 | 13.57 | verified (value seen earlier) | generic 13.57). |
| 8 | 2026-11-20T11:40 | 0.0078 | verified (value seen earlier) | The exam-view map was lower on all 8 sweeps, so p = 0.0078. |
| 8 | 2026-11-20T11:40 | 4.1 | verified (value seen earlier) | - **M4:** ✓ The file is [runs/coverage_error.md](runs/coverage_error.md), which pools 10 evaluation files and gives 4.1 / 13.4. |
| 8 | 2026-11-20T11:40 | 13.4 | verified (value seen earlier) | - **M4:** ✓ The file is [runs/coverage_error.md](runs/coverage_error.md), which pools 10 evaluation files and gives 4.1 / 13.4. |
| 8 | 2026-11-20T11:40 | 6.3 | verified (value seen earlier) | The 6.3 mm run is the fixed recipe trained for **30 epochs** at 360×640 with PnP. |
| 8 | 2026-11-20T11:40 | 7.3 | verified (value seen earlier) | The 7.3 mm run is identical except for 720×1280 input. |
| 8 | 2026-11-20T11:40 | 6.3 | verified (value seen earlier) | So 6.3 is the 30-epoch run, not a separate baseline. |
| 8 | 2026-11-20T11:40 | 15.8 | verified (value seen earlier) | Footnote a holds: the 15.8 mm run used 15 epochs and the 5.1 mm run 120 epochs, both PnP and both 360×640. |
| 8 | 2026-11-20T11:40 | 5.1 | verified (value seen earlier) | Footnote a holds: the 15.8 mm run used 15 epochs and the 5.1 mm run 120 epochs, both PnP and both 360×640. |
| 8 | 2026-11-20T11:40 | 0.49 | verified (value seen earlier) | Self-mapped minus oracle is 0.49, 0.27 and 0.13 mm. |
| 8 | 2026-11-20T11:40 | 0.27 | verified (value seen earlier) | Self-mapped minus oracle is 0.49, 0.27 and 0.13 mm. |
| 8 | 2026-11-20T11:40 | 0.13 | verified (value seen earlier) | Self-mapped minus oracle is 0.49, 0.27 and 0.13 mm. |
| 8 | 2026-11-20T11:40 | 2.27 | verified (value seen earlier) | The means are 2.27 vs. |
| 8 | 2026-11-20T11:40 | 1.97 | verified (value seen earlier) | 1.97, a gap of 0.30 mm. |
| 8 | 2026-11-20T11:40 | 0.30 | verified (value seen earlier) | 1.97, a gap of 0.30 mm. |
| 8 | 2026-11-20T11:40 | 1.96 | verified (value seen earlier) | - **M7:** ✓ All checks match: each frame relocalised 52/63, mean 1.96 [1.30, 2.61]; |
| 8 | 2026-11-20T11:40 | 1.30 | verified (value seen earlier) | - **M7:** ✓ All checks match: each frame relocalised 52/63, mean 1.96 [1.30, 2.61]; |
| 8 | 2026-11-20T11:40 | 2.61 | verified (value seen earlier) | - **M7:** ✓ All checks match: each frame relocalised 52/63, mean 1.96 [1.30, 2.61]; |
| 8 | 2026-11-20T11:40 | 3.5 | verified (value seen earlier) | Corner error is 3.5 mm. |
| 8 | 2026-11-20T11:40 | -0.23 | verified with its set/sweep | The range −0.23 to +0.30 matches, but those two extremes come from extra runs (P-rearr1 generic and P-ref "after"). |
| 8 | 2026-11-20T11:40 | 0.30 | verified with its set/sweep | The range −0.23 to +0.30 matches, but those two extremes come from extra runs (P-rearr1 generic and P-ref "after"). |
| 8 | 2026-11-20T11:40 | 7.92 | verified (value seen earlier) | **F2 headline:** keep 7.92 as the mean of block means (then the SD should be over the 5 blocks), or switch to 7.75 ± 3.15 over the 26 sweeps? |
| 8 | 2026-11-20T11:40 | 7.75 | verified (value seen earlier) | **F2 headline:** keep 7.92 as the mean of block means (then the SD should be over the 5 blocks), or switch to 7.75 ± 3.15 over the 26 sweeps? |
| 8 | 2026-11-20T11:40 | 3.15 | verified (value seen earlier) | **F2 headline:** keep 7.92 as the mean of block means (then the SD should be over the 5 blocks), or switch to 7.75 ± 3.15 over the 26 sweeps? |
| 8 | 2026-11-20T11:40 | 3.58 | verified (value seen earlier) | The same choice applies to the phantom's 3.58 vs. |
| 8 | 2026-11-20T11:40 | 3.47 | verified (value seen earlier) | 3.47. |
| 12 | 2026-11-20T11:43 | 5.0 | verified (value seen earlier) | - **M2:** all values are in, but two placeholders depend on the open decisions in Section 5.0. |
| 12 | 2026-11-20T11:43 | 6.3 | verified (value seen earlier) | - **6.3 mm baseline (M5):** it is the 30-epoch PnP run. |
| 12 | 2026-11-20T11:43 | 3.4 | verified (value seen earlier) | Its only differences from the final 3.4 mm setting are the epochs and the solver (Kabsch); |
| 12 | 2026-11-20T11:43 | 0.49 | verified (value seen earlier) | - **Seed gap (M6):** the 0.49 mm gap comes from seed 0 alone. |
| 12 | 2026-11-20T11:43 | 0.30 | verified (value seen earlier) | The mean over the three seeds is 0.30 mm. |
| 12 | 2026-11-20T11:43 | 0.000 | verified (value seen earlier) | - **Exact p values (M7):** `stats-orbslam.md` only prints p = 0.000, so the exact values need the script. |
| 12 | 2026-11-20T11:43 | 5.0 | verified (value seen earlier) | The two decisions from before are still open, now in Section 5.0: - **Window:** 2 s (which matches F1 and F2) or 1 s (which matches the phantom sets and the ORB-SLAM3 comparison)? |
| 12 | 2026-11-20T11:43 | 7.92 | verified (value seen earlier) | - **F2 headline:** 7.92 ± 2.56 (over the 5 blocks) or 7.75 ± 3.15 (over the 26 sweeps)? |
| 12 | 2026-11-20T11:43 | 2.56 | verified (value seen earlier) | - **F2 headline:** 7.92 ± 2.56 (over the 5 blocks) or 7.75 ± 3.15 (over the 26 sweeps)? |
| 12 | 2026-11-20T11:43 | 7.75 | verified (value seen earlier) | - **F2 headline:** 7.92 ± 2.56 (over the 5 blocks) or 7.75 ± 3.15 (over the 26 sweeps)? |
| 12 | 2026-11-20T11:43 | 3.15 | verified (value seen earlier) | - **F2 headline:** 7.92 ± 2.56 (over the 5 blocks) or 7.75 ± 3.15 (over the 26 sweeps)? |
| 14 | 2026-11-20T15:32 | 2.0 | verified (value seen earlier) | So `compare_stats.py --window 2.0` would compare ours at 2 s against ORB-SLAM3 at 1 s. |
| 14 | 2026-11-20T15:32 | 1.96 | verified (value seen earlier) | The check values (52 of 63, 1.96 [1.30, 2.61]) will then change. |
| 14 | 2026-11-20T15:32 | 1.30 | verified (value seen earlier) | The check values (52 of 63, 1.96 [1.30, 2.61]) will then change. |
| 14 | 2026-11-20T15:32 | 2.61 | verified (value seen earlier) | The check values (52 of 63, 1.96 [1.30, 2.61]) will then change. |
| 14 | 2026-11-20T15:32 | 0.05 | verified (value seen earlier) | **The 0.05 mm rule in Sec. |
| 14 | 2026-11-20T15:32 | 0.01 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 0.05 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 2.28 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 2.26 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 5.85 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 5.86 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 2.24 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 2.19 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 3.58 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 3.56 | verified (value seen earlier) | 7 doesn't fit a window change.** Under D1 the phantom values move by 0.01–0.05 mm (2.28 → 2.26, 5.85 → 5.86, 2.24 → 2.19, 3.58 → 3.56). |
| 14 | 2026-11-20T15:32 | 7.1 | verified (value seen earlier) | Rule 7.1 would keep the old 1 s text, so the tables would quietly stay on two windows. |
| 14 | 2026-11-20T15:32 | 7.3 | verified (value seen earlier) | Two claims in 7.3 are affected: "5.85 mm in an emptied room" and "2.28 to 13.57 mm". |
| 14 | 2026-11-20T15:32 | 5.85 | verified (value seen earlier) | Two claims in 7.3 are affected: "5.85 mm in an emptied room" and "2.28 to 13.57 mm". |
| 14 | 2026-11-20T15:32 | 2.28 | verified (value seen earlier) | Two claims in 7.3 are affected: "5.85 mm in an emptied room" and "2.28 to 13.57 mm". |
| 14 | 2026-11-20T15:32 | 13.57 | verified (value seen earlier) | Two claims in 7.3 are affected: "5.85 mm in an emptied room" and "2.28 to 13.57 mm". |
| 14 | 2026-11-20T15:32 | 1.5 | verified (value seen earlier) | - `paper/content.tex`, which rule 1.5 and Sec. |
| 14 | 2026-11-20T15:32 | 2.34 | verified (value seen earlier) | The Tier 0 check values (2.34 ± 0.47, 7.92 ± 2.56) match what I computed, and the sweep counts per set in Sec. |
| 14 | 2026-11-20T15:32 | 0.47 | verified (value seen earlier) | The Tier 0 check values (2.34 ± 0.47, 7.92 ± 2.56) match what I computed, and the sweep counts per set in Sec. |
| 14 | 2026-11-20T15:32 | 7.92 | verified (value seen earlier) | The Tier 0 check values (2.34 ± 0.47, 7.92 ± 2.56) match what I computed, and the sweep counts per set in Sec. |
| 14 | 2026-11-20T15:32 | 2.56 | verified (value seen earlier) | The Tier 0 check values (2.34 ± 0.47, 7.92 ± 2.56) match what I computed, and the sweep counts per set in Sec. |
| 15 | 2026-11-20T15:35 | 5.76 | verified (value seen earlier) | 5.76 ± 1.42 / |
| 15 | 2026-11-20T15:35 | 1.42 | verified (value seen earlier) | 5.76 ± 1.42 / |
| 15 | 2026-11-20T15:35 | 11.49 | verified (value seen earlier) | 11.49 ± 0.79 / |
| 15 | 2026-11-20T15:35 | 0.79 | verified (value seen earlier) | 11.49 ± 0.79 / |
| 15 | 2026-11-20T15:35 | 5.77 | verified (value seen earlier) | One small thing: the README gives 5.77 for the first row, against 5.76 here, which suggests that row was read at a different window. |
| 15 | 2026-11-20T15:35 | 5.76 | verified (value seen earlier) | One small thing: the README gives 5.77 for the first row, against 5.76 here, which suggests that row was read at a different window. |
| 15 | 2026-11-20T15:35 | 7.1 | verified (value seen earlier) | Rule 7.1 would catch it. |
| 18 | 2026-11-20T15:38 | 2.0 | verified (value seen earlier) | The window key is `per_sweep["smoothed 2 s"]`, not `per_sweep["2.0"]`; |
| 19 | 2026-11-20T15:40 | 2.0 | verified (value seen earlier) | wc -l          # expect 89 $PY -c " import json,glob s={json.load(open(f))['args']['smooth'] for f in glob.glob('runs/paper_final/slam-*/slam_eval.json')} print('smooth values:', s)"                                 # expect {2.0} ``` |
| 21 | 2026-11-20T15:40 | 2.0 | verified (value seen earlier) | wc -l          # expect 89 $PY -c " import json,glob s={json.load(open(f))['args']['smooth'] for f in glob.glob('runs/paper_final/slam-*/slam_eval.json')} print('smooth values:', s)"                                 # expect {2.0} ``` |
| 22 | 2026-11-20T15:43 | 0.25 | verified (value seen earlier) | For our system, `scr_track.json` already stores every window (raw, 0.25, 0.5, 1 and 2 s, plus the real-time variants), so the 2 s values just need reading. |
| 22 | 2026-11-20T15:43 | 0.5 | verified (value seen earlier) | For our system, `scr_track.json` already stores every window (raw, 0.25, 0.5, 1 and 2 s, plus the real-time variants), so the 2 s values just need reading. |
| 22 | 2026-11-20T15:43 | 7.1 | verified (value seen earlier) | The plan doesn't cover everything rule 7.1 says must move to 2 s. |
| 22 | 2026-11-20T15:43 | 7.1 | verified (value seen earlier) | Then the plan's Tier 0 will cover everything rule 7.1 requires. |
| 25 | 2026-11-20T16:14 | 1.79 | verified with its set/sweep | For F1-test: full SLAM 1.79 → 1.80 and each frame relocalised 1.72 → 1.74. |
| 25 | 2026-11-20T16:14 | 1.80 | verified with its set/sweep | For F1-test: full SLAM 1.79 → 1.80 and each frame relocalised 1.72 → 1.74. |
| 25 | 2026-11-20T16:14 | 1.72 | verified with its set/sweep | For F1-test: full SLAM 1.79 → 1.80 and each frame relocalised 1.72 → 1.74. |
| 25 | 2026-11-20T16:14 | 1.74 | verified with its set/sweep | For F1-test: full SLAM 1.79 → 1.80 and each frame relocalised 1.72 → 1.74. |
| 25 | 2026-11-20T16:14 | 2.0 | verified (value seen earlier) | wc -l          # expect 89 $PY -c " import json,glob s={json.load(open(f))['args']['smooth'] for f in glob.glob('runs/paper_final/slam-*/slam_eval.json')} print('smooth values:', s)"                                 # expect {2.0} ``` |
| 29 | 2026-11-20T16:18 | 2.34 | verified with its set/sweep | - At 2 s: F1-test 2.34 ± 0.47, F2 7.92 ± 2.56 over the five sets, the self-mapped seeds and the oracle seeds. |
| 29 | 2026-11-20T16:18 | 0.47 | verified with its set/sweep | - At 2 s: F1-test 2.34 ± 0.47, F2 7.92 ± 2.56 over the five sets, the self-mapped seeds and the oracle seeds. |
| 29 | 2026-11-20T16:18 | 7.92 | verified with its set/sweep | - At 2 s: F1-test 2.34 ± 0.47, F2 7.92 ± 2.56 over the five sets, the self-mapped seeds and the oracle seeds. |
| 29 | 2026-11-20T16:18 | 2.56 | verified with its set/sweep | - At 2 s: F1-test 2.34 ± 0.47, F2 7.92 ± 2.56 over the five sets, the self-mapped seeds and the oracle seeds. |
| 29 | 2026-11-20T16:18 | 2.28 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 29 | 2026-11-20T16:18 | 4.43 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 29 | 2026-11-20T16:18 | 3.11 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 29 | 2026-11-20T16:18 | 2.24 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 29 | 2026-11-20T16:18 | 5.85 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 29 | 2026-11-20T16:18 | 13.57 | verified (value seen earlier) | - At 1 s: the phantom values 2.28 / 4.43 / 3.11 / 2.24 / 5.85 and the generic scan's 13.57. |
| 31 | 2026-11-20T16:19 | 2.28 | verified (value seen earlier) | 2.28 / 4.43 / 3.11 / 2.24 / 5.85 / |
| 31 | 2026-11-20T16:19 | 4.43 | verified (value seen earlier) | 2.28 / 4.43 / 3.11 / 2.24 / 5.85 / |
| 31 | 2026-11-20T16:19 | 3.11 | verified (value seen earlier) | 2.28 / 4.43 / 3.11 / 2.24 / 5.85 / |
| 31 | 2026-11-20T16:19 | 2.24 | verified (value seen earlier) | 2.28 / 4.43 / 3.11 / 2.24 / 5.85 / |
| 31 | 2026-11-20T16:19 | 5.85 | verified (value seen earlier) | 2.28 / 4.43 / 3.11 / 2.24 / 5.85 / |
| 31 | 2026-11-20T16:19 | 2.26 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 0.38 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 4.41 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 0.92 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 3.09 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 0.93 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 2.19 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 0.25 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 5.86 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 1.06 | verified (value seen earlier) | **2.26 ± 0.38 / 4.41 ± 0.92 / 3.09 ± 0.93 / 2.19 ± 0.25 / 5.86 ± 1.06** / |
| 31 | 2026-11-20T16:19 | 3.58 | verified (value seen earlier) | 3.58 / |
| 31 | 2026-11-20T16:19 | 3.56 | verified (value seen earlier) | **3.56 ± 1.57** (over 32 sweeps: 3.45 ± 1.46) / |
| 31 | 2026-11-20T16:19 | 1.57 | verified (value seen earlier) | **3.56 ± 1.57** (over 32 sweeps: 3.45 ± 1.46) / |
| 31 | 2026-11-20T16:19 | 3.45 | verified (value seen earlier) | **3.56 ± 1.57** (over 32 sweeps: 3.45 ± 1.46) / |
| 31 | 2026-11-20T16:19 | 1.46 | verified (value seen earlier) | **3.56 ± 1.57** (over 32 sweeps: 3.45 ± 1.46) / |
| 31 | 2026-11-20T16:19 | 2.28 | verified (value seen earlier) | Abstract "from 2.28 to 13.57 mm" / |
| 31 | 2026-11-20T16:19 | 13.57 | verified (value seen earlier) | Abstract "from 2.28 to 13.57 mm" / |
| 31 | 2026-11-20T16:19 | 2.28 | verified (value seen earlier) | 2.28 / |
| 31 | 2026-11-20T16:19 | 2.26 | verified (value seen earlier) | **2.26** (13.57 unchanged) / |
| 31 | 2026-11-20T16:19 | 13.57 | verified (value seen earlier) | **2.26** (13.57 unchanged) / |
| 31 | 2026-11-20T16:19 | 1.96 | verified (value seen earlier) | lower on 52 of 63, 1.96 [1.30, 2.61] / |
| 31 | 2026-11-20T16:19 | 1.30 | verified (value seen earlier) | lower on 52 of 63, 1.96 [1.30, 2.61] / |
| 31 | 2026-11-20T16:19 | 2.61 | verified (value seen earlier) | lower on 52 of 63, 1.96 [1.30, 2.61] / |
| 31 | 2026-11-20T16:19 | 1.95 | verified (value seen earlier) | **51 of 63, 1.95 [1.28, 2.61]**, p < 0.001 / |
| 31 | 2026-11-20T16:19 | 1.28 | verified (value seen earlier) | **51 of 63, 1.95 [1.28, 2.61]**, p < 0.001 / |
| 31 | 2026-11-20T16:19 | 2.61 | verified (value seen earlier) | **51 of 63, 1.95 [1.28, 2.61]**, p < 0.001 / |
| 31 | 2026-11-20T16:19 | 0.001 | verified (value seen earlier) | **51 of 63, 1.95 [1.28, 2.61]**, p < 0.001 / |
| 31 | 2026-11-20T16:19 | 2.28 | verified (value seen earlier) | **50 of 63**, 2.28 [1.60, 3.02] / |
| 31 | 2026-11-20T16:19 | 1.60 | verified (value seen earlier) | **50 of 63**, 2.28 [1.60, 3.02] / |
| 31 | 2026-11-20T16:19 | 3.02 | verified (value seen earlier) | **50 of 63**, 2.28 [1.60, 3.02] / |
| 31 | 2026-11-20T16:19 | 0.68 | verified (value seen earlier) | 49 of 63, 0.68 [−2.14, 2.38] / |
| 31 | 2026-11-20T16:19 | -2.14 | verified (value seen earlier) | 49 of 63, 0.68 [−2.14, 2.38] / |
| 31 | 2026-11-20T16:19 | 2.38 | verified (value seen earlier) | 49 of 63, 0.68 [−2.14, 2.38] / |
| 31 | 2026-11-20T16:19 | 0.49 | verified (value seen earlier) | 0.49 / |
| 31 | 2026-11-20T16:19 | 0.48 | verified (value seen earlier) | **0.48** / |
| 31 | 2026-11-20T16:19 | 0.29 | verified (value seen earlier) | **0.29** (paired range 0.13–0.48) / |
| 31 | 2026-11-20T16:19 | 0.13 | verified (value seen earlier) | **0.29** (paired range 0.13–0.48) / |
| 31 | 2026-11-20T16:19 | 0.48 | verified (value seen earlier) | **0.29** (paired range 0.13–0.48) / |
| 31 | 2026-11-20T16:19 | 2.34 | verified with its set/sweep | These match the paper to the reported decimals and need no change: - F1-test 2.34 ± 0.47. |
| 31 | 2026-11-20T16:19 | 0.47 | verified with its set/sweep | These match the paper to the reported decimals and need no change: - F1-test 2.34 ± 0.47. |
| 31 | 2026-11-20T16:19 | 7.92 | verified (value seen earlier) | - F2 7.92 ± 2.56 over the five sets (over the 26 sweeps it is 7.75 ± 3.15). |
| 31 | 2026-11-20T16:19 | 2.56 | verified (value seen earlier) | - F2 7.92 ± 2.56 over the five sets (over the 26 sweeps it is 7.75 ± 3.15). |
| 31 | 2026-11-20T16:19 | 7.75 | verified (value seen earlier) | - F2 7.92 ± 2.56 over the five sets (over the 26 sweeps it is 7.75 ± 3.15). |
| 31 | 2026-11-20T16:19 | 3.15 | verified (value seen earlier) | - F2 7.92 ± 2.56 over the five sets (over the 26 sweeps it is 7.75 ± 3.15). |
| 31 | 2026-11-20T16:19 | 13.57 | verified with its set/sweep | - P-ref generic 13.57. |
| 31 | 2026-11-20T16:19 | 0.0078 | verified with its set/sweep | generic test on P-ref: the exam-view map is lower on all 8 sweeps, p = 0.0078. |
| 31 | 2026-11-20T16:19 | 2.34 | verified (value seen earlier) | - The self-mapped seeds 2.34 / 2.22 / 2.25. |
| 31 | 2026-11-20T16:19 | 2.22 | verified (value seen earlier) | - The self-mapped seeds 2.34 / 2.22 / 2.25. |
| 31 | 2026-11-20T16:19 | 2.25 | verified (value seen earlier) | - The self-mapped seeds 2.34 / 2.22 / 2.25. |
| 31 | 2026-11-20T16:19 | 0.49 | verified (value seen earlier) | The 0.49 and the 0.30 I gave earlier were computed from rounded means; |
| 31 | 2026-11-20T16:19 | 0.30 | verified (value seen earlier) | The 0.49 and the 0.30 I gave earlier were computed from rounded means; |
| 31 | 2026-11-20T16:19 | 1.98 | verified (value seen earlier) | the script uses unrounded ones, so the oracle mean is 1.98 and the gaps are 0.48 and 0.29. |
| 31 | 2026-11-20T16:19 | 0.48 | verified (value seen earlier) | the script uses unrounded ones, so the oracle mean is 1.98 and the gaps are 0.48 and 0.29. |
| 31 | 2026-11-20T16:19 | 0.29 | verified (value seen earlier) | the script uses unrounded ones, so the oracle mean is 1.98 and the gaps are 0.48 and 0.29. |
| 31 | 2026-11-20T16:19 | -2.14 | verified (value seen earlier) | Two other things: - **The localisation-only interval crosses zero** (−2.14 to 2.38) even though p < 0.001. |
| 31 | 2026-11-20T16:19 | 2.38 | verified (value seen earlier) | Two other things: - **The localisation-only interval crosses zero** (−2.14 to 2.38) even though p < 0.001. |
| 31 | 2026-11-20T16:19 | 0.001 | verified (value seen earlier) | Two other things: - **The localisation-only interval crosses zero** (−2.14 to 2.38) even though p < 0.001. |
| 31 | 2026-11-20T16:19 | 2.04 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 1.42 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 2.68 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 1.63 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 0.63 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 2.48 | verified (value seen earlier) | Runs 2 and 3 don't show this: they give 2.04 [1.42, 2.68] and 1.63 [0.63, 2.48]. |
| 31 | 2026-11-20T16:19 | 3.09 | verified (value seen earlier) | Over the three runs, ORB-SLAM3's mean is 3.09–4.46 mm. |
| 31 | 2026-11-20T16:19 | 4.46 | verified (value seen earlier) | Over the three runs, ORB-SLAM3's mean is 3.09–4.46 mm. |
| 31 | 2026-11-20T16:19 | -2.14 | verified (value seen earlier) | - **The LaTeX strings need two touch-ups before pasting.** A negative interval prints as `-2.14--2.38` and should be `$-2.14$ to $2.38$`. |
| 31 | 2026-11-20T16:19 | -2.38 | verified (value seen earlier) | - **The LaTeX strings need two touch-ups before pasting.** A negative interval prints as `-2.14--2.38` and should be `$-2.14$ to $2.38$`. |
| 31 | 2026-11-20T16:19 | -2.14 | verified (value seen earlier) | - **The LaTeX strings need two touch-ups before pasting.** A negative interval prints as `-2.14--2.38` and should be `$-2.14$ to $2.38$`. |
| 31 | 2026-11-20T16:19 | 2.38 | verified (value seen earlier) | - **The LaTeX strings need two touch-ups before pasting.** A negative interval prints as `-2.14--2.38` and should be `$-2.14$ to $2.38$`. |
| 31 | 2026-11-20T16:19 | 0.01 | verified (value seen earlier) | One p value prints as `0.01` instead of `0.010`. |
| 31 | 2026-11-20T16:19 | 0.010 | see note - formatting remark (how a p value prints), not a result | One p value prints as `0.01` instead of `0.010`. |
| 32 | 2026-11-20T16:20 | 7.1 | verified (value seen earlier) | I haven't checked these, and rule 7.1 requires all tables on 2 s. |
| 32 | 2026-11-20T16:20 | 4.1 | verified (value seen earlier) | The current 4.1 / 13.4 come from old PnP networks. |
| 32 | 2026-11-20T16:20 | 13.4 | verified (value seen earlier) | The current 4.1 / 13.4 come from old PnP networks. |
| 32 | 2026-11-20T16:20 | 81.5 | verified (value seen earlier) | 81.5 and 28.2 mm). |
| 32 | 2026-11-20T16:20 | 28.2 | verified (value seen earlier) | 81.5 and 28.2 mm). |
| 32 | 2026-11-20T16:20 | 0.1 | verified (value seen earlier) | **Tier 2 (full re-run) isn't needed.** The plan triggers it only if a headline value moves by more than 0.1 mm. |
| 32 | 2026-11-20T16:20 | 0.05 | verified with its set/sweep | The largest change from switching windows is 0.05 mm (P-people 2.24 → 2.19), and F1-test and F2 didn't change at all. |
| 32 | 2026-11-20T16:20 | 2.24 | verified with its set/sweep | The largest change from switching windows is 0.05 mm (P-people 2.24 → 2.19), and F1-test and F2 didn't change at all. |
| 32 | 2026-11-20T16:20 | 2.19 | verified with its set/sweep | The largest change from switching windows is 0.05 mm (P-people 2.24 → 2.19), and F1-test and F2 didn't change at all. |
| 36 | 2026-11-20T16:24 | 2.26 | verified with its set/sweep | The shape files (`shape-5XX.md`, `shape-5XX-extra.md`, `shape-v2map-4XX.md`) were computed from 2 s poses: their "absolute" column gives P-ref 2.26, not the 2.28 printed in the table. |
| 36 | 2026-11-20T16:24 | 2.28 | verified with its set/sweep | The shape files (`shape-5XX.md`, `shape-5XX-extra.md`, `shape-v2map-4XX.md`) were computed from 2 s poses: their "absolute" column gives P-ref 2.26, not the 2.28 printed in the table. |
| 36 | 2026-11-20T16:24 | 2.28 | verified (value seen earlier) | 1 s (2.28, 4.43, 3.11, 2.24, 5.85) / |
| 36 | 2026-11-20T16:24 | 4.43 | verified (value seen earlier) | 1 s (2.28, 4.43, 3.11, 2.24, 5.85) / |
| 36 | 2026-11-20T16:24 | 3.11 | verified (value seen earlier) | 1 s (2.28, 4.43, 3.11, 2.24, 5.85) / |
| 36 | 2026-11-20T16:24 | 2.24 | verified (value seen earlier) | 1 s (2.28, 4.43, 3.11, 2.24, 5.85) / |
| 36 | 2026-11-20T16:24 | 5.85 | verified (value seen earlier) | 1 s (2.28, 4.43, 3.11, 2.24, 5.85) / |
| 36 | 2026-11-20T16:24 | 2.26 | verified (value seen earlier) | Absolute → 2.26, 4.41, 3.09, 2.19, 5.86; |
| 36 | 2026-11-20T16:24 | 4.41 | verified (value seen earlier) | Absolute → 2.26, 4.41, 3.09, 2.19, 5.86; |
| 36 | 2026-11-20T16:24 | 3.09 | verified (value seen earlier) | Absolute → 2.26, 4.41, 3.09, 2.19, 5.86; |
| 36 | 2026-11-20T16:24 | 2.19 | verified (value seen earlier) | Absolute → 2.26, 4.41, 3.09, 2.19, 5.86; |
| 36 | 2026-11-20T16:24 | 5.86 | verified (value seen earlier) | Absolute → 2.26, 4.41, 3.09, 2.19, 5.86; |
| 36 | 2026-11-20T16:24 | 13.57 | verified (value seen earlier) | 1 s (13.57, 3.36, 6.35, 5.07, 13.03) / |
| 36 | 2026-11-20T16:24 | 3.36 | verified (value seen earlier) | 1 s (13.57, 3.36, 6.35, 5.07, 13.03) / |
| 36 | 2026-11-20T16:24 | 6.35 | verified (value seen earlier) | 1 s (13.57, 3.36, 6.35, 5.07, 13.03) / |
| 36 | 2026-11-20T16:24 | 5.07 | verified (value seen earlier) | 1 s (13.57, 3.36, 6.35, 5.07, 13.03) / |
| 36 | 2026-11-20T16:24 | 13.03 | verified (value seen earlier) | 1 s (13.57, 3.36, 6.35, 5.07, 13.03) / |
| 36 | 2026-11-20T16:24 | 13.57 | verified (value seen earlier) | → 13.57, 3.35, 6.32, 5.09, 13.08 / |
| 36 | 2026-11-20T16:24 | 3.35 | verified (value seen earlier) | → 13.57, 3.35, 6.32, 5.09, 13.08 / |
| 36 | 2026-11-20T16:24 | 6.32 | verified (value seen earlier) | → 13.57, 3.35, 6.32, 5.09, 13.08 / |
| 36 | 2026-11-20T16:24 | 5.09 | verified (value seen earlier) | → 13.57, 3.35, 6.32, 5.09, 13.08 / |
| 36 | 2026-11-20T16:24 | 13.08 | verified (value seen earlier) | → 13.57, 3.35, 6.32, 5.09, 13.08 / |
| 36 | 2026-11-20T16:24 | 3.15 | verified (value seen earlier) | 1 s (3.15) / |
| 36 | 2026-11-20T16:24 | 1.81 | verified (value seen earlier) | 2 s (1.81) / |
| 36 | 2026-11-20T16:24 | 3.11 | verified (value seen earlier) | → 3.11 / |
| 36 | 2026-11-20T16:24 | 1.85 | verified (value seen earlier) | 1 s (1.85 / 10.95) / |
| 36 | 2026-11-20T16:24 | 10.95 | verified (value seen earlier) | 1 s (1.85 / 10.95) / |
| 36 | 2026-11-20T16:24 | 1.67 | verified (value seen earlier) | 2 s (1.67 / 3.93) / |
| 36 | 2026-11-20T16:24 | 3.93 | verified (value seen earlier) | 2 s (1.67 / 3.93) / |
| 36 | 2026-11-20T16:24 | 1.81 | verified (value seen earlier) | → 1.81 / 10.93 / |
| 36 | 2026-11-20T16:24 | 10.93 | verified (value seen earlier) | → 1.81 / 10.93 / |
| 36 | 2026-11-20T16:24 | 2.50 | verified (value seen earlier) | 1 s (2.50, 4.28, 40.9, 13.9) / |
| 36 | 2026-11-20T16:24 | 4.28 | verified (value seen earlier) | 1 s (2.50, 4.28, 40.9, 13.9) / |
| 36 | 2026-11-20T16:24 | 40.9 | verified (value seen earlier) | 1 s (2.50, 4.28, 40.9, 13.9) / |
| 36 | 2026-11-20T16:24 | 13.9 | verified (value seen earlier) | 1 s (2.50, 4.28, 40.9, 13.9) / |
| 36 | 2026-11-20T16:24 | 2.48 | verified (value seen earlier) | → 2.48, 4.23, 40.7, 13.6 / |
| 36 | 2026-11-20T16:24 | 4.23 | verified (value seen earlier) | → 2.48, 4.23, 40.7, 13.6 / |
| 36 | 2026-11-20T16:24 | 40.7 | verified (value seen earlier) | → 2.48, 4.23, 40.7, 13.6 / |
| 36 | 2026-11-20T16:24 | 13.6 | verified (value seen earlier) | → 2.48, 4.23, 40.7, 13.6 / |
| 36 | 2026-11-20T16:24 | 2.53 | verified (value seen earlier) | 1 s (2.53, 2.34, 2.37, 2.28) / |
| 36 | 2026-11-20T16:24 | 2.34 | verified (value seen earlier) | 1 s (2.53, 2.34, 2.37, 2.28) / |
| 36 | 2026-11-20T16:24 | 2.37 | verified (value seen earlier) | 1 s (2.53, 2.34, 2.37, 2.28) / |
| 36 | 2026-11-20T16:24 | 2.28 | verified (value seen earlier) | 1 s (2.53, 2.34, 2.37, 2.28) / |
| 36 | 2026-11-20T16:24 | 2.53 | verified (value seen earlier) | → 2.53, 2.31, 2.34, 2.26 / |
| 36 | 2026-11-20T16:24 | 2.31 | verified (value seen earlier) | → 2.53, 2.31, 2.34, 2.26 / |
| 36 | 2026-11-20T16:24 | 2.34 | verified (value seen earlier) | → 2.53, 2.31, 2.34, 2.26 / |
| 36 | 2026-11-20T16:24 | 2.26 | verified (value seen earlier) | → 2.53, 2.31, 2.34, 2.26 / |
| 36 | 2026-11-20T16:24 | 2.34 | verified with its set/sweep | F1-test 2.34 / 1.72 / |
| 36 | 2026-11-20T16:24 | 1.72 | verified with its set/sweep | F1-test 2.34 / 1.72 / |
| 36 | 2026-11-20T16:24 | 1.84 | verified (value seen earlier) | **Comparison table (`tab:baselines`)** - The ORB-SLAM3 localisation-only row (1.84 / 1.30 / 8.37, jitter 0.68) is at 1 s. |
| 36 | 2026-11-20T16:24 | 1.30 | verified (value seen earlier) | **Comparison table (`tab:baselines`)** - The ORB-SLAM3 localisation-only row (1.84 / 1.30 / 8.37, jitter 0.68) is at 1 s. |
| 36 | 2026-11-20T16:24 | 8.37 | verified (value seen earlier) | **Comparison table (`tab:baselines`)** - The ORB-SLAM3 localisation-only row (1.84 / 1.30 / 8.37, jitter 0.68) is at 1 s. |
| 36 | 2026-11-20T16:24 | 0.68 | verified (value seen earlier) | **Comparison table (`tab:baselines`)** - The ORB-SLAM3 localisation-only row (1.84 / 1.30 / 8.37, jitter 0.68) is at 1 s. |
| 36 | 2026-11-20T16:24 | 1.85 | verified with its set/sweep | The new absolute value for F1-test, localisation only, is 1.85. |
| 36 | 2026-11-20T16:24 | 1.84 | verified (value seen earlier) | - The "SLAM Reference" paragraph (1.84, 8.37, 2.36; |
| 36 | 2026-11-20T16:24 | 8.37 | verified (value seen earlier) | - The "SLAM Reference" paragraph (1.84, 8.37, 2.36; |
| 36 | 2026-11-20T16:24 | 2.36 | verified (value seen earlier) | - The "SLAM Reference" paragraph (1.84, 8.37, 2.36; |
| 36 | 2026-11-20T16:24 | 4.45 | verified with its set/sweep | 4.45 without F2-arm; |
| 36 | 2026-11-20T16:24 | 2.88 | verified (value seen earlier) | 2.88 with the generic scan) is at 1 s throughout. |
| 36 | 2026-11-20T16:24 | 4.43 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 6.3 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 2.81 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 0.4 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 0.9 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 8.5 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 2.26 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 0.03 | verified (value seen earlier) | **Not yet checked: occlusion rows and phantom seeds.** These are the occlusion rows (4.43 (6.3) / 2.81 …), the occlusion text (0.4–0.9 mm, at most 8.5 mm) and the seeds paragraph (2.26 ± 0.03 …). |
| 36 | 2026-11-20T16:24 | 4.43 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 6.3 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 5.16 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 7.5 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 5.28 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 8.5 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 3.11 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 5.1 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 3.54 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 6.1 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 3.89 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 6.6 | verified with its set/sweep | The paper's occlusion rows are P-rearr1 4.43 (6.3) / 5.16 (7.5) / 5.28 (8.5) and P-rearr2 3.11 (5.1) / 3.54 (6.1) / 3.89 (6.6). |
| 36 | 2026-11-20T16:24 | 2.26 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 0.03 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 4.20 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 0.23 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 3.17 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 0.12 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 2.22 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 0.03 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 6.00 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 0.27 | verified (value seen earlier) | Its seed values are 2.26 ± 0.03, 4.20 ± 0.23, 3.17 ± 0.12, 2.22 ± 0.03 and 6.00 ± 0.27. |
| 36 | 2026-11-20T16:24 | 2.81 | verified (value seen earlier) | The occlusion shape values (2.81, 3.38, 3.88, …) and ORB-SLAM3's 132.2 / 12.9 mm under occlusion also need 2 s versions. |
| 36 | 2026-11-20T16:24 | 3.38 | verified (value seen earlier) | The occlusion shape values (2.81, 3.38, 3.88, …) and ORB-SLAM3's 132.2 / 12.9 mm under occlusion also need 2 s versions. |
| 36 | 2026-11-20T16:24 | 3.88 | verified (value seen earlier) | The occlusion shape values (2.81, 3.38, 3.88, …) and ORB-SLAM3's 132.2 / 12.9 mm under occlusion also need 2 s versions. |
| 36 | 2026-11-20T16:24 | 132.2 | verified (value seen earlier) | The occlusion shape values (2.81, 3.38, 3.88, …) and ORB-SLAM3's 132.2 / 12.9 mm under occlusion also need 2 s versions. |
| 36 | 2026-11-20T16:24 | 12.9 | verified (value seen earlier) | The occlusion shape values (2.81, 3.38, 3.88, …) and ORB-SLAM3's 132.2 / 12.9 mm under occlusion also need 2 s versions. |
| 39 | 2026-11-20T16:25 | 7.1 | verified (value seen earlier) | 7.1**, between the replacement rule and "Where to run". |
| 39 | 2026-11-20T16:25 | 5.16 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 7.5 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 3.54 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 6.1 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 2.26 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 0.03 | verified (value seen earlier) | **Your output confirms the occlusion rows and phantom seeds were at 1 s:** the 1 s column reproduces every paper value (5.16 (7.5), 3.54 (6.1), 2.26 ± 0.03, …). |
| 39 | 2026-11-20T16:25 | 0.4 | verified (value seen earlier) | At 2 s: - **Occlusion:** the increase becomes 0.4–0.8 mm instead of 0.4–0.9 (the abstract's "at most 0.9 mm" too). |
| 39 | 2026-11-20T16:25 | 0.8 | verified (value seen earlier) | At 2 s: - **Occlusion:** the increase becomes 0.4–0.8 mm instead of 0.4–0.9 (the abstract's "at most 0.9 mm" too). |
| 39 | 2026-11-20T16:25 | 0.4 | verified (value seen earlier) | At 2 s: - **Occlusion:** the increase becomes 0.4–0.8 mm instead of 0.4–0.9 (the abstract's "at most 0.9 mm" too). |
| 39 | 2026-11-20T16:25 | 0.9 | verified (value seen earlier) | At 2 s: - **Occlusion:** the increase becomes 0.4–0.8 mm instead of 0.4–0.9 (the abstract's "at most 0.9 mm" too). |
| 39 | 2026-11-20T16:25 | 0.9 | verified (value seen earlier) | At 2 s: - **Occlusion:** the increase becomes 0.4–0.8 mm instead of 0.4–0.9 (the abstract's "at most 0.9 mm" too). |
| 39 | 2026-11-20T16:25 | 8.4 | verified (value seen earlier) | The worst sweep is 8.4 mm, so "no sweep above 8.5 mm" still holds. |
| 39 | 2026-11-20T16:25 | 8.5 | verified (value seen earlier) | The worst sweep is 8.4 mm, so "no sweep above 8.5 mm" still holds. |
| 39 | 2026-11-20T16:25 | 2.23 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 4.19 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 3.14 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 2.19 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 6.00 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 0.25 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 0.27 | verified (value seen earlier) | - **Phantom seeds:** 2.23, 4.19, 3.14, 2.19 and 6.00, with the largest SD now 0.25 instead of 0.27. |
| 39 | 2026-11-20T16:25 | 1.30 | verified (value seen earlier) | It provides the ORB-SLAM3 shape and jitter at 2 s for the comparison table (now 1.30 and 0.68 at 1 s). |
| 39 | 2026-11-20T16:25 | 0.68 | verified (value seen earlier) | It provides the ORB-SLAM3 shape and jitter at 2 s for the comparison table (now 1.30 and 0.68 at 1 s). |
| 39 | 2026-11-20T16:25 | 8.37 | verified (value seen earlier) | Then the rest of that table's ORB-SLAM3 row and the SLAM paragraph (8.37, 2.36, 4.45, 2.88) can be filled from `runs/paper_final/`. |
| 39 | 2026-11-20T16:25 | 2.36 | verified (value seen earlier) | Then the rest of that table's ORB-SLAM3 row and the SLAM paragraph (8.37, 2.36, 4.45, 2.88) can be filled from `runs/paper_final/`. |
| 39 | 2026-11-20T16:25 | 4.45 | verified (value seen earlier) | Then the rest of that table's ORB-SLAM3 row and the SLAM paragraph (8.37, 2.36, 4.45, 2.88) can be filled from `runs/paper_final/`. |
| 39 | 2026-11-20T16:25 | 2.88 | verified (value seen earlier) | Then the rest of that table's ORB-SLAM3 row and the SLAM paragraph (8.37, 2.36, 4.45, 2.88) can be filled from `runs/paper_final/`. |
| 39 | 2026-11-20T16:25 | 59.4 | verified with its set/sweep | - P-ref's map on P-rearr2 (59.4 mm, 21 % posed); |
| 41 | 2026-11-20T16:27 | 1.72 | verified with its set/sweep | The existing ORB-SLAM3 shape file, `runs/shape-reloc-occ.md`, was computed from 1 s poses (F1-test relocalised 1.72, the 1 s value), so it can't be reused. |
| 41 | 2026-11-20T16:27 | 59.4 | verified with its set/sweep | It covers P-ref's map on P-rearr2 (59.4 mm, 21 % posed), the posed shares, and the p90 of 46.6 mm. |
| 41 | 2026-11-20T16:27 | 46.6 | verified with its set/sweep | It covers P-ref's map on P-rearr2 (59.4 mm, 21 % posed), the posed shares, and the p90 of 46.6 mm. |
| 41 | 2026-11-20T16:27 | 7.1 | verified (value seen earlier) | 7.1: the ORB-SLAM3 row of the comparison table, the SLAM paragraph, the occlusion shape errors, and 132.2 / 12.9 mm. |
| 41 | 2026-11-20T16:27 | 132.2 | verified (value seen earlier) | 7.1: the ORB-SLAM3 row of the comparison table, the SLAM paragraph, the occlusion shape errors, and 132.2 / 12.9 mm. |
| 41 | 2026-11-20T16:27 | 12.9 | verified (value seen earlier) | 7.1: the ORB-SLAM3 row of the comparison table, the SLAM paragraph, the occlusion shape errors, and 132.2 / 12.9 mm. |
| 42 | 2026-11-20T16:31 | 2.81 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 3.38 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 3.88 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 1.76 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 2.27 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 2.80 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 42 | 2026-11-20T16:31 | 2.48 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 42 | 2026-11-20T16:31 | 4.23 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 42 | 2026-11-20T16:31 | 58.7 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 42 | 2026-11-20T16:31 | 40.7 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 42 | 2026-11-20T16:31 | 13.6 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 42 | 2026-11-20T16:31 | 46.4 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 2.81 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 3.38 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 3.88 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 1.76 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 2.27 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 2.80 | verified (value seen earlier) | Two results from your output: - **Our shape errors under occlusion** (Step B) are 2.81 / 3.38 / 3.88 and 1.76 / 2.27 / 2.80, the same as in the paper. |
| 43 |  | 2.48 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 4.23 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 58.7 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 40.7 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 13.6 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 43 |  | 46.4 | verified (value seen earlier) | - **The scene-change rows** (Step C) at 2 s are 2.48, 4.23, 58.7 (21 % posed), 40.7 (96 % posed) and 13.6 (p90 46.4). |
| 44 | 2026-11-20T16:31 | 6.2 | verified (value seen earlier) | print(f"{f:30s} mean {np.nanmean(v):6.2f}  worst {np.nanmax(v):6.1f}") EOF ``` |
| 44 | 2026-11-20T16:31 | 6.1 | verified (value seen earlier) | print(f"{f:30s} mean {np.nanmean(v):6.2f}  worst {np.nanmax(v):6.1f}") EOF ``` |
| 44 | 2026-11-20T16:31 | 8.37 | verified with its set/sweep | At 1 s, the paper's values for these were: - localisation only: F2 8.37, F2 without F2-arm 4.45, phantom 2.36; |
| 44 | 2026-11-20T16:31 | 4.45 | verified with its set/sweep | At 1 s, the paper's values for these were: - localisation only: F2 8.37, F2 without F2-arm 4.45, phantom 2.36; |
| 44 | 2026-11-20T16:31 | 2.36 | verified with its set/sweep | At 1 s, the paper's values for these were: - localisation only: F2 8.37, F2 without F2-arm 4.45, phantom 2.36; |
| 44 | 2026-11-20T16:31 | 2.88 | verified with its set/sweep | - P-ref generic: 2.88; |
| 44 | 2026-11-20T16:31 | 38.6 | verified (value seen earlier) | - other occluded modes: worst sweeps 38.6 and 39.7. |
| 44 | 2026-11-20T16:31 | 39.7 | verified (value seen earlier) | - other occluded modes: worst sweeps 38.6 and 39.7. |
| 44 | 2026-11-20T16:31 | 1.84 | verified (value seen earlier) | 1.84 / 1.30 / |
| 44 | 2026-11-20T16:31 | 1.30 | verified (value seen earlier) | 1.84 / 1.30 / |
| 44 | 2026-11-20T16:31 | 1.85 | verified (value seen earlier) | **1.85 / 1.29** / |
| 44 | 2026-11-20T16:31 | 1.29 | verified (value seen earlier) | **1.85 / 1.29** / |
| 44 | 2026-11-20T16:31 | 0.68 | verified (value seen earlier) | 0.68 / |
| 44 | 2026-11-20T16:31 | 0.75 | verified (value seen earlier) | **0.75**, computed from the per-sweep steps. |
| 44 | 2026-11-20T16:31 | 132.2 | verified (value seen earlier) | 132.2 / |
| 44 | 2026-11-20T16:31 | 131.9 | verified (value seen earlier) | **131.9** / |
| 44 | 2026-11-20T16:31 | 12.9 | verified (value seen earlier) | 12.9 / |
| 44 | 2026-11-20T16:31 | 13.0 | verified (value seen earlier) | **13.0** / |
| 44 | 2026-11-20T16:31 | 8.44 | verified (value seen earlier) | 8.44 / |
| 44 | 2026-11-20T16:31 | 8.41 | verified (value seen earlier) | **8.41** (ours 3.88 unchanged) / |
| 44 | 2026-11-20T16:31 | 3.88 | verified (value seen earlier) | **8.41** (ours 3.88 unchanged) / |
| 44 | 2026-11-20T16:31 | 3.38 | verified (value seen earlier) | 3.38, 3.88, 2.27, 2.80 / |
| 44 | 2026-11-20T16:31 | 3.88 | verified (value seen earlier) | 3.38, 3.88, 2.27, 2.80 / |
| 44 | 2026-11-20T16:31 | 2.27 | verified (value seen earlier) | 3.38, 3.88, 2.27, 2.80 / |
| 44 | 2026-11-20T16:31 | 2.80 | verified (value seen earlier) | 3.38, 3.88, 2.27, 2.80 / |
| 44 | 2026-11-20T16:31 | 59.4 | verified (value seen earlier) | 59.4 (21 % posed) / |
| 44 | 2026-11-20T16:31 | 58.7 | verified (value seen earlier) | **58.7** (21 %) / |
| 44 | 2026-11-20T16:31 | 40.9 | verified (value seen earlier) | 40.9 (96 % posed) / |
| 44 | 2026-11-20T16:31 | 40.7 | verified (value seen earlier) | **40.7** (96 %) / |
| 44 | 2026-11-20T16:31 | 13.9 | verified (value seen earlier) | 13.9 (p90 46.6) / |
| 44 | 2026-11-20T16:31 | 46.6 | verified (value seen earlier) | 13.9 (p90 46.6) / |
| 44 | 2026-11-20T16:31 | 13.6 | verified (value seen earlier) | **13.6** (p90 46.4) / |
| 44 | 2026-11-20T16:31 | 46.4 | verified (value seen earlier) | **13.6** (p90 46.4) / |
| 44 | 2026-11-20T16:31 | 5.14 | verified with its set/sweep | One small mismatch: `shape-occ-ours.md` gives 5.14 for P-rearr1 at 30 % occluded, while `scr_track.json` gives 5.15. |
| 44 | 2026-11-20T16:31 | 5.15 | verified with its set/sweep | One small mismatch: `shape-occ-ours.md` gives 5.14 for P-rearr1 at 30 % occluded, while `scr_track.json` gives 5.15. |
| 44 | 2026-11-20T16:31 | 5.15 | verified (value seen earlier) | I'd use 5.15, the same source as every other absolute value. |
| 44 | 2026-11-20T16:31 | 7.1 | verified (value seen earlier) | 7.1 of `rerun_plan.md`. |
| 45 | 2026-11-20T16:32 | 6.2 | verified (value seen earlier) | print(f"{f:30s} mean {np.nanmean(v):6.2f}  worst {np.nanmax(v):6.1f}") EOF ``` |
| 45 | 2026-11-20T16:32 | 6.1 | verified (value seen earlier) | print(f"{f:30s} mean {np.nanmean(v):6.2f}  worst {np.nanmax(v):6.1f}") EOF ``` |
| 46 | 2026-11-20T16:33 | 0.01 | verified (value seen earlier) | Most values move by 0.01–0.05 mm, as expected. |
| 46 | 2026-11-20T16:33 | 0.05 | verified (value seen earlier) | Most values move by 0.01–0.05 mm, as expected. |
| 46 | 2026-11-20T16:33 | 2.65 | verified with its set/sweep | One doesn't: ORB-SLAM3 localisation-only on P-rearr2 with 60 % occluded goes from 2.65 mm at 1 s (`runs/shape-reloc-occ.md`) to **3.46** mm at 2 s. |
| 46 | 2026-11-20T16:33 | 3.46 | verified with its set/sweep | One doesn't: ORB-SLAM3 localisation-only on P-rearr2 with 60 % occluded goes from 2.65 mm at 1 s (`runs/shape-reloc-occ.md`) to **3.46** mm at 2 s. |
| 46 | 2026-11-20T16:33 | 7.1 | verified (value seen earlier) | 7.1. |
| 47 |  | 0.01 | verified (value seen earlier) | Most values move by 0.01–0.05 mm, as expected. |
| 47 |  | 0.05 | verified (value seen earlier) | Most values move by 0.01–0.05 mm, as expected. |
| 47 |  | 2.65 | verified with its set/sweep | One doesn't: ORB-SLAM3 localisation-only on P-rearr2 with 60 % occluded goes from 2.65 mm at 1 s (`runs/shape-reloc-occ.md`) to **3.46** mm at 2 s. |
| 47 |  | 3.46 | verified with its set/sweep | One doesn't: ORB-SLAM3 localisation-only on P-rearr2 with 60 % occluded goes from 2.65 mm at 1 s (`runs/shape-reloc-occ.md`) to **3.46** mm at 2 s. |
| 47 |  | 7.1 | verified (value seen earlier) | 7.1. |
| 48 | 2026-11-20T16:33 | 7.1 | verified (value seen earlier) | 7.1 now lists every 2 s replacement found on this machine, covering the phantom and F2 rows, the scene changes, the occlusion rows, the seeds and all ORB-SLAM3 values. |
| 48 | 2026-11-20T16:33 | 0.05 | verified (value seen earlier) | Nearly all moved by 0.05 mm or less, and every claim still holds: - ORB-SLAM3 is lower in three of the four occluded settings. |
| 48 | 2026-11-20T16:33 | 8.5 | verified (value seen earlier) | - No sweep of ours exceeds 8.5 mm. |
| 48 | 2026-11-20T16:33 | 1.85 | verified (value seen earlier) | - ORB-SLAM3's localisation-only means are still 1.85, 8.37 and 2.35 mm. |
| 48 | 2026-11-20T16:33 | 8.37 | verified (value seen earlier) | - ORB-SLAM3's localisation-only means are still 1.85, 8.37 and 2.35 mm. |
| 48 | 2026-11-20T16:33 | 2.35 | verified (value seen earlier) | - ORB-SLAM3's localisation-only means are still 1.85, 8.37 and 2.35 mm. |
| 48 | 2026-11-20T16:33 | 2.65 | verified with its set/sweep | **P-rearr2, 60 % occluded, ORB-SLAM3 localisation only:** 2.65 at 1 s, but 3.46 at 2 s. |
| 48 | 2026-11-20T16:33 | 3.46 | verified with its set/sweep | **P-rearr2, 60 % occluded, ORB-SLAM3 localisation only:** 2.65 at 1 s, but 3.46 at 2 s. |
| 48 | 2026-11-20T16:33 | 7.2 | verified (value seen earlier) | print(f"  {k}: 1 s {a[k]['us_median']:7.2f} ({a[k]['coverage_pct']:.0f}%)   2 s {b[k]['us_median']:7.2f} ({b[k]['coverage_pct']:.0f}%)") |
| 48 | 2026-11-20T16:33 | 7.2 | verified (value seen earlier) | print(f"  {k}: 1 s {a[k]['us_median']:7.2f} ({a[k]['coverage_pct']:.0f}%)   2 s {b[k]['us_median']:7.2f} ({b[k]['coverage_pct']:.0f}%)") |
| 48 | 2026-11-20T16:33 | 0.68 | verified with its set/sweep | **ORB-SLAM3 jitter on F1-test** goes from 0.68 to 0.75, so smoothing over 2 s gives a larger step than over 1 s. |
| 48 | 2026-11-20T16:33 | 0.75 | verified with its set/sweep | **ORB-SLAM3 jitter on F1-test** goes from 0.68 to 0.75, so smoothing over 2 s gives a larger step than over 1 s. |
| 48 | 2026-11-20T16:33 | 7.1 | verified (value seen earlier) | 7.1 (I can do the edits once you say so); |
| 49 | 2026-11-20T16:34 | 2.5 | verified (value seen earlier) | The changed alignment would also explain why the three remaining sweeps got worse (2.5 → 3.4 mm). |
| 49 | 2026-11-20T16:34 | 3.4 | verified (value seen earlier) | The changed alignment would also explain why the three remaining sweeps got worse (2.5 → 3.4 mm). |
| 49 | 2026-11-20T16:34 | 2.22 | verified (value seen earlier) | Its 1 s mean (2.22) covered only 3 of 8 sweeps. |
| 49 | 2026-11-20T16:34 | 0.5 | verified (value seen earlier) | Does this affect any other run?** This compares the posed share of every sweep at 1 s and 2 s across all 89 runs and lists any run where a sweep lost poses or moved by more than 0.5 mm: ```bash $PY - <<'EOF' import json, glob, os bad = 0 fo |
| 49 | 2026-11-20T16:34 | 0.5 | verified (value seen earlier) | if dc > 1 or not dm <= 0.5: |
| 49 | 2026-11-20T16:34 | 7.2 | verified (value seen earlier) | print(f"{name:32s} {k}: 1 s {a['us_median']:7.2f} ({a['coverage_pct']:.0f}%)  " |
| 49 | 2026-11-20T16:34 | 7.2 | verified (value seen earlier) | f"2 s {b.get('us_median', float('nan')):7.2f} ({b.get('coverage_pct', 0):.0f}%)") |
| 49 | 2026-11-20T16:34 | 0.5 | verified (value seen earlier) | A difference above 0.5 mm can still happen on failing sweeps, such as the 132 mm one, so read the list rather than just the count. |
| 49 | 2026-11-20T16:34 | 7.1 | verified (value seen earlier) | 7.1:** the 3.46 mean, and the "three of four" claim, which depends on this setting. |
| 49 | 2026-11-20T16:34 | 3.46 | verified (value seen earlier) | 7.1:** the 3.46 mean, and the "three of four" claim, which depends on this setting. |
| 50 | 2026-11-20T16:34 | 81.5 | verified (value seen earlier) | 81.5 and 28.2 mm) / |
| 50 | 2026-11-20T16:34 | 28.2 | verified (value seen earlier) | 81.5 and 28.2 mm) / |
| 50 | 2026-11-20T16:34 | 0.05 | verified (value seen earlier) | The largest headline change was 0.05 mm, below the plan's 0.1 mm trigger. |
| 50 | 2026-11-20T16:34 | 0.1 | verified (value seen earlier) | The largest headline change was 0.05 mm, below the plan's 0.1 mm trigger. |
| 50 | 2026-11-20T16:34 | 7.1 | verified (value seen earlier) | 7.1. |
| 52 | 2026-11-20T16:36 | 7.1 | verified (value seen earlier) | 7.1 gets the run-to-run spreads. |
| 54 | 2026-11-20T16:36 | 7.1 | verified (value seen earlier) | 7.1 / |
| 54 | 2026-11-20T16:36 | 6.3 | verified (value seen earlier) | Hand-checked answers and lookups (hand–eye solver, ORB-SLAM3 diff, 6.3 mm run, near/far sources) / |
| 54 | 2026-11-20T16:36 | 0.1 | verified (value seen earlier) | The plan's 0.1 mm trigger for a full re-run wasn't reached, so Tier 2 isn't needed. |
| 54 | 2026-11-20T16:36 | 0.75 | verified with its set/sweep | - The ORB-SLAM3 jitter of 0.75 on F1-test. |
| 54 | 2026-11-20T16:36 | 4.1 | verified (value seen earlier) | - The near/far anchor values (4.1 / 13.4). |
| 54 | 2026-11-20T16:36 | 13.4 | verified (value seen earlier) | - The near/far anchor values (4.1 / 13.4). |
| 54 | 2026-11-20T16:36 | 7.1 | verified (value seen earlier) | 7.1, with the old values recorded in `content.tex` / |
| 55 | 2026-11-20T16:37 | 0.1 | verified (value seen earlier) | - **0.1 Finished:** each task, its result and where its files are, plus the headline numbers at 2 s. |
| 55 | 2026-11-20T16:37 | 7.1 | verified (value seen earlier) | 7.1. |
| 55 | 2026-11-20T16:37 | 0.2 | verified with its set/sweep | - **0.2 Do not use yet:** the incomplete P-rearr2 60 % occluded ORB-SLAM3 run, the claim that depends on it, the jitter of 0.75, the old near/far values, and the 87 % posed share. |
| 55 | 2026-11-20T16:37 | 0.75 | verified with its set/sweep | - **0.2 Do not use yet:** the incomplete P-rearr2 60 % occluded ORB-SLAM3 run, the claim that depends on it, the jitter of 0.75, the old near/far values, and the 87 % posed share. |
| 55 | 2026-11-20T16:37 | 0.3 | verified (value seen earlier) | - **0.3 Waiting:** the remaining tasks in order, with their commands. |
| 55 | 2026-11-20T16:37 | 0.3 | verified (value seen earlier) | When you come back, start at 0.3, item 1. |
| 60 | 2026-11-23T09:53 | 5.9 | verified (value seen earlier) | 5.9 contradicts the rest of the plan.** |
| 60 | 2026-11-23T09:53 | 5.9 | verified (value seen earlier) | 5.9 then lists five trainings (R1–R3), PnP at test time (R4) and re-scoring (R5, R6). |
| 60 | 2026-11-23T09:53 | 5.9 | verified (value seen earlier) | 5.9 as a new tier with its own status, or drop the training rows. |
| 60 | 2026-11-23T09:53 | 4.1 | verified (value seen earlier) | **M4 in `missing_numbers_report.md` still has the old PnP values (4.1 / 13.4).** The paper now cites 2.8 / 6.6 from `coverage_error.md`. |
| 60 | 2026-11-23T09:53 | 13.4 | verified (value seen earlier) | **M4 in `missing_numbers_report.md` still has the old PnP values (4.1 / 13.4).** The paper now cites 2.8 / 6.6 from `coverage_error.md`. |
| 60 | 2026-11-23T09:53 | 2.8 | verified (value seen earlier) | **M4 in `missing_numbers_report.md` still has the old PnP values (4.1 / 13.4).** The paper now cites 2.8 / 6.6 from `coverage_error.md`. |
| 60 | 2026-11-23T09:53 | 6.6 | verified (value seen earlier) | **M4 in `missing_numbers_report.md` still has the old PnP values (4.1 / 13.4).** The paper now cites 2.8 / 6.6 from `coverage_error.md`. |
| 60 | 2026-11-23T09:53 | 127.7 | verified (value seen earlier) | - **Figure 7 calls ORB-SLAM3 "a single run",** but `loc-r2` repeats the failure on the same sweep (127.7 mm). |
| 60 | 2026-11-23T09:53 | 2.38 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 2.00 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 9.15 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 2.43 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 3.6 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 34.9 | verified (value seen earlier) | - **Rule 3 (median or worst sweep) may change which sweeps Figures 4 and 6 show.** It's unknown how the current sweeps (2.38 / 2.00, 9.15 / 2.43, 3.6 / 34.9) were picked. |
| 60 | 2026-11-23T09:53 | 39.7 | verified (value seen earlier) | Old names ("S-ctrl B / C").<br>Shows the 39.7 mm point from a stopped run and "5 of 8 not posed", both of which `rerun_plan.md` removes.<br>Probably 1 s values.<br>Orange is used for ORB-SLAM3 full SLAM, but the new colour roles reserve ora |
| 60 | 2026-11-23T09:53 | 3.6 | verified (value seen earlier) | Old names ("Block's own map", "Outdated map (block B)").<br>3.6 and 34.9 mm need checking at 2 s.<br>2321 and 122 inliers and "20 % pass" match the text.<br>Colours already fit the new roles (grey, blue, red). |
| 60 | 2026-11-23T09:53 | 34.9 | verified (value seen earlier) | Old names ("Block's own map", "Outdated map (block B)").<br>3.6 and 34.9 mm need checking at 2 s.<br>2321 and 122 inliers and "20 % pass" match the text.<br>Colours already fit the new roles (grey, blue, red). |
| 60 | 2026-11-23T09:53 | 2.28 | verified with its set/sweep | Labels A–E instead of P-ref … P-empty.<br>Values are at 1 s (for example A 2.28, generic C 6.35, generic E 13.03); |
| 60 | 2026-11-23T09:53 | 6.35 | verified with its set/sweep | Labels A–E instead of P-ref … P-empty.<br>Values are at 1 s (for example A 2.28, generic C 6.35, generic E 13.03); |
| 60 | 2026-11-23T09:53 | 13.03 | verified with its set/sweep | Labels A–E instead of P-ref … P-empty.<br>Values are at 1 s (for example A 2.28, generic C 6.35, generic E 13.03); |
| 60 | 2026-11-23T09:53 | 2.26 | verified (value seen earlier) | at 2 s they are 2.26, 6.32, 13.08.<br>Go region shaded from 80 % (see above). |
| 60 | 2026-11-23T09:53 | 6.32 | verified (value seen earlier) | at 2 s they are 2.26, 6.32, 13.08.<br>Go region shaded from 80 % (see above). |
| 60 | 2026-11-23T09:53 | 13.08 | verified (value seen earlier) | at 2 s they are 2.26, 6.32, 13.08.<br>Go region shaded from 80 % (see above). |
| 60 | 2026-11-23T09:53 | 5.9 | verified (value seen earlier) | 5.9, and the sweep-selection rule)? |
| 61 | 2026-11-23T09:55 | 5.9 | verified (value seen earlier) | 5.9 lists new trainings although the plan says only writing is left; |
| 63 | 2026-11-23T09:58 | 5.9 | verified (value seen earlier) | 5.9 plans but which doesn't exist yet). |
| 63 | 2026-11-23T09:58 | 0.67 | see note - augmentation setting (scale 0.67-1.5), not a result | 1 training + track (scale 0.67–1.5, rotation ±15°, as in `aug-2XX`) / |
| 63 | 2026-11-23T09:58 | 1.5 | verified with its set/sweep | 1 training + track (scale 0.67–1.5, rotation ±15°, as in `aug-2XX`) / |
| 63 | 2026-11-23T09:58 | 0.67 | see note - augmentation setting (scale 0.67-1.5), not a result | "aug": {"aug_scale": [0.67, 1.5], "aug_rot": 15.0}, |
| 63 | 2026-11-23T09:58 | 1.5 | verified (value seen earlier) | "aug": {"aug_scale": [0.67, 1.5], "aug_rot": 15.0}, |
| 63 | 2026-11-23T09:58 | 15.0 | verified (value seen earlier) | "aug": {"aug_scale": [0.67, 1.5], "aug_rot": 15.0}, |
| 63 | 2026-11-23T09:58 | 0.25 | verified (value seen earlier) | f"--every 2 --gate 400 --windows 0.25 0.5 1.0 2.0 --lags 0.25 0 " |
| 63 | 2026-11-23T09:58 | 0.5 | verified (value seen earlier) | f"--every 2 --gate 400 --windows 0.25 0.5 1.0 2.0 --lags 0.25 0 " |
| 63 | 2026-11-23T09:58 | 1.0 | verified (value seen earlier) | f"--every 2 --gate 400 --windows 0.25 0.5 1.0 2.0 --lags 0.25 0 " |
| 63 | 2026-11-23T09:58 | 2.0 | verified (value seen earlier) | f"--every 2 --gate 400 --windows 0.25 0.5 1.0 2.0 --lags 0.25 0 " |
| 63 | 2026-11-23T09:58 | 0.25 | verified (value seen earlier) | f"--every 2 --gate 400 --windows 0.25 0.5 1.0 2.0 --lags 0.25 0 " |
| 63 | 2026-11-23T09:58 | 2.0 | verified with its set/sweep | f"--export-window 2.0 --out runs/track-abl-3XX-{name}") |
| 63 | 2026-11-23T09:58 | 3.9 | verified (value seen earlier) | The rest is mostly pose exports (3.9 GB). |
| 63 | 2026-11-23T09:58 | 0.5 | verified (value seen earlier) | ~0.5 GB / |
| 64 | 2026-11-23T10:06 | 0.0 | verified (value seen earlier) | I saw `--render-views 0.0` in it. |
| 68 | 2026-11-23T10:07 | 2.34 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 0.47 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 7.92 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 2.56 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 2.26 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 4.41 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 3.09 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 2.19 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 5.86 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 3.56 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 1.57 | verified with its set/sweep | **Results** - **Every table number is now at 2 s and checked.** F1-test is 2.34 ± 0.47, F2 is 7.92 ± 2.56 over the five sets, and the phantom sets are 2.26, 4.41, 3.09, 2.19 and 5.86 (mean 3.56 ± 1.57). |
| 68 | 2026-11-23T10:07 | 1.95 | verified (value seen earlier) | - **ORB-SLAM3** (all 63 test sweeps, 2 s): with each frame relocalised, it's lower than ours on 51 of 63 sweeps, by 1.95 mm on average [1.28, 2.61], p < 0.001. |
| 68 | 2026-11-23T10:07 | 1.28 | verified (value seen earlier) | - **ORB-SLAM3** (all 63 test sweeps, 2 s): with each frame relocalised, it's lower than ours on 51 of 63 sweeps, by 1.95 mm on average [1.28, 2.61], p < 0.001. |
| 68 | 2026-11-23T10:07 | 2.61 | verified (value seen earlier) | - **ORB-SLAM3** (all 63 test sweeps, 2 s): with each frame relocalised, it's lower than ours on 51 of 63 sweeps, by 1.95 mm on average [1.28, 2.61], p < 0.001. |
| 68 | 2026-11-23T10:07 | 0.001 | verified (value seen earlier) | - **ORB-SLAM3** (all 63 test sweeps, 2 s): with each frame relocalised, it's lower than ours on 51 of 63 sweeps, by 1.95 mm on average [1.28, 2.61], p < 0.001. |
| 68 | 2026-11-23T10:07 | 1.8 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 4.5 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 2.7 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 6.0 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 2.8 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 6.6 | verified (value seen earlier) | - **Near/far anchor errors with Kabsch:** 1.8–4.5 mm for frames near the room scan and 2.7–6.0 mm for the rest (same session), or 2.8 / 6.6 mm pooled. |
| 68 | 2026-11-23T10:07 | 4.1 | verified (value seen earlier) | M4 in `missing_numbers_report.md` still shows the old PnP values (4.1 / 13.4), so don't cite it. |
| 68 | 2026-11-23T10:07 | 13.4 | verified (value seen earlier) | M4 in `missing_numbers_report.md` still shows the old PnP values (4.1 / 13.4), so don't cite it. |
| 79 | 2026-11-23T10:55 | 3.58 | verified with its set/sweep | Phantom 3.58 / 5XX A 2.28, 1 s window / |
| 79 | 2026-11-23T10:55 | 2.28 | verified with its set/sweep | Phantom 3.58 / 5XX A 2.28, 1 s window / |
| 79 | 2026-11-23T10:55 | 3.56 | verified (value seen earlier) | 3.56; |
| 79 | 2026-11-23T10:55 | 2.26 | verified with its set/sweep | P-ref 2.26 (2 s) / |
| 79 | 2026-11-23T10:55 | 1.95 | verified (value seen earlier) | 2 s: 51 / 63 relocalised (1.95 mm [1.28, 2.61]), 50 full SLAM, 49 localisation only / |
| 79 | 2026-11-23T10:55 | 1.28 | verified (value seen earlier) | 2 s: 51 / 63 relocalised (1.95 mm [1.28, 2.61]), 50 full SLAM, 49 localisation only / |
| 79 | 2026-11-23T10:55 | 2.61 | verified (value seen earlier) | 2 s: 51 / 63 relocalised (1.95 mm [1.28, 2.61]), 50 full SLAM, 49 localisation only / |
| 79 | 2026-11-23T10:55 | 1.72 | verified (value seen earlier) | ORB-SLAM3 relocalised 1.72 / 4.45 / 2.33 mm / |
| 79 | 2026-11-23T10:55 | 4.45 | verified (value seen earlier) | ORB-SLAM3 relocalised 1.72 / 4.45 / 2.33 mm / |
| 79 | 2026-11-23T10:55 | 2.33 | verified (value seen earlier) | ORB-SLAM3 relocalised 1.72 / 4.45 / 2.33 mm / |
| 79 | 2026-11-23T10:55 | 1.74 | verified (value seen earlier) | 1.74 / 4.45 / 2.33 at 2 s / |
| 79 | 2026-11-23T10:55 | 4.45 | verified (value seen earlier) | 1.74 / 4.45 / 2.33 at 2 s / |
| 79 | 2026-11-23T10:55 | 2.33 | verified (value seen earlier) | 1.74 / 4.45 / 2.33 at 2 s / |
| 79 | 2026-11-23T10:55 | 0.4 | verified (value seen earlier) | Occlusion: our error rises 0.4–0.9 mm, worst sweep 8.5 mm; |
| 79 | 2026-11-23T10:55 | 0.9 | verified (value seen earlier) | Occlusion: our error rises 0.4–0.9 mm, worst sweep 8.5 mm; |
| 79 | 2026-11-23T10:55 | 8.5 | verified (value seen earlier) | Occlusion: our error rises 0.4–0.9 mm, worst sweep 8.5 mm; |
| 79 | 2026-11-23T10:55 | 6.72 | verified (value seen earlier) | ORB-SLAM3 "6.72 / 7.35 (one sweep 39.7)" at 60 % / |
| 79 | 2026-11-23T10:55 | 7.35 | verified (value seen earlier) | ORB-SLAM3 "6.72 / 7.35 (one sweep 39.7)" at 60 % / |
| 79 | 2026-11-23T10:55 | 39.7 | verified (value seen earlier) | ORB-SLAM3 "6.72 / 7.35 (one sweep 39.7)" at 60 % / |
| 79 | 2026-11-23T10:55 | 0.4 | verified (value seen earlier) | 0.4–0.8 mm, worst 8.4 mm. |
| 79 | 2026-11-23T10:55 | 0.8 | verified (value seen earlier) | 0.4–0.8 mm, worst 8.4 mm. |
| 79 | 2026-11-23T10:55 | 8.4 | verified (value seen earlier) | 0.4–0.8 mm, worst 8.4 mm. |
| 79 | 2026-11-23T10:55 | 39.7 | verified (value seen earlier) | The 39.7 mm sweep came from a stopped run; |
| 79 | 2026-11-23T10:55 | 1.83 | verified (value seen earlier) | the complete relocalised run gives 1.83, worst 2.9 / |
| 79 | 2026-11-23T10:55 | 2.9 | verified (value seen earlier) | the complete relocalised run gives 1.83, worst 2.9 / |
| 79 | 2026-11-23T10:55 | 5.28 | verified with its set/sweep | "5XX B, 60 % occluded: ours 5.28 / 3.88" / |
| 79 | 2026-11-23T10:55 | 3.88 | verified with its set/sweep | "5XX B, 60 % occluded: ours 5.28 / 3.88" / |
| 79 | 2026-11-23T10:55 | 5.25 | verified (value seen earlier) | 5.25 / 3.88 / |
| 79 | 2026-11-23T10:55 | 3.88 | verified (value seen earlier) | 5.25 / 3.88 / |
| 79 | 2026-11-23T10:55 | 20.0 | verified (value seen earlier) | Outdated-scan row: ORB-SLAM3 "20.0 / 15.0 on 3 of 8 sweeps" / |
| 79 | 2026-11-23T10:55 | 15.0 | verified (value seen earlier) | Outdated-scan row: ORB-SLAM3 "20.0 / 15.0 on 3 of 8 sweeps" / |
| 79 | 2026-11-23T10:55 | 15.8 | verified with its set/sweep | Ablations: anchor values from F1-val (15.8 → 5.1, 3.4) / |
| 79 | 2026-11-23T10:55 | 5.1 | verified with its set/sweep | Ablations: anchor values from F1-val (15.8 → 5.1, 3.4) / |
| 79 | 2026-11-23T10:55 | 3.4 | verified with its set/sweep | Ablations: anchor values from F1-val (15.8 → 5.1, 3.4) / |
| 81 | 2026-11-23T10:56 | 2.34 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 81 | 2026-11-23T10:56 | 0.47 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 81 | 2026-11-23T10:56 | 1.72 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 82 |  | 2.34 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 82 |  | 0.47 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 82 |  | 1.72 | verified (value seen earlier) | Check the first row against the paper: the full system should give **2.34 ± 0.47** and a shape of about **1.72**. |
| 89 | 2026-11-23T15:49 | 2.34 | verified (value seen earlier) | - The full-system row comes out at 2.34 ± 0.47 / 1.72, so the comparison is consistent. |
| 89 | 2026-11-23T15:49 | 0.47 | verified (value seen earlier) | - The full-system row comes out at 2.34 ± 0.47 / 1.72, so the comparison is consistent. |
| 89 | 2026-11-23T15:49 | 1.72 | verified (value seen earlier) | - The full-system row comes out at 2.34 ± 0.47 / 1.72, so the comparison is consistent. |
| 89 | 2026-11-23T15:49 | 2.34 | verified (value seen earlier) | 2.34 ± 0.47 / |
| 89 | 2026-11-23T15:49 | 0.47 | verified (value seen earlier) | 2.34 ± 0.47 / |
| 89 | 2026-11-23T15:49 | 1.72 | verified (value seen earlier) | 1.72 ± 0.35 / |
| 89 | 2026-11-23T15:49 | 0.35 | verified (value seen earlier) | 1.72 ± 0.35 / |
| 89 | 2026-11-23T15:49 | 2.52 | verified (value seen earlier) | 2.52 ± 0.59 / |
| 89 | 2026-11-23T15:49 | 0.59 | verified (value seen earlier) | 2.52 ± 0.59 / |
| 89 | 2026-11-23T15:49 | 1.83 | verified (value seen earlier) | 1.83 ± 0.34 / |
| 89 | 2026-11-23T15:49 | 0.34 | verified (value seen earlier) | 1.83 ± 0.34 / |
| 89 | 2026-11-23T15:49 | 0.18 | verified (value seen earlier) | +0.18 [+0.02, +0.33] / |
| 89 | 2026-11-23T15:49 | 0.02 | verified (value seen earlier) | +0.18 [+0.02, +0.33] / |
| 89 | 2026-11-23T15:49 | 0.33 | verified (value seen earlier) | +0.18 [+0.02, +0.33] / |
| 89 | 2026-11-23T15:49 | 2.45 | verified (value seen earlier) | 2.45 ± 0.57 / |
| 89 | 2026-11-23T15:49 | 0.57 | verified (value seen earlier) | 2.45 ± 0.57 / |
| 89 | 2026-11-23T15:49 | 1.81 | verified (value seen earlier) | 1.81 ± 0.33 / |
| 89 | 2026-11-23T15:49 | 0.33 | verified (value seen earlier) | 1.81 ± 0.33 / |
| 89 | 2026-11-23T15:49 | 0.11 | verified (value seen earlier) | +0.11 [−0.01, +0.23] / |
| 89 | 2026-11-23T15:49 | -0.01 | verified (value seen earlier) | +0.11 [−0.01, +0.23] / |
| 89 | 2026-11-23T15:49 | 0.23 | verified (value seen earlier) | +0.11 [−0.01, +0.23] / |
| 89 | 2026-11-23T15:49 | 2.36 | verified (value seen earlier) | 2.36 ± 0.59 / |
| 89 | 2026-11-23T15:49 | 0.59 | verified (value seen earlier) | 2.36 ± 0.59 / |
| 89 | 2026-11-23T15:49 | 1.72 | verified (value seen earlier) | 1.72 ± 0.38 / |
| 89 | 2026-11-23T15:49 | 0.38 | verified (value seen earlier) | 1.72 ± 0.38 / |
| 89 | 2026-11-23T15:49 | 0.02 | verified (value seen earlier) | +0.02 [−0.13, +0.17] / |
| 89 | 2026-11-23T15:49 | -0.13 | verified (value seen earlier) | +0.02 [−0.13, +0.17] / |
| 89 | 2026-11-23T15:49 | 0.17 | verified (value seen earlier) | +0.02 [−0.13, +0.17] / |
| 89 | 2026-11-23T15:49 | 3.25 | verified (value seen earlier) | 3.25 ± 0.55 / |
| 89 | 2026-11-23T15:49 | 0.55 | verified (value seen earlier) | 3.25 ± 0.55 / |
| 89 | 2026-11-23T15:49 | 2.10 | verified (value seen earlier) | 2.10 ± 0.69 / |
| 89 | 2026-11-23T15:49 | 0.69 | verified (value seen earlier) | 2.10 ± 0.69 / |
| 89 | 2026-11-23T15:49 | 0.91 | verified (value seen earlier) | +0.91 [+0.46, +1.40], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 0.46 | verified (value seen earlier) | +0.91 [+0.46, +1.40], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 1.40 | verified (value seen earlier) | +0.91 [+0.46, +1.40], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 2.53 | verified (value seen earlier) | 2.53 ± 0.51 / |
| 89 | 2026-11-23T15:49 | 0.51 | verified (value seen earlier) | 2.53 ± 0.51 / |
| 89 | 2026-11-23T15:49 | 1.72 | verified (value seen earlier) | 1.72 ± 0.40 / |
| 89 | 2026-11-23T15:49 | 0.40 | verified (value seen earlier) | 1.72 ± 0.40 / |
| 89 | 2026-11-23T15:49 | 0.19 | verified (value seen earlier) | +0.19 [+0.11, +0.27], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 0.11 | verified (value seen earlier) | +0.19 [+0.11, +0.27], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 0.27 | verified (value seen earlier) | +0.19 [+0.11, +0.27], worse on 5 / 5 sweeps / |
| 89 | 2026-11-23T15:49 | 0.0625 | verified (value seen earlier) | - **Significance:** with 5 sweeps the smallest possible Wilcoxon p is 0.0625. |
| 90 | 2026-11-23T15:50 | 0.67 | see note - augmentation setting (scale 0.67-1.5), not a result | **Why the augmentation result is real:** - **It was on.** The `aug` run's config has `aug_scale [0.67, 1.5]` and `aug_rot 15`. |
| 90 | 2026-11-23T15:50 | 1.5 | verified (value seen earlier) | **Why the augmentation result is real:** - **It was on.** The `aug` run's config has `aug_scale [0.67, 1.5]` and `aug_rot 15`. |
| 90 | 2026-11-23T15:50 | 3.4 | verified with its set/sweep | - **It matches the earlier study.** [summary.md:146](summary.md#L146) and [summary.md:403](summary.md#L403) record the same augmentation on F1-val going from 3.4 to 6.5 mm. |
| 90 | 2026-11-23T15:50 | 6.5 | verified with its set/sweep | - **It matches the earlier study.** [summary.md:146](summary.md#L146) and [summary.md:403](summary.md#L403) record the same augmentation on F1-val going from 3.4 to 6.5 mm. |
| 90 | 2026-11-23T15:50 | 0.9 | verified with its set/sweep | The new run confirms it on F1-test, at a smaller cost (+0.9 mm). |
| 90 | 2026-11-23T15:50 | 7.9 | verified (value seen earlier) | Its fit on the training frames is also worse: 7.9 vs 6.1 mm median coordinate error. |
| 90 | 2026-11-23T15:50 | 6.1 | verified (value seen earlier) | Its fit on the training frames is also worse: 7.9 vs 6.1 mm median coordinate error. |
| 91 | 2026-11-23T15:51 | 5.9 | verified (value seen earlier) | I'll start with the ablation table and section 5.9 of the plan. |
| 92 |  | 5.9 | verified (value seen earlier) | I'll start with the ablation table and section 5.9 of the plan. |
| 99 | 2026-11-23T15:54 | 0.00 | verified (value seen earlier) | It checks that first: at 2 s it reproduces the exported shape exactly (0.00 mm difference). |
| 99 | 2026-11-23T15:54 | 2.34 | verified (value seen earlier) | The full system comes out at 2.34 ± 0.47 / 1.72 ± 0.35 as expected. |
| 99 | 2026-11-23T15:54 | 0.47 | verified (value seen earlier) | The full system comes out at 2.34 ± 0.47 / 1.72 ± 0.35 as expected. |
| 99 | 2026-11-23T15:54 | 1.72 | verified (value seen earlier) | The full system comes out at 2.34 ± 0.47 / 1.72 ± 0.35 as expected. |
| 99 | 2026-11-23T15:54 | 0.35 | verified (value seen earlier) | The full system comes out at 2.34 ± 0.47 / 1.72 ± 0.35 as expected. |
| 99 | 2026-11-23T15:54 | 2.34 | verified (value seen earlier) | 2.34 ± 0.47 / |
| 99 | 2026-11-23T15:54 | 0.47 | verified (value seen earlier) | 2.34 ± 0.47 / |
| 99 | 2026-11-23T15:54 | 1.74 | verified (value seen earlier) | 1.74 / |
| 99 | 2026-11-23T15:54 | 2.42 | verified (value seen earlier) | 2.42 ± 0.41 / |
| 99 | 2026-11-23T15:54 | 0.41 | verified (value seen earlier) | 2.42 ± 0.41 / |
| 99 | 2026-11-23T15:54 | 1.89 | verified (value seen earlier) | 1.89 / |
| 99 | 2026-11-23T15:54 | 2.50 | verified (value seen earlier) | 2.50 ± 0.43 / |
| 99 | 2026-11-23T15:54 | 0.43 | verified (value seen earlier) | 2.50 ± 0.43 / |
| 99 | 2026-11-23T15:54 | 1.91 | verified (value seen earlier) | 1.91 / |
| 99 | 2026-11-23T15:54 | 2.94 | verified (value seen earlier) | 2.94 ± 0.67 / |
| 99 | 2026-11-23T15:54 | 0.67 | see note - augmentation setting (scale 0.67-1.5), not a result | 2.94 ± 0.67 / |
| 99 | 2026-11-23T15:54 | 2.18 | verified (value seen earlier) | 2.18 / |
| 99 | 2026-11-23T15:54 | 7.87 | verified with its set/sweep | **Tcorr refitted, F2-large:** the table's 7.87 is an old 1 s value. |
| 99 | 2026-11-23T15:54 | 7.84 | verified (value seen earlier) | At 2 s it is **7.84**. |
| 99 | 2026-11-23T15:54 | 9.58 | verified with its set/sweep | F2-subj2 (9.58) is the same at both windows. |
| 110 | 2026-12-02T11:42 | 2.03 | verified (value seen earlier) | - **Smoothing mixes two maps.** The l.465 sentence says smoothing reduced the error from 2.03 to 1.85, which is the oracle map. |
| 110 | 2026-12-02T11:42 | 1.85 | verified (value seen earlier) | - **Smoothing mixes two maps.** The l.465 sentence says smoothing reduced the error from 2.03 to 1.85, which is the oracle map. |
| 110 | 2026-12-02T11:42 | 2.50 | verified (value seen earlier) | Table S1 says 2.50 → 2.34 with the self-made map. |
| 110 | 2026-12-02T11:42 | 2.34 | verified (value seen earlier) | Table S1 says 2.50 → 2.34 with the self-made map. |
| 110 | 2026-12-02T11:42 | 5.1 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 3.4 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 15.8 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 5.1 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 8.5 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 2.6 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 12.2 | verified (value seen earlier) | - **Mixed origins.** The l.465 anchor values (5.1 → 3.4, 15.8 → 5.1) and Table V (8.5, 2.6, 12.2) are older numbers from `summary.md`, from different eras and with different smoothing. |
| 110 | 2026-12-02T11:42 | 1.3 | verified (value seen earlier) | about 1.3 h / |
| 110 | 2026-12-02T11:42 | 1.8 | verified with its set/sweep | Tcorr per F1-test scan (1.8 mm, 0.05°, 2.9 mm) / |
| 110 | 2026-12-02T11:42 | 0.05 | verified with its set/sweep | Tcorr per F1-test scan (1.8 mm, 0.05°, 2.9 mm) / |
| 110 | 2026-12-02T11:42 | 2.9 | verified with its set/sweep | Tcorr per F1-test scan (1.8 mm, 0.05°, 2.9 mm) / |
| 110 | 2026-12-02T11:42 | 1.85 | verified (value seen earlier) | 1.85 equals the full value, so check / |
| 110 | 2026-12-02T11:42 | 2.3 | verified (value seen earlier) | about 2.3 h / |
| 110 | 2026-12-02T11:42 | 1.2 | verified (value seen earlier) | about 1.2 h / |
| 110 | 2026-12-02T11:42 | 1.5 | verified (value seen earlier) | Rerunning the proposed system in full comes to about 37 trainings, 16 maps and 45 tracks, roughly **1.5 GPU days**. |
| 122 | 2026-12-02T12:32 | 2.5 | verified with its set/sweep | **What to run, in order:** ```bash python tools/paper/paper_runs.py --check                 # no GPU, a few minutes python tools/paper/paper_runs.py --run oracle-phantom    # 3 trainings + 4 tracks, about 2.5 h, foreground python tools/pape |
| 122 | 2026-12-02T12:32 | 13.07 | verified with its set/sweep | **P-empty generic:** should be 13.07, not 13.08. |
| 122 | 2026-12-02T12:32 | 13.08 | verified with its set/sweep | **P-empty generic:** should be 13.07, not 13.08. |
| 122 | 2026-12-02T12:32 | 58.7 | verified (value seen earlier) | **"58.7 mm with 21 % posed":** only 2 of 8 sweeps got any pose, and only 5 % of frames passed the gate. |
| 123 |  | 2.5 | verified with its set/sweep | **What to run, in order:** ```bash python tools/paper/paper_runs.py --check                 # no GPU, a few minutes python tools/paper/paper_runs.py --run oracle-phantom    # 3 trainings + 4 tracks, about 2.5 h, foreground python tools/pape |
| 123 |  | 13.07 | verified with its set/sweep | **P-empty generic:** should be 13.07, not 13.08. |
| 123 |  | 13.08 | verified with its set/sweep | **P-empty generic:** should be 13.07, not 13.08. |
| 123 |  | 58.7 | verified (value seen earlier) | **"58.7 mm with 21 % posed":** only 2 of 8 sweeps got any pose, and only 5 % of frames passed the gate. |
| 130 | 2026-12-02T14:35 | 0.3 | verified with its set/sweep | **The result breaks a claim in the paper.** "Self-mapping cost 0.3–0.5 mm over the oracle map" only holds for P-ref and F1-test, which were the only sets that had an oracle before. |
| 130 | 2026-12-02T14:35 | 0.5 | verified with its set/sweep | **The result breaks a claim in the paper.** "Self-mapping cost 0.3–0.5 mm over the oracle map" only holds for P-ref and F1-test, which were the only sets that had an oracle before. |
| 130 | 2026-12-02T14:35 | 1.81 | verified (value seen earlier) | 1.81 / |
| 130 | 2026-12-02T14:35 | 2.26 | verified (value seen earlier) | 2.26 / |
| 130 | 2026-12-02T14:35 | 0.45 | verified (value seen earlier) | +0.45 [+0.17, +0.72] / |
| 130 | 2026-12-02T14:35 | 0.17 | verified (value seen earlier) | +0.45 [+0.17, +0.72] / |
| 130 | 2026-12-02T14:35 | 0.72 | verified (value seen earlier) | +0.45 [+0.17, +0.72] / |
| 130 | 2026-12-02T14:35 | 2.83 | verified (value seen earlier) | 2.83 / |
| 130 | 2026-12-02T14:35 | 4.41 | verified (value seen earlier) | 4.41 / |
| 130 | 2026-12-02T14:35 | 1.59 | verified (value seen earlier) | +1.59 [+1.26, +2.05] / |
| 130 | 2026-12-02T14:35 | 1.26 | verified (value seen earlier) | +1.59 [+1.26, +2.05] / |
| 130 | 2026-12-02T14:35 | 2.05 | verified (value seen earlier) | +1.59 [+1.26, +2.05] / |
| 130 | 2026-12-02T14:35 | 0.0078 | verified (value seen earlier) | 8 / 8 (p = 0.0078) / |
| 130 | 2026-12-02T14:35 | 1.60 | verified (value seen earlier) | 1.60 / |
| 130 | 2026-12-02T14:35 | 3.09 | verified (value seen earlier) | 3.09 / |
| 130 | 2026-12-02T14:35 | 1.49 | verified (value seen earlier) | +1.49 [+0.95, +2.17] / |
| 130 | 2026-12-02T14:35 | 0.95 | verified (value seen earlier) | +1.49 [+0.95, +2.17] / |
| 130 | 2026-12-02T14:35 | 2.17 | verified (value seen earlier) | +1.49 [+0.95, +2.17] / |
| 130 | 2026-12-02T14:35 | 0.0078 | verified (value seen earlier) | 8 / 8 (p = 0.0078) / |
| 130 | 2026-12-02T14:35 | 2.59 | verified (value seen earlier) | 2.59 / |
| 130 | 2026-12-02T14:35 | 2.19 | verified (value seen earlier) | 2.19 / |
| 130 | 2026-12-02T14:35 | -0.40 | verified (value seen earlier) | −0.40 [−0.60, −0.20] / |
| 130 | 2026-12-02T14:35 | -0.60 | verified (value seen earlier) | −0.40 [−0.60, −0.20] / |
| 130 | 2026-12-02T14:35 | -0.20 | verified (value seen earlier) | −0.40 [−0.60, −0.20] / |
| 130 | 2026-12-02T14:35 | 3.43 | verified (value seen earlier) | 3.43 / |
| 130 | 2026-12-02T14:35 | 5.86 | verified (value seen earlier) | 5.86 / |
| 130 | 2026-12-02T14:35 | 2.43 | verified (value seen earlier) | +2.43 [+2.13, +2.92] / |
| 130 | 2026-12-02T14:35 | 2.13 | verified (value seen earlier) | +2.43 [+2.13, +2.92] / |
| 130 | 2026-12-02T14:35 | 2.92 | verified (value seen earlier) | +2.43 [+2.13, +2.92] / |
| 130 | 2026-12-02T14:35 | 2.45 | verified (value seen earlier) | **2.45 ± 0.75** / |
| 130 | 2026-12-02T14:35 | 0.75 | verified (value seen earlier) | **2.45 ± 0.75** / |
| 130 | 2026-12-02T14:35 | 3.56 | verified (value seen earlier) | **3.56 ± 1.57** / |
| 130 | 2026-12-02T14:35 | 1.57 | verified (value seen earlier) | **3.56 ± 1.57** / |
| 130 | 2026-12-02T14:35 | 1.11 | verified (value seen earlier) | **+1.11** / |
| 130 | 2026-12-02T14:35 | 1.85 | verified (value seen earlier) | 1.85 / |
| 130 | 2026-12-02T14:35 | 2.34 | verified (value seen earlier) | 2.34 / |
| 130 | 2026-12-02T14:35 | 0.48 | verified (value seen earlier) | +0.48 [+0.19, +0.91] / |
| 130 | 2026-12-02T14:35 | 0.19 | verified (value seen earlier) | +0.48 [+0.19, +0.91] / |
| 130 | 2026-12-02T14:35 | 0.91 | verified (value seen earlier) | +0.48 [+0.19, +0.91] / |
| 130 | 2026-12-02T14:35 | 1.5 | verified with its set/sweep | It still fails there, because P-rearr2 costs 1.5 mm. |
| 130 | 2026-12-02T14:35 | 0.2 | verified (value seen earlier) | The shape error is only 0.2–0.4 mm worse per set (phantom mean 2.24 vs 1.98 mm). |
| 130 | 2026-12-02T14:35 | 0.4 | verified (value seen earlier) | The shape error is only 0.2–0.4 mm worse per set (phantom mean 2.24 vs 1.98 mm). |
| 130 | 2026-12-02T14:35 | 2.24 | verified (value seen earlier) | The shape error is only 0.2–0.4 mm worse per set (phantom mean 2.24 vs 1.98 mm). |
| 130 | 2026-12-02T14:35 | 1.98 | verified (value seen earlier) | The shape error is only 0.2–0.4 mm worse per set (phantom mean 2.24 vs 1.98 mm). |
| 135 | 2026-12-02T14:42 | 5.1 | verified with its set/sweep | **What it covers:** - **5.1 Oracle-map results:** the table for all five phantom sets and F1-test, with what it means. |
| 135 | 2026-12-02T14:42 | 1.1 | verified (value seen earlier) | Self-mapping adds about 1.1 mm on the phantom, not 0.3–0.5 mm. |
| 135 | 2026-12-02T14:42 | 0.3 | verified (value seen earlier) | Self-mapping adds about 1.1 mm on the phantom, not 0.3–0.5 mm. |
| 135 | 2026-12-02T14:42 | 0.5 | verified (value seen earlier) | Self-mapping adds about 1.1 mm on the phantom, not 0.3–0.5 mm. |
| 135 | 2026-12-02T14:42 | 0.2 | verified (value seen earlier) | the shape error only rises by 0.2–0.4 mm. |
| 135 | 2026-12-02T14:42 | 0.4 | verified (value seen earlier) | the shape error only rises by 0.2–0.4 mm. |
| 135 | 2026-12-02T14:42 | 5.2 | verified (value seen earlier) | - **5.2 to 5.10, `main.tex`:** |
| 135 | 2026-12-02T14:42 | 5.10 | see note - section number in a list, not a result | - **5.2 to 5.10, `main.tex`:** |
| 135 | 2026-12-02T14:42 | 0.3 | verified (value seen earlier) | - **Abstract:** a new version of the sentence with the 0.3–0.5 mm claim. |
| 135 | 2026-12-02T14:42 | 0.5 | verified (value seen earlier) | - **Abstract:** a new version of the sentence with the 0.3–0.5 mm claim. |
| 135 | 2026-12-02T14:42 | 2.94 | verified (value seen earlier) | - **Results A:** rewrite the oracle sentences, delete the seed paragraph, and compare the strict protocol on the same 3 sweeps (2.94 vs 2.07). |
| 135 | 2026-12-02T14:42 | 2.07 | verified (value seen earlier) | - **Results A:** rewrite the oracle sentences, delete the seed paragraph, and compare the strict protocol on the same 3 sweeps (2.94 vs 2.07). |
| 135 | 2026-12-02T14:42 | 1.60 | verified (value seen earlier) | - **Results B:** the smoothing sentence now uses the self-made values (jitter 1.60 → 0.90, error 2.50 → 2.34). |
| 135 | 2026-12-02T14:42 | 0.90 | verified (value seen earlier) | - **Results B:** the smoothing sentence now uses the self-made values (jitter 1.60 → 0.90, error 2.50 → 2.34). |
| 135 | 2026-12-02T14:42 | 2.50 | verified (value seen earlier) | - **Results B:** the smoothing sentence now uses the self-made values (jitter 1.60 → 0.90, error 2.50 → 2.34). |
| 135 | 2026-12-02T14:42 | 2.34 | verified (value seen earlier) | - **Results B:** the smoothing sentence now uses the self-made values (jitter 1.60 → 0.90, error 2.50 → 2.34). |
| 135 | 2026-12-02T14:42 | 13.08 | verified (value seen earlier) | - **Results C:** 13.08 → 13.07, and "first 60 s" becomes "full scans (about 60 s)". |
| 135 | 2026-12-02T14:42 | 13.07 | verified (value seen earlier) | - **Results C:** 13.08 → 13.07, and "first 60 s" becomes "full scans (about 60 s)". |
| 135 | 2026-12-02T14:42 | 2.0 | verified (value seen earlier) | The file also flags a possible mismatch with Table I's "2.0–3.0 min". |
| 135 | 2026-12-02T14:42 | 3.0 | verified (value seen earlier) | The file also flags a possible mismatch with Table I's "2.0–3.0 min". |
| 135 | 2026-12-02T14:42 | 58.7 | verified (value seen earlier) | - **Results D:** the 58.7 mm case is really "only 2 of 8 sweeps got a pose". |
| 135 | 2026-12-02T14:42 | 5.11 | verified (value seen earlier) | - **5.11 to 5.13, `supp.tex`:** |
| 135 | 2026-12-02T14:42 | 5.13 | see note - section number in a list, not a result | - **5.11 to 5.13, `supp.tex`:** |
| 136 | 2026-12-02T14:44 | 0.5 | verified with its set/sweep | It is about 0.5 mm only on P-ref and F1-test; |
| 136 | 2026-12-02T14:44 | 3.56 | verified (value seen earlier) | the phantom average is 3.56 vs 2.45 mm. |
| 136 | 2026-12-02T14:44 | 2.45 | verified (value seen earlier) | the phantom average is 3.56 vs 2.45 mm. |
| 136 | 2026-12-02T14:44 | 2.26 | verified (value seen earlier) | - **Claim C0:** the phantom values are corrected to 2.26 / 1.81, and the line about three seeds is replaced by "seeds not reported in the paper". |
| 136 | 2026-12-02T14:44 | 1.81 | verified (value seen earlier) | - **Claim C0:** the phantom values are corrected to 2.26 / 1.81, and the line about three seeds is replaced by "seeds not reported in the paper". |
| 136 | 2026-12-02T14:44 | 4.23 | verified (value seen earlier) | - **Claim C8:** the values are corrected (4.23; |
| 136 | 2026-12-02T14:44 | 13.6 | verified (value seen earlier) | 13.6–58.7), with a note that 58.7 mm comes from only 2 of 8 sweeps and that "posed" should mean frames passing the gate. |
| 136 | 2026-12-02T14:44 | 58.7 | verified (value seen earlier) | 13.6–58.7), with a note that 58.7 mm comes from only 2 of 8 sweeps and that "posed" should mean frames passing the gate. |
| 136 | 2026-12-02T14:44 | 58.7 | verified (value seen earlier) | 13.6–58.7), with a note that 58.7 mm comes from only 2 of 8 sweeps and that "posed" should mean frames passing the gate. |
| 136 | 2026-12-02T14:44 | 0.4 | verified with its set/sweep | - **"Costs 0.4 mm" claims:** the two places that said removing the tracker costs only 0.4 mm on the phantom now say that is true for P-ref only. |
| 136 | 2026-12-02T14:44 | 0.4 | verified with its set/sweep | - **"Costs 0.4 mm" claims:** the two places that said removing the tracker costs only 0.4 mm on the phantom now say that is true for P-ref only. |
| 136 | 2026-12-02T14:44 | 4.9 | verified (value seen earlier) | - **New paragraph at the end of section 4.9:** the oracle-vs-self-made table for all five phantom sets. |
| 147 | 2026-12-03T10:40 | 2.653 | verified with its set/sweep | - camera error = `pos_mm_median` (P-ref 2.653 → 2.65); |
| 147 | 2026-12-03T10:40 | 2.65 | verified with its set/sweep | - camera error = `pos_mm_median` (P-ref 2.653 → 2.65); |
| 147 | 2026-12-03T10:40 | 21.4 | verified (value seen earlier) | **C6 is mislabelled:** 21.4 mm is the reproduced value and 22.8 mm the published one; |
| 147 | 2026-12-03T10:40 | 22.8 | verified (value seen earlier) | **C6 is mislabelled:** 21.4 mm is the reproduced value and 22.8 mm the published one; |
| 147 | 2026-12-03T10:40 | 22.8 | verified (value seen earlier) | Also, 22.8 is Li et al.'s own number, so no second decimal exists. |
| 147 | 2026-12-03T10:40 | 21.4 | verified (value seen earlier) | 21.4 can be recomputed from `runs/li-repro-M2`. |
| 147 | 2026-12-03T10:40 | 2.0 | verified with its set/sweep | - "P-ref, scanned after the sweeps, map error 2.0 mm" (main l. |
| 147 | 2026-12-03T10:40 | 3.6 | verified (value seen earlier) | - the F2 mean 3.6 (Table IV and S2, supp l. |
| 147 | 2026-12-03T10:40 | 2.2 | verified (value seen earlier) | **Ranges built from values that already have two decimals:** "2.2–3.1 mm (shape 1.7–1.9)" in the abstract (l. |
| 147 | 2026-12-03T10:40 | 3.1 | verified (value seen earlier) | **Ranges built from values that already have two decimals:** "2.2–3.1 mm (shape 1.7–1.9)" in the abstract (l. |
| 147 | 2026-12-03T10:40 | 1.7 | verified (value seen earlier) | **Ranges built from values that already have two decimals:** "2.2–3.1 mm (shape 1.7–1.9)" in the abstract (l. |
| 147 | 2026-12-03T10:40 | 1.9 | verified (value seen earlier) | **Ranges built from values that already have two decimals:** "2.2–3.1 mm (shape 1.7–1.9)" in the abstract (l. |
| 147 | 2026-12-03T10:40 | 2.19 | verified (value seen earlier) | 446 become 2.19–3.09 and 1.70–1.90. |
| 147 | 2026-12-03T10:40 | 3.09 | verified (value seen earlier) | 446 become 2.19–3.09 and 1.70–1.90. |
| 147 | 2026-12-03T10:40 | 1.70 | verified (value seen earlier) | 446 become 2.19–3.09 and 1.70–1.90. |
| 147 | 2026-12-03T10:40 | 1.90 | verified (value seen earlier) | 446 become 2.19–3.09 and 1.70–1.90. |
| 147 | 2026-12-03T10:40 | 5.6 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 2.0 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 5.9 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 3.7 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 8.6 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 3.3 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 5.3 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 5.0 | verified (value seen earlier) | 131, map extension: 5.6 → 2.0, 5.9 → 3.7, 8.6 → 3.3, 5.3 → 5.0; |
| 147 | 2026-12-03T10:40 | 37.0 | verified with its set/sweep | 161: 37.0 (F1-val odometry) and 9.8; |
| 147 | 2026-12-03T10:40 | 9.8 | verified with its set/sweep | 161: 37.0 (F1-val odometry) and 9.8; |
| 147 | 2026-12-03T10:40 | 81.5 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 4.65 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 28.2 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 24.0 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 5.0 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 10.9 | verified (value seen earlier) | 241, ORB-SLAM3 repeats: 81.5 / 4.65 / 28.2 and 24.0 / 5.0 / 10.9. |
| 147 | 2026-12-03T10:40 | 3.5 | verified (value seen earlier) | 322, "3.5 mm error at the board corners" (calibration): either add it or list it as excluded. |
| 147 | 2026-12-03T10:40 | 58.7 | verified with its set/sweep | - D: the 58.7 mm (P-ref's map on P-rearr2) is missing; |
| 147 | 2026-12-03T10:40 | 58.72 | verified (value seen earlier) | the source gives 58.72. |
| 147 | 2026-12-03T10:40 | 13.08 | verified (value seen earlier) | **Comparison method:** "round to one decimal and compare" breaks on ranges (B1, B2, A15) and on values the paper is meant to change (13.08 → 13.07). |
| 147 | 2026-12-03T10:40 | 13.07 | verified (value seen earlier) | **Comparison method:** "round to one decimal and compare" breaks on ranges (B1, B2, A15) and on values the paper is meant to change (13.08 → 13.07). |
| 147 | 2026-12-03T10:40 | 46.4 | verified (value seen earlier) | - D2's 90th percentile 46.4: say which one it is (all frames pooled, or the mean of per-sweep values). |
| 147 | 2026-12-03T10:40 | 3.35 | verified with its set/sweep | 585 and 587 still compare on F1-val (3.35 vs 4.2), but the F1-val column was removed from Table V. |
| 147 | 2026-12-03T10:40 | 4.2 | verified with its set/sweep | 585 and 587 still compare on F1-val (3.35 vs 4.2), but the F1-val column was removed from Table V. |
| 162 | 2026-12-03T10:50 | 5.1 | verified (value seen earlier) | That is how the paper's anchor values were computed: with that definition the old 5.1 → 3.4, 11.1 → 6.4 and 15.8 values all reproduce. |
| 162 | 2026-12-03T10:50 | 3.4 | verified (value seen earlier) | That is how the paper's anchor values were computed: with that definition the old 5.1 → 3.4, 11.1 → 6.4 and 15.8 values all reproduce. |
| 162 | 2026-12-03T10:50 | 11.1 | verified (value seen earlier) | That is how the paper's anchor values were computed: with that definition the old 5.1 → 3.4, 11.1 → 6.4 and 15.8 values all reproduce. |
| 162 | 2026-12-03T10:50 | 6.4 | verified (value seen earlier) | That is how the paper's anchor values were computed: with that definition the old 5.1 → 3.4, 11.1 → 6.4 and 15.8 values all reproduce. |
| 162 | 2026-12-03T10:50 | 15.8 | verified (value seen earlier) | That is how the paper's anchor values were computed: with that definition the old 5.1 → 3.4, 11.1 → 6.4 and 15.8 values all reproduce. |
| 162 | 2026-12-03T10:50 | 34.9 | verified (value seen earlier) | 6 value 34.9 is really 34.96, and the arm sweep 6.9 is really 6.97. |
| 162 | 2026-12-03T10:50 | 34.96 | verified (value seen earlier) | 6 value 34.9 is really 34.96, and the arm sweep 6.9 is really 6.97. |
| 162 | 2026-12-03T10:50 | 6.9 | verified (value seen earlier) | 6 value 34.9 is really 34.96, and the arm sweep 6.9 is really 6.97. |
| 162 | 2026-12-03T10:50 | 6.97 | verified (value seen earlier) | 6 value 34.9 is really 34.96, and the arm sweep 6.9 is really 6.97. |
| 162 | 2026-12-03T10:50 | 81.59 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 4.60 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 25.40 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 81.5 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 4.65 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 28.2 | verified (value seen earlier) | - At 2 s the three runs give 81.59, 4.60 and 25.40 (printed 81.5, 4.65, 28.2). |
| 162 | 2026-12-03T10:50 | 24.00 | verified (value seen earlier) | - The set means are 24.00, 4.92 and 10.15. |
| 162 | 2026-12-03T10:50 | 4.92 | verified (value seen earlier) | - The set means are 24.00, 4.92 and 10.15. |
| 162 | 2026-12-03T10:50 | 10.15 | verified (value seen earlier) | - The set means are 24.00, 4.92 and 10.15. |
| 162 | 2026-12-03T10:50 | 5.03 | verified (value seen earlier) | - The "5.03 mm" for that sweep is actually the set mean; |
| 162 | 2026-12-03T10:50 | 4.36 | verified (value seen earlier) | the sweep itself gave 4.36. |
| 162 | 2026-12-03T10:50 | 6.57 | verified (value seen earlier) | - **Hybrid F2 mean:** 6.57, not 6.54. |
| 162 | 2026-12-03T10:50 | 6.54 | verified (value seen earlier) | - **Hybrid F2 mean:** 6.57, not 6.54. |
| 162 | 2026-12-03T10:50 | 6.48 | verified (value seen earlier) | "Slightly better than the hybrid" (6.48) still holds. |
| 162 | 2026-12-03T10:50 | 5.6 | verified (value seen earlier) | - **Map-extension anchors:** no file gives the old 5.6; |
| 162 | 2026-12-03T10:50 | 5.99 | verified (value seen earlier) | I get 5.99 on the same sweeps. |
| 162 | 2026-12-03T10:50 | 1.88 | verified (value seen earlier) | 467):** I get 1.88 mm and 0.04°, not 1.8 mm and 0.05°. |
| 162 | 2026-12-03T10:50 | 0.04 | verified (value seen earlier) | 467):** I get 1.88 mm and 0.04°, not 1.8 mm and 0.05°. |
| 162 | 2026-12-03T10:50 | 1.8 | verified (value seen earlier) | 467):** I get 1.88 mm and 0.04°, not 1.8 mm and 0.05°. |
| 162 | 2026-12-03T10:50 | 0.05 | verified (value seen earlier) | 467):** I get 1.88 mm and 0.04°, not 1.8 mm and 0.05°. |
| 163 | 2026-12-03T11:04 | 13.08 | verified (value seen earlier) | 13.08 is already fixed. |
| 164 |  | 13.08 | verified (value seen earlier) | 13.08 is already fixed. |
| 165 | 2026-12-03T11:05 | 11.1 | verified (value seen earlier) | Two rows no longer apply, and one is already applied:** - **B6b and B6c** (11.1 → 6.4 and 15.8): these sentences were removed from Results B. |
| 165 | 2026-12-03T11:05 | 6.4 | verified (value seen earlier) | Two rows no longer apply, and one is already applied:** - **B6b and B6c** (11.1 → 6.4 and 15.8): these sentences were removed from Results B. |
| 165 | 2026-12-03T11:05 | 15.8 | verified (value seen earlier) | Two rows no longer apply, and one is already applied:** - **B6b and B6c** (11.1 → 6.4 and 15.8): these sentences were removed from Results B. |
| 165 | 2026-12-03T11:05 | 11.05 | verified (value seen earlier) | if not, their values are 11.05 → 6.43 and 15.82. |
| 165 | 2026-12-03T11:05 | 6.43 | verified (value seen earlier) | if not, their values are 11.05 → 6.43 and 15.82. |
| 165 | 2026-12-03T11:05 | 15.82 | verified (value seen earlier) | if not, their values are 11.05 → 6.43 and 15.82. |
| 165 | 2026-12-03T11:05 | 2.19 | verified (value seen earlier) | The new abstract says "2.19–3.09 mm". |
| 165 | 2026-12-03T11:05 | 3.09 | verified (value seen earlier) | The new abstract says "2.19–3.09 mm". |
| 165 | 2026-12-03T11:05 | 2.00 | verified (value seen earlier) | within 2.00 mm". |
| 165 | 2026-12-03T11:05 | 1.70 | verified (value seen earlier) | The actual range is 1.70–1.90 mm, so "1.70–1.90 mm" is more exact than a bound the data never reach. |
| 165 | 2026-12-03T11:05 | 1.90 | verified (value seen earlier) | The actual range is 1.70–1.90 mm, so "1.70–1.90 mm" is more exact than a bound the data never reach. |
| 165 | 2026-12-03T11:05 | 1.70 | verified (value seen earlier) | The actual range is 1.70–1.90 mm, so "1.70–1.90 mm" is more exact than a bound the data never reach. |
| 165 | 2026-12-03T11:05 | 1.90 | verified (value seen earlier) | The actual range is 1.70–1.90 mm, so "1.70–1.90 mm" is more exact than a bound the data never reach. |
| 165 | 2026-12-03T11:05 | 3.6 | verified (value seen earlier) | 3.6; |
| 165 | 2026-12-03T11:05 | 34.9 | verified (value seen earlier) | 34.9 / |
| 165 | 2026-12-03T11:05 | 3.58 | verified (value seen earlier) | 3.58; |
| 165 | 2026-12-03T11:05 | 34.96 | verified (value seen earlier) | 34.96 / |
| 165 | 2026-12-03T11:05 | 34.9 | verified (value seen earlier) | 34.9 was cut off, not rounded / |
| 165 | 2026-12-03T11:05 | 6.9 | verified (value seen earlier) | 6.9 / |
| 165 | 2026-12-03T11:05 | 6.97 | verified (value seen earlier) | 6.97 / |
| 165 | 2026-12-03T11:05 | 81.5 | verified (value seen earlier) | 81.5; |
| 165 | 2026-12-03T11:05 | 4.65 | verified (value seen earlier) | 4.65; |
| 165 | 2026-12-03T11:05 | 28.2 | verified (value seen earlier) | 28.2 / |
| 165 | 2026-12-03T11:05 | 81.59 | verified (value seen earlier) | 81.59; |
| 165 | 2026-12-03T11:05 | 4.60 | verified (value seen earlier) | 4.60; |
| 165 | 2026-12-03T11:05 | 25.40 | verified (value seen earlier) | 25.40 / |
| 165 | 2026-12-03T11:05 | 24.0 | verified (value seen earlier) | 24.0; |
| 165 | 2026-12-03T11:05 | 5.0 | verified (value seen earlier) | 5.0; |
| 165 | 2026-12-03T11:05 | 10.9 | verified (value seen earlier) | 10.9 / |
| 165 | 2026-12-03T11:05 | 24.00 | verified (value seen earlier) | 24.00; |
| 165 | 2026-12-03T11:05 | 4.92 | verified (value seen earlier) | 4.92; |
| 165 | 2026-12-03T11:05 | 10.15 | verified (value seen earlier) | 10.15 / |
| 165 | 2026-12-03T11:05 | 6.54 | verified (value seen earlier) | 6.54 / |
| 165 | 2026-12-03T11:05 | 6.57 | verified (value seen earlier) | 6.57 / |
| 165 | 2026-12-03T11:05 | 6.48 | verified (value seen earlier) | "6.48 vs 6.57" still holds / |
| 165 | 2026-12-03T11:05 | 6.57 | verified (value seen earlier) | "6.48 vs 6.57" still holds / |
| 165 | 2026-12-03T11:05 | 5.6 | verified (value seen earlier) | 5.6 → 2.0 / |
| 165 | 2026-12-03T11:05 | 2.0 | verified (value seen earlier) | 5.6 → 2.0 / |
| 165 | 2026-12-03T11:05 | 5.99 | verified (value seen earlier) | 5.99 → 1.96 / |
| 165 | 2026-12-03T11:05 | 1.96 | verified (value seen earlier) | 5.99 → 1.96 / |
| 165 | 2026-12-03T11:05 | 5.6 | verified (value seen earlier) | no file gives the 5.6; |
| 165 | 2026-12-03T11:05 | 1.8 | verified (value seen earlier) | 1.8 mm; |
| 165 | 2026-12-03T11:05 | 0.05 | verified (value seen earlier) | 0.05° / |
| 165 | 2026-12-03T11:05 | 1.88 | verified (value seen earlier) | 1.88 mm; |
| 165 | 2026-12-03T11:05 | 0.04 | verified (value seen earlier) | 0.04° / |
| 165 | 2026-12-03T11:05 | 5.03 | verified (value seen earlier) | Also row D6: the "5.03 mm" for the arm sweep is the set mean; |
| 165 | 2026-12-03T11:05 | 4.36 | verified (value seen earlier) | the sweep itself gave 4.36 mm. |
| 166 | 2026-12-03T11:27 | 11.05 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 166 | 2026-12-03T11:27 | 6.43 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 166 | 2026-12-03T11:27 | 15.82 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 166 | 2026-12-03T11:27 | 5.10 | see note - section number in a list, not a result | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 166 | 2026-12-03T11:27 | 2.19 | verified (value seen earlier) | - **The abstract:** R1 is already applied ("2.19–3.09 mm"). |
| 166 | 2026-12-03T11:27 | 3.09 | verified (value seen earlier) | - **The abstract:** R1 is already applied ("2.19–3.09 mm"). |
| 166 | 2026-12-03T11:27 | 1.70 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 166 | 2026-12-03T11:27 | 1.90 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 166 | 2026-12-03T11:27 | 2.00 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 167 |  | 11.05 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 167 |  | 6.43 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 167 |  | 15.82 | verified (value seen earlier) | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 167 |  | 5.10 | see note - section number in a list, not a result | if they move to the supplement, the values are 11.05 → 6.43 and 15.82 → 5.10. |
| 167 |  | 2.19 | verified (value seen earlier) | - **The abstract:** R1 is already applied ("2.19–3.09 mm"). |
| 167 |  | 3.09 | verified (value seen earlier) | - **The abstract:** R1 is already applied ("2.19–3.09 mm"). |
| 167 |  | 1.70 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 167 |  | 1.90 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 167 |  | 2.00 | verified (value seen earlier) | For R2, write "1.70–1.90 mm" instead of "within 2.00 mm". |
| 182 | 2026-12-04T09:56 | 0.4 | verified (value seen earlier) | **Why the old images looked clean:** the old frame was a close-up of a table about 0.4–1.5 m from the camera. |
| 182 | 2026-12-04T09:56 | 1.5 | verified (value seen earlier) | **Why the old images looked clean:** the old frame was a close-up of a table about 0.4–1.5 m from the camera. |
| 182 | 2026-12-04T09:56 | 0.1 | verified (value seen earlier) | **Fix:** I changed [tools/paper/make_thumbnails.py](tools/paper/make_thumbnails.py) so the coordinate image greys out cells without depth in 0.1–2 m, the same as the depth image. |
| 188 | 2026-12-07T11:41 | 3.0 | verified (value seen earlier) | Now checking "blocks 0–5" and "3.0 M parameters" against the code and a checkpoint: |
| 192 | 2026-12-07T11:46 | 3.0 | verified (value seen earlier) | The checkpoint has 3,032,931 parameters, so 3.0 M is right. |
| 192 | 2026-12-07T11:46 | 3.0 | verified (value seen earlier) | Section II-B: add "blocks 0–5 of EfficientNet-B0, 3.0 M parameters in total". |
| 198 | 2026-12-07T12:21 | 11.49 | verified (value seen earlier) | It grows with the rotation between the scan view and the sweep view, and without T_corr your system is off by 11.49 mm. |
| 198 | 2026-12-07T12:21 | 0.12 | verified (value seen earlier) | III-A" (`sec:groundtruth`) for 0.12–0.25 mm. |
| 198 | 2026-12-07T12:21 | 0.25 | verified (value seen earlier) | III-A" (`sec:groundtruth`) for 0.12–0.25 mm. |
| 198 | 2026-12-07T12:21 | 0.24 | verified with its set/sweep | - The values are only in `supp.tex:231` ("0.24 / 0.25 / 0.12 mm" for F1-test / F2 / phantom). |
| 198 | 2026-12-07T12:21 | 0.25 | verified with its set/sweep | - The values are only in `supp.tex:231` ("0.24 / 0.25 / 0.12 mm" for F1-test / F2 / phantom). |
| 198 | 2026-12-07T12:21 | 0.12 | verified with its set/sweep | - The values are only in `supp.tex:231` ("0.24 / 0.25 / 0.12 mm" for F1-test / F2 / phantom). |
| 202 | 2026-12-07T12:28 | 2.6 | verified (value seen earlier) | Fixed: the noise floor is now about 1 % (median distance 2.6 mm). |
| 204 | 2026-12-07T12:30 | 0.5 | verified (value seen earlier) | For every 15th sweep frame of set B (one every 0.5 s), each sweep point counts if it has depth in 0.1–2 m, is not on a depth edge, and the scan saw that part of the view. |
| 204 | 2026-12-07T12:30 | 0.1 | verified (value seen earlier) | For every 15th sweep frame of set B (one every 0.5 s), each sweep point counts if it has depth in 0.1–2 m, is not on a depth edge, and the scan saw that part of the view. |
| 204 | 2026-12-07T12:30 | 0.8 | verified (value seen earlier) | 0.8 % / |
| 204 | 2026-12-07T12:30 | 0.1 | verified (value seen earlier) | 0.1–1.5 % / |
| 204 | 2026-12-07T12:30 | 1.5 | verified (value seen earlier) | 0.1–1.5 % / |
| 204 | 2026-12-07T12:30 | 0.6 | verified (value seen earlier) | 0.6 % / |
| 204 | 2026-12-07T12:30 | 12.1 | verified (value seen earlier) | 12.1 % / |
| 204 | 2026-12-07T12:30 | 4.7 | verified (value seen earlier) | 4.7–16.1 % / |
| 204 | 2026-12-07T12:30 | 16.1 | verified (value seen earlier) | 4.7–16.1 % / |
| 204 | 2026-12-07T12:30 | 9.6 | verified (value seen earlier) | 9.6 % / |
| 204 | 2026-12-07T12:30 | 46.8 | verified (value seen earlier) | 46.8 % / |
| 204 | 2026-12-07T12:30 | 42.0 | verified (value seen earlier) | 42.0–50.5 % / |
| 204 | 2026-12-07T12:30 | 50.5 | verified (value seen earlier) | 42.0–50.5 % / |
| 204 | 2026-12-07T12:30 | 33.7 | verified (value seen earlier) | 33.7 % / |
| 205 | 2026-12-07T13:24 | 0.1 | verified (value seen earlier) | The run is clean and the measure works: every set against its own scan stays at 0.1–0.6 %. |
| 205 | 2026-12-07T13:24 | 0.6 | verified (value seen earlier) | The run is clean and the measure works: every set against its own scan stays at 0.1–0.6 %. |
| 205 | 2026-12-07T13:24 | 0.1 | verified (value seen earlier) | per-set floor 0.1–0.6 %): |
| 205 | 2026-12-07T13:24 | 0.6 | verified (value seen earlier) | per-set floor 0.1–0.6 %): |
| 205 | 2026-12-07T13:24 | 11.7 | verified (value seen earlier) | **11.7 %** / |
| 205 | 2026-12-07T13:24 | 4.5 | verified (value seen earlier) | 4.5–15.9 % / |
| 205 | 2026-12-07T13:24 | 15.9 | verified (value seen earlier) | 4.5–15.9 % / |
| 205 | 2026-12-07T13:24 | 45.7 | verified (value seen earlier) | **45.7 %** / |
| 205 | 2026-12-07T13:24 | 40.7 | verified (value seen earlier) | 40.7–49.2 % / |
| 205 | 2026-12-07T13:24 | 49.2 | verified (value seen earlier) | 40.7–49.2 % / |
| 205 | 2026-12-07T13:24 | 44.5 | verified (value seen earlier) | 44.5 % / |
| 205 | 2026-12-07T13:24 | 40.0 | verified (value seen earlier) | 40.0–48.9 % / |
| 205 | 2026-12-07T13:24 | 48.9 | verified (value seen earlier) | 40.0–48.9 % / |
| 205 | 2026-12-07T13:24 | 8.3 | verified (value seen earlier) | **8.3 %** / |
| 205 | 2026-12-07T13:24 | 7.2 | verified (value seen earlier) | 7.2–10.2 % / |
| 205 | 2026-12-07T13:24 | 10.2 | verified (value seen earlier) | 7.2–10.2 % / |
| 205 | 2026-12-07T13:24 | 11.6 | verified (value seen earlier) | 11.6 % / |
| 205 | 2026-12-07T13:24 | 8.6 | verified (value seen earlier) | 8.6–16.8 % / |
| 205 | 2026-12-07T13:24 | 16.8 | verified (value seen earlier) | 8.6–16.8 % / |
| 205 | 2026-12-07T13:24 | 2.3 | verified (value seen earlier) | 2.3 % / |
| 205 | 2026-12-07T13:24 | 1.8 | verified (value seen earlier) | 1.8–2.8 % / |
| 205 | 2026-12-07T13:24 | 2.8 | verified (value seen earlier) | 1.8–2.8 % / |
| 205 | 2026-12-07T13:24 | 16.5 | verified (value seen earlier) | **16.5 %** / |
| 205 | 2026-12-07T13:24 | 14.5 | verified (value seen earlier) | 14.5–19.3 % / |
| 205 | 2026-12-07T13:24 | 19.3 | verified (value seen earlier) | 14.5–19.3 % / |
| 205 | 2026-12-07T13:24 | 23.4 | verified (value seen earlier) | **23.4 %** / |
| 205 | 2026-12-07T13:24 | 22.1 | verified (value seen earlier) | 22.1–24.2 % / |
| 205 | 2026-12-07T13:24 | 24.2 | verified (value seen earlier) | 22.1–24.2 % / |
| 205 | 2026-12-07T13:24 | 29.9 | verified (value seen earlier) | 29.9 % / |
| 205 | 2026-12-07T13:24 | 28.8 | verified (value seen earlier) | 28.8–30.8 % / |
| 205 | 2026-12-07T13:24 | 30.8 | verified (value seen earlier) | 28.8–30.8 % / |
| 205 | 2026-12-07T13:24 | 1.9 | verified (value seen earlier) | 1.9 % / 1.6 % / |
| 205 | 2026-12-07T13:24 | 1.6 | verified (value seen earlier) | 1.9 % / 1.6 % / |
| 205 | 2026-12-07T13:24 | 16.5 | verified with its set/sweep | **The labels disagree across datasets.** F2-small (16.5 %) changed more surface than P-rearr1 (11.7 %), which is called "large". |
| 205 | 2026-12-07T13:24 | 11.7 | verified with its set/sweep | **The labels disagree across datasets.** F2-small (16.5 %) changed more surface than P-rearr1 (11.7 %), which is called "large". |
| 205 | 2026-12-07T13:24 | 1.6 | verified (value seen earlier) | **People, the second volunteer and the arm change only 1.6–2.3 %** of the visible surface, so those conditions are about occlusion, not room change. |
| 205 | 2026-12-07T13:24 | 2.3 | verified (value seen earlier) | **People, the second volunteer and the arm change only 1.6–2.3 %** of the visible surface, so those conditions are about occlusion, not room change. |
| 205 | 2026-12-07T13:24 | 0.1 | verified (value seen earlier) | **For the writing chat:** - **Definition (III-B):** "The size of a room change is the share of the sweep-view surface (depth 0.1–2 m) that lies more than 20 mm from the earlier room scan, both placed by the tracker; |
| 205 | 2026-12-07T13:24 | 0.6 | verified (value seen earlier) | for a set against its own scan it is at most 0.6 %." - **Table II, "Room at sweep time":** add the percentage: |
| 207 | 2026-12-07T13:25 | 5.1 | verified (value seen earlier) | **[paper_runs.md](paper_runs.md)**: the main handoff, with the edit list in sections 5.1–5.16. |
| 207 | 2026-12-07T13:25 | 5.16 | verified (value seen earlier) | **[paper_runs.md](paper_runs.md)**: the main handoff, with the edit list in sections 5.1–5.16. |
| 207 | 2026-12-07T13:25 | 5.15 | verified (value seen earlier) | - **5.15, Figure 1 text:** the figure itself is already updated, but these `main.tex` edits are still needed: |
| 207 | 2026-12-07T13:25 | 3.0 | verified (value seen earlier) | - "blocks 0–5, 3.0 M parameters"; |
| 207 | 2026-12-07T13:25 | 5.16 | verified (value seen earlier) | - **5.16, size of the room changes:** the measured percentages, the proposed definition for III-B, the Table II wording, and the warning not to claim that the size of a change alone makes a map outdated. |
| 207 | 2026-12-07T13:25 | 5.16 | verified (value seen earlier) | **[runs/paper_final/numbers/scene_change.md](runs/paper_final/numbers/scene_change.md)**: the full scene-change table that backs section 5.16. |
| 208 | 2026-12-07T13:26 | 5.1 | verified (value seen earlier) | Decisions and edit list** (from `paper_runs.md`): sections 5.1–5.16, each with the place in the paper and the old → new text. |
| 208 | 2026-12-07T13:26 | 5.16 | verified (value seen earlier) | Decisions and edit list** (from `paper_runs.md`): sections 5.1–5.16, each with the place in the paper and the old → new text. |
| 208 | 2026-12-07T13:26 | 5.15 | verified (value seen earlier) | 5.15 covers the Figure 1 text edits and 5.16 the size of the room changes. |
| 208 | 2026-12-07T13:26 | 5.16 | verified (value seen earlier) | 5.15 covers the Figure 1 text edits and 5.16 the size of the room changes. |
| 212 | 2026-12-07T13:28 | 5.1 | verified (value seen earlier) | Decisions and edit list**, items 5.1–5.16, including the Figure 1 text and the size of the room changes. |
| 212 | 2026-12-07T13:28 | 5.16 | verified (value seen earlier) | Decisions and edit list**, items 5.1–5.16, including the Figure 1 text and the size of the room changes. |
| 212 | 2026-12-07T13:28 | 5.15 | verified (value seen earlier) | **One thing to watch when you commit:** the version of `paper_runs.md` in git doesn't have today's additions (items 5.15 and 5.16). |
| 212 | 2026-12-07T13:28 | 5.16 | verified (value seen earlier) | **One thing to watch when you commit:** the version of `paper_runs.md` in git doesn't have today's additions (items 5.15 and 5.16). |
| 218 | 2026-12-11T16:23 | 58.7 | verified (value seen earlier) | Last, the sources for P2 (passed share, median inliers) and the two posed sweeps behind "58.7": |
| 220 | 2026-12-11T16:24 | 8.37 | verified with its set/sweep | The F2 ORB-SLAM3 value checks against Table V (8.37, localisation only) and F1-test against 1.85. |
| 220 | 2026-12-11T16:24 | 1.85 | verified with its set/sweep | The F2 ORB-SLAM3 value checks against Table V (8.37, localisation only) and F1-test against 1.85. |
| 222 | 2026-12-11T16:27 | 58.7 | verified (value seen earlier) | - the two posed sweeps behind "58.7": 32.46 and 84.98 mm; |
| 222 | 2026-12-11T16:27 | 32.46 | verified (value seen earlier) | - the two posed sweeps behind "58.7": 32.46 and 84.98 mm; |
| 222 | 2026-12-11T16:27 | 84.98 | verified (value seen earlier) | - the two posed sweeps behind "58.7": 32.46 and 84.98 mm; |
| 222 | 2026-12-11T16:27 | 4.90 | verified (value seen earlier) | - the Table S5 mean with own scans (4.90); |
| 222 | 2026-12-11T16:27 | 13.93 | verified (value seen earlier) | - the Table S5 mean with pooled scans (13.93). |
| 222 | 2026-12-11T16:27 | 0.238 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.249 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.115 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.93 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.88 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.90 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.24 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.25 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 0.12 | verified (value seen earlier) | That file gives 927 / 879 / 903 mm and 0.238 / 0.249 / 0.115 mm, which match the printed 0.93 / 0.88 / 0.90 m and 0.24 / 0.25 / 0.12 mm. |
| 222 | 2026-12-11T16:27 | 5.4 | verified (value seen earlier) | For example 5.4 is the mean of sweep medians (5.44); |
| 222 | 2026-12-11T16:27 | 5.44 | verified (value seen earlier) | For example 5.4 is the mean of sweep medians (5.44); |
| 222 | 2026-12-11T16:27 | 5.3 | verified (value seen earlier) | the median over all frames would print 5.3. |
| 222 | 2026-12-11T16:27 | 3.35 | verified (value seen earlier) | Its 2 s value of 3.35 matches the printed one. |
| 222 | 2026-12-11T16:27 | 11.7 | verified (value seen earlier) | **P2, Changed column:** the spec writes 11.7 / 44.5 / 45.7 / 8.3, but its own rule says percentages are integers, so the script writes 12 / 45 / 46 / 8. |
| 222 | 2026-12-11T16:27 | 44.5 | verified (value seen earlier) | **P2, Changed column:** the spec writes 11.7 / 44.5 / 45.7 / 8.3, but its own rule says percentages are integers, so the script writes 12 / 45 / 46 / 8. |
| 222 | 2026-12-11T16:27 | 45.7 | verified (value seen earlier) | **P2, Changed column:** the spec writes 11.7 / 44.5 / 45.7 / 8.3, but its own rule says percentages are integers, so the script writes 12 / 45 / 46 / 8. |
| 222 | 2026-12-11T16:27 | 8.3 | verified (value seen earlier) | **P2, Changed column:** the spec writes 11.7 / 44.5 / 45.7 / 8.3, but its own rule says percentages are integers, so the script writes 12 / 45 / 46 / 8. |
| 222 | 2026-12-11T16:27 | 2.34 | verified (value seen earlier) | each run's mean error at 2 s against the paper (2.34, 5.04 … 5.86); |
| 222 | 2026-12-11T16:27 | 5.04 | verified (value seen earlier) | each run's mean error at 2 s against the paper (2.34, 5.04 … 5.86); |
| 222 | 2026-12-11T16:27 | 5.86 | verified (value seen earlier) | each run's mean error at 2 s against the paper (2.34, 5.04 … 5.86); |
| 222 | 2026-12-11T16:27 | 15.8 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 31.3 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 6.3 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 5.4 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 5.1 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 7.3 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 14.5 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 3.4 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 8.7 | verified (value seen earlier) | 15.8 / 31.3, 6.3, 5.4, 5.1, 7.3 / 14.5, 3.4 / 8.7; |
| 222 | 2026-12-11T16:27 | 3.35 | verified (value seen earlier) | and 3.35 / |
| 222 | 2026-12-11T16:27 | 1.85 | verified (value seen earlier) | 63 rows, paper set names, per-set means = paper, ORB-SLAM3 1.85 / 8.37 / |
| 222 | 2026-12-11T16:27 | 8.37 | verified (value seen earlier) | 63 rows, paper set names, per-set means = paper, ORB-SLAM3 1.85 / 8.37 / |
| 223 | 2026-12-11T16:49 | 0.10 | verified with its set/sweep | **What went wrong with G1:** - **Wrong folder:** the F1-test ρ came out +0.10 instead of the printed −0.09. |
| 223 | 2026-12-11T16:49 | -0.09 | verified with its set/sweep | **What went wrong with G1:** - **Wrong folder:** the F1-test ρ came out +0.10 instead of the printed −0.09. |
| 223 | 2026-12-11T16:49 | 2.36 | verified with its set/sweep | The F1-test section of `polaris-track.md` was computed from `runs/repro/track-v2map-3XX` (2.36 mm at 1 s, matching that report). |
| 223 | 2026-12-11T16:49 | 12.86 | verified with its set/sweep | My check read `runs/track-v2map-3XX`, an early run without the camera correction (12.86 mm). |
| 223 | 2026-12-11T16:49 | 0.11 | verified with its set/sweep | - **The other three were fine:** P-rearr2, P-people and P-empty reproduced exactly (+0.11, +0.06, +0.30). |
| 223 | 2026-12-11T16:49 | 0.06 | verified with its set/sweep | - **The other three were fine:** P-rearr2, P-people and P-empty reproduced exactly (+0.11, +0.06, +0.30). |
| 223 | 2026-12-11T16:49 | 0.30 | verified with its set/sweep | - **The other three were fine:** P-rearr2, P-people and P-empty reproduced exactly (+0.11, +0.06, +0.30). |
| 223 | 2026-12-11T16:49 | 15.82 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 31.25 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 6.27 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 13.14 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 5.44 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 11.29 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 5.10 | see note - section number in a list, not a result | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 11.35 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 7.25 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 14.45 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 3.40 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 8.72 | verified (value seen earlier) | 15.82 / 31.25, 6.27 / 13.14, 5.44 / 11.29, 5.10 / 11.35, 7.25 / 14.45 (full resolution), 3.40 / 8.72 (Kabsch). |
| 223 | 2026-12-11T16:49 | 3.35 | verified (value seen earlier) | 2 s = 3.35 as printed. |
| 223 | 2026-12-11T16:49 | 0.25 | verified (value seen earlier) | The table has 17 rows: offline, causal, and real time at 0.25 and 0.5 s delay. |
| 223 | 2026-12-11T16:49 | 0.5 | verified (value seen earlier) | The table has 17 rows: offline, causal, and real time at 0.25 and 0.5 s delay. |
| 223 | 2026-12-11T16:49 | 1.85 | verified (value seen earlier) | 63 rows, paper set names, every per-set mean equal to the paper, ORB-SLAM3 means 1.85 / 8.37. |
| 223 | 2026-12-11T16:49 | 8.37 | verified (value seen earlier) | 63 rows, paper set names, every per-set mean equal to the paper, ORB-SLAM3 means 1.85 / 8.37. |
| 223 | 2026-12-11T16:49 | 5.6 | verified (value seen earlier) | **The 4 differences in G3, for the writing chat:** - **B8** (5.6 → 5.99): the printed value used a different definition, as found before. |
| 223 | 2026-12-11T16:49 | 5.99 | verified (value seen earlier) | **The 4 differences in G3, for the writing chat:** - **B8** (5.6 → 5.99): the printed value used a different definition, as found before. |
| 223 | 2026-12-11T16:49 | 5.99 | verified (value seen earlier) | Use 5.99, or say which definition the 5.6 used. |
| 223 | 2026-12-11T16:49 | 5.6 | verified (value seen earlier) | Use 5.99, or say which definition the 5.6 used. |
| 223 | 2026-12-11T16:49 | 81.59 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 4.60 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 25.40 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 24.00 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 4.92 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 10.15 | verified (value seen earlier) | At 2 s they are 81.59 / 4.60 / 25.40 and 24.00 / 4.92 / 10.15. |
| 223 | 2026-12-11T16:49 | 13.93 | verified (value seen earlier) | - **S5b** (13.93 → **13.89**): as worked out above, 13.93 was averaged from the rounded one-decimal values. |
| 223 | 2026-12-11T16:49 | 13.89 | verified (value seen earlier) | - **S5b** (13.93 → **13.89**): as worked out above, 13.93 was averaged from the rounded one-decimal values. |
| 223 | 2026-12-11T16:49 | 13.93 | verified (value seen earlier) | - **S5b** (13.93 → **13.89**): as worked out above, 13.93 was averaged from the rounded one-decimal values. |
| 223 | 2026-12-11T16:49 | 58.72 | verified (value seen earlier) | My suggestion is "2 of 8 sweeps posed" for the 58.72 row, because its error is the mean of only two sweeps (32.46 and 84.98). |
| 223 | 2026-12-11T16:49 | 32.46 | verified (value seen earlier) | My suggestion is "2 of 8 sweeps posed" for the 58.72 row, because its error is the mean of only two sweeps (32.46 and 84.98). |
| 223 | 2026-12-11T16:49 | 84.98 | verified (value seen earlier) | My suggestion is "2 of 8 sweeps posed" for the 58.72 row, because its error is the mean of only two sweeps (32.46 and 84.98). |
| 224 | 2026-12-11T16:52 | -0.23 | verified (value seen earlier) | **What `supp.tex` says now:** "no trend with marker distance: distance bands lie within about 1 mm of each other, and the rank correlation is −0.23 to +0.30." |
| 224 | 2026-12-11T16:52 | 0.30 | verified (value seen earlier) | **What `supp.tex` says now:** "no trend with marker distance: distance bands lie within about 1 mm of each other, and the rank correlation is −0.23 to +0.30." |
| 224 | 2026-12-11T16:52 | -0.09 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 224 | 2026-12-11T16:52 | 0.06 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 224 | 2026-12-11T16:52 | 0.30 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 224 | 2026-12-11T16:52 | 1.5 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 224 | 2026-12-11T16:52 | 0.16 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | 0.65 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | 4.43 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | 11.48 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | 10.6 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | 17.1 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 224 | 2026-12-11T16:52 | -0.23 | verified with its set/sweep | The old −0.23 to +0.30 range only covered the runs in `polaris-track.md`, which had F2-new but no other F2 set. |
| 224 | 2026-12-11T16:52 | 0.30 | verified with its set/sweep | The old −0.23 to +0.30 range only covered the runs in `polaris-track.md`, which had F2-new but no other F2 set. |
| 224 | 2026-12-11T16:52 | -0.09 | verified (value seen earlier) | - **Ranges:** −0.09 to +0.65 for the headline runs. |
| 224 | 2026-12-11T16:52 | 0.65 | verified (value seen earlier) | - **Ranges:** −0.09 to +0.65 for the headline runs. |
| 224 | 2026-12-11T16:52 | -0.23 | verified with its set/sweep | Adding the two non-headline runs (P-rearr1 with the generic scan, and P-ref scanned after the sweeps) gives −0.23 to +0.65. |
| 224 | 2026-12-11T16:52 | 0.65 | verified with its set/sweep | Adding the two non-headline runs (P-rearr1 with the generic scan, and P-ref scanned after the sweeps) gives −0.23 to +0.65. |
| 224 | 2026-12-11T16:52 | 0.95 | verified (value seen earlier) | - **The F2 pattern is unlikely to come from the tracker.** The error keeps rising after the marker *enters* the tracker volume (beyond 0.95 m), where the tracker is specified to be accurate. |
| 224 | 2026-12-11T16:52 | 1.5 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 224 | 2026-12-11T16:52 | -0.09 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 224 | 2026-12-11T16:52 | 0.30 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 224 | 2026-12-11T16:52 | 0.16 | verified (value seen earlier) | on \Ftwo{}, the error grows with distance ($+0.16$ to $+0.65$), also inside the volume, where the camera sees views its room scan did not cover. |
| 224 | 2026-12-11T16:52 | 0.65 | verified (value seen earlier) | on \Ftwo{}, the error grows with distance ($+0.16$ to $+0.65$), also inside the volume, where the camera sees views its room scan did not cover. |
| 224 | 2026-12-11T16:52 | 0.95 | verified with its set/sweep | It has three panels (F1-test, F2, phantom) showing the median and interquartile range per 50 mm band, frame counts in grey, and a line at 0.95 m. |
| 224 | 2026-12-11T16:52 | 13.93 | verified (value seen earlier) | - **G3:** 4 known differences: B8, D4, D5, and 13.93 → 13.89. |
| 224 | 2026-12-11T16:52 | 13.89 | verified (value seen earlier) | - **G3:** 4 known differences: B8, D4, D5, and 13.93 → 13.89. |
| 225 |  | -0.23 | verified (value seen earlier) | **What `supp.tex` says now:** "no trend with marker distance: distance bands lie within about 1 mm of each other, and the rank correlation is −0.23 to +0.30." |
| 225 |  | 0.30 | verified (value seen earlier) | **What `supp.tex` says now:** "no trend with marker distance: distance bands lie within about 1 mm of each other, and the rank correlation is −0.23 to +0.30." |
| 225 |  | -0.09 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 225 |  | 0.06 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 225 |  | 0.30 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 225 |  | 1.5 | verified with its set/sweep | **What the 11 headline runs show (2 s window):** - **F1-test and the phantom match the old sentence.** ρ is −0.09 for F1-test and +0.06 to +0.30 for the phantom sets, and the bands stay within about 1–1.5 mm. |
| 225 |  | 0.16 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | 0.65 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | 4.43 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | 11.48 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | 10.6 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | 17.1 | verified with its set/sweep | - **F2 does not.** ρ is +0.16 to +0.65, and within a set the error rises with distance by several mm: F2-arm from 4.43 to 11.48 mm, F2-subj2 from 10.6 to 17.1 mm. |
| 225 |  | -0.23 | verified with its set/sweep | The old −0.23 to +0.30 range only covered the runs in `polaris-track.md`, which had F2-new but no other F2 set. |
| 225 |  | 0.30 | verified with its set/sweep | The old −0.23 to +0.30 range only covered the runs in `polaris-track.md`, which had F2-new but no other F2 set. |
| 225 |  | -0.09 | verified (value seen earlier) | - **Ranges:** −0.09 to +0.65 for the headline runs. |
| 225 |  | 0.65 | verified (value seen earlier) | - **Ranges:** −0.09 to +0.65 for the headline runs. |
| 225 |  | -0.23 | verified with its set/sweep | Adding the two non-headline runs (P-rearr1 with the generic scan, and P-ref scanned after the sweeps) gives −0.23 to +0.65. |
| 225 |  | 0.65 | verified with its set/sweep | Adding the two non-headline runs (P-rearr1 with the generic scan, and P-ref scanned after the sweeps) gives −0.23 to +0.65. |
| 225 |  | 0.95 | verified (value seen earlier) | - **The F2 pattern is unlikely to come from the tracker.** The error keeps rising after the marker *enters* the tracker volume (beyond 0.95 m), where the tracker is specified to be accurate. |
| 225 |  | 1.5 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 225 |  | -0.09 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 225 |  | 0.30 | verified (value seen earlier) | On \Ftest{} and the phantom, distance bands lie within about 1.5 mm of each other (rank correlation $-0.09$ to $+0.30$); |
| 225 |  | 0.16 | verified (value seen earlier) | on \Ftwo{}, the error grows with distance ($+0.16$ to $+0.65$), also inside the volume, where the camera sees views its room scan did not cover. |
| 225 |  | 0.65 | verified (value seen earlier) | on \Ftwo{}, the error grows with distance ($+0.16$ to $+0.65$), also inside the volume, where the camera sees views its room scan did not cover. |
| 225 |  | 0.95 | verified with its set/sweep | It has three panels (F1-test, F2, phantom) showing the median and interquartile range per 50 mm band, frame counts in grey, and a line at 0.95 m. |
| 225 |  | 13.93 | verified (value seen earlier) | - **G3:** 4 known differences: B8, D4, D5, and 13.93 → 13.89. |
| 225 |  | 13.89 | verified (value seen earlier) | - **G3:** 4 known differences: B8, D4, D5, and 13.93 → 13.89. |
| 228 | 2026-12-11T19:28 | -0.39 | verified (value seen earlier) | **`main.tex` doesn't have the new figure blocks yet.** `paper/main.tex` has no `\IfFileExists` and no "−0.39 to +2.17". |
| 228 | 2026-12-11T19:28 | 2.17 | verified (value seen earlier) | **`main.tex` doesn't have the new figure blocks yet.** `paper/main.tex` has no `\IfFileExists` and no "−0.39 to +2.17". |
| 228 | 2026-12-11T19:28 | 2.17 | verified (value seen earlier) | - **The table values are right.** Every number matches Table III or the two-decimal values (for example, map error 2.17 is A8 = 2.1658; |
| 228 | 2026-12-11T19:28 | 2.1658 | verified (value seen earlier) | - **The table values are right.** Every number matches Table III or the two-decimal values (for example, map error 2.17 is A8 = 2.1658; |
| 228 | 2026-12-11T19:28 | 2.2 | verified (value seen earlier) | Table III prints it rounded as 2.2). |
| 228 | 2026-12-11T19:28 | 4.82 | verified (value seen earlier) | The F2 map errors 4.82, 2.99 and 3.36 are in `two_decimals.json`. |
| 228 | 2026-12-11T19:28 | 2.99 | verified (value seen earlier) | The F2 map errors 4.82, 2.99 and 3.36 are in `two_decimals.json`. |
| 228 | 2026-12-11T19:28 | 3.36 | verified (value seen earlier) | The F2 map errors 4.82, 2.99 and 3.36 are in `two_decimals.json`. |
| 228 | 2026-12-11T19:28 | 0.38 | verified with its set/sweep | - **Panel (b) is unclear about F1-test.** F1-test has coverage of at least 90 %, which would add a 9th difference of +0.38 (2.34 − 1.96), but the doc lists only 8. |
| 228 | 2026-12-11T19:28 | 2.34 | verified with its set/sweep | - **Panel (b) is unclear about F1-test.** F1-test has coverage of at least 90 %, which would add a 9th difference of +0.38 (2.34 − 1.96), but the doc lists only 8. |
| 228 | 2026-12-11T19:28 | 1.96 | verified with its set/sweep | - **Panel (b) is unclear about F1-test.** F1-test has coverage of at least 90 %, which would add a 9th difference of +0.38 (2.34 − 1.96), but the doc lists only 8. |
| 228 | 2026-12-11T19:28 | 0.38 | verified (value seen earlier) | Either say "(b) phantom maps only", or add +0.38. |
| 228 | 2026-12-11T19:28 | -0.39 | verified (value seen earlier) | The range stays −0.39 to +2.17 either way. |
| 228 | 2026-12-11T19:28 | 2.17 | verified (value seen earlier) | The range stays −0.39 to +2.17 either way. |
| 228 | 2026-12-11T19:28 | 131.92 | verified with its set/sweep | - **The sweeps and numbers are right.** In P-rearr1 at 30 %, ORB-SLAM3's worst sweep is run-512 at 131.92 mm. |
| 228 | 2026-12-11T19:28 | 7.46 | verified (value seen earlier) | The proposed system's error on the same sweep is 7.46 mm, which is also its own worst sweep. |
| 228 | 2026-12-11T19:28 | 1.58 | verified with its set/sweep | - **There is no single median sweep.** With 8 sweeps, the two middle ones are run-511 (1.58 mm) and run-510 (1.73 mm). |
| 228 | 2026-12-11T19:28 | 1.73 | verified with its set/sweep | - **There is no single median sweep.** With 8 sweeps, the two middle ones are run-511 (1.58 mm) and run-510 (1.73 mm). |
| 228 | 2026-12-11T19:28 | 131.92 | verified (value seen earlier) | I'd change the rule to: "compute per-frame errors from the stored poses with `scr_anchor.us_errors`, and fail if the per-sweep medians don't reproduce 131.92 and 7.46." - **The "tracked" ticks would show nothing.** ORB-SLAM3 has a pose for  |
| 228 | 2026-12-11T19:28 | 7.46 | verified (value seen earlier) | I'd change the rule to: "compute per-frame errors from the stored poses with `scr_anchor.us_errors`, and fail if the per-sweep medians don't reproduce 131.92 and 7.46." - **The "tracked" ticks would show nothing.** ORB-SLAM3 has a pose for  |
| 228 | 2026-12-11T19:28 | 81.59 | verified with its set/sweep | - The highest ORB-SLAM3 value is 81.59 mm, on F2-arm sweep 2, where the proposed system gives 6.97 mm. |
| 228 | 2026-12-11T19:28 | 6.97 | verified with its set/sweep | - The highest ORB-SLAM3 value is 81.59 mm, on F2-arm sweep 2, where the proposed system gives 6.97 mm. |
| 228 | 2026-12-11T19:28 | 2.34 | verified with its set/sweep | - The proposed system's means are 2.34 (F1-test), 7.92 (F2) and 3.56 (phantom). |
| 228 | 2026-12-11T19:28 | 7.92 | verified with its set/sweep | - The proposed system's means are 2.34 (F1-test), 7.92 (F2) and 3.56 (phantom). |
| 228 | 2026-12-11T19:28 | 3.56 | verified with its set/sweep | - The proposed system's means are 2.34 (F1-test), 7.92 (F2) and 3.56 (phantom). |
| 229 | 2026-12-11T19:30 | -0.39 | verified (value seen earlier) | 473 now says "differed … by −0.39 to +2.17 mm". |
| 229 | 2026-12-11T19:30 | 2.17 | verified (value seen earlier) | 473 now says "differed … by −0.39 to +2.17 mm". |
| 229 | 2026-12-11T19:30 | 7.16 | verified (value seen earlier) | The new figure is 7.16 in wide (two columns), so the block also needs `figure*` instead of `figure`. |
| 229 | 2026-12-11T19:30 | 1.58 | verified with its set/sweep | The two middle ORB-SLAM3 sweeps are run-511 (1.58 mm) and run-510 (1.73 mm). |
| 229 | 2026-12-11T19:30 | 1.73 | verified with its set/sweep | The two middle ORB-SLAM3 sweeps are run-511 (1.58 mm) and run-510 (1.73 mm). |
| 229 | 2026-12-11T19:30 | 131.92 | verified (value seen earlier) | fail if the per-sweep medians don't come out as 131.92 and 7.46". |
| 229 | 2026-12-11T19:30 | 7.46 | verified (value seen earlier) | fail if the per-sweep medians don't come out as 131.92 and 7.46". |
| 229 | 2026-12-11T19:30 | 0.38 | verified (value seen earlier) | Include it in (b): it adds a +0.38 difference, which is inside −0.39 to +2.17, so the text stays right. |
| 229 | 2026-12-11T19:30 | -0.39 | verified (value seen earlier) | Include it in (b): it adds a +0.38 difference, which is inside −0.39 to +2.17, so the text stays right. |
| 229 | 2026-12-11T19:30 | 2.17 | verified (value seen earlier) | Include it in (b): it adds a +0.38 difference, which is inside −0.39 to +2.17, so the text stays right. |
| 230 | 2026-12-11T19:30 | 131.92 | verified (value seen earlier) | A** computes per-frame errors from the stored poses and checks that they give 131.92 and 7.46; |
| 230 | 2026-12-11T19:30 | 7.46 | verified (value seen earlier) | A** computes per-frame errors from the stored poses and checks that they give 131.92 and 7.46; |
| 237 | 2026-12-11T19:35 | 131.92 | verified (value seen earlier) | B numbers reproduce from the stored runs, and that the stored occlusion poses give 131.92 / 7.46 mm. |
| 237 | 2026-12-11T19:35 | 7.46 | verified (value seen earlier) | B numbers reproduce from the stored runs, and that the stored occlusion poses give 131.92 / 7.46 mm. |
| 237 | 2026-12-11T19:35 | 81.59 | verified (value seen earlier) | - It checks the 63 sweeps, the 51 and 49 below the diagonal, the 81.59 / 6.97 mm outlier, and the set means 2.34 / 7.92 / 3.56. |
| 237 | 2026-12-11T19:35 | 6.97 | verified (value seen earlier) | - It checks the 63 sweeps, the 51 and 49 below the diagonal, the 81.59 / 6.97 mm outlier, and the set means 2.34 / 7.92 / 3.56. |
| 237 | 2026-12-11T19:35 | 2.34 | verified (value seen earlier) | - It checks the 63 sweeps, the 51 and 49 below the diagonal, the 81.59 / 6.97 mm outlier, and the set means 2.34 / 7.92 / 3.56. |
| 237 | 2026-12-11T19:35 | 7.92 | verified (value seen earlier) | - It checks the 63 sweeps, the 51 and 49 below the diagonal, the 81.59 / 6.97 mm outlier, and the set means 2.34 / 7.92 / 3.56. |
| 237 | 2026-12-11T19:35 | 3.56 | verified (value seen earlier) | - It checks the 63 sweeps, the 51 and 49 below the diagonal, the 81.59 / 6.97 mm outlier, and the set means 2.34 / 7.92 / 3.56. |
| 237 | 2026-12-11T19:35 | 131.92 | verified (value seen earlier) | It first checks that they give back the stored per-sweep medians for all 8 sweeps, and that the worst sweep is 131.92 mm, with 7.46 mm for the proposed system. |
| 237 | 2026-12-11T19:35 | 7.46 | verified (value seen earlier) | It first checks that they give back the stored per-sweep medians for all 8 sweeps, and that the worst sweep is 131.92 mm, with 7.46 mm for the proposed system. |
| 237 | 2026-12-11T19:35 | 6.5 | verified (value seen earlier) | - The thumbnails are one frame at 6.5 s, with the 30 % and 60 % occluder drawn by `occlusion.occlude`. |
| 237 | 2026-12-11T19:35 | 0.38 | verified with its set/sweep | - Panel (b) includes F1-test (+0.38). |
| 237 | 2026-12-11T19:35 | -0.39 | verified (value seen earlier) | The check is that the 8 phantom differences match `figure_rework.md` and that the overall range is −0.39 to +2.17. |
| 237 | 2026-12-11T19:35 | 2.17 | verified (value seen earlier) | The check is that the 8 phantom differences match `figure_rework.md` and that the overall range is −0.39 to +2.17. |
| 238 | 2026-12-11T19:36 | 131.92 | verified (value seen earlier) | These include 131.92, 7.46, 51/49, 81.59, the Fig. |
| 238 | 2026-12-11T19:36 | 7.46 | verified (value seen earlier) | These include 131.92, 7.46, 51/49, 81.59, the Fig. |
| 238 | 2026-12-11T19:36 | 81.59 | verified (value seen earlier) | These include 131.92, 7.46, 51/49, 81.59, the Fig. |
| 238 | 2026-12-11T19:36 | 81.59 | verified (value seen earlier) | - the CSV gives 51, 49 and 81.59; |
| 238 | 2026-12-11T19:36 | 131.92 | verified (value seen earlier) | - recomputing from the stored poses gives 131.92 and 7.46. |
| 238 | 2026-12-11T19:36 | 7.46 | verified (value seen earlier) | - recomputing from the stored poses gives 131.92 and 7.46. |
| 238 | 2026-12-11T19:36 | 1.58 | verified with its set/sweep | - run-511 at 1.58 and run-510 at 1.73 come from `slam_eval.json`; |
| 238 | 2026-12-11T19:36 | 1.73 | verified with its set/sweep | - run-511 at 1.58 and run-510 at 1.73 come from `slam_eval.json`; |
| 238 | 2026-12-11T19:36 | 0.38 | verified (value seen earlier) | - +0.38 is 2.34 − 1.96. |
| 238 | 2026-12-11T19:36 | 2.34 | verified (value seen earlier) | - +0.38 is 2.34 − 1.96. |
| 238 | 2026-12-11T19:36 | 1.96 | verified (value seen earlier) | - +0.38 is 2.34 − 1.96. |
| 238 | 2026-12-11T19:36 | 6.5 | verified (value seen earlier) | - **Settings I chose** are not results: the thumbnail time (6.5 s), the axis limits, the label positions, and the 30 mm / 10° coverage thresholds. |
| 238 | 2026-12-11T19:36 | 4.43 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 11.48 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 10.60 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 17.05 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | -0.09 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 0.65 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | -0.23 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 0.65 | verified with its set/sweep | **A sentence I wrote last time that is wrong.** I just checked the G1 numbers in `supp_numbers.json`: - **Correct:** F2-arm 4.43 → 11.48 mm, F2-subj2 10.60 → 17.05 mm, ρ −0.09 to +0.65 for the headline runs, −0.23 to +0.65 for all runs. |
| 238 | 2026-12-11T19:36 | 1.5 | verified with its set/sweep | - **Wrong:** I said "on F1-test and the phantom, distance bands lie within about 1.5 mm". |
| 238 | 2026-12-11T19:36 | 2.7 | verified (value seen earlier) | That holds only for the phantom sets pooled together (2.7 → 4.0 mm). |
| 238 | 2026-12-11T19:36 | 4.0 | verified (value seen earlier) | That holds only for the phantom sets pooled together (2.7 → 4.0 mm). |
| 238 | 2026-12-11T19:36 | 4.59 | verified with its set/sweep | In one phantom run, P-empty, the bands range from 4.59 to 11.03 mm. |
| 238 | 2026-12-11T19:36 | 11.03 | verified with its set/sweep | In one phantom run, P-empty, the bands range from 4.59 to 11.03 mm. |
| 238 | 2026-12-11T19:36 | 1.5 | verified with its set/sweep | > "On F1-test and the pooled phantom sets, distance bands lie within about 1.5 mm (ρ −0.09 to +0.30), but within single runs (F2, P-empty) the error grows with distance, also inside the tracker volume." |
| 238 | 2026-12-11T19:36 | -0.09 | verified with its set/sweep | > "On F1-test and the pooled phantom sets, distance bands lie within about 1.5 mm (ρ −0.09 to +0.30), but within single runs (F2, P-empty) the error grows with distance, also inside the tracker volume." |
| 238 | 2026-12-11T19:36 | 0.30 | verified with its set/sweep | > "On F1-test and the pooled phantom sets, distance bands lie within about 1.5 mm (ρ −0.09 to +0.30), but within single runs (F2, P-empty) the error grows with distance, also inside the tracker volume." |
| 243 | 2026-12-11T19:37 | 3.3549 | see note - MADE UP: written without checking; stored value 3.3546 (corrected the same day) | My comment used two values I hadn't checked (3.3549 and 4.3150). |
| 243 | 2026-12-11T19:37 | 4.3150 | see note - MADE UP: written without checking; stored value 4.3163 (corrected the same day) | My comment used two values I hadn't checked (3.3549 and 4.3150). |
| 244 |  | 3.3549 | see note - MADE UP: written without checking; stored value 3.3546 (corrected the same day) | My comment used two values I hadn't checked (3.3549 and 4.3150). |
| 244 |  | 4.3150 | see note - MADE UP: written without checking; stored value 4.3163 (corrected the same day) | My comment used two values I hadn't checked (3.3549 and 4.3150). |
| 245 | 2026-12-11T19:37 | 0.01 | verified (value seen earlier) | Panel (b) differences (rounding).** Two of the eight differences come out 0.01 higher than `figure_rework.md` says: |
| 245 | 2026-12-11T19:37 | 3.3546 | verified (value seen earlier) | 3.3546 / |
| 245 | 2026-12-11T19:37 | 2.1658 | verified (value seen earlier) | 2.1658 / |
| 245 | 2026-12-11T19:37 | 1.19 | verified (value seen earlier) | +1.19 / |
| 245 | 2026-12-11T19:37 | 1.18 | verified (value seen earlier) | +1.18 / |
| 245 | 2026-12-11T19:37 | 5.8618 | verified (value seen earlier) | 5.8618 / |
| 245 | 2026-12-11T19:37 | 4.3163 | verified (value seen earlier) | 4.3163 / |
| 245 | 2026-12-11T19:37 | 1.55 | verified (value seen earlier) | +1.55 / |
| 245 | 2026-12-11T19:37 | 1.54 | verified (value seen earlier) | +1.54 / |
| 245 | 2026-12-11T19:37 | -0.39 | verified (value seen earlier) | The range −0.39 to +2.17, which is the only one of these numbers printed in `main.tex`, passes unchanged. |
| 245 | 2026-12-11T19:37 | 2.17 | verified (value seen earlier) | The range −0.39 to +2.17, which is the only one of these numbers printed in `main.tex`, passes unchanged. |
| 245 | 2026-12-11T19:37 | 0.01 | verified (value seen earlier) | The check now allows 0.01. |
| 245 | 2026-12-11T19:37 | 1.19 | verified (value seen earlier) | If the writing chat lists the individual differences anywhere, they should be +1.19 and +1.55. |
| 245 | 2026-12-11T19:37 | 1.55 | verified (value seen earlier) | If the writing chat lists the individual differences anywhere, they should be +1.19 and +1.55. |
| 245 | 2026-12-11T19:37 | 93.6 | verified with its set/sweep | F1-test coverage: "93–96 %" doesn't reproduce.** Computed the same way as the 11 phantom values that passed: - **Both scans together** (what the map uses): 93.6 %, which rounds to 94. |
| 245 | 2026-12-11T19:37 | 88.5 | verified (value seen earlier) | - **Each scan alone:** room-301 88.5 %, room-302 71.6 %. |
| 245 | 2026-12-11T19:37 | 71.6 | verified (value seen earlier) | - **Each scan alone:** room-301 88.5 %, room-302 71.6 %. |
| 245 | 2026-12-11T19:37 | 83.0 | verified (value seen earlier) | - **Per sweep:** 83.0 to 99.3 %. |
| 245 | 2026-12-11T19:37 | 99.3 | verified (value seen earlier) | - **Per sweep:** 83.0 to 99.3 %. |
| 245 | 2026-12-11T19:37 | 93.6 | verified with its set/sweep | The script now plots F1-test as one point at 93.6 %, with no bar, prints the value without checking it, and also prints the per-scan values. |
| 245 | 2026-12-11T19:37 | 3.3549 | see note - MADE UP: written without checking; stored value 3.3546 (corrected the same day) | One correction: in the code comment for item 1, I first wrote two full values (3.3549 and 4.3150) without checking them. |
| 245 | 2026-12-11T19:37 | 4.3150 | see note - MADE UP: written without checking; stored value 4.3163 (corrected the same day) | One correction: in the code comment for item 1, I first wrote two full values (3.3549 and 4.3150) without checking them. |
| 245 | 2026-12-11T19:37 | 3.3546 | verified (value seen earlier) | I've replaced them with the stored values (3.3546 and 4.3163). |
| 245 | 2026-12-11T19:37 | 4.3163 | verified (value seen earlier) | I've replaced them with the stored values (3.3546 and 4.3163). |
| 252 | 2026-12-11T19:38 | 99.8 | verified (value seen earlier) | A failed on one check: ORB-SLAM3 has a pose for 99.8–99.9 % of frames, not 100 %. |
| 252 | 2026-12-11T19:38 | 99.9 | verified (value seen earlier) | A failed on one check: ORB-SLAM3 has a pose for 99.8–99.9 % of frames, not 100 %. |
| 253 |  | 99.8 | verified (value seen earlier) | A failed on one check: ORB-SLAM3 has a pose for 99.8–99.9 % of frames, not 100 %. |
| 253 |  | 99.9 | verified (value seen earlier) | A failed on one check: ORB-SLAM3 has a pose for 99.8–99.9 % of frames, not 100 %. |
| 258 | 2026-12-11T19:39 | 5.8 | verified with its set/sweep | - **F2 coverage:** F2-new 5.8 %, F2-small 11.6 %, F2-large 0.0 %, F2-subj2 0.0 %, F2-arm 13.8 %. |
| 258 | 2026-12-11T19:39 | 11.6 | verified with its set/sweep | - **F2 coverage:** F2-new 5.8 %, F2-small 11.6 %, F2-large 0.0 %, F2-subj2 0.0 %, F2-arm 13.8 %. |
| 258 | 2026-12-11T19:39 | 0.0 | verified with its set/sweep | - **F2 coverage:** F2-new 5.8 %, F2-small 11.6 %, F2-large 0.0 %, F2-subj2 0.0 %, F2-arm 13.8 %. |
| 258 | 2026-12-11T19:39 | 0.0 | verified with its set/sweep | - **F2 coverage:** F2-new 5.8 %, F2-small 11.6 %, F2-large 0.0 %, F2-subj2 0.0 %, F2-arm 13.8 %. |
| 258 | 2026-12-11T19:39 | 13.8 | verified with its set/sweep | - **F2 coverage:** F2-new 5.8 %, F2-small 11.6 %, F2-large 0.0 %, F2-subj2 0.0 %, F2-arm 13.8 %. |
| 258 | 2026-12-11T19:39 | 93.6 | verified with its set/sweep | - **F1-test coverage:** 93.6 % with both scans (88.5 % and 71.6 % per scan), so Tables I, II and S2 should print **94**, not "93–96". |
| 258 | 2026-12-11T19:39 | 88.5 | verified with its set/sweep | - **F1-test coverage:** 93.6 % with both scans (88.5 % and 71.6 % per scan), so Tables I, II and S2 should print **94**, not "93–96". |
| 258 | 2026-12-11T19:39 | 71.6 | verified with its set/sweep | - **F1-test coverage:** 93.6 % with both scans (88.5 % and 71.6 % per scan), so Tables I, II and S2 should print **94**, not "93–96". |
| 258 | 2026-12-11T19:39 | -0.39 | verified (value seen earlier) | - **Panel (b):** 9 maps, from −0.39 to +2.17 mm, which agrees with the text. |
| 258 | 2026-12-11T19:39 | 2.17 | verified (value seen earlier) | - **Panel (b):** 9 maps, from −0.39 to +2.17 mm, which agrees with the text. |
| 258 | 2026-12-11T19:39 | 0.38 | verified with its set/sweep | F1-test adds +0.38; |
| 258 | 2026-12-11T19:39 | 1.19 | verified with its set/sweep | P-rearr1 generic gives +1.19 and P-empty exam-view +1.55. |
| 258 | 2026-12-11T19:39 | 1.55 | verified with its set/sweep | P-rearr1 generic gives +1.19 and P-empty exam-view +1.55. |
| 258 | 2026-12-11T19:39 | 131.92 | verified (value seen earlier) | A** (`fig_occlusion.md`): - Every per-sweep median reproduces, including 131.92 / 7.46 mm. |
| 258 | 2026-12-11T19:39 | 7.46 | verified (value seen earlier) | A** (`fig_occlusion.md`): - Every per-sweep median reproduces, including 131.92 / 7.46 mm. |
| 258 | 2026-12-11T19:39 | 1.58 | verified with its set/sweep | The median sweep is run-511 (1.58 mm), and the thumbnails are at t = 6.51 s with the occluder on. |
| 258 | 2026-12-11T19:39 | 6.51 | verified with its set/sweep | The median sweep is run-511 (1.58 mm), and the thumbnails are at t = 6.51 s with the occluder on. |
| 258 | 2026-12-11T19:39 | 99.8 | verified with its set/sweep | It got 99.8–99.9 % because each sweep's first frame has no pose (the first 4 in run-512). |
| 258 | 2026-12-11T19:39 | 99.9 | verified with its set/sweep | It got 99.8–99.9 % because each sweep's first frame has no pose (the first 4 in run-512). |
| 259 | 2026-12-11T19:39 | 3.3549 | see note - MADE UP: written without checking; stored value 3.3546 (corrected the same day) | **Made-up values in a code comment.** In `fig_coverage_error.py` I wrote that the unrounded values were 3.3549 and 4.3150 before checking them. |
| 259 | 2026-12-11T19:39 | 4.3150 | see note - MADE UP: written without checking; stored value 4.3163 (corrected the same day) | **Made-up values in a code comment.** In `fig_coverage_error.py` I wrote that the unrounded values were 3.3549 and 4.3150 before checking them. |
| 259 | 2026-12-11T19:39 | 3.3546 | verified (value seen earlier) | When I checked, the stored values were 3.3546 and 4.3163, and I corrected the comment. |
| 259 | 2026-12-11T19:39 | 4.3163 | verified (value seen earlier) | When I checked, the stored values were 3.3546 and 4.3163, and I corrected the comment. |
| 259 | 2026-12-11T19:39 | 1.5 | verified (value seen earlier) | **A claim the data doesn't support.** I wrote that on the phantom, "distance bands lie within about 1.5 mm" and proposed it as text for the paper. |
| 259 | 2026-12-11T19:39 | 4.59 | verified with its set/sweep | P-empty alone ranges from 4.59 to 11.03 mm. |
| 259 | 2026-12-11T19:39 | 11.03 | verified with its set/sweep | P-empty alone ranges from 4.59 to 11.03 mm. |
| 259 | 2026-12-11T19:39 | 1.18 | verified with its set/sweep | That's how the F1-test "93–96" and the +1.18 / +1.54 differences came to light. |
| 259 | 2026-12-11T19:39 | 1.54 | verified with its set/sweep | That's how the F1-test "93–96" and the +1.18 / +1.54 differences came to light. |
