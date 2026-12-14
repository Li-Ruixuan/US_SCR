"""
Fig. A (new): under occlusion the proposed system stays bounded, whereas ORB-SLAM3 fails on single sweeps while
reporting tracking (figure_rework.md, Fig. A).

P-rearr1 sweeps with the 30 % synthetic occluder (occlusion.py: band over 30 % of the width, 3 s every 10 s from
5 s on, alternating left and right). Read only:
  proposed   runs/track-v2map-5XXB-exam-occ30/poses/fold0_<sweep>_scr-track.json  (2 s smoothing)
  ORB-SLAM3  runs/paper_final/slam-5XXB-exam-occ30-loc/poses/fold0_<sweep>_orbslam3.json (localisation only,
             single run, 2 s smoothing)
Per-frame errors are not stored; they are computed from the stored predicted and Polaris poses of the US image,
as the evaluation does (scr_anchor.us_errors: mean distance of the 5 US-image points). Check: the per-sweep
medians reproduce scr_track.json and slam_eval.json (proposed on every 2nd row, as tracked; ORB-SLAM3 on every row).
No pose is estimated here.

(a) one frame of the worst sweep with the 30 % and the 60 % occluder (occlusion.occlude on the recorded RGB);
(b) error over time of the sweep with the largest ORB-SLAM3 error (must be 131.92 mm);
(c) the same for the median ORB-SLAM3 sweep (8 sweeps: the lower of the two middle ones).

  python tools/paper/fig_occlusion.py --out paper                   # single column (figure_compact.md), default
  python tools/paper/fig_occlusion.py --out paper --layout wide     # the old figure* layout
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle import BLUE, DOUBLE, GREY, RED, REPO, R, Checks, save, style  # noqa: E402

sys.path.insert(0, str(REPO))
import occlusion  # noqa: E402
from scr_anchor import US_PX  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402

TRACK = "track-v2map-5XXB-exam-occ30"
SLAM = "paper_final/slam-5XXB-exam-occ30-loc"
WORST_ORB, WORST_OURS = "131.92", "7.46"
THUMB_T = 6.5                                    # s into the sweep: middle of the first occluder event (5-8 s)


def frame_errors(path):
    """(t_rel s, error mm, tracked) per frame of a poses JSON, in the stored order; t from the sweep's first row."""
    d = json.load(open(path))
    S = np.asarray(d["S_us_px_to_mm"], float)
    Q = S @ np.stack([US_PX[:, 0], US_PX[:, 1], np.zeros(5), np.ones(5)])
    F = d["frames"]
    Tp = np.array([f["T_world_us_pred"] for f in F], float)
    Tg = np.array([f["T_world_us_gt"] for f in F], float)
    e = np.linalg.norm((Tp @ Q - Tg @ Q)[:, :3], axis=1).mean(1)
    rows = list(csv.DictReader(open(Path(d["root"]) / d["run"] / "frames.csv")))
    t0 = float(rows[0]["timestamp"])                                     # occluder clock: frames.csv row 0
    t = np.array([f["t"] for f in F]) - t0
    return dict(t=t, e=e, row=np.array([f["row"] for f in F]), rgb=[f["rgb"] for f in F], root=d["root"],
                run=d["run"], seg=np.array([f["segment"] for f in F]))


def orb_tracked(sweep):
    """For the sweep frames given to ORB-SLAM3 (as slam_baseline.py): (share with a pose in its trajectory, %,
    frames without a pose before its first pose, frames without a pose after it). None if the files are missing."""
    a = json.load(open(R / SLAM / "slam_eval.json"))["args"]
    idx, traj = REPO / a["seq"] / "index.csv", REPO / a["traj"]
    if not idx.exists() or not traj.exists():
        return None
    have = set()
    for line in open(traj):
        v = line.split()
        if len(v) == 8 and not line.startswith("#"):
            have.add(f"{float(v[0]):.6f}")
    got = [t in have for t, name, _ in list(csv.reader(open(idx)))[1:] if name == sweep]
    if not got or not any(got):
        return None
    first = got.index(True)
    return 100.0 * sum(got) / len(got), first, got[first:].count(False)


def windows(t_end, frac=0.3, dur=3.0, period=10.0):
    out, s = [], period / 2
    while s < t_end:
        out.append((s, min(s + dur, t_end)))
        s += period
    return out


def thumbnail(w, occ, ck):
    """Frame of the worst sweep nearest THUMB_T with the 30 % and the 60 % occluder drawn (checked)."""
    import cv2
    k = int(np.argmin(np.abs(w["t"] - THUMB_T)))
    img = cv2.cvtColor(cv2.imread(str(Path(w["root"]) / w["run"] / w["rgb"][k])), cv2.COLOR_BGR2RGB)
    ck.say(f"\n(a) thumbnails: {w['rgb'][k]}, t = {w['t'][k]:.2f} s")
    out = []
    for frac in (0.3, 0.6):
        im = img.astype(np.float32) / 255
        ck.true(f"(a) occluder on at t = {w['t'][k]:.2f} s ({frac:.0%})",
                occlusion.occlude(im, None, w["t"][k], frac, occ[1], occ[2], 0))
        x0, x1 = occlusion.occluder_window(w["t"][k], frac, occ[1], occ[2])
        band = (im != img.astype(np.float32) / 255).any(2).any(0)          # columns the occluder changed
        ck.true(f"(a) {frac:.0%} band: {band.sum()} of {img.shape[1]} px", abs(band.sum() - frac * img.shape[1]) <= 2,
                f"window {x0:.2f}-{x1:.2f} of the width, {100 * band.sum() / img.shape[1]:.1f} % drawn")
        out.append((frac, np.clip(im, 0, 1)))
    return out


def compact(data, worst, med, occ, ck, args):
    """Single column (figure_compact.md): (a) both thumbnails and the legend in one row; (b) and (c) stacked,
    sharing the time axis and the log error axis."""
    from matplotlib.patches import Patch
    W_CM, H_MAX_CM = 8.9, 7.0
    fig = plt.figure(figsize=(W_CM / 2.54, 6.6 / 2.54))
    gs = fig.add_gridspec(3, 1, height_ratios=[0.95, 1, 1], hspace=0.42)
    top = gs[0].subgridspec(1, 3, width_ratios=[1, 1, 0.95], wspace=0.08)
    ck.say(f"(a) sweep {data[worst]['i']} ({worst})")
    for c, (frac, im) in enumerate(thumbnail(data[worst]["o"], occ, ck)):
        a = fig.add_subplot(top[0, c])
        a.imshow(im, interpolation="antialiased")
        a.set_xticks([]), a.set_yticks([])
        for s in a.spines.values():
            s.set_visible(False)
        a.set_xlabel(f"{frac:.0%} occluded", fontsize=6.5, labelpad=1.5)
        if c == 0:
            a.set_title("(a)", loc="left", fontweight="bold", fontsize=7, pad=2)
    lg = fig.add_subplot(top[0, 2])
    lg.axis("off")

    t_end = max(max(data[s]["o"]["t"].max(), data[s]["b"]["t"].max()) for s in (worst, med))
    axes = []
    for r, (sw, lab) in enumerate([(worst, "(b) largest ORB-SLAM3 error"), (med, "(c) median ORB-SLAM3 error")], 1):
        d = data[sw]
        ax = fig.add_subplot(gs[r], sharex=axes[0] if axes else None, sharey=axes[0] if axes else None)
        axes.append(ax)
        te = max(d["o"]["t"].max(), d["b"]["t"].max())
        for a0, a1 in windows(te, *occ):
            ax.axvspan(a0, a1, color="#dddddd", lw=0, zorder=0)
        for key, col, name in (("o", BLUE, "proposed"), ("b", RED, "ORB-SLAM3,\nlocalisation only")):
            f = d[key]
            for s in np.unique(f["seg"]):                               # no line across Polaris gaps
                m = f["seg"] == s
                ax.plot(f["t"][m], f["e"][m], color=col, lw=0.7, label=name if s == f["seg"].min() else None,
                        zorder=2)
        ax.set_yscale("log")
        ax.set_ylabel("Error (mm)", fontsize=7, labelpad=1)
        ax.set_title(f"{lab}, sweep {d['i']}", loc="left", fontsize=7, pad=2)
        ax.yaxis.grid(True, which="major", color="#eeeeee", lw=0.5, zorder=0)
        ax.set_axisbelow(True)
        ck.say(f"({'bc'[r - 1]}) sweep {d['i']} ({sw}): median ORB-SLAM3 {d['mb']:.2f} vs. proposed {d['mo']:.2f} mm "
               f"(caption), {te:.1f} s")
    axes[0].set_xlim(0, t_end)
    plt.setp(axes[0].get_xticklabels(), visible=False)
    axes[1].set_xlabel("Time (s)", fontsize=7, labelpad=1)
    lo = min(np.nanmin(d[x]["e"]) for d in (data[worst], data[med]) for x in "ob")
    hi = max(np.nanmax(d[x]["e"]) for d in (data[worst], data[med]) for x in "ob")
    axes[0].set_ylim(max(0.1, lo * 0.7), hi * 1.6)
    ck.say(f"(b, c) y range {lo:.2f}-{hi:.2f} mm (log axis), x 0-{t_end:.1f} s")
    h, l = axes[0].get_legend_handles_labels()
    lg.legend(h + [Patch(color="#dddddd", lw=0)], l + ["occluder on"], loc="center left", fontsize=6.5,
              handlelength=1.4, borderaxespad=0, labelspacing=0.5)

    fig.canvas.draw()
    bb = fig.get_tightbbox(fig.canvas.get_renderer())
    w_cm, h_cm = (bb.width + 0.04) * 2.54, (bb.height + 0.04) * 2.54           # + pad_inches on both sides
    ck.say(f"\nsize after the tight crop: {w_cm:.2f} x {h_cm:.2f} cm")
    ck.true(f"width at most {W_CM} cm", w_cm <= W_CM + 0.05, f"{w_cm:.2f} cm")
    ck.true(f"height at most {H_MAX_CM} cm", h_cm <= H_MAX_CM, f"{h_cm:.2f} cm")
    sizes = [t.get_fontsize() for t in fig.findobj(plt.Text) if t.get_text().strip() and t.get_visible()]
    ck.true("smallest font at least 6 pt (printed at 100 %)", min(sizes) >= 6, f"{min(sizes):.1f} pt")
    save(fig, args.out, "fig_occlusion.pdf", ck, args.force)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="paper", help="folder of the PDF (main.tex reads it from paper/)")
    ap.add_argument("--force", action="store_true", help="write the PDF even if a check failed")
    ap.add_argument("--layout", choices=("compact", "wide"), default="compact",
                    help="compact: single column, 8.9 cm x at most 7 cm (figure_compact.md); wide: the old figure*")
    args = ap.parse_args()
    ck = Checks("fig_occlusion")

    st = json.load(open(R / TRACK / "scr_track.json"))
    every = int(st["args"]["every"])
    occ = (st["args"]["occlude"], st["args"]["occlude_dur"], st["args"]["occlude_period"])
    ck.true("occluder of the proposed run is 30 %, 3 s every 10 s", tuple(occ) == (0.3, 3.0, 10.0), f"{occ}")
    ours_st = st["per_sweep"]["smoothed 2 s"]
    orb_st = json.load(open(R / SLAM / "slam_eval.json"))["sweeps"]
    sweeps = sorted(orb_st)
    ck.true("same sweeps in both runs", sorted(ours_st) == sweeps, f"{len(sweeps)} sweeps")

    ck.say("\nPer-sweep medians (mm): recomputed from the stored poses vs. stored")
    data = {}
    for i, sw in enumerate(tqdm(sweeps, desc="sweeps", file=sys.stdout), 1):
        o = frame_errors(R / TRACK / "poses" / f"fold0_{sw}_scr-track.json")
        b = frame_errors(R / SLAM / "poses" / f"fold0_{sw}_orbslam3.json")
        mo, mb = float(np.nanmedian(o["e"][::every])), float(np.nanmedian(b["e"]))
        trk = orb_tracked(sw)
        data[sw] = dict(i=i, o=o, b=b, mo=mo, mb=mb, trk=trk)
        ts = "n/a" if trk is None else f"{trk[0]:.1f} % (first {trk[1]} frames before its first pose, {trk[2]} lost after)"
        tqdm.write(f"  sweep {i} ({sw}): proposed {mo:.2f} (stored {ours_st[sw]['us_median']:.2f}), "
                   f"ORB-SLAM3 {mb:.2f} (stored {orb_st[sw]['us_median']:.2f}), ORB-SLAM3 frames with a pose {ts}")
        ck.lines.append(f"sweep {i} ({sw}): proposed {mo:.4f}, ORB-SLAM3 {mb:.4f}, ORB-SLAM3 frames with a pose {ts}")
        ck.eq(f"sweep {i} proposed median = scr_track.json", mo, ours_st[sw]["us_median"])
        ck.eq(f"sweep {i} ORB-SLAM3 median = slam_eval.json", mb, orb_st[sw]["us_median"])

    order = sorted(sweeps, key=lambda s: data[s]["mb"])
    worst, med = order[-1], order[(len(order) - 1) // 2]
    ck.say(f"\nworst ORB-SLAM3 sweep: sweep {data[worst]['i']} ({worst}); median sweep (lower middle of "
           f"{len(order)}): sweep {data[med]['i']} ({med}), {data[med]['mb']:.2f} mm; upper middle "
           f"{order[len(order) // 2]} {data[order[len(order) // 2]]['mb']:.2f} mm")
    ck.eq("worst ORB-SLAM3 sweep", data[worst]["mb"], WORST_ORB)
    ck.eq("proposed on that sweep", data[worst]["mo"], WORST_OURS)
    ck.true("proposed on that sweep <= worst proposed sweep (7.46)",
            round(data[worst]["mo"], 2) <= float(WORST_OURS) and
            round(max(d["mo"] for d in data.values()), 2) == float(WORST_OURS))
    trk = [d["trk"] for d in data.values() if d["trk"] is not None]
    if trk:
        ck.true("ORB-SLAM3 reports a pose for every frame after its first one, occluded or not (all sweeps)",
                all(x[2] == 0 for x in trk),
                f"{sum(x[2] for x in trk)} frames lost after the first pose; before it: "
                + ", ".join(str(x[1]) for x in trk) + f" frames; overall min {min(x[0] for x in trk):.1f} %")
    else:
        ck.say("  ORB-SLAM3 tracked share: trajectory or index.csv not found, not checked")

    # ------------------------------------------------------------------------------------------- figure
    style()
    if args.layout == "compact":
        return compact(data, worst, med, occ, ck, args)
    fig = plt.figure(figsize=(DOUBLE, 2.8))
    gs = fig.add_gridspec(2, 3, width_ratios=[0.78, 1.5, 1.5], wspace=0.32, hspace=0.12)
    w = data[worst]["o"]
    k = int(np.argmin(np.abs(w["t"] - THUMB_T)))
    import cv2
    img = cv2.cvtColor(cv2.imread(str(Path(w["root"]) / w["run"] / w["rgb"][k])), cv2.COLOR_BGR2RGB)
    ck.say(f"\n(a) thumbnails: sweep {data[worst]['i']} ({worst}), {w['rgb'][k]}, t = {w['t'][k]:.2f} s")
    for r, frac in enumerate((0.3, 0.6)):
        im = img.astype(np.float32) / 255
        ck.true(f"(a) occluder on at t = {w['t'][k]:.2f} s ({frac:.0%})",
                occlusion.occlude(im, None, w["t"][k], frac, occ[1], occ[2], 0))
        x0, x1 = occlusion.occluder_window(w["t"][k], frac, occ[1], occ[2])
        band = (im != img.astype(np.float32) / 255).any(2).any(0)          # columns the occluder changed
        ck.true(f"(a) {frac:.0%} band: {band.sum()} of {img.shape[1]} px", abs(band.sum() - frac * img.shape[1]) <= 2,
                f"window {x0:.2f}-{x1:.2f} of the width, {100 * band.sum() / img.shape[1]:.1f} % drawn")
        a = fig.add_subplot(gs[r, 0])
        a.imshow(np.clip(im, 0, 1))
        a.set_xticks([]), a.set_yticks([])
        for s in a.spines.values():
            s.set_visible(False)
        a.set_ylabel(f"{frac:.0%} occluded", fontsize=7)
        if r == 0:
            a.set_title("(a)", loc="left", fontweight="bold")

    axes = []
    for c, (sw, lab) in enumerate([(worst, "(b) P-rearr1, largest ORB-SLAM3 error"), (med, "(c) P-rearr1, median ORB-SLAM3 sweep")], 1):
        d = data[sw]
        ax = fig.add_subplot(gs[:, c], sharey=axes[0] if axes else None)
        axes.append(ax)
        t_end = max(d["o"]["t"].max(), d["b"]["t"].max())
        for a0, a1 in windows(t_end, *occ):
            ax.axvspan(a0, a1, color="#dddddd", lw=0, zorder=0)
        for key, col, name in (("o", BLUE, "proposed"), ("b", RED, "ORB-SLAM3, localisation only")):
            f = d[key]
            for s in np.unique(f["seg"]):                               # no line across Polaris gaps
                m = f["seg"] == s
                ax.plot(f["t"][m], f["e"][m], color=col, lw=0.8, label=name if s == f["seg"].min() else None,
                        zorder=2)
        ax.set_yscale("log")
        ax.set_xlim(0, t_end)
        ax.set_xlabel("Time (s)")
        ax.set_title(f"{lab}\nsweep {d['i']}, median {d['mb']:.2f} vs. {d['mo']:.2f} mm", loc="left", fontsize=7.5)
        if c == 1:
            ax.set_ylabel("Error (mm)")
        else:
            plt.setp(ax.get_yticklabels(), visible=False)
    lo = min(np.nanmin(d[x]["e"]) for d in (data[worst], data[med]) for x in "ob")
    hi = max(np.nanmax(d[x]["e"]) for d in (data[worst], data[med]) for x in "ob")
    axes[0].set_ylim(max(0.1, lo * 0.7), hi * 1.6)
    from matplotlib.patches import Patch
    h, l = axes[0].get_legend_handles_labels()
    axes[1].legend(h + [Patch(color="#dddddd", lw=0)], l + ["occluder on"], loc="upper right")
    for a in axes:
        a.yaxis.grid(True, which="major", color="#eeeeee", lw=0.5, zorder=0)
        a.set_axisbelow(True)
    ck.say(f"(b) y range {lo:.2f}-{hi:.2f} mm (log axis)")
    save(fig, args.out, "fig_occlusion.pdf", ck, args.force)


if __name__ == "__main__":
    main()
