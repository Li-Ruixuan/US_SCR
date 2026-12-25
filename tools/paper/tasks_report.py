"""
tasks_tomorrow.md, tasks 4-7A, from stored results only (no tracking, no training, no ORB-SLAM3 run). Room-503
correction and robust alignment throughout (refit_correction.py / refit_step2.py). Each task writes its section to
runs/paper_final/tasks_report/<task>.md; `all` joins them into runs/paper_final/tasks_report.md.

  t4  distance figure (supplement S8): error against the marker distance to the tracker, rank correlation per set and
      scan, error at the near and far end of the distance range -> fig_s_gt_distance_new.png
  t5  coverage without the tracker: the same rule (room-scan pose within 30 mm and 10 deg) with the system's own poses
      (self-mapped room-scan poses, smoothed sweep poses, both in the map frame; no tracker pose, no alignment)
  t6  SCR as a check for ORB-SLAM3: both systems in one frame by a robust fit on the shared room-scan images; flags at
      the US image centre (main rule fixed: image > 20 mm, sweep flagged if > 10 % of its images)
  t7  length measurement, part A: pairs of images 50 / 100 / 150 mm apart (tracker), length error of the system

  python tools/paper/tasks_report.py t4 t5 t6 t7       # or: all
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refit_correction as rc  # noqa: E402
import refit_step2 as s2  # noqa: E402

REPO = rc.REPO
R = REPO / "runs"
NEWR = rc.OUT / "tracks" / "new-robust"
SEC = R / "paper_final" / "tasks_report"
OUTMD = R / "paper_final" / "tasks_report.md"
XN = np.asarray(json.load(open(rc.OUT / "correction.json"))["X_new"], float)
X_ORB = np.asarray(json.load(open(s2.NEW_ORB_X))["cam_calib"], float)

# (set, scan, track folders, map folder of the network)
SETS = [
    ("Ref-F1", "exam-view", ["repro/track-v2map-3XX"]),
    ("Ref-P", "exam-view", ["track-v2map-5XXA-exam"]), ("Rearr-P1", "exam-view", ["track-v2map-5XXB-exam"]),
    ("Rearr-P2", "exam-view", ["track-v2map-5XXC-exam"]), ("Arm-P", "exam-view", ["track-v2map-5XXD-exam"]),
    ("Empty-P", "exam-view", ["track-v2map-5XXE-exam"]),
    ("Ref-F2", "generic", ["track-v2map-4XXA"]), ("Rearr-F1", "generic", ["track-v2map-4XXB"]),
    ("Rearr-F2", "generic", ["track-v2map-4XXC", "track-v2map-4XXD"]), ("Arm-F", "generic", ["track-v2map-4XXE"]),
    ("Ref-P", "generic", ["track-v2map-5XXA-generic"]), ("Rearr-P1", "generic", ["track-v2map-5XXB-generic"]),
    ("Rearr-P2", "generic", ["track-v2map-5XXC-generic"]), ("Arm-P", "generic", ["track-v2map-5XXD-generic"]),
    ("Empty-P", "generic", ["track-v2map-5XXE-generic"]),
]


def newr(folder):
    return NEWR / folder.replace("/", "__")


def say_to(L):
    return lambda s="": (L.append(s), print(s, flush=True))


def us_centre():
    import scr_anchor as sa
    T_mc = np.load(REPO / "T_marker_cam.npy")
    scaling, rigid = sa.read_us_calib(str(REPO / "calib_matrix.csv"))
    return np.linalg.inv(T_mc) @ rigid @ scaling @ np.array([320.0, 240.0, 0.0, 1.0])


def dataset(folder):
    from dataloader import RPRConfig, RPRDataset, load_hand_eye, test_sweeps
    a = rc.track_args(folder)
    T_mc = load_hand_eye(REPO / "T_marker_cam.npy", "mm")
    return RPRDataset(a["test_root"], test_sweeps(a["test_root"], a.get("test_runs")), [],
                      RPRConfig(T_marker_cam=T_mc, image_size=(360, 640))), a


# ================================================================================================ t4
def t4():
    import pandas as pd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import supp_numbers as sn
    L = []
    say = say_to(L)
    say("## Task 4. Error against the marker distance to the tracker (supplement S8)")
    say("")
    say("Per frame: US-image error (2 s smoothing) and the marker distance along the tracker axis "
        "(`supp_numbers.g1_frames`, on the re-scored tracks with the room-503 correction and the robust alignment). "
        "Near / far end: median error of the 10 % of frames nearest to / farthest from the tracker.")
    say("")
    say("| Set | Scan | frames | distance, median (range) m | Spearman rho | error, near end | error, far end |")
    say("|---|---|---|---|---|---|---|")
    per = {}
    for name, scan, fs in tqdm(SETS, desc="t4", file=sys.stdout):
        E, Z = [], []
        for f in fs:
            e, z, _, _ = sn.g1_frames(str(newr(f).relative_to(R)), 2.0)
            E.append(e), Z.append(z)
        E, Z = np.concatenate(E), np.concatenate(Z)
        rho = float(pd.Series(E).corr(pd.Series(Z), method="spearman"))
        q1, q9 = np.percentile(Z, [10, 90])
        per[(name, scan)] = (E, Z)
        say(f"| {name} | {scan} | {len(E)} | {np.median(Z) / 1000:.2f} ({Z.min() / 1000:.2f}-{Z.max() / 1000:.2f}) | "
            f"{rho:+.2f} | {np.median(E[Z <= q1]):.2f} | {np.median(E[Z >= q9]):.2f} |")
    # figure, as fig_s_gt_distance.png: exam-view sets of Ref-F1, the forearm generic sets, the phantom exam-view sets
    groups = [("Ref-F1", [("Ref-F1", "exam-view")]),
              ("forearm, generic scans", [(n, s) for n, s, _ in SETS if s == "generic" and n.startswith(("Ref-F2", "Rearr-F", "Arm-F"))]),
              ("phantom, exam-view scans", [(n, s) for n, s, _ in SETS if s == "exam-view" and n != "Ref-F1"])]
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.linewidth": 0.6})
    fig, axs = plt.subplots(1, 3, figsize=(7.16, 2.2), constrained_layout=True)
    for ax, (g, keys) in zip(axs, groups):
        E = np.concatenate([per[k][0] for k in keys])
        Z = np.concatenate([per[k][1] for k in keys])
        band = sn.BAND
        edges = np.arange(np.floor(Z.min() / band) * band, np.ceil(Z.max() / band) * band + band, band)
        c, med, q1_, q3_, n = [], [], [], [], []
        for a, b in zip(edges[:-1], edges[1:]):
            e = E[(Z >= a) & (Z < b)]
            if len(e) >= 30:
                c.append((a + b) / 2 / 1000), med.append(np.median(e)), q1_.append(np.percentile(e, 25))
                q3_.append(np.percentile(e, 75)), n.append(len(e))
        ax2 = ax.twinx()
        ax2.bar(c, n, width=band / 1000 * 0.85, color="0.88", zorder=0)
        ax2.set_yticks([])
        ax.set_zorder(ax2.get_zorder() + 1)
        ax.patch.set_visible(False)
        ax.fill_between(c, q1_, q3_, color="#2A78D6", alpha=0.22, lw=0)
        ax.plot(c, med, "-o", color="#2A78D6", ms=3, lw=1.2)
        ax.axvline(0.95, color="0.4", ls="--", lw=0.8)
        ax.text(0.952, 0.97, "tracker volume", transform=ax.get_xaxis_transform(), fontsize=6.5, color="0.35",
                va="top", ha="left")
        ax.set_title(f"{g} ({len(keys)} set{'s' if len(keys) > 1 else ''}, {len(E)} frames)", fontsize=8)
        ax.set_xlabel("marker distance to the tracker (m)")
        ax.set_ylim(bottom=0)
        ax.spines["top"].set_visible(False)
    axs[0].set_ylabel("error at the US image (mm)")
    figp = R / "paper_final" / "tasks_report" / "fig_s_gt_distance_new.png"
    figp.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(figp, dpi=300)
    say("")
    say(f"Figure: `{figp.relative_to(REPO)}` (bands of 50 mm, as before; groups: Ref-F1, the forearm generic sets, the "
        "phantom exam-view sets).")
    return L


# ================================================================================================ t5
def system_coverage(folder, scan_poses):
    """Share (%) of a sweep's smoothed system poses covered by the self-mapped room-scan poses (30 mm, 10 deg), per
    sweep. Both in the network's map frame, raw camera poses (no correction, no alignment, no tracker pose). Each sweep
    is smoothed as one piece (no breaks at tracker dropouts)."""
    import scr_anchor as sa
    from fig_coverage_error import covered_share
    ds, a = dataset(folder)
    z = np.load(R / folder / "poses.npz")
    out = {}
    for sw in ds.runs:
        rows, T, inl = z[f"{sw}_rows"], z[f"{sw}_T"], z[f"{sw}_inl"]
        t = ds.runs[sw]["stamps"][rows]
        Ts = sa.smooth_poses(t, T, inl, 2.0)
        ok = np.isfinite(Ts[:, 0, 0])
        out[sw] = covered_share(Ts[ok], scan_poses) if ok.any() else np.nan
    return out


def t5():
    from fig_coverage_error import coverage as tracker_coverage
    L = []
    say = say_to(L)
    say("## Task 5. Coverage without the tracker")
    say("")
    say("Rule as before: a sweep pose is covered if a room-scan pose lies within 30 mm and 10 deg; per sweep, then the "
        "mean over the sweeps. **Tracker:** camera poses from the tracker (`fig_coverage_error.coverage`, as Table III). "
        "**System:** the self-mapped room-scan poses of the map (`poses_<scan>.json`) and the system's own sweep poses "
        "(gate 400, smoothed 2 s, each sweep as one piece), both in the map frame of the network, raw camera poses: no "
        "tracker pose, no alignment and no camera correction enter (distances and angles do not depend on the frame). "
        "Limit 80 %.")
    say("")
    say("| Set | Scan | coverage, tracker | coverage, system | tracker < 80 % | system < 80 % |")
    say("|---|---|---|---|---|---|")
    T_mc = np.load(Path("/data2/u0137815/rgbd-us/T_marker_cam.npy"))
    cache, res, miss = {}, {}, []
    for name, scan, fs in tqdm(SETS, desc="t5", file=sys.stdout):
        tr, sy = [], []
        for f in fs:
            m = rc.network_map(f)
            scan_runs = json.load(open(m / "map.json"))["args"]["scan_runs"]
            K = np.stack([np.asarray(fr["T_world_cam_pred"], float) for n in scan_runs
                          for fr in json.load(open(m / f"poses_{n}.json"))["frames"]])
            sy += list(system_coverage(f, K).values())
            per, _ = tracker_coverage(f, str(m.relative_to(R)), T_mc, cache)
            tr += list(per.values())
        ct, cs = float(np.nanmean(tr)), float(np.nanmean(sy))
        res[(name, scan)] = (ct, cs)
        say(f"| {name} | {scan} | {ct:.1f} % | {cs:.1f} % | {'yes' if ct < 80 else 'no'} | {'yes' if cs < 80 else 'no'} |")
        if ct < 80 <= cs:
            miss.append(f"{name} {scan} (tracker {ct:.1f} %, system {cs:.1f} %)")
    say("")
    say("**Tracker shows missing coverage, the system does not:** " + ("; ".join(miss) if miss else "none") + ".")
    json.dump({f"{k[0]}|{k[1]}": v for k, v in res.items()}, open(SEC / "coverage.json", "w"), indent=1)
    return L


# ================================================================================================ t6
ORB_TRACK = {"3XX": ("repro/track-v2map-3XX", "Ref-F1"), "4XXA": ("track-v2map-4XXA", "Ref-F2"),
             "4XXB": ("track-v2map-4XXB", "Rearr-F1"), "4XXC": ("track-v2map-4XXC", "Rearr-F2"),
             "4XXD": ("track-v2map-4XXD", "Rearr-F2"), "4XXE": ("track-v2map-4XXE", "Arm-F"),
             "5XXA-exam": ("track-v2map-5XXA-exam", "Ref-P"), "5XXB-exam": ("track-v2map-5XXB-exam", "Rearr-P1"),
             "5XXC-exam": ("track-v2map-5XXC-exam", "Rearr-P2"), "5XXD-exam": ("track-v2map-5XXD-exam", "Arm-P"),
             "5XXE-exam": ("track-v2map-5XXE-exam", "Empty-P"),
             "5XXB-exam-occ30": ("track-v2map-5XXB-exam-occ30", "Rearr-P1"), "5XXB-exam-occ60": ("track-v2map-5XXB-exam-occ60", "Rearr-P1"),
             "5XXC-exam-occ30": ("track-v2map-5XXC-exam-occ30", "Rearr-P2"), "5XXC-exam-occ60": ("track-v2map-5XXC-exam-occ60", "Rearr-P2")}
IMG_THR = [10, 15, 20, 30]
MAIN_THR, SWEEP_SHARE = 20, 10.0


def orb_runs():
    """(split, label, folder) of every ORB-SLAM3 localisation-only run: runs 1-3, occlusion runs, finished repeats."""
    out = []
    for sp in ("3XX", "4XXA", "4XXB", "4XXC", "4XXD", "4XXE", "5XXA-exam", "5XXB-exam", "5XXC-exam", "5XXD-exam", "5XXE-exam"):
        for m in ("loc", "loc-r2", "loc-r3"):
            out.append((sp, m, s2.orb_folder(f"slam-{sp}-{m}")))
    for sp in ("5XXB-exam", "5XXC-exam"):
        for oc in ("occ30", "occ60"):
            out.append((f"{sp}-{oc}", "loc", s2.orb_folder(f"slam-{sp}-{oc}-loc")))
            import re
            for d in sorted(R.glob(f"slam-{sp}-{oc}-loc-r*")):
                if not re.fullmatch(r".*-loc-(r\d+|rep\d+)", d.name):
                    continue
                if d.name in ("slam-5XXC-exam-occ60-loc-r4",):
                    continue                                   # already the paper run of this setting
                if "-rep" in d.name:
                    done = json.load(open(d / ".done")) if (d / ".done").exists() else {}
                    if done.get("status") != "COMPLETE":
                        continue
                if (d / "slam_eval.json").exists():
                    out.append((f"{sp}-{oc}", d.name.rsplit("loc-", 1)[1], d))
    return out


def smooth_segments(r, T, W=2.0, w=None):
    import scr_anchor as sa
    out = np.full_like(T, np.nan)
    for seg in r["segments"]:
        out[seg] = sa.smooth_poses(r["stamps"][seg], T[seg], np.ones(len(seg)) if w is None else w[seg], W)
    return out


def t6():
    import csv as _csv
    import scr_anchor as sa
    import scr_map as sm
    sys.path.insert(0, str(REPO / "tools"))
    import slam_baseline as sb
    L = []
    say = say_to(L)
    cov = json.load(open(SEC / "coverage.json")) if (SEC / "coverage.json").exists() else None
    if cov is None:
        raise SystemExit("run t5 first (coverage groups)")
    Pc = us_centre()
    rows, fits = [], []
    for sp, lab, f in tqdm(orb_runs(), desc="t6 ORB runs", file=sys.stdout):
        a = json.load(open(f / "slam_eval.json"))["args"]
        trk, setname = ORB_TRACK[sp]
        mdir = rc.network_map(trk)
        if sorted(json.load(open(mdir / "map.json"))["args"]["scan_runs"]) != sorted(a["scan_runs"]):
            raise SystemExit(f"{f}: ORB-SLAM3 room scans {a['scan_runs']} differ from the map {mdir}")
        ds, sweeps, T_mc = sb.load_runs(a["root"], a["scan_runs"], a["runs"], a["hand_eye"])
        traj = sb.read_tum(REPO / a["traj"])
        est = {n: np.full_like(ds.runs[n]["T_world_cam"], np.nan) for n in ds.runs}
        for t, name, row in _csv.reader(list(open(REPO / a["seq"] / "index.csv"))[1:]):
            if name in est and t in traj:
                est[name][int(row)] = traj[t]
        ours_scan = {}
        for n in a["scan_runs"]:
            for fr in json.load(open(mdir / f"poses_{n}.json"))["frames"]:
                ours_scan[(n, fr["row"])] = np.asarray(fr["T_world_cam_pred"], float)
        keys = [k for k in ours_scan if np.isfinite(est[k[0]][k[1]]).all()]
        To = np.stack([est[n][r] for n, r in keys])
        Tu = np.stack([ours_scan[k] @ XN for k in keys])
        B = rc.robust_A(To, Tu, X_ORB, sm.align(To @ X_ORB, Tu))
        resid = np.linalg.norm((B @ To @ X_ORB)[:, :3, 3] - Tu[:, :3, 3], axis=1)
        fits.append((sp, lab, float(np.median(resid)), len(keys)))
        orbsc = s2.orb_score(f, X_ORB, robust=True)
        ours_abs = rc.read_track(newr(trk))[0]["smoothed 2 s"]
        z = np.load(R / trk / "poses.npz")
        for sw in sweeps:
            r = ds.runs[sw]
            To_s = smooth_segments(r, np.einsum("ij,njk->nik", B, est[sw]) @ X_ORB)
            rws, Tr, inl = z[f"{sw}_rows"], z[f"{sw}_T"] @ XN, z[f"{sw}_inl"]
            Tu_s = np.full_like(Tr, np.nan)
            seg_of = {int(x): k for k, s_ in enumerate(r["segments"]) for x in s_}
            sid = np.array([seg_of[int(x)] for x in rws])
            t = r["stamps"][rws]
            for k in range(len(r["segments"])):
                ii = np.flatnonzero(sid == k)
                if len(ii) > 1:
                    Tu_s[ii] = sa.smooth_poses(t[ii], Tr[ii], inl[ii], 2.0)
            A1, A2 = Tu_s, To_s[rws]                         # both indexed by the frame row
            ok = np.isfinite(A1[:, 0, 0]) & np.isfinite(A2[:, 0, 0])
            d = np.linalg.norm((A1[ok] @ Pc)[:, :3] - (A2[ok] @ Pc)[:, :3], axis=1)
            oabs, osh, op10 = orbsc[sw]
            rows.append(dict(split=sp, set=setname, run=lab, folder=str(f.relative_to(REPO)), sweep=sw,
                             orb_abs=oabs, orb_share10=op10, ours_abs=ours_abs.get(sw, np.nan),
                             ours_median_inliers=float(np.median(inl)), n=int(ok.sum()),
                             **{f"flag{th}": float(100 * np.mean(d > th)) if len(d) else np.nan for th in IMG_THR}))
    # coverage group: the unoccluded set's exam-view (forearm 4XX: generic) coverage from the tracker
    def cov_of(r):
        scan = "generic" if r["split"].startswith("4XX") else "exam-view"
        return cov.get(f"{r['set']}|{scan}", [np.nan])[0]
    with open(SEC / "scr_check_orbslam3.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]) + ["coverage_tracker"])
        w.writeheader()
        for r in rows:
            w.writerow({**{k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()},
                        "coverage_tracker": f"{cov_of(r):.1f}"})
    say("## Task 6. SCR as a check for ORB-SLAM3")
    say("")
    say("One rigid transformation per ORB-SLAM3 run between its room-scan poses and the self-mapped poses of the same "
        "images (robust fit, `refit_correction.robust_A`; each system with its room-503 correction). Per sweep image: "
        "distance between the two smoothed poses at the US image centre. **Main rule (fixed in the task file): image "
        f"flagged if the distance is above {MAIN_THR} mm, sweep flagged if more than {SWEEP_SHARE:g} % of its images are "
        "flagged.** ORB-SLAM3 failure (tracker, scoring only): (a) absolute error above 10 mm, (b) more than 10 % of "
        "the images above 10 mm. Runs: localisation only, runs 1-3, the occlusion runs and the finished repeats. A "
        "disagreement does not show which system is wrong.")
    say("")
    say(f"Remaining difference of the frame fit (median camera position, mm): "
        f"{np.median([x[2] for x in fits]):.2f} (range {min(x[2] for x in fits):.2f}-{max(x[2] for x in fits):.2f}, "
        f"{len(fits)} runs).")
    for thr in [MAIN_THR] + [t for t in IMG_THR if t != MAIN_THR]:
        say("")
        say(f"### Image limit {thr} mm{' (main rule)' if thr == MAIN_THR else ''}")
        say("")
        say("| Coverage group | failure definition | failed sweeps (different) | failed and flagged | failed and missed "
            "| correct sweeps | false alarms |")
        say("|---|---|---|---|---|---|---|")
        for grp, sel in (("coverage >= 90 %", lambda c: c >= 90), ("coverage < 90 %", lambda c: c < 90)):
            G = [r for r in rows if sel(cov_of(r))]
            for dname, fail in (("(a) absolute > 10 mm", lambda r: r["orb_abs"] > 10),
                                ("(b) > 10 % of the images above 10 mm", lambda r: r["orb_share10"] > 10)):
                flag = lambda r: r[f"flag{thr}"] > SWEEP_SHARE                      # noqa: E731
                F = [r for r in G if fail(r)]
                C = [r for r in G if not fail(r)]
                dist = len({(r["split"].split("-occ")[0], r["sweep"]) for r in F})
                say(f"| {grp} | {dname} | {len(F)} ({dist}) | {sum(flag(r) for r in F)} | {sum(not flag(r) for r in F)} | "
                    f"{len(C)} | {sum(flag(r) for r in C)} |")
    say("")
    say("### Every failed ORB-SLAM3 sweep (either definition)")
    say("")
    say(f"| Set | split | run | sweep | ORB-SLAM3 absolute | images > 10 mm | proposed absolute | flagged images (> {MAIN_THR} mm) "
        "| proposed median inliers | coverage (tracker) |")
    say("|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        if r["orb_abs"] > 10 or r["orb_share10"] > 10:
            say(f"| {r['set']} | {r['split']} | {r['run']} | {r['sweep']} | {r['orb_abs']:.2f} | {r['orb_share10']:.0f} % | "
                f"{r['ours_abs']:.2f} | {r[f'flag{MAIN_THR}']:.0f} % | {r['ours_median_inliers']:.0f} | {cov_of(r):.0f} % |")
    say("")
    say(f"Per sweep and run: `{(SEC / 'scr_check_orbslam3.csv').relative_to(REPO)}`.")
    return L


# ================================================================================================ t7
DISTS = [50.0, 100.0, 150.0]
TOL_MM = 2.0


def t7():
    L = []
    say = say_to(L)
    say("## Task 7A. Length between two images along the sweep")
    say("")
    say(f"Per sweep, all pairs of images (with a US image) whose centres are 50, 100 and 150 mm apart according to the "
        f"tracker (± {TOL_MM:g} mm); length between the two image centres with the tracker poses and with the system "
        "(2 s exports, room-503 correction, robust alignment). Error = |system - tracker|, in mm and in % of the "
        "tracker length; median over the pairs of a sweep, then mean ± SD over the sweeps that have such pairs.")
    say("")
    say("| Set | Scan | 50 mm: error mm / % (sweeps) | 100 mm | 150 mm |")
    say("|---|---|---|---|---|")
    for name, scan, fs in tqdm(SETS, desc="t7", file=sys.stdout):
        per = {d: ([], []) for d in DISTS}
        for f in fs:
            for p in sorted((newr(f) / "poses").glob("fold0_*_scr-track.json")):
                doc = json.load(open(p))
                S = np.asarray(doc["S_us_px_to_mm"], float)
                c = S @ np.array([320.0, 240.0, 0.0, 1.0])
                fr = [x for x in doc["frames"] if x["us"] and np.all(np.isfinite(x["T_world_us_pred"]))
                      and np.all(np.isfinite(x["T_world_us_gt"]))]
                G = np.array([(np.asarray(x["T_world_us_gt"]) @ c)[:3] for x in fr])
                P = np.array([(np.asarray(x["T_world_us_pred"]) @ c)[:3] for x in fr])
                if len(G) < 2:
                    continue
                dg = np.linalg.norm(G[:, None] - G[None], axis=2)
                dp = np.linalg.norm(P[:, None] - P[None], axis=2)
                iu = np.triu_indices(len(G), 1)
                dg, dp = dg[iu], dp[iu]
                for d in DISTS:
                    m = np.abs(dg - d) <= TOL_MM
                    if m.any():
                        e = np.abs(dp[m] - dg[m])
                        per[d][0].append(float(np.median(e)))
                        per[d][1].append(float(np.median(100 * e / dg[m])))
        cells = []
        for d in DISTS:
            mm, pc = per[d]
            cells.append("–" if not mm else f"{np.mean(mm):.2f} ± {np.std(mm, ddof=1) if len(mm) > 1 else 0:.2f} / "
                                            f"{np.mean(pc):.1f} % ({len(mm)})")
        say(f"| {name} | {scan} | " + " | ".join(cells) + " |")
    say("")
    say("– = no sweep of the set reaches that length. Part B (two bone landmarks) needs the user's marks: not done.")
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tasks", nargs="+", choices=["t4", "t5", "t6", "t7", "all"])
    a = ap.parse_args()
    tasks = ["t4", "t5", "t6", "t7"] if "all" in a.tasks else a.tasks
    if "t6" in tasks and "t5" in tasks:
        tasks = [t for t in tasks if t != "t6"] + ["t6"]              # t6 uses t5's coverage
    SEC.mkdir(parents=True, exist_ok=True)
    for t in tasks:
        (SEC / f"{t}.md").write_text("\n".join({"t4": t4, "t5": t5, "t6": t6, "t7": t7}[t]()) + "\n")
    parts = [SEC / f"{t}.md" for t in ("t4", "t5", "t6", "t7") if (SEC / f"{t}.md").exists()]
    OUTMD.write_text("# Tasks 4-7A (tools/paper/tasks_report.py)\n\nStored results only; room-503 correction and robust "
                     "alignment.\n\n" + "\n".join(p.read_text() for p in parts))
    print(f"\nwritten: {OUTMD}")


if __name__ == "__main__":
    main()
