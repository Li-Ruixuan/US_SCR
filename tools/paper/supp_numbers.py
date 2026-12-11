"""
Numbers for the supplement (spec: supp_numbers.md of 11 Dec. 2026). Read only: existing results in runs/ and git
history, no training, mapping or ORB-SLAM3 run, no change to other scripts (their readers are imported).

Every item first recomputes a number already printed in the paper from the same file. If it does not match at the
printed precision, the item is reported as CHECK FAILED with both values and stops. If a source file is missing, the
item says so and stops; nothing is recomputed from poses.

  G1  error against the tracker (marker) distance, supplement S5: per run n frames, median distance, Spearman rho,
      error in 50 mm bands (2 s window); check: rho at 1 s against runs/polaris-track.md, mean error per run at 2 s
      against the paper; tracker noise and median distances from runs/polaris-check.md. -> fig_s_gt_distance.png
  G2  settings chosen on F1-val, supplement S1: training studies (anchors, oracle map) and the smoothing-window study
      (runs/track-2XX). -> f1val_settings.tex
  G3  two decimals for the supplement: the supplement rows of tools/paper/two_decimals.py plus three new rows.
      -> two_decimals_supp.md, and the full two_decimals.md with the new rows
  G4  per-sweep ORB-SLAM3 table (S6): copied from runs/paper_final/numbers/persweep_orbslam.tex and checked.
  P1  occlusion table, all ORB-SLAM3 modes: every cell of the spec checked against missing_numbers.json (M11).
  P2  Table S3 rows: posed share, median inliers, change size and errors checked against their files.

Run from the repo root (CPU, read only; G1 takes the longest, a few minutes per folder):
  /data2/u0137815/conda/envs/free/bin/python tools/paper/supp_numbers.py --check
  -> runs/paper_final/supp_numbers/: supp_numbers.json, supp_numbers_report.md, fig_s_gt_distance.png,
     f1val_settings.tex, occlusion_table.tex, table_s3_rows.tex, persweep_orbslam.tex, two_decimals.md (+ .json),
     two_decimals_supp.md (+ .json)
Options: --only G1 G2 ... (default: all), --out <folder>.
"""

import argparse
import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import traceback
from pathlib import Path

import numpy as np
import pandas as pd
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools"), str(REPO / "tools" / "paper")]
R = REPO / "runs"
OUT = R / "paper_final" / "supp_numbers"
GIT_OLD = "27adf4c3~1"          # commit before the F1-val design runs were cleaned up


# ------------------------------------------------------------------------------------------------ helpers
def f2(x):
    return f"{x:.2f}"


def same(value, printed):
    """Equal at the printed precision (printed given as a string)."""
    d = len(printed.split(".")[1]) if "." in printed else 0
    return round(float(value), d) == round(float(printed), d)


def item(id, values=None, n=None, expected=None, got=None, ok=None, sources=(), latex=None, note=""):
    return {"id": id, "values": values, "n": n, "check_expected": expected, "check_got": got, "check_ok": ok,
            "source_files": list(sources), "latex": latex, "note": note}


def failed(id, expected, got, sources, note=""):
    return item(id, expected=expected, got=got, ok=False, sources=sources, note="CHECK FAILED. " + note)


def missing(id, path, note=""):
    return item(id, ok=False, sources=[str(path)], note=f"SOURCE MISSING: {path}. {note}".strip())


def git_json(path):
    out = subprocess.run(["git", "show", f"{GIT_OLD}:{path}"], cwd=REPO, capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return json.loads(out.stdout)


def quiet(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


# ------------------------------------------------------------------------------------------------ G1
# headline runs of the paper at 2 s: (paper name, group, tracking folder, mean error printed in the paper)
G1_RUNS = [
    ("F1-test", "F1-test", "repro/track-v2map-3XX", "2.34"),
    ("F2-new", "F2", "track-v2map-4XXA", "5.04"),
    ("F2-small", "F2", "track-v2map-4XXB", "6.55"),
    ("F2-large", "F2", "track-v2map-4XXC", "9.40"),
    ("F2-subj2", "F2", "track-v2map-4XXD", "11.54"),
    ("F2-arm", "F2", "track-v2map-4XXE", "7.07"),
    ("P-ref", "Phantom", "track-v2map-5XXA-exam", "2.26"),
    ("P-rearr1", "Phantom", "track-v2map-5XXB-exam", "4.41"),
    ("P-rearr2", "Phantom", "track-v2map-5XXC-exam", "3.09"),
    ("P-people", "Phantom", "track-v2map-5XXD-exam", "2.19"),
    ("P-empty", "Phantom", "track-v2map-5XXE-exam", "5.86"),
]
# runs in runs/polaris-track.md (1 s) that are not headline runs: they enter the "all runs" range
# (runs/track-v2map-3XX is an early F1-test run without the camera correction, 12.86 mm: not used. The F1-test
#  section of polaris-track.md is runs/repro/track-v2map-3XX: check_polaris.py prints only the folder's last part.)
G1_EXTRA = [("P-ref, scan after the sweeps", "Phantom", "track-v2map-5XXA-after"),
            ("P-rearr1, generic scan", "Phantom", "track-v2map-5XXB-generic")]
BAND = 50.0


def g1_frames(folder, window):
    """Per frame of a tracking run: US-image error (smoothed over window s, as scr_anchor.py track and
    tools/check_polaris.py --track) and the marker distance along the tracker axis. Also the mean over sweeps of the
    per-sweep median error."""
    from check_polaris import geometry
    from dataloader import RPRConfig, RPRDataset, load_hand_eye, test_sweeps
    from scr_anchor import smooth_poses, us_errors
    from check_polaris import us_points_marker
    d = R / folder
    for f in ("scr_track.json", "poses.json", "poses.npz"):
        if not (d / f).exists():
            raise FileNotFoundError(d / f)
    P = us_points_marker(REPO / "calib_matrix.csv")
    T_mc = load_hand_eye(REPO / "T_marker_cam.npy", "mm")
    Pc = np.linalg.inv(T_mc) @ P
    a = json.load(open(d / "scr_track.json"))["args"]
    meta = json.load(open(d / "poses.json"))
    X = np.asarray(meta["cam_calib"], float) if meta.get("cam_calib") is not None else np.eye(4)
    root = Path(a["test_root"])
    ds = quiet(RPRDataset, root, test_sweeps(root, a.get("test_runs")), [], RPRConfig(T_marker_cam=T_mc, image_size=(360, 640)))
    z_npz = np.load(d / "poses.npz")
    E, Z, per = [], [], []
    for sw in ds.runs:
        r = ds.runs[sw]
        rows, T, inl = z_npz[f"{sw}_rows"], z_npz[f"{sw}_T"] @ X, z_npz[f"{sw}_inl"]
        seg_of = {int(x): k for k, s in enumerate(r["segments"]) for x in s}
        sid = np.array([seg_of[int(x)] for x in rows])
        segs = [s for s in (np.flatnonzero(sid == k) for k in range(len(r["segments"]))) if len(s) > 1]
        t = r["stamps"][rows]
        Ts = np.full_like(T, np.nan)
        for s in segs:
            Ts[s] = smooth_poses(t[s], T[s], inl[s], window)
        T_gt = r["T_world_cam"][rows]
        err, _ = us_errors(Ts, T_gt, Pc, segs, steps=(1,))
        z, _ = geometry(T_gt @ np.linalg.inv(T_mc))
        f = np.isfinite(err)
        E.append(err[f]), Z.append(z[f])
        if f.any():
            per.append(float(np.nanmedian(err)))
    return np.concatenate(E), np.concatenate(Z), float(np.mean(per)), len(per)


def g1_polaris_check():
    """Session summary of runs/polaris-check.md: median distance (mm) and tracker noise at the US image (mm)."""
    p = R / "polaris-check.md"
    out = {}
    for line in open(p):
        m = re.match(r"\| (train_\dXX) \| \d+ \| (\d+) \| [\d.]+ \| \d+ \| [\d.]+ \| \*\*([\d.]+)\*\* \|", line)
        if m:
            out[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    return out


def g1_polaris_track():
    """Spearman rho per folder printed in runs/polaris-track.md (1 s)."""
    out, cur = {}, None
    for line in open(R / "polaris-track.md"):
        m = re.match(r"### (\S+) \(", line)
        if m:
            cur = m.group(1)
        m = re.match(r"Spearman correlation of error and distance over all frames: ([+-][\d.]+)", line)
        if m and cur:
            out[cur] = m.group(1)
    return out


def g1(out):
    src = [str(R / "polaris-check.md"), str(R / "polaris-track.md")]
    if not (R / "polaris-check.md").exists() or not (R / "polaris-track.md").exists():
        return [missing("G1", "runs/polaris-check.md or runs/polaris-track.md")]
    res = []
    # check 1: rho at 1 s for the folders of polaris-track.md that the paper uses (as in the spec), same file
    printed = g1_polaris_track()
    chk = {"repro/track-v2map-3XX": "F1-test", "track-v2map-5XXC-exam": "P-rearr2", "track-v2map-5XXD-exam": "P-people",
           "track-v2map-5XXE-exam": "P-empty"}
    key = lambda f: Path(f).name                                 # the heading of polaris-track.md
    got = {}
    for folder in tqdm(chk, desc="G1 check, rho at 1 s", leave=False):
        E, Z, _, _ = g1_frames(folder, 1.0)
        got[folder] = float(pd.Series(E).corr(pd.Series(Z), method="spearman"))
    bad = {chk[f]: (printed.get(key(f)), f"{got[f]:+.2f}") for f in chk
           if printed.get(key(f)) is None or not same(got[f], printed[key(f)])}
    if bad:
        return [failed("G1", {chk[f]: printed.get(key(f)) for f in chk}, {chk[f]: f"{got[f]:+.2f}" for f in chk},
                       src, f"Spearman rho at 1 s does not reproduce runs/polaris-track.md: {bad}")]
    # check 2: mean error per run at 2 s against the paper
    runs, per_run = G1_RUNS + [(n, g, f, None) for n, g, f in G1_EXTRA], {}
    for name, group, folder, paper in tqdm(runs, desc="G1 runs at 2 s"):
        try:
            E, Z, mean, ns = g1_frames(folder, 2.0)
        except FileNotFoundError as e:
            return [missing("G1", e)]
        per_run[name] = dict(group=group, folder=f"runs/{folder}", E=E, Z=Z, mean=mean, sweeps=ns, paper=paper,
                             headline=paper is not None)
    bad = {n: (v["paper"], f2(v["mean"])) for n, v in per_run.items() if v["paper"] and not same(v["mean"], v["paper"])}
    if bad:
        return [failed("G1", "paper mean error per run (2 s)", bad, src + [v["folder"] for v in per_run.values()],
                       "the per-frame errors do not reproduce the paper's means")]
    # per run
    rows = {}
    for name, v in per_run.items():
        rho = float(pd.Series(v["E"]).corr(pd.Series(v["Z"]), method="spearman"))
        lo = np.floor(v["Z"].min() / BAND) * BAND
        edges = np.arange(lo, v["Z"].max() + BAND, BAND)
        bands = []
        for a, b in zip(edges[:-1], edges[1:]):
            e = v["E"][(v["Z"] >= a) & (v["Z"] < b)]
            if len(e):
                bands.append({"band_mm": [float(a), float(b)], "n": int(len(e)), "median": float(np.median(e)),
                              "p25": float(np.percentile(e, 25)), "p75": float(np.percentile(e, 75))})
        rows[name] = {"group": v["group"], "folder": v["folder"], "headline": v["headline"], "n_frames": int(len(v["E"])),
                      "median_distance_m": float(np.median(v["Z"]) / 1000), "spearman": rho, "mean_error": v["mean"],
                      "bands": bands}
    head = [r for r in rows.values() if r["headline"]]
    rng_all = [min(r["spearman"] for r in rows.values()), max(r["spearman"] for r in rows.values())]
    rng_head = [min(r["spearman"] for r in head), max(r["spearman"] for r in head)]
    pc = g1_polaris_check()
    dist = {g: pc[s][0] for g, s in (("F1-test", "train_3XX"), ("F2", "train_4XX"), ("Phantom", "train_5XX"))}
    noise = {g: pc[s][1] for g, s in (("F1-test", "train_3XX"), ("F2", "train_4XX"), ("Phantom", "train_5XX"))}
    exp_d = {"F1-test": "0.93", "F2": "0.88", "Phantom": "0.90"}
    exp_n = {"F1-test": "0.24", "F2": "0.25", "Phantom": "0.12"}
    bad = {g: (exp_d[g], f2(dist[g] / 1000)) for g in exp_d if not same(dist[g] / 1000, exp_d[g])}
    bad.update({f"noise {g}": (exp_n[g], f2(noise[g])) for g in exp_n if not same(noise[g], exp_n[g])})
    if bad:
        return [failed("G1", "median distance 0.93 / 0.88 / 0.90 m, noise 0.24 / 0.25 / 0.12 mm", bad, src)]
    sg = lambda x: f"${x:+.2f}$".replace("+", "{+}") if x >= 0 else f"${x:.2f}$"
    latex = {
        "median_distance": f"{f2(dist['F1-test'] / 1000)} / {f2(dist['F2'] / 1000)} / {f2(dist['Phantom'] / 1000)}\\,m",
        "tracker_noise": f"{f2(noise['F1-test'])} / {f2(noise['F2'])} / {f2(noise['Phantom'])}\\,mm",
        "rho_range_all_runs": f"{sg(rng_all[0])} to {sg(rng_all[1])}",
        "rho_range_headline_runs": f"{sg(rng_head[0])} to {sg(rng_head[1])}",
        "per_run": {n: f"{n}: $\\rho={r['spearman']:+.2f}$, {r['n_frames']} frames, median distance "
                       f"{r['median_distance_m']:.2f}\\,m" for n, r in rows.items()},
    }
    g1_figure(per_run, out / "fig_s_gt_distance.png")
    note = ("2 s window. Distance = marker origin along the tracker axis (the tracker volume starts at about 0.95 m). "
            "All runs = the 11 headline runs and " + ", ".join(n for n, _, _ in G1_EXTRA) +
            " (the runs of runs/polaris-track.md that are not headline runs). The printed -0.23 of supp.tex is "
            "P-rearr1 with the generic scan at 1 s. Median distance and tracker noise per dataset are from the raw "
            "tracker stream of all recordings (runs/polaris-check.md, column 'noise US image mm').")
    res.append(item("G1", values={"per_run": rows, "rho_range_all_runs": rng_all, "rho_range_headline_runs": rng_head,
                                  "median_distance_mm": dist, "tracker_noise_mm": noise},
                    n=len(rows), expected={"rho_1s": {chk[f]: printed[key(f)] for f in chk},
                                           "paper_means_2s": {n: v["paper"] for n, v in per_run.items() if v["paper"]}},
                    got={"rho_1s": {chk[f]: f"{got[f]:+.2f}" for f in chk},
                         "means_2s": {n: f2(v["mean"]) for n, v in per_run.items()}},
                    ok=True, sources=src + [v["folder"] for v in per_run.values()], latex=latex, note=note))
    return res


def g1_figure(per_run, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6})
    groups = ["F1-test", "F2", "Phantom"]
    fig, axs = plt.subplots(1, 3, figsize=(7.16, 2.2), sharey=False, constrained_layout=True)
    for ax, g in zip(axs, groups):
        rs = [v for v in per_run.values() if v["group"] == g and v["headline"]]
        E = np.concatenate([v["E"] for v in rs])
        Z = np.concatenate([v["Z"] for v in rs])
        lo, hi = np.floor(Z.min() / BAND) * BAND, np.ceil(Z.max() / BAND) * BAND
        edges = np.arange(lo, hi + BAND, BAND)
        c, med, q1, q3, n = [], [], [], [], []
        for a, b in zip(edges[:-1], edges[1:]):
            e = E[(Z >= a) & (Z < b)]
            if len(e) >= 30:
                c.append((a + b) / 2 / 1000), med.append(np.median(e)), q1.append(np.percentile(e, 25))
                q3.append(np.percentile(e, 75)), n.append(len(e))
        ax2 = ax.twinx()
        ax2.bar(c, n, width=BAND / 1000 * 0.85, color="0.88", zorder=0)
        ax2.set_yticks([])
        ax.set_zorder(ax2.get_zorder() + 1)
        ax.patch.set_visible(False)
        ax.fill_between(c, q1, q3, color="#2A78D6", alpha=0.22, lw=0)
        ax.plot(c, med, "-o", color="#2A78D6", ms=3, lw=1.2)
        ax.axvline(0.95, color="0.4", ls="--", lw=0.8)
        ax.text(0.952, 0.97, "tracker volume", transform=ax.get_xaxis_transform(), fontsize=6.5, color="0.35",
                va="top", ha="left")
        ax.set_title(f"{g} ({len(rs)} set{'s' if len(rs) > 1 else ''}, {len(E)} frames)", fontsize=8)
        ax.set_xlabel("marker distance to the tracker (m)")
        ax.set_ylim(bottom=0)
        for s in ("top",):
            ax.spines[s].set_visible(False)
    axs[0].set_ylabel("error at the US image (mm)")
    fig.savefig(path, dpi=300)
    plt.close(fig)


# ------------------------------------------------------------------------------------------------ G2
G2_TRAIN = [  # (label, run, eval subfolder, solver, printed median, printed p90 or None)
    ("First recipe", "s1-base-2XX", "eval_train_2XX_run-205+run-211", "PnP", "15.8", "31.3"),
    ("Fixed recipe", "s1-2XX", "eval_train_2XX_run-205+run-211", "PnP", "6.3", None),
    ("Fixed recipe", "s1-e60-2XX", "eval_train_2XX_run-205+run-211", "PnP", "5.4", None),
    ("Fixed recipe", "s1-e120-2XX", "eval_train_2XX_run-205+run-211", "PnP", "5.1", None),
    ("Fixed recipe, full resolution", "s3-full-2XX", "eval_train_2XX_run-205+run-211", "PnP", "7.3", "14.5"),
    ("Fixed recipe", "s1-e120-2XX", "eval_train_2XX_run-205+run-211_kabsch", "Kabsch", "3.4", "8.7"),
]
G2_WINDOW_DIR = "track-2XX"


def g2_read(run, sub):
    """(scr_eval.json, config.json, source) from runs/ or, for runs cleaned up, from git history."""
    e, c = R / run / sub / "scr_eval.json", R / run / "config.json"
    if e.exists() and c.exists():
        return json.load(open(e)), json.load(open(c)), [f"runs/{run}/{sub}/scr_eval.json", f"runs/{run}/config.json"]
    ej, cj = git_json(f"runs/{run}/{sub}/scr_eval.json"), git_json(f"runs/{run}/config.json")
    if ej is None or cj is None:
        return None, None, [f"runs/{run}/{sub}/scr_eval.json"]
    return ej, cj, [f"git {GIT_OLD}:runs/{run}/{sub}/scr_eval.json", f"git {GIT_OLD}:runs/{run}/config.json"]


def g2(out):
    res, rows, src, bad = [], [], [], {}
    for label, run, sub, solver, p_med, p_p90 in tqdm(G2_TRAIN, desc="G2 training studies", leave=False):
        ev, cf, s = g2_read(run, sub)
        src += s
        if ev is None:
            return [missing("G2", s[0], "F1-val training study")]
        a, args = ev["all"], cf["args"]
        med, p90 = a["err_mm_mean_of_sweep_medians"], a["err_mm_p90"]
        if not same(med, p_med) or (p_p90 and not same(p90, p_p90)):
            bad[f"{run} {solver}"] = (f"{p_med} / {p_p90}", f"{f2(med)} / {f2(p90)}")
        h, w = args["image_size"]
        rows.append({"label": label, "run": run, "input": f"{h}x{w}", "solver": solver, "epochs": int(args["epochs"]),
                     "median": med, "p90": p90, "frames": int(a["frames"]), "sweeps": len(ev["per_sweep"]),
                     "printed": f"{p_med}" + (f" / {p_p90}" if p_p90 else "")})
    if bad:
        return [failed("G2", "printed F1-val anchors", bad, src)]
    tex = ["% generated by tools/paper/supp_numbers.py (G2); F1-val, oracle map, anchors once per 30 rows (77 frames, "
           "2 sweeps); median = mean of the per-sweep medians, p90 over all frames",
           "\\begin{tabular}{@{}lcccc@{}}", "\\toprule",
           "Model & Input & Solver & Epochs & Anchor error, median / p90 (mm)\\\\", "\\midrule"]
    for r in rows:
        h, w = r["input"].split("x")
        tex.append(f"{r['label']} & ${h}\\times{w}$ & {r['solver']} & {r['epochs']} & {f2(r['median'])} / {f2(r['p90'])}\\\\")
    tex += ["\\bottomrule", "\\end{tabular}"]
    res.append(item("G2a", values=rows, n=len(rows), expected={r["run"] + " " + r["solver"]: r["printed"] for r in rows},
                    got={r["run"] + " " + r["solver"]: f"{f2(r['median'])} / {f2(r['p90'])}" for r in rows}, ok=True,
                    sources=src, latex="\n".join(tex),
                    note="medians are the mean of the per-sweep medians (the printed 6.3 / 5.4 / 7.3 are this, not the "
                         "pooled median); p90 pooled over all frames. Three runs (s1-2XX, s1-e60-2XX, s3-full-2XX) "
                         f"are read from git ({GIT_OLD})."))
    # smoothing windows: F1-val, oracle map (runs/track-2XX)
    p = R / G2_WINDOW_DIR / "scr_track.json"
    if not p.exists():
        res.append(missing("G2b", p, "no per-window result file: the window table is not made"))
        return res
    d = json.load(open(p))
    ps, args = d["per_sweep"], d["args"]
    def mean_of(key, field):
        v = [s[field] for s in ps[key].values() if np.isfinite(s[field])]
        return float(np.mean(v))
    if not same(mean_of("smoothed 2 s", "us_median"), "3.35"):
        res.append(failed("G2b", "F1-val oracle, 2 s: 3.35", f2(mean_of("smoothed 2 s", "us_median")), [str(p)]))
        return res
    wrows = []
    for key in ps:
        m = re.match(r"(raw)|smoothed ([\d.]+) s|real time ([\d.]+) s, delay ([\d.]+) s", key)
        if not m:
            continue
        kind = "none" if m.group(1) else ("offline" if m.group(2) else ("causal" if float(m.group(4)) == 0 else "real time"))
        W = None if m.group(1) else float(m.group(2) or m.group(3))
        L = None if not m.group(4) else float(m.group(4))
        wrows.append({"key": key, "smoothing": kind, "window_s": W, "delay_s": L,
                      "error": mean_of(key, "us_median"), "jitter": mean_of(key, "step_8rows")})
    tex = ["% generated by tools/paper/supp_numbers.py (G2); F1-val, oracle map (runs/track-2XX), 2 sweeps; "
           "error = mean over sweeps of the median US-image error; jitter = mean change of the error over 8 rows",
           "\\begin{tabular}{@{}lccc@{}}", "\\toprule",
           "Smoothing & Window, delay (s) & Error (mm) & Jitter (mm)\\\\", "\\midrule"]
    for r in wrows:
        wd = "--" if r["window_s"] is None else (f"{r['window_s']:g}" + ("" if r["delay_s"] is None else f", {r['delay_s']:g}"))
        tex.append(f"{r['smoothing']} & {wd} & {f2(r['error'])} & {f2(r['jitter'])}\\\\")
    tex += ["\\bottomrule", "\\end{tabular}"]
    res.append(item("G2b", values=wrows, n=len(wrows), expected="F1-val oracle 2 s = 3.35 (supp l. 163)",
                    got=f2(mean_of("smoothed 2 s", "us_median")), ok=True, sources=[f"runs/{G2_WINDOW_DIR}/scr_track.json"],
                    latex="\n".join(tex), note=f"checkpoint {args.get('ckpt')}; no camera correction (oracle map)"))
    (out / "f1val_settings.tex").write_text(res[0]["latex"] + "\n\n" + res[1]["latex"] + "\n")
    return res


# ------------------------------------------------------------------------------------------------ G3
def g3(out):
    import two_decimals as td
    new = [
        td.Row("S3a", "Table S3; supp l. 150", "P-ref's map on P-rearr2: the two posed sweeps (run-523; run-524)",
               "32.5; 85.0", td.ab(lambda: td.track_sweep("track-v2map-5XXC-oldA", "run-523"),
                                   lambda: td.track_sweep("track-v2map-5XXC-oldA", "run-524")),
               "runs/track-v2map-5XXC-oldA", note="the 58.7 (row D1b) is the mean of these two; 6 sweeps have no pose"),
        td.Row("S5a", "Table S5 (supp l. 194)", "Classical system, own scans, mean of F2-small to F2-arm", "4.90",
               lambda: (float(np.mean([td.system(f"sys-classical-r-{s}")[0] for s in td.F2[1:]])), 4),
               "runs/sys-classical-r-4XX{B,C,D,E}"),
        td.Row("S5b", "Table S5 (supp l. 195); supp l. 163", "Classical system, pooled scans, mean of F2-small to F2-arm",
               "13.93", lambda: (float(np.mean([td.system(f"sys-classical-pool-{s}")[0] for s in td.F2[1:]])), 4),
               "runs/sys-classical-pool-4XX{B,C,D,E}"),
    ]
    supp = [r for r in td.ROWS if re.search(r"supp|Table S", r["where"])] + new
    res = [td.evaluate(r) for r in tqdm(supp, desc="G3 supplement rows", leave=False)]
    cnt = td.report(res, out / "two_decimals_supp.md")
    full = [td.evaluate(r) for r in tqdm(td.ROWS + new, desc="G3 all rows", leave=False)]
    td.report(full, out / "two_decimals.md")
    diff = [r for r in res if r["status"] in ("DIFF", "ERROR")]
    return [item("G3", values={r["id"]: r["new"] or r["printed"] for r in res}, n=len(res),
                 expected={r["id"]: r["printed"] for r in res}, got={r["id"]: r["new"] for r in res},
                 ok=not any(r["status"] == "ERROR" for r in res),
                 sources=["tools/paper/two_decimals.py (rows imported)"] + sorted({r["source"] for r in res}),
                 latex={r["id"]: r["new"] for r in res if r["new"]},
                 note="totals " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) +
                      ". DIFF = the printed value is not the new one rounded; the row note says why. "
                      "Rows: " + "; ".join(f"{r['id']} {r['status']}" for r in diff))]


# ------------------------------------------------------------------------------------------------ G4
G4_PAPER_OURS = {"F1-test": "2.34", "F2-new": "5.04", "F2-small": "6.55", "F2-large": "9.40", "F2-subj2": "11.54",
                 "F2-arm": "7.07", "P-ref": "2.26", "P-rearr1": "4.41", "P-rearr2": "3.09", "P-people": "2.19",
                 "P-empty": "5.86"}


def g4(out):
    src_tex = R / "paper_final" / "numbers" / "persweep_orbslam.tex"
    src_csv = R / "paper_final" / "numbers" / "persweep_orbslam.csv"
    for p in (src_tex, src_csv):
        if not p.exists():
            return [missing("G4", p)]
    df = pd.read_csv(src_csv)
    tex = src_tex.read_text()
    checks, bad = {}, {}
    checks["rows"] = len(df)
    if len(df) != 63:
        bad["rows"] = (63, len(df))
    names = set(df["set"])
    if names != set(G4_PAPER_OURS):
        bad["names"] = (sorted(G4_PAPER_OURS), sorted(names))
    if "\\begin{longtable}" not in tex or "\\end{longtable}" not in tex:
        bad["longtable"] = ("longtable environment", "not found")
    for s, p in G4_PAPER_OURS.items():
        m = df.loc[df["set"] == s, "ours"].mean()
        if not same(m, p):
            bad[f"{s} proposed"] = (p, f2(m))
    f2sets = ["F2-new", "F2-small", "F2-large", "F2-subj2", "F2-arm"]
    loc_f1 = df.loc[df["set"] == "F1-test", "loc"].mean()
    loc_f2 = float(np.mean([df.loc[df["set"] == s, "loc"].mean() for s in f2sets]))
    if not same(loc_f1, "1.85"):
        bad["F1-test ORB-SLAM3 loc"] = ("1.85", f2(loc_f1))
    if not same(loc_f2, "8.37"):
        bad["F2 ORB-SLAM3 loc"] = ("8.37", f2(loc_f2))
    if bad:
        return [failed("G4", "63 rows, paper names, longtable, per-set means = paper (Tables II, IV, V)", bad,
                       [str(src_tex), str(src_csv)])]
    shutil.copy(src_tex, out / "persweep_orbslam.tex")
    shutil.copy(src_csv, out / "persweep_orbslam.csv")
    caption = ("\\caption{Per-sweep US-image error (mm, median per sweep, 2\\,s smoothing) and share of frames with a "
               "pose (\\%) of the proposed system and of ORB-SLAM3 in three modes: full SLAM (trajectory refined at "
               "shutdown), localisation only (run 1) and each frame relocalised.}")
    return [item("G4", values={"rows": len(df), "loc_mean_F1-test": loc_f1, "loc_mean_F2": loc_f2}, n=len(df),
                 expected={"rows": 63, "F1-test loc": "1.85", "F2 loc": "8.37", **G4_PAPER_OURS},
                 got={"rows": len(df), "F1-test loc": f2(loc_f1), "F2 loc": f2(loc_f2),
                      **{s: f2(df.loc[df["set"] == s, "ours"].mean()) for s in G4_PAPER_OURS}}, ok=True,
                 sources=[str(src_tex.relative_to(REPO)), str(src_csv.relative_to(REPO))], latex=caption,
                 note="copied unchanged. It is a full longtable environment (2 s window for all columns). supp.tex "
                      "does not load longtable: add \\usepackage{longtable}. Put the caption after \\begin{longtable}"
                      "{...} and end it with \\\\.")]


# ------------------------------------------------------------------------------------------------ P1
P1_SPEC = {  # (set, occluder) -> cells as printed in the spec: mean (worst) / shape
    ("P-rearr1", "none"): ["4.41 (6.34) / 2.81", "1.79 (3.00) / 1.22", "1.70 (2.76) / 1.18", "1.62 (2.69) / 1.20"],
    ("P-rearr1", "30 %"): ["5.15 (7.46) / 3.38", "1.76 (2.87) / 1.45", "17.88 (131.92) / 6.17", "1.78 (2.87) / 1.59"],
    ("P-rearr1", "60 %"): ["5.25 (8.38) / 3.88", "6.89 (38.65) / 7.41", "3.34 (13.02) / 8.41", "1.83 (2.92) / 1.50"],
    ("P-rearr2", "none"): ["3.09 (5.00) / 1.76", "1.66 (2.02) / 1.08", "2.04 (2.22) / 1.09", "2.27 (2.66) / 1.04"],
    ("P-rearr2", "30 %"): ["3.53 (6.03) / 2.27", "2.11 (2.57) / 1.15", "2.46 (2.90) / 1.35", "2.00 (2.24) / 1.30"],
    ("P-rearr2", "60 %"): ["3.86 (6.58) / 2.80", "2.66 (3.29) / 1.82", "2.40 (2.74) / 2.21", "1.81 (2.20) / 1.35"],
}


def p1(out):
    p = R / "paper_final" / "numbers" / "missing_numbers.json"
    if not p.exists():
        return [missing("P1", p)]
    m11 = next((x for x in json.load(open(p)) if x.get("id") == "M11"), None)
    if m11 is None:
        return [missing("P1", f"{p} (item M11)")]
    bad, got = {}, {}
    for (s, occ), cells in P1_SPEC.items():
        v = m11["values"].get(f"{s}, {occ}")
        if v is None:
            bad[f"{s}, {occ}"] = ("row", "missing in M11")
            continue
        for mode, cell in zip(("ours", "online", "loc", "reloc"), cells):
            x = v[mode]
            g = f"{f2(x['mean'])} ({f2(x['worst'])}) / {f2(x['shape'])}"
            got[f"{s}, {occ}, {mode}"] = g
            if g != cell:
                bad[f"{s}, {occ}, {mode}"] = (cell, g)
    if bad:
        return [failed("P1", "cells of the spec", bad, [str(p)])]
    occ_tex = {"none": "none", "30 %": "30\\,\\%", "60 %": "60\\,\\%"}
    set_tex = {"P-rearr1": "\\Prearra{}", "P-rearr2": "\\Prearrb{}"}
    lines = ["\\begin{table*}[!tb]",
             "  \\caption{Occlusion by a synthetic occluder, all ORB-SLAM3 modes (phantom, exam-view scan): absolute "
             "error, mean (worst sweep) / shape error (mm, lower is better), 2\\,s smoothing. ORB-SLAM3 values are "
             "single runs.}",
             "  \\label{tab:s_occlusion}", "  \\centering", "  \\scriptsize", "  \\setlength{\\tabcolsep}{4pt}",
             "  \\begin{tabular}{@{}llcccc@{}}", "    \\toprule",
             "    Set & Occluder & Proposed & Full SLAM, online poses & Localisation only & Each frame relocalised\\\\",
             "    \\midrule"]
    prev = None
    for (s, occ), cells in P1_SPEC.items():
        lines.append(f"    {set_tex[s] if s != prev else ''} & {occ_tex[occ]} & " + " & ".join(cells) + "\\\\")
        prev = s
    lines += ["    \\bottomrule", "  \\end{tabular}", "\\end{table*}"]
    (out / "occlusion_table.tex").write_text("\n".join(lines) + "\n")
    return [item("P1", values=got, n=24, expected="the 24 cells of the spec", got="all equal", ok=True,
                 sources=[str(p.relative_to(REPO)) + " (M11)"], latex="\n".join(lines),
                 note="2 s window for every column; ORB-SLAM3 single runs; 'Full SLAM, online poses' = as tracked")]


# ------------------------------------------------------------------------------------------------ P2
P2_ROWS = [  # (set, map, check id, scene-change pair, printed: passed %, inliers, error text)
    ("P-rearr1", "P-ref's", "e4-a-on-b", "P-ref:P-rearr1", "100", "1126"),
    ("P-rearr2", "P-ref's", "e4-a-on-c", "P-ref:P-rearr2", "5", "23"),
    ("P-rearr2", "P-rearr1's", "e4-b-on-c", "P-rearr1:P-rearr2", "18", "102"),
    ("P-empty", "P-rearr2's", "e4-c-on-e", "P-rearr2:P-empty", "56", "450"),
]
P2_COV = {"e4-a-on-b": "91", "e4-a-on-c": "84", "e4-b-on-c": "94", "e4-c-on-e": "96"}   # as printed in Table S3


def p2(out):
    pc, ps = R / "paper" / "check" / "check.json", R / "paper_final" / "numbers" / "scene_change.json"
    for p in (pc, ps):
        if not p.exists():
            return [missing("P2", p)]
    entries = {e["id"]: e for _, es in json.load(open(pc)) for e in es}
    sc = json.load(open(ps))["pairs"]
    bad, rows = {}, []
    for s, mp, cid, pair, p_pass, p_inl in P2_ROWS:
        e = entries.get(cid)
        if e is None or pair not in sc:
            return [missing("P2", f"{pc} id {cid} or {ps} pair {pair}")]
        v = e["values"]
        passed, inl = round(v["posed_raw"]), int(v["inliers"])
        if str(passed) != p_pass or str(inl) != p_inl:
            bad[cid] = (f"{p_pass} / {p_inl}", f"{passed} / {inl}")
        rows.append(dict(set=s, map=mp, id=cid, folder=e.get("folder"), changed=sc[pair]["changed_20_pct"],
                         passed=passed, inliers=inl, abs=v["abs"], shape=v.get("shape"), n=v["n"],
                         p90=v.get("p90"), per_sweep=v.get("per_sweep")))
    if bad:
        return [failed("P2", "passed % / median inliers as in the spec", bad, [str(pc)])]
    # error cell per row, from the same check entries (P-ref's map on P-rearr2: the two posed sweeps)
    set_tex = {"P-rearr1": "\\Prearra{}", "P-rearr2": "\\Prearrb{}", "P-empty": "\\Pempty{}"}
    map_tex = {"P-ref's": "\\Pref{}'s", "P-rearr1's": "\\Prearra{}'s", "P-rearr2's": "\\Prearrb{}'s"}
    lines = ["% Table S3 rows: Set & Map & Changed (%) & Cov. (%) & Passed (%) & Median inliers & Error",
             "% generated by tools/paper/supp_numbers.py (P2); Cov. kept as printed (no result file: it was computed "
             "from raw poses by rgbd-us/tools/check_coverage.py)"]
    for r in rows:
        if r["id"] == "e4-a-on-b":
            err = f"{f2(r['abs'])} / {f2(r['shape'])}"
        elif r["id"] == "e4-a-on-c":
            sw = sorted(x for x in r["per_sweep"].values() if x == x)
            err = f"{f2(r['abs'])} ({r['n']} of 8 sweeps posed: {' and '.join(f2(x) for x in sw)})"
        elif r["id"] == "e4-c-on-e":
            err = f"{f2(r['abs'])} (90th percentile {f2(r['p90'])})"
        else:
            err = f2(r["abs"])
        r["error_latex"] = err
        lines.append(f"    {set_tex[r['set']]} & {map_tex[r['map']]} & {r['changed']:.0f} & {P2_COV[r['id']]} & "
                     f"{r['passed']} & {r['inliers']} & {err}\\\\")
    (out / "table_s3_rows.tex").write_text("\n".join(lines) + "\n")
    return [item("P2", values=rows, n=len(rows), expected={c: f"{a} / {b}" for _, _, c, _, a, b in P2_ROWS},
                 got={r["id"]: f"{r['passed']} / {r['inliers']}" for r in rows}, ok=True,
                 sources=[str(pc.relative_to(REPO)), str(ps.relative_to(REPO))], latex="\n".join(lines[2:]),
                 note="Passed = share of sweep frames passing the 400-inlier gate before smoothing (check.json "
                      "'posed_raw'); the median inliers are over all sweep frames of the set. Changed = share of the "
                      "sweep-view surface more than 20 mm from the earlier scan (scene_change.json), as an integer. "
                      "The per-sweep values in the error cell are rounded to two decimals in check.json; their "
                      "unrounded values are in two_decimals_supp.md, row S3a. Cov.: SOURCE MISSING, kept as printed.")]


# ------------------------------------------------------------------------------------------------ report
ITEMS = {"G1": g1, "G2": g2, "G3": g3, "G4": g4, "P1": p1, "P2": p2}


def report(res, out):
    L = ["# Supplement numbers (tools/paper/supp_numbers.py)", "",
         "Read only. Every item first reproduces a printed number from the same file; CHECK FAILED or SOURCE MISSING "
         "stops the item. Paste the LaTeX below; full values in `supp_numbers.json`.", "",
         "| id | check | expected | got | n | sources | note |", "|---|---|---|---|---|---|---|"]
    def short(x, k=300):
        s = json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x
        return (s[:k] + " ...") if len(s) > k else s
    for r in res:
        ok = {True: "ok", False: "**FAILED**", None: "–"}[r["check_ok"]]
        L.append(f"| {r['id']} | {ok} | {short(r['check_expected'])} | {short(r['check_got'])} | {r['n'] or '–'} | "
                 f"{'<br>'.join('`' + s + '`' for s in r['source_files'][:6])}{' ...' if len(r['source_files']) > 6 else ''} | "
                 f"{r['note']} |")
    for r in res:
        if not r["latex"]:
            continue
        L += ["", f"## {r['id']}", ""]
        if r["id"] == "G1":
            v = r["values"]
            L += ["| run | group | headline | frames | median distance (m) | Spearman rho | mean error (mm) |",
                  "|---|---|---|---|---|---|---|"]
            for n, x in v["per_run"].items():
                L.append(f"| {n} | {x['group']} | {'yes' if x['headline'] else 'no'} | {x['n_frames']} | "
                         f"{x['median_distance_m']:.2f} | {x['spearman']:+.2f} | {x['mean_error']:.2f} |")
            L += ["", "```latex"] + [f"% {k}: {s}" if isinstance(s, str) else f"% {k}:\n" + "\n".join(f"%   {t}" for t in s.values())
                                     for k, s in r["latex"].items()] + ["```"]
        elif isinstance(r["latex"], dict):
            L += ["| row | new LaTeX |", "|---|---|"] + [f"| {k} | {s} |" for k, s in r["latex"].items()]
        else:
            L += ["```latex", r["latex"], "```"]
    (out / "supp_numbers_report.md").write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--only", nargs="*", default=list(ITEMS), choices=list(ITEMS))
    ap.add_argument("--check", action="store_true", help="print every failed check")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    res = []
    for k in tqdm(args.only, desc="items"):
        try:
            res += ITEMS[k](out)
        except Exception as e:                                       # noqa: BLE001
            res.append(item(k, ok=False, note=f"ERROR {type(e).__name__}: {e}"))
            traceback.print_exc()
        tqdm.write(f"{k}: " + ", ".join(f"{r['id']} {'ok' if r['check_ok'] else 'FAILED'}" for r in res if r["id"].startswith(k)))
    prev = out / "supp_numbers.json"
    if set(args.only) != set(ITEMS) and prev.exists():              # --only: keep the other items of the last run
        old = [r for r in json.load(open(prev)) if not any(r["id"].startswith(k) for k in args.only)]
        res = sorted(old + res, key=lambda r: (list(ITEMS).index(r["id"][:2]) if r["id"][:2] in ITEMS else 99, r["id"]))
    json.dump(res, open(out / "supp_numbers.json", "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    report(res, out)
    print(f"-> {out}/supp_numbers_report.md, supp_numbers.json and the .tex / .png files")
    if args.check:
        for r in res:
            if not r["check_ok"]:
                print(f"  {r['id']}: {r['note'][:400]}  expected {r['check_expected']}  got {r['check_got']}")


if __name__ == "__main__":
    main()
