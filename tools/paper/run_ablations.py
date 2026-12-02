"""
F1-test ablations of the supplement (tab:s_ablation, rows 20 / 40 / 80 epochs, geometric augmentation,
full-resolution input): rerun_plan.md, section H.2.

Each variant is the final self-mapped F1-test model (runs/repro/v2map-3XX/config.json) with ONE change. For
each variant, three steps, one after the other, with the Python that runs this script:
  1. scr_anchor.py train   -> runs/abl-3XX-<name>/
  2. scr_anchor.py track   -> runs/track-abl-3XX-<name>/   (same arguments as runs/repro/track-v2map-3XX)
  3. tools/us_analysis.py shape on the 2 s poses -> runs/track-abl-3XX-<name>/shape.md

A step that finished earlier is skipped (marker file .done_<step> in its folder), so the script can be started
again after a stop. A folder that exists WITHOUT its marker (an interrupted step) stops the script: move it
aside first; nothing is overwritten. The first failing step stops the script.

  python tools/paper/run_ablations.py --dry-run          # print the commands only
  python tools/paper/run_ablations.py --only e20         # one variant, in the foreground
  python tools/paper/run_ablations.py                    # all five, one after the other

Runs in the foreground: the output of every step, with its progress bars, goes to the terminal, under a
header "[k/N] <variant>: <step>". The command of each step is saved as <folder>/<step>.cmd.
"""

import argparse
import glob
import json
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
BASE_TRAIN = REPO / "runs/repro/v2map-3XX/config.json"
BASE_TRACK = REPO / "runs/repro/track-v2map-3XX/scr_track.json"

VARIANTS = {   # name -> changed training arguments (argparse dest names)
    "e20": {"epochs": 20},
    "e40": {"epochs": 40},
    "e80": {"epochs": 80},
    "aug": {"aug_scale": [0.67, 1.5], "aug_rot": 15.0},      # as runs/aug-2XX (git 27adf4c3~1)
    "fullres": {"image_size": [720, 1280]},                  # 120 epochs, as the final model
}


def to_flags(args, skip=("cmd",)):
    """argparse namespace (as stored in config.json) -> command-line flags."""
    out = []
    for k, v in args.items():
        if k in skip or v is None or v is False:
            continue
        f = "--" + k.replace("_", "-")
        if v is True:
            out.append(f)
        elif isinstance(v, list):
            out += [f, *map(str, v)]
        else:
            out += [f, str(v)]
    return out


def commands(name):
    train = json.load(open(BASE_TRAIN))["args"]
    track = json.load(open(BASE_TRACK))["args"]
    tdir, kdir = f"runs/abl-3XX-{name}", f"runs/track-abl-3XX-{name}"
    a = dict(train, **VARIANTS[name], out=tdir)
    k = dict(track, ckpt=f"{tdir}/best.pt", out=kdir)
    return [
        ("train", tdir, [sys.executable, "scr_anchor.py", "train", *to_flags(a)]),
        ("track", kdir, [sys.executable, "scr_anchor.py", "track", *to_flags(k)]),
        ("shape", kdir, None),   # built after tracking, when the poses exist
    ]


def shape_cmd(kdir):
    files = sorted(glob.glob(str(REPO / kdir / "poses" / "*.json")))
    if not files:
        raise SystemExit(f"no poses in {kdir}/poses: tracking did not export them")
    return [sys.executable, "tools/us_analysis.py", "shape", "--json", *files, "--out", f"{kdir}/shape.md"]


def stamp():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(VARIANTS), default=list(VARIANTS))
    ap.add_argument("--dry-run", action="store_true", help="print the commands, run nothing")
    args = ap.parse_args()

    print(f"{stamp()} python {sys.executable}; repo {REPO}; variants {' '.join(args.only)}", flush=True)
    n_steps, step_no = 3 * len(args.only), 0
    for name in args.only:
        for step, folder, cmd in commands(name):
            d = REPO / folder
            marker = d / f".done_{step}"
            if args.dry_run:
                shown = cmd if cmd else ["<python>", "tools/us_analysis.py", "shape", "--json",
                                         f"{folder}/poses/*.json", "--out", f"{folder}/shape.md"]
                print(f"[{name} {step}] " + " ".join(shown), flush=True)
                continue
            if marker.exists():
                step_no += 1
                print(f"[{step_no}/{n_steps}] {name} {step}: done earlier, skipped", flush=True)
                continue
            if step != "shape" and d.exists():
                raise SystemExit(f"{folder} exists without {marker.name} (interrupted earlier?): "
                                 f"move it aside, e.g. mv {folder} {folder}.stopped")
            if cmd is None:
                cmd = shape_cmd(folder)
            d.mkdir(parents=True, exist_ok=True)
            step_no += 1
            print(f"\n{'=' * 80}\n[{step_no}/{n_steps}] {stamp()}  {name}: {step}\n{'=' * 80}", flush=True)
            (d / f"{step}.cmd").write_text(" ".join(cmd) + "\n")
            t0 = time.time()
            # output goes straight to the terminal, so the progress bars of training and tracking are shown
            rc = subprocess.run(cmd, cwd=REPO).returncode
            dt = (time.time() - t0) / 60
            if rc != 0:
                raise SystemExit(f"{stamp()} {name} {step}: FAILED (exit {rc}, {dt:.1f} min); command in {folder}/{step}.cmd")
            marker.write_text(f"{stamp()} exit 0, {dt:.1f} min\n")
            print(f"[{step_no}/{n_steps}] {stamp()}  {name}: {step} done ({dt:.1f} min)", flush=True)
    print(f"{stamp()} all done", flush=True)


if __name__ == "__main__":
    main()
