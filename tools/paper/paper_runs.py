"""
Paper test list (paper_runs.md): every number of the paper's experiments E1-E6, in the paper's order, with the run
folder it comes from. Two commands:

  python tools/paper/paper_runs.py --check [--out runs/paper/check]
      No GPU, no training: reads the existing folders and recomputes each number at the paper's protocol
      (2 s window unless stated; mean of per-sweep medians, SD between sweeps with ddof = 1; shape after the best
      rigid fit of each sweep). Prints, per experiment, the paper value next to the recomputed one with a verdict:
        ok        equal at the paper's printed precision
        DIFF      differs: the text or the run must change (the rule: change the claim, not the run)
        MISSING   the source folder does not exist (a run listed in JOBS is needed)
        file      not recomputed here (baselines, ORB-SLAM3, map reports, analyses): kept as decided; path given
      plus the code version and date of the model behind every track. Writes <out>/check.md and check.json.

  python tools/paper/paper_runs.py --run <job> [--dry-run]
      Runs one job of JOBS in the foreground (train -> track -> shape per item, progress bars in the terminal,
      markers .done_<step>, a folder without its marker stops the run, nothing is overwritten), into runs/paper/.

Decisions behind the list (paper_runs.md): check first and rerun only failing blocks; baselines and ORB-SLAM3 are
kept as they are; F1-val design studies stay in the supplement; no seed test.
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools"), str(REPO / "tools/paper")]
from us_analysis import sweep_metrics        # noqa: E402
from compare_stats import paired             # noqa: E402

OFF, RT, CAUSAL = "smoothed 2 s", "real time 1 s, delay 0.25 s", "real time 0.25 s, delay 0 s"

# ------------------------------------------------------------------------------------------------ manifest
# T(id, label, folder, key=OFF, n=, abs=, sd=, shape=, worst=, jitter=, shape_from=(json, key), note=)
# paper values are strings, so the check uses the paper's printed precision.
def T(id, label, folder, key=OFF, shape_from=None, note="", **paper):
    return {"type": "track", "id": id, "label": label, "folder": folder, "key": key, "shape_from": shape_from,
            "note": note, "paper": paper}


def G(id, label, members, note="", **paper):          # mean +- SD over the set means of other entries
    return {"type": "group", "id": id, "label": label, "members": members, "note": note, "paper": paper}


def P(id, label, a, b, note="", **paper):              # paired comparison of two track entries (b - a)
    return {"type": "paired", "id": id, "label": label, "a": a, "b": b, "note": note, "paper": paper}


def F(id, label, path, value, note=""):                # kept as is, not recomputed
    return {"type": "file", "id": id, "label": label, "path": path, "value": value, "note": note}


SF = "runs/shape-final.json"
EXPERIMENTS = [
    ("E1 Accuracy with covering room scans (Table II, Results A)", [
        T("e1-pref", "P-ref, exam-view, self-made", "runs/track-v2map-5XXA-exam", n="8", abs="2.26", sd="0.38", shape="1.90"),
        T("e1-rearr1", "P-rearr1, exam-view, self-made", "runs/track-v2map-5XXB-exam", n="8", abs="4.41", sd="0.92", shape="2.81", worst="6.34"),
        T("e1-rearr2", "P-rearr2, exam-view, self-made", "runs/track-v2map-5XXC-exam", n="8", abs="3.09", sd="0.93", shape="1.76", worst="5.00"),
        T("e1-people", "P-people, P-rearr2's exam-view map", "runs/track-v2map-5XXD-exam", n="4", abs="2.19", sd="0.25", shape="1.70"),
        T("e1-empty", "P-empty, exam-view, self-made", "runs/track-v2map-5XXE-exam", n="4", abs="5.86", sd="1.06", shape="3.04"),
        G("e1-phantom", "Phantom, mean over the five sets", ["e1-pref", "e1-rearr1", "e1-rearr2", "e1-people", "e1-empty"],
          abs="3.56", sd="1.57"),
        T("e1-f1test", "F1-test, self-made (final code, runs/repro)", "runs/repro/track-v2map-3XX", n="5", abs="2.34", sd="0.47",
          shape="1.72", jitter="0.90", out8="0.37", out30="0.62"),
        T("e1-pref-or", "P-ref, exam-view, oracle map", "runs/track-v2-5XXA-exam", n="8", abs="1.81", shape="1.67"),
        T("e1-rearr1-or", "P-rearr1, exam-view, oracle map (NEW)", "runs/paper/track-v2-5XXB-exam", note="job oracle-phantom"),
        T("e1-rearr2-or", "P-rearr2, exam-view, oracle map (NEW)", "runs/paper/track-v2-5XXC-exam", note="job oracle-phantom"),
        T("e1-people-or", "P-people, P-rearr2's oracle map (NEW)", "runs/paper/track-v2-5XXD-exam", note="job oracle-phantom"),
        T("e1-empty-or", "P-empty, exam-view, oracle map (NEW)", "runs/paper/track-v2-5XXE-exam", note="job oracle-phantom"),
        T("e1-f1test-or", "F1-test, oracle map", "runs/track-3XX", shape_from=(SF, "3XX|scr-track"), n="5", abs="1.85",
          shape="1.57", jitter="0.93"),
        T("e1-strict", "F1-test strict protocol (room-301 only), self-made", "runs/track-v2map-3XX-room301", n="3",
          abs="2.94", sd="0.67", shape="2.18"),
        T("e1-strict-or", "F1-test strict protocol, oracle map", "runs/track-3XX-room301", shape_from=(SF, "3XX-strict|scr-track"),
          n="3", abs="2.98"),
        F("e1-strict-cl", "F1-test strict protocol, classical pipeline 3.0", "runs/sys-classical-3XX-room301", "3.0", "baseline, kept"),
        T("e1-rt", "F1-test real-time smoothing (1 s, delay 0.25 s)", "runs/repro/track-v2map-3XX", key=RT, abs="2.34", sd="0.47", shape="1.74"),
        T("e1-causal", "F1-test causal smoothing (0.25 s, no delay)", "runs/repro/track-v2map-3XX", key=CAUSAL, abs="2.42", sd="0.41", shape="1.89"),
        T("e1-1s", "F1-test, 1 s instead of 2 s window", "runs/repro/track-v2map-3XX", key="smoothed 1 s", abs="2.36"),
        F("e1-time", "Localising one frame 60-70 ms (GPU)", "tracking logs", "60-70 ms", "not recomputed"),
    ]),
    ("E2 Ablations (Table S1, Results B)", [
        F("e2-map", "Self-mapping F1-test: 3356 frames, 92 % / 100 %, map error 2.0 / 2.6 mm, 0.19 deg, 1.5 mm",
          "runs/repro/map-3XX/map_report.md", "see report"),
        T("e2-noloops", "Without loop closures", "runs/repro/track-v2map-3XX-noloops", n="5", abs="5.76", sd="1.42", shape="3.18"),
        T("e2-nocalib", "Without camera correction Tcorr", "runs/repro/track-v2map-3XX-nocalib", n="5", abs="11.49", sd="0.79", shape="4.08"),
        T("e2-e20", "20 epochs", "runs/track-abl-3XX-e20", n="5", abs="2.52", sd="0.59", shape="1.83"),
        T("e2-e40", "40 epochs", "runs/track-abl-3XX-e40", n="5", abs="2.45", sd="0.57", shape="1.81"),
        T("e2-e80", "80 epochs", "runs/track-abl-3XX-e80", n="5", abs="2.36", sd="0.59", shape="1.72"),
        T("e2-aug", "Geometric augmentation", "runs/track-abl-3XX-aug", n="5", abs="3.25", sd="0.55", shape="2.10"),
        T("e2-fullres", "Full-resolution input", "runs/track-abl-3XX-fullres", n="5", abs="2.53", sd="0.51", shape="1.72"),
        T("e2-raw", "No smoothing (shape on tracked frames)", "runs/repro/track-v2map-3XX", key="raw", abs="2.50", sd="0.43", shape="1.91"),
        T("e2-smooth-or", "Oracle map, no smoothing (paper: 2.03, jitter 1.67)", "runs/track-3XX", key="raw", abs="2.03", jitter="1.67",
          note="Results B sentence uses the oracle map, Table S1 the self-made map: one of them"),
        T("e2-tc-large", "Tcorr from F1-test, on F2-large", "runs/track-v2map-4XXC", n="4", abs="9.40", sd="1.62", shape="2.05"),
        T("e2-tc-large-re", "Tcorr refitted on F2-large, on F2-large", "runs/track-v2map-4XXC-owncalib", n="4", abs="7.84", sd="1.23", shape="2.17"),
        T("e2-tc-subj", "Tcorr from F1-test, on F2-subj2", "runs/track-v2map-4XXD", n="6", abs="11.54", sd="2.30", shape="3.10"),
        T("e2-tc-subj-re", "Tcorr refitted on F2-large, on F2-subj2", "runs/track-v2map-4XXD-owncalib", n="6", abs="9.58", sd="2.12", shape="3.13"),
        F("e2-tc-scan", "Tcorr per F1-test scan: 1.8 mm, 0.05 deg, scene points 2.9 mm; F2 rotation ~0.5 deg",
          "runs/map-3XX-room301, runs/map-4XXC-owncalib (map_report.md)", "see reports", "source to confirm"),
        F("e2-fval", "F1-val design studies: Kabsch vs PnP 5.1 -> 3.4, 11.1 -> 6.4; 15 vs 120 epochs 15.8 -> 5.1; odometry 6.48 -> 6.54",
          "summary.md section 4, runs/bigclean-2XX, runs/s1-*", "kept in the supplement", "D3: supplement only"),
    ]),
    ("E3 Coverage (Table III, Fig. 5, Table S2, Results C)", [
        T("e3-pref-gen", "P-ref, generic scan, self-made", "runs/track-v2map-5XXA-generic", n="8", abs="13.57", shape="3.79"),
        T("e3-pref-gen-or", "P-ref, generic scan, oracle map", "runs/track-v2-5XXA-generic", n="8", abs="10.93", shape="3.93"),
        T("e3-pref-both", "P-ref, both scans in one map", "runs/track-v2map-5XXA-both", n="8", abs="3.11", shape="1.81"),
        P("e3-pref-paired", "P-ref exam-view vs generic (Wilcoxon)", "e1-pref", "e3-pref-gen", p="0.0078", lower="8"),
        T("e3-rearr1-gen", "P-rearr1, generic", "runs/track-v2map-5XXB-generic", n="8", abs="3.35", shape="2.46"),
        T("e3-rearr2-gen", "P-rearr2, generic", "runs/track-v2map-5XXC-generic", n="8", abs="6.32", shape="1.76"),
        T("e3-people-gen", "P-people, generic", "runs/track-v2map-5XXD-generic", n="4", abs="5.09", shape="1.28"),
        T("e3-empty-gen", "P-empty, generic", "runs/track-v2map-5XXE-generic", n="4", abs="13.08", shape="2.83"),
        F("e3-cov", "Coverage % and map errors of Table III / Table I", "rgbd-us/tools/check_coverage.py; runs/map-5XX*/map_report.md", "see files"),
        F("e3-anchor", "Anchor error near / far: 1.8-4.5 / 2.7-6.0, pooled 2.8 / 6.6 (Kabsch)", "runs/paper_final/coverage_error.md", "see file"),
        T("e3-scan20", "F1-test, first 20 s of each scan, oracle map", "runs/track-v2-3XX-scan20", n="5", abs="3.00"),
        T("e3-scan40", "F1-test, first 40 s of each scan, oracle map", "runs/track-v2-3XX-scan40", n="5", abs="2.03"),
        T("e3-scan60", "F1-test, 'first 60 s' = the full scans (~56 s each), oracle map", "runs/track-3XX", n="5", abs="1.85",
          note="not a separate run: the text should say 'full scans (about 60 s)'"),
        T("e3-f2new", "F2-new, self-made", "runs/track-v2map-4XXA", n="8", abs="5.04", shape="2.94"),
        T("e3-f2small", "F2-small, self-made", "runs/track-v2map-4XXB", n="4", abs="6.55", shape="2.40"),
        T("e3-f2large", "F2-large, self-made", "runs/track-v2map-4XXC", n="4", abs="9.40", shape="2.05"),
        T("e3-f2subj", "F2-subj2, F2-large's map", "runs/track-v2map-4XXD", n="6", abs="11.54", shape="3.10"),
        T("e3-f2arm", "F2-arm, F2-large's map", "runs/track-v2map-4XXE", n="4", abs="7.07", shape="2.98"),
        G("e3-f2", "F2, mean over the five sets, self-made", ["e3-f2new", "e3-f2small", "e3-f2large", "e3-f2subj", "e3-f2arm"],
          abs="7.92", sd="2.56", shape="2.69", jitter="1.09"),
        T("e3-f2new-or", "F2-new, oracle map", "runs/track-4XXA", shape_from=(SF, "4XXA|scr-track"), n="8", abs="5.14", shape="2.92"),
        T("e3-f2small-or", "F2-small, oracle map", "runs/track-4XXB", shape_from=(SF, "4XXB|scr-track"), n="4", abs="5.77", shape="2.66"),
        T("e3-f2large-or", "F2-large, oracle map", "runs/track-4XXC", shape_from=(SF, "4XXC|scr-track"), n="4", abs="5.63", shape="2.96"),
        T("e3-f2subj-or", "F2-subj2, oracle map", "runs/track-4XXD", shape_from=(SF, "4XXD|scr-track"), n="6", abs="9.63", shape="3.16"),
        T("e3-f2arm-or", "F2-arm, oracle map", "runs/track-4XXE", shape_from=(SF, "4XXE|scr-track"), n="4", abs="6.25", shape="4.16"),
        G("e3-f2-or", "F2, mean over the five sets, oracle map",
          ["e3-f2new-or", "e3-f2small-or", "e3-f2large-or", "e3-f2subj-or", "e3-f2arm-or"], abs="6.48", shape="3.17"),
    ]),
    ("E4 Scene changes (Table S3, Fig. 6, Results D)", [
        T("e4-after", "P-ref, room scan after the sweeps", "runs/track-v2map-5XXA-after", n="8", abs="2.48", shape="1.96"),
        T("e4-a-on-b", "P-ref's map on P-rearr1", "runs/track-v2map-5XXB-oldA", n="8", abs="4.23", shape="3.00"),
        T("e4-a-on-c", "P-ref's map on P-rearr2 (21 % posed)", "runs/track-v2map-5XXC-oldA", n="8", abs="58.7"),
        T("e4-b-on-c", "P-rearr1's map on P-rearr2 (96 % posed)", "runs/track-v2map-5XXC-oldB", n="8", abs="40.7"),
        T("e4-c-on-e", "P-rearr2's map on P-empty (p90 46.4)", "runs/track-v2map-5XXE-oldC", n="4", abs="13.6"),
        F("e4-inliers", "Median inliers: current 1371-2213, P-ref's map on P-rearr1 1126, failing 23-450; Fig. 6 2321 / 122",
          "column 'inliers' of this check (median over the tracked sweep frames of a set)", "compare by eye"),
    ]),
    ("E5 Occlusion (Table IV, Results E)", [
        T("e5-r1-30", "P-rearr1, 30 % occluder", "runs/track-v2map-5XXB-exam-occ30", n="8", abs="5.15", worst="7.46", shape="3.38"),
        T("e5-r1-60", "P-rearr1, 60 % occluder", "runs/track-v2map-5XXB-exam-occ60", n="8", abs="5.25", worst="8.38", shape="3.88"),
        T("e5-r2-30", "P-rearr2, 30 % occluder", "runs/track-v2map-5XXC-exam-occ30", n="8", abs="3.53", worst="6.03", shape="2.27"),
        T("e5-r2-60", "P-rearr2, 60 % occluder", "runs/track-v2map-5XXC-exam-occ60", n="8", abs="3.86", worst="6.58", shape="2.80"),
        F("e5-orb", "ORB-SLAM3 under occlusion (single runs)", "runs/paper_final/slam-5XX*-occ*, numbers/missing_numbers_report.md M11", "frozen (D5)"),
        F("e5-arm", "F2-arm sweep with the arm: proposed 6.9, ORB-SLAM3 81.5 / 28.2", "per-sweep list of e3-f2arm; paper_final/slam-4XXE-loc*", "see per sweep"),
    ]),
    ("E6 Comparison with other trackers (Table V, Tables S4-S6, Results F)", [
        F("e6-baselines", "Odometry 9.43 / 12.2, pose regression 8.5 / 44.2, classical 3.11 / 4.76, hybrid 2.6 / 6.54",
          "runs/sys-classical-r-*, sys-learned-*, sys-v2r-*, shape-final.json", "kept (D2)"),
        F("e6-classical-self", "Classical on the self-made map 3.65 / 2.66 (F1-test), 5.78 (F2); proposed same frames 2.35 / 1.73",
          "runs/shape-classical-ourmap.json, runs/sys-classical-trackerfree-*", "kept (D2)"),
        F("e6-us", "US-only (Li et al.), speckle, US networks", "runs/li-*, runs/us-*", "kept (D2)"),
        F("e6-pooled", "Pooled room scans (Table S5)", "runs/track-v2pool-4XX*, runs/sys-classical-pool-4XX*", "kept (D2)"),
        F("e6-orb", "ORB-SLAM3: 1.85 / 8.37 / 2.35; paired 51 / 63, 1.95 [1.28, 2.61]", "runs/paper_final/numbers/missing_numbers_report.md",
          "frozen (D5)"),
    ]),
]

# ------------------------------------------------------------------------------------------------ check
def per_sweep(folder, key):
    d = json.load(open(REPO / folder / "scr_track.json"))
    return d["per_sweep"][key], d["args"], d["per_sweep"].get("raw", {})


def shapes(folder, key, shape_from):
    """{sweep: shape} from the exports of the folder, or from a shape json; None if neither."""
    ex = sorted((REPO / folder / "poses").glob("*.json"))
    if ex and key == OFF:
        m = {json.load(open(p))["run"]: sweep_metrics(json.load(open(p)), [8, 30]) for p in ex}
        return {s: x for s, x in m.items() if x is not None}          # None: no frame with a pose in that sweep
    if ex and key != OFF:
        from table_stats import shape_resmoothed, SMOOTH
        W, lag = SMOOTH.get(key, (None, None)) if key in SMOOTH else (float(key.split()[1]), None)
        return {json.load(open(p))["run"]: {"shape": shape_resmoothed(folder, p, W, lag)} for p in ex}
    if shape_from and key == OFF and (REPO / shape_from[0]).exists():      # shape files hold the 2 s exports only
        return json.load(open(REPO / shape_from[0]))["sweeps"].get(shape_from[1])
    return None


def model_info(args):
    ck = Path(args.get("ckpt", ""))
    cfg = REPO / ck.parent / "config.json"
    if not cfg.exists():
        return "?", "?"
    c = json.load(open(cfg))
    code = c.get("git") or c.get("code") or "?"
    return (code if isinstance(code, str) else ",".join(f"{k}:{v}" for k, v in code.items())), \
        time.strftime("%Y-%m-%d", time.localtime(cfg.stat().st_mtime))


def inliers(folder):
    z = REPO / folder / "poses.npz"
    if not z.exists():
        return None
    z = np.load(z)
    return float(np.median(np.concatenate([z[k] for k in z.files if k.endswith("_inl")])))


def verdict(paper, mine):
    if mine is None or (isinstance(mine, float) and np.isnan(mine)):
        return "?"
    dec = len(paper.split(".")[1]) if "." in paper else 0
    return "ok" if abs(round(mine, dec) - float(paper)) < 0.5 * 10 ** -dec + 1e-9 else "DIFF"


def check_track(e):
    f = e["folder"]
    if not (REPO / f / "scr_track.json").exists():
        return {"status": "MISSING", "values": {}}
    ps, args, raw = per_sweep(f, e["key"])
    a = {s: v["us_median"] for s, v in ps.items() if np.isfinite(v["us_median"])}   # sweeps with no pose at all: left out
    v = {"n": len(a), "n_unposed": len(ps) - len(a), "abs": float(np.mean(list(a.values()))),
         "sd": float(np.std(list(a.values()), ddof=1)) if len(a) > 1 else float("nan"),
         "worst": float(max(a.values())), "p90": float(np.mean([x["us_p90"] for x in ps.values()])),
         "jitter": float(np.nanmean([x["step_8rows"] for x in ps.values()])),
         "posed_raw": float(np.mean([x["coverage_pct"] for x in raw.values()])) if raw else float("nan")}
    sh = shapes(f, e["key"], e["shape_from"])
    if sh:
        v["shape"] = float(np.mean([x["shape"] for x in sh.values()]))
        if all("out_8" in x for x in sh.values()):
            v["out8"] = float(np.mean([x["out_8"] for x in sh.values()]))
            v["out30"] = float(np.mean([x["out_30"] for x in sh.values()]))
    v["inliers"] = inliers(f)
    v["code"], v["date"] = model_info(args)
    v["per_sweep"] = {s: round(x, 2) for s, x in a.items()}
    v["per_sweep_shape"] = {s: round(x["shape"], 2) for s, x in sh.items()} if sh else {}
    res = {k: verdict(p, v.get(k)) for k, p in e["paper"].items()}
    status = "DIFF" if "DIFF" in res.values() else "check" if "?" in res.values() else "ok" if res else "new"
    return {"status": status, "values": v, "verdicts": res}


def check_all():
    out, by_id = [], {}
    for title, entries in EXPERIMENTS:
        rows = []
        for e in entries:
            if e["type"] == "track":
                r = check_track(e)
            elif e["type"] == "group":
                m = [by_id[i] for i in e["members"]]
                if any(x["status"] == "MISSING" for x in m):
                    r = {"status": "MISSING", "values": {}}
                else:
                    v = {"n": len(m)}
                    for k in ("abs", "shape", "jitter"):
                        xs = [x["values"].get(k) for x in m]
                        if all(x is not None for x in xs):
                            v[k] = float(np.mean(xs))
                    v["sd"] = float(np.std([x["values"]["abs"] for x in m], ddof=1))
                    res = {k: verdict(p, v.get(k)) for k, p in e["paper"].items()}
                    r = {"status": "DIFF" if "DIFF" in res.values() else "ok", "values": v, "verdicts": res}
            elif e["type"] == "paired":
                A, B = by_id[e["a"]], by_id[e["b"]]
                if "MISSING" in (A["status"], B["status"]):
                    r = {"status": "MISSING", "values": {}}
                else:
                    p = paired(A["values"]["per_sweep"], B["values"]["per_sweep"], np.random.default_rng(0))
                    v = {"n": p["n"], "diff": p["diff"], "lo": p["lo"], "hi": p["hi"], "p": p["p"], "lower": float(p["wins_a"])}
                    res = {k: verdict(q, v.get(k)) for k, q in e["paper"].items()}
                    r = {"status": "DIFF" if "DIFF" in res.values() else "ok", "values": v, "verdicts": res}
            else:
                r = {"status": "file", "values": {"path": e["path"], "value": e["value"]}}
            r.update({k: e[k] for k in ("id", "label", "type", "note") if k in e})
            for k in ("folder", "key", "paper"):
                if k in e:
                    r[k] = e[k]
            by_id[e["id"]] = r
            rows.append(r)
        out.append((title, rows))
    return out


def fmt(x, k):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    return f"{x:.0f}" if k in ("n", "inliers", "posed_raw", "lower") else f"{x:.4g}" if k == "p" else f"{x:.2f}"


def report(res):
    md = ["# Paper test list: check of every number against its run (tools/paper/paper_runs.py --check)", "",
          f"{time.strftime('%Y-%m-%d %H:%M')}. Protocol: 2 s offline window unless the key says otherwise; mean of per-sweep "
          "medians, SD between sweeps (ddof = 1); shape after the best rigid fit of each sweep. 'paper → here' per "
          "quantity; ok = equal at the paper's printed precision. Model code: `code` of the checkpoint's config.json.", ""]
    count = {}
    for title, rows in res:
        md += [f"## {title}", "", "| id | what | status | paper → here | n | inliers | posed raw % | model code (date) | source |",
               "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            count[r["status"]] = count.get(r["status"], 0) + 1
            v = r["values"]
            if r["type"] == "file":
                md.append(f"| {r['id']} | {r['label']} | file | {v['value']} | | | | | {v['path']} |")
                continue
            cmp = "; ".join(f"{k} {p} → {fmt(v.get(k), k)}{'' if r['verdicts'][k] == 'ok' else ' **' + r['verdicts'][k] + '**'}"
                            for k, p in r.get("paper", {}).items()) if r["status"] != "MISSING" else "not run yet"
            if r["status"] == "new":
                cmp = "abs " + fmt(v.get("abs"), "abs") + " ± " + fmt(v.get("sd"), "sd") + ", shape " + fmt(v.get("shape"), "shape")
            src = f"`{r.get('folder', '')}`" + (f" ({r['key']})" if r.get("key", OFF) != OFF else "")
            code = f"{v.get('code', '')} ({v.get('date', '')})" if "code" in v else ""
            if v.get("n_unposed"):
                cmp += f"; {v['n_unposed']} sweep(s) without any pose, left out of the mean"
            md.append(f"| {r['id']} | {r['label']}{' — ' + r['note'] if r.get('note') else ''} | {r['status']} | {cmp} | "
                      f"{fmt(v.get('n'), 'n')} | {fmt(v.get('inliers'), 'inliers')} | {fmt(v.get('posed_raw'), 'posed_raw')} | {code} | {src} |")
        md.append("")
    md += ["## Per sweep (absolute / shape, mm)", ""]
    for title, rows in res:
        for r in rows:
            ps = r["values"].get("per_sweep")
            if ps:
                sh = r["values"].get("per_sweep_shape", {})
                md.append(f"- {r['id']}: " + "; ".join(f"{s} {a:.2f}" + (f" / {sh[s]:.2f}" if s in sh else "") for s, a in ps.items()))
    md += ["", "Totals: " + ", ".join(f"{k} {n}" for k, n in sorted(count.items()))]
    return "\n".join(md) + "\n", count


# ------------------------------------------------------------------------------------------------ jobs (new runs)
def to_flags(args, skip=("cmd",)):
    out = []
    for k, v in args.items():
        if k in skip or v is None or v is False or (isinstance(v, list) and not v):
            continue
        f = "--" + k.replace("_", "-")
        out += [f] if v is True else [f, *map(str, v)] if isinstance(v, list) else [f, str(v)]
    return out


def oracle_phantom():
    """E1: oracle map (network trained on tracker poses of the exam-view scan) for the phantom sets that lack one.
    Same training as the self-made model of the set without --map / --label-poses (as runs/v2-5XXA-exam), tracked with
    the arguments of the self-made track without the map's camera calibration (as runs/track-v2-5XXA-exam)."""
    steps = []
    for s in ("B", "C", "E"):
        a = json.load(open(REPO / f"runs/v2map-5XX{s}-exam/config.json"))["args"]
        a = dict(a, map=None, label_poses=[], out=f"runs/paper/v2-5XX{s}-exam")
        steps.append(("train", a["out"], ["scr_anchor.py", "train", *to_flags(a)]))
    for s, model in (("B", "B"), ("C", "C"), ("D", "C"), ("E", "E")):
        k = json.load(open(REPO / f"runs/track-v2map-5XX{s}-exam/scr_track.json"))["args"]
        k = dict(k, ckpt=f"runs/paper/v2-5XX{model}-exam/best.pt", cam_calib=None, out=f"runs/paper/track-v2-5XX{s}-exam")
        steps.append(("track", k["out"], ["scr_anchor.py", "track", *to_flags(k)]))
        steps.append(("shape", k["out"], None))
    return steps


JOBS = {"oracle-phantom": oracle_phantom}


def run_job(name, dry):
    steps = JOBS[name]()
    print(f"{time.strftime('%F %T')} job {name}: {len(steps)} steps, python {sys.executable}", flush=True)
    for i, (step, folder, cmd) in enumerate(steps, 1):
        d, marker = REPO / folder, REPO / folder / f".done_{step}"
        if cmd is None:
            cmd = ["tools/us_analysis.py", "shape", "--json", f"{folder}/poses/*.json", "--out", f"{folder}/shape.md"]
            if not dry:
                files = sorted(str(p.relative_to(REPO)) for p in (d / "poses").glob("*.json"))
                if not files and not marker.exists():
                    raise SystemExit(f"no poses in {folder}/poses")
                cmd = cmd[:3] + files + cmd[-2:]
        cmd = [sys.executable, *cmd]
        if dry:
            print(f"[{i}/{len(steps)}] {step} {folder}: " + " ".join(cmd[1:]))
            continue
        if marker.exists():
            print(f"[{i}/{len(steps)}] {step} {folder}: done earlier, skipped", flush=True)
            continue
        if step != "shape" and d.exists():
            raise SystemExit(f"{folder} exists without {marker.name}: move it aside (mv {folder} {folder}.stopped)")
        d.mkdir(parents=True, exist_ok=True)
        print(f"\n{'=' * 80}\n[{i}/{len(steps)}] {time.strftime('%F %T')}  {step}: {folder}\n{'=' * 80}", flush=True)
        (d / f"{step}.cmd").write_text(" ".join(cmd) + "\n")
        t0 = time.time()
        rc = subprocess.run(cmd, cwd=REPO).returncode
        dt = (time.time() - t0) / 60
        if rc != 0:
            raise SystemExit(f"{step} {folder}: FAILED (exit {rc}, {dt:.1f} min); command in {folder}/{step}.cmd")
        marker.write_text(f"{time.strftime('%F %T')} exit 0, {dt:.1f} min\n")
        print(f"[{i}/{len(steps)}] {step} done ({dt:.1f} min)", flush=True)
    print(f"{time.strftime('%F %T')} job {name}: all done", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--run", choices=list(JOBS))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="runs/paper/check")
    args = ap.parse_args()
    if args.run:
        return run_job(args.run, args.dry_run)
    res = check_all()
    md, count = report(res)
    out = REPO / args.out
    out.mkdir(parents=True, exist_ok=True)
    (out / "check.md").write_text(md)
    json.dump([(t, rows) for t, rows in res], open(out / "check.json", "w"), indent=1, default=float)
    for title, rows in res:
        print(f"\n{title}")
        for r in rows:
            v = r["values"]
            if r["type"] == "file":
                print(f"  {r['status']:7s} {r['id']:16s} {r['label']}  [{v['path']}]")
            else:
                cmp = ", ".join(f"{k} {p}->{fmt(v.get(k), k)}" + ("" if r["verdicts"][k] == "ok" else f" [{r['verdicts'][k]}]")
                                for k, p in r.get("paper", {}).items()) if r["status"] not in ("MISSING",) else "not run yet"
                print(f"  {r['status']:7s} {r['id']:16s} {r['label']}: {cmp}")
    print("\nTotals: " + ", ".join(f"{k} {n}" for k, n in sorted(count.items())) + f"\n-> {out / 'check.md'}")


if __name__ == "__main__":
    main()
