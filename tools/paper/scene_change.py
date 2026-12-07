"""
How much of the room changed between two sets, measured from geometry and tracker poses only (not from the proposed
method), so that "small / large / very large change" in Table II can be given a size.

Option 2, share of changed surface in the sweep view (main number)
  The room scan of the map set A is fused into one point cloud (5 mm voxels) with the tracker poses. It is rendered
  (z-buffer) into the camera of every --every-th sweep frame of set B, again placed by the tracker. A sweep pixel
  counts if it has depth in 0.1-2 m (the label depth), is not on a depth edge and the rendered scan has a surface
  there (the scan saw this part of the view). Its 3D point is "changed" if no scan point lies within 20 mm (the
  inlier distance of Table I); 50 mm is reported as well. Changed share = changed / counted pixels, pooled over all frames of the pair.
  A -> A (a set's own scan against its own sweeps) is the noise floor of the measure: depth noise, tracker and
  calibration error, the operator and the phantom in view. Read a pair as "x % changed, floor y %".
  Seen share = counted pixels / pixels with valid sweep depth: how much of the sweep view the scan of A covers.

Option 3, overlap of the two room-scan clouds
  Share of the points of B's scan cloud within 20 mm of A's cloud, counted only where A has a point within 100 mm
  (where both scans saw the room), and the reverse. Coverage differences of the two scans are thus left out.

Camera poses: T_world_cam of dataloader (tracker marker pose x hand-eye T_marker_cam), times inv(cam_calib) of the
set's map (map.json, the camera correction T_corr), i.e. the camera frame in which the depth was measured. Both sets
must share the tracker frame (tracker not moved), which holds within a recording day: the pairs below stay within the
phantom day (5XX) or within the F2 day (4XX). F1 -> F2 is not offered, as the tracker was moved between those days.

Run (CPU only, reads only; one pair at a time with a progress bar):
  /data2/u0137815/conda/envs/free/bin/python tools/paper/scene_change.py
  -> runs/paper_final/numbers/scene_change.md and .json
Options: --pairs P-ref:P-rearr1 P-rearr1:P-rearr2 (default: all below), --every 15, --grid 160 90, --no-overlap.
"""

import argparse
import contextlib
import io
import json
import sys
import time
import warnings
from pathlib import Path

import cv2
import numpy as np
from scipy.spatial import cKDTree
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from dataloader import RPRConfig, RPRDataset, load_hand_eye, test_sweeps   # noqa: E402

DATA = Path("/data2/u0137815/rgbd-us/data")
OUT = REPO / "runs" / "paper_final" / "numbers"

# set -> (data folder, map folder whose room scan and camera correction belong to the set).
# P-people, F2-subj2 and F2-arm have no own map in the paper: they use P-rearr2's / F2-large's map, and its correction.
SETS = {
    "P-ref":     ("test_5XXA", "map-5XXA-exam"),
    "P-rearr1":  ("test_5XXB", "map-5XXB-exam"),
    "P-rearr2":  ("test_5XXC", "map-5XXC-exam"),
    "P-people":  ("test_5XXD", "map-5XXC-exam"),
    "P-empty":   ("test_5XXE", "map-5XXE-exam"),
    "F2-new":    ("test_4XXA", "map-4XXA"),
    "F2-small":  ("test_4XXB", "map-4XXB"),
    "F2-large":  ("test_4XXC", "map-4XXC"),
    "F2-subj2":  ("test_4XXD", "map-4XXC"),
    "F2-arm":    ("test_4XXE", "map-4XXC"),
}
# (scan of A, sweeps of B). Self pairs = noise floor; cross pairs = the room conditions of Table II and the
# outdated-map cases of Table S-changes.
PAIRS = [
    ("P-ref", "P-ref"), ("P-rearr1", "P-rearr1"), ("P-rearr2", "P-rearr2"), ("P-empty", "P-empty"),
    ("P-ref", "P-rearr1"), ("P-ref", "P-rearr2"), ("P-rearr1", "P-rearr2"), ("P-rearr2", "P-people"),
    ("P-rearr2", "P-empty"), ("P-ref", "P-empty"),
    ("F2-new", "F2-new"), ("F2-small", "F2-small"), ("F2-large", "F2-large"),
    ("F2-new", "F2-small"), ("F2-new", "F2-large"), ("F2-small", "F2-large"),
    ("F2-large", "F2-subj2"), ("F2-large", "F2-arm"),
]

DMIN, DMAX = 100.0, 2000.0      # mm, the label depth
THR = (20.0, 50.0)              # mm, changed if the depth differs by more
EDGE = 50.0                     # mm, a pixel is on a depth edge if its 3x3 neighbourhood spans more
VOXEL = 5.0                     # mm, scan cloud
NEAR = 100.0                    # mm, option 3: both scans saw the room here


def quiet(fn, *a, **k):
    """RPRDataset prints one line per run; keep the progress bars readable."""
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


def map_info(map_dir):
    m = json.load(open(REPO / "runs" / map_dir / "map.json"))
    a = m["args"]
    he = Path(a.get("hand_eye") or REPO / "T_marker_cam.npy")
    he = he if he.exists() else REPO / "T_marker_cam.npy"
    X = np.asarray(m["cam_calib"], float) if m.get("cam_calib") is not None else np.eye(4)
    return Path(a["root"]), list(a["scan_runs"]), load_hand_eye(he, "mm"), X


def load_runs(root, runs, scan_runs, T_mc, X):
    """Per run: rows with a valid tracker pose, the camera poses in the tracker frame, K, depth files."""
    ds = quiet(RPRDataset, root, runs, scan_runs, RPRConfig(T_marker_cam=T_mc))
    Xi = np.linalg.inv(X)
    out = {}
    for name, r in ds.runs.items():
        rows = np.concatenate(r["segments"]) if r["segments"] else np.zeros(0, int)
        out[name] = {"rows": rows, "T": r["T_world_cam"] @ Xi, "K": r["K"], "scale": r["depth_scale"],
                     "hw": r["hw"], "depth": [str(Path(root) / name / p) for p in r["df"]["depth"]]}
    return out


def grid_depth(path, scale, hw, grid):
    """Depth (mm) on a coarse grid of cell centres, the pixel centres of that grid, edge mask."""
    d = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if d is None:
        return None
    d = d.astype(np.float32) * scale
    H, W = hw
    gw, gh = grid
    xs = ((np.arange(gw) + 0.5) * W / gw).astype(int)
    ys = ((np.arange(gh) + 0.5) * H / gh).astype(int)
    g = d[np.ix_(ys, xs)]
    valid = (g > DMIN) & (g < DMAX)
    gz = np.where(valid, g, np.nan)
    pad = np.pad(gz, 1, constant_values=np.nan)
    stack = np.stack([pad[i:i + gh, j:j + gw] for i in range(3) for j in range(3)])
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)              # all-NaN neighbourhoods
        span = np.nanmax(stack, 0) - np.nanmin(stack, 0)
    edge = ~(span <= EDGE)                                       # NaN span (no valid neighbour) counts as edge
    return g, valid, edge, xs, ys


def fuse_scan(runs, every, grid):
    """Room-scan cloud of a set in the tracker frame, 5 mm voxel centroids."""
    pts = []
    jobs = [(n, i) for n, r in runs.items() for i in r["rows"][::every]]
    for n, i in tqdm(jobs, desc="  fuse scan", leave=False):
        r = runs[n]
        res = grid_depth(r["depth"][i], r["scale"], r["hw"], grid)
        if res is None:
            continue
        g, valid, edge, xs, ys = res
        m = valid & ~edge
        v, u = np.nonzero(m)
        z = g[m].astype(np.float64)
        K = r["K"]
        x = (xs[u] - K[0, 2]) / K[0, 0] * z
        y = (ys[v] - K[1, 2]) / K[1, 1] * z
        P = np.stack([x, y, z, np.ones_like(z)])
        pts.append((r["T"][i] @ P)[:3].T)
    P = np.concatenate(pts)
    key = np.floor(P / VOXEL).astype(np.int64)
    _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    C = np.stack([np.bincount(inv, P[:, k]) for k in range(3)], 1) / cnt[:, None]
    return C


def render(C, T_world_cam, K, hw, grid):
    """Z-buffer of the cloud in this camera on the coarse grid (NaN where the scan has no surface)."""
    gw, gh = grid
    H, W = hw
    Ti = np.linalg.inv(T_world_cam)
    Q = C @ Ti[:3, :3].T + Ti[:3, 3]
    z = Q[:, 2]
    m = (z > DMIN * 0.5) & (z < DMAX * 1.5)
    Q, z = Q[m], z[m]
    u = (K[0, 0] * Q[:, 0] / z + K[0, 2]) * gw / W
    v = (K[1, 1] * Q[:, 1] / z + K[1, 2]) * gh / H
    ui, vi = np.floor(u).astype(int), np.floor(v).astype(int)
    m = (ui >= 0) & (ui < gw) & (vi >= 0) & (vi < gh)
    buf = np.full(gh * gw, np.inf)
    np.minimum.at(buf, vi[m] * gw + ui[m], z[m])
    buf = buf.reshape(gh, gw)
    # fill single empty cells between splats with the nearest surface of their neighbours (not across edges:
    # only cells that are empty, so an object never grows over its background)
    empty = ~np.isfinite(buf)
    if empty.any():
        nb = cv2.erode(np.where(np.isfinite(buf), buf, 1e9).astype(np.float32), np.ones((3, 3), np.uint8))
        buf[empty & (nb < 1e8)] = nb[empty & (nb < 1e8)]
    buf[~np.isfinite(buf)] = np.nan
    return buf


def changed_share(C, tree, runs, every, grid):
    """A sweep point (cell centre, depth 0.1-2 m, off depth edges) counts where the rendered scan has a surface in
    that cell (the scan saw this part of the view); it is changed if no scan point lies within 20 (50) mm of it.
    Point-to-cloud distance, not depth difference: a coarse-cell depth comparison is biased on slanted surfaces."""
    tot = {"counted": 0, "valid": 0, **{f"changed_{int(t)}": 0 for t in THR}}
    per_sweep, absdiff = {}, []
    jobs = [(n, i) for n, r in runs.items() for i in r["rows"][::every]]
    for n, i in tqdm(jobs, desc="  sweep frames", leave=False):
        r = runs[n]
        res = grid_depth(r["depth"][i], r["scale"], r["hw"], grid)
        if res is None:
            continue
        g, valid, edge, xs, ys = res
        ref = render(C, r["T"][i], r["K"], r["hw"], grid)
        m = valid & ~edge & np.isfinite(ref)
        v, u = np.nonzero(m)
        z = g[m].astype(np.float64)
        K = r["K"]
        P = np.stack([(xs[u] - K[0, 2]) / K[0, 0] * z, (ys[v] - K[1, 2]) / K[1, 1] * z, z, np.ones_like(z)])
        P = (r["T"][i] @ P)[:3].T
        diff, _ = tree.query(P, distance_upper_bound=4 * THR[-1], workers=-1)
        diff = np.minimum(diff, 4 * THR[-1])                          # inf (nothing near) -> cap
        s = per_sweep.setdefault(n, {"frames": 0, "counted": 0, "valid": 0, **{f"changed_{int(t)}": 0 for t in THR}})
        for dct in (tot, s):
            dct["counted"] += int(m.sum())
            dct["valid"] += int((valid & ~edge).sum())
            for t in THR:
                dct[f"changed_{int(t)}"] += int((diff > t).sum())
        s["frames"] += 1
        absdiff.append(diff[::7])
    def pct(d):
        c = max(d["counted"], 1)
        return {"seen_pct": 100.0 * d["counted"] / max(d["valid"], 1),
                **{f"changed_{int(t)}_pct": 100.0 * d[f"changed_{int(t)}"] / c for t in THR}}
    sweeps = {n: {"frames": s["frames"], **pct(s)} for n, s in per_sweep.items()}
    vals = [s["changed_20_pct"] for s in sweeps.values()]
    out = {"frames": sum(s["frames"] for s in per_sweep.values()), **pct(tot),
           "changed_20_sweep_range": [float(min(vals)), float(max(vals))] if vals else None,
           "median_dist_mm": float(np.median(np.concatenate(absdiff))) if absdiff else None,
           "per_sweep": sweeps}
    return out


def overlap(CA, CB):
    """Share of B's points within 20 mm of A, where A has a point within 100 mm; and the reverse."""
    res = {}
    for name, P, Q in (("B_in_A", CB, CA), ("A_in_B", CA, CB)):
        d, _ = cKDTree(Q).query(P, distance_upper_bound=NEAR, workers=-1)
        both = np.isfinite(d)
        res[name + "_pct"] = 100.0 * float((d[both] <= THR[0]).sum()) / max(int(both.sum()), 1)
        res[name + "_both_seen_pct"] = 100.0 * float(both.mean())
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pairs", nargs="*", default=None, help="A:B, scan of A against the sweeps of B")
    ap.add_argument("--every", type=int, default=15, help="every n-th sweep frame (15 = 0.5 s)")
    ap.add_argument("--scan-every", type=int, default=5, help="every n-th room-scan frame for the cloud")
    ap.add_argument("--grid", type=int, nargs=2, default=[160, 90], help="coarse grid (8 x 8 pixels per cell)")
    ap.add_argument("--no-overlap", dest="overlap", action="store_false")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    pairs = [tuple(p.split(":")) for p in args.pairs] if args.pairs else PAIRS
    for a, b in pairs:
        if a not in SETS or b not in SETS:
            sys.exit(f"unknown set in {a}:{b}; known: {', '.join(SETS)}")
    grid = tuple(args.grid)

    clouds, trees, results = {}, {}, {}

    def cloud(name):
        if name not in clouds:
            root, scans, T_mc, X = map_info(SETS[name][1])
            clouds[name] = fuse_scan(load_runs(root, scans, scans, T_mc, X), args.scan_every, grid)
            trees[name] = cKDTree(clouds[name])
            tqdm.write(f"  {name}: scan cloud {len(clouds[name]):,} points ({', '.join(scans)})")
        return clouds[name]
    t0 = time.time()
    for a, b in tqdm(pairs, desc="pairs"):
        tqdm.write(f"{a} scan -> {b} sweeps")
        cloud(a)
        _, _, T_mc, X = map_info(SETS[b][1])
        root = DATA / SETS[b][0]
        sw = test_sweeps(root)
        res = changed_share(clouds[a], trees[a], load_runs(root, sw, [], T_mc, X), args.every, grid)
        if args.overlap and a != b and b in {k for k, (_, m) in SETS.items() if m != SETS[a][1]}:
            res["overlap"] = overlap(clouds[a], cloud(b))
        results[f"{a}:{b}"] = res
        tqdm.write(f"  changed {res['changed_20_pct']:.1f} % (>20 mm), {res['changed_50_pct']:.1f} % (>50 mm), "
                   f"seen {res['seen_pct']:.0f} %, {res['frames']} frames")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    meta = {"every": args.every, "scan_every": args.scan_every, "grid": list(grid), "depth_mm": [DMIN, DMAX],
            "thr_mm": list(THR), "edge_mm": EDGE, "voxel_mm": VOXEL, "near_mm": NEAR,
            "minutes": round((time.time() - t0) / 60, 1)}
    json.dump({"meta": meta, "pairs": results}, open(out / "scene_change.json", "w"), indent=1)

    floor = {a: results[f"{a}:{a}"]["changed_20_pct"] for a, b in pairs if a == b}
    L = ["# Scene change between sets, from geometry and tracker poses (tools/paper/scene_change.py)", "",
         f"Scan of A rendered into every {args.every}th sweep frame of B on a {grid[0]} x {grid[1]} grid; pixels with "
         f"depth {DMIN / 1000:g}-{DMAX / 1000:g} m, off depth edges, where the scan has a surface. Changed: no scan point "
         f"within 20 / 50 mm of the sweep point. Floor: the same share for B's own scan and sweeps (A = B). Overlap: share of B's scan "
         f"points within 20 mm of A's, where both scans saw the room (and the reverse).", "",
         "| Scan A | Sweeps B | Frames | Seen (%) | Changed >20 mm (%) | per sweep | Changed >50 mm (%) | "
         "Floor of B (%) | Median dist. (mm) | Overlap B in A / A in B (%) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for (a, b) in pairs:
        r = results[f"{a}:{b}"]
        rng = r["changed_20_sweep_range"]
        ov = r.get("overlap")
        L.append(f"| {a} | {b} | {r['frames']} | {r['seen_pct']:.0f} | {r['changed_20_pct']:.1f} | "
                 f"{rng[0]:.1f}-{rng[1]:.1f} | {r['changed_50_pct']:.1f} | "
                 f"{floor[b]:.1f} | {r['median_dist_mm']:.1f} | "
                 + (f"{ov['B_in_A_pct']:.1f} / {ov['A_in_B_pct']:.1f}" if ov else "-") + " |"
                 if b in floor else
                 f"| {a} | {b} | {r['frames']} | {r['seen_pct']:.0f} | {r['changed_20_pct']:.1f} | "
                 f"{rng[0]:.1f}-{rng[1]:.1f} | {r['changed_50_pct']:.1f} | - | {r['median_dist_mm']:.1f} | "
                 + (f"{ov['B_in_A_pct']:.1f} / {ov['A_in_B_pct']:.1f}" if ov else "-") + " |")
    L += ["", f"Run time {meta['minutes']} min. P-people, F2-subj2 and F2-arm have no own scan (they use P-rearr2's / "
          "F2-large's map), so they have no floor of their own."]
    (out / "scene_change.md").write_text("\n".join(L) + "\n")
    print(f"-> {out / 'scene_change.md'}, {out / 'scene_change.json'}")


if __name__ == "__main__":
    main()
