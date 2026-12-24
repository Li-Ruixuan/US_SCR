"""
recompute_numbers.md: paper numbers recomputed from stored results only. No mapping, training, tracking or ORB-SLAM3
run; nothing in runs/ or paper/ is changed. Values that are not stored are reported as "not stored".

Definitions as in the paper: 5 US-image points, median over the sweep, 2 s smoothing, mean and SD (ddof = 1) over
sweeps; a mean over sets is the mean of the set means, its SD the SD between the set means. Means with 4 decimals.

Sections (one per letter of recompute_numbers.md):
  A  forearm generic-scan means over 4 sets (without 4XXD) and 5 sets, against the expected values
  B  Li et al. (US only): what the ranges are taken over, values per set, ranges with and without 4XXD
  C  missing table cells: shapes of the baselines, full SLAM on F2-arm run-426, P-people (5XXD), F1-test first 20 / 40 s
  D  recording order of 3XX, P-empty generic inliers, one example image per 5XXD sweep (contact sheets)
  E  sweep length from the tracker poses, and its Spearman correlation with the shape error of the proposed system
  F  proposed against ORB-SLAM3 per mode and run, with and without 4XXD (bootstrap and Wilcoxon)
  G  scan order of all sets: room scans of the paper map and sweeps by recording time
  H  section A over 4 sets with 4XXC and 4XXD merged into one set of 10 sweeps

  python tools/paper/recompute_numbers.py
  -> runs/paper_final/recompute/report.md, sweeps.csv, armP_<sweep>.jpg
"""

import csv
import glob
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr, wilcoxon
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "tools" / "paper"), str(REPO), str(REPO / "tools")]
import two_decimals as td  # noqa: E402  (readers of the paper's numbers: track, mapv, system, anchors, odometry)
from us_analysis import sweep_metrics  # noqa: E402

R = REPO / "runs"
PF = R / "paper_final"
OUT = PF / "recompute"
DATA = Path("/data2/u0137815/rgbd-us/data")
SF = json.load(open(R / "shape-final.json"))["sweeps"]
F2 = ["4XXA", "4XXB", "4XXC", "4XXD", "4XXE"]
F4 = ["4XXA", "4XXB", "4XXC", "4XXE"]
NAME = {"3XX": "Ref-F1", "4XXA": "Ref-F2", "4XXB": "Rearr-F1", "4XXC": "Rearr-F2", "4XXD": "second volunteer",
        "4XXE": "Arm-F", "5XXA": "Ref-P", "5XXB": "Rearr-P1", "5XXC": "Rearr-P2", "5XXD": "Arm-P", "5XXE": "Empty-P"}
TRACK = {"3XX": "repro/track-v2map-3XX", **{s: f"track-v2map-{s}" for s in F2},
         **{s: f"track-v2map-{s}-exam" for s in ("5XXA", "5XXB", "5XXC", "5XXD", "5XXE")}}
SLAM_SPLIT = {"3XX": "3XX", **{s: s for s in F2}, **{s: f"{s}-exam" for s in ("5XXA", "5XXB", "5XXC", "5XXD", "5XXE")}}
MAPF = {"4XXA": "map-4XXA", "4XXB": "map-4XXB", "4XXC": "map-4XXC", "4XXD": "map-4XXC", "4XXE": "map-4XXC"}
SCR_EVAL = dict(zip(F2, td.V2_F2))
TOL = 0.0101


class Report:
    def __init__(self):
        self.lines, self.failed = [], []

    def h(self, s):
        self.lines += ["", s, ""]

    def p(self, s=""):
        self.lines.append(s)
        print(s, flush=True)

    def check(self, what, got, exp, tol=TOL):
        ok = abs(got - exp) <= tol
        if not ok:
            self.failed.append(f"{what}: got {got:.4f}, expected {exp:.2f}")
        return "" if ok else f" **CHECK** (expected {exp:.2f})"


def f4(x):
    return "not stored" if x is None or not np.isfinite(x) else f"{x:.4f}"


def msd(v):
    v = np.asarray([x for x in v if x is not None and np.isfinite(x)], float)
    return (float(v.mean()) if len(v) else np.nan), (float(v.std(ddof=1)) if len(v) > 1 else np.nan), len(v)


# ------------------------------------------------------------------------------------------------ per-sweep readers
def track_sweeps(folder):
    """{sweep: (absolute 2 s, shape from the exports)} of a scr_track run."""
    ps = json.load(open(R / folder / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
    sh = {}
    for p in sorted((R / folder / "poses").glob("fold0_*_scr-track.json")):
        doc = json.load(open(p))
        m = sweep_metrics(doc, [])
        sh[doc["run"]] = m["shape"] if m else np.nan
    return {s: (v["us_median"], sh.get(s, np.nan)) for s, v in ps.items()}


def slam_sweeps(folder, shape=True):
    j = json.load(open(R / folder / "slam_eval.json"))
    if float(j["args"]["smooth"]) != 2.0:
        raise SystemExit(f"{folder}: smoothing {j['args']['smooth']}")
    sh = {}
    if shape:
        for p in sorted((R / folder / "poses").glob("*.json")):
            doc = json.load(open(p))
            m = sweep_metrics(doc, [])
            sh[doc["run"]] = m["shape"] if m else np.nan
    return {s: (v["us_median"], sh.get(s, np.nan)) for s, v in j["sweeps"].items()}


def sf_key(split, kind):
    pre = {"classical": "anchored-pgo-classical", "odometry": "classical-vo", "oracle": "scr-track"}[kind]
    k = [k for k in SF if k.split("|")[0] == split and k.split("|")[1].startswith(pre)]
    return k[0] if len(k) == 1 else None


def sf_sweeps(split, kind):
    k = sf_key(split, kind)
    return None if k is None else {s: (v["absolute"], v["shape"]) for s, v in SF[k].items()}


def set_mean(per, i):
    return msd([v[i] for v in per.values()])[0]


# ------------------------------------------------------------------------------------------------ A
EXP_A = {  # value: (4 sets, 5 sets)
    "Proposed, absolute": (7.01, 7.92), "Proposed, shape": (2.59, 2.69),
    "Oracle map, absolute": (5.70, 6.48), "Oracle map, shape": (3.18, 3.17), "Map error": (3.63, 3.58),
    "Classical pipeline, absolute": (4.38, 4.76), "Hybrid, absolute": (5.81, 6.57),
    "Odometry only, absolute": (12.05, 12.19), "Anchor error, SCR": (5.39, 6.02), "Anchor error, classical": (4.90, 5.34),
    "ORB-SLAM3 localisation only, run 1": (9.30, 8.37), "ORB-SLAM3 loc. run 1 without 4XXE run-426": (4.50, 4.53)}


def section_a(rep):
    rep.h("## A. Forearm means, generic scan")
    rep.p("Mean of the set means (SD between the set means), mm. 4 sets = Ref-F2, Rearr-F1, Rearr-F2, Arm-F; "
          "5 sets = the same with the second volunteer (4XXD).")
    per = {}
    for s in F2:
        prop, orc = track_sweeps(TRACK[s]), sf_sweeps(s, "oracle")
        orb = slam_sweeps(f"paper_final/slam-{s}-loc", shape=False)
        per[s] = {
            "Proposed, absolute": set_mean(prop, 0), "Proposed, shape": set_mean(prop, 1),
            "Oracle map, absolute": td.track(f"track-{s}")[0], "Oracle map, shape": set_mean(orc, 1),
            "Map error": td.mapv(MAPF[s])[0], "Classical pipeline, absolute": td.system(f"sys-classical-r-{s}")[0],
            "Hybrid, absolute": td.system(f"sys-v2r-{s}")[0], "Odometry only, absolute": td.odometry(s)[0],
            "Anchor error, SCR": td.anchor(SCR_EVAL[s])[0],
            "Anchor error, classical": td.sys_anchors(f"sys-classical-r-{s}")[0],
            "ORB-SLAM3 localisation only, run 1": set_mean(orb, 0),
            "ORB-SLAM3 loc. run 1 without 4XXE run-426": set_mean({k: v for k, v in orb.items()
                                                                if not (s == "4XXE" and k == "run-426")}, 0)}
    src = {"Proposed, absolute": "runs/track-v2map-4XX?/scr_track.json ('smoothed 2 s')",
           "Proposed, shape": "sweep_metrics on runs/track-v2map-4XX?/poses",
           "Oracle map, absolute": "runs/track-4XX?/scr_track.json", "Oracle map, shape": "runs/shape-final.json '4XX?|scr-track'",
           "Map error": "runs/map-4XX{A,B,C,C,C}/map.json final pos_mm_median",
           "Classical pipeline, absolute": "runs/sys-classical-r-4XX? (pgo us_median)",
           "Hybrid, absolute": "runs/sys-v2r-4XX? (pgo us_median)",
           "Odometry only, absolute": "runs/shape-final.json '4XX?|classical-vo'",
           "Anchor error, SCR": "runs/v2-4XX?/eval_test_4XX?_kabsch (mean of sweep medians)",
           "Anchor error, classical": "runs/sys-classical-r-4XX? anchors (mean of sweep medians)",
           "ORB-SLAM3 localisation only, run 1": "runs/paper_final/slam-4XX?-loc/slam_eval.json",
           "ORB-SLAM3 loc. run 1 without 4XXE run-426": "the same, Arm-F without run-426"}
    rep.p("")
    rep.p("| Value | 4 sets, mean (SD) | 5 sets, mean (SD) | per set (A, B, C, D, E) | source |")
    rep.p("|---|---|---|---|---|")
    for k, (e4, e5) in EXP_A.items():
        m4, s4, _ = msd([per[s][k] for s in F4])
        m5, s5, _ = msd([per[s][k] for s in F2])
        rep.p(f"| {k} | {m4:.4f} ({s4:.4f}){rep.check(k + ', 4 sets', m4, e4)} | {m5:.4f} ({s5:.4f})"
              f"{rep.check(k + ', 5 sets', m5, e5)} | " + ", ".join(f"{per[s][k]:.2f}" for s in F2) + f" | {src[k]} |")
    rep.p("")
    rep.p("The classical and hybrid absolute errors are the pose-graph `us_median` of the system runs (as in the paper); "
          "the map error of 4XXD and 4XXE is Rearr-F2's map (their map).")
    return per


# ------------------------------------------------------------------------------------------------ B
def section_b(rep):
    rep.h("## B. US-only method of Li et al.")
    rows = []
    for d in sorted(glob.glob(str(R / "li-transfer/*/li_transfer.json"))):
        j = json.load(open(d))
        name = Path(d).parent.name
        sc = j["scans"]
        rows.append((name, j["args"]["root"].split("/")[-1], j["args"].get("weights"),
                     float(np.mean([x["e_acc"] for x in sc])), float(np.mean([x["zero_e_acc"] for x in sc])), len(sc)))
    rep.p("What the numbers are: Li et al.'s accumulated error `e_acc` (its paper metric: mean distance over every 4th "
          "pixel of the US image, all frames, relative to the first frame of a segment), mean over the segments of a "
          "set. It is **not** the absolute error of this paper (5 US-image points, aligned map, median over the sweep). "
          "Zero motion is the same metric for a probe that does not move. Source: "
          "`runs/li-transfer/<variant>-<set>/li_transfer.json` (`studies/li_baseline.py transfer eval`).")
    rep.p("")
    rep.p("| Variant | Set | Weights | Segments | e_acc, US network | e_acc, zero motion |")
    rep.p("|---|---|---|---|---|---|")
    for name, root, w, a, z, n in rows:
        rep.p(f"| {name} | {root} | `{w}` | {n} | {a:.4f} | {z:.4f} |")
    test = [r for r in rows if not r[1].startswith("train_2XX")]

    def rng(kind, sets, i):
        v = [r[i] for r in test if r[0].startswith(kind) and any(r[1].endswith(s) for s in sets)]
        return f"{min(v):.2f}–{max(v):.2f} (n = {len(v)})" if v else "–"
    rep.p("")
    rep.p("The test sets are only F1-test (`train_3XX`, i.e. Ref-F1), Ref-F2 (`test_4XXA`) and the second volunteer "
          "(`test_4XXD`); zero-shot only on Ref-F1. The 2XX rows are the training session (F1-val), not test sets. "
          "Each range is over these sets, one trained model per variant (fine-tuned and from scratch: trained on 2XX). "
          "So \"on all sweeps\" is not right: no other set was run.")
    rep.p("")
    rep.p("| Range over the test sets | with 4XXD (3XX, 4XXA, 4XXD) | without 4XXD (3XX, 4XXA) |")
    rep.p("|---|---|---|")
    for lab, kind, i in (("zero-shot", "zeroshot", 3), ("fine-tuned", "ft", 3), ("from scratch", "scratch", 3)):
        rep.p(f"| {lab} | {rng(kind, ['3XX', '4XXA', '4XXD'], i)} | {rng(kind, ['3XX', '4XXA'], i)} |")
    rep.p(f"| zero motion | {rng('ft', ['3XX', '4XXA', '4XXD'], 4)} | {rng('ft', ['3XX', '4XXA'], 4)} |")


# ------------------------------------------------------------------------------------------------ C
def section_c(rep):
    rep.h("## C. Missing cells")
    rep.p("### C1. Shape error (mean (SD) over sweeps per set; F2: mean of set means (SD between set means))")
    rep.p("")
    rep.p("| System | Ref-F1 | F2, 4 sets | F2, 5 sets | per F2 set (A, B, C, D, E) | source |")
    rep.p("|---|---|---|---|---|---|")
    systems = [("Odometry only", lambda s: sf_sweeps(s, "odometry"), "runs/shape-final.json '<set>|classical-vo'"),
               ("Classical pipeline", lambda s: sf_sweeps(s, "classical"),
                "runs/shape-final.json '<set>|anchored-pgo-classical-...' (exports of runs/sys-classical-r-<set>)"),
               ("ORB-SLAM3, localisation only (run 1)",
                lambda s: slam_sweeps(f"paper_final/slam-{SLAM_SPLIT[s]}-loc"), "runs/paper_final/slam-<set>-loc/poses")]
    for lab, fn, src in systems:
        f1 = fn("3XX")
        m1, s1, n1 = msd([v[1] for v in f1.values()])
        sets = {s: set_mean(fn(s), 1) for s in F2}
        m4, s4, _ = msd([sets[s] for s in F4])
        m5, s5, _ = msd([sets[s] for s in F2])
        rep.p(f"| {lab} | {m1:.4f} ({s1:.4f}), n = {n1} | {m4:.4f} ({s4:.4f}) | {m5:.4f} ({s5:.4f}) | "
              + ", ".join(f"{sets[s]:.2f}" for s in F2) + f" | {src} |")
    rep.p("| Hybrid | not stored | not stored | not stored | – | runs/sys-v2r-*: per-sweep errors only, no pose exports |")
    rep.p("")
    cl = [np.mean([v[0] for v in sf_sweeps(s, "classical").values()]) for s in F2]
    rep.p(f"Note: the classical exports count frames with a US image only; their absolute error (F2, 5 sets "
          f"{np.mean(cl):.4f}) differs slightly from the table's pose-graph value.")

    rep.p("")
    rep.p("### C2. Full SLAM on Arm-F sweep 2 (run-426)")
    on = json.load(open(PF / "slam-4XXE-online/slam_eval.json"))["sweeps"]["run-426"]["us_median"]
    fin = json.load(open(PF / "slam-4XXE/slam_eval.json"))["sweeps"]["run-426"]["us_median"]
    rel = json.load(open(PF / "slam-4XXE-reloc/slam_eval.json"))["sweeps"]["run-426"]["us_median"]
    rep.p(f"- online poses (`runs/paper_final/slam-4XXE-online`, `online.txt`): **{on:.4f}**")
    rep.p(f"- trajectory refined at shutdown (`runs/paper_final/slam-4XXE`, `CameraTrajectory.txt`): **{fin:.4f}**")
    rep.p(f"- each image relocalised (`runs/paper_final/slam-4XXE-reloc`): {rel:.4f}")
    rep.p(f"The paper's 2.76 is the **refined** trajectory, not the online poses. With online poses it is {on:.2f}.")
    rep.check("Arm-F run-426 full SLAM 2.76 = refined trajectory", fin, 2.76, 0.005)

    rep.p("")
    rep.p("### C3. Arm-P (5XXD)")
    o = slam_sweeps("paper_final/slam-5XXD-exam-online", shape=False)
    lo = slam_sweeps("paper_final/slam-5XXD-exam-loc")
    a = [v[0] for v in o.values()]
    m, s, n = msd(a)
    rep.p(f"- ORB-SLAM3 full SLAM, online poses: mean {m:.4f} (SD {s:.4f}), worst sweep {max(a):.4f}, n = {n} "
          "(`runs/paper_final/slam-5XXD-exam-online`)")
    m, s, n = msd([v[1] for v in lo.values()])
    rep.p(f"- ORB-SLAM3 localisation only, shape: {m:.4f} (SD {s:.4f}), n = {n} (`runs/paper_final/slam-5XXD-exam-loc/poses`)")

    rep.p("")
    rep.p("### C4. Arm-F sweep 2 (run-426), shape error")
    p = track_sweeps(TRACK["4XXE"])["run-426"]
    rep.p(f"- proposed system: absolute {p[0]:.4f}, shape **{p[1]:.4f}** (`runs/track-v2map-4XXE`)")
    for run in ("loc", "loc-r2", "loc-r3"):
        v = slam_sweeps(f"paper_final/slam-4XXE-{run}")["run-426"]
        doc = json.load(open(PF / f"slam-4XXE-{run}/poses/fold0_run-426_orbslam3.json"))
        Sm = np.asarray(doc["S_us_px_to_mm"], float)
        c = Sm @ np.array([320.0, 240.0, 0.0, 1.0])
        e = np.array([np.linalg.norm((np.asarray(f["T_world_us_pred"]) @ c - np.asarray(f["T_world_us_gt"]) @ c)[:3])
                      for f in doc["frames"] if np.all(np.isfinite(f["T_world_us_pred"]))
                      and np.all(np.isfinite(f["T_world_us_gt"]))])
        rep.p(f"- ORB-SLAM3 localisation only, {run}: absolute {v[0]:.4f}, shape **{v[1]:.4f}**; error of the image "
              f"centre: 90th percentile {np.percentile(e, 90):.1f} mm, {100 * np.mean(e > 10):.0f} % of the images above "
              f"10 mm (`runs/paper_final/slam-4XXE-{run}`)")
    rep.p("Run 2 has a low median (4.60) but fails on part of the sweep: its shape error is larger than its absolute "
          "error. The median hides the failed part.")

    rep.p("")
    rep.p("### C5. Ref-F1, oracle map from the first 20 s and 40 s of each scan")
    from fig_coverage_error import covered_share
    from check_coverage import camera_poses
    T_mc = np.load(Path("/data2/u0137815/rgbd-us/T_marker_cam.npy"))
    root = DATA / "train_3XX"
    sweeps = sorted(json.load(open(R / "track-v2-3XX-scan20/scr_track.json"))["per_sweep"]["smoothed 2 s"])
    S = {sw: camera_poses(root / sw, T_mc)[1] for sw in sweeps}
    rep.p("| Scan length | absolute, mean (SD) | shape | coverage of the sweep viewpoints (mean over sweeps; range) | source |")
    rep.p("|---|---|---|---|---|")
    for secs, folder in ((20, "track-v2-3XX-scan20"), (40, "track-v2-3XX-scan40"), (None, "track-3XX")):
        ps = json.load(open(R / folder / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
        m, s, n = msd([v["us_median"] for v in ps.values()])
        K = []
        for scan in ("room-301", "room-302"):
            t, T = camera_poses(root / scan, T_mc)
            K.append(T if secs is None else T[t <= t[0] + secs])
        K = np.concatenate(K)
        cov = [covered_share(S[sw], K) for sw in sweeps]
        if secs is None:
            shp = msd([v[1] for v in sf_sweeps("3XX", "oracle").values()])[0]
            shape_txt = f"{shp:.4f}"
        else:
            shape_txt = "not stored (raw poses only, no pose exports)"
        rep.p(f"| {'full scans' if secs is None else f'first {secs} s'} | {m:.4f} ({s:.4f}), n = {n} | {shape_txt} | "
              f"{np.mean(cov):.1f} % ({min(cov):.1f}–{max(cov):.1f}) | `runs/{folder}` |")
    rep.p("Coverage as Table I (a sweep pose is covered if a room-scan pose lies within 30 mm and 10°, both scans "
          "pooled), with the scans cut to their first 20 / 40 s of tracker poses.")


# ------------------------------------------------------------------------------------------------ D
def section_d(rep):
    rep.h("## D. Facts")
    rep.p("### D1. Recording order of Ref-F1 (3XX), 9 Oct 2026")
    rep.p("")
    rep.p("| Run | start | end | duration (s) |")
    rep.p("|---|---|---|---|")
    import datetime
    rows = []
    for d in sorted((DATA / "train_3XX").iterdir()):
        if not (d / "frames.csv").exists():
            continue
        t = [float(r["timestamp"]) for r in csv.DictReader(open(d / "frames.csv"))]
        rows.append((t[0], t[-1], d.name))
    for a, b, n in sorted(rows):
        rep.p(f"| {n} | {datetime.datetime.fromtimestamp(a):%H:%M:%S} | {datetime.datetime.fromtimestamp(b):%H:%M:%S} | {b - a:.0f} |")
    scans = json.load(open(R / "repro/map-3XX/map.json"))["args"]["scan_runs"]
    rep.p("")
    rep.p(f"room-301 was recorded after run-313 and run-314; room-302 after all sweeps. The paper's map "
          f"(`runs/repro/map-3XX/map.json`) uses {', '.join(scans)}. The strict protocol (supplement) uses room-301 "
          "only and tests run-315 to run-317.")

    rep.p("")
    rep.p("### D2. Empty-P with the generic scan: inlier gate before smoothing")
    z = np.load(R / "track-v2map-5XXE-generic/poses.npz")
    st = json.load(open(R / "track-v2map-5XXE-generic/scr_track.json"))
    gate = st["args"]["gate"]
    allin = []
    rep.p("")
    rep.p(f"| Sweep | images | pass the {gate}-inlier gate | median inliers |")
    rep.p("|---|---|---|---|")
    for k in sorted(x for x in z.files if x.endswith("_inl")):
        v = z[k]
        allin.append(v)
        rep.p(f"| {k[:-4]} | {len(v)} | {100 * np.mean(v >= gate):.1f} % | {np.median(v):.0f} |")
    a = np.concatenate(allin)
    rep.p(f"| **all** | {len(a)} | **{100 * np.mean(a >= gate):.1f} %** | **{np.median(a):.0f}** |")
    raw = np.mean([v["coverage_pct"] for v in st["per_sweep"]["raw"].values()])
    rep.p(f"Source: `runs/track-v2map-5XXE-generic/poses.npz` (inliers of every tracked image); the mean over sweeps of "
          f"scr_track.json 'raw' coverage is {raw:.1f} %.")

    rep.p("")
    rep.p("### D3. Arm-P (5XXD): example images")
    import cv2
    root = DATA / "test_5XXD"
    for sw in sorted(p.name for p in root.iterdir() if p.name.startswith("run-")):
        rows = list(csv.DictReader(open(root / sw / "frames.csv")))
        idx = np.linspace(0, len(rows) - 1, 12).astype(int)
        tiles = []
        for i in idx:
            im = cv2.imread(str(root / sw / rows[i]["rgb"]))
            im = cv2.resize(im, (320, 180))
            cv2.putText(im, f"row {i}, {float(rows[i]['timestamp']) - float(rows[0]['timestamp']):.0f} s", (6, 18),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(im)
        sheet = np.vstack([np.hstack(tiles[r * 4:(r + 1) * 4]) for r in range(3)])
        cv2.imwrite(str(OUT / f"armP_{sw}.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
        rep.p(f"- `runs/paper_final/recompute/armP_{sw}.jpg`: 12 RGB frames, evenly spaced over the sweep")
    rep.p("Visual check of the sheets (coding chat): in **all 4 sweeps** a person's arm (dark red sleeve) reaches into "
          "the view several times, mostly from the right edge, covering a small part of the image (roughly the right "
          "fifth or less) for a few seconds at a time; at the very start of run-526, run-527 and run-528 (probe placed, "
          "before the sweep) it covers about half of the image. No person is seen moving in the background: the set "
          "is an arm in view, as the new name Arm-P says.")


# ------------------------------------------------------------------------------------------------ E
def path_stats(doc, win):
    S = np.asarray(doc["S_us_px_to_mm"], float)
    c = S @ np.array([320.0, 240.0, 0.0, 1.0])
    fr = [f for f in doc["frames"] if np.all(np.isfinite(f["T_world_us_gt"]))]
    t = np.array([f["t"] for f in fr], float)
    seg = np.array([f["segment"] for f in fr])
    P = np.array([(np.asarray(f["T_world_us_gt"], float) @ c)[:3] for f in fr])
    L = 0.0
    for s in np.unique(seg):
        m = seg == s
        ts, ps = t[m], P[m]
        sm = np.array([ps[np.abs(ts - x) <= win / 2].mean(0) for x in ts])          # centred moving average
        L += float(np.linalg.norm(np.diff(sm, axis=0), axis=1).sum())
    return L, float(np.linalg.norm(P[-1] - P[0])), float(t[-1] - t[0]), len(fr)


def section_e(rep, rows):
    rep.h("## E. Sweep length (tracker poses)")
    rep.p("US-image centre (pixel 320, 240) placed with the tracker pose of every exported image (the proposed system's "
          "exports, every 2nd row); path length on the positions smoothed by a centred moving average (1 s main; 0.5 "
          "and 2 s for comparison), summed within tracker segments (no length across marker loss); straight distance "
          "between the first and the last centre; duration from the first to the last exported image.")
    per = {}
    for s, folder in tqdm(TRACK.items(), desc="E sweeps", file=sys.stdout):
        sh = track_sweeps(folder)
        for p in sorted((R / folder / "poses").glob("fold0_*_scr-track.json")):
            doc = json.load(open(p))
            L1, D, T, n = path_stats(doc, 1.0)
            L05, L2 = path_stats(doc, 0.5)[0], path_stats(doc, 2.0)[0]
            a, shp = sh.get(doc["run"], (np.nan, np.nan))
            per.setdefault(s, []).append(dict(sweep=doc["run"], L=L1, L05=L05, L2=L2, D=D, T=T, shape=shp, abs=a))
            rows.append(dict(set=NAME[s], folder=s, sweep=doc["run"], system="proposed", absolute=a, shape=shp,
                             length_mm=L1, straight_mm=D, duration_s=T))
    allv = [x for v in per.values() for x in v]

    def mmm(v):
        return f"{np.median(v):.1f} ({min(v):.1f}–{max(v):.1f})"
    rep.p("")
    rep.p("| Set | n | path length, mm (1 s) | 0.5 s | 2 s | straight, mm | duration, s | Spearman ρ (length, shape), p |")
    rep.p("|---|---|---|---|---|---|---|---|")
    for s, v in list(per.items()) + [("all", allv)]:
        L = [x["L"] for x in v]
        r = spearmanr(L, [x["shape"] for x in v]) if len(v) > 2 else None
        rep.p(f"| {NAME.get(s, 'all sweeps')} | {len(v)} | {mmm(L)} | {mmm([x['L05'] for x in v])} | "
              f"{mmm([x['L2'] for x in v])} | {mmm([x['D'] for x in v])} | {mmm([x['T'] for x in v])} | "
              + (f"{r.statistic:.2f}, {r.pvalue:.3f}" if r is not None else "–") + " |")
    rep.p("")
    rep.p("Values: median (minimum–maximum). Per set n is 4–8 sweeps, so the per-set ρ are weak evidence.")


# ------------------------------------------------------------------------------------------------ F
def section_f(rep):
    rep.h("## F. Proposed against ORB-SLAM3 (supplement)")
    modes = [("final", "full SLAM, refined at shutdown", ""), ("online", "full SLAM, online poses", "-online"),
             ("loc", "localisation only, run 1", "-loc"), ("loc-r2", "localisation only, run 2", "-loc-r2"),
             ("loc-r3", "localisation only, run 3", "-loc-r3"), ("reloc", "each image relocalised", "-reloc")]
    ours = {}
    for s in TRACK:
        for sw, (a, _) in track_sweeps(TRACK[s]).items():
            ours[(s, sw)] = a
    rep.p("Absolute error, 2 s smoothing (ORB-SLAM3 from `runs/paper_final/slam-<set><mode>`). Difference = ORB-SLAM3 "
          "minus proposed; bootstrap over sweeps (10 000 resamples, seed 0, fresh for each row); two-sided Wilcoxon. "
          "Sweeps without a pose in either system are left out (n).")
    rep.p("")
    rep.p("| Mode | Sweeps | n | ORB-SLAM3 lower | mean difference | 95 % CI | Wilcoxon p |")
    rep.p("|---|---|---|---|---|---|---|")
    exp = {("loc", False): 43, ("reloc", False): 45}
    for key, lab, suf in modes:
        orb = {}
        for s in TRACK:
            f = PF / f"slam-{SLAM_SPLIT[s]}{suf}" / "slam_eval.json"
            if not f.exists():
                continue
            for sw, v in json.load(open(f))["sweeps"].items():
                orb[(s, sw)] = v["us_median"]
        for with_d in (True, False):
            k = [x for x in ours if x in orb and np.isfinite(ours[x]) and np.isfinite(orb[x]) and (with_d or x[0] != "4XXD")]
            a, b = np.array([ours[x] for x in k]), np.array([orb[x] for x in k])
            d = b - a
            boot = np.random.default_rng(0).choice(d, (10000, len(d))).mean(1)
            lo, hi = np.percentile(boot, [2.5, 97.5])
            lower = int((b < a).sum())
            tot = len([x for x in ours if with_d or x[0] != "4XXD"])
            note = rep.check(f"F {key} without 4XXD: ORB-SLAM3 lower", lower, exp[(key, with_d)], 0) \
                if (key, with_d) in exp else ""
            rep.p(f"| {lab} | {'with' if with_d else 'without'} 4XXD ({tot}) | {len(k)} | {lower}{note} | {d.mean():.4f} | "
                  f"{lo:.4f} to {hi:.4f} | {wilcoxon(a, b).pvalue:.2g} |")



# ------------------------------------------------------------------------------------------------ G
def run_start(root, run):
    with open(Path(root) / run / "frames.csv") as fh:
        next(fh)
        return float(fh.readline().split(",")[0])


def section_g(rep):
    import datetime
    rep.h("## G. Scan order of all sets")
    rep.p("Room scans of the paper map and the sweeps of each set, sorted by the time of their first frame "
          "(`frames.csv`). The map's scans come from `runs/<map>/map.json` (args `root`, `scan_runs`), the sweeps from "
          "the proposed system's track (`scr_track.json`). 4XXD and 4XXE use Rearr-F2's map (4XXC), 5XXD uses "
          "Rearr-P2's map (5XXC).")
    plan = [("3XX", "repro/map-3XX", "repro/track-v2map-3XX", None)]
    plan += [(s, MAPF[s], f"track-v2map-{s}", None) for s in F2]
    for s in ("5XXA", "5XXB", "5XXC", "5XXD", "5XXE"):
        m = "5XXC" if s == "5XXD" else s
        for kind in ("exam", "generic"):
            plan.append((s, f"map-{m}-{kind}", f"track-v2map-{s}-{kind}", kind))
    rep.p("")
    rep.p("| Set | Scan | Map | Order (start time) | All scans before all sweeps? |")
    rep.p("|---|---|---|---|---|")
    for s, mp, tr, kind in plan:
        a = json.load(open(R / mp / "map.json"))["args"]
        st = json.load(open(R / tr / "scr_track.json"))
        sweeps = sorted(st["per_sweep"]["smoothed 2 s"])
        ev = [(run_start(a["root"], x), x, "scan") for x in a["scan_runs"]]
        ev += [(run_start(st["args"]["test_root"], x), x, "sweep") for x in sweeps]
        ev.sort()
        before = max(t for t, _, k in ev if k == "scan") < min(t for t, _, k in ev if k == "sweep")
        day = datetime.datetime.fromtimestamp(ev[0][0]).strftime("%d %b")
        order = ", ".join(f"{'**' + x + '**' if k == 'scan' else x} {datetime.datetime.fromtimestamp(t):%H:%M:%S}"
                          for t, x, k in ev)
        rep.p(f"| {NAME[s]} ({s}) | {kind or ('exam-view' if s == '3XX' else 'generic')} | `{mp}` | {day}: {order} | "
              f"{'yes' if before else '**no**'} |")
    rep.p("")
    rep.p("Room scans in bold. Times are local clock times of the recording PC.")


# ------------------------------------------------------------------------------------------------ H
def sweeps_a(s):
    """Per-sweep values of every system of section A for one set: {value name: {sweep: x}}."""
    prop = track_sweeps(TRACK[s])
    orc_abs = json.load(open(R / f"track-{s}/scr_track.json"))["per_sweep"]["smoothed 2 s"]
    orc = sf_sweeps(s, "oracle")
    cl = td.sys_file(f"sys-classical-r-{s}")["per_sweep"]
    hy = td.sys_file(f"sys-v2r-{s}")["per_sweep"]
    clx = sf_sweeps(s, "classical")
    odo = sf_sweeps(s, "odometry")
    d = json.load(open(R / SCR_EVAL[s] / "scr_eval.json"))
    scr = {}
    for f in d["frames"]:
        if f["solved"]:
            scr.setdefault(f["run"], []).append(f["err_mm"])
    cla = {}
    for x in td.sys_file(f"sys-classical-r-{s}")["anchors"]:
        cla.setdefault(x["run"], []).append(x["err_mm"])
    orb = slam_sweeps(f"paper_final/slam-{s}-loc")
    return {
        "Proposed": ({k: v[0] for k, v in prop.items()}, {k: v[1] for k, v in prop.items()}),
        "Oracle map": ({k: v["us_median"] for k, v in orc_abs.items()}, {k: v[1] for k, v in orc.items()}),
        "Classical pipeline": ({k: v["pgo"]["us_median"] for k, v in cl.items()}, {k: v[1] for k, v in clx.items()}),
        "Hybrid": ({k: v["pgo"]["us_median"] for k, v in hy.items()}, None),
        "Odometry only": ({k: v[0] for k, v in odo.items()}, {k: v[1] for k, v in odo.items()}),
        "Anchor error, SCR": ({k: float(np.median(v)) for k, v in scr.items()}, None),
        "Anchor error, classical": ({k: float(np.median(v)) for k, v in cla.items()}, None),
        "ORB-SLAM3 localisation only, run 1": ({k: v[0] for k, v in orb.items()}, {k: v[1] for k, v in orb.items()}),
        "ORB-SLAM3 loc. run 1 without 4XXE run-426": (
            {k: v[0] for k, v in orb.items() if not (s == "4XXE" and k == "run-426")},
            {k: v[1] for k, v in orb.items() if not (s == "4XXE" and k == "run-426")}),
    }


def section_h(rep, per_a):
    rep.h("## H. Second volunteer merged (4XXC + 4XXD = one set of 10 sweeps)")
    rep.p("Four sets: Ref-F2 (4XXA), Rearr-F1 (4XXB), Rearr-F2 + second volunteer (4XXC + 4XXD, 4 + 6 = 10 sweeps, the "
          "same map) and Arm-F (4XXE). Merged set: mean (SD) over its 10 sweeps. Over the 4 sets: mean of the set means "
          "(SD between the set means). The other sets' means are those of section A. Same sources as section A.")
    sw = {s: sweeps_a(s) for s in F2}
    rep.p("")
    rep.p("| System | Absolute: merged set, mean (SD), n | Absolute: 4 sets, mean (SD) | Shape: merged set, mean (SD), n "
          "| Shape: 4 sets, mean (SD) |")
    rep.p("|---|---|---|---|---|")
    for name in sw["4XXA"]:
        cells = []
        for i in (0, 1):
            if sw["4XXA"][name][i] is None:
                cells += ["not stored", "not stored"]
                continue
            merged = list(sw["4XXC"][name][i].values()) + list(sw["4XXD"][name][i].values())
            mm, ms, n = msd(merged)
            sets = [msd(list(sw[s][name][i].values()))[0] for s in ("4XXA", "4XXB")] + [mm] + \
                   [msd(list(sw["4XXE"][name][i].values()))[0]]
            m4, s4, _ = msd(sets)
            cells += [f"{mm:.4f} ({ms:.4f}), n = {n}", f"{m4:.4f} ({s4:.4f})"]
        rep.p(f"| {name} | " + " | ".join(cells) + " |")
    m = td.mapv("map-4XXC")[0]
    sets = [td.mapv(MAPF[s])[0] for s in ("4XXA", "4XXB")] + [m, td.mapv(MAPF["4XXE"])[0]]
    m4, s4, _ = msd(sets)
    rep.p(f"| Map error | merged set: one map, {m:.4f} | {m4:.4f} ({s4:.4f}) | – | – |")
    rep.p("")
    rep.p("Anchor errors: per sweep the median over its anchors, as in section A. The hybrid's shape is not stored. "
          "Check: with the sweeps kept per set, these readers give the section-A set means.")
    for name, key in (("Proposed", "Proposed, absolute"), ("Hybrid", "Hybrid, absolute"),
                      ("Anchor error, SCR", "Anchor error, SCR"), ("Odometry only", "Odometry only, absolute")):
        for s in F2:
            rep.check(f"H reader {name} {s} = section A", msd(list(sw[s][name][0].values()))[0], per_a[s][key], 1e-6)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rep, rows = Report(), []
    rep.p("# Paper numbers recomputed from stored results (tools/paper/recompute_numbers.py)")
    per_a = section_a(rep)
    section_b(rep)
    section_c(rep)
    section_d(rep)
    section_e(rep, rows)
    section_f(rep)
    section_g(rep)
    section_h(rep, per_a)
    with open(OUT / "sweeps.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["set", "folder", "sweep", "system", "absolute", "shape", "length_mm", "straight_mm",
                                "duration_s"])
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    head = ["# Paper numbers recomputed from stored results (tools/paper/recompute_numbers.py)", "",
            "Stored results only: no mapping, training, tracking or ORB-SLAM3 run.", "",
            "CHECK FAILED: " + ("none" if not rep.failed else str(len(rep.failed)))] + [f"- {x}" for x in rep.failed]
    (OUT / "report.md").write_text("\n".join(head + rep.lines[1:]) + "\n")
    print(f"\nwritten: {OUT / 'report.md'}, {OUT / 'sweeps.csv'}; CHECK FAILED: {len(rep.failed) or 'none'}")


if __name__ == "__main__":
    main()
