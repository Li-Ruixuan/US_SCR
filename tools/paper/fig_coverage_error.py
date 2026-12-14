"""
Fig. 5 (rework): coverage and map quality set the error (figure_rework.md, Fig. 5).

Every self-made map: coverage of the sweep viewpoints (%), camera error of the map (mm) and absolute error of the
proposed system (mm, mean of the per-sweep medians, 2 s smoothing). Read only:
  map error      runs/<map>/map.json 'final' pos_mm_median (as two_decimals.py mapv)
  absolute error runs/<track>/scr_track.json 'smoothed 2 s' (as two_decimals.py track)
  coverage       rgbd-us/tools/check_coverage.py on the raw pose.csv: a sweep pose is covered if a room-scan pose
                 of the map is within 30 mm and 10 deg; per sweep, then the mean over the sweeps of the set
                 (the Cov. column of Table III). Takes about a minute.

(a) absolute error against coverage, shaded go region of the coverage check (>= 80 %);
(b) maps with >= 90 % coverage: absolute error against map error, dashed identity line.

  python tools/paper/fig_coverage_error.py --out paper
  python tools/paper/fig_coverage_error.py --out paper --only-a     # single column, (a) only: fig_coverage_error_a.pdf
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle import BLUE, DOUBLE, R, RGBD, SINGLE, Checks, save, style  # noqa: E402

sys.path.insert(0, str(RGBD / "tools"))
from check_coverage import camera_poses  # noqa: E402  (rgbd-us; imports match_streams)

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

# (label, set, scan, kind, track folder, map folder, printed Cov., printed map err., printed abs.)
MAPS = [
    ("P-ref", "P-ref", "exam", "phantom", "track-v2map-5XXA-exam", "map-5XXA-exam", "96", "2.65", "2.26"),
    ("P-ref", "P-ref", "generic", "phantom", "track-v2map-5XXA-generic", "map-5XXA-generic", "0", "6.46", "13.57"),
    ("P-ref both", "P-ref", "both", "phantom", "track-v2map-5XXA-both", "map-5XXA-both", "96", "3.45", "3.11"),
    ("P-rearr1", "P-rearr1", "exam", "phantom", "track-v2map-5XXB-exam", "map-5XXB-exam", "75", "2.41", "4.41"),
    ("P-rearr1", "P-rearr1", "generic", "phantom", "track-v2map-5XXB-generic", "map-5XXB-generic", "93", "2.17", "3.35"),
    ("P-rearr2", "P-rearr2", "exam", "phantom", "track-v2map-5XXC-exam", "map-5XXC-exam", "96", "2.17", "3.09"),
    ("P-rearr2", "P-rearr2", "generic", "phantom", "track-v2map-5XXC-generic", "map-5XXC-generic", "78", "5.16", "6.32"),
    ("P-people", "P-people", "exam", "phantom", "track-v2map-5XXD-exam", "map-5XXC-exam", "98", "2.17", "2.19"),
    ("P-people", "P-people", "generic", "phantom", "track-v2map-5XXD-generic", "map-5XXC-generic", "100", "5.16", "5.09"),
    ("P-empty", "P-empty", "exam", "phantom", "track-v2map-5XXE-exam", "map-5XXE-exam", "92", "4.32", "5.86"),
    ("P-empty", "P-empty", "generic", "phantom", "track-v2map-5XXE-generic", "map-5XXE-generic", "97", "10.90", "13.07"),
    ("F1-test", "F1-test", "exam", "forearm", "repro/track-v2map-3XX", "repro/map-3XX", None, "1.96", "2.34"),
    ("F2-new", "F2-new", "generic", "forearm", "track-v2map-4XXA", "map-4XXA", None, "4.82", "5.04"),
    ("F2-small", "F2-small", "generic", "forearm", "track-v2map-4XXB", "map-4XXB", None, "2.99", "6.55"),
    ("F2-large", "F2-large", "generic", "forearm", "track-v2map-4XXC", "map-4XXC", None, "3.36", "9.40"),
    ("F2-subj2", "F2-subj2", "generic", "forearm", "track-v2map-4XXD", "map-4XXC", None, "3.36", "11.54"),
    ("F2-arm", "F2-arm", "generic", "forearm", "track-v2map-4XXE", "map-4XXC", None, "3.36", "7.07"),
]
# phantom maps in (b), from the two-decimal values of figure_rework.md; the unrounded differences may differ by 0.01
# (P-rearr1 generic 3.3546 - 2.1658 = +1.1888, P-empty exam-view 5.8618 - 4.3163 = +1.5455)
B_DIFFS = [-0.39, -0.34, -0.07, +0.02, +0.92, +1.18, +1.54, +2.17]
# F1-test: Tables I, II and S2 print 93--96 %, with no result file behind it. Its coverage is computed here as for every
# other map (both scans, mean over the 5 sweeps) and printed, not checked; the per-scan values are printed as well.
F2_MAX_COV = 14                                                                         # "at most 14 %"
MAX_MM, MAX_DEG = 30.0, 10.0


def covered_share(S, K, chunk=256):
    """Share (%) of the sweep camera poses S with a room-scan pose in K within MAX_MM and MAX_DEG
    (check_coverage.py, in chunks to bound memory)."""
    cmin = 1 + 2 * np.cos(np.radians(MAX_DEG))                        # trace(R_a^T R_b) above this = angle below
    ok = np.zeros(len(S), bool)
    for a in range(0, len(S), chunk):
        s = S[a:a + chunk]
        d = np.linalg.norm(s[:, None, :3, 3] - K[None, :, :3, 3], axis=2)
        tr = np.einsum("aij,bij->ab", s[:, :3, :3], K[:, :3, :3])
        ok[a:a + chunk] = ((d < MAX_MM) & (tr > cmin)).any(1)
    return 100.0 * ok.mean()


def coverage(track, mp, T_mc, cache):
    """Per-sweep coverage (%) of the track's sweeps by the map's room scans; per-scan values as well."""
    ta = json.load(open(R / track / "scr_track.json"))
    ma = json.load(open(R / mp / "map.json"))["args"]
    sweeps = list(ta["per_sweep"]["smoothed 2 s"])
    root_s, root_m = ta["args"]["test_root"], ma["root"]
    scans = {}
    for s in ma["scan_runs"]:
        k = (root_m, s)
        if k not in cache:
            cache[k] = camera_poses(Path(root_m) / s, T_mc)[1]
        scans[s] = cache[k]
    K = np.concatenate(list(scans.values()))
    per, per_scan = {}, {s: {} for s in scans}
    for sw in sweeps:
        S = camera_poses(Path(root_s) / sw, T_mc)[1]
        per[sw] = covered_share(S, K)
        if len(scans) > 1:
            for s, Ks in scans.items():
                per_scan[s][sw] = covered_share(S, Ks)
    return per, {s: float(np.mean(list(v.values()))) for s, v in per_scan.items() if v}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="paper", help="folder of the PDF (main.tex reads it from paper/)")
    ap.add_argument("--force", action="store_true", help="write the PDF even if a check failed")
    ap.add_argument("--only-a", action="store_true",
                    help="single column, panel (a) only, written as fig_coverage_error_a.pdf (figure_compact.md)")
    args = ap.parse_args()
    ck = Checks("fig_coverage_error")
    T_mc = np.load(RGBD / "T_marker_cam.npy")

    ck.say("Fig. 5: per map, coverage (mean over sweeps), map error, absolute error")
    rows, cache = [], {}
    for lab, st, scan, kind, track, mp, p_cov, p_map, p_abs in tqdm(MAPS, desc="maps", file=sys.stdout):
        m = json.load(open(R / mp / "map.json"))["final"]["pos_mm_median"]
        ps = json.load(open(R / track / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
        a = float(np.mean([v["us_median"] for v in ps.values() if np.isfinite(v["us_median"])]))
        per, per_scan = coverage(track, mp, T_mc, cache)
        c = float(np.mean(list(per.values())))
        rows.append(dict(label=lab, set=st, scan=scan, kind=kind, cov=c, per=per, per_scan=per_scan, map=m, abs=a,
                         p_cov=p_cov))
        tqdm.write(f"{st:9s} {scan:7s} cov {c:5.1f} %  map {m:5.2f}  abs {a:5.2f}  "
                   f"(sweeps: {', '.join(f'{k} {v:.0f}' for k, v in per.items())})"
                   + (f"  per scan: {', '.join(f'{k} {v:.1f}' for k, v in per_scan.items())}" if per_scan else ""))
        ck.lines.append(f"{st} {scan}: cov {c:.1f} % (per sweep {', '.join(f'{k} {v:.1f}' for k, v in per.items())}"
                        + (f"; per scan {', '.join(f'{k} {v:.1f}' for k, v in per_scan.items())}" if per_scan else "")
                        + f"), map {m:.4f}, abs {a:.4f}")
        ck.eq(f"{st} {scan} map error", m, p_map)
        ck.eq(f"{st} {scan} absolute error", a, p_abs)
        if p_cov is None:
            continue
        ck.eq(f"{st} {scan} coverage", c, p_cov, nd=0)

    f2 = [r for r in rows if r["set"].startswith("F2")]
    ck.say("\nF2 coverage (generic scans), %: " + ", ".join(f"{r['set']} {r['cov']:.1f}" for r in f2))
    ck.true("F2 coverage at most 14 %", max(round(r["cov"]) for r in f2) <= F2_MAX_COV,
            f"max {max(r['cov'] for r in f2):.1f}, min {min(r['cov'] for r in f2):.1f} (text: 0--14 %)")

    b = [r for r in rows if r["cov"] >= 90]
    ck.say("\n(b) maps with >= 90 % coverage: absolute minus map error (mm)")
    for r in sorted(b, key=lambda r: r["abs"] - r["map"]):
        ck.say(f"  {r['set']:9s} {r['scan']:7s} cov {r['cov']:5.1f}  {r['abs']:.2f} - {r['map']:.2f} = {r['abs'] - r['map']:+.2f}")
    ph = sorted(r["abs"] - r["map"] for r in b if r["kind"] == "phantom")
    ck.true("(b) phantom differences as in figure_rework.md (within 0.01: rounding of its inputs)",
            len(ph) == len(B_DIFFS) and all(abs(round(x, 2) - y) <= 0.0101 for x, y in zip(ph, sorted(B_DIFFS))),
            ", ".join(f"{x:+.2f}" for x in ph))
    f1 = next(r for r in rows if r["set"] == "F1-test")
    ck.say(f"  F1-test coverage (not checked; printed 93--96): both scans {f1['cov']:.1f} %, per scan "
           + ", ".join(f"{k} {v:.1f}" for k, v in f1["per_scan"].items())
           + f", per sweep {min(f1['per'].values()):.1f}-{max(f1['per'].values()):.1f}")
    d = [r["abs"] - r["map"] for r in b]
    ck.eq("(b) minimum difference, all maps", min(d), "-0.39")
    ck.eq("(b) maximum difference, all maps", max(d), "2.17")

    # ------------------------------------------------------------------------------------------- figure
    style()
    if args.only_a:
        fig, ax = plt.subplots(figsize=(SINGLE, 2.6))
    else:
        fig, (ax, bx) = plt.subplots(1, 2, figsize=(DOUBLE, 2.6), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.28))

    def draw(axis, r, x):
        mk = "o" if r["kind"] == "phantom" else "s"
        kw = dict(marker=mk, ms=5, color=BLUE, mec=BLUE, mew=0.9, ls="none", zorder=3)
        if r["scan"] == "exam":
            kw["mfc"] = BLUE
        elif r["scan"] == "generic":
            kw["mfc"] = "white"
        else:
            kw.update(fillstyle="left", mfc=BLUE, mfcalt="white")
        axis.plot([x], [r["abs"]], **kw)

    ax.axvspan(80, 102, color="#e8e8e8", lw=0, zorder=0)
    ax.text(81, 0.35, "go:\n$\\geq$80 %" if args.only_a else "go: coverage\ncheck $\\geq$80 %", fontsize=6.5,
            va="bottom", color="#555555")                     # single column: the long label ran past the shading
    for r in rows:
        draw(ax, r, r["cov"])
    pe = next(r for r in rows if r["set"] == "P-empty" and r["scan"] == "generic")
    ax.annotate(f"P-empty, generic\n({pe['cov']:.0f} %, {pe['abs']:.2f} mm)", (pe["cov"], pe["abs"]),
                xytext=(72, 12.0), fontsize=6.5, ha="right", va="center",
                arrowprops=dict(arrowstyle="-", lw=0.5, color="#555555"))
    pr = next(r for r in rows if r["set"] == "P-ref" and r["scan"] == "generic")
    ax.annotate("P-ref, generic", (pr["cov"], pr["abs"]), xytext=(6, 0), textcoords="offset points",
                fontsize=6.5, va="center")
    off = {"F2-new": (6, -2), "F2-small": (-4, -9), "F2-large": (6, 0), "F2-subj2": (6, 0), "F2-arm": (6, 3)}
    for r in f2:                                                     # label each F2 square
        ax.annotate(r["set"], (r["cov"], r["abs"]), xytext=off[r["set"]], textcoords="offset points",
                    fontsize=6.5, va="center", color="#333333")
    ax.set(xlim=(-3, 102), ylim=(0, 15), xlabel="Coverage of the sweep viewpoints (%)",
           ylabel="Absolute error (mm)")
    if not args.only_a:
        ax.set_title("(a)", loc="left", fontweight="bold")
    h = [Line2D([], [], marker="o", color=BLUE, mfc=BLUE, ls="none", ms=4.5, label="exam-view scan"),
         Line2D([], [], marker="o", color=BLUE, mfc="white", ls="none", ms=4.5, label="generic scan"),
         Line2D([], [], marker="o", color=BLUE, fillstyle="left", mfc=BLUE, mfcalt="white", ls="none", ms=4.5,
                label="both scans"),
         Line2D([], [], marker="o", color="#555555", mfc="none", ls="none", ms=4.5, label="phantom"),
         Line2D([], [], marker="s", color="#555555", mfc="none", ls="none", ms=4.5, label="forearm")]
    ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.47, 0.0), ncol=1, handletextpad=0.3,
              borderaxespad=0.3)

    if args.only_a:
        fig.canvas.draw()
        bb = fig.get_tightbbox(fig.canvas.get_renderer())
        ck.say(f"\nsingle column, panel (a) only: {(bb.width + 0.04) * 2.54:.2f} x {(bb.height + 0.04) * 2.54:.2f} cm")
        ck.true("width at most 8.9 cm", (bb.width + 0.04) * 2.54 <= 8.95, f"{(bb.width + 0.04) * 2.54:.2f} cm")
        save(fig, args.out, "fig_coverage_error_a.pdf", ck, args.force)
        return
    lim = 14.5
    bx.plot([0, lim], [0, lim], "k--", lw=0.7, zorder=1)
    for r in b:
        draw(bx, r, r["map"])
    bx.annotate("P-empty, generic", (pe["map"], pe["abs"]), xytext=(4.0, 12.6), fontsize=6.5, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.5, color="#555555"))
    bx.text(10.3, 9.0, "equal", fontsize=6.5, rotation=45, ha="center", va="center", color="#333333")
    bx.set(xlim=(0, lim), ylim=(0, lim), xlabel="Camera error of the map (mm)", ylabel="Absolute error (mm)",
           aspect="equal", xticks=range(0, 15, 2), yticks=range(0, 15, 2))
    bx.set_title("(b)  coverage $\\geq$90 %", loc="left", fontweight="bold")
    save(fig, args.out, "fig_coverage_error.pdf", ck, args.force)


if __name__ == "__main__":
    main()
