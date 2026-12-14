"""
measure_definitions.md: how the map error, the anchor error and the relative motion are defined and aggregated,
with the stored values recomputed from the stored files. Stored results only: no training, no tracking, no images
(the relative motion reads the exported poses).

  /data2/u0137815/conda/envs/free/bin/python tools/paper/measure_definitions.py
    -> runs/paper_final/measure_definitions_report.md
"""

import glob
import json
import sys
from pathlib import Path

import numpy as np
from tqdm import tqdm

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "tools"), str(REPO / "tools/paper")]
from figstyle import Checks                  # noqa: E402
from us_analysis import sweep_metrics        # noqa: E402

R = REPO / "runs"
OUT = R / "paper_final/measure_definitions_report.md"
C = Checks("measure_definitions", script="measure_definitions.py")


def msd(v):
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1)) if len(v) > 1 else float("nan")), len(v)


# ------------------------------------------------------------------------------------------------ 1. map error
MAPS = [("P-ref", "map-5XXA-exam", "2.65"), ("P-rearr1", "map-5XXB-exam", "2.41"),
        ("P-rearr2", "map-5XXC-exam", "2.17"), ("P-people (P-rearr2's map)", "map-5XXC-exam", "2.17"),
        ("P-empty", "map-5XXE-exam", "4.32"), ("F1-test", "repro/map-3XX", "1.96")]


def map_rows():
    C.say("\n## 1. Map error: map.json 'final' (scr_map.py map_errors)")
    rows = []
    for name, folder, exp in MAPS:
        m = json.load(open(R / folder / "map.json"))
        f = m["final"]
        n_poses = sum(len(json.load(open(p))["frames"]) for p in sorted((R / folder).glob("poses_*.json")))
        scans = m["args"]["scan_runs"]
        C.say(f"{name}: {folder}, scans {scans}: pos_mm_median {f['pos_mm_median']:.4f}, mapped {f['mapped']} of "
              f"{f['frames']} room-scan frames ({f['mapped_pct']:.1f} %), view points at 1 m {f['view_mm_median']:.2f}, "
              f"rotation {f['rot_deg_median']:.3f} deg, camera correction {'yes' if 'calib_mm' in f else 'no'}"
              + (f" ({f['calib_mm']:.1f} mm, {f['calib_deg']:.2f} deg)" if 'calib_mm' in f else ""))
        C.eq(f"{name} map error", f["pos_mm_median"], exp)
        C.true(f"{name}: frames in poses_*.json = mapped frames", n_poses == f["mapped"], f"{n_poses} vs {f['mapped']}")
        rows.append(dict(name=name, folder=folder, value=f["pos_mm_median"], p90=f["pos_mm_p90"], mapped=f["mapped"],
                         frames=f["frames"], pct=f["mapped_pct"], calib="calib_mm" in f, scans=scans))
    return rows


# ------------------------------------------------------------------------------------------------ 2. anchor error
V2_F1 = "v2-3XX/eval_train_3XX_kabsch"
V2_F2 = [("F2-new", "v2-4XXA/eval_test_4XXA_kabsch"), ("F2-small", "v2-4XXB/eval_test_4XXB_kabsch"),
         ("F2-large", "v2-4XXC/eval_test_4XXC_kabsch"), ("F2-subj2", "v2-4XXC/eval_test_4XXD_kabsch"),
         ("F2-arm", "v2-4XXC/eval_test_4XXE_kabsch")]
CL = [("F2-new", "4XXA"), ("F2-small", "4XXB"), ("F2-large", "4XXC"), ("F2-subj2", "4XXD"), ("F2-arm", "4XXE")]
ALL_EVALS = ["v2-3XX/eval_train_3XX_kabsch", "v2-4XXA/eval_test_4XXA_kabsch", "v2-4XXA/eval_test_4XXB_kabsch",
             "v2-4XXA/eval_test_4XXC_kabsch", "v2-4XXB/eval_test_4XXB_kabsch", "v2-4XXC/eval_test_4XXC_kabsch",
             "v2-4XXC/eval_test_4XXD_kabsch", "v2-4XXC/eval_test_4XXE_kabsch",
             "bigclean-2XX/eval_train_2XX_run-205+run-211_kabsch", "bigclean-2XX/eval_train_3XX_kabsch"]


def per_sweep_medians(items):
    per = {}
    for run, e in items:
        per.setdefault(run, []).append(e)
    return {r: float(np.median(v)) for r, v in per.items()}, {r: len(v) for r, v in per.items()}


def scr_anchor(ev):
    d = json.load(open(R / ev / "scr_eval.json"))
    fr = d["frames"]
    med, cnt = per_sweep_medians([(f["run"], f["err_mm"]) for f in fr if f["solved"]])
    m, s, n = msd(list(med.values()))
    return dict(src=f"runs/{ev}/scr_eval.json", every=d["args"]["every"], ckpt=d["args"]["ckpt"], frames=len(fr),
                solved=sum(f["solved"] for f in fr), per=med, mean=m, sd=s, n=n)


def classical_anchor(folder):
    fs = [f for f in glob.glob(str(R / folder / "anchor_eval_*.json")) if "scrframes" not in Path(f).name]
    assert len(fs) == 1, fs
    d = json.load(open(fs[0]))
    an = d["anchors"]
    med, cnt = per_sweep_medians([(x["run"], x["err_mm"]) for x in an])
    m, s, n = msd(list(med.values()))
    return dict(src=str(Path(fs[0]).relative_to(REPO)), interval=d["args"]["interval"], frames=len(an),
                accepted=sum(bool(x.get("accepted")) for x in an), per=med, mean=m, sd=s, n=n)


def anchor_rows():
    C.say("\n## 2. Anchor error")
    out = {}
    f1 = scr_anchor(V2_F1)
    f2 = [(n, scr_anchor(e)) for n, e in V2_F2]
    for label, x in [("F1-test", f1)] + f2:
        C.say(f"SCR anchors {label}: {x['src']} (ckpt {x['ckpt']}), every {x['every']} usable rows, {x['frames']} frames, "
              f"{x['solved']} solved; per-sweep medians {', '.join(f'{k} {v:.2f}' for k, v in x['per'].items())}; "
              f"mean {x['mean']:.4f} +- {x['sd']:.4f} (n {x['n']} sweeps)")
    f2m = msd([x["mean"] for _, x in f2])
    f2s = msd([v for _, x in f2 for v in x["per"].values()])
    C.say(f"SCR anchors F2: mean of the 5 set means {f2m[0]:.4f} +- {f2m[1]:.4f} (SD over sets); over the {f2s[2]} sweeps "
          f"pooled {f2s[0]:.4f} +- {f2s[1]:.4f}")
    C.eq("SCR anchors F1-test", f1["mean"], "1.84")
    C.eq("SCR anchors F2 (mean of set means)", f2m[0], "6.02")
    out["scr"] = dict(f1=f1, f2=f2, f2m=f2m, f2s=f2s)

    c1 = classical_anchor("sys-classical-r-3XX")
    c2 = [(n, classical_anchor(f"sys-classical-r-{c}")) for n, c in CL]
    for label, x in [("F1-test", c1)] + c2:
        C.say(f"classical anchors {label}: {x['src']}, interval {x['interval']} s, {x['frames']} anchors "
              f"({x['accepted']} accepted by the system; all {x['frames']} enter the error); mean {x['mean']:.4f} +- "
              f"{x['sd']:.4f} (n {x['n']} sweeps)")
    c2m = msd([x["mean"] for _, x in c2])
    c2s = msd([v for _, x in c2 for v in x["per"].values()])
    C.say(f"classical anchors F2: mean of the 5 set means {c2m[0]:.4f} +- {c2m[1]:.4f}; over the {c2s[2]} sweeps pooled "
          f"{c2s[0]:.4f} +- {c2s[1]:.4f}")
    C.eq("classical anchors F1-test", c1["mean"], "2.64")
    C.eq("classical anchors F2 (mean of set means)", c2m[0], "5.34")
    out["cl"] = dict(f1=c1, f2=c2, f2m=c2m, f2s=c2s)

    from coverage_error import frame_coverage
    per_eval, pool = [], []
    for e in tqdm(ALL_EVALS, desc="coverage of anchor frames", file=sys.stdout):
        a = frame_coverage(R / e / "scr_eval.json")                 # (error, nearest distance, covered) per solved frame
        pool.append(a)
        per_eval.append((e, len(a), int((a[:, 2] > 0).sum())))
    a = np.concatenate(pool)
    cov, unc = a[a[:, 2] > 0, 0], a[a[:, 2] == 0, 0]
    C.say(f"pooled over {len(ALL_EVALS)} evaluations: covered median {np.median(cov):.4f} ({len(cov)} frames), not covered "
          f"median {np.median(unc):.4f} ({len(unc)} frames)")
    for e, n, nc in per_eval:
        C.say(f"  {e}: {n} solved frames, {nc} covered")
    C.eq("pooled covered", np.median(cov), "2.76")
    C.eq("pooled not covered", np.median(unc), "6.62")
    out["pool"] = dict(cov=float(np.median(cov)), ncov=len(cov), unc=float(np.median(unc)), nunc=len(unc), per=per_eval)
    return out


# ------------------------------------------------------------------------------------------------ 3. relative motion
REL = [("proposed, self-made map", "runs/repro/track-v2map-3XX/poses", "*_scr-track.json", ("0.37", "0.62")),
       ("oracle map (SCR, tracker-made map)", None, ("runs/shape-final.json", "3XX|scr-track"), ("0.37", "0.62")),
       ("classical pipeline, tracker-made map", None, ("runs/shape-final.json",
        "3XX|anchored-pgo-classical-odometry-odo-classical-vo-train_3XX-recover3-startanchor-train_3XX"), ("0.29", "0.62")),
       ("classical odometry only", None, ("runs/shape-final.json", "3XX|classical-vo-train_3XX"), ("0.28", "0.54"))]


def rel_rows():
    C.say("\n## 3. Relative motion (out-of-plane error between frames 8 / 30 rows apart, F1-test)")
    rows = []
    for label, folder, src, exp in REL:
        if folder:
            per = {}
            for p in tqdm(sorted(glob.glob(str(REPO / folder / src))), desc=label, file=sys.stdout):
                doc = json.load(open(p))
                per[doc["run"]] = sweep_metrics(doc, [1, 8, 30])
            where = f"{folder}/{src} (recomputed with us_analysis.sweep_metrics)"
        else:
            per = json.load(open(REPO / src[0]))["sweeps"][src[1]]
            where = f"{src[0]} ['{src[1]}']"
        o8, o30 = msd([v["out_8"] for v in per.values()]), msd([v["out_30"] for v in per.values()])
        i8 = msd([v["in_8"] for v in per.values()])
        C.say(f"{label}: {where}: out-of-plane 8 rows {o8[0]:.4f} +- {o8[1]:.4f}, 30 rows {o30[0]:.4f} +- {o30[1]:.4f} "
              f"(n {o8[2]} sweeps); in-plane 8 rows {i8[0]:.4f}; true out-of-plane motion 8 rows "
              f"{np.mean([v['true_out_8'] for v in per.values()]):.2f} mm")
        C.eq(f"{label} out-of-plane 8 rows", o8[0], exp[0])
        C.eq(f"{label} out-of-plane 30 rows", o30[0], exp[1])
        rows.append(dict(label=label, src=where, o8=o8, o30=o30))

    sp = json.load(open(R / "us-speckle-3XX/us_speckle.json"))
    a = sp["args"]
    C.say(f"speckle: runs/us-speckle-3XX/us_speckle.json, args gaps {a['gaps']}, every {a['every']}, system {a['system']}")
    errs = sp["errors"]
    spk = {}
    for k in a["gaps"]:
        def get(m):
            for key in (f"{k}|{m}", str((k, m))):
                if key in errs:
                    return errs[key]
            hits = [v for kk, v in errs.items() if kk.startswith(f"{k}") and m in kk]
            return hits[0] if hits else None
        s, u = get("system"), get("US, Polaris sign (upper bound)")
        spk[k] = (s, u)
    C.say("  error keys (first 4): " + ", ".join(list(errs)[:4]))
    return rows, spk, a


def first_val(v):
    """errors entry: a list of per-pair errors or a dict with 'median'."""
    if v is None:
        return None, None
    if isinstance(v, dict):
        return v.get("median"), v.get("pairs") or v.get("n")
    return float(np.median(v)), len(v)


# ------------------------------------------------------------------------------------------------ report
def main():
    maps = map_rows()
    anc = anchor_rows()
    rel, spk, sargs = rel_rows()
    C.say("\nspeckle values (median over pairs)")
    sp_rows = []
    exp_sys, exp_us = {1: "0.07", 4: "0.19", 8: "0.24"}, {1: "0.19", 4: "0.78", 8: "1.83"}
    for k, (s, u) in spk.items():
        ms, ns = first_val(s)
        mu, nu = first_val(u)
        C.say(f"  {k} rows: camera system {ms} ({ns} pairs), speckle with tracker sign {mu} ({nu} pairs)")
        if ms is not None:
            C.eq(f"speckle comparison, system, {k} rows", ms, exp_sys[k])
        if mu is not None:
            C.eq(f"speckle comparison, speckle, {k} rows", mu, exp_us[k])
        C.true(f"speckle and system on the same pairs, {k} rows", ns == nu, f"{ns} vs {nu}")
        sp_rows.append((k, ms, ns, mu, nu))

    f = lambda v: f"{v:.2f}"
    s, cl, pool = anc["scr"], anc["cl"], anc["pool"]
    md = ["# Definitions of the map error, the anchor error and the relative motion", "",
          "Written by `tools/paper/measure_definitions.py` from stored results only. Each value is recomputed from the "
          "file given and checked against the paper at two decimals (printed checks at the end).", "",
          "## 1. Map error", "",
          "**Code:** `scr_map.py` `map_errors()` (l. 152–182), called by `write_outputs()`; stored as `map.json` → `final` → "
          "`pos_mm_median`.", "",
          "1. **Median** over the room-scan frames (`np.percentile(dt, 50)`), not the mean.",
          "2. **Only the frames the self-mapping placed** (a finite map pose), out of all usable room-scan rows with a "
          "tracker pose. After the final pass a frame needs ≥ 400 Kabsch inliers (`--gate-far`) to get the network pose; "
          "frames placed earlier (network or depth ICP) that fail it keep their earlier pose and are still counted.",
          "3. **Camera-centre position only** (`‖t_est − t_gt‖`, mm). Rotation is reported separately "
          "(`rot_deg_median`), not combined.",
          "4. **One value per map**. It is computed after the alignment A **and** the camera correction Tcorr (X), fitted "
          "jointly on the same frames (`align_calib`: A on the view points 1 m in front of each camera, then a robust "
          "joint fit). So the paper's \"after the alignment A\" should say \"after the alignment A and the camera "
          "correction $\\Tcorr$\".", "",
          "| Set | Map | Room scans | Map error (median) | p90 | Frames placed / usable | Tcorr in the fit |",
          "|---|---|---|---|---|---|---|"]
    for r in maps:
        md.append(f"| {r['name']} | `runs/{r['folder']}/map.json` | {', '.join(r['scans'])} | {r['value']:.2f} | {r['p90']:.2f} | "
                  f"{r['mapped']} / {r['frames']} ({r['pct']:.0f} %) | {'yes' if r['calib'] else 'no'} |")
    md += ["", "## 2. Anchor error", "",
           "**Code:** SCR anchors: `scr_anchor.py` `evaluate()` (l. 512–572) with `localize_kabsch`; error `pose_err()` "
           "(l. 321). Classical anchors: `baselines/anchoring.py evaluate`, field `anchors` of `anchor_eval_*.json`. "
           "Aggregation as in `tools/paper/two_decimals.py` (`anchor`, `sys_anchors`, `cov_pooled`).", "",
           "1. **Aggregation:**",
           f"   - SCR anchors {f(s['f1']['mean'])} / {f(s['f2m'][0])}: per-sweep **median** of the solved frames, then the "
           "**mean over the sweeps**; F2 = mean of the five set values.",
           f"   - Classical anchors {f(cl['f1']['mean'])} / {f(cl['f2m'][0])}: the same (per-sweep median, mean over sweeps; "
           "F2 = mean of the five sets). All anchors of the run enter, also those the classical system rejected.",
           "   - Pose regression 15.3 / 49.0: **not stored** in this repository (rgbd-us, no per-frame file); the "
           "aggregation cannot be checked here.",
           f"   - Pooled {f(pool['cov'])} / {f(pool['unc'])}: **median over all frames pooled** over 10 evaluations "
           f"(covered {pool['ncov']} frames, not covered {pool['nunc']}); not per sweep. The 10 evaluations include "
           "cross-session ones (F2-new's network on F2-small and F2-large; F1-val's network on F1-test).",
           f"2. **Sampling:** SCR: every {s['f1']['every']}th usable row (`--every 30`, about one per second at 30 fps; "
           "dropped rows are skipped, so not exactly 1 s). Classical: every "
           f"{cl['f1']['interval']:g} s (`--interval 1.0`). Frame counts in the table below.",
           "3. **Camera position error only** (mm, `err_mm`); rotation is stored separately (`err_deg`). Single image, "
           "no smoothing, no odometry: yes for the SCR anchors (`evaluate` localises each frame alone). The classical "
           "anchors are also single-image localisations (SIFT against room-scan keyframes), but their keyframe retrieval "
           "uses the system's odometry (`retrieval: odometry` in the stored args), so they are not fully independent of it.",
           "   - Network: the SCR anchors use the networks trained on **tracker labels** (`runs/v2-*`, oracle map), not "
           "the self-made map. The paper should say so where it gives 1.84 / 6.02 and 2.76 / 6.62.",
           "4. **Per-sweep values exist** for SCR and classical anchors:", "",
           "| Anchors | F1-test: mean ± SD (n sweeps; frames) | F2: mean of 5 sets ± SD over sets | F2: all sweeps pooled, mean ± SD (n) |",
           "|---|---|---|---|",
           f"| SCR | {f(s['f1']['mean'])} ± {f(s['f1']['sd'])} ({s['f1']['n']}; {s['f1']['solved']} solved of {s['f1']['frames']}) | "
           f"{f(s['f2m'][0])} ± {f(s['f2m'][1])} | {f(s['f2s'][0])} ± {f(s['f2s'][1])} ({s['f2s'][2]}) |",
           f"| Classical | {f(cl['f1']['mean'])} ± {f(cl['f1']['sd'])} ({cl['f1']['n']}; {cl['f1']['frames']} anchors) | "
           f"{f(cl['f2m'][0])} ± {f(cl['f2m'][1])} | {f(cl['f2s'][0])} ± {f(cl['f2s'][1])} ({cl['f2s'][2]}) |",
           "| Pose regression | not stored | not stored | not stored |", "",
           "Per F2 set (mean ± SD over its sweeps, n):", "", "| Set | SCR anchors | Classical anchors | Sources |", "|---|---|---|---|"]
    for (n, x), (_, y) in zip(s["f2"], cl["f2"]):
        md.append(f"| {n} | {f(x['mean'])} ± {f(x['sd'])} ({x['n']}; {x['solved']} frames) | {f(y['mean'])} ± {f(y['sd'])} "
                  f"({y['n']}; {y['frames']} anchors) | `{x['src']}`; `{y['src']}` |")
    md += ["", f"SCR F1-test: `{s['f1']['src']}`; classical F1-test: `{cl['f1']['src']}`.", "",
           "## 3. Relative motion", "",
           "**Code:** `tools/us_analysis.py` `sweep_metrics()` (l. 504–528), `shape` command; speckle: `main_speckle()` "
           "(l. 327–491).", "",
           "1. **What is compared:** for frames t and t + k of the same segment, the relative pose of frame t in frame t + k "
           "(`inv(T_{t+k}) T_t`) of the system against that of the tracker, applied to the 5 US-image points. \"Rows\" are "
           "**frame indices** (rows of `frames.csv`, 30 per second), not US-image pixel rows; both frames must have a US "
           "image and a pose. k = 8 and 30 rows (0.27 and 1 s). The speckle comparison's \"1 / 4 / 8 frames\" are the same "
           "kind of rows (k = 1, 4, 8).",
           "2. **Out-of-plane error:** the component **along the US-plane normal** (z of the US frame) of the difference "
           "between the two relative motions, |Δz|, averaged over the 5 points (mm). It is not the full translation; in-plane "
           "is the norm of the x, y components and is stored separately.",
           "3. **Aggregation:** **median over the frame pairs of each sweep, then mean over the sweeps** (5 F1-test sweeps). "
           "All values are on **F1-test**:", "",
           "| System | 8 rows | 30 rows | Source |", "|---|---|---|---|"]
    for r in rel:
        md.append(f"| {r['label']} | {f(r['o8'][0])} ± {f(r['o8'][1])} | {f(r['o30'][0])} ± {f(r['o30'][1])} | `{r['src']}` |")
    md += ["", "   So 0.29 / 0.62 is the classical pipeline (tracker-made map), 0.28 / 0.54 classical odometry alone, and "
           "0.37 / 0.62 both the self-made and the oracle map.",
           "   - Speckle comparison (camera 0.07 / 0.19 / 0.24 vs. speckle 0.19 / 0.78 / 1.83 mm): **median over all frame "
           f"pairs pooled** over the F1-test sweeps (not per sweep), one pair start every {sargs['every']} rows. The "
           "speckle value is the one **with the tracker's sign** (an upper bound for speckle: correlation gives only |z|).",
           f"   - The \"camera\" in that comparison is **not the proposed system**: it is `{sargs['system']}`, the hybrid "
           "(SCR anchors + odometry, pose graph) of an earlier run (27 Oct). The paper should say \"the camera-based "
           "system\" or re-run it on the proposed system's exports.",
           "4. **Same pairs:** yes. A pair enters only if both frames have a pose in the system export, and speckle and "
           "system are scored on the same pairs:", "",
           "| k (rows) | camera system (median, pairs) | speckle, tracker sign (median, pairs) |", "|---|---|---|"]
    for k, ms, ns, mu, nu in sp_rows:
        md.append(f"| {k} | {'–' if ms is None else f(ms)} ({ns}) | {'–' if mu is None else f(mu)} ({nu}) |")
    md += ["", "## Where the paper's wording differs from the code", "",
           "- Map error: computed after the alignment A **and** Tcorr; median over the frames the mapping placed.",
           "- Anchor error: SCR anchors come from the networks trained with tracker labels (oracle map); the pooled "
           "2.76 / 6.62 is a median over all frames, the per-system anchor values a mean of per-sweep medians.",
           "- \"Once per second\": every 30th usable row for SCR, every 1 s for classical.",
           "- Relative motion: \"rows\" are frame indices; out-of-plane is the normal component only; speckle compares "
           "against the hybrid system of 27 Oct, not the proposed system; speckle values use the tracker's sign.",
           "- The 5 US points (all measures): centre and four inner points at ¼ and ¾ of the width, not the image corners "
           "(see `main.tex` l. 383).", "",
           "## Printed checks", "", "```"] + C.lines + ["```", "", "CHECK FAILED: " + ("none" if not C.failed else str(len(C.failed)))]
    if C.failed:
        md += [""] + [f"- {x}" for x in C.failed]
    OUT.write_text("\n".join(md) + "\n")
    print(f"\nCHECK FAILED: {'none' if not C.failed else len(C.failed)}\nreport: {OUT}")


if __name__ == "__main__":
    main()
