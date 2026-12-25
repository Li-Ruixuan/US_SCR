"""
Volume figures of the paper: one sweep's US images compounded with the tracker poses (grey, the reference) and with
the proposed system's poses (blue; red for an outdated map), on one grid per row, shown as one slab projection with
both volumes blended on white (grey where only the reference is, blue where only the estimate is, dark where both
agree) and the outline of each volume's footprint.

  fig3  fig_volume_coverage.png (fig:volume): one P-ref sweep, exam-view map vs. generic map: (a) exam-view as placed,
        (b) generic as placed, (c) generic after the best rigid fit of the whole sweep (the "shape" error)
  fig4  fig_volume_snew.png (fig:volume_snew): 2 x 2, the median F1-test sweep and an F2-large sweep (upper of the two
        middle sweeps); columns as placed / after the rigid fit
  fig5  fig_volume_outdated.png (fig:volume_outdated): one P-rearr2 sweep with its own map and with P-rearr1's
        (outdated) map, each with a strip of the per-frame inlier count (the track's poses.npz), 400 gate dashed

Restored from git (paper/make_fig_volumes.py, deleted in fe136f53) and changed on 11 Dec 2026: paper set names,
"proposed system" in the legends, two decimals everywhere, checks.

Numbers drawn, with the definitions of the paper's tables:
  absolute  the tracker's per-sweep value, scr_track.json 'smoothed 2 s' us_median (every 2nd row, all frames)
  shape     tools/us_analysis.py sweep_metrics on the export (frames with a US image), as the tables' shape column
  inliers   median and share >= 400 of the per-frame Kabsch inliers (poses.npz), before smoothing
Every value is compared with the value given in figure_fixes.md; a difference prints CHECK FAILED and the PNG is not
written (--force draws anyway). The check output goes to runs/paper_final/figures/<name>.md.

From the repository root (needs the US images under the JSON's root):
  python tools/paper/make_fig_volumes.py fig3 --out paper
  python tools/paper/make_fig_volumes.py fig4 --out paper
  python tools/paper/make_fig_volumes.py fig5 --out paper
  python tools/paper/make_fig_volumes.py fig4-panels --out paper   # fig3a-d.png/.pdf (43 mm), fig3_legend.pdf
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "baselines"))
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle import Checks  # noqa: E402

R = REPO / "runs"
PX = np.array([[320, 240], [160, 120], [480, 120], [160, 400], [480, 400]], float)   # = tools/us_analysis.py
GREY, BLUE, RED = "#7f7f7f", "#2a78d6", "#d62728"
AXES = {"lateral": 0, "depth": 1, "elevation": 2}
VIEW = {1: ((0, 2), "skin"), 2: ((0, 1), "B-mode plane"), 0: ((2, 1), "side")}
GATE = 400

# sweeps and the values figure_fixes.md / the captions give (two decimals; percentages and inliers as integers)
FIG3 = dict(exam="track-v2map-5XXA-exam", generic="track-v2map-5XXA-generic", run="run-501",
            expect={"exam absolute": "2.24", "generic absolute": "13.51", "generic shape": "3.22"})
FIG4 = [("F1-test", "repro/track-v2map-3XX", "run-317", "median", {"absolute": "2.38", "shape": "2.00"}),
        ("F2-large", "track-v2map-4XXC", "run-415", "upper middle", {"absolute": "9.15", "shape": "2.43"})]
FIG5 = dict(current="track-v2map-5XXC-exam", outdated="track-v2map-5XXC-oldB", run="run-517",
            expect={"own absolute": "3.58", "outdated absolute": "34.96", "own pass %": "100", "outdated pass %": "20",
                    "own median inliers": "2321", "outdated median inliers": "122"})


def rgb(h):
    return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def kabsch(P, Q):
    mp, mq = P.mean(0), Q.mean(0)
    U, _, Vt = np.linalg.svd((P - mp).T @ (Q - mq))
    D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))])
    T = np.eye(4)
    T[:3, :3] = Vt.T @ D @ U.T
    T[:3, 3] = mq - T[:3, :3] @ mp
    return T


ALT = None          # --alt-root: read re-scored tracks from <dir>/<folder with / -> __> (refit_correction.py)


def base(folder):
    return ALT / folder.replace("/", "__") if ALT else R / folder


def export(folder, run):
    return base(folder) / "poses" / f"fold0_{run}_scr-track.json"


def track_abs(folder):
    """{sweep: absolute error} of a track, as the tables (scr_track.json, 2 s)."""
    ps = json.load(open(base(folder) / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
    return {k: v["us_median"] for k, v in ps.items()}


# ---------------------------------------------------------------- data

class Sweep:
    """One or more pose exports of the same sweep, on the rows every export has a pose for."""

    def __init__(self, paths, root=None):
        self.docs = [json.load(open(p)) for p in paths]
        self.run = self.docs[0]["run"]
        if any(d["run"] != self.run for d in self.docs):
            raise SystemExit(f"not the same sweep: {[d['run'] for d in self.docs]}")
        self.root = Path(root) / self.run if root else Path(self.docs[0]["root"]) / self.run
        self.roi, self.S = self.docs[0]["us_roi"], np.asarray(self.docs[0]["S_us_px_to_mm"])
        ok = lambda f: f["us"] and np.isfinite(f["T_world_us_pred"]).all() and np.isfinite(f["T_world_us_gt"]).all()
        self.byrow = [{f["row"]: f for f in d["frames"] if ok(f)} for d in self.docs]
        self.n_frames = [sum(1 for f in d["frames"] if f["us"]) for d in self.docs]
        self.rows = sorted(set.intersection(*[set(b) for b in self.byrow]))
        if len(self.rows) < 10:
            raise SystemExit(f"{self.run}: only {len(self.rows)} rows with a pose in every export")
        self.frames = [self.byrow[0][r] for r in self.rows]
        self.T_gt = np.array([f["T_world_us_gt"] for f in self.frames])
        self.P5 = self.S @ np.stack([PX[:, 0], PX[:, 1], np.zeros(5), np.ones(5)])

    def est(self, i):
        return np.array([self.byrow[i][r]["T_world_us_pred"] for r in self.rows])

    def metrics(self, i):
        """As tools/us_analysis.py sweep_metrics, on all frames of export i with a pose (not only the common rows)."""
        fr = list(self.byrow[i].values())
        Tp = np.array([f["T_world_us_pred"] for f in fr])
        Tg = np.array([f["T_world_us_gt"] for f in fr])
        Xp, Xg = (Tp @ self.P5)[:, :3].transpose(0, 2, 1), (Tg @ self.P5)[:, :3].transpose(0, 2, 1)
        F = kabsch(Xp.reshape(-1, 3), Xg.reshape(-1, 3))
        Xf = Xp @ F[:3, :3].T + F[:3, 3]
        return {"absolute_export": float(np.median(np.linalg.norm(Xp - Xg, axis=2).mean(1))),
                "shape": float(np.median(np.linalg.norm(Xf - Xg, axis=2).mean(1))),
                "posed": len(fr) / max(self.n_frames[i], 1), "fit": F}

    def offset(self, T, W):
        """Mean offset of the 5 US points, estimate - reference, in the sweep frame (lateral, depth, elevation)."""
        d = (W @ T @ self.P5)[:, :3] - (W @ self.T_gt @ self.P5)[:, :3]
        return d.mean((0, 2))


def sweep_frame(sw):
    """World -> sweep frame: axes = mean lateral, depth, elevation of the reference US images, origin = centre."""
    pts = (sw.T_gt @ sw.P5)[:, :3].transpose(0, 2, 1).reshape(-1, 3)
    cen = pts.mean(0)
    U, _, V = np.linalg.svd(sw.T_gt[:, :3, :3].mean(0))
    Rm = U @ V
    if np.linalg.det(Rm) < 0:
        Rm[:, 2] *= -1
    W = np.eye(4)
    W[:3, :3], W[:3, 3] = Rm.T, -Rm.T @ cen
    return W


def compound(sw, Ts, W, args):
    """Compound the sweep with each pose set in Ts on one grid (the reference footprint + args.crop mm).
    Returns lo, hi, voxel and [(volume, count, % of pixels outside the grid)]."""
    from poses import accumulate, fan_mask, load_us, pixel_points
    mask = fan_mask(sw.frames, sw.root, sw.roi, args.fan_threshold)
    r, c, P = pixel_points(mask, args.stride, sw.S)
    corners = sw.S @ np.array([[1, 1, 0, 1], [640, 1, 0, 1], [640, 480, 0, 1], [1, 480, 0, 1]], float).T
    allc = (W @ sw.T_gt @ corners)[:, :3].transpose(0, 2, 1).reshape(-1, 3)
    lo, hi = allc.min(0) - args.crop, allc.max(0) + args.crop
    voxel = args.voxel
    while np.prod(np.ceil((hi - lo) / voxel)) > args.max_voxels:
        voxel *= 1.25
    shape = tuple(int(x) for x in np.ceil((hi - lo) / voxel))
    tqdm.write(f"{sw.run}: {len(sw.frames)} frames, grid {shape} at {voxel:.2f} mm")
    imgs = [load_us(sw.root / f["us"], sw.roi)[r, c].astype(np.float32)
            for f in tqdm(sw.frames, desc=f"load {sw.run}", file=sys.stdout)]
    out = []
    for k, T in enumerate(Ts):
        s, n = np.zeros(shape, np.float32), np.zeros(shape, np.float32)
        dropped = sum(accumulate(s, n, lo, voxel, (W @ T[i] @ P)[:3].T, imgs[i])
                      for i in tqdm(range(len(imgs)), desc=f"compound {k + 1}/{len(Ts)}", file=sys.stdout))
        out.append((np.where(n > 0, s / np.maximum(n, 1), 0), n, 100 * dropped / max(len(imgs) * P.shape[1], 1)))
    return lo, hi, voxel, out


def project(v, n, axis, lo, voxel, slab):
    """Slab maximum-intensity projection along axis, slab (mm) centred on the sweep-frame origin; and the footprint."""
    c = -lo[axis] / voxel
    a, b = (0, v.shape[axis]) if slab <= 0 else (max(0, int(c - slab / voxel / 2)), min(v.shape[axis], int(c + slab / voxel / 2) + 1))
    sl = [slice(None)] * 3
    sl[axis] = slice(a, b)
    vv, nn = v[tuple(sl)].max(axis), n[tuple(sl)].max(axis)
    foot = n.max(axis) > 0                               # whole-volume footprint, for the outline
    return np.where(nn > 0, vv, 0.0), foot


def pick_axis(view, offsets):
    """Projection axis: given, or 'auto' = the axis with the smallest mean offset over the shown estimates."""
    if view != "auto":
        return {"skin": 1, "bmode": 2, "side": 0}[view]
    return int(np.argmin(np.abs(np.array(offsets)).max(0)))


# ---------------------------------------------------------------- drawing

def style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
                         "font.size": 8, "pdf.fonttype": 42, "axes.linewidth": 0.5})
    return plt


def blend(ref, est, vmax, est_colour, gamma=0.7):
    g = (np.clip(ref / vmax, 0, 1) ** gamma)[..., None]
    e = (np.clip(est / vmax, 0, 1) ** gamma)[..., None]
    return (1 - g * (1 - rgb(GREY))) * (1 - e * (1 - rgb(est_colour)))


def panel(ax, ref, est, axis, lo, hi, voxel, vmax, colour, args, label=None, note=None, bar=True, box=None):
    """box = (x0, x1, y0, y1) in mm: limits of the shown region (and the scale bar's corner); None = whole grid."""
    (xa, ya), _ = VIEW[axis]
    (r, rf), (e, ef) = ref, est
    img = blend(r, e, vmax, colour)
    img = img.transpose(1, 0, 2) if xa < ya else img      # rows = y axis, columns = x axis
    rf_, ef_ = (rf.T, ef.T) if xa < ya else (rf, ef)
    ext = [lo[xa], hi[xa], lo[ya], hi[ya]]
    ax.imshow(img, origin="lower", extent=ext, interpolation="nearest")
    xs = np.linspace(lo[xa], hi[xa], rf_.shape[1])
    ys = np.linspace(lo[ya], hi[ya], rf_.shape[0])
    ax.contour(xs, ys, rf_.astype(float), levels=[0.5], colors=[GREY], linewidths=0.5)
    ax.contour(xs, ys, ef_.astype(float), levels=[0.5], colors=[colour], linewidths=0.5)
    ax.set_xticks([]), ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    if box is not None:
        ax.set_xlim(box[0], box[1]), ax.set_ylim(box[2], box[3])
        ext = list(box)
    if args.depth_down and ya == 1:
        ax.invert_yaxis()
    if bar:
        x0, y0 = ext[0] + 0.06 * (ext[1] - ext[0]), ext[2] + 0.06 * (ext[3] - ext[2])
        if args.depth_down and ya == 1:
            y0 = ext[3] - 0.06 * (ext[3] - ext[2])
        ax.plot([x0, x0 + 10], [y0, y0], color="black", lw=1.5, solid_capstyle="butt")
        dy = 0.025 * (ext[3] - ext[2]) * (-1 if args.depth_down and ya == 1 else 1)
        ax.text(x0 + 5, y0 + dy, "10 mm", ha="center", va="bottom" if dy > 0 else "top", fontsize=6)
    if label:
        ax.text(0.02, 0.98, label, transform=ax.transAxes, fontweight="bold", fontsize=8, ha="left", va="top",
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    if note:
        ax.set_xlabel(note, fontsize=6.5, labelpad=2)


def legend(fig, items, y=0.005, ncol=None):
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(facecolor=c, edgecolor=c, label=l) for c, l in items], loc="lower center",
               ncol=ncol or len(items), frameon=False, fontsize=7, bbox_to_anchor=(0.5, y), handlelength=1.0,
               columnspacing=1.2)


def save(fig, name, ck, args):
    ck.write()
    if ck.failed and not args.force:
        print(f"\n{len(ck.failed)} CHECK FAILED; {name}.png not written (use --force to draw anyway):")
        for f in ck.failed:
            print("  " + f)
        sys.exit(1)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png", dpi=args.dpi, facecolor="white")
    print(f"written: {out / (name + '.png')}")


def rank(values, run):
    """Position of run among the sweeps sorted by error, as a word."""
    order = sorted(values, key=values.get)
    n, i = len(order), order.index(run)
    if n % 2 and i == n // 2:
        return "median"
    if not n % 2 and i == n // 2 - 1:
        return "lower middle"
    if not n % 2 and i == n // 2:
        return "upper middle"
    return f"rank {i + 1} of {n}"


# ---------------------------------------------------------------- figures

def fig3(args):
    ck = Checks("fig_volume_coverage", script="make_fig_volumes.py")
    plt = style()
    sw = Sweep([export(FIG3["exam"], FIG3["run"]), export(FIG3["generic"], FIG3["run"])], args.root)
    W = sweep_frame(sw)
    me, mg = sw.metrics(0), sw.metrics(1)
    ae, ag = track_abs(FIG3["exam"])[sw.run], track_abs(FIG3["generic"])[sw.run]
    ck.say(f"P-ref {sw.run} (sweep {sorted(track_abs(FIG3['exam'])).index(sw.run) + 1})")
    ck.eq("(a) exam-view map, absolute", ae, FIG3["expect"]["exam absolute"])
    ck.eq("(b) generic map, absolute", ag, FIG3["expect"]["generic absolute"])
    ck.eq("(c) generic map, shape", mg["shape"], FIG3["expect"]["generic shape"])
    ck.say(f"  (export medians, not drawn: exam {me['absolute_export']:.2f}, generic {mg['absolute_export']:.2f}; "
           f"exam shape {me['shape']:.2f})")
    Te, Tg = sw.est(0), sw.est(1)
    Tf = mg["fit"] @ Tg
    axis = pick_axis(args.view, [sw.offset(Te, W), sw.offset(Tg, W)])
    lo, hi, voxel, vols = compound(sw, [sw.T_gt, Te, Tg, Tf], W, args)
    pr = [project(v, n, axis, lo, voxel, args.slab) for v, n, _ in vols]
    vmax = float(np.percentile(vols[0][0][vols[0][1] > 0], 99.5)) or 1.0
    notes = [f"absolute {ae:.2f} mm", f"absolute {ag:.2f} mm", f"shape {mg['shape']:.2f} mm"]
    (xa, ya), vname = VIEW[axis]
    w = (hi - lo)[xa] * 3 / (hi - lo)[ya]
    fig, axs = plt.subplots(1, 3, figsize=(3.5, min(2.6, 3.5 / w + 0.55)))
    titles = ["Exam-view map", "Generic map, as placed", "Generic map, rigid fit"]
    for k, (ax, est, t, note) in enumerate(zip(axs, pr[1:], titles, notes)):
        panel(ax, pr[0], est, axis, lo, hi, voxel, vmax, BLUE, args, f"({'abc'[k]})", note, bar=True)
        ax.set_title(t, fontsize=7, pad=2)
    legend(fig, [(GREY, "tracker (reference)"), (BLUE, "proposed system")])
    fig.tight_layout(rect=(0, 0.11, 1, 0.95))
    ck.say(f"  view {vname}; pixels outside the grid: " + ", ".join(f"{d:.0f} %" for _, _, d in vols[1:]))
    save(fig, "fig_volume_coverage", ck, args)


def fig4_rows(args, ck):
    """Fig. 4 data: per sweep the checks, the compounded volumes (reference, as placed, after the rigid fit)."""
    rows = []
    for i, (name, folder, run, where, exp) in enumerate(FIG4):
        sel = getattr(args, "sweeps", None)
        if sel and sel[i] != "-":
            run = sel[i]                                  # another sweep for this row (its rank is printed)
        per = track_abs(folder)
        sw = Sweep([export(folder, run)], args.root)
        m = sw.metrics(0)
        i = sorted(per).index(run) + 1
        ck.say(f"{name}, sweep {i} ({run}); sweeps: " + ", ".join(f"{k} {v:.2f}" for k, v in sorted(per.items())))
        ck.true(f"{name} sweep {i} is the {where} sweep", rank(per, run) == where, rank(per, run))
        ck.eq(f"{name} absolute", per[run], exp["absolute"])
        ck.eq(f"{name} shape", m["shape"], exp["shape"])
        W = sweep_frame(sw)
        T = sw.est(0)
        vr = getattr(args, "view_rows", None)
        axis = {"skin": 1, "bmode": 2, "side": 0}[vr[len(rows)]] if vr else pick_axis(args.view, [sw.offset(T, W)])
        lo, hi, voxel, vols = compound(sw, [sw.T_gt, T, m["fit"] @ T], W, args)
        pr = [project(v, n, axis, lo, voxel, args.slab) for v, n, _ in vols]
        vmax = float(np.percentile(vols[0][0][vols[0][1] > 0], 99.5)) or 1.0
        rows.append((name, sw, per[run], m, axis, lo, hi, voxel, pr, vmax, vols))
    return rows


def fig4(args):
    ck = Checks("fig_volume_snew", script="make_fig_volumes.py")
    plt = style()
    rows = fig4_rows(args, ck)
    ratio = [(r[6] - r[5])[VIEW[r[4]][0][1]] / (r[6] - r[5])[VIEW[r[4]][0][0]] for r in rows]
    fig, axs = plt.subplots(2, 2, figsize=(3.5, 3.2), gridspec_kw={"height_ratios": ratio})
    for i, (name, sw, a, m, axis, lo, hi, voxel, pr, vmax, vols) in enumerate(rows):
        notes = [f"absolute {a:.2f} mm", f"shape {m['shape']:.2f} mm"]
        for j, title in enumerate(("as placed", "after rigid fit")):
            ax = axs[i, j]
            panel(ax, pr[0], pr[1 + j], axis, lo, hi, voxel, vmax, BLUE, args, f"({'abcd'[2 * i + j]})", notes[j])
            ax.set_title(f"{name}, {title}", fontsize=7, pad=2)
        ck.say(f"  {name}: view {VIEW[axis][1]}, outside the grid {vols[1][2]:.0f} %")
    legend(fig, [(GREY, "tracker (reference)"), (BLUE, "proposed system")])
    fig.tight_layout(rect=(0, 0.075, 1, 0.97), h_pad=1.6)
    save(fig, "fig_volume_snew", ck, args)


PANEL_W_MM = 43.0
PANEL_NAMES = [("fig3a", "fig3b"), ("fig3c", "fig3d")]


def footprint_box(prs, axis, lo, voxel, margin=2.0, bar_room=5.0):
    """(x0, x1, y0, y1) mm around the union of the footprints of the given projections, in the panel's x / y axes;
    bar_room mm extra at the bottom for the 10 mm scale bar."""
    (xa, ya), _ = VIEW[axis]
    foot = np.any([f for _, f in prs], axis=0)               # array axes: the two remaining axes in increasing order
    ia, ib = np.nonzero(foot)
    a0, a1 = sorted((xa, ya))
    ca = (lo[a0] + (ia.min()) * voxel, lo[a0] + (ia.max() + 1) * voxel)
    cb = (lo[a1] + (ib.min()) * voxel, lo[a1] + (ib.max() + 1) * voxel)
    bx = {a0: ca, a1: cb}
    x0, x1 = bx[xa][0] - margin, bx[xa][1] + margin
    y0, y1 = bx[ya][0] - margin, bx[ya][1] + margin
    if args_depth_down_global and ya == 1:
        y1 += bar_room
    else:
        y0 -= bar_room
    return (x0, x1, y0, y1)


args_depth_down_global = False


def fig4_panels(args):
    """The four panels of fig_volume_snew as separate files (fig3a-d.png and .pdf, 43 mm wide) and the legend
    (fig3_legend.pdf): no title, letter, error value or legend in a panel, only the 10 mm bar. Within a pair the
    same view, colours, crop box and mm per pixel; volumes compounded again at this size from the stored poses."""
    global args_depth_down_global
    args_depth_down_global = args.depth_down
    ck = Checks(args.report_name or "fig_volume_snew_panels", script="make_fig_volumes.py")
    plt = style()
    rows = fig4_rows(args, ck)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    ck.say("")
    figs = []
    for (name, sw, a, m, axis, lo, hi, voxel, pr, vmax, vols), names in zip(rows, PANEL_NAMES):
        box = footprint_box(pr, axis, lo, voxel)
        wmm, hmm = box[1] - box[0], box[3] - box[2]
        w_in = PANEL_W_MM / 25.4
        h_in = w_in * hmm / wmm
        values = [("absolute", a), ("shape", m["shape"])]
        for j, fname in enumerate(names):
            fig = plt.figure(figsize=(w_in, h_in))
            ax = fig.add_axes([0, 0, 1, 1])
            panel(ax, pr[0], pr[1 + j], axis, lo, hi, voxel, vmax, BLUE, args, label=None, note=None, bar=True, box=box)
            figs.append((fig, fname))
            ck.say(f"{fname}: {name} {sw.run}, {'as placed' if j == 0 else 'after the rigid fit'}, "
                   f"{values[j][0]} error {values[j][1]:.2f} mm; view {VIEW[axis][1]}; region {wmm:.1f} x {hmm:.1f} mm, "
                   f"{w_in * args.dpi:.0f} x {h_in * args.dpi:.0f} px at {args.dpi} dpi, "
                   f"{wmm / (w_in * args.dpi):.4f} mm per pixel")
    from matplotlib.patches import Patch
    lf = plt.figure(figsize=(PANEL_W_MM / 25.4 * 2, 0.25))
    lf.legend(handles=[Patch(facecolor=c, edgecolor=c, label=l) for c, l in
                       [(GREY, "tracker (reference)"), (BLUE, "proposed system")]],
              loc="center", ncol=2, frameon=False, fontsize=7, handlelength=1.0, columnspacing=1.2)
    ck.write()
    if ck.failed and not args.force:
        print(f"\n{len(ck.failed)} CHECK FAILED; panels not written (use --force to draw anyway):")
        for f in ck.failed:
            print("  " + f)
        sys.exit(1)
    for fig, fname in figs:
        for ext in ("png", "pdf"):
            fig.savefig(out / f"{fname}.{ext}", dpi=args.dpi, facecolor="white")
        print(f"written: {out / fname}.png, .pdf")
    lf.savefig(out / "fig3_legend.pdf", facecolor="white", bbox_inches="tight", pad_inches=0.01)
    print(f"written: {out / 'fig3_legend.pdf'}")


def inlier_strip(ax, npz, run, colour):
    z = np.load(npz)
    rows, inl = z[f"{run}_rows"], z[f"{run}_inl"].astype(float)
    t = (rows - rows[0]) / 30.0
    ax.plot(t, np.maximum(inl, 1), color=colour, lw=0.5)
    ax.axhline(GATE, color="black", ls="--", lw=0.6)
    ax.set_yscale("log")
    ax.set_ylim(5, 5000)
    ax.set_yticks([10, 100, 1000])
    ax.set_yticklabels(["10", "100", "1000"], fontsize=6)
    ax.tick_params(axis="x", labelsize=6, length=2, pad=1)
    ax.tick_params(axis="y", length=2, pad=1)
    ax.set_xlabel("Time (s)", fontsize=6, labelpad=1)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    return float(np.median(inl)), 100 * float(np.mean(inl >= GATE))


def fig5(args):
    ck = Checks(args.report_name or "fig_volume_outdated", script="make_fig_volumes.py")
    plt = style()
    run = FIG5["run"]
    sw = Sweep([export(FIG5["current"], run), export(FIG5["outdated"], run)], args.root)
    W = sweep_frame(sw)
    mc, mo = sw.metrics(0), sw.metrics(1)
    ac, ao = track_abs(FIG5["current"])[run], track_abs(FIG5["outdated"])[run]
    Tc, To = sw.est(0), sw.est(1)
    axis = pick_axis(args.view, [sw.offset(Tc, W)])
    lo, hi, voxel, vols = compound(sw, [sw.T_gt, Tc, To], W, args)
    pr = [project(v, n, axis, lo, voxel, args.slab) for v, n, _ in vols]
    vmax = float(np.percentile(vols[0][0][vols[0][1] > 0], 99.5)) or 1.0
    (xa, ya), vname = VIEW[axis]
    h_img = 1.75 * (hi - lo)[ya] / (hi - lo)[xa]
    fig, axs = plt.subplots(2, 2, figsize=(3.5, min(2.6, h_img + 0.95)),
                            gridspec_kw={"height_ratios": [max(h_img, 0.8), 0.42]})
    stats = [inlier_strip(axs[1, 0], R / FIG5["current"] / "poses.npz", run, BLUE),
             inlier_strip(axs[1, 1], R / FIG5["outdated"] / "poses.npz", run, RED)]
    axs[1, 0].set_ylabel("Inliers", fontsize=6, labelpad=1)
    i = sorted(track_abs(FIG5["current"])).index(run) + 1
    ck.say(f"P-rearr2, sweep {i} ({run}); per-sweep values, not the set medians of Table S5")
    for key, a, (med, passed) in (("own", ac, stats[0]), ("outdated", ao, stats[1])):
        ck.eq(f"{key} map, absolute", a, FIG5["expect"][f"{key} absolute"])
        ck.eq(f"{key} map, frames passing the gate (%)", passed, FIG5["expect"][f"{key} pass %"], nd=0)
        ck.eq(f"{key} map, median inliers", med, FIG5["expect"][f"{key} median inliers"], nd=0)
    ck.say(f"  (export medians, not drawn: own {mc['absolute_export']:.2f}, outdated {mo['absolute_export']:.2f}; "
           f"shape {mc['shape']:.2f} / {mo['shape']:.2f})")
    notes = [f"absolute {a:.2f} mm\n{p:.0f} % pass the gate\nmedian {m:.0f} inliers"
             for a, (m, p) in ((ac, stats[0]), (ao, stats[1]))]
    for k, (est, colour, title) in enumerate(((pr[1], BLUE, "P-rearr2's own map"), (pr[2], RED, "P-rearr1's map (outdated)"))):
        panel(axs[0, k], pr[0], est, axis, lo, hi, voxel, vmax, colour, args, f"({'ab'[k]})", notes[k])
        axs[0, k].set_title(title, fontsize=7, pad=2)
    legend(fig, [(GREY, "tracker (reference)"), (BLUE, "proposed system, own map"),
                 (RED, "proposed system, outdated map")], y=0.0, ncol=2)    # one row is wider than 3.5 in
    fig.tight_layout(rect=(0, 0.11, 1, 0.94))
    ck.say(f"  view {vname}; outside the grid: " + ", ".join(f"{d:.0f} %" for _, _, d in vols[1:]))
    save(fig, "fig_volume_outdated", ck, args)


def fig5_panels(args):
    """Fig. 4 (fig_volume_outdated) as separate files: fig4a (own map) and fig4b (outdated map), 43 mm wide, same crop
    box, view and mm per pixel, only the 10 mm bar; fig4_inliers.pdf (the two inlier strips, 400 gate dashed);
    fig4_legend.pdf."""
    global args_depth_down_global
    args_depth_down_global = args.depth_down
    ck = Checks(args.report_name or "fig_volume_outdated_panels", script="make_fig_volumes.py")
    plt = style()
    run = FIG5["run"]
    sw = Sweep([export(FIG5["current"], run), export(FIG5["outdated"], run)], args.root)
    W = sweep_frame(sw)
    ac, ao = track_abs(FIG5["current"])[run], track_abs(FIG5["outdated"])[run]
    Tc, To = sw.est(0), sw.est(1)
    axis = pick_axis(args.view, [sw.offset(Tc, W)])
    lo, hi, voxel, vols = compound(sw, [sw.T_gt, Tc, To], W, args)
    pr = [project(v, n, axis, lo, voxel, args.slab) for v, n, _ in vols]
    vmax = float(np.percentile(vols[0][0][vols[0][1] > 0], 99.5)) or 1.0
    box = footprint_box(pr, axis, lo, voxel)
    wmm, hmm = box[1] - box[0], box[3] - box[2]
    w_in = PANEL_W_MM / 25.4
    h_in = w_in * hmm / wmm
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    fs, figs = plt.subplots(1, 2, figsize=(3.5, 0.75)), []
    stats = [inlier_strip(fs[1][0], base(FIG5["current"]) / "poses.npz", run, BLUE),
             inlier_strip(fs[1][1], base(FIG5["outdated"]) / "poses.npz", run, RED)]
    fs[1][0].set_ylabel("Inliers", fontsize=6, labelpad=1)
    fs[0].tight_layout()
    for k, (est, colour, a, (med, passed), name) in enumerate(((pr[1], BLUE, ac, stats[0], "fig4a"),
                                                               (pr[2], RED, ao, stats[1], "fig4b"))):
        fig = plt.figure(figsize=(w_in, h_in))
        ax = fig.add_axes([0, 0, 1, 1])
        panel(ax, pr[0], est, axis, lo, hi, voxel, vmax, colour, args, label=None, note=None, bar=True, box=box)
        figs.append((fig, name))
        ck.say(f"{name}: Rearr-P2 {run}, {'own map' if k == 0 else 'outdated map of Rearr-P1'}: absolute {a:.2f} mm, "
               f"{passed:.0f} % pass the gate, median {med:.0f} inliers; view {VIEW[axis][1]}; {wmm:.1f} x {hmm:.1f} mm, "
               f"{w_in * args.dpi:.0f} x {h_in * args.dpi:.0f} px")
    from matplotlib.patches import Patch
    lf = plt.figure(figsize=(PANEL_W_MM / 25.4 * 2, 0.3))
    lf.legend(handles=[Patch(facecolor=c, edgecolor=c, label=l) for c, l in
                       [(GREY, "tracker (reference)"), (BLUE, "proposed system, own map"),
                        (RED, "proposed system, outdated map")]],
              loc="center", ncol=3, frameon=False, fontsize=7, handlelength=1.0, columnspacing=1.2)
    ck.write()
    for fig, name in figs:
        for ext in ("png", "pdf"):
            fig.savefig(out / f"{name}.{ext}", dpi=args.dpi, facecolor="white")
    fs[0].savefig(out / "fig4_inliers.pdf", facecolor="white", bbox_inches="tight", pad_inches=0.01)
    lf.savefig(out / "fig4_legend.pdf", facecolor="white", bbox_inches="tight", pad_inches=0.01)
    print(f"written: {out}/fig4a, fig4b (.png, .pdf), fig4_inliers.pdf, fig4_legend.pdf")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("fig3", "fig4", "fig4-panels", "fig5", "fig5-panels"):
        p = sub.add_parser(name)
        p.add_argument("--out", default="paper", help="folder of the PNG (main.tex reads it from paper/)")
        p.add_argument("--force", action="store_true", help="write the PNG even if a check failed")
        p.add_argument("--view", default="auto", choices=["auto", "skin", "bmode", "side"],
                       help="projection; auto = along the axis with the smallest displacement")
        p.add_argument("--slab", type=float, default=6.0, help="mm; 0 = whole volume")
        p.add_argument("--crop", type=float, default=20.0, help="mm around the reference volume")
        p.add_argument("--voxel", type=float, default=0.4)
        p.add_argument("--stride", type=int, default=2)
        p.add_argument("--max-voxels", type=float, default=4e7)
        p.add_argument("--fan-threshold", type=float, default=5.0)
        p.add_argument("--depth-down", action="store_true", help="draw the US depth axis pointing down")
        p.add_argument("--root", default=None, help="data folder if the JSON's root is not valid here")
        p.add_argument("--dpi", type=int, default=600)
        p.add_argument("--sweeps", nargs="+", default=None,
                       help="fig4 / fig4-panels: sweep per row instead of the default ('-' = keep), e.g. run-314 -")
        p.add_argument("--view-rows", nargs="+", default=None, choices=["skin", "bmode", "side"],
                       help="fig4 / fig4-panels: view per row (sweep), e.g. side bmode as in the paper")
        p.add_argument("--report-name", default=None, help="name of the check log (default: the figure name)")
        p.add_argument("--alt-root", default=None,
                       help="re-scored tracks (e.g. runs/paper_final/refit_correction/tracks/new-robust): the figure is "
                            "drawn from them; the checks against the paper's present values are reported, not enforced")
    args = ap.parse_args()
    if args.alt_root:
        global ALT
        ALT = Path(args.alt_root)

        def eq(self, what, got, expected, nd=2):
            self.say(f"  [value] {what}: {float(got):.{nd}f} (paper at present: {expected})")
            return True

        def true(self, what, cond, detail=""):
            self.say(f"  [{'yes' if cond else 'no'}] {what}{': ' + detail if detail else ''}")
            return True
        Checks.eq, Checks.true = eq, true
    {"fig3": fig3, "fig4": fig4, "fig4-panels": fig4_panels, "fig5": fig5, "fig5-panels": fig5_panels}[args.cmd](args)


if __name__ == "__main__":
    main()
