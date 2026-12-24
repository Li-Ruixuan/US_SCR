"""
ORB-SLAM3 with the new camera correction (room-503, robust alignment): per-sweep absolute and shape error of
localisation only runs 1-3 and each image relocalised, on the 63 test sweeps (supplement CSV), plus Arm-F sweep 2
(run-426, run 1) and the 4-set forearm mean of the shape without it. Re-scoring of stored trajectories only, with
refit_step2.orb_score (reproduces the stored values with the stored correction, report_step2.md section C).

  python tools/paper/orb_new_persweep.py
  -> runs/paper_final/refit_correction/orb_new_persweep.csv, orb_new_persweep.md
"""

import csv
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refit_step2 as s2  # noqa: E402

NAME = {"3XX": "Ref-F1", "4XXA": "Ref-F2", "4XXB": "Rearr-F1", "4XXC": "Rearr-F2", "4XXD": "second volunteer",
        "4XXE": "Arm-F", "5XXA-exam": "Ref-P", "5XXB-exam": "Rearr-P1", "5XXC-exam": "Rearr-P2", "5XXD-exam": "Arm-P",
        "5XXE-exam": "Empty-P"}
MODES = [("loc", "localisation only, run 1"), ("loc-r2", "localisation only, run 2"),
         ("loc-r3", "localisation only, run 3"), ("reloc", "each image relocalised")]


def main():
    X = np.asarray(json.load(open(s2.NEW_ORB_X))["cam_calib"], float)
    rows, res = [], {}
    for sp in tqdm(s2.ORB_SPLITS, desc="splits", file=sys.stdout):
        for m, lab in MODES:
            f = s2.orb_folder(f"slam-{sp}-{m}")
            cur = {k: v["us_median"] for k, v in json.load(open(f / "slam_eval.json"))["sweeps"].items()}
            new = s2.orb_score(f, X, robust=True)
            res[(sp, m)] = new
            for sw in sorted(new):
                a, sh, p10 = new[sw]
                rows.append(dict(set=NAME[sp], folder=sp, mode=lab, run_folder=str(f.relative_to(s2.REPO)), sweep=sw,
                                 absolute_new=a, shape_new=sh, share_above_10mm_new=p10, absolute_current=cur.get(sw)))
    out = s2.OUT / "orb_new_persweep.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    a, sh, p10 = res[("4XXE", "loc")]["run-426"]
    L = ["# ORB-SLAM3, new correction (room-503) and robust alignment (tools/paper/orb_new_persweep.py)", "",
         f"Arm-F sweep 2 (run-426), localisation only run 1: absolute {a:.2f} mm, **shape {sh:.2f} mm**, "
         f"{p10:.0f} % of the images above 10 mm.", "",
         "Forearm mean over 4 sets (Ref-F2, Rearr-F1, Rearr-F2 + second volunteer merged, Arm-F), mean of the set means "
         "± SD between them, localisation only run 1:", ""]
    for drop in (False, True):
        sets_a, sets_s = [], []
        for grp in (["4XXA"], ["4XXB"], ["4XXC", "4XXD"], ["4XXE"]):
            v = [x for sp in grp for k, x in res[(sp, "loc")].items() if not (drop and sp == "4XXE" and k == "run-426")]
            sets_a.append(s2.stats([x[0] for x in v])[0])
            sets_s.append(s2.stats([x[1] for x in v])[0])
        L.append(f"- {'without' if drop else 'with'} run-426: absolute {np.mean(sets_a):.2f} ± {np.std(sets_a, ddof=1):.2f}, "
                 f"shape {np.mean(sets_s):.2f} ± {np.std(sets_s, ddof=1):.2f}")
    L += ["", f"Per-sweep CSV (63 sweeps x 4 runs/modes, absolute and shape, new; absolute current for comparison): "
          f"`{out.relative_to(s2.REPO)}`"]
    (s2.OUT / "orb_new_persweep.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
