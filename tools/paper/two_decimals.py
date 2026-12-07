"""
Two decimals for every error in mm that the paper still prints with one (two_decimals_plan.md).

Every row reads an existing run; nothing is trained or tracked. For each row:
  id | where | quantity | printed now | new value (2 decimals, LaTeX) | unrounded | source | n | status

Status after --check (compares the new value with the printed one at the printed precision):
  ok        the printed value is the new value rounded
  DIFF      it is not: the printed number was wrong or comes from another protocol (see the note)
  external  no per-sweep source in this repository (rgbd-us, a published value): keep as printed
  no source the run behind the number was removed; keep as printed or drop
  ERROR     the reader failed (message in the note)

  python tools/paper/two_decimals.py --out runs/paper_final/numbers/two_decimals.md
  python tools/paper/two_decimals.py --check            # the same, plus the DIFF list on screen
"""

import argparse
import glob
import json
import re
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools")]
R = REPO / "runs"
OFF = "smoothed 2 s"
F2 = ["4XXA", "4XXB", "4XXC", "4XXD", "4XXE"]


# ------------------------------------------------------------------------------------------------ readers
def mapv(folder, key="pos_mm_median"):
    """Map error from map.json 'final' (the pose-graph stage, the row the map reports print)."""
    return json.load(open(R / folder / "map.json"))["final"][key], 1


def map_f2_mean():
    v = [mapv(f)[0] for f in ["map-4XXA", "map-4XXB", "map-4XXC", "map-4XXC", "map-4XXC"]]   # D, E use C's scans
    return float(np.mean(v)), 5


def per_run_medians(items):
    per = {}
    for run, e in items:
        per.setdefault(run, []).append(e)
    return [float(np.median(v)) for v in per.values()], sum(len(v) for v in per.values())


def anchor(eval_dir, runs=None, how="msm"):
    """Anchor error (scr_anchor.py eval), solved frames, optionally only some sweeps.
    how = 'msm': mean of per-sweep medians (summary 4.2 and the paper's anchor values);
          'median': median over all frames (summary 4.3, map-extension table)."""
    d = json.load(open(R / eval_dir / "scr_eval.json"))
    items = [(f["run"], f["err_mm"]) for f in d["frames"] if f["solved"] and (runs is None or f["run"] in runs)]
    if how == "median":
        return float(np.median([e for _, e in items])), len(items)
    m, n = per_run_medians(items)
    return float(np.mean(m)), n


def anchor_f2(evals):
    v = [anchor(e)[0] for e in evals]
    return float(np.mean(v)), len(v)


V2_F2 = ["v2-4XXA/eval_test_4XXA_kabsch", "v2-4XXB/eval_test_4XXB_kabsch", "v2-4XXC/eval_test_4XXC_kabsch",
         "v2-4XXC/eval_test_4XXD_kabsch", "v2-4XXC/eval_test_4XXE_kabsch"]
V1_F2 = ["v1-4XXA/eval_test_4XXA", "v1-4XXB/eval_test_4XXB", "v1-4XXC/eval_test_4XXC",
         "v1-4XXC/eval_test_4XXD", "v1-4XXC/eval_test_4XXE"]
SAME_SESSION = ["bigclean-2XX/eval_train_2XX_run-205+run-211_kabsch", "v2-3XX/eval_train_3XX_kabsch",
                "v2-4XXA/eval_test_4XXA_kabsch", "v2-4XXB/eval_test_4XXB_kabsch"]          # F1-val, F1-test, F2-new, F2-small
ALL_EVALS = ["v2-3XX/eval_train_3XX_kabsch", "v2-4XXA/eval_test_4XXA_kabsch", "v2-4XXA/eval_test_4XXB_kabsch",
             "v2-4XXA/eval_test_4XXC_kabsch", "v2-4XXB/eval_test_4XXB_kabsch", "v2-4XXC/eval_test_4XXC_kabsch",
             "v2-4XXC/eval_test_4XXD_kabsch", "v2-4XXC/eval_test_4XXE_kabsch",
             "bigclean-2XX/eval_train_2XX_run-205+run-211_kabsch", "bigclean-2XX/eval_train_3XX_kabsch"]
_COV = {}


def coverage(eval_dir):
    """(error, nearest distance, covered) per solved frame, as tools/coverage_error.py (unrounded)."""
    if eval_dir not in _COV:
        from coverage_error import frame_coverage
        _COV[eval_dir] = frame_coverage(R / eval_dir / "scr_eval.json")
    return _COV[eval_dir]


def cov_range(evals, covered):
    m = []
    for e in evals:
        a = coverage(e)
        sel = a[:, 2] > 0 if covered else a[:, 2] == 0
        m.append(float(np.median(a[sel, 0])))
    return [min(m), max(m)], len(evals)


def cov_pooled(covered):
    a = np.concatenate([coverage(e) for e in ALL_EVALS])
    sel = a[:, 2] > 0 if covered else a[:, 2] == 0
    return float(np.median(a[sel, 0])), int(sel.sum())


def sys_file(folder, contains=None, exclude=("scrframes",)):
    fs = sorted(glob.glob(str(R / folder / "anchor_eval_*.json")))
    fs = [f for f in fs if not any(x in Path(f).name for x in exclude) and (contains is None or contains in f)]
    if len(fs) != 1:
        raise RuntimeError(f"{folder}: {len(fs)} anchor_eval files match")
    return json.load(open(fs[0]))


def system(folder, mode="pgo", runs=None):
    """Hybrid / classical system (baselines/anchoring.py): mean over sweeps of the US-image median, pose graph."""
    ps = sys_file(folder)["per_sweep"]
    v = [s[mode]["us_median"] for r, s in ps.items() if runs is None or r in runs]
    return float(np.mean(v)), len(v)


def system_f2(prefix, sets=F2):
    v = [system(f"{prefix}-{s}")[0] for s in sets]
    return float(np.mean(v)), len(v)


def sys_anchors(folder, runs=None):
    """Classical anchors of a system run (one per second): mean of per-sweep medians of the camera error."""
    m, n = per_run_medians([(x["run"], x["err_mm"]) for x in sys_file(folder)["anchors"] if runs is None or x["run"] in runs])
    return float(np.mean(m)), n


def sys_anchors_f2(prefix):
    v = [sys_anchors(f"{prefix}-{s}")[0] for s in F2]
    return float(np.mean(v)), len(v)


_SF = {}


def odometry(split):
    """Classical odometry only (each segment from the true pose): mean absolute error, runs/shape-final.json."""
    if not _SF:
        _SF.update(json.load(open(R / "shape-final.json"))["sweeps"])
    k = [k for k in _SF if k.split("|")[0] == split and "classical-vo" in k and "anchored" not in k]
    v = [x["absolute"] for x in _SF[k[0]].values()]
    return float(np.mean(v)), len(v)


def odometry_f2():
    v = [odometry(s)[0] for s in F2]
    return float(np.mean(v)), len(v)


def track(folder, key=OFF, field="us_median"):
    ps = json.load(open(R / folder / "scr_track.json"))["per_sweep"][key]
    v = [s[field] for s in ps.values() if np.isfinite(s[field])]
    return float(np.mean(v)), len(v)


def track_sweep(folder, sweep, key=OFF):
    return json.load(open(R / folder / "scr_track.json"))["per_sweep"][key][sweep]["us_median"], 1


def track_ranges(folders):
    """Range of set means (abs) and of set shapes over the given folders; shape from the 2 s exports."""
    from us_analysis import sweep_metrics
    ab, sh = [], []
    for f in folders:
        ab.append(track(f)[0])
        m = []
        for p in sorted((R / f / "poses").glob("fold0_*_scr-track.json")):
            r = sweep_metrics(json.load(open(p)), [8, 30])
            if r is not None:
                m.append(r["shape"])
        sh.append(float(np.mean(m)))
    return ab, sh


def slam(folder, sweep=None):
    """ORB-SLAM3, re-scored at 2 s (runs/paper_final/slam-*/slam_eval.json)."""
    s = json.load(open(R / "paper_final" / folder / "slam_eval.json"))["sweeps"]
    if sweep:
        return s[sweep]["us_median"], 1
    v = [x["us_median"] for x in s.values()]
    return float(np.mean(v)), len(v)


def li_repro():
    d = json.load(open(R / "li-repro-M2" / "li_repro_eval.json"))
    v = [s["e_acc"] for s in d["scans"]]
    return float(np.mean(v)), len(v)


def tcorr_agreement():
    """Per-scan camera correction on F1-test (map.json checks.calib_per_scan of runs/repro/map-3XX):
    rows (scan, |t| mm, angle deg, held-out scene points mm, held-out camera position mm)."""
    c = json.load(open(R / "repro/map-3XX/map.json"))["checks"]["calib_per_scan"]
    (_, t1, a1, s1, _), (_, t2, a2, s2, _) = c
    return [abs(t1 - t2), abs(a1 - a2), s1, s2], 2


def ab(a, b):
    """Two readers -> [a, b]."""
    def f():
        (x, n1), (y, _) = a(), b()
        return [x, y], n1
    return f


# ------------------------------------------------------------------------------------------------ rows
# printed: the text as it stands now (several numbers separated by ';' / ' to ' / '--' are compared in order).
# fn: () -> (value or list of values, n). status None = compare; 'external' / 'no source' = not recomputed.
def Row(id, where, what, printed, fn=None, source="", status=None, note=""):
    return dict(id=id, where=where, what=what, printed=printed, fn=fn, source=source, status=status, note=note)


A3 = ["track-v2map-5XXA-exam", "track-v2map-5XXC-exam", "track-v2map-5XXD-exam", "repro/track-v2map-3XX"]
F1T = "train_3XX"

ROWS = [
    # A. map error ------------------------------------------------------------------------------------------
    Row("A1", "Table II, III, S2; l. 496", "Map err., P-ref exam-view", "2.7", lambda: mapv("map-5XXA-exam"), "runs/map-5XXA-exam/map.json"),
    Row("A2", "Table II, III", "Map err., P-rearr1 exam-view", "2.4", lambda: mapv("map-5XXB-exam"), "runs/map-5XXB-exam/map.json"),
    Row("A3", "Table II, III", "Map err., P-rearr2 exam-view (also P-people)", "2.2", lambda: mapv("map-5XXC-exam"), "runs/map-5XXC-exam/map.json"),
    Row("A4", "Table II, III; l. 498", "Map err., P-empty exam-view", "4.3", lambda: mapv("map-5XXE-exam"), "runs/map-5XXE-exam/map.json"),
    Row("A5", "Table II, S2; l. 463", "Map err., F1-test (camera centre)", "2.0", lambda: mapv("repro/map-3XX"), "runs/repro/map-3XX/map.json"),
    Row("A6", "Table III, S2", "Map err., P-ref generic", "6.5", lambda: mapv("map-5XXA-generic"), "runs/map-5XXA-generic/map.json"),
    Row("A7", "Table III; l. 496", "Map err., P-ref both scans", "3.4", lambda: mapv("map-5XXA-both"), "runs/map-5XXA-both/map.json"),
    Row("A8", "Table III", "Map err., P-rearr1 generic", "2.2", lambda: mapv("map-5XXB-generic"), "runs/map-5XXB-generic/map.json"),
    Row("A9", "Table III", "Map err., P-rearr2 generic (also P-people: same map, A10)", "5.2", lambda: mapv("map-5XXC-generic"), "runs/map-5XXC-generic/map.json"),
    Row("A11", "Table III; l. 498", "Map err., P-empty generic", "10.9", lambda: mapv("map-5XXE-generic"), "runs/map-5XXE-generic/map.json"),
    Row("A12", "l. 463", "F1-test map: scene points 1 m in front", "2.6", lambda: mapv("repro/map-3XX", "view_mm_median"), "runs/repro/map-3XX/map.json"),
    Row("A13", "l. 463", "F1-test map: relative motion over 1 s", "1.5", lambda: mapv("repro/map-3XX", "rel1s_mm_median"), "runs/repro/map-3XX/map.json"),
    Row("A14a", "Table IV, S2", "Map err., F2-new", "4.8", lambda: mapv("map-4XXA"), "runs/map-4XXA/map.json"),
    Row("A14b", "Table IV, S2", "Map err., F2-small", "3.0", lambda: mapv("map-4XXB"), "runs/map-4XXB/map.json"),
    Row("A14c", "Table IV, S2", "Map err., F2-large (also F2-subj2, F2-arm)", "3.4", lambda: mapv("map-4XXC"), "runs/map-4XXC/map.json"),
    Row("A14d", "Table IV, S2 (supp l. 125)", "Map err., F2 mean of 5 sets (D, E use C's map)", "3.6", map_f2_mean, "runs/map-4XX{A,B,C}/map.json"),
    Row("A16", "l. 518; supp l. 137", "Map err., P-ref scanned after the sweeps", "2.0", lambda: mapv("map-5XXA-after"), "runs/map-5XXA-after/map.json"),
    Row("A15", "l. 602", "Joint refinement (ACE0-style), F1-test map camera", "8.4 to 8.9", None, "summary.md Table E", "no source",
        "run removed (earlier code, 2 Nov.); keep one decimal or drop the sentence"),

    # A'. ranges built from two-decimal values -----------------------------------------------------------------
    Row("R1", "abstract l. 63; l. 446", "Furnished-room range, abs (P-ref, P-rearr2, P-people, F1-test)", "2.2--3.1",
        lambda: ([min(track_ranges(A3)[0]), max(track_ranges(A3)[0])], 4), "track-v2map-5XX{A,C,D}-exam, repro/track-v2map-3XX"),
    Row("R2", "abstract l. 63", "Furnished-room range, shape (same sets)", "1.7--1.9",
        lambda: ([min(track_ranges(A3)[1]), max(track_ranges(A3)[1])], 4), "same, poses/*_scr-track.json"),

    # B. anchors -------------------------------------------------------------------------------------------
    Row("B1", "l. 498; supp l. 131", "Anchors, same session, covered (F1-val, F1-test, F2-new, F2-small)", "1.8--4.5",
        lambda: cov_range(SAME_SESSION, True), "runs/{bigclean-2XX,v2-3XX,v2-4XXA,v2-4XXB}/eval_*_kabsch"),
    Row("B2", "l. 498; supp l. 131", "Anchors, same session, not covered", "2.7--6.0",
        lambda: cov_range(SAME_SESSION, False), "same"),
    Row("B3", "l. 498, 605; supp l. 131", "Anchors, pooled over 10 evaluations: covered; not covered", "2.8; 6.6",
        lambda: ([cov_pooled(True)[0], cov_pooled(False)[0]], cov_pooled(True)[1] + cov_pooled(False)[1]),
        "the 10 eval files of runs/paper_final/coverage_error.md"),
    Row("B4a", "l. 585; supp l. 161", "SCR anchors (v2, Kabsch): F1-test; F2 mean of 5 sets", "1.8; 6.0",
        ab(lambda: anchor("v2-3XX/eval_train_3XX_kabsch"), lambda: anchor_f2(V2_F2)), "runs/v2-3XX, v2-4XX{A,B,C}/eval_*_kabsch"),
    Row("B4b", "l. 585; supp l. 161", "Pose-regression anchors: F1-test; F2 mean", "15.3; 49.0", None,
        "rgbd-us (RPR anchor network)", "external", "no per-frame file in this repository; keep one decimal"),
    Row("B5", "l. 585; supp l. 161", "Classical anchors: F1-test; F2 mean of 5 sets", "2.6; 5.3",
        ab(lambda: sys_anchors("sys-classical-r-3XX"), lambda: sys_anchors_f2("sys-classical-r")),
        "runs/sys-classical-r-*/anchor_eval_*.json (anchors)",
        note="mean of sweep medians of the classical system's anchors (summary 4.2 values: 2.6; 5.3, 3.2, 5.9, 7.1, 5.2)"),
    Row("B6a", "l. 465, 620", "F1-val, 120 epochs: PnP; Kabsch", "5.1; 3.4",
        ab(lambda: anchor("s1-e120-2XX/eval_train_2XX_run-205+run-211"), lambda: anchor("s1-e120-2XX/eval_train_2XX_run-205+run-211_kabsch")),
        "runs/s1-e120-2XX/eval_*", note="design study, old code (D3: supplement)"),
    Row("B6b", "l. 465", "F2 (v1): PnP; Kabsch, mean of 5 sets", "11.1; 6.4",
        ab(lambda: anchor_f2(V1_F2), lambda: anchor_f2([e + "_kabsch" for e in V1_F2])), "runs/v1-4XX{A,B,C}/eval_*",
        note="design study, old code"),
    Row("B6c", "l. 465", "F1-val, first recipe (15 epochs), PnP", "15.8",
        lambda: anchor("s1-base-2XX/eval_train_2XX_run-205+run-211"), "runs/s1-base-2XX/eval_*", note="design study, old code"),
    Row("B7", "l. 467", "Tcorr per F1-test scan: difference of translation norms; of angles (deg); scene points scan 1; scan 2",
        "1.8; 0.05; 2.9; 2.9", tcorr_agreement, "runs/repro/map-3XX/map.json checks.calib_per_scan",
        note="computed: difference of the translation norms and of the angles; the printed 1.8 may be the norm of the translation difference (per-scan transforms not stored): confirm the definition"),
    Row("B8", "supp l. 131", "F2-new anchors, sweeps 405-408: room scans; + earlier sweeps (tracker labels)", "5.6; 2.0",
        ab(lambda: anchor("v1-4XXA/eval_test_4XXA_kabsch", {"run-405", "run-406", "run-407", "run-408"}, "median"),
           lambda: anchor("v1-4XXA-plus4/eval_test_4XXA_run-405+run-406+run-407+run-408_kabsch", how="median")),
        "runs/v1-4XXA, v1-4XXA-plus4",
        note="median over frames (summary 4.3). The 2.0 reproduces; no file found that gives the 5.6 (v1-4XXA on these sweeps: median 5.99, mean of sweep medians 5.29)"),
    Row("B9", "supp l. 131", "Classical anchors, same: room scans; + earlier sweeps", "5.9; 3.7",
        ab(lambda: sys_anchors("sys-classical-r-4XXA", {"run-405", "run-406", "run-407", "run-408"}),
           lambda: sys_anchors("sys-classical-4XXA-plus4")),
        "runs/sys-classical-r-4XXA, sys-classical-4XXA-plus4", note="source inferred"),
    Row("B10", "supp l. 131", "F2-subj2 anchors, sweeps 421, 423, 424: C's scans; + earlier sweeps", "8.6; 3.3",
        ab(lambda: anchor("v1-4XXC/eval_test_4XXD_kabsch", {"run-421", "run-423", "run-424"}, "median"),
           lambda: anchor("v1-4XXD-plus3/eval_test_4XXD_run-421+run-423+run-424_kabsch", how="median")),
        "runs/v1-4XXC, v1-4XXD-plus3", note="median over frames (summary 4.3)"),
    Row("B11", "supp l. 131", "F2-new, self-labelled added views: before; after", "5.3; 5.0",
        ab(lambda: anchor("v1-4XXA/eval_test_4XXA_kabsch", {"run-405", "run-406", "run-407", "run-408"}),
           lambda: anchor("v1-4XXA-plus2-est/eval_test_4XXA_run-405+run-406+run-407+run-408_kabsch")),
        "runs/v1-4XXA (room scans), v1-4XXA-plus2-est (+ 2 sweeps, own poses)",
        note="mean of sweep medians; same definition gives F2-subj2 8.96 -> 7.85 (summary 9.0 -> 7.9)"),

    # C. systems -------------------------------------------------------------------------------------------
    Row("C1", "Table V; S4", "Odometry only, F2 mean (5 sets)", "12.2", odometry_f2, "runs/shape-final.json (classical-vo)"),
    *[Row(f"C1{s[-1]}", "Table S4", f"Odometry only, {s}", p, (lambda s=s: odometry(s)), "runs/shape-final.json")
      for s, p in zip(F2, ["15.1", "11.3", "8.9", "12.7", "12.9"])],
    Row("C1v", "supp l. 161", "Odometry only, F1-val; strict protocol", "37.0; 9.8",
        ab(lambda: odometry("2XX"), lambda: odometry("3XX-strict")), "runs/shape-final.json"),
    Row("C1t", "Table S4", "Odometry only, F1-test", "9.4", lambda: odometry("3XX"), "runs/shape-final.json",
        note="Table V already prints 9.43"),
    Row("C2", "Table V; S4", "Pose regression (anchors + odometry): F1-test; F2 per set and mean",
        "8.5; 43.6; 30.0; 41.3; 57.8; 48.3; 44.2", None, "rgbd-us/note_RPR.md", "external",
        "medians from removed exports (note_RPR.md: 'the export was removed'); keep one decimal"),
    Row("C3", "Table V; S4; l. 585", "Hybrid (SCR anchors + odometry, pose graph), F1-test", "2.6",
        lambda: system("sys-v2r-3XX"), "runs/sys-v2r-3XX"),
    *[Row(f"C3{s[-1]}", "Table S4", f"Hybrid, {s}", p, (lambda s=s: system(f"sys-v2r-{s}")), f"runs/sys-v2r-{s}")
      for s, p in zip(F2, ["5.0", "5.7", "5.9", "9.6", "6.5"])],
    Row("C3m", "Table V; S4", "Hybrid, F2 mean", "6.54", lambda: system_f2("sys-v2r"), "runs/sys-v2r-4XX*",
        note="mean of the 5 set means (6.56 over the 26 sweeps); the printed 6.54 is not reproduced by the current files"),
    Row("C4", "l. 585, 587; supp l. 161, 163", "F1-val: hybrid; classical", "4.2; 4.2",
        ab(lambda: system("sys-v2r-2XX"), lambda: system("sys-classical-final-2XX")),
        "runs/sys-v2r-2XX (no scrframes), sys-classical-final-2XX",
        note="Table V has no F1-val column any more: decide whether the text keeps F1-val"),
    Row("C5", "l. 450, 587; supp l. 91, 163", "Classical system, strict protocol", "3.0",
        lambda: system("sys-classical-3XX-room301"), "runs/sys-classical-3XX-room301"),
    Row("C5t", "Table S4; supp l. 163", "Classical system, F1-test", "3.1", lambda: system("sys-classical-r-3XX"),
        "runs/sys-classical-r-3XX", note="Table V already prints 3.11"),
    *[Row(f"C5{s[-1]}", "Table S4, S5", f"Classical system, {s}", p, (lambda s=s: system(f"sys-classical-r-{s}")),
          f"runs/sys-classical-r-{s}") for s, p in zip(F2, ["4.2", "3.4", "4.9", "6.3", "5.0"])],
    *[Row(f"C7{s[-1]}", "Table S5", f"Classical system, pooled scans, {s}", p, (lambda s=s: system(f"sys-classical-pool-{s}")),
          f"runs/sys-classical-pool-{s}") for s, p in zip(F2[1:], ["5.5", "21.1", "18.9", "10.2"])],
    Row("C6a", "l. 589; supp l. 225", "Li et al. reproduced on its own data (mean accumulated error)", "21.4", li_repro,
        "runs/li-repro-M2/li_repro_eval.json"),
    Row("C6b", "l. 589; supp l. 225", "Li et al. published", "22.8", None, "Li et al. 2024", "external",
        "published value; no second decimal exists"),

    # D. scene changes, F2-arm, ORB-SLAM3 repeats --------------------------------------------------------------------
    Row("D1", "l. 518; Table S3", "P-rearr1's map on P-rearr2 (8 sweeps)", "40.7", lambda: track("track-v2map-5XXC-oldB"), "runs/track-v2map-5XXC-oldB"),
    Row("D1b", "l. 518; Table S3", "P-ref's map on P-rearr2 (2 of 8 sweeps posed)", "58.7", lambda: track("track-v2map-5XXC-oldA"), "runs/track-v2map-5XXC-oldA",
        note="rewrite as '2 of 8 sweeps posed' (paper_runs.md 5.9)"),
    Row("D2", "l. 518; Table S3", "P-rearr2's map on P-empty: mean; 90th percentile (mean of per-sweep p90)", "13.6; 46.4",
        ab(lambda: track("track-v2map-5XXE-oldC"), lambda: track("track-v2map-5XXE-oldC", field="us_p90")), "runs/track-v2map-5XXE-oldC"),
    Row("D3", "Fig. 6 caption (l. 523)", "Figure sweep run-517: own map; P-rearr1's map", "3.6; 34.9",
        ab(lambda: track_sweep("track-v2map-5XXC-exam", "run-517"), lambda: track_sweep("track-v2map-5XXC-oldB", "run-517")),
        "runs/track-v2map-5XXC-exam, -oldB", note="34.96 at 2 s (35.48 at 1 s): 34.9 was truncated"),
    Row("D4", "l. 531, 615; supp l. 241", "F2-arm sweep run-426, ORB-SLAM3 localisation only: run 1; run 2; run 3",
        "81.5; 4.65; 28.2",
        lambda: ([slam(f"slam-4XXE-{m}", "run-426")[0] for m in ("loc", "loc-r2", "loc-r3")], 3),
        "runs/paper_final/slam-4XXE-loc{,-r2,-r3}/slam_eval.json (2 s)",
        note="the printed values are the original 1 s runs (runs/slam-4XXE-loc*: 81.54, 4.65, 28.24); at 2 s as everywhere else: see new value"),
    Row("D5", "supp l. 241", "F2-arm set mean, ORB-SLAM3 localisation only: run 1; run 2; run 3", "24.0; 5.0; 10.9",
        lambda: ([slam(f"slam-4XXE-{m}")[0] for m in ("loc", "loc-r2", "loc-r3")], 4), "same",
        note="printed = 1 s originals (24.03, 5.00, 10.87)"),
    Row("D6", "supp l. 241", "F2-arm, ORB-SLAM3 each frame relocalised: set mean (the text calls it the sweep)", "5.03",
        lambda: slam("slam-4XXE-reloc"), "runs/paper_final/slam-4XXE-reloc/slam_eval.json",
        note="5.03 is the set mean; the arm sweep run-426 itself gave 4.36 at 2 s (4.32 at 1 s): fix the wording"),
    Row("D7", "l. 531, 610", "F2-arm sweep run-426, proposed system", "6.9",
        lambda: track_sweep("track-v2map-4XXE", "run-426"), "runs/track-v2map-4XXE",
        note="6.97 at 2 s (6.92-6.97 at every window): 6.9 was truncated, not rounded"),

    # E. other -------------------------------------------------------------------------------------------------
    Row("E1", "l. 322", "Camera calibration, error at the ChArUco board corners", "3.5", None, "calibration session (rgbd-us)",
        "external", "calibration result, not in runs/; keep, or add the second decimal from the calibration log"),
]


# ------------------------------------------------------------------------------------------------ output
def numbers(s):
    return [float(x) for x in re.findall(r"\d+\.\d+|\d+", s.replace("--", " ").replace(" to ", " "))]


def decimals(s):
    return [len(x.split(".")[1]) if "." in x else 0 for x in re.findall(r"\d+\.\d+|\d+", s.replace("--", " ").replace(" to ", " "))]


def latex(printed, vals):
    """The new string: each number of the printed text replaced by its value with two decimals."""
    it = iter(vals)
    return re.sub(r"\d+\.\d+|\d+", lambda m: f"{next(it):.2f}", printed)


def evaluate(row):
    out = dict(row, value=None, n=None, new="", status=row["status"] or "", note=row["note"])
    out.pop("fn")
    if row["fn"] is None:
        return out
    try:
        v, n = row["fn"]()
    except Exception as e:                                    # noqa: BLE001
        out.update(status="ERROR", note=f"{type(e).__name__}: {e}")
        return out
    v = [float(x) for x in (v if isinstance(v, (list, tuple)) else [v])]
    out.update(value=v, n=n)
    p, d = numbers(row["printed"]), decimals(row["printed"])
    if len(p) != len(v):
        out.update(status="ERROR", note=f"{len(p)} printed numbers, {len(v)} values")
        return out
    out["new"] = latex(row["printed"], v)
    ok = all(round(x, k) == round(y, k) for x, y, k in zip(v, p, d))
    out["status"] = "ok" if ok else "DIFF"
    return out


def report(res, out):
    head = ["# Two decimals for every error in the paper", "",
            "Written by `tools/paper/two_decimals.py`. 'printed now' = `main.tex` / `supp.tex` on 3 Dec. 2026. "
            "ok = the printed value is the new one rounded; DIFF = it is not (do not round back: tell the writing session); "
            "external / no source = keep as printed. Unrounded values in the `.json`.", ""]
    cnt = {}
    for r in res:
        cnt[r["status"]] = cnt.get(r["status"], 0) + 1
    head += ["Totals: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())), "",
             "| id | where | quantity | printed now | new value | unrounded | source | n | status | note |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        un = "; ".join(f"{x:.4f}" for x in r["value"]) if r["value"] else "–"
        st = f"**{r['status']}**" if r["status"] in ("DIFF", "ERROR") else r["status"]
        head.append(f"| {r['id']} | {r['where']} | {r['what']} | {r['printed']} | {r['new'] or '–'} | {un} | "
                    f"`{r['source']}` | {r['n'] if r['n'] is not None else '–'} | {st} | {r['note']} |")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(head) + "\n")
    Path(out).with_suffix(".json").write_text(json.dumps(res, indent=1))
    return cnt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="runs/paper_final/numbers/two_decimals.md")
    ap.add_argument("--check", action="store_true", help="also print every DIFF / ERROR row")
    args = ap.parse_args()
    try:
        from tqdm import tqdm
    except ImportError:
        def tqdm(x, **k):
            return x
    res = [evaluate(r) for r in tqdm(ROWS, desc="rows", unit="row")]
    cnt = report(res, REPO / args.out)
    print("Totals: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) + f"  ->  {args.out} (+ .json)")
    if args.check:
        for r in res:
            if r["status"] in ("DIFF", "ERROR"):
                print(f"  {r['status']:5s} {r['id']:5s} {r['what']}: printed {r['printed']} -> {r['new'] or r['note']}")


if __name__ == "__main__":
    main()
