# ORB-SLAM3, new correction (room-503) and robust alignment (tools/paper/orb_new_persweep.py)

Arm-F sweep 2 (run-426), localisation only run 1: absolute 86.74 mm, **shape 22.99 mm**, 82 % of the images above 10 mm.

Forearm mean over 4 sets (Ref-F2, Rearr-F1, Rearr-F2 + second volunteer merged, Arm-F), mean of the set means ± SD between them, localisation only run 1:

- with run-426: absolute 7.81 ± 10.42, shape 2.92 ± 3.08
- without run-426: absolute 2.53 ± 0.23, shape 1.63 ± 0.53

Per-sweep CSV (63 sweeps x 4 runs/modes, absolute and shape, new; absolute current for comparison): `runs/paper_final/refit_correction/orb_new_persweep.csv`
