# fig_paired (tools/paper/fig_paired.py)

CHECK FAILED: none

```
runs/paper_final/numbers/persweep_orbslam.csv: 63 sweeps
  [ok] number of sweeps: 63
  [ok] below the diagonal, each frame relocalised: 51 of 63 (expected 51)
  [ok] below the diagonal, localisation only (run 1): 49 of 63 (expected 49)
  [ok] maximum ORB-SLAM3 value (localisation only): got 81.59, expected 81.59
  [ok] it is F2-arm sweep 2: F2-arm sweep 2
  [ok] proposed system on that sweep: got 6.97, expected 6.97
  maximum with each frame relocalised: 6.86 mm
  proposed system, mean per set: F1-test 2.34, F2-arm 7.07, F2-large 9.40, F2-new 5.04, F2-small 6.55, F2-subj2 11.54, P-empty 5.86, P-people 2.19, P-rearr1 4.41, P-rearr2 3.09, P-ref 2.26
  [ok] proposed, F1-test: got 2.34, expected 2.34
  [ok] proposed, F2 (mean of 5 sets): got 7.92, expected 7.92
  [ok] proposed, phantom (mean of 5 sets): got 3.56, expected 3.56
  sweeps where relocalised ORB-SLAM3 is not lower: F2-new sweep 1 (4.36 vs. 4.39); F2-new sweep 6 (2.82 vs. 5.53); F2-new sweep 7 (4.09 vs. 4.31); P-ref sweep 1 (2.24 vs. 2.92); P-ref sweep 2 (1.96 vs. 3.26); P-ref sweep 3 (2.22 vs. 3.40); P-ref sweep 4 (2.74 vs. 4.38); P-ref sweep 5 (2.78 vs. 4.09); P-ref sweep 6 (2.32 vs. 3.76); P-ref sweep 7 (2.20 vs. 5.45); P-ref sweep 8 (1.63 vs. 3.96); P-rearr2 sweep 6 (1.96 vs. 2.56)
```
