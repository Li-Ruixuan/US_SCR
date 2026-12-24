"""
camera_correction_refit.md: fit the camera correction Tcorr (X in the code) on a room scan that belongs to no test map
and re-score every stored result of the proposed system with it. Re-scoring only: no training, no tracking, no
ORB-SLAM3 run; nothing in runs/ is overwritten (outputs in runs/paper_final/refit_correction/).

  1. scan choice (section 2, before any test error is computed): Val-F (runs/map-2XX, room-201 + 202), else room-503
     (runs/map-5XXA-after). Rule: >= 95 % of the room-scan images placed and median camera error <= 4.32 mm after
     the joint fit of the alignment A and X (scr_map.align_calib, exactly the current method).
  2. new X' = align_calib on the chosen scan; difference to the current X (from runs/repro/map-3XX).
  3. every map: A refitted with X' fixed (scr_map.map_errors(calib=X')), map error.
  4. every track: the stored raw poses (poses.npz, before X) are moved into the new map frame,
     T' = A'_map A_map^-1 T, and scored by `scr_anchor.py track` from this cache with X' (smoothing and scoring of the
     paper, unchanged code). The same is done first with A' = A and the current X: it must reproduce the stored values
     (reproduction check).

  python tools/paper/refit_correction.py              # sections 2-4 (report + per_sweep.csv)
"""

import argparse
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools")]
R = REPO / "runs"
OUT = R / "paper_final" / "refit_correction"
PY = sys.executable
CURRENT = R / "repro/map-3XX/map.json"                     # the current X: fitted on Ref-F1 (3XX)
RULE_PLACED, RULE_MEDIAN = 95.0, 4.32
CANDIDATES = [("Val-F (2XX), room-201 + room-202", R / "map-2XX"), ("room-503 (Ref-P, after the sweeps)", R / "map-5XXA-after")]

# (row, track folder, key in scr_track.json, sweeps or None, expected absolute / shape as printed or None)
ROWS = [
    ("Ref-P exam-view", "track-v2map-5XXA-exam", "smoothed 2 s", None, ("2.26", "1.90")),
    ("Ref-P generic", "track-v2map-5XXA-generic", "smoothed 2 s", None, ("13.57", "3.79")),
    ("Ref-F1 exam-view", "repro/track-v2map-3XX", "smoothed 2 s", None, ("2.34", "1.72")),
    ("Ref-F2 generic", "track-v2map-4XXA", "smoothed 2 s", None, ("5.04", "2.94")),
    ("Rearr-P1 exam-view", "track-v2map-5XXB-exam", "smoothed 2 s", None, ("4.41", "2.81")),
    ("Rearr-P1 generic", "track-v2map-5XXB-generic", "smoothed 2 s", None, ("3.35", "2.46")),
    ("Rearr-P2 exam-view", "track-v2map-5XXC-exam", "smoothed 2 s", None, ("3.09", "1.76")),
    ("Rearr-P2 generic", "track-v2map-5XXC-generic", "smoothed 2 s", None, ("6.32", "1.76")),
    ("Rearr-F1 generic", "track-v2map-4XXB", "smoothed 2 s", None, ("6.55", "2.40")),
    ("Rearr-F2 generic (4XXC)", "track-v2map-4XXC", "smoothed 2 s", None, None),
    ("second volunteer (4XXD)", "track-v2map-4XXD", "smoothed 2 s", None, None),
    ("Empty-P exam-view", "track-v2map-5XXE-exam", "smoothed 2 s", None, ("5.86", "3.04")),
    ("Empty-P generic", "track-v2map-5XXE-generic", "smoothed 2 s", None, ("13.07", "2.83")),
    ("Arm-P exam-view", "track-v2map-5XXD-exam", "smoothed 2 s", None, ("2.19", "1.70")),
    ("Arm-P generic", "track-v2map-5XXD-generic", "smoothed 2 s", None, ("5.09", "1.28")),
    ("Arm-F generic", "track-v2map-4XXE", "smoothed 2 s", None, ("7.07", "2.98")),
    ("Ref-F1 without loop closures", "repro/track-v2map-3XX-noloops", "smoothed 2 s", None, None),
    ("Ref-F1 full-resolution input", "track-abl-3XX-fullres", "smoothed 2 s", None, None),
    ("Ref-F1 no smoothing", "repro/track-v2map-3XX", "raw", None, None),
    ("Ref-F1 real time (1 s, delay 0.25 s)", "repro/track-v2map-3XX", "real time 1 s, delay 0.25 s", None, None),
    ("Ref-F1 causal (0.25 s, no delay)", "repro/track-v2map-3XX", "real time 0.25 s, delay 0 s", None, None),
    ("Ref-F1 last 3 sweeps, map room-301 only", "track-v2map-3XX-room301", "smoothed 2 s", None, None),
    ("Ref-F1 last 3 sweeps, map both scans", "repro/track-v2map-3XX", "smoothed 2 s", ["run-315", "run-316", "run-317"], None),
    ("Ref-P exam-view + generic in one map", "track-v2map-5XXA-both", "smoothed 2 s", None, None),
    ("Rearr-P1 none", "track-v2map-5XXB-exam", "smoothed 2 s", None, None),
    ("Rearr-P1 30 %", "track-v2map-5XXB-exam-occ30", "smoothed 2 s", None, None),
    ("Rearr-P1 60 %", "track-v2map-5XXB-exam-occ60", "smoothed 2 s", None, None),
    ("Rearr-P2 none", "track-v2map-5XXC-exam", "smoothed 2 s", None, None),
    ("Rearr-P2 30 %", "track-v2map-5XXC-exam-occ30", "smoothed 2 s", None, None),
    ("Rearr-P2 60 %", "track-v2map-5XXC-exam-occ60", "smoothed 2 s", None, None),
    ("Rearr-P2 with Rearr-P1's map", "track-v2map-5XXC-oldB", "smoothed 2 s", None, None),
    ("Rearr-P2 with Rearr-P1's map, run-517", "track-v2map-5XXC-oldB", "smoothed 2 s", ["run-517"], None),
    ("Arm-F sweep 1 (run-425)", "track-v2map-4XXE", "smoothed 2 s", ["run-425"], None),
    ("Arm-F sweep 2 (run-426)", "track-v2map-4XXE", "smoothed 2 s", ["run-426"], None),
]
MERGED = ("Rearr-F2 + second volunteer (merged, 10 sweeps)", ["track-v2map-4XXC", "track-v2map-4XXD"], ("10.69", "2.68"))
FOREARM4 = ("Forearm mean (4 sets)", ["track-v2map-4XXA", "track-v2map-4XXB", None, "track-v2map-4XXE"], ("7.34", "2.75"))
NOCAL = ("Ref-F1 without camera correction", "repro/track-v2map-3XX-nocalib", ("11.49", "4.08"))
ORACLE = ["track-3XX", "track-4XXA", "track-4XXB", "track-4XXC", "track-4XXD", "track-4XXE", "track-v2-5XXA-exam",
          "track-v2-5XXA-generic"]


# ------------------------------------------------------------------------------------------------ maps
def load_map(mdir):
    """(items, est in the map frame, gt, A_old, X_old, args) of a stored scr_map.py map."""
    from dataloader import RPRConfig, RPRDataset, load_hand_eye
    import scr_anchor as sa
    d = json.load(open(mdir / "map.json"))
    a = d["args"]
    cfg = RPRConfig(T_marker_cam=load_hand_eye(sa.resolve_hand_eye(a["hand_eye"]), "mm"))
    ds = RPRDataset(a["root"], a["scan_runs"], a["scan_runs"], cfg)
    items = [(n, int(r)) for n in a["scan_runs"] for r in np.concatenate(ds.runs[n]["segments"])[:: a["every"]]]
    gt = {n: ds.runs[n]["T_world_cam"].copy() for n in a["scan_runs"]}
    est = {n: np.full_like(gt[n], np.nan) for n in a["scan_runs"]}
    A_old = np.asarray(d["map_to_polaris"], float)
    for n in a["scan_runs"]:
        for f in json.load(open(mdir / f"poses_{n}.json"))["frames"]:
            est[n][f["row"]] = np.linalg.inv(A_old) @ np.asarray(f["T_world_cam_pred"])
    return items, est, gt, A_old, np.asarray(d["cam_calib"], float), a


def joint_check(mdir):
    """Section 2: joint fit of A and X on the map's room-scan images; placed share, camera error (all, per scan)."""
    import scr_map as sm
    items, est, gt, _, _, a = load_map(mdir)
    A, e, X = sm.map_errors(est, gt, items, calib=True)
    ok = [(n, r) for n, r in items if np.isfinite(est[n][r]).all()]
    Te = np.stack([est[n][r] for n, r in ok])
    Tg = np.stack([gt[n][r] for n, r in ok])
    dt = np.linalg.norm((A @ Te @ X)[:, :3, 3] - Tg[:, :3, 3], axis=1)
    scans = {}
    for (n, _), v in zip(ok, dt):
        scans.setdefault(n, []).append(v)
    per = {n: (float(np.median(v)), float(np.percentile(v, 90)), len(v)) for n, v in scans.items()}
    return dict(placed=e["mapped_pct"], median=e["pos_mm_median"], p90=e["pos_mm_p90"], per=per, X=X, A=A,
                rel_p90=e["rel1s_mm_p90"], n=len(items))


def robust_A(Te, Tg, X, A0):
    """A with X fixed, by the objective of scr_map.align_calib (soft L1, 5 mm, camera centre and the view points)."""
    import scr_map as sm
    from scipy.optimize import least_squares
    P = sm.GRAPH_POINTS
    G = np.einsum("nij,kj->nki", Tg[:, :3, :3], P) + Tg[:, None, :3, 3]

    def mat(x):
        M = np.eye(4)
        M[:3, :3], M[:3, 3] = Rotation.from_rotvec(x[:3]).as_matrix(), x[3:]
        return A0 @ M

    def res(x):
        T = mat(x) @ Te @ X
        return (np.einsum("nij,kj->nki", T[:, :3, :3], P) + T[:, None, :3, 3] - G).ravel()
    sol = least_squares(res, np.zeros(6), method="trf", loss="soft_l1", f_scale=5.0, x_scale=[1e-2] * 3 + [10.0] * 3)
    return mat(sol.x)


def cam_err(Te, Tg, A, X):
    d = np.linalg.norm((A @ Te @ X)[:, :3, 3] - Tg[:, :3, 3], axis=1)
    return float(np.median(d)), float(np.percentile(d, 90))


def x_diff(Xa, Xb):
    D = np.linalg.inv(Xa) @ Xb
    return float(np.linalg.norm(Xb[:3, 3] - Xa[:3, 3])), float(np.degrees(np.linalg.norm(Rotation.from_matrix(D[:3, :3]).as_rotvec())))


# ------------------------------------------------------------------------------------------------ re-scoring
def track_args(folder):
    return json.load(open(R / folder / "scr_track.json"))["args"]


def network_map(folder):
    """The map whose labels trained the track's network (its frame is the network's world frame)."""
    a = track_args(folder)
    cfg = Path(a["ckpt"]).parent / "config.json"
    m = json.load(open(REPO / cfg))["args"].get("map") if (REPO / cfg).exists() else None
    return Path(m) if m else None


def rescore(folder, X, D, tag):
    """Score the stored raw poses of a track with camera correction X after moving them by D (4x4, world frame),
    through `scr_anchor.py track` from the cache. -> {key: {sweep: absolute}}, {sweep: shape}."""
    from us_analysis import sweep_metrics
    a = track_args(folder)
    tmp = OUT / "tracks" / tag / folder.replace("/", "__")
    if REUSE and (tmp / "scr_track.json").exists() and (tmp / "map.json").exists() \
            and np.allclose(np.asarray(json.load(open(tmp / "map.json"))["cam_calib"]), X):
        return read_track(tmp)
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    z = np.load(R / folder / "poses.npz")
    np.savez_compressed(tmp / "poses.npz", **{k: (np.einsum("ij,njk->nik", D, z[k]) if k.endswith("_T") else z[k])
                                              for k in z.files})
    shutil.copy(R / folder / "poses.json", tmp / "poses.json")
    json.dump({"cam_calib": X.tolist(), "note": "camera correction for refit_correction.py"}, open(tmp / "map.json", "w"))
    cmd = [PY, "scr_anchor.py", "track", "--ckpt", a["ckpt"], "--test-root", a["test_root"], "--every", str(a["every"]),
           "--gate", str(a["gate"]), "--windows", *[str(w) for w in a["windows"]], "--calib", a["calib"],
           "--cam-calib", str(tmp / "map.json"), "--export-window", str(a.get("export_window", 2.0)), "--out", str(tmp)]
    if a.get("test_runs"):
        cmd += ["--test-runs", *a["test_runs"]]
    if a.get("lags"):
        cmd += ["--lags", *[str(x) for x in a["lags"]]]
    if a.get("weighted"):
        cmd += ["--weighted"]
    if a.get("smooth_across_gaps"):
        cmd += ["--smooth-across-gaps"]
    if a.get("occlude", 0) > 0:
        cmd += ["--occlude", str(a["occlude"]), "--occlude-dur", str(a["occlude_dur"]), "--occlude-period",
                str(a["occlude_period"]), "--occlude-depth", str(a["occlude_depth"])]
    p = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    (tmp / "rescore.log").write_text("$ " + " ".join(cmd) + "\n" + p.stdout + p.stderr)
    if p.returncode != 0:
        raise SystemExit(f"re-scoring failed for {folder}: see {tmp / 'rescore.log'}")
    return read_track(tmp)


def read_track(tmp):
    from us_analysis import sweep_metrics
    ps = json.load(open(tmp / "scr_track.json"))["per_sweep"]
    absd = {k: {s: v["us_median"] for s, v in d.items()} for k, d in ps.items()}
    sh = {}
    for f in sorted((tmp / "poses").glob("fold0_*_scr-track.json")):
        doc = json.load(open(f))
        m = sweep_metrics(doc, [])
        sh[doc["run"]] = m["shape"] if m else np.nan
    return absd, sh


REUSE = False


def stored(folder):
    from us_analysis import sweep_metrics
    ps = json.load(open(R / folder / "scr_track.json"))["per_sweep"]
    absd = {k: {s: v["us_median"] for s, v in d.items()} for k, d in ps.items()}
    sh = {}
    for f in sorted((R / folder / "poses").glob("fold0_*_scr-track.json")):
        doc = json.load(open(f))
        m = sweep_metrics(doc, [])
        sh[doc["run"]] = m["shape"] if m else np.nan
    return absd, sh


def msd(v):
    v = np.array([x for x in v if np.isfinite(x)], float)
    if not len(v):
        return float("nan"), float("nan"), float("nan"), 0
    return float(v.mean()), (float(v.std(ddof=1)) if len(v) > 1 else float("nan")), float(v.max()), len(v)


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reuse", action="store_true",
                    help="reuse re-scored tracks in runs/paper_final/refit_correction/tracks (same correction)")
    global REUSE
    REUSE = ap.parse_args().reuse
    import scr_map as sm
    OUT.mkdir(parents=True, exist_ok=True)
    L, failed = [], []
    say = lambda s="": (L.append(s), print(s, flush=True))        # noqa: E731

    # ---- 2. scan choice
    say("## 2. Choice of the scan (rule fixed before any test error is computed)")
    say("")
    say(f"Rule: at least {RULE_PLACED:g} % of the room-scan images placed and median camera error at most "
        f"{RULE_MEDIAN:g} mm after the joint fit of A and X on these images (scr_map.align_calib).")
    say("")
    say("| Scan | Map folder | images placed | camera error median / p90 (mm) | per scan: median / p90 (n) | "
        "1 s motion p90 (mm) | rule |")
    say("|---|---|---|---|---|---|---|")
    chosen = None
    checks = {}
    for name, mdir in CANDIDATES:
        c = joint_check(mdir)
        checks[name] = c
        ok = c["placed"] >= RULE_PLACED and c["median"] <= RULE_MEDIAN
        per = "; ".join(f"{n}: {m:.2f} / {p:.2f} ({k})" for n, (m, p, k) in c["per"].items())
        say(f"| {name} | `{mdir.relative_to(REPO)}` | {c['placed']:.2f} % of {c['n']} | {c['median']:.2f} / {c['p90']:.2f} | "
            f"{per} | {c['rel_p90']:.2f} | {'pass' if ok else 'fail'} |")
        if ok and chosen is None:
            chosen = (name, mdir, c)
    if chosen is None:
        say("\nBoth scans fail the rule: stop (no new mapping is started).")
        (OUT / "report.md").write_text("\n".join(L) + "\n")
        sys.exit(1)
    name, mdir, c = chosen
    Xn = c["X"]
    Xo = np.asarray(json.load(open(CURRENT))["cam_calib"], float)
    say(f"\nChosen: **{name}** (`{mdir.relative_to(REPO)}`), the first scan in the order of section 2 that passes.")

    # ---- 3. the two corrections
    say("\n## 3. New against current correction")
    dt, dr = x_diff(Xo, Xn)
    import scr_anchor as sa
    T_mc = np.load(REPO / "T_marker_cam.npy")
    scaling, rigid = sa.read_us_calib(str(REPO / "calib_matrix.csv"))
    P = np.linalg.inv(T_mc) @ rigid @ scaling @ np.array([320.0, 240.0, 0.0, 1.0])   # US image centre in the camera
    dc = float(np.linalg.norm((Xn @ P)[:3] - (Xo @ P)[:3]))
    say(f"- current X (Ref-F1, `{CURRENT.relative_to(REPO)}`): |t| {np.linalg.norm(Xo[:3, 3]):.2f} mm, "
        f"{np.degrees(np.linalg.norm(Rotation.from_matrix(Xo[:3, :3]).as_rotvec())):.2f} deg")
    say(f"- new X ({name}): |t| {np.linalg.norm(Xn[:3, 3]):.2f} mm, "
        f"{np.degrees(np.linalg.norm(Rotation.from_matrix(Xn[:3, :3]).as_rotvec())):.2f} deg")
    say(f"- difference: translation {dt:.2f} mm, rotation {dr:.2f} deg; displacement of the US image centre "
        f"{dc:.2f} mm (in the camera frame, before any alignment)")
    json.dump({"X_new": Xn.tolist(), "X_current": Xo.tolist(), "scan": name, "map": str(mdir)},
              open(OUT / "correction.json", "w"), indent=1)

    # ---- maps: A refitted with X' fixed
    maps = sorted({network_map(f) for _, f, *_ in ROWS} - {None}, key=str)
    newA, mrows = {}, []
    for m in tqdm(maps, desc="maps", file=sys.stdout):
        items, est, gt, A_old, X_old, _ = load_map(REPO / m)
        ok = [(n, r) for n, r in items if np.isfinite(est[n][r]).all()]
        Te = np.stack([est[n][r] for n, r in ok])
        Tg = np.stack([gt[n][r] for n, r in ok])
        ma = json.load(open(REPO / m / "map.json"))["args"]
        joint = bool(ma.get("cam_calib", True)) and not ma.get("cam_calib_from")   # X fitted with A on this scan
        A_k_old = sm.align(Te @ X_old, Tg)
        cur_re = cam_err(Te, Tg, robust_A(Te, Tg, X_old, A_old) if joint else A_k_old, X_old)
        An = sm.align(Te @ Xn, Tg)                                   # Kabsch: the code path for a fixed X
        Ar = robust_A(Te, Tg, Xn, An)                                # robust: the objective of the joint fit
        newA[str(m)] = (A_old, An, X_old, Ar)
        cur = json.load(open(REPO / m / "map.json"))["final"]["pos_mm_median"]
        if abs(cur_re[0] - cur) > 0.01:
            failed.append(f"map {m}: re-fit with its X ({'robust' if joint else 'Kabsch'}) gives {cur_re[0]:.2f}, "
                          f"stored {cur:.2f}")
        mrows.append((str(m), cur, cam_err(Te, Tg, An, Xn), cam_err(Te, Tg, Ar, Xn), "robust joint" if joint else "Kabsch"))

    # ---- tracks: reproduction, then new
    folders = sorted({f for _, f, *_ in ROWS} | set(MERGED[1]) | {f for f in FOREARM4[1] if f})
    res = {}
    for f in tqdm(folders, desc="tracks", file=sys.stdout):
        m = str(network_map(f))
        A_old, An, X_old, Ar = newA[m]
        Xtrack = np.asarray(json.load(open(REPO / track_args(f)["cam_calib"]))["cam_calib"], float)
        rep = rescore(f, Xtrack, np.eye(4), "repro")
        new = rescore(f, Xn, An @ np.linalg.inv(A_old), "new")
        newr = rescore(f, Xn, Ar @ np.linalg.inv(A_old), "new-robust")
        res[f] = dict(stored=stored(f), repro=rep, new=new, newr=newr, map=m, X_same=bool(np.allclose(Xtrack, X_old)))
    json.dump({f: {k: (v if k in ("map", "X_same") else [v[0], v[1]]) for k, v in d.items()} for f, d in res.items()},
              open(OUT / "results.json", "w"), default=float)

    # reproduction check per sweep
    say("\n## 1. Reproduction check")
    bad = 0
    for f, d in res.items():
        (sa_, ss), (ra, rs) = d["stored"], d["repro"]
        for k in ("smoothed 2 s", "raw"):
            for s, v in sa_.get(k, {}).items():
                if np.isfinite(v) and abs(ra[k][s] - v) > 1e-6:
                    bad += 1
                    failed.append(f"reproduction {f} {k} {s}: {ra[k][s]:.4f} vs stored {v:.4f}")
        for s, v in ss.items():
            if np.isfinite(v) and abs(rs.get(s, np.nan) - v) > 1e-6:
                bad += 1
                failed.append(f"reproduction shape {f} {s}: {rs.get(s, np.nan):.4f} vs stored {v:.4f}")
    say(f"Re-scoring the stored raw poses with the current correction (and unchanged alignment) reproduces every "
        f"stored per-sweep value of the {len(res)} tracks: {'yes' if bad == 0 else f'no, {bad} differences'}.")

    def vals(f, k, sweeps, which):
        absd, sh = res[f][which]
        sw = sweeps or sorted(absd[k])
        return [absd[k][s] for s in sw], [sh.get(s, np.nan) for s in sw]

    # ---- 4. tables: new correction with the Kabsch alignment (code path for a fixed X) and the robust alignment
    VARIANTS = [("newr", "robust alignment (the objective of the joint fit; the paper: \"a robust fit\")"),
                ("new", "Kabsch alignment on the view points (the code path for a fixed correction, `scr_map.align`)")]
    table, persweep = {}, {}

    def line(row, ac, an, sc, sn, exp, which):
        ma, sda, wa, n = msd(ac)
        mb, sdb, wb, _ = msd(an)
        sh_c, sh_n = msd(sc)[0], msd(sn)[0]
        note = ""
        if exp and which == VARIANTS[0][0]:
            if abs(ma - float(exp[0])) > 0.0101 or (np.isfinite(sh_c) and abs(sh_c - float(exp[1])) > 0.0101):
                failed.append(f"section 1 {row}: current {ma:.2f} / {sh_c:.2f}, expected {exp[0]} / {exp[1]}")
                note = " CHECK"
        table.setdefault(row, {})["current"] = (ma, sh_c)
        table[row][which] = (mb, sh_n)
        say(f"| {row}{note} | {ma:.2f} ± {sda:.2f} | {mb:.2f} ± {sdb:.2f} | {mb - ma:+.2f} | "
            + (f"{sh_c:.2f} | {sh_n:.2f} | {sh_n - sh_c:+.2f}" if np.isfinite(sh_c) else "– | – | –")
            + f" | {wa:.2f} / {wb:.2f} | {n} |")

    for which, title in VARIANTS:
        say(f"\n## 4{'a' if which == 'newr' else 'b'}. Every value, new correction with the {title}: "
            "current / new / difference (mm)")
        say("")
        say("| Row | absolute, current | absolute, new | diff | shape, current | shape, new | diff | worst sweep, current / new | n |")
        say("|---|---|---|---|---|---|---|---|---|")
        for row, f, k, sweeps, exp in ROWS:
            ac, sc = vals(f, k, sweeps, "stored")
            an, sn = vals(f, k, sweeps, which)
            if k != "smoothed 2 s":                      # exports are written at 2 s only
                sc, sn = [np.nan], [np.nan]
            line(row, ac, an, sc, sn, exp, which)
            sw = sweeps or sorted(res[f]["stored"][0][k])
            for s, a0, a1, s0_, s1_ in zip(sw, ac, an, sc if len(sc) == len(sw) else [np.nan] * len(sw),
                                          sn if len(sn) == len(sw) else [np.nan] * len(sw)):
                r = persweep.setdefault((row, f, k, s), dict(row=row, folder=f, key=k, sweep=s, absolute_current=a0,
                                                             shape_current=s0_))
                r[f"absolute_{which}"], r[f"shape_{which}"] = a1, s1_
        mc = [vals(f, "smoothed 2 s", None, "stored") for f in MERGED[1]]
        mn = [vals(f, "smoothed 2 s", None, which) for f in MERGED[1]]
        line(MERGED[0], sum((x[0] for x in mc), []), sum((x[0] for x in mn), []), sum((x[1] for x in mc), []),
             sum((x[1] for x in mn), []), MERGED[2], which)
        setm = {}
        for w in ("stored", which):
            a, s = [], []
            for f in FOREARM4[1]:
                if f is None:
                    aa = sum((vals(g, "smoothed 2 s", None, w)[0] for g in MERGED[1]), [])
                    ss = sum((vals(g, "smoothed 2 s", None, w)[1] for g in MERGED[1]), [])
                else:
                    aa, ss = vals(f, "smoothed 2 s", None, w)
                a.append(msd(aa)[0])
                s.append(msd(ss)[0])
            setm[w] = (a, s)
        (a0, s0), (a1, s1) = setm["stored"], setm[which]
        m0, m1, h0, h1 = float(np.mean(a0)), float(np.mean(a1)), float(np.mean(s0)), float(np.mean(s1))
        note = ""
        if which == VARIANTS[0][0] and (abs(m0 - float(FOREARM4[2][0])) > 0.0101 or abs(h0 - float(FOREARM4[2][1])) > 0.0101):
            failed.append(f"forearm mean: current {m0:.2f} / {h0:.2f}, expected {FOREARM4[2]}")
            note = " CHECK"
        say(f"| {FOREARM4[0]} (mean of set means ± SD between them){note} | {m0:.2f} ± {np.std(a0, ddof=1):.2f} | "
            f"{m1:.2f} ± {np.std(a1, ddof=1):.2f} | {m1 - m0:+.2f} | {h0:.2f} | {h1:.2f} | {h1 - h0:+.2f} | – | 4 sets |")
        table.setdefault(FOREARM4[0], {})["current"] = (m0, h0)
        table[FOREARM4[0]][which] = (m1, h1)
        nc = json.load(open(R / NOCAL[1] / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
        say(f"| {NOCAL[0]} | {np.mean([v['us_median'] for v in nc.values()]):.2f} | unchanged (no correction) | 0 | "
            f"{NOCAL[2][1]} | unchanged | 0 | – | {len(nc)} |")
    csvrows = list(persweep.values())

    say("\n### Map error of every map (camera position, median / p90, mm)")
    say("")
    say("| Map | current alignment | current | new, robust | new, Kabsch |")
    say("|---|---|---|---|---|")
    for m, cur, nk, nr, how in mrows:
        say(f"| `{Path(m).relative_to(REPO)}` | {how} | {cur:.2f} | {nr[0]:.2f} / {nr[1]:.2f} | {nk[0]:.2f} / {nk[1]:.2f} |")


    say("\n### Unchanged by construction")
    orc = []
    for f in ORACLE:
        cc = track_args(f).get("cam_calib")
        orc.append(f"`{f}`: cam_calib {cc}")
    say("- Oracle maps (tracker labels, no correction): " + "; ".join(orc) + ".")
    say("- Classical pipeline, hybrid and odometry only: tracker-made maps and tracker poses; no camera correction in "
        "their code path (`baselines/anchoring.py`), so their values do not change.")
    say("- Coverage: computed from the tracker poses of the raw `pose.csv` (rgbd-us `tools/check_coverage.py`, "
        "`tools/paper/fig_coverage_error.py`), not from estimated poses: unchanged.")

    with open(OUT / "per_sweep.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(csvrows[0]))
        w.writeheader()
        for r in csvrows:
            w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    json.dump(table, open(OUT / "table.json", "w"), indent=1, default=float)
    head = ["# Camera correction fitted without a test set (tools/paper/refit_correction.py)", "",
            "Re-scoring of stored results only. CHECK FAILED: " + ("none" if not failed else str(len(failed)))]
    head += [f"- {x}" for x in failed[:60]]
    (OUT / "report.md").write_text("\n".join(head + [""] + L) + "\n")
    print(f"\nwritten: {OUT / 'report.md'}, per_sweep.csv; CHECK FAILED: {len(failed) or 'none'}")


if __name__ == "__main__":
    main()
