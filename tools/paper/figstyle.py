"""
Shared style and checks for the reworked Results figures (figure_rework.md).

Colours: grey = tracker, blue = proposed (self-mapped), orange = oracle map, red = ORB-SLAM3 or a failing map,
black dashed = threshold. 8 pt sans-serif; 3.5 in (single column) or 7.16 in (double column); vector PDF.

Every script prints the numbers it draws and compares them with the values of figure_rework.md at the printed
precision. A difference prints CHECK FAILED with both values; the PDF is then not written (unless --force).
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
R = REPO / "runs"
RGBD = Path("/data2/u0137815/rgbd-us")
REPORT_DIR = R / "paper_final" / "figures"

GREY, BLUE, ORANGE, RED = "#7f7f7f", "#1f77b4", "#ff7f0e", "#d62728"
SINGLE, DOUBLE = 3.5, 7.16

# repo codes -> set names of the paper
SET = {"5XXA": "P-ref", "5XXB": "P-rearr1", "5XXC": "P-rearr2", "5XXD": "P-people", "5XXE": "P-empty",
       "4XXA": "F2-new", "4XXB": "F2-small", "4XXC": "F2-large", "4XXD": "F2-subj2", "4XXE": "F2-arm",
       "3XX": "F1-test", "2XX": "F1-val"}


def style():
    plt.rcParams.update({
        "font.size": 8, "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
        "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 0.9,
        "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.dpi": 600, "legend.frameon": False})


class Checks:
    """Collects printed lines and checks; write() saves the report, ok tells whether the figure may be saved."""

    def __init__(self, name, script=None):
        self.name, self.script, self.lines, self.failed = name, script or f"{name}.py", [], []

    def say(self, s=""):
        print(s, flush=True)
        self.lines.append(s)

    def eq(self, what, got, expected, nd=2):
        """got rounded to nd decimals must equal expected (a float or a string as printed)."""
        g = f"{float(got):.{nd}f}"
        e = expected if isinstance(expected, str) else f"{float(expected):.{nd}f}"
        ok = g == e
        self.say(f"  [{'ok' if ok else 'CHECK FAILED'}] {what}: got {g}, expected {e}")
        if not ok:
            self.failed.append(f"{what}: got {g}, expected {e}")
        return ok

    def true(self, what, cond, detail=""):
        self.say(f"  [{'ok' if cond else 'CHECK FAILED'}] {what}{': ' + detail if detail else ''}")
        if not cond:
            self.failed.append(f"{what} {detail}")
        return cond

    def write(self, extra=None):
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        p = REPORT_DIR / f"{self.name}.md"
        head = [f"# {self.name} (tools/paper/{self.script})", "",
                "CHECK FAILED: " + ("none" if not self.failed else str(len(self.failed))), ""]
        p.write_text("\n".join(head + ["```"] + self.lines + ["```"] + (extra or [])) + "\n")
        print(f"report: {p}")


def save(fig, out, name, checks, force):
    checks.write()
    if checks.failed and not force:
        print(f"\n{len(checks.failed)} CHECK FAILED; {name} not written (use --force to draw anyway):")
        for f in checks.failed:
            print("  " + f)
        sys.exit(1)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / name, bbox_inches="tight", pad_inches=0.02)
    print(f"written: {out / name}")
