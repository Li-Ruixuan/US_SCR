"""
Fig. B (new): ORB-SLAM3 is lower on most sweeps, but not on all (figure_rework.md, Fig. B).

One point per test sweep (63): x = absolute error of the proposed system, y = ORB-SLAM3 (filled: each frame
relocalised; open: localisation only, run 1), log-log, diagonal y = x. Read only:
runs/paper_final/numbers/persweep_orbslam.csv (2 s smoothing; columns ours, reloc, loc).

  python tools/paper/fig_paired.py --out paper
"""

import argparse
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle import RED, SINGLE, R, Checks, save, style  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

CSV = R / "paper_final" / "numbers" / "persweep_orbslam.csv"
EXPECT = dict(n=63, below_reloc=51, below_loc=49, max_loc="81.59", outlier=("F2-arm", "2", "81.59", "6.97"),
              mean_f1="2.34", mean_f2="7.92", mean_ph="3.56")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="paper", help="folder of the PDF (main.tex reads it from paper/)")
    ap.add_argument("--force", action="store_true", help="write the PDF even if a check failed")
    args = ap.parse_args()
    ck = Checks("fig_paired")
    rows = list(csv.DictReader(open(CSV)))
    ours = np.array([float(r["ours"]) for r in rows])
    reloc = np.array([float(r["reloc"]) for r in rows])
    loc = np.array([float(r["loc"]) for r in rows])
    ck.say(f"{CSV.relative_to(R.parent)}: {len(rows)} sweeps")
    ck.true("number of sweeps", len(rows) == EXPECT["n"], f"{len(rows)}")
    ck.true("below the diagonal, each frame relocalised", int((reloc < ours).sum()) == EXPECT["below_reloc"],
            f"{int((reloc < ours).sum())} of {len(rows)} (expected {EXPECT['below_reloc']})")
    ck.true("below the diagonal, localisation only (run 1)", int((loc < ours).sum()) == EXPECT["below_loc"],
            f"{int((loc < ours).sum())} of {len(rows)} (expected {EXPECT['below_loc']})")
    k = int(np.argmax(loc))
    ck.eq("maximum ORB-SLAM3 value (localisation only)", loc[k], EXPECT["max_loc"])
    ck.true("it is F2-arm sweep 2", (rows[k]["set"], rows[k]["sweep"]) == EXPECT["outlier"][:2],
            f"{rows[k]['set']} sweep {rows[k]['sweep']}")
    ck.eq("proposed system on that sweep", ours[k], EXPECT["outlier"][3])
    ck.say(f"  maximum with each frame relocalised: {reloc.max():.2f} mm")

    sets = sorted({r["set"] for r in rows})
    sm = {s: float(np.mean([o for o, r in zip(ours, rows) if r["set"] == s])) for s in sets}
    ck.say("  proposed system, mean per set: " + ", ".join(f"{s} {v:.2f}" for s, v in sm.items()))
    ck.eq("proposed, F1-test", sm["F1-test"], EXPECT["mean_f1"])
    ck.eq("proposed, F2 (mean of 5 sets)", np.mean([v for s, v in sm.items() if s.startswith("F2")]), EXPECT["mean_f2"])
    ck.eq("proposed, phantom (mean of 5 sets)", np.mean([v for s, v in sm.items() if s.startswith("P-")]),
          EXPECT["mean_ph"])
    above = [f"{r['set']} sweep {r['sweep']} ({o:.2f} vs. {b:.2f})" for r, o, b in zip(rows, ours, reloc) if b >= o]
    ck.say("  sweeps where relocalised ORB-SLAM3 is not lower: " + "; ".join(above))

    # ------------------------------------------------------------------------------------------- figure
    style()
    fig, ax = plt.subplots(figsize=(SINGLE, 3.2))
    lo, hi = 0.5, 150
    ax.plot([lo, hi], [lo, hi], "k--", lw=0.7, zorder=1)
    ax.plot(ours, reloc, "o", ms=3.6, color=RED, mec=RED, mew=0.7, zorder=3, alpha=0.9)
    ax.plot(ours, loc, "o", ms=3.6, mfc="white", mec=RED, mew=0.7, zorder=2)
    ax.annotate(f"F2-arm, sweep 2\n({loc[k]:.2f} vs. {ours[k]:.2f} mm)", (ours[k], loc[k]), xytext=(0.6, 60), ha="left",
                fontsize=6.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.5, color="#555555"))
    ax.text(130, 12, "ORB-SLAM3 lower", fontsize=6.5, ha="right", va="top", color="#333333")
    ax.text(0.6, 25, "proposed lower", fontsize=6.5, ha="left", va="bottom", color="#333333")
    ax.set(xscale="log", yscale="log", xlim=(lo, hi), ylim=(lo, hi), aspect="equal",
           xlabel="Proposed system, absolute error (mm)", ylabel="ORB-SLAM3, absolute error (mm)")
    ax.legend(handles=[Line2D([], [], marker="o", ls="none", color=RED, ms=3.6, label="each frame relocalised"),
                       Line2D([], [], marker="o", ls="none", mfc="white", mec=RED, ms=3.6,
                              label="localisation only (run 1)")],
              loc="lower right", handletextpad=0.2)
    ax.set_axisbelow(True)
    ax.grid(True, which="major", color="#eeeeee", lw=0.5)
    save(fig, args.out, "fig_paired.pdf", ck, args.force)


if __name__ == "__main__":
    main()
