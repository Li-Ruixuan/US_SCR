"""
orb_slam3_repeats.md, sections 1, 4 and 5: score the repeated ORB-SLAM3 runs (tools/paper/slam_repeats.py) and
count failed sweeps. Read only; nothing is run.

Per sweep (as in the paper):
  absolute error  slam_eval.json 'sweeps' us_median (mean distance of the 5 US-image points, median over the sweep,
                  2 s smoothing, one alignment per map from the room-scan images); proposed: scr_track.json
                  'smoothed 2 s' us_median
  shape error     us_analysis.sweep_metrics on the pose exports (the same after the best rigid fit of the sweep)
  share posed     before smoothing: ORB-SLAM3 images reported as tracked (online.txt holds only state OK) out of
                  the sweep's images in seq/index.csv; proposed: scr_track.json 'raw' coverage_pct (inlier gate)
  failed          absolute error > 10 mm (main threshold, fixed in advance); also 5 and 20 mm
  lost            share posed < 50 %
  silent          failed at 10 mm with share posed >= 95 %

Counts over the 4 occluded settings (Rearr-P1 / Rearr-P2 x 30 / 60 %, 32 sweeps): failed sweeps out of
32 x runs with a 95 % bootstrap interval over sweeps (the runs of a sweep stay together; 10 000 resamples,
seed 0; no interval for a count of 0), sweeps that failed at least once, runs with at least one failed sweep,
and failed sweeps for 30 %, 60 % and without occluder.

  python tools/paper/slam_failure_rate.py --check-only     # section 1: the paper's values from the existing runs
  python tools/paper/slam_failure_rate.py                  # runs/paper_final/slam_repeats/report.md, per_sweep.csv
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
RUNS = REPO / "runs"
PF = RUNS / "paper_final"
OUT = PF / "slam_repeats"
sys.path.insert(0, str(REPO / "tools"))

THR = (5.0, 10.0, 20.0)
MAIN_THR = 10.0
LOST_SHARE, SILENT_SHARE = 50.0, 95.0
SETS = [("5XXB", "Rearr-P1"), ("5XXC", "Rearr-P2")]
OCCS = [("none", ""), ("30 %", "-occ30"), ("60 %", "-occ60")]
MODES = [("loc", "ORB-SLAM3, localisation only"), ("reloc", "ORB-SLAM3, each image relocalised")]
# full SLAM was removed from the paper (orb_slam3_repeats.md, update of 24 Dec): not scored here
PROPOSED = "proposed system"
REPLACED = {("5XXC-exam-occ60", "loc"): RUNS / "slam-5XXC-exam-occ60-loc-r4",
            ("5XXC-exam-occ60", "reloc"): RUNS / "slam-5XXC-exam-occ60-reloc-r2",
            ("5XXB-exam-occ60", "reloc"): RUNS / "slam-5XXB-exam-occ60-reloc-r2"}
# section 1 table: (set, occluder) -> loc, online, reloc as printed, mean (worst)
EXPECTED = {("5XXB", "none"): ("1.70 (2.76)", "1.62 (2.69)"),
            ("5XXB", "30 %"): ("17.88 (131.92)", "1.78 (2.87)"),
            ("5XXB", "60 %"): ("3.34 (13.02)", "1.83 (2.92)"),
            ("5XXC", "none"): ("2.04 (2.22)", "2.27 (2.66)"),
            ("5XXC", "30 %"): ("2.46 (2.90)", "2.00 (2.24)"),
            ("5XXC", "60 %"): ("2.40 (2.74)", "1.81 (2.20)")}
EXPECTED_NEW = {("5XXB", "none"): ("1.55 (2.64)", "1.51 (2.62)"),
                ("5XXB", "30 %"): ("17.81 (132.06)", "1.70 (2.86)"),
                ("5XXB", "60 %"): ("3.31 (12.89)", "1.80 (2.95)"),
                ("5XXC", "none"): ("2.12 (2.57)", "2.25 (2.56)"),
                ("5XXC", "30 %"): ("2.27 (2.56)", "2.04 (2.72)"),
                ("5XXC", "60 %"): ("2.41 (2.74)", "1.95 (2.80)")}
EXPECTED_PROP_NEW = {("5XXB", "30 %"): "5.78 (8.68)", ("5XXB", "60 %"): "6.04 (9.85)",
                     ("5XXC", "30 %"): "2.97 (5.82)", ("5XXC", "60 %"): "3.45 (7.16)"}
EXPECTED_PROP = {("5XXB", "30 %"): "5.15 (7.46)", ("5XXB", "60 %"): "5.25 (8.38)",
                 ("5XXC", "30 %"): "3.53 (6.03)", ("5XXC", "60 %"): "3.86 (6.58)"}
F2ARM = ("4XXE", "Arm-F")


def split_of(code, suffix):
    return code if code == F2ARM[0] else f"{code}-exam{suffix}"


# ------------------------------------------------------------------------------------------------ existing runs
BUILD = Path("/data2/u0137815/ORB_SLAM3/Examples/RGB-D/rgbd_online")      # the build every counted run must postdate


def existing_runs(split, mode):
    """Earlier complete runs of a setting made with the current ORB-SLAM3 build (rgbd_online), on the same seq/:
    [(raw folder, scored folder)], oldest first. Complete = times.txt has one line per frame of associations.txt.
    Runs without times.txt come from an older rgbd_online and are not counted; stopped runs are not counted."""
    out = []
    for suf in ("", "-r2", "-r3", "-r4", "-r5"):
        raw = RUNS / f"slam-{split}-{mode}{suf}"
        if not (raw / "times.txt").exists():
            continue
        scored = PF / raw.name if (PF / raw.name / "slam_eval.json").exists() else raw
        a = json.load(open(scored / "slam_eval.json"))["args"]
        seq = REPO / a["seq"]
        n = sum(1 for line in open(seq / "associations.txt") if line.strip() and not line.startswith("#"))
        done = sum(1 for _ in open(raw / "times.txt"))
        if done == n and float(a["smooth"]) == 2.0 and Path(a["traj"]).parent.name == raw.name \
                and (raw / "times.txt").stat().st_mtime - 3600 > BUILD.stat().st_mtime:
            out.append((raw, scored))
    return sorted(out, key=lambda x: (x[0] / "times.txt").stat().st_mtime)


# ------------------------------------------------------------------------------------------------ reading
def shapes(folder):
    from us_analysis import sweep_metrics
    out = {}
    for p in sorted((folder / "poses").glob("*.json")):
        doc = json.load(open(p))
        m = sweep_metrics(doc, [])
        out[doc["run"]] = m["shape"] if m is not None else float("nan")
    return out


def orb_shares(seq, traj):
    have = set()
    for line in open(traj):
        v = line.split()
        if len(v) == 8 and not line.startswith("#"):
            have.add(f"{float(v[0]):.6f}")
    tot, got = {}, {}
    for t, name, _ in list(csv.reader(open(seq / "index.csv")))[1:]:
        tot[name] = tot.get(name, 0) + 1
        got[name] = got.get(name, 0) + (f"{float(t):.6f}" in have)
    return {k: 100.0 * got[k] / tot[k] for k in tot}


NEW = True        # tasks_tomorrow.md rule 5: room-503 correction and robust alignment (--old-correction: as stored)


def orb_run(folder, with_shape=True):
    """{sweep: (absolute, shape, share posed, share of images above 10 mm)} of one ORB-SLAM3 run folder."""
    j = json.load(open(folder / "slam_eval.json"))
    a = j["args"]
    if float(a["smooth"]) != 2.0:
        raise ValueError(f"{folder}/slam_eval.json: smoothing {a['smooth']} s, expected 2 s")
    if NEW:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import refit_step2 as s2
        X = np.asarray(json.load(open(s2.NEW_ORB_X))["cam_calib"], float)
        sc = s2.orb_score(folder, X, robust=True)
        share = orb_shares(REPO / a["seq"], REPO / a["traj"]) if with_shape else {}
        return {s: (v[0], v[1], share.get(s, np.nan), v[2]) for s, v in sc.items()}
    absv = {s: float(v["us_median"]) for s, v in j["sweeps"].items()}
    if not with_shape:
        return {s: (v, np.nan, np.nan, np.nan) for s, v in absv.items()}
    sh = shapes(folder)
    share = orb_shares(REPO / a["seq"], REPO / a["traj"])
    return {s: (v, sh.get(s, np.nan), share.get(s, np.nan), np.nan) for s, v in absv.items()}


def prop_run(folder, with_shape=True):
    j = json.load(open(folder / "scr_track.json"))["per_sweep"]
    raw = {s: float(v["coverage_pct"]) for s, v in j["raw"].items()}
    if NEW:                                       # the re-scored track (refit_correction.py, new-robust)
        nf = PF / "refit_correction" / "tracks" / "new-robust" / str(folder.relative_to(RUNS)).replace("/", "__")
        jn = json.load(open(nf / "scr_track.json"))["per_sweep"]
        absv = {s: float(v["us_median"]) for s, v in jn["smoothed 2 s"].items()}
        sh = shapes(nf) if with_shape else {}
    else:
        absv = {s: float(v["us_median"]) for s, v in j["smoothed 2 s"].items()}
        sh = shapes(folder) if with_shape else {}
    return {s: (v, sh.get(s, np.nan), raw.get(s, np.nan), np.nan) for s, v in absv.items()}


def fmt(v):
    return f"{np.nanmean(v):.2f} ({np.nanmax(v):.2f})"


# ------------------------------------------------------------------------------------------------ section 1
def reproduction(lines, failed):
    lines += ["## Reproduction check (section 1)", "",
              ("The paper's single runs, re-scored here: mean (worst sweep) of the absolute error, mm, 2 s smoothing"
               + (", room-503 correction and robust alignment (tasks_tomorrow.md, rule 5)." if NEW else ", stored correction.")), "",
              "| Set | Occluder | Loc. only | Each image relocalised | Proposed |",
              "|---|---|---|---|---|"]
    for code, name in SETS:
        for occ, suf in OCCS:
            split, cells = split_of(code, suf), []
            for (mode, _), exp in zip(MODES, (EXPECTED_NEW if NEW else EXPECTED)[(code, occ)]):
                folder = REPLACED.get((split, mode), PF / f"slam-{split}-{mode}")
                v = [x[0] for x in orb_run(folder, with_shape=False).values()]
                got = fmt(v)
                ok = got == exp and len(v) == 8
                if not ok:
                    failed.append(f"{name} {occ} {mode}: got {got} ({len(v)} sweeps), expected {exp}")
                cells.append(f"{got}{'' if ok else ' CHECK FAILED (expected ' + exp + ')'}<br>`{folder.relative_to(REPO)}`")
            pf = RUNS / f"track-v2map-{split}"
            v = [x[0] for x in prop_run(pf, with_shape=False).values()]
            got, exp = fmt(v), (EXPECTED_PROP_NEW if NEW else EXPECTED_PROP).get((code, occ))
            if exp is not None and got != exp:
                failed.append(f"{name} {occ} proposed: got {got}, expected {exp}")
            cells.append(f"{got}" + ("" if exp is None or got == exp else f" CHECK FAILED (expected {exp})")
                         + f"<br>`{pf.relative_to(REPO)}`")
            lines.append(f"| {name} | {occ} | " + " | ".join(cells) + " |")
    lines += ["", "The three settings whose original run stopped early use their complete replacement.", ""]


# ------------------------------------------------------------------------------------------------ repeats
def repeat_runs(split, mode, incomplete):
    """Complete, scored repeat folders of one setting, by number; the others go to `incomplete`."""
    out = []
    for f in sorted(RUNS.glob(f"slam-{split}-{mode}-rep*"), key=lambda p: int(p.name.rsplit("rep", 1)[1])):
        if (f / ".done").exists():
            d = json.load(open(f / ".done"))
        else:                                                # stopped (e.g. by the user) or still running
            n = sum(1 for _ in open(f / "times.txt")) if (f / "times.txt").exists() else 0
            a = json.load(open(PF / f"slam-{split}-{mode}" / "slam_eval.json"))["args"] \
                if (PF / f"slam-{split}-{mode}" / "slam_eval.json").exists() else None
            tot = sum(1 for line in open(REPO / a["seq"] / "associations.txt") if line.strip()) if a else "?"
            d = {"status": "STOPPED BEFORE THE END (no .done; stopped by the user or still running)", "frames": n,
                 "frames_expected": tot}
        ok = d.get("status") == "COMPLETE" and d.get("evaluate_exit_code") == 0 and (f / "slam_eval.json").exists()
        if ok:
            out.append(f)
        else:
            incomplete.append((f, d))
    return out


def bootstrap(fails, rng, n=10000):
    """fails: (units, runs) 0/1; 95 % interval of the failed share (%), resampling units with their runs."""
    k = fails.shape[0]
    idx = rng.integers(0, k, (n, k))
    share = 100.0 * fails[idx].sum((1, 2)) / (k * fails.shape[1])
    return np.percentile(share, [2.5, 97.5])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check-only", action="store_true", help="section 1 only: the paper's values from the existing runs")
    ap.add_argument("--old-correction", action="store_true",
                    help="score with the stored correction (Ref-F1) and alignment instead of room-503 + robust")
    ap.add_argument("--count-existing", action="store_true",
                    help="count the earlier complete runs of the current ORB-SLAM3 build as repeats (before rep1, ...)")
    args = ap.parse_args()
    global NEW
    NEW = not args.old_correction
    failed, lines = [], []
    reproduction(lines, failed)
    if args.check_only:
        print("\n".join(lines))
        print("CHECK FAILED: " + ("none" if not failed else f"{len(failed)}"))
        for f in failed:
            print("  " + f)
        sys.exit(1 if failed else 0)

    rows, incomplete = [], []
    settings = [(code, name, occ, suf) for code, name in SETS for occ, suf in OCCS] + [(F2ARM[0], F2ARM[1], "real arm", "")]
    for code, name, occ, suf in settings:
        split = split_of(code, suf)
        for mode, label in MODES:
            folders = [sc for _, sc in existing_runs(split, mode)] if args.count_existing else []
            folders += repeat_runs(split, mode, incomplete)
            for k, f in enumerate(folders, 1):                   # run number: existing runs first, then rep1, ...
                try:
                    res = orb_run(f)
                except ValueError as e:
                    failed.append(str(e))
                    continue
                if code != F2ARM[0] and len(res) != 8:
                    failed.append(f"{f.relative_to(REPO)}: {len(res)} sweeps, expected 8")
                for sw, (a, s, sh, p10) in res.items():
                    rows.append(dict(system=label, mode=mode, set=name, occluder=occ, run=k, folder=str(f.relative_to(REPO)), sweep=sw,
                                     absolute=a, shape=s, share=sh, share_above_10mm=p10))
        pf = RUNS / f"track-v2map-{split}"
        if pf.exists():
            for sw, (a, s, sh, p10) in prop_run(pf).items():
                rows.append(dict(system=PROPOSED, mode="track", set=name, occluder=occ, run=1, folder=pf.name, sweep=sw,
                                 absolute=a, shape=s, share=sh, share_above_10mm=p10))
    for r in rows:
        a = r["absolute"]
        for t in THR:
            r[f"failed_{t:g}mm"] = bool(np.isfinite(a) and a > t)
        r["lost"] = bool(not np.isfinite(r["share"]) or r["share"] < LOST_SHARE)
        r["silent"] = bool(r[f"failed_{MAIN_THR:g}mm"] and r["share"] >= SILENT_SHARE)

    OUT.mkdir(parents=True, exist_ok=True)
    keys = ["system", "mode", "set", "occluder", "run", "folder", "sweep", "absolute", "shape", "share",
            "share_above_10mm"] + \
           [f"failed_{t:g}mm" for t in THR] + ["lost", "silent"]
    with open(OUT / "per_sweep.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{r[k]:.2f}" if isinstance(r[k], float) else r[k]) for k in keys})

    systems = [label for _, label in MODES] + [PROPOSED]
    sel = lambda **kw: [r for r in rows if all(r[k] == v for k, v in kw.items())]     # noqa: E731

    # ---- Table 1
    lines += ["## Table 1: absolute and shape error per setting", "",
              "Absolute error: mean over the runs of the run means (mm), SD between the run means, worst sweep over "
              "all runs. Shape error: mean over the runs of the run means. n = complete runs.", "",
              "| System | Set | Occluder | n | Absolute, mean (SD) | Worst sweep | Shape |", "|---|---|---|---|---|---|---|"]
    for label in systems:
        for code, name, occ, suf in settings:
            rs = sel(system=label, set=name, occluder=occ)
            if not rs:
                continue
            runs = sorted({r["run"] for r in rs})
            am = [np.nanmean([r["absolute"] for r in rs if r["run"] == k]) for k in runs]
            sm = [np.nanmean([r["shape"] for r in rs if r["run"] == k]) for k in runs]
            sd = f"{np.std(am, ddof=1):.2f}" if len(am) > 1 else "–"
            lines.append(f"| {label} | {name} | {occ} | {len(runs)} | {np.mean(am):.2f} ({sd}) | "
                         f"{np.nanmax([r['absolute'] for r in rs]):.2f} | {np.mean(sm):.2f} |")
    lines.append("")

    # ---- Table 2
    rng = np.random.default_rng(0)
    lines += ["## Table 2: failed sweeps over the 4 occluded settings", "",
              f"Failed: absolute error above the threshold ({MAIN_THR:g} mm is the main threshold, fixed in advance). "
              f"Lost: under {LOST_SHARE:g} % of the images with a pose before smoothing (counted separately). Silent: "
              f"failed at {MAIN_THR:g} mm with at least {SILENT_SHARE:g} % of the images reported as tracked. The runs "
              "share the sweeps, so the interval resamples sweeps and keeps the runs of a sweep together "
              "(10 000 resamples, seed 0).", "",
              "| System | Threshold | Failed / sweep-runs (95 % CI) | Sweeps failed at least once | Runs with a failure "
              "| 30 % | 60 % | No occluder | Lost | Silent |", "|---|---|---|---|---|---|---|---|---|---|"]
    occ_settings = [(name, occ) for _, name in SETS for occ in ("30 %", "60 %")]
    for label in systems:
        rs = [r for r in rows if r["system"] == label and (r["set"], r["occluder"]) in occ_settings]
        if not rs:
            continue
        runs = sorted({r["run"] for r in rs})
        units = sorted({(r["set"], r["occluder"], r["sweep"]) for r in rs})
        nr = {(r["set"], r["occluder"]): len({x["run"] for x in rs if (x["set"], x["occluder"]) == (r["set"], r["occluder"])})
              for r in rs}
        for t in THR:
            key = f"failed_{t:g}mm"
            if len(set(nr.values())) == 1:
                M = np.zeros((len(units), len(runs)))
                for r in rs:
                    M[units.index((r["set"], r["occluder"], r["sweep"])), runs.index(r["run"])] = r[key]
                nf = int(M.sum())
                ci = "" if nf == 0 else " ({:.1f}–{:.1f} %)".format(*bootstrap(M, rng))
            else:
                nf, ci = sum(r[key] for r in rs), " (runs differ between settings: no interval)"
            once = len({(r["set"], r["occluder"], r["sweep"]) for r in rs if r[key]})
            runf = len({(r["set"], r["occluder"], r["run"]) for r in rs if r[key]})
            nrun = len({(r["set"], r["occluder"], r["run"]) for r in rs})
            per = []
            for occ in ("30 %", "60 %", "none"):
                q = [r for r in rows if r["system"] == label and r["occluder"] == occ and r["set"] in dict(SETS).values()]
                per.append(f"{sum(r[key] for r in q)} / {len(q)}" if q else "–")
            lost = sum(r["lost"] for r in rs)
            silent = sum(r["silent"] for r in rs) if t == MAIN_THR else "–"
            lines.append(f"| {label} | {t:g} mm{' (main)' if t == MAIN_THR else ''} | {nf} / {len(rs)} "
                         f"({100 * nf / len(rs):.1f} %){ci} | {once} / {len(units)} | {runf} / {nrun} | "
                         + " | ".join(per) + f" | {lost} / {len(rs)} | {silent} |")
    arm = [r for r in rows if r["set"] == F2ARM[1]]
    if arm:
        lines += ["", f"F2-arm (real arm in view, block E), failed at {MAIN_THR:g} mm:"]
        for label in systems:
            q = [r for r in arm if r["system"] == label]
            if q:
                lines.append(f"- {label}: {sum(r[f'failed_{MAIN_THR:g}mm'] for r in q)} / {len(q)} sweep-runs "
                             f"({len({r['run'] for r in q})} runs)")
    lines.append("")

    # ---- Table 3
    lines += [f"## Table 3: every failed sweep (absolute error above {MAIN_THR:g} mm)", "",
              "| System | Set | Occluder | Run | Sweep | Absolute | Shape | Share posed | Silent |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r[f"failed_{MAIN_THR:g}mm"]:
            lines.append(f"| {r['system']} | {r['set']} | {r['occluder']} | {r['run']} | {r['sweep']} | "
                         f"{r['absolute']:.2f} | {r['shape']:.2f} | {r['share']:.1f} % | {'yes' if r['silent'] else 'no'} |")
    nlost = [r for r in rows if r["lost"]]
    lines += ["", f"Lost sweeps (under {LOST_SHARE:g} % posed): " +
              ("none" if not nlost else "; ".join(f"{r['system']} {r['set']} {r['occluder']} run {r['run']} {r['sweep']} "
                                                  f"({r['share']:.1f} %)" for r in nlost)), ""]

    # ---- incomplete runs
    lines += ["## Largest share of images above 10 mm in a sweep, per ORB-SLAM3 run", "",
              "The median of a sweep can hide a partial failure; this is the largest share over the sweeps of each run.", "",
              "| Set | Occluder | Mode | Run | folder | largest share above 10 mm | its sweep |", "|---|---|---|---|---|---|---|"]
    for key in dict.fromkeys((r["set"], r["occluder"], r["system"], r["run"], r["folder"]) for r in rows if r["system"] != PROPOSED):
        v = [r for r in rows if (r["set"], r["occluder"], r["system"], r["run"], r["folder"]) == key
             and np.isfinite(r.get("share_above_10mm", np.nan))]
        if v:
            top = max(v, key=lambda r: r["share_above_10mm"])
            lines.append(f"| {key[0]} | {key[1]} | {key[2]} | {key[3]} | `{key[4]}` | {top['share_above_10mm']:.0f} % | {top['sweep']} |")
    lines += ["", "## Incomplete runs and their replacements", ""]
    if not incomplete:
        lines.append("none")
    for f, d in incomplete:
        lines.append(f"- `{f.relative_to(REPO)}`: {d.get('status')}, {d.get('frames', '?')} / "
                     f"{d.get('frames_expected', '?')} frames, exit {d.get('exit_code', '?')}"
                     + (f", evaluate exit {d['evaluate_exit_code']}" if 'evaluate_exit_code' in d else "")
                     + ". Replaced by the next run number of the same setting.")
    used = sorted({r["folder"] for r in rows if r["system"] != PROPOSED})
    lines += ["", f"Complete, scored ORB-SLAM3 runs counted: {len(used)}"
              + (" (earlier runs of the current build included: --count-existing)" if args.count_existing else
                 " (new repeat runs only)") + ": " + ", ".join(f"`{u}`" for u in used) + ".",
              "The proposed system has one run per setting: `scr_anchor.py track` has no seed option and samples "
              "RANSAC with a fixed seed per image row, so a repeat gives the same result (orb_slam3_repeats.md, "
              "section 3: question to the user).", ""]
    head = ["# ORB-SLAM3 repeats under occlusion: failure rate (tools/paper/slam_failure_rate.py)", "",
            "CHECK FAILED: " + ("none" if not failed else str(len(failed))), ""]
    head += [f"- {f}" for f in failed] + ([""] if failed else [])
    (OUT / "report.md").write_text("\n".join(head + lines) + "\n")
    print("\n".join(head + lines))
    print(f"\nwritten: {OUT / 'report.md'}, {OUT / 'per_sweep.csv'} ({len(rows)} sweep results)")


if __name__ == "__main__":
    main()
