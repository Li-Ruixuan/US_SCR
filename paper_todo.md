# TBME paper: to do (status 25 Dec 2026)

Set names as in the paper (Table II). Full instructions for the coding session: `tasks_tomorrow.md` (sent in the chat, with `orb_slam3_repeats.md`). The numbers below are the task numbers in that file. ACE0 has its own file: `ace0_comparison.md`.

## Needed for the main paper
- [ ] 1. ORB-SLAM3 occlusion repeats: finish and score, then update Table VI, Sec. IV-C, V-D, Limitations and supplement Table S8
- [ ] 2. Inlier gate check: all sweeps localized again with the gate at 0, no training or mapping
- [ ] 3. Fig. 3 and Fig. 4 panels with the new correction (Fig. 3 a,b: run-314 instead of run-317)
- [ ] 5. Coverage check with the poses of the system instead of the tracker (Carlos, silent failure)
- [ ] 7A. Length measurement from stored poses (Carlos, clinical measure)
- [ ] ACE0 comparison, RGB-D version (`ace0_comparison.md`): pilot on room-503, then blocks A and B. After tasks 1 and 2
- [ ] Introduction, "Two gaps remain": correct the novelty claim and cite Bian et al., ICCV 2025 (ACE0 with measured depth exists). Also Sec. V-D, last paragraph. Independent of the ACE0 result

## Decide after the result
- [ ] 6. SCR as a check for ORB-SLAM3 (Carlos, "safety net")

## Supplement only
- [ ] 4. Section S8: tracker-distance figure and correlations

## Optional
- [ ] 7B. Length between two bone landmarks (needs manual marking)
- [ ] 8. Rearr-P2, exam-view scan, without loop closures
- [ ] ACE0 block C: generic phantom scans

## Carlos's comments of 14 Dec on the Discussion
- [x] Li et al. as domain shift: in main.tex
- [x] Own silent failure stated openly: in main.tex, evidence from task 5 open
- [x] Workflow paragraph: in main.tex
- [ ] Safety net: task 6
- [ ] Clinical measure: task 7
