"""
camera_correction_step2.md: final numbers with the new camera correction (room-503) and the robust alignment.
Re-scoring of stored results only; outputs in runs/paper_final/refit_correction/.

  section A  is the robust alignment justified? per map: room-scan images above 10 / 20 / 50 / 100 mm, robust vs
             Kabsch shift at the US image centre, whether the large errors are consecutive, their weight in the
             soft-L1 fit, and the dependence of the robust fit on its start (Kabsch, identity, 10 random starts).
             Stops if more than 20 % of the images of a map are above 20 mm.

  python tools/paper/refit_step2.py --section A
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "tools" / "paper"), str(REPO), str(REPO / "tools")]
import refit_correction as rc  # noqa: E402

OUT = rc.OUT
MAPS = ["repro/map-3XX", "map-3XX-room301", "repro/map-3XX-noloops", "map-4XXA", "map-4XXB", "map-4XXC",
        "map-5XXA-exam", "map-5XXA-generic", "map-5XXA-both", "map-5XXA-after", "map-5XXB-exam", "map-5XXB-generic",
        "map-5XXC-exam", "map-5XXC-generic", "map-5XXE-exam", "map-5XXE-generic"]
STOP_SHARE, STOP_MM = 20.0, 20.0


def us_centre():
    import scr_anchor as sa
    T_mc = np.load(REPO / "T_marker_cam.npy")
    scaling, rigid = sa.read_us_calib(str(REPO / "calib_matrix.csv"))
    return np.linalg.inv(T_mc) @ rigid @ scaling @ np.array([320.0, 240.0, 0.0, 1.0])


def robust_from(Te, Tg, X, A0):
    return rc.robust_A(Te, Tg, X, A0)


def section_a(L, Xn):
    import scr_map as sm
    P = us_centre()
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    say("## A. Is the robust alignment justified?")
    say("")
    say("New correction (room-503), robust alignment (soft L1, 5 mm, camera centre and view points; "
        "`refit_correction.robust_A`). Camera error = camera position after the alignment against the tracker. "
        "Weight = soft-L1 weight 1/sqrt(1 + (r/5 mm)^2), mean over the residual components of an image.")
    say("")
    say("| Map | images | camera error median (mm) | > 10 mm | > 20 mm | > 50 mm | > 100 mm | longest run > 20 mm "
        "(images, % of scan) | runs > 20 mm | weight of images > 20 mm (median) | robust vs Kabsch shift at the US "
        "centre, median / max (mm) | start dependence: max difference at the US centre among the starts that reach the lowest cost (mm) |")
    say("|---|---|---|---|---|---|---|---|---|---|---|---|")
    stop = []
    rng = np.random.default_rng(0)
    for m in tqdm(MAPS, desc="maps", file=sys.stdout):
        items, est, gt, A_old, _, _ = rc.load_map(REPO / "runs" / m)
        ok = [(n, r) for n, r in items if np.isfinite(est[n][r]).all()]
        Te = np.stack([est[n][r] for n, r in ok])
        Tg = np.stack([gt[n][r] for n, r in ok])
        Ak = sm.align(Te @ Xn, Tg)
        Ar = robust_from(Te, Tg, Xn, Ak)
        d = np.linalg.norm((Ar @ Te @ Xn)[:, :3, 3] - Tg[:, :3, 3], axis=1)
        share = {t: 100 * float(np.mean(d > t)) for t in (10, 20, 50, 100)}
        # consecutive? runs of images above 20 mm, in scan order (per scan run)
        big = d > STOP_MM
        runs, longest, cur, prev = 0, 0, 0, None
        for (n, r), b in zip(ok, big):
            if b and prev is not None and prev[0] == n and cur > 0:
                cur += 1
            elif b:
                cur, runs = 1, runs + 1
            else:
                cur = 0
            longest = max(longest, cur)
            prev = (n, r) if b else None
        # soft-L1 weight of the images above 20 mm
        G = np.einsum("nij,kj->nki", Tg[:, :3, :3], sm.GRAPH_POINTS) + Tg[:, None, :3, 3]
        T = Ar @ Te @ Xn
        res = np.einsum("nij,kj->nki", T[:, :3, :3], sm.GRAPH_POINTS) + T[:, None, :3, 3] - G
        w = (1 / np.sqrt(1 + (res / 5.0) ** 2)).reshape(len(res), -1).mean(1)
        wbig = f"{np.median(w[big]):.3f}" if big.any() else "–"
        sk = np.linalg.norm((Ar @ Te @ Xn @ P)[:, :3] - (Ak @ Te @ Xn @ P)[:, :3], axis=1)
        # start dependence: Kabsch, identity, 10 random starts
        starts = [Ak, np.eye(4)]
        for _ in range(10):
            S = np.eye(4)
            S[:3, :3] = Rotation.random(random_state=rng.integers(1 << 31)).as_matrix()
            S[:3, 3] = rng.normal(0, 500, 3)
            starts.append(S)
        def cost(A):
            T2 = A @ Te @ Xn
            r = (np.einsum("nij,kj->nki", T2[:, :3, :3], sm.GRAPH_POINTS) + T2[:, None, :3, 3] - G) / 5.0
            return float((2 * (np.sqrt(1 + r ** 2) - 1)).sum())
        ref = (Ar @ Te @ Xn @ P)[:, :3]
        c0 = cost(Ar)
        sols = [(cost(A2), float(np.max(np.linalg.norm((A2 @ Te @ Xn @ P)[:, :3] - ref, axis=1))))
                for A2 in (robust_from(Te, Tg, Xn, S) for S in starts[1:])]
        best = min([c0] + [c for c, _ in sols])
        same = [d for c, d in sols if c <= best * (1 + 1e-6) + 1e-9]
        other = [(c, d) for c, d in sols if c > best * (1 + 1e-6) + 1e-9]
        dev = (f"{max(same) if same else 0:.2g} ({len(same)} of 11 reach the minimum"
               + (f"; Kabsch start {'is' if c0 <= best * (1 + 1e-6) + 1e-9 else 'is NOT'} at it"
                  f"; the others end {min(d for _, d in other):.0f}+ mm away at {min(c for c, _ in other) / best:.1f}x the cost"
                  if other else f"; Kabsch start {'is' if c0 <= best * (1 + 1e-6) + 1e-9 else 'is NOT'} at it") + ")")
        say(f"| `{m}` | {len(d)} | {np.median(d):.2f} | {share[10]:.1f} % | {share[20]:.1f} % | {share[50]:.1f} % | "
            f"{share[100]:.1f} % | {longest} ({100 * longest / len(d):.1f} %) | {runs} | {wbig} | "
            f"{np.median(sk):.2f} / {sk.max():.2f} | {dev} |")
        if share[20] > STOP_SHARE:
            stop.append(f"{m}: {share[20]:.1f} % of the images above {STOP_MM:g} mm")
    say("")
    say(f"Stop rule: more than {STOP_SHARE:g} % of the images of a map above {STOP_MM:g} mm. "
        + ("**Triggered:** " + "; ".join(stop) if stop else "Not triggered for any map."))
    return stop


# ================================================================================================ helpers B, C, D
TR = REPO / "runs"
PF = TR / "paper_final"
VAR = OUT / "tracks"
_MAPS = {}


def map_fit(mdir, X):
    """(A_old, robust A with X fixed, Te, Tg) of a stored map (cached)."""
    import scr_map as sm
    key = (str(mdir), X.tobytes())
    if key not in _MAPS:
        items, est, gt, A_old, X_old, _ = rc.load_map(Path(mdir))
        ok = [(n, r) for n, r in items if np.isfinite(est[n][r]).all()]
        Te = np.stack([est[n][r] for n, r in ok])
        Tg = np.stack([gt[n][r] for n, r in ok])
        Ar = rc.robust_A(Te, Tg, X, sm.align(Te @ X, Tg))
        _MAPS[key] = (A_old, Ar, X_old)
    return _MAPS[key]


def track_robust(folder, Xn):
    """Proposed system, new correction + robust alignment: re-scored (or reused) track."""
    m = rc.network_map(folder)
    A_old, Ar, _ = map_fit(m, Xn)
    return rc.rescore(folder, Xn, Ar @ np.linalg.inv(A_old), "new-robust")


def stats(v):
    v = np.array([x for x in v if np.isfinite(x)], float)
    if not len(v):
        return (np.nan, np.nan, np.nan, 0)
    return (float(v.mean()), float(v.std(ddof=1)) if len(v) > 1 else np.nan, float(v.max()), len(v))


def f2(x):
    return "–" if x is None or not np.isfinite(x) else f"{x:.2f}"


def shape_of(Tus_p, Tus_g, S):
    """Shape error as tools/us_analysis.sweep_metrics, from US-image poses of the frames with a US image."""
    from us_analysis import PX, kabsch
    P5 = S @ np.stack([PX[:, 0], PX[:, 1], np.zeros(5), np.ones(5)])
    ok = np.isfinite(Tus_p).all((1, 2)) & np.isfinite(Tus_g).all((1, 2))
    if ok.sum() < 2:
        return np.nan
    Xp, Xg = (Tus_p[ok] @ P5)[:, :3].transpose(0, 2, 1), (Tus_g[ok] @ P5)[:, :3].transpose(0, 2, 1)
    R_, t = kabsch(Xp.reshape(-1, 3), Xg.reshape(-1, 3))
    return float(np.median(np.linalg.norm(Xp @ R_.T + t - Xg, axis=2).mean(1)))


# ================================================================================================ C: ORB-SLAM3
ORB_SPLITS = ["3XX", "4XXA", "4XXB", "4XXC", "4XXD", "4XXE", "5XXA-exam", "5XXB-exam", "5XXC-exam", "5XXD-exam",
              "5XXE-exam"]
ORB_REPLACED = {"slam-5XXC-exam-occ60-loc": TR / "slam-5XXC-exam-occ60-loc-r4",
                "slam-5XXC-exam-occ60-reloc": TR / "slam-5XXC-exam-occ60-reloc-r2",
                "slam-5XXB-exam-occ60-reloc": TR / "slam-5XXB-exam-occ60-reloc-r2"}
NEW_ORB_X = TR / "slam-5XXA-after-map" / "slam_eval.json"


def orb_folder(name):
    if name in ORB_REPLACED:
        return ORB_REPLACED[name]
    return PF / name if (PF / name / "slam_eval.json").exists() else TR / name


def orb_score(folder, X=None, robust=False):
    """Score a stored ORB-SLAM3 trajectory as tools/slam_baseline.py evaluate (same functions). X None = as stored
    (fixed from cam_calib_from, or fitted jointly); else X fixed with a Kabsch (robust=False) or robust alignment.
    -> {sweep: (absolute, shape, share of frames above 10 mm)}."""
    import csv as _csv
    import scr_anchor as sa
    import scr_map as sm
    sys.path.insert(0, str(REPO / "tools"))
    import slam_baseline as sb
    a = json.load(open(folder / "slam_eval.json"))["args"]
    ds, sweeps, T_mc = sb.load_runs(a["root"], a["scan_runs"], a["runs"], a["hand_eye"])
    traj = sb.read_tum(REPO / a["traj"])
    est = {n: np.full_like(ds.runs[n]["T_world_cam"], np.nan) for n in ds.runs}
    for t, name, row in _csv.reader(list(open(REPO / a["seq"] / "index.csv"))[1:]):
        if name in est and t in traj:
            est[name][int(row)] = traj[t]
    items = [(n, int(r)) for n in a["scan_runs"] for r in np.concatenate(ds.runs[n]["segments"])]
    gt = {n: ds.runs[n]["T_world_cam"] for n in ds.runs}
    if X is None:
        calib = np.asarray(json.load(open(REPO / a["cam_calib_from"]))["cam_calib"], float) if a.get("cam_calib_from") \
            else (not a.get("no_cam_calib"))
        A, _, Xu = sm.map_errors(est, gt, items, calib=calib)
    else:
        ok = [(n, r) for n, r in items if np.isfinite(est[n][r]).all()]
        Te = np.stack([est[n][r] for n, r in ok])
        Tg = np.stack([gt[n][r] for n, r in ok])
        A = sm.align(Te @ X, Tg)
        if robust:
            A = rc.robust_A(Te, Tg, X, A)
        Xu = X
    scaling, rigid = sa.read_us_calib(a["calib"])
    T_cam_us = np.linalg.inv(T_mc) @ rigid
    P = T_cam_us @ scaling @ np.stack([sa.US_PX[:, 0], sa.US_PX[:, 1], np.zeros(5), np.ones(5)])
    out = {}
    for sw in sweeps:
        r = ds.runs[sw]
        errs, segs, Tp, Tgl, hasus = [], [], [], [], []
        for seg in r["segments"]:
            T = A @ est[sw][seg] @ Xu
            if a["smooth"] > 0:
                T = sa.smooth_poses(r["stamps"][seg], T, np.ones(len(seg)), a["smooth"])
            segs.append(np.arange(len(errs), len(errs) + len(seg)))
            errs.extend(T)
            for x, Tn in zip(seg, T):
                us = r["df"]["us"].iloc[x]
                hasus.append(isinstance(us, str))
                Tp.append(Tn @ T_cam_us)
                Tgl.append(r["T_world_cam"][x] @ T_cam_us)
        rows = np.concatenate(r["segments"])
        err, _ = sa.us_errors(np.array(errs), r["T_world_cam"][rows], P, segs, steps=(1,))
        hasus = np.array(hasus)
        sh = shape_of(np.array(Tp)[hasus], np.array(Tgl)[hasus], scaling)
        med = float(np.nanmedian(err)) if np.isfinite(err).any() else np.nan
        out[sw] = (med, sh, float(100 * np.nanmean(err > 10)) if np.isfinite(err).any() else np.nan)
    return out


def section_c(L, Xn_orb):
    from scipy.stats import wilcoxon
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    say("\n## C. ORB-SLAM3")
    o = json.load(open(TR / "slam-3XX/slam_eval.json"))
    n = json.load(open(NEW_ORB_X))
    say("")
    say("**C1. Stored runs:** the ORB-SLAM3 correction comes from `runs/slam-3XX` (full SLAM of Ref-F1's room-301 + "
        "room-302, trajectory refined at shutdown), fitted jointly with the alignment (robust, `align_calib`) on 3XX; "
        "every other set takes it fixed (`--cam-calib-from runs/slam-3XX/slam_eval.json`) with a **Kabsch** alignment "
        "(`scr_map.align`, the code path for a fixed correction) on its own room-scan frames.")
    say("")
    m0, m1 = o["map"], n["map"]
    say(f"**C2, C3. room-503 map:** `runs/slam-5XXA-after-map` (one ORB-SLAM3 mapping run of the 60 s scan, "
        f"`rgbd_online` mode slam, settings of the paper's runs; 1796 / 1796 images tracked, one map; sequence "
        f"`runs/slam-5XXA-after/seq`). Correction fitted jointly with the robust alignment on its refined trajectory: "
        f"map error {m1['pos_mm_median']:.2f} / {m1['pos_mm_p90']:.2f} mm (median / p90; current Ref-F1 map "
        f"{m0['pos_mm_median']:.2f} / {m0['pos_mm_p90']:.2f}); correction {m1['calib_mm']:.2f} mm, {m1['calib_deg']:.2f} deg "
        f"(current {m0['calib_mm']:.2f} mm, {m0['calib_deg']:.2f} deg).")
    names = []
    for sp in ORB_SPLITS:
        for m in ("loc", "loc-r2", "loc-r3", "reloc"):
            names.append((sp, m, f"slam-{sp}-{m}"))
    extra = [("5XXA-generic", m, f"slam-5XXA-generic-{m}") for m in ("loc", "reloc")]
    for sp in ("5XXB-exam", "5XXC-exam"):
        for oc in ("occ30", "occ60"):
            for m in ("loc", "reloc"):
                extra.append((f"{sp}-{oc}", m, f"slam-{sp}-{oc}-{m}"))
    for d in sorted(TR.glob("slam-*-rep*")):
        dn = json.load(open(d / ".done")) if (d / ".done").exists() else {}
        if dn.get("status") == "COMPLETE" and (d / "slam_eval.json").exists():
            sp, m = d.name[5:].rsplit("-", 2)[0], d.name.rsplit("-", 2)[1]
            extra.append((sp, f"{m}-{d.name.rsplit('-', 1)[1]}", d.name))
    cur, new, fail = {}, {}, []
    for sp, m, name in tqdm(names + extra, desc="ORB-SLAM3 runs", file=sys.stdout):
        f = orb_folder(name)
        if not (f / "slam_eval.json").exists():
            continue
        st = json.load(open(f / "slam_eval.json"))
        stv = {k: v["us_median"] for k, v in st["sweeps"].items()}
        c = orb_score(f)
        for k, v in stv.items():
            if np.isfinite(v) and abs(c[k][0] - v) > 1e-6:
                fail.append(f"ORB reproduction {name} {k}: {c[k][0]:.4f} vs stored {v:.4f}")
        cur[(sp, m)] = c
        new[(sp, m)] = orb_score(f, Xn_orb, robust=True)
    say("")
    say(f"Reproduction: the stored ORB-SLAM3 absolute errors of {len(cur)} runs are recomputed with the stored "
        f"correction and alignment: {'all equal' if not fail else f'{len(fail)} differences'}.")
    say("")
    say("### C5. Per set (absolute: mean ± SD, worst sweep; shape: mean ± SD), current / new, mm")
    say("")
    say("| Set | Mode / run | n | absolute, current | absolute, new | worst, current / new | shape, current | shape, new |")
    say("|---|---|---|---|---|---|---|---|")
    for (sp, m), c in cur.items():
        nn = new[(sp, m)]
        ac, an = stats([v[0] for v in c.values()]), stats([v[0] for v in nn.values()])
        sc, sn = stats([v[1] for v in c.values()]), stats([v[1] for v in nn.values()])
        say(f"| {sp} | {m} | {ac[3]} | {f2(ac[0])} ± {f2(ac[1])} | {f2(an[0])} ± {f2(an[1])} | {f2(ac[2])} / {f2(an[2])} | "
            f"{f2(sc[0])} ± {f2(sc[1])} | {f2(sn[0])} ± {f2(sn[1])} |")
    return cur, new, fail


def orb_compare(L, cur, new, prop_cur, prop_new):
    from scipy.stats import wilcoxon
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    say("\n### C5. Forearm mean over 4 sets (Rearr-F2 + second volunteer merged), localisation only, current / new")
    say("")
    say("| Run | with run-426, current | new | without run-426, current | new |")
    say("|---|---|---|---|---|")
    for m in ("loc", "loc-r2", "loc-r3", "reloc"):
        row = []
        for drop in (False, True):
            for d in (cur, new):
                sets = []
                for grp in (["4XXA"], ["4XXB"], ["4XXC", "4XXD"], ["4XXE"]):
                    v = [x[0] for sp in grp for k, x in d[(sp, m)].items() if not (drop and sp == "4XXE" and k == "run-426")]
                    sets.append(stats(v)[0])
                row.append(f"{np.mean(sets):.2f} ± {np.std(sets, ddof=1):.2f}")
        say(f"| {m} | {row[0]} | {row[1]} | {row[2]} | {row[3]} |")
    say("\n### C5. ORB-SLAM3 against the proposed system over the 63 test sweeps (absolute, 2 s), current / new")
    say("")
    say("Difference = ORB-SLAM3 minus proposed; 95 % bootstrap over sweeps (10 000, seed 0); two-sided Wilcoxon. "
        "Current: both with their current correction and alignment; new: both with the room-503 correction and the "
        "robust alignment.")
    say("")
    say("| Mode / run | ORB-SLAM3 lower (current / new) | mean difference (current / new) | 95 % CI (current / new) | p (current / new) |")
    say("|---|---|---|---|---|")
    for m in ("loc", "loc-r2", "loc-r3", "reloc"):
        cells = []
        for d, prop in ((cur, prop_cur), (new, prop_new)):
            a, b = [], []
            for sp in ORB_SPLITS:
                for k, x in d[(sp, m)].items():
                    pv = prop.get((sp, k))
                    if pv is not None and np.isfinite(pv) and np.isfinite(x[0]):
                        a.append(pv)
                        b.append(x[0])
            a, b = np.array(a), np.array(b)
            dd = b - a
            boot = np.random.default_rng(0).choice(dd, (10000, len(dd))).mean(1)
            lo, hi = np.percentile(boot, [2.5, 97.5])
            cells.append((int((b < a).sum()), len(dd), dd.mean(), lo, hi, wilcoxon(a, b).pvalue))
        (l0, n0, d0, a0, b0, p0), (l1, n1, d1, a1, b1, p1) = cells
        say(f"| {m} | {l0} / {l1} of {n0} | {d0:.2f} / {d1:.2f} | {a0:.2f} to {b0:.2f} / {a1:.2f} to {b1:.2f} | "
            f"{p0:.2g} / {p1:.2g} |")
    for lab, prop, d in (("current", prop_cur, cur), ("new", prop_new, new)):
        v = [(prop[("5XXA-exam", k)], x[0]) for k, x in d[("5XXA-exam", "loc")].items()]
        say(f"\nRef-P exam-view, proposed better than ORB-SLAM3 localisation run 1 on {sum(p < o for p, o in v)} of "
            f"{len(v)} sweeps ({lab}).")
    say("\n### C5. Arm-F sweeps 1 and 2 (run-425, run-426): absolute / share of images above 10 mm, current / new")
    say("")
    say("| Sweep | run | current | new |")
    say("|---|---|---|---|")
    for k in ("run-425", "run-426"):
        for m in ("loc", "loc-r2", "loc-r3", "reloc"):
            c, nn = cur[("4XXE", m)][k], new[("4XXE", m)][k]
            say(f"| {k} | {m} | {c[0]:.2f} mm, {c[2]:.0f} % | {nn[0]:.2f} mm, {nn[2]:.0f} % |")


# ================================================================================================ B
B_ROWS = [  # (set, scan, folder, sweeps)
    ("Ref-P", "exam-view", "track-v2map-5XXA-exam", None), ("Ref-P", "generic", "track-v2map-5XXA-generic", None),
    ("Ref-F1", "exam-view", "repro/track-v2map-3XX", None), ("Ref-F2", "generic", "track-v2map-4XXA", None),
    ("Rearr-P1", "exam-view", "track-v2map-5XXB-exam", None), ("Rearr-P1", "generic", "track-v2map-5XXB-generic", None),
    ("Rearr-P2", "exam-view", "track-v2map-5XXC-exam", None), ("Rearr-P2", "generic", "track-v2map-5XXC-generic", None),
    ("Rearr-F1", "generic", "track-v2map-4XXB", None),
    ("Rearr-F2 + second volunteer", "generic", ["track-v2map-4XXC", "track-v2map-4XXD"], None),
    ("Empty-P", "exam-view", "track-v2map-5XXE-exam", None), ("Empty-P", "generic", "track-v2map-5XXE-generic", None),
    ("Arm-P", "exam-view", "track-v2map-5XXD-exam", None), ("Arm-P", "generic", "track-v2map-5XXD-generic", None),
    ("Arm-F", "generic", "track-v2map-4XXE", None),
    ("Ref-F1, without loop closures", "exam-view", "repro/track-v2map-3XX-noloops", None),
    ("Ref-F1, full-resolution input", "exam-view", "track-abl-3XX-fullres", None),
    ("Ref-F1, last 3 sweeps, room-301 only", "exam-view", "track-v2map-3XX-room301", None),
    ("Ref-F1, last 3 sweeps, both scans", "exam-view", "repro/track-v2map-3XX", ["run-315", "run-316", "run-317"]),
    ("Ref-P, both scans in one map", "both", "track-v2map-5XXA-both", None),
    ("Rearr-P1, 30 %", "exam-view", "track-v2map-5XXB-exam-occ30", None),
    ("Rearr-P1, 60 %", "exam-view", "track-v2map-5XXB-exam-occ60", None),
    ("Rearr-P2, 30 %", "exam-view", "track-v2map-5XXC-exam-occ30", None),
    ("Rearr-P2, 60 %", "exam-view", "track-v2map-5XXC-exam-occ60", None),
    ("Rearr-P2 with Rearr-P1's (generic) map", "outdated", "track-v2map-5XXC-oldB", None),
    ("Rearr-P2 with Rearr-P1's map, run-517", "outdated", "track-v2map-5XXC-oldB", ["run-517"]),
    ("Arm-F sweep 1 (run-425)", "generic", "track-v2map-4XXE", ["run-425"]),
    ("Arm-F sweep 2 (run-426)", "generic", "track-v2map-4XXE", ["run-426"]),
    # supplement
    ("Ref-F1, 20 epochs", "exam-view", "track-abl-3XX-e20", None),
    ("Ref-F1, 40 epochs", "exam-view", "track-abl-3XX-e40", None),
    ("Ref-F1, 80 epochs", "exam-view", "track-abl-3XX-e80", None),
    ("Ref-F1, geometric augmentation", "exam-view", "track-abl-3XX-aug", None),
    ("Ref-F1, training seed 1", "exam-view", "repro/track-v2map-3XX-seed1", None),
    ("Ref-F1, training seed 2", "exam-view", "repro/track-v2map-3XX-seed2", None),
    *[(f"{n}, training seed {k}", "exam-view", f"track-v2map-{s}-exam-seed{k}", None)
      for n, s in (("Ref-P", "5XXA"), ("Rearr-P1", "5XXB"), ("Rearr-P2", "5XXC"), ("Arm-P", "5XXD"), ("Empty-P", "5XXE"))
      for k in (1, 2)],
    ("Ref-P, map of room-503 (correction fitted on the same scan)", "exam-view (after)", "track-v2map-5XXA-after", None),
    ("Rearr-P1 with Ref-P's map", "outdated", "track-v2map-5XXB-oldA", None),
    ("Rearr-P2 with Ref-P's map", "outdated", "track-v2map-5XXC-oldA", None),
    ("Empty-P with Rearr-P2's map", "outdated", "track-v2map-5XXE-oldC", None),
]


def variant_shapes(folder, which_dir, X):
    """Shape (tracked frames with a US image) for no smoothing, real time 1 s / 0.25 s delay, causal 0.25 s, and
    smoothed 2 s, from the poses.npz of a re-scored (or the stored) track; as scr_anchor.py track evaluates them."""
    import scr_anchor as sa
    from dataloader import RPRConfig, RPRDataset, load_hand_eye, test_sweeps
    a = rc.track_args(folder)
    z = np.load(which_dir / "poses.npz")
    T_mc = load_hand_eye(REPO / "T_marker_cam.npy", "mm")
    ds = RPRDataset(a["test_root"], test_sweeps(a["test_root"], a.get("test_runs")), [],
                    RPRConfig(T_marker_cam=T_mc, image_size=(360, 640)))
    scaling, rigid = sa.read_us_calib(a["calib"])
    T_cam_us = np.linalg.inv(T_mc) @ rigid
    res = {k: {} for k in ("raw", "rt", "causal", "s2")}
    for sw in ds.runs:
        rows, T, inl = z[f"{sw}_rows"], z[f"{sw}_T"] @ X, z[f"{sw}_inl"]
        r = ds.runs[sw]
        seg_of = {int(x): k for k, s_ in enumerate(r["segments"]) for x in s_}
        segs = [np.flatnonzero(np.array([seg_of[int(x)] for x in rows]) == k) for k in range(len(r["segments"]))]
        segs = [s_ for s_ in segs if len(s_) > 1]
        t = r["stamps"][rows]
        est = {"raw": T}
        for key, W, lag in (("rt", 1.0, 0.25), ("causal", 0.25, 0.0), ("s2", 2.0, None)):
            Ts = np.full_like(T, np.nan)
            for s_ in segs:
                Ts[s_] = sa.smooth_poses(t[s_], T[s_], inl[s_], W, lag=lag) if lag is not None else \
                    sa.smooth_poses(t[s_], T[s_], inl[s_], W)
            est[key] = Ts
        us = np.array([isinstance(r["df"]["us"].iloc[int(x)], str) for x in rows])
        Tg = r["T_world_cam"][rows] @ T_cam_us
        for key, Te in est.items():
            Tq = Te.copy()
            Tq[inl < a["gate"]] = np.nan if key == "raw" else Tq[inl < a["gate"]]
            res[key][sw] = shape_of((Tq @ T_cam_us)[us], Tg[us], scaling)
    return res


def section_b(L, Xn):
    from scipy.stats import spearmanr, wilcoxon
    say = lambda s="": (L.append(s), print(s, flush=True))      # noqa: E731
    say("\n## B. Proposed system, new correction (room-503) and robust alignment: tables for the paper")
    say("")
    say("Absolute and shape error per set: mean ± SD over sweeps (ddof = 1), worst sweep, n; current = the paper's "
        "present values (correction from Ref-F1, Kabsch alignment except the Ref-F1 maps). Shape from the 2 s exports.")
    say("")
    say("| Set | Scan | n | absolute, new | shape, new | worst, new | absolute, current | shape, current | worst, current |")
    say("|---|---|---|---|---|---|---|---|---|")
    newsweep = {}
    for name, scan, folder, sweeps in tqdm(B_ROWS, desc="B rows", file=sys.stdout):
        fs = folder if isinstance(folder, list) else [folder]
        an, sn, ac, sc = [], [], [], []
        for f in fs:
            na, ns = track_robust(f, Xn)
            ca, cs = rc.stored(f)
            sw = sweeps or sorted(ca["smoothed 2 s"])
            an += [na["smoothed 2 s"][k] for k in sw]
            sn += [ns.get(k, np.nan) for k in sw]
            ac += [ca["smoothed 2 s"][k] for k in sw]
            sc += [cs.get(k, np.nan) for k in sw]
            for k in sw:
                newsweep[(f, k)] = (na["smoothed 2 s"][k], ns.get(k, np.nan))
        A, S, C, D = stats(an), stats(sn), stats(ac), stats(sc)
        say(f"| {name} | {scan} | {A[3]} | {f2(A[0])} ± {f2(A[1])} | {f2(S[0])} ± {f2(S[1])} | {f2(A[2])} | "
            f"{f2(C[0])} ± {f2(C[1])} | {f2(D[0])} ± {f2(D[1])} | {f2(C[2])} |")
    # forearm mean, 4 sets
    for lab, idx in (("new", 0), ("current", 1)):
        sets_a, sets_s = [], []
        for grp in (["track-v2map-4XXA"], ["track-v2map-4XXB"], ["track-v2map-4XXC", "track-v2map-4XXD"], ["track-v2map-4XXE"]):
            va, vs = [], []
            for f in grp:
                if idx == 0:
                    na, ns = track_robust(f, Xn)
                else:
                    na, ns = rc.stored(f)
                va += list(na["smoothed 2 s"].values())
                vs += [ns[k] for k in na["smoothed 2 s"]]
            sets_a.append(stats(va)[0])
            sets_s.append(stats(vs)[0])
        say(f"\nForearm mean over 4 sets ({lab}): absolute {np.mean(sets_a):.2f} ± {np.std(sets_a, ddof=1):.2f}, shape "
            f"{np.mean(sets_s):.2f} ± {np.std(sets_s, ddof=1):.2f} (mean of the set means ± SD between them).")

    # B2: shape without smoothing, real time, causal (Ref-F1)
    say("\n### B2. Ref-F1: absolute and shape without smoothing, real time and causal")
    f = "repro/track-v2map-3XX"
    na, _ = track_robust(f, Xn)
    ca, _ = rc.stored(f)
    vn = variant_shapes(f, VAR / "new-robust" / f.replace("/", "__"), Xn)
    Xo = np.asarray(json.load(open(rc.CURRENT))["cam_calib"], float)
    vc = variant_shapes(f, TR / f, Xo)
    keys = {"raw": "raw", "rt": "real time 1 s, delay 0.25 s", "causal": "real time 0.25 s, delay 0 s", "s2": "smoothed 2 s"}
    say("")
    say("| Variant | absolute, new | shape, new | absolute, current | shape, current (recomputed here) |")
    say("|---|---|---|---|---|")
    for k, lab in (("raw", "no smoothing"), ("rt", "real time (1 s, delay 0.25 s)"), ("causal", "causal (0.25 s)"),
                   ("s2", "smoothed 2 s (check: tracked frames, not the export)")):
        A, S = stats(list(na[keys[k]].values())), stats(list(vn[k].values()))
        C, D = stats(list(ca[keys[k]].values())), stats(list(vc[k].values()))
        say(f"| {lab} | {f2(A[0])} ± {f2(A[1])} | {f2(S[0])} ± {f2(S[1])} | {f2(C[0])} ± {f2(C[1])} | {f2(D[0])} ± {f2(D[1])} |")
    say("Shapes on the tracked frames (every 2nd row with a US image), as the paper's \"no smoothing (shape on tracked "
        "frames)\"; the current column checks the method against the paper's 1.91 (no smoothing), 1.74 (real time) and "
        "1.89 (causal).")

    # B3: without camera correction, robust alignment
    say("\n### B3. Ref-F1 without camera correction, robust alignment")
    fnc = "repro/track-v2map-3XX-nocalib"
    A_old, Ar, _ = map_fit(rc.network_map(fnc), np.eye(4))
    na, ns = rc.rescore(fnc, np.eye(4), Ar @ np.linalg.inv(A_old), "nocalib-robust")
    ca, cs = rc.stored(fnc)
    A, S = stats(list(na["smoothed 2 s"].values())), stats(list(ns.values()))
    C, D = stats(list(ca["smoothed 2 s"].values())), stats(list(cs.values()))
    say(f"- robust alignment, no correction: absolute {f2(A[0])} ± {f2(A[1])}, shape {f2(S[0])} ± {f2(S[1])} (n {A[3]}); "
        f"stored (Kabsch alignment): {f2(C[0])} ± {f2(C[1])}, shape {f2(D[0])} ± {f2(D[1])}")

    # B5, B6: statistics
    say("\n### B5. Statistics (new)")
    import csv as _csv
    lens = {(r["folder"], r["sweep"]): float(r["length_mm"]) for r in _csv.DictReader(open(PF / "recompute/sweeps.csv"))}
    folder_of = {s: f for s, f in [("3XX", "repro/track-v2map-3XX"), *[(x, f"track-v2map-{x}") for x in
                                   ("4XXA", "4XXB", "4XXC", "4XXD", "4XXE")],
                                   *[(x, f"track-v2map-{x}-exam") for x in ("5XXA", "5XXB", "5XXC", "5XXD", "5XXE")]]}
    xs, ys = [], []
    for (s, sw), L_ in lens.items():
        na, ns = track_robust(folder_of[s], Xn)
        xs.append(L_)
        ys.append(ns.get(sw, np.nan))
    ok = np.isfinite(ys)
    r_ = spearmanr(np.array(xs)[ok], np.array(ys)[ok])
    say(f"- Spearman, path length (tracker, 1 s smoothing; `runs/paper_final/recompute/sweeps.csv`) against the shape "
        f"error, {ok.sum()} sweeps: rho = {r_.statistic:.2f}, p = {r_.pvalue:.3f}")
    for lab, getter in (("new", lambda f: track_robust(f, Xn)), ("current", rc.stored)):
        e, _ = getter("track-v2map-5XXA-exam")
        g, _ = getter("track-v2map-5XXA-generic")
        k = sorted(e["smoothed 2 s"])
        w = wilcoxon([e["smoothed 2 s"][x] for x in k], [g["smoothed 2 s"][x] for x in k], method="exact")
        say(f"- Ref-P, exam-view against generic scan, exact two-sided Wilcoxon ({lab}): p = {w.pvalue:.4f} (n {len(k)})")
    say("\n### B6. Exam-view against generic scan per sweep (absolute, new / current)")
    say("")
    say("| Set | exam-view better on | mean exam-view | mean generic |")
    say("|---|---|---|---|")
    for nm, s in (("Ref-P", "5XXA"), ("Rearr-P1", "5XXB"), ("Rearr-P2", "5XXC"), ("Arm-P", "5XXD"), ("Empty-P", "5XXE")):
        cells = []
        for getter in (lambda f: track_robust(f, Xn), rc.stored):
            e, _ = getter(f"track-v2map-{s}-exam")
            g, _ = getter(f"track-v2map-{s}-generic")
            k = sorted(e["smoothed 2 s"])
            ev, gv = np.array([e["smoothed 2 s"][x] for x in k]), np.array([g["smoothed 2 s"][x] for x in k])
            cells.append((int((ev < gv).sum()), len(k), ev.mean(), gv.mean()))
        (a0, n0, e0, g0), (a1, _, e1, g1) = cells
        say(f"| {nm} | {a0} / {a1} of {n0} | {e0:.2f} / {e1:.2f} | {g0:.2f} / {g1:.2f} |")
    return newsweep


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--section", nargs="+", default=["A"], choices=["A", "B", "C"])
    args = ap.parse_args()
    rc.REUSE = True                                    # re-scored tracks of the same correction are reused
    Xn = np.asarray(json.load(open(OUT / "correction.json"))["X_new"], float)
    if "A" in args.section:
        L = ["# Camera correction, step 2 (tools/paper/refit_step2.py)", ""]
        stop = section_a(L, Xn)
        (OUT / "report_step2_A.md").write_text("\n".join(L) + "\n")
        print(f"\nwritten: {OUT / 'report_step2_A.md'}")
        if stop:
            sys.exit(2)
    if "B" in args.section:
        L = []
        section_b(L, Xn)
        (OUT / "report_step2_B.md").write_text("\n".join(L) + "\n")
    if "C" in args.section:
        L, fail = [], []
        Xo_new = np.asarray(json.load(open(NEW_ORB_X))["cam_calib"], float)
        cur, new, fail = section_c(L, Xo_new)
        prop_cur, prop_new = {}, {}
        for sp, f in [("3XX", "repro/track-v2map-3XX"), *[(x, f"track-v2map-{x}") for x in ("4XXA", "4XXB", "4XXC", "4XXD", "4XXE")],
                      *[(f"{x}-exam", f"track-v2map-{x}-exam") for x in ("5XXA", "5XXB", "5XXC", "5XXD", "5XXE")]]:
            ca, _ = rc.stored(f)
            na, _ = track_robust(f, Xn)
            for k, v in ca["smoothed 2 s"].items():
                prop_cur[(sp, k)] = v
                prop_new[(sp, k)] = na["smoothed 2 s"][k]
        orb_compare(L, cur, new, prop_cur, prop_new)
        L = [f"CHECK FAILED (C): {len(fail) or 'none'}"] + [f"- {x}" for x in fail[:30]] + L
        (OUT / "report_step2_C.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
