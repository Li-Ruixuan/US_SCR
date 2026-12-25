"""
tasks_tomorrow.md, task 2: inlier-gate sensitivity. The sweeps of the paper's main results are localised again with
the existing networks and the gate at 0 (no training, no mapping; the gate inside self-mapping is not touched), every
pose stored with its inlier count. Then the gate is applied BEFORE the smoothing (as in the system), the poses are moved
to the room-503 correction and the robust alignment, and scored as in report_step2.md.

Commands (GPU for `track`; nothing else may run while ORB-SLAM3 runs):
  python tools/paper/gate_sensitivity.py test     # one sweep, prints the time per image and the expected total
  python tools/paper/gate_sensitivity.py track    # all tracks, one after the other (restartable: finished ones skipped)
  python tools/paper/gate_sensitivity.py score    # gates 0 / 200 / 400 / 600, check against report_step2.md section B
  -> runs/paper_final/gate_sensitivity/tracks/<track>/poses.npz (gate 0), runs/paper_final/gate_sensitivity.md
"""

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refit_correction as rc  # noqa: E402
import refit_step2 as s2  # noqa: E402

REPO = rc.REPO
R = REPO / "runs"
BASE = R / "paper_final" / "gate_sensitivity"
TR = BASE / "tracks"
OUTMD = R / "paper_final" / "gate_sensitivity.md"
PY = sys.executable
GATES = [0, 200, 400, 600]
TOL = 0.05                                       # largest allowed difference of a set mean at gate 400 (mm)

# (set, scan, track folders); a set of two folders is merged (Rearr-F2 = 4XXC + 4XXD)
SETS = [
    ("Ref-F1", "exam-view", ["repro/track-v2map-3XX"]),
    ("Ref-P", "exam-view", ["track-v2map-5XXA-exam"]),
    ("Rearr-P1", "exam-view", ["track-v2map-5XXB-exam"]),
    ("Rearr-P2", "exam-view", ["track-v2map-5XXC-exam"]),
    ("Arm-P", "exam-view", ["track-v2map-5XXD-exam"]),
    ("Empty-P", "exam-view", ["track-v2map-5XXE-exam"]),
    ("Ref-F2", "generic", ["track-v2map-4XXA"]),
    ("Rearr-F1", "generic", ["track-v2map-4XXB"]),
    ("Rearr-F2", "generic", ["track-v2map-4XXC", "track-v2map-4XXD"]),
    ("Arm-F", "generic", ["track-v2map-4XXE"]),
    ("Ref-P", "generic", ["track-v2map-5XXA-generic"]),
    ("Rearr-P1", "generic", ["track-v2map-5XXB-generic"]),
    ("Rearr-P2", "generic", ["track-v2map-5XXC-generic"]),
    ("Arm-P", "generic", ["track-v2map-5XXD-generic"]),
    ("Empty-P", "generic", ["track-v2map-5XXE-generic"]),
    ("Rearr-P1, 30 %", "exam-view", ["track-v2map-5XXB-exam-occ30"]),
    ("Rearr-P1, 60 %", "exam-view", ["track-v2map-5XXB-exam-occ60"]),
    ("Rearr-P2, 30 %", "exam-view", ["track-v2map-5XXC-exam-occ30"]),
    ("Rearr-P2, 60 %", "exam-view", ["track-v2map-5XXC-exam-occ60"]),
    ("Rearr-P2 with Rearr-P1's generic map", "outdated", ["track-v2map-5XXC-oldB"]),
]
FOLDERS = list(dict.fromkeys(f for _, _, fs in SETS for f in fs))


def out_of(folder):
    return TR / folder.replace("/", "__")


def track_cmd(folder, out, test_runs=None):
    """The stored track's own command, with the gate at 0 and a new output folder (no exports: scored later)."""
    a = rc.track_args(folder)
    cmd = [PY, "scr_anchor.py", "track", "--ckpt", a["ckpt"], "--test-root", a["test_root"], "--every", str(a["every"]),
           "--gate", "0", "--windows", "2", "--calib", a["calib"], "--export-window", "0", "--out", str(out)]
    if a.get("cam_calib"):
        cmd += ["--cam-calib", a["cam_calib"]]
    runs = test_runs or a.get("test_runs")
    if runs:
        cmd += ["--test-runs", *runs]
    if a.get("weighted"):
        cmd += ["--weighted"]
    if a.get("occlude", 0) > 0:
        cmd += ["--occlude", str(a["occlude"]), "--occlude-dur", str(a["occlude_dur"]), "--occlude-period",
                str(a["occlude_period"]), "--occlude-depth", str(a["occlude_depth"])]
    return cmd


def n_images(folder):
    z = np.load(R / folder / "poses.npz")
    return sum(len(z[k]) for k in z.files if k.endswith("_rows"))


def orb_running():
    return subprocess.run(["pgrep", "-f", "rgbd_online|slam_repeats"], capture_output=True).returncode == 0


def cmd_test():
    if orb_running():
        sys.exit("ORB-SLAM3 is running: stop it first (rule 4)")
    folder = "track-v2map-5XXB-exam"
    a = rc.track_args(folder)
    sw = sorted(json.load(open(R / folder / "scr_track.json"))["per_sweep"]["raw"])[0]
    out = BASE / "test"
    if out.exists():
        shutil.rmtree(out)
    n = len(np.load(R / folder / "poses.npz")[f"{sw}_rows"])
    t0 = time.time()
    subprocess.run(track_cmd(folder, out, [sw]), cwd=REPO, check=True)
    dt = time.time() - t0
    total = sum(n_images(f) for f in FOLDERS)
    print(f"\ntest: {folder} {sw}, {n} images in {dt:.0f} s ({dt / n * 1000:.0f} ms per image incl. start-up)")
    print(f"all {len(FOLDERS)} tracks: {total} images, expected about {total * dt / n / 3600:.1f} h")


def cmd_track():
    if orb_running():
        sys.exit("ORB-SLAM3 is running: stop it first (rule 4)")
    todo = [f for f in FOLDERS if not (out_of(f) / "poses.npz").exists()]
    print(f"{len(FOLDERS) - len(todo)} of {len(FOLDERS)} tracks done; {len(todo)} to go")
    for f in tqdm(todo, desc="tracks", unit="track", file=sys.stdout):
        out = out_of(f)
        out.mkdir(parents=True, exist_ok=True)
        with open(out / "track.log", "w") as log:
            cmd = track_cmd(f, out)
            log.write("$ " + " ".join(cmd) + "\n")
            log.flush()
            p = subprocess.run(cmd, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
        if p.returncode != 0 or not (out / "poses.npz").exists():
            (out / "poses.npz").unlink(missing_ok=True)
            sys.exit(f"track failed: {f} (see {out / 'track.log'})")
        tqdm.write(f"done: {f}")


def score_gate(folder, gate, Xn):
    """Gate the gate-0 poses (before smoothing), move them to the room-503 correction + robust alignment, score through
    `scr_anchor.py track` from the cache. -> (abs per sweep, shape per sweep, pass share, no pose after smoothing)."""
    from us_analysis import sweep_metrics
    A_old, Ar, _ = s2.map_fit(rc.network_map(folder), Xn)
    D = Ar @ np.linalg.inv(A_old)
    z = np.load(out_of(folder) / "poses.npz")
    tmp = BASE / "scored" / f"gate{gate}" / folder.replace("/", "__")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    arrs, n_all, n_pass, n_none = {}, 0, 0, 0
    for k in z.files:
        if k.endswith("_T"):
            T, inl = z[k].copy(), z[k[:-2] + "_inl"]
            n_none += int((~np.isfinite(T[:, 0, 0])).sum())          # the solver gave no pose (gate 0)
            T[inl < gate] = np.nan
            n_all += len(T)
            n_pass += int(np.isfinite(T[:, 0, 0]).sum())
            arrs[k] = np.einsum("ij,njk->nik", D, T)
        else:
            arrs[k] = z[k]
    np.savez_compressed(tmp / "poses.npz", **arrs)
    shutil.copy(out_of(folder) / "poses.json", tmp / "poses.json")
    json.dump({"cam_calib": Xn.tolist()}, open(tmp / "map.json", "w"))
    a = rc.track_args(folder)
    cmd = [PY, "scr_anchor.py", "track", "--ckpt", a["ckpt"], "--test-root", a["test_root"], "--every", str(a["every"]),
           "--gate", str(gate), "--windows", "2", "--calib", a["calib"], "--cam-calib", str(tmp / "map.json"),
           "--export-window", "2", "--out", str(tmp)]
    if a.get("test_runs"):
        cmd += ["--test-runs", *a["test_runs"]]
    if a.get("occlude", 0) > 0:
        cmd += ["--occlude", str(a["occlude"]), "--occlude-dur", str(a["occlude_dur"]), "--occlude-period",
                str(a["occlude_period"]), "--occlude-depth", str(a["occlude_depth"])]
    p = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    (tmp / "score.log").write_text(p.stdout + p.stderr)
    if p.returncode != 0:
        sys.exit(f"scoring failed: {folder} gate {gate} (see {tmp / 'score.log'})")
    ps = json.load(open(tmp / "scr_track.json"))["per_sweep"]["smoothed 2 s"]
    sh = {}
    for f in sorted((tmp / "poses").glob("fold0_*_scr-track.json")):
        doc = json.load(open(f))
        m = sweep_metrics(doc, [])
        sh[doc["run"]] = m["shape"] if m else np.nan
    absd = {k: v["us_median"] for k, v in ps.items()}
    nopose = float(np.mean([100 - v["coverage_pct"] for v in ps.values()]))
    return absd, sh, 100 * n_pass / n_all, nopose, n_none, n_all


def cmd_score():
    missing = [f for f in FOLDERS if not (out_of(f) / "poses.npz").exists()]
    if missing:
        sys.exit(f"not tracked yet: {missing}")
    Xn = np.asarray(json.load(open(rc.OUT / "correction.json"))["X_new"], float)
    res = {}
    for f in tqdm(FOLDERS, desc="score", file=sys.stdout):
        for g in GATES:
            res[(f, g)] = score_gate(f, g, Xn)
    # check: gate 400 against report_step2.md section B (the stored rescore, same correction and alignment)
    L, failed, worst = [], [], 0.0
    for name, scan, fs in SETS:
        new = [v for f in fs for v in res[(f, 400)][0].values()]
        ref = [v for f in fs for v in rc.read_track(rc.OUT / "tracks" / "new-robust" / f.replace("/", "__"))[0]["smoothed 2 s"].values()]
        d = abs(np.nanmean(new) - np.nanmean(ref))
        worst = max(worst, d)
        if d > TOL:
            failed.append(f"{name} {scan}: gate 400 gives {np.nanmean(new):.4f}, report_step2.md {np.nanmean(ref):.4f}")
    L += ["# Inlier-gate sensitivity (tools/paper/gate_sensitivity.py)", "",
          "Sweeps localised again with the existing networks and the gate at 0 (no training, no mapping; the gate "
          "inside self-mapping unchanged); gate applied before the smoothing; room-503 correction and robust alignment.", "",
          f"**Check (gate 400 against `report_step2.md` section B):** largest difference of a set mean {worst:.4f} mm "
          f"(limit {TOL} mm). " + ("CHECK FAILED: " + "; ".join(failed) if failed else "CHECK FAILED: none."), ""]
    if failed:
        OUTMD.write_text("\n".join(L) + "\n")
        print("\n".join(L))
        sys.exit("CHECK FAILED: stopped (see the report)")
    L += ["## Summary: absolute error (mean over sweeps), mm", "", "| Set | Scan | no gate | 200 | 400 | 600 |",
          "|---|---|---|---|---|---|"]
    for name, scan, fs in SETS:
        cells = [f"{np.nanmean([v for f in fs for v in res[(f, g)][0].values()]):.2f}" for g in GATES]
        L.append(f"| {name} | {scan} | " + " | ".join(cells) + " |")
    L += ["", "## Per set and gate", "",
          "Absolute and shape error: mean ± SD over sweeps, worst sweep; images passing the gate (before smoothing); "
          "images without a pose after the smoothing; images for which the solver gave no pose at all (gate 0).", "",
          "| Set | Scan | Gate | absolute | worst | shape | pass the gate | no pose after smoothing | no pose from the solver |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, scan, fs in SETS:
        for g in GATES:
            a = [v for f in fs for v in res[(f, g)][0].values()]
            s = [v for f in fs for v in res[(f, g)][1].values()]
            A, S = s2.stats(a), s2.stats(s)
            npass = np.mean([res[(f, g)][2] for f in fs])
            nop = np.mean([res[(f, g)][3] for f in fs])
            none = sum(res[(f, g)][4] for f in fs)
            tot = sum(res[(f, g)][5] for f in fs)
            L.append(f"| {name} | {scan} | {g if g else 'none'} | {s2.f2(A[0])} ± {s2.f2(A[1])} | {s2.f2(A[2])} | "
                     f"{s2.f2(S[0])} ± {s2.f2(S[1])} | {npass:.1f} % | {nop:.1f} % | {none} of {tot} |")
    OUTMD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    print(f"\nwritten: {OUTMD}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["test", "track", "score"])
    a = ap.parse_args()
    {"test": cmd_test, "track": cmd_track, "score": cmd_score}[a.step]()


if __name__ == "__main__":
    main()
