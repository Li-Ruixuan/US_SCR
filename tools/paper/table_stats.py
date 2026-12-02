"""
rerun_plan.md H.3 / 5.9: every row of the supplement's ablation table (supp.tex, tab:s_ablation) as
absolute and shape error, mean +- SD over the sweeps (mean of per-sweep medians, SD ddof = 1), from runs/ only.
No training, no tracking: reads existing exports.

  absolute  per-sweep `us_median` of <track folder>/scr_track.json under the row's smoothing key
            (the value the paper already reports, e.g. 2.34 for the full system)
  shape     error after the best rigid fit of the whole sweep (tools/us_analysis.py sweep_metrics):
            * rows at "smoothed 2 s": straight from the exported poses <track folder>/poses/*.json
            * real-time / causal / no smoothing: the raw poses of <track folder>/poses.npz (times the camera
              calibration of poses.json) are smoothed again per segment with scr_anchor.smooth_poses and the
              row's window and delay, on the frames of the export; "no smoothing" uses the tracked frames only.
            The re-smoothing is checked first: at 2 s offline it must give the exported shape exactly.

Paired differences (bootstrap 10 000 x default_rng(0), Wilcoxon exact; tools/compare_stats.py paired) against
the full system for the F1-test rows, and refitted against "from F1-test" in the camera-correction block.

  python tools/paper/table_stats.py --out runs/paper_final/tables

Writes <out>/stats_long.csv (one line per row and sweep), <out>/s_ablation_rows.tex (the LaTeX rows) and
<out>/s_ablation.md (table with n, sweeps, paired differences, sources). Row "PnP instead of Kabsch" has no
source (scr_anchor.py track has no PnP option) and is listed as missing.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools")]
from scr_anchor import smooth_poses          # noqa: E402  the tracker's own smoothing
from us_analysis import sweep_metrics        # noqa: E402  the shape metric of us_analysis.py shape
from compare_stats import paired             # noqa: E402

OFF = "smoothed 2 s"
RT = "real time 1 s, delay 0.25 s"           # main.tex: last 1 s, output 0.25 s later
CAUSAL = "real time 0.25 s, delay 0 s"       # main.tex: last 0.25 s, no delay
SMOOTH = {OFF: (2.0, None), RT: (1.0, 0.25), CAUSAL: (0.25, 0.0), "raw": (None, None)}

# (block, label, data macro, track folder, scr_track key, reference row id for the paired difference)
ROWS = [
    ("", "Full system", r"\Ftest{}", "runs/repro/track-v2map-3XX", OFF, None),
    ("Protocol and smoothing", "Scan before the sweeps only", r"\Ftest{}", "runs/track-v2map-3XX-room301", OFF, 0),
    ("Protocol and smoothing", "Real-time smoothing", r"\Ftest{}", "runs/repro/track-v2map-3XX", RT, 0),
    ("Protocol and smoothing", "Causal smoothing", r"\Ftest{}", "runs/repro/track-v2map-3XX", CAUSAL, 0),
    ("Protocol and smoothing", "No smoothing", r"\Ftest{}", "runs/repro/track-v2map-3XX", "raw", 0),
    ("Mapping", "Without loop closures", r"\Ftest{}", "runs/repro/track-v2map-3XX-noloops", OFF, 0),
    ("Mapping", r"Without correction $\Tcorr$", r"\Ftest{}", "runs/repro/track-v2map-3XX-nocalib", OFF, 0),
    ("Training and localisation", "20 epochs", r"\Ftest{}", "runs/track-abl-3XX-e20", OFF, 0),
    ("Training and localisation", "40 epochs", r"\Ftest{}", "runs/track-abl-3XX-e40", OFF, 0),
    ("Training and localisation", "80 epochs", r"\Ftest{}", "runs/track-abl-3XX-e80", OFF, 0),
    ("Training and localisation", "PnP instead of Kabsch", r"\Ftest{}", None, None, 0),
    ("Training and localisation", "Geometric augmentation", r"\Ftest{}", "runs/track-abl-3XX-aug", OFF, 0),
    ("Training and localisation", "Full-resolution input", r"\Ftest{}", "runs/track-abl-3XX-fullres", OFF, 0),
    ("Camera correction across sessions", r"$\Tcorr$ from \Ftest{}", r"\Flarge{}", "runs/track-v2map-4XXC", OFF, None),
    ("Camera correction across sessions", r"$\Tcorr$ refitted", r"\Flarge{}", "runs/track-v2map-4XXC-owncalib", OFF, 13),
    ("Camera correction across sessions", r"$\Tcorr$ from \Ftest{}", r"\Fsubj{}", "runs/track-v2map-4XXD", OFF, None),
    ("Camera correction across sessions", r"$\Tcorr$ refitted", r"\Fsubj{}", "runs/track-v2map-4XXD-owncalib", OFF, 15),
]


def exports(trk):
    return {json.load(open(p))["run"]: p for p in sorted((REPO / trk / "poses").glob("*.json"))}


def shape_resmoothed(trk, export, W, lag):
    """Shape of one sweep with the raw poses smoothed again (W s window, delay lag; W None = raw)."""
    doc = json.load(open(export))
    z = np.load(REPO / trk / "poses.npz")
    X = json.load(open(REPO / trk / "poses.json")).get("cam_calib")
    X = np.eye(4) if X is None else np.asarray(X, float)
    run = doc["run"]
    pose = {int(r): (T @ X, k) for r, T, k in zip(z[f"{run}_rows"], z[f"{run}_T"], z[f"{run}_inl"])}
    T_cam_us = np.asarray(doc["T_cam_us"], float)
    frames = doc["frames"]
    for s in sorted({f["segment"] for f in frames}):
        idx = [i for i, f in enumerate(frames) if f["segment"] == s]
        t = np.array([frames[i]["t"] for i in idx])
        Tp = np.array([pose[frames[i]["row"]][0] if frames[i]["row"] in pose else np.full((4, 4), np.nan) for i in idx])
        w = np.array([pose[frames[i]["row"]][1] if frames[i]["row"] in pose else 0 for i in idx], float)
        Ts = Tp if W is None else smooth_poses(t, Tp, w, W, lag)
        for i, Tn in zip(idx, Ts):
            frames[i]["T_world_us_pred"] = (Tn @ T_cam_us).tolist()
    return sweep_metrics(doc, [])["shape"]


def row_values(trk, key):
    """{sweep: (absolute, shape)}."""
    ab = {s: v["us_median"] for s, v in json.load(open(REPO / trk / "scr_track.json"))["per_sweep"][key].items()}
    ex = exports(trk)
    if set(ex) != set(ab):
        raise SystemExit(f"{trk}: sweeps in poses/ {sorted(ex)} differ from scr_track.json {sorted(ab)}")
    W, lag = SMOOTH[key]
    out = {}
    for s in ab:
        sh = sweep_metrics(json.load(open(ex[s])), [])["shape"] if key == OFF else shape_resmoothed(trk, ex[s], W, lag)
        out[s] = (ab[s], sh)
    return out


def ms(v):
    v = np.asarray(v, float)
    return f"{v.mean():.2f} $\\pm$ {v.std(ddof=1):.2f}" if len(v) > 1 else f"{v.mean():.2f}"


def check_resmoothing():
    trk = "runs/repro/track-v2map-3XX"
    worst = 0.0
    for s, p in exports(trk).items():
        a = sweep_metrics(json.load(open(p)), [])["shape"]
        b = shape_resmoothed(trk, p, 2.0, None)
        worst = max(worst, abs(a - b))
    print(f"check: re-smoothed 2 s shape vs exported shape, largest difference {worst:.2e} mm", flush=True)
    if worst > 1e-6:
        raise SystemExit("re-smoothing does not reproduce the export: stop, the real-time / raw shape would be wrong")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="runs/paper_final/tables")
    args = ap.parse_args()
    out = REPO / args.out
    out.mkdir(parents=True, exist_ok=True)

    check_resmoothing()
    vals = []
    for i, (block, label, data, trk, key, ref) in enumerate(ROWS):
        if trk is None:
            vals.append(None)
            print(f"[{i}] {label}: no source (missing)", flush=True)
            continue
        v = row_values(trk, key)
        vals.append(v)
        a, s = [x[0] for x in v.values()], [x[1] for x in v.values()]
        print(f"[{i}] {label} ({data}, {trk}, {key}): n = {len(v)}, abs {ms(a)}, shape {ms(s)}".replace("$\\pm$", "±"), flush=True)

    with open(out / "stats_long.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["row", "block", "configuration", "data", "folder", "smoothing", "sweep", "absolute_mm", "shape_mm"])
        for i, (row, v) in enumerate(zip(ROWS, vals)):
            for s, (a, sh) in (v or {}).items():
                w.writerow([i, row[0], row[1], row[2], row[3], row[4], s, f"{a:.4f}", f"{sh:.4f}"])

    tex, md = [], ["# Ablation table (supp.tex, tab:s_ablation) from runs/", "",
                   "Mean ± SD over sweeps (mean of per-sweep medians, ddof = 1), mm. Absolute: `scr_track.json`; shape: "
                   "after the best rigid fit of each sweep. Δ = row − reference, paired over the common sweeps, "
                   "bootstrap 95 % CI (10 000 × `default_rng(0)`), Wilcoxon exact (smallest possible p with n = 5: 0.0625; no p below n = 5). 'ref. lower in' = sweeps where the reference row has the lower error. "
                   "Written by `tools/paper/table_stats.py`.", "",
                   "| # | Configuration | Data | n | Abs. | Shape | Δ abs. [CI], p, ref. lower in | Δ shape [CI], p | Source (smoothing) |",
                   "|---|---|---|---|---|---|---|---|---|"]
    block = None
    for i, ((b, label, data, trk, key, ref), v) in enumerate(zip(ROWS, vals)):
        if b != block and b:
            tex += [r"    \midrule", f"    \\multicolumn{{5}}{{@{{}}l}}{{\\emph{{{b}}}}}\\\\"]
        elif i == 1 and not b:
            tex.append(r"    \midrule")
        block = b
        if v is None:
            tex.append(f"    {label} & {data} & -- & \\NQ & \\NQ\\\\  % no source: scr_anchor.py track has no PnP option")
            md.append(f"| {i} | {label} | {data} | – | missing | missing | | | none: `scr_anchor.py track` has no PnP option |")
            continue
        a, s = [x[0] for x in v.values()], [x[1] for x in v.values()]
        tex.append(f"    {label} & {data} & {len(v)} & {ms(a)} & {ms(s)}\\\\")
        da = dsh = ""
        if ref is not None and vals[ref] is not None:
            r = vals[ref]
            for k, name in ((0, "a"), (1, "s")):
                p = paired({x: y[k] for x, y in r.items()}, {x: y[k] for x, y in v.items()}, np.random.default_rng(0))
                txt = f"{p['diff']:+.2f} [{p['lo']:+.2f}, {p['hi']:+.2f}], p = " + ("–" if np.isnan(p['p']) else f"{p['p']:.3g}")
                if k == 0:
                    da = txt + f", {p['wins_a']} / {p['n']}"          # wins_a: sweeps where the reference is lower
                else:
                    dsh = txt
        md.append(f"| {i} | {label} | {data} | {len(v)} | {ms(a)} | {ms(s)} | {da} | {dsh} | `{trk}` ({key}) |".replace("$\\pm$", "±"))
    md += ["", "Per sweep (absolute / shape, mm):", ""]
    for i, ((_, label, data, trk, key, _), v) in enumerate(zip(ROWS, vals)):
        if v:
            md.append(f"- [{i}] {label}, {data}: " + "; ".join(f"{s} {a:.2f} / {sh:.2f}" for s, (a, sh) in v.items()))
    md += ["", "Notes: 'No smoothing' shape uses the tracked frames only (every 2nd row with a pose); the other rows "
           "use every frame of the export. Real time = last 1 s, output 0.25 s later; causal = last 0.25 s, no delay "
           "(main.tex). 'Scan before the sweeps only' has n = 3 (run-315 to run-317)."]
    (out / "s_ablation_rows.tex").write_text("\n".join(tex) + "\n")
    (out / "s_ablation.md").write_text("\n".join(md) + "\n")
    print("\n".join(md[4:6 + len(ROWS)]))
    print(f"-> {out / 'stats_long.csv'}, {out / 's_ablation_rows.tex'}, {out / 's_ablation.md'}")


if __name__ == "__main__":
    main()
