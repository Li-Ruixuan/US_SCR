"""
gate_and_orb.md: (1) inlier-gate sensitivity, (2) ORB-SLAM3 shape of Arm-F run-426 and the forearm shape mean,
(3) ORB-SLAM3 per-sweep CSV (localisation only runs 1-3, each image relocalised, all occlusion runs), with the
room-503 correction and the robust alignment. Re-scoring of stored results only; nothing is re-run.

(1) stops: `scr_anchor.py track` keeps a pose only for images with >= 400 inliers (scr_anchor.py:622), so poses below
the gate are not stored and the no-gate / 200 rows cannot be computed without tracking again.
(2), (3): localisation and relocalisation values from runs/paper_final/refit_correction/orb_new_persweep.csv
(tools/paper/orb_new_persweep.py); occlusion runs scored here with the same function (refit_step2.orb_score).

  python tools/paper/gate_and_orb.py
  -> runs/paper_final/gate_and_orb.md, runs/paper_final/gate_and_orb_orbslam3_persweep.csv
"""

import csv
import glob
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refit_step2 as s2  # noqa: E402

REPO = s2.REPO
OUTMD = REPO / "runs/paper_final/gate_and_orb.md"
OUTCSV = REPO / "runs/paper_final/gate_and_orb_orbslam3_persweep.csv"
OCC = [(sp, oc, m) for sp in ("5XXB-exam", "5XXC-exam") for oc in ("occ30", "occ60") for m in ("loc", "reloc")]
SETNAME = {"5XXB-exam": "Rearr-P1", "5XXC-exam": "Rearr-P2"}


def gate_check():
    tot = below = with_pose = 0
    for f in glob.glob(str(REPO / "runs/track-v2map-*/poses.npz")) + glob.glob(str(REPO / "runs/repro/track-v2map-*/poses.npz")):
        z = np.load(f)
        for k in z.files:
            if k.endswith("_inl"):
                inl, T = z[k], z[k[:-4] + "_T"]
                m = inl < 400
                tot += len(inl)
                below += int(m.sum())
                with_pose += int(np.isfinite(T[m][:, 0, 0]).sum())
    return tot, below, with_pose


def main():
    L = ["# Inlier gate and ORB-SLAM3 (tools/paper/gate_and_orb.py)", "",
         "Room-503 correction and robust alignment for both systems; stored results only, nothing re-run.", ""]
    tot, below, with_pose = gate_check()
    L += ["## 1. Inlier gate: stopped", "",
          f"Poses below the gate of 400 are not stored: `scr_anchor.py track` keeps a pose only if the image has at "
          f"least the gate's inliers (`scr_anchor.py:622`, `if Tn is not None and k >= args.gate`). In the stored "
          f"tracks ({tot} images), {below} images have fewer than 400 inliers, and {with_pose} of them have a stored "
          "pose. Without a gate and with a gate of 200 the values cannot be computed without tracking again, so this "
          "item stops here as instructed. (A stricter gate, 600, could be computed from the stored inlier counts; "
          "not done, as the item stops.)", ""]

    rows = list(csv.DictReader(open(s2.OUT / "orb_new_persweep.csv")))
    X = np.asarray(json.load(open(s2.NEW_ORB_X))["cam_calib"], float)
    occ_rows = []
    for sp, oc, m in tqdm(OCC, desc="occlusion runs", file=sys.stdout):
        names = [f"slam-{sp}-{oc}-{m}"] + [Path(d).name for d in sorted(glob.glob(str(REPO / f"runs/slam-{sp}-{oc}-{m}-rep*")))]
        for name in names:
            f = s2.orb_folder(name)
            if "-rep" in name:
                d = json.load(open(f / ".done")) if (f / ".done").exists() else {}
                if d.get("status") != "COMPLETE" or not (f / "slam_eval.json").exists():
                    continue
            cur = {k: v["us_median"] for k, v in json.load(open(f / "slam_eval.json"))["sweeps"].items()}
            new = s2.orb_score(f, X, robust=True)
            lab = ("localisation only" if m == "loc" else "each image relocalised") + \
                  (f", {name.rsplit('-', 1)[1]}" if "-rep" in name else ", paper run")
            for sw in sorted(new):
                a, sh, p10 = new[sw]
                occ_rows.append(dict(set=SETNAME[sp], folder=f"{sp}-{oc}", mode=lab, run_folder=str(f.relative_to(REPO)),
                                     sweep=sw, absolute_new=f"{a:.4f}", shape_new=f"{sh:.4f}",
                                     share_above_10mm_new=f"{p10:.4f}", absolute_current=f"{cur.get(sw, float('nan')):.4f}"))
    allrows = rows + occ_rows
    with open(OUTCSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(allrows[0]))
        w.writeheader()
        w.writerows(allrows)

    # 2. Arm-F run-426 and the forearm shape mean, localisation only run 1
    loc1 = [r for r in rows if r["mode"] == "localisation only, run 1"]
    r426 = next(r for r in loc1 if r["folder"] == "4XXE" and r["sweep"] == "run-426")
    L += ["## 2. ORB-SLAM3, localisation only run 1: Arm-F sweep 2 and the forearm mean", "",
          f"Arm-F sweep 2 (run-426): absolute {float(r426['absolute_new']):.2f} mm, **shape {float(r426['shape_new']):.2f} mm**, "
          f"{float(r426['share_above_10mm_new']):.0f} % of the images above 10 mm.", "",
          "Forearm mean over 4 sets (Ref-F2, Rearr-F1, Rearr-F2 + second volunteer merged, Arm-F): mean of the set means "
          "± SD between them.", "", "| | absolute | shape |", "|---|---|---|"]
    for drop in (False, True):
        sa, ss = [], []
        for grp in (["4XXA"], ["4XXB"], ["4XXC", "4XXD"], ["4XXE"]):
            v = [r for r in loc1 if r["folder"] in grp and not (drop and r["folder"] == "4XXE" and r["sweep"] == "run-426")]
            sa.append(np.mean([float(r["absolute_new"]) for r in v]))
            ss.append(np.mean([float(r["shape_new"]) for r in v]))
        L.append(f"| {'without' if drop else 'with'} run-426 | {np.mean(sa):.2f} ± {np.std(sa, ddof=1):.2f} | "
                 f"{np.mean(ss):.2f} ± {np.std(ss, ddof=1):.2f} |")

    # 3. per-sweep CSV and a summary of the occlusion runs
    L += ["", "## 3. ORB-SLAM3 per-sweep CSV", "",
          f"`{OUTCSV.relative_to(REPO)}`: {len(rows)} rows for localisation only runs 1-3 and each image relocalised on "
          f"the 63 test sweeps, {len(occ_rows)} rows for the occlusion runs (paper runs and the complete repeats so far). "
          "Columns: set, folder, mode, run folder, sweep, absolute and shape error and share of images above 10 mm (new), "
          "absolute error (current).", "", "Occlusion runs, new (mean ± SD, worst sweep; shape mean):", "",
          "| Set | Occluder | Mode, run | absolute | worst | shape |", "|---|---|---|---|---|---|"]
    for key in dict.fromkeys((r["folder"], r["mode"]) for r in occ_rows):
        v = [r for r in occ_rows if (r["folder"], r["mode"]) == key]
        a = np.array([float(r["absolute_new"]) for r in v])
        sh = np.array([float(r["shape_new"]) for r in v])
        L.append(f"| {v[0]['set']} | {key[0].split('-')[-1].replace('occ', '')} % | {key[1]} | {np.nanmean(a):.2f} ± "
                 f"{np.nanstd(a, ddof=1):.2f} | {np.nanmax(a):.2f} | {np.nanmean(sh):.2f} |")
    OUTMD.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
