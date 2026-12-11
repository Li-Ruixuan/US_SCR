"""
shape_missing.md: shape mean +- SD for the paper tables, the ORB-SLAM3 generic-scan row, the oracle maps that exist,
and the unrounded self-mapping cost. Stored results only: no training, no tracking.

Definitions (as the paper tables):
  absolute  per-sweep `us_median` at 'smoothed 2 s' of <track>/scr_track.json (ORB-SLAM3: <run>/slam_eval.json),
            mean over the sweeps, SD with ddof = 1
  shape     per-sweep shape of tools/us_analysis.py sweep_metrics on the exports <folder>/poses/*.json (frames with
            a US image, best rigid fit of the sweep); for the oracle tracks of F1-test and F2, which have no exports,
            the stored per-sweep shape of runs/shape-final.json ('<set>|scr-track'), as tools/paper/paper_runs.py
  set mean  (F2) mean of the five set means, SD over the five set means (ddof = 1)

Every mean that the paper prints is checked at two decimals (CHECK FAILED on a mismatch). The report is written in
any case, with the failures listed at the end.

  /data2/u0137815/conda/envs/free/bin/python tools/paper/shape_missing.py
    -> runs/paper_final/shape_missing_report.md (+ .json with every per-sweep value)
"""

import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools"), str(REPO / "tools/paper")]
from us_analysis import sweep_metrics        # noqa: E402
from figstyle import Checks                  # noqa: E402

OFF = "smoothed 2 s"
SF = "runs/shape-final.json"
SCO = "runs/shape-classical-ourmap.json"
OUT = REPO / "runs/paper_final/shape_missing_report.md"
PF = "runs/paper_final"

C = Checks("shape_missing", script="shape_missing.py")


# ------------------------------------------------------------------------------------------------ readers
def mean_sd(v):
    v = [x for x in v if x is not None and np.isfinite(x)]
    return (float(np.mean(v)), float(np.std(v, ddof=1)) if len(v) > 1 else float("nan"), len(v))


def abs_track(folder):
    d = json.load(open(REPO / folder / "scr_track.json"))["per_sweep"][OFF]
    return {s: v["us_median"] for s, v in d.items() if np.isfinite(v["us_median"])}, f"{folder}/scr_track.json"


def abs_slam(folder):
    d = json.load(open(REPO / folder / "slam_eval.json"))["sweeps"]
    a = {s: v["us_median"] for s, v in d.items() if v["us_median"] is not None and np.isfinite(v["us_median"])}
    posed = float(np.mean([v["coverage_pct"] for v in d.values()]))
    return a, posed, f"{folder}/slam_eval.json"


def shape_exports(folder):
    ex = sorted((REPO / folder / "poses").glob("*.json"))
    out = {}
    for p in ex:
        doc = json.load(open(p))
        m = sweep_metrics(doc, [])
        if m is not None:
            out[doc["run"]] = m["shape"]
    return out, f"{folder}/poses/*.json ({len(ex)} exports)"


def shape_file(path, key):
    d = json.load(open(REPO / path))["sweeps"][key]
    return {s: v["shape"] for s, v in d.items()}, f"{path} ['{key}']"


# ------------------------------------------------------------------------------------------------ rows
# (label, kind, folder, shape source, expected abs, expected sd, expected shape, expected worst)
# kind: 'track' (scr_track.json) or 'slam' (slam_eval.json). shape source None = exports of the folder.
def R(label, folder, abs_=None, sd=None, shape=None, worst=None, kind="track", shape_from=None):
    return dict(label=label, folder=folder, kind=kind, shape_from=shape_from, exp=dict(abs=abs_, sd=sd, shape=shape, worst=worst))


ACC_SELF = [
    R("P-ref", "runs/track-v2map-5XXA-exam", "2.26", "0.38", "1.90"),
    R("P-rearr1", "runs/track-v2map-5XXB-exam", "4.41", "0.92", "2.81"),
    R("P-rearr2", "runs/track-v2map-5XXC-exam", "3.09", "0.93", "1.76"),
    R("P-people", "runs/track-v2map-5XXD-exam", "2.19", "0.25", "1.70"),
    R("P-empty", "runs/track-v2map-5XXE-exam", "5.86", "1.06", "3.04"),
    R("F1-test", "runs/repro/track-v2map-3XX", "2.34", "0.47", "1.72"),
]
ACC_ORACLE = [
    R("P-ref", "runs/track-v2-5XXA-exam", "1.81", None, "1.67"),
    R("P-rearr1", "runs/paper/track-v2-5XXB-exam", "2.83", None, "2.55"),
    R("P-rearr2", "runs/paper/track-v2-5XXC-exam", "1.60", None, "1.38"),
    R("P-people", "runs/paper/track-v2-5XXD-exam", "2.59", None, "1.47"),
    R("P-empty", "runs/paper/track-v2-5XXE-exam", "3.43", None, "2.83"),
    R("F1-test", "runs/track-3XX", "1.85", None, "1.57", shape_from=(SF, "3XX|scr-track")),
]
COVERAGE = [   # exam-view rows are ACC_SELF (same runs)
    R("P-ref, generic", "runs/track-v2map-5XXA-generic", "13.57", None, "3.79"),
    R("P-ref, both in one map", "runs/track-v2map-5XXA-both", "3.11", None, "1.81"),
    R("P-rearr1, generic", "runs/track-v2map-5XXB-generic", "3.35", None, "2.46"),
    R("P-rearr2, generic", "runs/track-v2map-5XXC-generic", "6.32", None, "1.76"),
    R("P-people, generic", "runs/track-v2map-5XXD-generic", "5.09", None, "1.28"),
    R("P-empty, generic", "runs/track-v2map-5XXE-generic", "13.07", None, "2.83"),
]
ORACLE_GENERIC = [R("P-ref, generic (oracle)", "runs/track-v2-5XXA-generic", "10.93", None, "3.93")]
# oracle runs asked for in section 2; listed as 'not stored' if the folder has no scr_track.json
ORACLE_WANTED = [("P-ref", "both scans in one map", "runs/track-v2-5XXA-both"),
                 ("P-rearr1", "generic", "runs/track-v2-5XXB-generic"),
                 ("P-rearr2", "generic", "runs/track-v2-5XXC-generic"),
                 ("P-people", "generic", "runs/track-v2-5XXD-generic"),
                 ("P-empty", "generic", "runs/track-v2-5XXE-generic")]
F2S = [("F2-new", "A"), ("F2-small", "B"), ("F2-large", "C"), ("F2-subj2", "D"), ("F2-arm", "E")]
F2_SELF = [R(n, f"runs/track-v2map-4XX{c}", a, None, s) for (n, c), a, s in
           zip(F2S, ["5.04", "6.55", "9.40", "11.54", "7.07"], ["2.94", "2.40", "2.05", "3.10", "2.98"])]
F2_ORACLE = [R(n, f"runs/track-4XX{c}", a, None, s, shape_from=(SF, f"4XX{c}|scr-track")) for (n, c), a, s in
             zip(F2S, ["5.14", "5.77", "5.63", "9.63", "6.25"], ["2.92", "2.66", "2.96", "3.16", "4.16"])]
OCC_PROP = [
    R("P-rearr1, none", "runs/track-v2map-5XXB-exam", "4.41", None, "2.81", "6.34"),
    R("P-rearr1, 30 %", "runs/track-v2map-5XXB-exam-occ30", "5.15", None, "3.38", "7.46"),
    R("P-rearr1, 60 %", "runs/track-v2map-5XXB-exam-occ60", "5.25", None, "3.88", "8.38"),
    R("P-rearr2, none", "runs/track-v2map-5XXC-exam", "3.09", None, "1.76", "5.00"),
    R("P-rearr2, 30 %", "runs/track-v2map-5XXC-exam-occ30", "3.53", None, "2.27", "6.03"),
    R("P-rearr2, 60 %", "runs/track-v2map-5XXC-exam-occ60", "3.86", None, "2.80", "6.58"),
]
OCC_ORB = [
    R("P-rearr1, none", f"{PF}/slam-5XXB-exam-loc", "1.70", None, "1.18", "2.76", kind="slam"),
    R("P-rearr1, 30 %", f"{PF}/slam-5XXB-exam-occ30-loc", "17.88", None, "6.17", "131.92", kind="slam"),
    R("P-rearr1, 60 %", f"{PF}/slam-5XXB-exam-occ60-loc", "3.34", None, "8.41", "13.02", kind="slam"),
    R("P-rearr2, none", f"{PF}/slam-5XXC-exam-loc", "2.04", None, "1.09", "2.22", kind="slam"),
    R("P-rearr2, 30 %", f"{PF}/slam-5XXC-exam-occ30-loc", "2.46", None, "1.35", "2.90", kind="slam"),
    R("P-rearr2, 60 %", "runs/slam-5XXC-exam-occ60-loc-r4", "2.40", None, "2.21", "2.74", kind="slam"),
]
ORB_GENERIC = [R(f"ORB-SLAM3 {m}", f"{PF}/slam-5XXA-generic-{m}", "2.88" if m == "loc" else None, kind="slam")
               for m in ("loc", "reloc", "online")]
ORB_MODE = {"loc": "localisation only (run 1)", "reloc": "each frame relocalised", "online": "full SLAM, online poses"}

ALL = [("acc_self", ACC_SELF), ("acc_oracle", ACC_ORACLE), ("coverage", COVERAGE), ("oracle_generic", ORACLE_GENERIC),
       ("f2_self", F2_SELF), ("f2_oracle", F2_ORACLE), ("occ_prop", OCC_PROP), ("occ_orb", OCC_ORB),
       ("orb_generic", ORB_GENERIC)]


# ------------------------------------------------------------------------------------------------ evaluate
def evaluate(group, r):
    C.say(f"\n[{group}] {r['label']}  ({r['folder']})")
    if r["kind"] == "track":
        a, src_a = abs_track(r["folder"])
        posed = None
    else:
        a, posed, src_a = abs_slam(r["folder"])
    if r["shape_from"]:
        sh, src_s = shape_file(*r["shape_from"])
    else:
        sh, src_s = shape_exports(r["folder"])
    if r["kind"] == "slam":                                     # stored shape.json of the same exports
        key = f"{Path(r['folder']).name}|orbslam3"
        stored, _ = shape_file(f"{r['folder']}/shape.json", key)
        C.true(f"{r['label']}: shape from the exports = {r['folder']}/shape.json",
               all(abs(sh[s] - stored[s]) < 1e-6 for s in stored) and set(sh) == set(stored),
               f"{len(sh)} sweeps")
    am, asd, an = mean_sd(list(a.values()))
    sm, ssd, sn = mean_sd(list(sh.values()))
    worst = max(a.values())
    C.true(f"{r['label']}: same sweeps for absolute and shape", set(a) == set(sh),
           f"abs {sorted(a)}; shape {sorted(sh)}" if set(a) != set(sh) else f"n = {an}")
    e = r["exp"]
    if e["abs"]:
        C.eq(f"{r['label']} absolute mean", am, e["abs"])
    if e["sd"]:
        C.eq(f"{r['label']} absolute SD", asd, e["sd"])
    if e["shape"]:
        C.eq(f"{r['label']} shape mean", sm, e["shape"])
    if e["worst"]:
        C.eq(f"{r['label']} worst sweep (absolute)", worst, e["worst"])
    C.say(f"  absolute {am:.4f} +- {asd:.4f} (n {an}); shape {sm:.4f} +- {ssd:.4f} (n {sn}); worst {worst:.2f}"
          + (f"; frames with a pose {posed:.1f} %" if posed is not None else ""))
    C.say("  per sweep abs / shape: " + "; ".join(f"{s} {a[s]:.2f} / {sh.get(s, float('nan')):.2f}" for s in sorted(a)))
    return dict(label=r["label"], folder=r["folder"], abs=am, abs_sd=asd, n=an, shape=sm, shape_sd=ssd, n_shape=sn,
                worst=worst, posed=posed, src_abs=src_a, src_shape=src_s,
                per_sweep={s: [a[s], sh.get(s)] for s in sorted(a)})


def set_mean(rows, label, exp_abs=None, exp_sd=None, exp_shape=None):
    am, asd, n = mean_sd([x["abs"] for x in rows])
    sm, ssd, _ = mean_sd([x["shape"] for x in rows])
    C.say(f"\n{label}: mean of {n} set means: absolute {am:.4f} +- {asd:.4f}; shape {sm:.4f} +- {ssd:.4f}")
    if exp_abs:
        C.eq(f"{label} absolute", am, exp_abs)
    if exp_sd:
        C.eq(f"{label} absolute SD", asd, exp_sd)
    if exp_shape:
        C.eq(f"{label} shape", sm, exp_shape)
    return dict(label=label, abs=am, abs_sd=asd, n=n, shape=sm, shape_sd=ssd, n_shape=n,
                sweeps=sum(x["n"] for x in rows), src_abs="mean of the set rows", src_shape="mean of the set rows")


def classical_f2():
    """Classical shape on F2, both stored variants (exports; the tables' absolute is the pose-graph us_median)."""
    out = {}
    for name, path, fmt in (("self-made map", SCO, "4XX{c}|anchored-pgo-classical-odometry-odo-classical-vo-test_4XX{c}"
                             "-recover3-startanchor-trackerfree-map-4XX{m}-test_4XX{c}"),
                            ("tracker-made map", SF, "4XX{c}|anchored-pgo-classical-odometry-odo-classical-vo-test_4XX{c}"
                             "-recover3-startanchor-test_4XX{c}")):
        rows = []
        for n, c in F2S:
            key = fmt.format(c=c, m=c if c in "ABC" else "C")
            d = json.load(open(REPO / path))["sweeps"][key]
            am, asd, an = mean_sd([v["absolute"] for v in d.values()])
            sm, ssd, sn = mean_sd([v["shape"] for v in d.values()])
            C.say(f"  classical, {name}, {n}: export absolute {am:.4f} +- {asd:.4f}; shape {sm:.4f} +- {ssd:.4f} (n {sn})")
            rows.append(dict(label=n, abs=am, abs_sd=asd, n=an, shape=sm, shape_sd=ssd, n_shape=sn,
                             src_shape=f"{path} ['{key}']"))
        out[name] = rows
        m = set_mean(rows, f"classical, {name}, F2 mean")
        out[name].append(m)
    return out


# ------------------------------------------------------------------------------------------------ report
def f2(x, k):
    return "–" if x is None or not np.isfinite(x) else f"{x:.2f}"


def table(rows, worst=False, posed=False):
    h = "| Row | n | Absolute mean ± SD | Shape mean ± SD | " + ("Worst sweep | " if worst else "") + \
        ("Frames posed | " if posed else "") + "Source (absolute; shape) |"
    md = [h, "|" + "---|" * (h.count("|") - 1)]
    for x in rows:
        md.append(f"| {x['label']} | {x['n']} | {f2(x['abs'], 0)} ± {f2(x['abs_sd'], 0)} | "
                  f"{f2(x['shape'], 0)} ± {f2(x['shape_sd'], 0)}" + (f" (n {x['n_shape']})" if x['n_shape'] != x['n'] else "")
                  + " | " + (f"{x['worst']:.2f} | " if worst else "") + (f"{x['posed']:.1f} % | " if posed else "")
                  + f"`{x['src_abs']}`; `{x['src_shape']}` |")
    return md


def main():
    res = {}
    todo = [(g, r) for g, rows in ALL for r in rows]
    for g, r in tqdm(todo, desc="rows", unit="row", file=sys.stdout):
        res.setdefault(g, []).append(evaluate(g, r))
    res["f2_self"].append(set_mean(res["f2_self"], "F2 mean, self-made", "7.92", "2.56", "2.69"))
    res["f2_oracle"].append(set_mean(res["f2_oracle"], "F2 mean, oracle", "6.48", None, "3.17"))
    C.say("\nClassical pipeline on F2 (shape from the stored exports)")
    cl = classical_f2()

    C.say("\nSection 2: oracle runs asked for")
    missing = []
    for s, scan, f in ORACLE_WANTED:
        ok = (REPO / f / "scr_track.json").exists()
        C.say(f"  {s}, {scan}: {'stored' if ok else 'not stored'} ({f})")
        if not ok:
            missing.append((s, scan, f))
    C.true("no oracle run asked for in section 2 is stored except P-ref generic", len(missing) == len(ORACLE_WANTED))

    C.say("\nSection 4: self-mapping cost, unrounded")
    cost = {}
    for name, s_f, o_f, printed in (("P-ref", "runs/track-v2map-5XXA-exam", "runs/track-v2-5XXA-exam", "0.45"),
                                    ("F1-test", "runs/repro/track-v2map-3XX", "runs/track-3XX", "0.48")):
        sv, _ = abs_track(s_f)
        ov, _ = abs_track(o_f)
        sm, om = float(np.mean(list(sv.values()))), float(np.mean(list(ov.values())))
        cost[name] = dict(self=sm, oracle=om, diff=sm - om, diff_rounded=round(sm, 2) - round(om, 2), printed=printed,
                          src=f"{s_f}/scr_track.json; {o_f}/scr_track.json")
        C.say(f"  {name}: self {sm:.3f}, oracle {om:.3f}, difference {sm - om:.3f} (of the rounded table values "
              f"{round(sm, 2) - round(om, 2):.2f}; text prints {printed})")

    # ---------------------------------------------------------------- markdown
    g = res["orb_generic"]
    md = ["# Missing shape numbers and the ORB-SLAM3 generic-scan row", "",
          "Written by `tools/paper/shape_missing.py` from stored results only (no new runs). mm, 2 s smoothing. "
          "Absolute: per-sweep `us_median` ('smoothed 2 s') of `scr_track.json` / `slam_eval.json`. Shape: "
          "`us_analysis.sweep_metrics` on the exports (frames with a US image), or the stored per-sweep shape of "
          "`runs/shape-final.json` where a track has no exports (oracle F1-test and F2). Mean ± SD (ddof = 1) over the "
          "sweeps; F2 mean: over the five set means. Every value the paper prints was checked at two decimals; the "
          "printed checks are at the end.", "",
          "## 1. ORB-SLAM3 on the generic P-ref scan", "",
          f"2.88 mm is **{ORB_MODE['loc']}**, run `{PF}/slam-5XXA-generic-loc` (the generic scan has no repeat runs r2 / r3). "
          "It is the same mode as the \"localisation only\" column elsewhere, so the comparison with 13.57 is like for like.", "",
          "| Mode | n | Absolute mean ± SD | Shape mean ± SD | Frames posed | Source |", "|---|---|---|---|---|---|"]
    for x, m in zip(g, ("loc", "reloc", "online")):
        md.append(f"| {ORB_MODE[m]} | {x['n']} | {x['abs']:.2f} ± {x['abs_sd']:.2f} | {x['shape']:.2f} ± {x['shape_sd']:.2f} | "
                  f"{x['posed']:.1f} % | `{x['src_abs']}`; `{x['src_shape']}` |")
    md += ["", "## 2. Oracle map for the scans without a value", "",
           "| Set | Scan | Oracle absolute / shape |", "|---|---|---|"]
    for s, scan, f in ORACLE_WANTED:
        md.append(f"| {s} | {scan} | " + (f"not stored (no `{f}`; no oracle network was trained on this scan) |"
                                          if (s, scan, f) in missing else f"stored in `{f}`: not evaluated here, ask |"))
    o = res["oracle_generic"][0]
    md += ["", f"For reference, P-ref generic (stored): {o['abs']:.2f} ± {o['abs_sd']:.2f} / {o['shape']:.2f} ± "
           f"{o['shape_sd']:.2f}, n {o['n']} (`{o['folder']}`).", "",
           "## 3. Shape mean ± SD", "",
           "### Accuracy with covering scans: self-made map", ""] + table(res["acc_self"]) + \
          ["", "### Accuracy with covering scans: oracle map", ""] + table(res["acc_oracle"]) + \
          ["", "### Coverage on the phantom", "",
           "Exam-view rows: the self-made rows of the accuracy table above (same runs). Other rows:", ""] + \
          table(res["coverage"] + res["oracle_generic"]) + \
          ["", "### F2 with the short generic scan: proposed (self-made map)", ""] + table(res["f2_self"]) + \
          ["", "### F2 with the short generic scan: oracle map", ""] + table(res["f2_oracle"])
    for name, rows in cl.items():
        md += ["", f"### F2: classical pipeline, {name} (stored)", "",
               "Shape from the stored exports. The absolute here is the export median and is **not** the table value "
               "(the tables use the pose-graph `us_median` of `anchor_eval_*.json`: 5.78 self-made map, 4.76 tracker-made "
               "map); quote only the shape from this table.", "",
               "| Set | n | Export absolute mean ± SD | Shape mean ± SD | Source |", "|---|---|---|---|---|"]
        for x in rows:
            md.append(f"| {x['label']} | {x['n']} | {x['abs']:.2f} ± {x['abs_sd']:.2f} | {x['shape']:.2f} ± {x['shape_sd']:.2f} | "
                      f"`{x['src_shape']}` |")
    md += ["", "### Synthetic occlusion: proposed", ""] + table(res["occ_prop"], worst=True) + \
          ["", "### Synthetic occlusion: ORB-SLAM3, localisation only (single runs)", ""] + \
          table(res["occ_orb"], worst=True, posed=True) + \
          ["", "## 4. Self-mapping cost, unrounded", "",
           "| Set | Self-made absolute | Oracle absolute | Difference (unrounded) | Difference of the rounded table values | Text now | Source |",
           "|---|---|---|---|---|---|---|"]
    for name, c in cost.items():
        md.append(f"| {name} | {c['self']:.3f} | {c['oracle']:.3f} | {c['diff']:.3f} | {c['diff_rounded']:.2f} | {c['printed']} | `{c['src']}` |")
    md += ["", "Use the difference of the table values in the text, so that it matches the table (see the prompt in "
           "`number_fixes.md` if it differs from the text).", "",
           "## Printed checks", "", "```"] + C.lines + ["```", "",
           "CHECK FAILED: " + ("none" if not C.failed else f"{len(C.failed)}")]
    if C.failed:
        md += [""] + [f"- {x}" for x in C.failed]
    OUT.write_text("\n".join(md) + "\n")
    json.dump(dict(rows=res, classical=cl, cost=cost, not_stored=missing, failed=C.failed),
              open(OUT.with_suffix(".json"), "w"), indent=1, default=float)
    print(f"\nCHECK FAILED: {'none' if not C.failed else len(C.failed)}\nreport: {OUT}")


if __name__ == "__main__":
    main()
