"""
orb_slam3_repeats.md, section 2: repeated ORB-SLAM3 runs with the settings of the paper's runs, one at a time.

Every run takes its command from the existing run of the same setting (the template, as make_b4.py): the same
exported sequence (seq/, camera.yaml, associations.txt), rgbd_online mode and number of room-scan frames; then
slam_baseline.py evaluate --smooth 2 with the arguments of the template's re-scored slam_eval.json, and
us_analysis.py shape. Only the output folder changes: runs/slam-<setting>-<mode>-rep<k>.

  block A  localisation only, Rearr-P1 / Rearr-P2, 30 % and 60 %          (needed)
  block B  localisation only, Rearr-P1 / Rearr-P2, no occluder             (needed)
  block C  each image relocalised, Rearr-P1 / Rearr-P2, 30 % and 60 %    (needed)
  block D  each image relocalised, no occluder                             (optional)
  block E  localisation only, Arm-F (real arm in view)                     (optional)
Full SLAM is no longer run (orb_slam3_repeats.md, update of 24 Dec); its existing runs are kept.

A run is COMPLETE when times.txt has one line per frame of associations.txt and ends at its last timestamp.
Otherwise it is INCOMPLETE: the folder is kept, marked in .done, and one replacement run with the next number is
made, until --reps complete runs exist. A folder without .done (interrupted, e.g. Ctrl-C) is marked INTERRUPTED
and replaced the same way. Folders with .done are skipped, so the runner can be restarted. Nothing is overwritten.

Before the first run it checks: the reproduction of the paper's values (slam_failure_rate.py --check-only), the
ORB-SLAM3 commit, the relocalisation patch, the build newer than the patch, the settings in camera.yaml, the
viewer off, the free disk space and that no other heavy job runs (load average, GPU processes).

  python tools/paper/slam_repeats.py --block A --dry-run          # commands and folders only, runs nothing
  python tools/paper/slam_repeats.py --block A                    # the runs, one after the other
  touch runs/paper_final/slam_repeats/STOP                        # stop after the current run (no run is lost)
"""

import argparse
import csv
import datetime
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slam_failure_rate import existing_runs  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
RUNS = REPO / "runs"
PF = RUNS / "paper_final"
ORB = Path("/data2/u0137815/ORB_SLAM3")
EXE, VOC = ORB / "Examples/RGB-D/rgbd_online", ORB / "Vocabulary/ORBvoc.txt"
PY_EVAL = "/data2/u0137815/conda/envs/usrgbd/bin/python"          # as runs/paper_final/b4_orbslam.sh
COMMIT = "4452a3c"
SETTINGS = {"ORBextractor.nFeatures": "1250", "ORBextractor.nLevels": "8", "ORBextractor.scaleFactor": "1.2"}
RGBD_MODE = {"loc": "localize", "online": "slam", "reloc": "reloc"}
OCC = ["5XXB-exam-occ30", "5XXB-exam-occ60", "5XXC-exam-occ30", "5XXC-exam-occ60"]
NONE = ["5XXB-exam", "5XXC-exam"]
BLOCKS = {"A": [(s, "loc") for s in OCC],
          "B": [(s, "loc") for s in NONE],
          "C": [(s, "reloc") for s in OCC],
          "D": [(s, "reloc") for s in NONE],
          "E": [("4XXE", "loc")]}
# the paper's runs of these settings stopped early; their complete replacements are the templates
REPLACED = {("5XXC-exam-occ60", "loc"): "slam-5XXC-exam-occ60-loc-r4",
            ("5XXC-exam-occ60", "reloc"): "slam-5XXC-exam-occ60-reloc-r2",
            ("5XXB-exam-occ60", "reloc"): "slam-5XXB-exam-occ60-reloc-r2"}
MIN_FREE_GB = 20
STOP = RUNS / "paper_final" / "slam_repeats" / "STOP"    # touch this file to stop after the current run
MIN_PER_RUN = {"loc": 22.0, "reloc": 28.0, "online": 22.0}   # measured on the earlier runs (slower than real time):
                                                             # localisation 20-23 min, relocalisation 20-35 min
MAX_LOAD_PER_CORE = 0.25                            # 1-min load average above 25 % of the cores = another heavy job
EXTRA_RUNS = 5                                       # at most this many replacement runs per setting


def q(x):
    return shlex.quote(str(x))


def template(split, mode):
    """(template folder of the paper's run, its evaluate arguments)."""
    name = REPLACED.get((split, mode), f"slam-{split}-{mode}")
    ev = (PF / name / "slam_eval.json") if (PF / name / "slam_eval.json").exists() else RUNS / name / "slam_eval.json"
    a = json.load(open(ev))["args"]
    if float(a["smooth"]) != 2.0:
        raise SystemExit(f"{ev}: smoothing {a['smooth']} s, expected 2 s")
    return name, ev, a


def sequence(a):
    seq = REPO / a["seq"]
    rows = list(csv.reader(open(seq / "index.csv")))[1:]
    n_map = 0
    for _, name, _ in rows:
        if not name.startswith("room-"):
            break
        n_map += 1
    if n_map == 0 or any(r[1].startswith("room-") for r in rows[n_map:]):
        raise SystemExit(f"{seq}/index.csv: room-scan rows are not all at the start")
    assoc = [line.split() for line in open(seq / "associations.txt") if line.strip() and not line.startswith("#")]
    return seq, n_map, len(assoc), float(assoc[0][0]), float(assoc[-1][0])


def commands(split, mode, out):
    name, ev, a = template(split, mode)
    seq, n_map, n, t0, t1 = sequence(a)
    orb = [str(EXE), str(VOC), str(seq / "camera.yaml"), str(seq), str(seq / "associations.txt"), str(out),
           RGBD_MODE[mode], str(n_map)]
    evl = [PY_EVAL, "tools/slam_baseline.py", "evaluate", "--root", a["root"], "--scan-runs", *a["scan_runs"]]
    if a.get("runs"):
        evl += ["--runs", *a["runs"]]
    evl += ["--seq", a["seq"], "--traj", f"{out.relative_to(REPO)}/online.txt"]
    if a.get("cam_calib_from"):
        evl += ["--cam-calib-from", a["cam_calib_from"]]
    if a.get("no_cam_calib"):
        evl += ["--no-cam-calib"]
    evl += ["--smooth", "2", "--source", a["source"], "--calib", a["calib"], "--hand-eye", a["hand_eye"],
            "--out", str(out.relative_to(REPO))]
    return dict(template=name, template_eval=str(ev.relative_to(REPO)), seq=seq, n_map=n_map, n=n, t0=t0, t1=t1,
                orb=orb, evaluate=evl)


def status(folder):
    p = folder / ".done"
    if p.exists():
        return json.load(open(p)).get("status", "?")
    return "INTERRUPTED" if folder.exists() else None


def plan_setting(split, mode, reps, count_existing):
    """Folders still to run for one setting, in order, until `reps` complete runs exist (earlier runs of the current
    build included with --count-existing; replacements of incomplete runs included). Returns (todo, have, last k)."""
    have = len(existing_runs(split, mode)) if count_existing else 0
    complete, k, todo = have, 0, []
    while complete < reps and k < reps + EXTRA_RUNS:
        k += 1
        f = RUNS / f"slam-{split}-{mode}-rep{k}"
        st = status(f)
        if st == "COMPLETE":
            complete += 1
        elif st is None:
            todo.append(f)
            complete += 1                            # planned; a failure adds a replacement when it happens
        elif st == "INTERRUPTED" and not (f / ".done").exists():
            todo.append(("mark", f, st))             # kept and marked; the next number replaces it
        # INCOMPLETE or a marked INTERRUPTED folder: the next number replaces it
    return todo, have, k


def settings_of(blocks):
    return [(b, split, mode) for b in blocks for split, mode in BLOCKS[b]]


def check_setup(ck, blocks, dry):
    say = ck.append
    say(f"ORB-SLAM3: {ORB}")
    head = subprocess.run(["git", "-C", str(ORB), "log", "-1", "--format=%h %ad"], capture_output=True, text=True)
    say(f"  commit {head.stdout.strip()} (expected {COMMIT})")
    ok = head.stdout.startswith(COMMIT)
    diff = subprocess.run(["git", "-C", str(ORB), "diff", "src/Tracking.cc"], capture_output=True, text=True).stdout
    patch = "if(mState==LOST || mState==RECENTLY_LOST)" in diff
    say(f"  relocalisation patch in src/Tracking.cc: {'active' if patch else 'MISSING'}")
    lib = ORB / "lib/libORB_SLAM3.so"
    newer = lib.exists() and lib.stat().st_mtime > (ORB / "src/Tracking.cc").stat().st_mtime
    say(f"  libORB_SLAM3.so built after the patch: {newer}")
    src = (ORB / "Examples/RGB-D/rgbd_online.cc").read_text()
    viewer_off = "ORB_SLAM3::System::RGBD, false" in src
    say(f"  rgbd_online: {EXE.exists() and 'built' or 'MISSING'}, viewer off: {viewer_off}, vocabulary: {VOC.exists()}")
    ok &= patch and newer and viewer_off and EXE.exists() and VOC.exists()
    seqs = {}
    for b in blocks:
        for split, mode in BLOCKS[b]:
            c = commands(split, mode, RUNS / "x")
            seqs[c["seq"]] = c
    for seq, c in seqs.items():
        y = {}
        for line in open(seq / "camera.yaml"):
            k = line.split(":")[0].strip()
            if k in SETTINGS:
                y[k] = line.split(":", 1)[1].strip()
        good = y == SETTINGS
        ok &= good
        say(f"  {seq.relative_to(REPO)}: {c['t1'] - c['t0']:.1f} s, {c['n']} frames, {c['n_map']} room-scan frames, "
            f"RGB-D, {y.get('ORBextractor.nFeatures')} features, {y.get('ORBextractor.nLevels')} levels, "
            f"scale {y.get('ORBextractor.scaleFactor')}{'' if good else '  <- CHECK FAILED'}")
    free = shutil.disk_usage(RUNS).free / 1e9
    say(f"free disk space on {RUNS}: {free:.0f} GB (a run writes about 20 MB; the seq/ folders are reused)")
    ok &= free > MIN_FREE_GB
    load = os.getloadavg()[0]
    max_load = MAX_LOAD_PER_CORE * (os.cpu_count() or 1)
    gpu = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,process_name", "--format=csv,noheader"],
                         capture_output=True, text=True).stdout.strip()
    say(f"load average (1 min) {load:.1f} of {os.cpu_count()} cores (limit {max_load:.0f}); GPU compute processes: "
        f"{gpu or 'none'}")
    if not dry and (load > max_load or gpu):
        top = subprocess.run(["ps", "-eo", "pcpu,args", "--sort=-pcpu"], capture_output=True, text=True).stdout
        say(f"  CHECK FAILED: another heavy job seems to run (rule 5: load <= {max_load:.0f}, no GPU job). Busiest:")
        for line in top.splitlines()[1:6]:
            say("    " + line[:120])
        ok = False
    return ok


def run_one(f, split, mode, bar_pos):
    c = commands(split, mode, f)
    f.mkdir(parents=True)
    t_start = time.time()
    started = datetime.datetime.now().isoformat(timespec="seconds")
    with open(f / "orbslam.log", "w") as log:
        log.write("$ " + " ".join(q(x) for x in c["orb"]) + "\n")
        log.flush()
        p = subprocess.Popen(c["orb"], stdout=log, stderr=subprocess.STDOUT, cwd=REPO)
        bar = tqdm(total=c["n"], desc=f"  {f.name}", unit="frame", position=bar_pos, leave=False, file=sys.stdout)
        while p.poll() is None:
            time.sleep(5)
            try:
                with open(f / "times.txt") as fh:
                    bar.n = sum(1 for _ in fh)
                bar.refresh()
            except FileNotFoundError:
                pass
        bar.close()
    rc = p.returncode
    lines = [line.split() for line in open(f / "times.txt")] if (f / "times.txt").exists() else []
    complete = len(lines) == c["n"] and abs(float(lines[-1][0]) - c["t1"]) < 1e-3
    done = dict(status="COMPLETE" if complete else "INCOMPLETE", started=started,
                finished=datetime.datetime.now().isoformat(timespec="seconds"),
                minutes=round((time.time() - t_start) / 60, 1), exit_code=rc, frames=len(lines), frames_expected=c["n"],
                last_t=float(lines[-1][0]) if lines else None, end_t=c["t1"], template=c["template"],
                command=" ".join(q(x) for x in c["orb"]))
    if complete:
        for key, cmd, logname in (("evaluate", c["evaluate"], "evaluate.log"), ("shape", None, "shape.log")):
            if key == "shape":                       # the exports exist only after evaluate
                cmd = [PY_EVAL, "tools/us_analysis.py", "shape", "--json",
                       *sorted(str(x.relative_to(REPO)) for x in (f / "poses").glob("*.json")),
                       "--out", str((f / "shape.md").relative_to(REPO))]
            with open(f / logname, "w") as log:
                log.write("$ " + " ".join(q(x) for x in cmd) + "\n")
                log.flush()
                done[f"{key}_exit_code"] = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=REPO).returncode
            done[f"{key}_command"] = " ".join(q(x) for x in cmd)
    json.dump(done, open(f / ".done", "w"), indent=1)
    return done


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--block", nargs="+", required=True, choices=sorted(BLOCKS))
    ap.add_argument("--reps", type=int, default=5, help="complete runs per setting")
    ap.add_argument("--count-existing", action="store_true",
                    help="count the earlier complete runs of the current ORB-SLAM3 build towards --reps")
    ap.add_argument("--dry-run", action="store_true", help="print the checks, commands and folders; run nothing")
    args = ap.parse_args()
    os.chdir(REPO)

    info = []
    ok = check_setup(info, args.block, args.dry_run)
    print("\n".join(info))
    chk = subprocess.run([sys.executable, str(REPO / "tools/paper/slam_failure_rate.py"), "--check-only"],
                         capture_output=True, text=True, cwd=REPO)
    print("\nreproduction check (slam_failure_rate.py --check-only):")
    print("\n".join("  " + x for x in chk.stdout.strip().splitlines()[-16:]))
    ok &= chk.returncode == 0
    if not ok:
        print("\nCHECK FAILED: nothing is run (see above).")
        sys.exit(1)

    print("\nExisting runs of the paper (templates) and their commands:")
    for b in args.block:
        for split, mode in BLOCKS[b]:
            c = commands(split, mode, RUNS / f"slam-{split}-{mode}-rep1")
            print(f"  [{b}] {split} {mode}: template runs/{c['template']} (scored: {c['template_eval']})")
    print("\nPlan (" + ("earlier complete runs of the current build count: --count-existing" if args.count_existing
                         else "new runs only") + f", {args.reps} runs per setting):")
    todo = []
    for b, split, mode in settings_of(args.block):
        t, have, k = plan_setting(split, mode, args.reps, args.count_existing)
        old = ", ".join(r.name for r, _ in existing_runs(split, mode)) if args.count_existing else ""
        n_new = sum(isinstance(x, Path) for x in t)
        print(f"  [{b}] {split} {mode}: {have} earlier" + (f" ({old})" if old else "") + f", {n_new} new")
        todo += [(b, split, mode, x) for x in t]
    fresh = [t for t in todo if isinstance(t[3], Path)]
    hours = sum(MIN_PER_RUN[m] for _, _, m, _ in fresh) / 60
    print(f"  {len(fresh)} new runs, about {hours:.1f} h (22 min per localisation run, 28 min per relocalisation run, "
          "measured on the earlier runs). Order: one run per setting in turn, so a stop leaves the settings balanced.")

    for b, split, mode, f in todo:
        if not isinstance(f, Path):
            print(f"  will mark {f[1].name}: {f[2]} (kept, replaced by the next number)")
            continue
        c = commands(split, mode, f)
        print(f"\n[{b}] {f.relative_to(REPO)}  <- runs/{c['template']} (mode {RGBD_MODE[mode]}, N_MAP {c['n_map']}, "
              f"{c['n']} frames)")
        print("  $ " + " ".join(q(x) for x in c["orb"]))
        print("  $ " + " ".join(q(x) for x in c["evaluate"]))
        print(f"  $ {PY_EVAL} tools/us_analysis.py shape --json {f.relative_to(REPO)}/poses/*.json "
              f"--out {f.relative_to(REPO)}/shape.md")
    if args.dry_run:
        print("\n--dry-run: nothing was run.")
        return

    total = tqdm(total=len(fresh), desc="runs", unit="run", position=0, file=sys.stdout)
    while True:                                      # round robin: one run per setting in turn
        progressed = False
        for b, split, mode in settings_of(args.block):
            t, _, _ = plan_setting(split, mode, args.reps, args.count_existing)
            if not t:
                continue
            progressed = True
            f = t[0]
            if not isinstance(f, Path):
                _, folder, st = f
                json.dump(dict(status=st, note="folder found without .done at restart; kept, not scored"),
                          open(folder / ".done", "w"), indent=1)
                tqdm.write(f"marked {folder.name}: {st}; the next number replaces it")
                continue
            if STOP.exists():                        # clean stop between runs: nothing is lost
                STOP.unlink()
                tqdm.write(f"{STOP.name} found: stopped after the last complete run; restart with the same command")
                total.close()
                return
            d = run_one(f, split, mode, 1)
            extra = "" if d["status"] == "COMPLETE" else " -> a replacement run follows"
            tqdm.write(f"{d['finished']} {d['status']} {f.name}: {d['frames']} / {d['frames_expected']} frames, "
                       f"exit {d['exit_code']}, {d['minutes']} min"
                       + (f", evaluate exit {d.get('evaluate_exit_code')}, shape exit {d.get('shape_exit_code')}"
                          if d["status"] == "COMPLETE" else "") + extra)
            total.update(1)
            if d["status"] != "COMPLETE":
                total.total += 1
                total.refresh()
        if not progressed:
            break
    total.close()
    print("\nnext: python tools/paper/slam_failure_rate.py" + (" --count-existing" if args.count_existing else ""))


if __name__ == "__main__":
    main()
