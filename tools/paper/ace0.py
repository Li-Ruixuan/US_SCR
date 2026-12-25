"""
ace0_comparison.md: ACE0 (RGB-D version) against the proposed system. ACE0 is installed outside the repository in its
own conda environment; this script only prepares its input, calls it with the settings of section 3 (never changed),
and scores its poses with the evaluation of the paper (room-503 correction scheme, robust alignment, 2 s smoothing).

Steps (one after the other; never while ORB-SLAM3 runs):
  python tools/paper/ace0.py prepare --block pilot        # images of room-503 (+ checks)
  python tools/paper/ace0.py map --block pilot             # ACE0 mapping of room-503 (GPU)
  python tools/paper/ace0.py score --block pilot           # pilot numbers: time, confidence share, map error
  python tools/paper/ace0.py prepare --block A B           # after the user has seen the pilot
  python tools/paper/ace0.py map --block A B
  python tools/paper/ace0.py localize --block A B          # sweeps with the last network of each map
  python tools/paper/ace0.py score --block A B             # runs/paper_final/ace0/report.md, per_sweep.csv

Options: --ace /data2/u0137815/acezero (the ACE0 checkout), --py <python of the ACE0 conda environment>.
Images go to runs/paper_final/ace0/data/<map>/ (color PNG and 16-bit depth PNG in mm, cropped so that the principal
point is in the image centre, depth outside 0.1-2 m set to 0); ACE0 outputs to runs/paper_final/ace0/out/<map>/.
"""

import argparse
import csv
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refit_correction as rc  # noqa: E402
import refit_step2 as s2  # noqa: E402

REPO = rc.REPO
R = REPO / "runs"
BASE = R / "paper_final" / "ace0"
DATA, OUTD = BASE / "data", BASE / "out"
CONF, CONF2 = 1000.0, 500.0
FAILED_SHARE = 50.0

# map name -> (our map folder, [(set name, our track folder)]); the room-scan rows are those of our map,
# the sweep rows those of our track (the images the proposed system used)
MAPS = {
    "room-503": ("map-5XXA-after", []),
    "room-502": ("map-5XXA-exam", [("Ref-P", "track-v2map-5XXA-exam")]),
    "room-505": ("map-5XXB-exam", [("Rearr-P1", "track-v2map-5XXB-exam")]),
    "room-507": ("map-5XXC-exam", [("Rearr-P2", "track-v2map-5XXC-exam"), ("Arm-P", "track-v2map-5XXD-exam")]),
    "room-509": ("map-5XXE-exam", [("Empty-P", "track-v2map-5XXE-exam")]),
    "room-301+302": ("repro/map-3XX", [("Ref-F1", "repro/track-v2map-3XX")]),
    "room-401+402": ("map-4XXA", [("Ref-F2", "track-v2map-4XXA")]),
    "room-403+404": ("map-4XXB", [("Rearr-F1", "track-v2map-4XXB")]),
    "room-405+406": ("map-4XXC", [("Rearr-F2", "track-v2map-4XXC"), ("Rearr-F2", "track-v2map-4XXD"),
                                  ("Arm-F", "track-v2map-4XXE")]),
    "room-501": ("map-5XXA-generic", [("Ref-P", "track-v2map-5XXA-generic")]),
    "room-504": ("map-5XXB-generic", [("Rearr-P1", "track-v2map-5XXB-generic")]),
    "room-506": ("map-5XXC-generic", [("Rearr-P2", "track-v2map-5XXC-generic"), ("Arm-P", "track-v2map-5XXD-generic")]),
    "room-508": ("map-5XXE-generic", [("Empty-P", "track-v2map-5XXE-generic")]),
}
BLOCKS = {"pilot": ["room-503"], "A": ["room-502", "room-505", "room-507", "room-509"],
          "B": ["room-301+302", "room-401+402", "room-403+404", "room-405+406"],
          "C": ["room-501", "room-504", "room-506", "room-508"]}
SCAN_KIND = {**{m: "exam-view" for m in BLOCKS["A"]}, **{m: "generic" for m in BLOCKS["C"]},
             "room-301+302": "exam-view", "room-401+402": "generic", "room-403+404": "generic", "room-405+406": "generic",
             "room-503": "exam-view (after)"}


def maps_of(blocks):
    return [m for b in blocks for m in BLOCKS[b]]


def dataset(root, runs):
    from dataloader import RPRConfig, RPRDataset, load_hand_eye
    T_mc = load_hand_eye(REPO / "T_marker_cam.npy", "mm")
    return RPRDataset(root, runs, [], RPRConfig(T_marker_cam=T_mc, image_size=(360, 640)))


def crop_box(K, W, H):
    """Integer crop (x0, y0, w, h) that puts the principal point as close as possible to the image centre."""
    cx, cy = K[0, 2], K[1, 2]
    w = int(2 * np.floor(min(cx, W - cx)))
    h = int(2 * np.floor(min(cy, H - cy)))
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    return x0, y0, w, h


def scan_rows(mname):
    m = R / MAPS[mname][0]
    a = json.load(open(m / "map.json"))["args"]
    ds = dataset(a["root"], a["scan_runs"])
    items = [(n, int(r)) for n in a["scan_runs"] for r in np.concatenate(ds.runs[n]["segments"])[:: a["every"]]]
    return a["root"], ds, items


def sweep_rows(track):
    a = rc.track_args(track)
    z = np.load(R / track / "poses.npz")
    sweeps = sorted(k[:-5] for k in z.files if k.endswith("_rows"))
    ds = dataset(a["test_root"], sweeps)
    return a["test_root"], ds, [(sw, int(r)) for sw in sweeps for r in z[f"{sw}_rows"]]


def write_images(root, ds, items, out, say, check=True):
    import scr
    (out / "rgb").mkdir(parents=True, exist_ok=True)
    (out / "depth").mkdir(parents=True, exist_ok=True)
    K = np.asarray(ds.runs[items[0][0]]["K"], float)
    W, H = ds.runs[items[0][0]]["hw"][1], ds.runs[items[0][0]]["hw"][0]
    x0, y0, w, h = crop_box(K, W, H)
    names = []
    for n, row in tqdm(items, desc=f"write {out.name}", file=sys.stdout):
        stem = f"{n}_{row:06d}"
        names.append(stem)
        if (out / "depth" / f"{stem}.png").exists():
            continue
        r = ds.runs[n]
        rgb = cv2.imread(str(Path(root) / n / r["df"]["rgb"].iloc[row]))
        d = scr.load_depth_mm(ds, root, n, row)
        d = np.where((d > 100) & (d < 2000), d, 0)
        cv2.imwrite(str(out / "rgb" / f"{stem}.png"), rgb[y0:y0 + h, x0:x0 + w])
        cv2.imwrite(str(out / "depth" / f"{stem}.png"), np.round(d[y0:y0 + h, x0:x0 + w]).astype(np.uint16))
    nr, nd = len(list((out / "rgb").glob("*.png"))), len(list((out / "depth").glob("*.png")))
    ok = (nr == nd == len(items)) if check else True
    say(f"  {out.relative_to(BASE)}: {len(items)} rows of the proposed system, {nr} color, {nd} depth files "
        f"{('(ok)' if ok else '-> CHECK FAILED') if check else '(folder shared by several tracks: checked below)'}; crop x {x0}-{x0 + w}, y {y0}-{y0 + h} of {W} x {H}; principal point "
        f"({K[0, 2] - x0:.2f}, {K[1, 2] - y0:.2f}) against the centre ({w / 2:.1f}, {h / 2:.1f})")
    return ok, K, (x0, y0, w, h)


def cmd_prepare(args):
    L, fail = [], []
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    for m in maps_of(args.block):
        root, ds, items = scan_rows(m)
        ok, K, box = write_images(root, ds, items, DATA / m / "scan", say)
        info = json.load(open(Path(root) / items[0][0] / "camera_info.json"))
        f = (K[0, 0] + K[1, 1]) / 2
        say(f"  {m}: fx {K[0, 0]:.3f}, fy {K[1, 1]:.3f} -> focal length {f:.3f}; distortion {info.get('D')}")
        meta = {"focal": f, "fx": K[0, 0], "fy": K[1, 1], "crop": box, "scan_items": items}
        fail += [] if ok else [f"{m} scan"]
        sw_items = []
        for _, trk in MAPS[m][1]:
            r2, ds2, it2 = sweep_rows(trk)
            sw_items += [(trk, n, r) for n, r in it2]
            write_images(r2, ds2, it2, DATA / m / "sweeps", say, check=False)
        if MAPS[m][1]:
            nfiles = len(list((DATA / m / "sweeps" / "rgb").glob("*.png")))
            ndep = len(list((DATA / m / "sweeps" / "depth").glob("*.png")))
            ok2 = nfiles == ndep == len(sw_items)
            say(f"  {m}: sweeps {len(sw_items)} rows, {nfiles} files {'(ok)' if ok2 else '-> CHECK FAILED'}")
            fail += [] if ok2 else [f"{m} sweeps"]
        meta["sweep_items"] = sw_items
        json.dump(meta, open(DATA / m / "meta.json", "w"))
    print("CHECK FAILED: " + ("none" if not fail else ", ".join(fail)))
    (BASE / f"prepare_{'_'.join(args.block)}.md").write_text("\n".join(L) + "\n")
    if fail:
        sys.exit(1)


def orb_running():
    return subprocess.run(["pgrep", "-f", "rgbd_online|slam_repeats"], capture_output=True).returncode == 0


def run_logged(cmd, cwd, log):
    t0 = time.time()
    with open(log, "w") as fh:
        fh.write("$ " + " ".join(cmd) + "\n")
        fh.flush()
        p = subprocess.run(cmd, cwd=cwd, stdout=fh, stderr=subprocess.STDOUT)
    return p.returncode, time.time() - t0


def cmd_map(args):
    if orb_running():
        sys.exit("ORB-SLAM3 is running: stop it first")
    for m in tqdm(maps_of(args.block), desc="ACE0 mapping", file=sys.stdout):
        out = OUTD / m
        if (out / "poses_final.txt").exists():
            tqdm.write(f"skip {m}: done")
            continue
        meta = json.load(open(DATA / m / "meta.json"))
        out.mkdir(parents=True, exist_ok=True)
        cmd = [args.py, "ace_zero.py", str(DATA / m / "scan" / "rgb" / "*.png"), str(out),
               "--depth_files", str(DATA / m / "scan" / "depth" / "*.png"), "--depth_use_always", "True",
               "--loss_structure", "probabilistic", "--prior_loss_type", "rgbd_laplace_nll",
               "--prior_loss_weight", "1.0", "--prior_loss_bandwidth", "0.1",
               "--use_external_focal_length", f"{meta['focal']:.4f}", "--refine_calibration", "False"]
        rcode, dt = run_logged(cmd, args.ace, out / "mapping.log")
        json.dump({"seconds": dt, "exit": rcode}, open(out / "mapping_time.json", "w"))
        tqdm.write(f"{m}: exit {rcode}, {dt / 60:.1f} min")
        if rcode != 0:
            sys.exit(f"ACE0 mapping failed for {m} (technical crash): see {out / 'mapping.log'}")


def last_network(out):
    nets = sorted(out.glob("iteration*.pt"), key=lambda p: int("".join(c for c in p.stem if c.isdigit()) or -1))
    if not nets:
        sys.exit(f"no iteration*.pt in {out}")
    return nets[-1]


def cmd_localize(args):
    if orb_running():
        sys.exit("ORB-SLAM3 is running: stop it first")
    for m in maps_of(args.block):
        if not MAPS[m][1]:
            continue
        out = OUTD / m
        if (out / "poses_sweeps.txt").exists():
            print(f"skip {m}: done")
            continue
        meta = json.load(open(DATA / m / "meta.json"))
        net = last_network(out)
        cmd = [args.py, "register_mapping.py", str(DATA / m / "sweeps" / "rgb" / "*.png"), str(net),
               "--use_external_focal_length", f"{meta['focal']:.4f}", "--session", "sweeps"]
        rcode, dt = run_logged(cmd, args.ace, out / "localize.log")
        n = len(meta["sweep_items"])
        json.dump({"seconds": dt, "exit": rcode, "images": n}, open(out / "localize_time.json", "w"))
        print(f"{m}: network {net.name}, exit {rcode}, {dt / 60:.1f} min, {1000 * dt / max(n, 1):.0f} ms per image")
        if rcode != 0:
            sys.exit(f"ACE0 localisation failed for {m}: see {out / 'localize.log'}")


# ================================================================================================ score
def read_ace_poses(path):
    """{stem: (camera -> world in mm, confidence)} from an ACE0 pose file (world -> camera, metres; any order)."""
    from scipy.spatial.transform import Rotation
    out = {}
    for line in open(path):
        v = line.split()
        if len(v) < 10 or line.startswith("#"):
            continue
        qw, qx, qy, qz, x, y, z = map(float, v[1:8])
        Tcw = np.eye(4)
        Tcw[:3, :3] = Rotation.from_quat([qx, qy, qz, qw]).as_matrix()
        Tcw[:3, 3] = [x, y, z]
        Twc = np.linalg.inv(Tcw)
        Twc[:3, 3] *= 1000.0
        out[Path(v[0]).stem] = (Twc, float(v[9]))
    return dict(sorted(out.items()))


def scan_pairs(m, gate=CONF):
    root, ds, items = scan_rows(m)
    P = read_ace_poses(OUTD / m / "poses_final.txt")
    Te, Tg, conf = [], [], []
    for n, row in items:
        p = P.get(f"{n}_{row:06d}")
        if p is None:
            continue
        conf.append(p[1])
        if p[1] >= gate:
            Te.append(p[0])
            Tg.append(ds.runs[n]["T_world_cam"][row])
    return np.array(Te), np.array(Tg), np.array(conf), len(items)


def umeyama_scale(A, B):
    a, b = A - A.mean(0), B - B.mean(0)
    U, S, Vt = np.linalg.svd(b.T @ a / len(A))
    D = np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))])
    return float(np.trace(np.diag(S) @ D) / (a ** 2).sum(1).mean())


def score_sweeps(track, Tdict, weights_dict, X, gate):
    """Absolute / shape per sweep for poses {(sweep, row): T camera->world, tracker frame} with weights, gated, smoothed
    2 s per tracker segment as the system, errors at the 5 US points (the paper's code)."""
    import scr_anchor as sa
    a = rc.track_args(track)
    z = np.load(R / track / "poses.npz")
    sweeps = sorted(k[:-5] for k in z.files if k.endswith("_rows"))
    ds = dataset(a["test_root"], sweeps)
    T_mc = np.load(REPO / "T_marker_cam.npy")
    scaling, rigid = sa.read_us_calib(a["calib"])
    T_cam_us = np.linalg.inv(T_mc) @ rigid
    P = T_cam_us @ scaling @ np.stack([sa.US_PX[:, 0], sa.US_PX[:, 1], np.zeros(5), np.ones(5)])
    res, posed = {}, []
    for sw in sweeps:
        r = ds.runs[sw]
        rows = z[f"{sw}_rows"]
        T = np.array([Tdict.get((sw, int(x)), np.full((4, 4), np.nan)) for x in rows])
        w = np.array([weights_dict.get((sw, int(x)), 0.0) for x in rows])
        T[w < gate] = np.nan
        posed.append(100 * np.isfinite(T[:, 0, 0]).mean())
        T = T @ X
        seg_of = {int(x): k for k, s_ in enumerate(r["segments"]) for x in s_}
        sid = np.array([seg_of[int(x)] for x in rows])
        segs = [np.flatnonzero(sid == k) for k in range(len(r["segments"]))]
        segs = [s_ for s_ in segs if len(s_) > 1]
        t = r["stamps"][rows]
        Ts = np.full_like(T, np.nan)
        for s_ in segs:
            Ts[s_] = sa.smooth_poses(t[s_], T[s_], w[s_], 2.0)
        err, _ = sa.us_errors(Ts, r["T_world_cam"][rows], P, segs, steps=(1,))
        us = np.array([isinstance(r["df"]["us"].iloc[int(x)], str) for x in rows])
        sh = s2.shape_of((Ts @ T_cam_us)[us], (r["T_world_cam"][rows] @ T_cam_us)[us], scaling)
        res[sw] = (float(np.nanmedian(err)) if np.isfinite(err).any() else np.nan, sh)
    return res, float(np.mean(posed))


def proposed_inputs(track, Xn):
    """The proposed system's raw poses moved to the new alignment (as refit_step2), with the inlier counts."""
    A_old, Ar, _ = s2.map_fit(rc.network_map(track), Xn)
    D = Ar @ np.linalg.inv(A_old)
    z = np.load(R / track / "poses.npz")
    T, w = {}, {}
    for k in z.files:
        if k.endswith("_rows"):
            sw = k[:-5]
            for x, Tx, i in zip(z[k], z[f"{sw}_T"], z[f"{sw}_inl"]):
                T[(sw, int(x))] = D @ Tx
                w[(sw, int(x))] = float(i)
    return T, w


def cmd_score(args):
    import scr_map as sm
    L, fail, rows_csv = [], [], []
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    Xn = np.asarray(json.load(open(rc.OUT / "correction.json"))["X_new"], float)
    # camera correction of ACE0: joint robust fit on its room-503 map (confidence >= 1000)
    Te, Tg, conf, n = scan_pairs("room-503")
    if len(Te) < 3:
        sys.exit("CHECK FAILED: the room-503 ACE0 map has fewer than 3 images with confidence >= 1000")
    A503, X_ace = sm.align_calib(Te, Tg)
    json.dump({"cam_calib": X_ace.tolist()}, open(BASE / "ace0_correction.json", "w"), indent=1)
    say("# ACE0 (RGB-D) against the proposed system (tools/paper/ace0.py)")
    say("")
    say(f"ACE0 correction fitted jointly with the robust alignment on its room-503 map ({len(Te)} of {n} images with "
        f"confidence >= {CONF:g}): {np.linalg.norm(X_ace[:3, 3]):.2f} mm. Every map: robust alignment on its room-scan "
        f"images with confidence >= {CONF:g}; sweep images gated at confidence {CONF:g} (also {CONF2:g} and none); "
        "2 s smoothing with the confidence as weight; errors with the paper's code.")
    say("")
    say("## Table 1. Maps")
    say("")
    say("| Map | set(s) | images | confidence >= 1000 | ACE0 map error, median (mm) | scale factor | mapping time (min) | failed |")
    say("|---|---|---|---|---|---|---|---|")
    maps = maps_of(args.block)
    mapfit = {}
    for m in maps:
        Te, Tg, conf, n = scan_pairs(m)
        share = 100 * np.mean(conf >= CONF) if len(conf) else 0.0
        if len(Te) >= 3:
            A = rc.robust_A(Te, Tg, X_ace, sm.align(Te @ X_ace, Tg))
            merr = float(np.median(np.linalg.norm((A @ Te @ X_ace)[:, :3, 3] - Tg[:, :3, 3], axis=1)))
            scale = umeyama_scale(Te[:, :3, 3], Tg[:, :3, 3])
        else:
            A, merr, scale = None, np.nan, np.nan
        mapfit[m] = A
        tm = json.load(open(OUTD / m / "mapping_time.json"))["seconds"] / 60 if (OUTD / m / "mapping_time.json").exists() else np.nan
        failed = share < FAILED_SHARE
        say(f"| {m} | {', '.join(sorted({s for s, _ in MAPS[m][1]})) or '-'} | {n} | {share:.1f} % | {merr:.2f} | "
            f"{scale:.4f} | {tm:.1f} | {'**yes**' if failed else 'no'} |")
    if args.block == ["pilot"]:
        (BASE / "pilot.md").write_text("\n".join(L) + "\n")
        return
    say("")
    say("## Table 2. Sweeps (absolute and shape: mean ± SD over sweeps, worst sweep; share of sweep images with a pose)")
    say("")
    say("| Set | Scan | n | ACE0 absolute | worst | shape | posed | ACE0 at 500 | ACE0 no gate | proposed absolute | worst | shape |")
    say("|---|---|---|---|---|---|---|---|---|---|---|---|")
    per_set = {}
    for m in maps:
        if not MAPS[m][1] or mapfit[m] is None:
            continue
        P = read_ace_poses(OUTD / m / "poses_sweeps.txt")
        meta = json.load(open(DATA / m / "meta.json"))
        T, w = {}, {}
        for trk, sw, row in meta["sweep_items"]:
            p = P.get(f"{sw}_{row:06d}")
            if p is not None:
                T[(trk, sw, row)] = mapfit[m] @ p[0]
                w[(trk, sw, row)] = p[1]
        for name, trk in MAPS[m][1]:
            Tt = {(s, r): v for (t, s, r), v in T.items() if t == trk}
            wt = {(s, r): v for (t, s, r), v in w.items() if t == trk}
            ace = {g: score_sweeps(trk, Tt, wt, X_ace, g) for g in (CONF, CONF2, -1.0)}
            pT, pw = proposed_inputs(trk, Xn)
            prop, _ = score_sweeps(trk, pT, pw, Xn, 400)
            ref = rc.read_track(rc.OUT / "tracks" / "new-robust" / trk.replace("/", "__"))[0]["smoothed 2 s"]
            d = max(abs(prop[k][0] - ref[k]) for k in ref if np.isfinite(ref[k]))
            if d > 0.01:
                fail.append(f"proposed system on {trk}: this script differs from report_step2.md by {d:.3f} mm")
            key = (name, SCAN_KIND[m])
            per_set.setdefault(key, {"ace": [], "ace500": [], "ace0": [], "prop": [], "posed": []})
            for sw in sorted(ref):
                per_set[key]["ace"].append(ace[CONF][0][sw])
                per_set[key]["ace500"].append(ace[CONF2][0][sw][0])
                per_set[key]["ace0"].append(ace[-1.0][0][sw][0])
                per_set[key]["prop"].append(prop[sw])
                rows_csv.append(dict(set=name, scan=SCAN_KIND[m], map=m, track=trk, sweep=sw,
                                     ace0_absolute=ace[CONF][0][sw][0], ace0_shape=ace[CONF][0][sw][1],
                                     ace0_absolute_500=ace[CONF2][0][sw][0], ace0_absolute_nogate=ace[-1.0][0][sw][0],
                                     proposed_absolute=prop[sw][0], proposed_shape=prop[sw][1]))
            per_set[key]["posed"].append(ace[CONF][1])
    for (name, scan), v in per_set.items():
        A, S = s2.stats([x[0] for x in v["ace"]]), s2.stats([x[1] for x in v["ace"]])
        Pa, Ps = s2.stats([x[0] for x in v["prop"]]), s2.stats([x[1] for x in v["prop"]])
        say(f"| {name} | {scan} | {A[3]} | {s2.f2(A[0])} ± {s2.f2(A[1])} | {s2.f2(A[2])} | {s2.f2(S[0])} ± {s2.f2(S[1])} | "
            f"{np.mean(v['posed']):.1f} % | {s2.f2(s2.stats(v['ace500'])[0])} | {s2.f2(s2.stats(v['ace0'])[0])} | "
            f"{s2.f2(Pa[0])} ± {s2.f2(Pa[1])} | {s2.f2(Pa[2])} | {s2.f2(Ps[0])} ± {s2.f2(Ps[1])} |")
    fsets = [k for k in per_set if k[0] in ("Ref-F2", "Rearr-F1", "Rearr-F2", "Arm-F")]
    if len(fsets) == 4:
        am = [s2.stats([x[0] for x in per_set[k]["ace"]])[0] for k in fsets]
        pm = [s2.stats([x[0] for x in per_set[k]["prop"]])[0] for k in fsets]
        say(f"\nForearm mean over 4 generic sets: ACE0 {np.mean(am):.2f} ± {np.std(am, ddof=1):.2f}, proposed "
            f"{np.mean(pm):.2f} ± {np.std(pm, ddof=1):.2f} (mean of set means ± SD between them).")
    say("")
    say("## Table 3. Sweeps on which ACE0 has the lower absolute error")
    say("")
    say("| Set | Scan | ACE0 lower |")
    say("|---|---|---|")
    tot = [0, 0]
    for (name, scan), v in per_set.items():
        k = sum(a[0] < p[0] for a, p in zip(v["ace"], v["prop"]) if np.isfinite(a[0]) and np.isfinite(p[0]))
        tot[0] += k
        tot[1] += len(v["ace"])
        say(f"| {name} | {scan} | {k} of {len(v['ace'])} |")
    say(f"| **total** | | **{tot[0]} of {tot[1]}** |")
    say("")
    for m in maps:
        lt = OUTD / m / "localize_time.json"
        if lt.exists():
            j = json.load(open(lt))
            say(f"- localisation time, {m}: {1000 * j['seconds'] / max(j['images'], 1):.0f} ms per image")
    say("")
    say("CHECK FAILED: " + ("none" if not fail else "; ".join(fail)))
    with open(BASE / "per_sweep.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, list(rows_csv[0]))
        wr.writeheader()
        for r in rows_csv:
            wr.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    (BASE / "report.md").write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["prepare", "map", "localize", "score"])
    ap.add_argument("--block", nargs="+", default=["pilot"], choices=list(BLOCKS))
    ap.add_argument("--ace", default="/data2/u0137815/acezero", help="ACE0 checkout")
    ap.add_argument("--py", default="/data2/u0137815/conda/envs/ace0/bin/python", help="python of the ACE0 environment")
    a = ap.parse_args()
    BASE.mkdir(parents=True, exist_ok=True)
    {"prepare": cmd_prepare, "map": cmd_map, "localize": cmd_localize, "score": cmd_score}[a.step](a)


if __name__ == "__main__":
    main()
