"""
Fig. 1 (system overview) and Fig. S1 (network, labels and loss), redrawn after fig1_redraw_spec.md and the layout
fixes of fig_redraw_round2.md and fig1_layout_round3.md.

Fig. 1: two rows. (a) once per room: room scan (RGB and depth thumbnails) -> (1) self-mapping -> (2) training ->
room model. (b) for every RGB-D image of a sweep, one line: room model -> room points -> (3) rigid fit (depth dashed
below) -> (4) smoothing -> x calibration -> compounding (with the US images and the pixel size) -> 3D US volume; the
arrow labels in (b) are symbols only (the words are in the caption). Only the symbols {}^W T_C, {}^C T_U, {}^W T_U and I, D
(round 4) appear; no point cloud; every arrow single-headed and labelled.
Fig. S1: the old panel (c), with "T_k from (a)" replaced by the camera poses of the scan images (step 1).

Type and line work: Liberation Sans (Arial metrics) 7 pt for every label, 8 pt bold for the titles, math in the same
family; all lines, arrows and box outlines 0.8 pt, one arrowhead, one dash pattern, one corner radius.

Inputs (read only):
  tools/paper/thumbs/probe.png, thumb_rgb.png, thumb_depth.png, thumb_coords.png (make_thumbnails.py, P-ref room-502
      row 1320, room points of runs/v2map-5XXA-exam)
  one US image of a P-ref sweep (US_RUN, the middle frame with the probe on the phantom), cropped to the image sector
      and brightened for display (x US_GAIN)
Checks (the PDFs are not written if one fails, unless --force): no two labels overlap, no label on a thumbnail, no
label crosses a connector, every box text clears its box border, all text inside the figure, smallest font 7 pt,
width 7.16 in (figure*).

  python tools/paper/fig_overview.py --out paper
  -> paper/fig_overview.pdf (main.tex, Fig. 1), paper/fig_s1_network.pdf (supp.tex, Fig. S1)
"""

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle import DOUBLE, RGBD, Checks, save, style  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.image import AxesImage  # noqa: E402
from matplotlib.patches import Arc, Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

THUMBS = Path(__file__).resolve().parent / "thumbs"
US_RUN = RGBD / "data" / "test_5XXA" / "run-501"
US_CROP = (95, 440, 135, 625)                     # rows, cols of the image sector in the 600 x 800 screen capture
US_GAIN = 1.8
FONT = "Liberation Sans"
LBLUE, MBLUE, DBLUE, INK, GREYC, NOTE = "#dbe8f5", "#b7d0ea", "#2a6db0", "#222222", "#8a8a8a", "#555555"
FS, FS_TITLE, LW = 7.0, 8.0, 0.8
DASH = (0, (3, 2))
HEAD = "-|>,head_length=4,head_width=2.2"
ROUND = "round,pad=0,rounding_size=0.04"
TWC, TCU, TWU = r"${}^{W}\mathbf{T}_{C}$", r"${}^{C}\mathbf{T}_{U}$", r"${}^{W}\mathbf{T}_{U}$"


class Canvas:
    """One figure in inches, with the connectors and box texts kept for the layout checks."""

    def __init__(self, w, h, y0=0.0):
        self.fig = plt.figure(figsize=(w, h))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, w), self.ax.set_ylim(y0, y0 + h)
        self.ax.axis("off")
        self.segs, self.boxed, self.circles = [], [], []

    def text(self, x, y, s, ha="center", va="center", fs=FS, color=INK, **kw):
        kw.setdefault("zorder", 4)
        kw.setdefault("linespacing", 1.15)
        return self.ax.text(x, y, s, ha=ha, va=va, fontsize=fs, color=color, **kw)

    def box(self, x0, y0, x1, y1, s="", kind="geo", step=None, ty=None, **kw):
        fc, ec, ls = {"geo": ("white", INK, "-"), "learned": (LBLUE, DBLUE, "-"), "given": ("white", GREYC, DASH)}[kind]
        self.ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=ROUND, fc=fc, ec=ec, lw=LW, ls=ls,
                                         zorder=2))
        if s:
            t = self.text((x0 + x1) / 2, (y0 + y1) / 2 if ty is None else ty, s, **kw)
            self.boxed.append((t, (x0, y0, x1, y1)))
        if step is not None:
            self.ax.add_patch(Circle((x0, y1), 0.075, fc=INK, ec="white", lw=0.6, zorder=5))
            d = self.text(x0, y1 - 0.003, str(step), color="white", weight="bold", zorder=6)
            self.circles.append(((x0 - 0.075, y1 - 0.075, x0 + 0.075, y1 + 0.075), d))

    def arrow(self, pts, color=INK, ls="-"):
        """Polyline with one arrowhead at the last point."""
        pts = np.asarray(pts, float)
        if len(pts) > 2:
            self.ax.plot(pts[:-1, 0], pts[:-1, 1], color=color, ls=ls, lw=LW, zorder=1, solid_capstyle="butt")
        self.ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle=HEAD, color=color, lw=LW, ls=ls, shrinkA=0,
                                          shrinkB=0, zorder=3))
        self.segs += list(zip(pts[:-1], pts[1:]))

    def line(self, pts, color=INK, ls="-"):
        pts = np.asarray(pts, float)
        self.ax.plot(pts[:, 0], pts[:, 1], color=color, ls=ls, lw=LW, zorder=1)
        self.segs += list(zip(pts[:-1], pts[1:]))

    def image(self, im, x0, y0, w):
        h = w * im.shape[0] / im.shape[1]
        self.ax.imshow(im, extent=(x0, x0 + w, y0, y0 + h), zorder=2, interpolation="antialiased")
        return h

    def net(self, x0, y0, w, h):
        """Room model = the network: trapezoid (encoder) and two blocks (head), blue. No points."""
        tw = 0.5 * w
        self.ax.add_patch(Polygon([(x0, y0), (x0, y0 + h), (x0 + tw, y0 + 0.78 * h), (x0 + tw, y0 + 0.22 * h)],
                                  closed=True, fc=LBLUE, ec=DBLUE, lw=LW, zorder=2))
        bw = (w - tw - 0.06) / 2
        for i in range(2):
            self.ax.add_patch(Rectangle((x0 + tw + 0.03 + i * (bw + 0.03), y0 + 0.25 * h), bw, 0.5 * h, fc=MBLUE,
                                        ec=DBLUE, lw=LW, zorder=2))

    def volume(self, x0, y0, w, h, n=5):
        sw, dx = 0.35 * w, (w - 0.35 * w) / (n - 1)
        for i in range(n):
            x, y = x0 + i * dx, y0 + i * 0.03
            self.ax.add_patch(Polygon([(x, y), (x + sw, y + 0.16 * h), (x + sw, y + 0.84 * h), (x, y + 0.68 * h)],
                                      closed=True, fc="#f2f2f2", ec="#1f3a60", lw=LW, zorder=2 + i * 0.01))

    def checks(self, ck, name):
        """No two labels overlap, none on an image or a connector, box texts clear of their borders, all inside,
        fonts >= 7 pt, width of figure*."""
        fig, ax = self.fig, self.ax
        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        texts = [t for t in ax.texts if t.get_text().strip()]
        bbs = [t.get_window_extent(r).padded(-0.5) for t in texts]
        ims = [a.get_window_extent(r) for a in ax.get_children() if isinstance(a, AxesImage)]
        fb, tr = fig.bbox, ax.transData
        short = [f"'{t.get_text()[:30]}'" for t in texts]
        clash = [f"{short[i]} / {short[j]}" for i in range(len(texts)) for j in range(i + 1, len(texts))
                 if bbs[i].overlaps(bbs[j])]
        on_img = [s for s, b in zip(short, bbs) if any(b.overlaps(m) for m in ims)]
        circ = [(tr.transform([(x0, y0), (x1, y1)]), d) for (x0, y0, x1, y1), d in self.circles]
        on_circ = [s for t, s, b in zip(texts, short, bbs)
                   if any(t is not d and b.x0 < q[1, 0] and b.x1 > q[0, 0] and b.y0 < q[1, 1] and b.y1 > q[0, 1]
                          for q, d in circ)]
        on_line = []
        for s, b in zip(short, bbs):
            for p, q in self.segs:
                pts = tr.transform(np.linspace(p, q, 60))
                if ((pts[:, 0] > b.x0) & (pts[:, 0] < b.x1) & (pts[:, 1] > b.y0) & (pts[:, 1] < b.y1)).any():
                    on_line.append(s)
                    break
        tight = []
        m = 2.0 * fig.dpi / 72                                            # 2 pt clearance to the box border
        for t, (x0, y0, x1, y1) in self.boxed:
            b = t.get_window_extent(r)
            (bx0, by0), (bx1, by1) = tr.transform([(x0, y0), (x1, y1)])
            if b.x0 < bx0 + m or b.x1 > bx1 - m or b.y0 < by0 + m or b.y1 > by1 - m:
                tight.append(f"'{t.get_text()[:30]}'")
        out = [s for s, b in zip(short, bbs) if b.x0 < fb.x0 or b.y0 < fb.y0 or b.x1 > fb.x1 or b.y1 > fb.y1]
        ck.say(f"\n{name}: {len(texts)} labels, {len(ims)} images, {len(self.segs)} connector segments")
        ck.true(f"{name}: no two labels overlap", not clash, "; ".join(clash))
        ck.true(f"{name}: no label on a thumbnail", not on_img, "; ".join(on_img))
        ck.true(f"{name}: no label on a step number", not on_circ, "; ".join(on_circ))
        ck.true(f"{name}: no label crosses a connector", not on_line, "; ".join(on_line))
        ck.true(f"{name}: every box text at least 2 pt from its border", not tight, "; ".join(tight))
        ck.true(f"{name}: all labels inside the figure", not out, "; ".join(out))
        fams = {t.get_fontname() for t in texts}
        ck.true(f"{name}: one font family ({FONT})", fams == {FONT}, ", ".join(sorted(fams)))
        sizes = sorted({t.get_fontsize() for t in texts})
        ck.true(f"{name}: label sizes 7 pt, titles 8 pt", set(sizes) <= {FS, FS_TITLE}, f"{sizes}")


def read_rgb(p):
    im = cv2.imread(str(p), cv2.IMREAD_UNCHANGED)
    if im is None:
        sys.exit(f"missing: {p}")
    if im.ndim == 3 and im.shape[2] == 4:
        return cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def us_thumbnail(ck):
    d = pd.read_csv(US_RUN / "frames.csv")
    d = d[d["us_air"] == 0]
    name = d.iloc[len(d) // 2]["us"]
    im = read_rgb(US_RUN / name)
    r0, r1, c0, c1 = US_CROP
    ck.say(f"US thumbnail: {US_RUN.name}/{name} ({len(d)} frames with the probe on the phantom, middle one), "
           f"crop rows {r0}-{r1}, cols {c0}-{c1} of {im.shape[0]} x {im.shape[1]}, display gain x{US_GAIN}")
    return np.clip(im[r0:r1, c0:c1].astype(np.float32) / 255 * US_GAIN, 0, 1)


def mapping_icon(c, cx, cy, rx, ry):
    """Scan path of small camera triangles on an ellipse, closed by a dashed arc (loop closure)."""
    a = np.radians(np.linspace(250, 520, 60))
    c.ax.plot(cx + rx * np.cos(a), cy + ry * np.sin(a), color=GREYC, lw=LW, zorder=3)
    c.ax.add_patch(Arc((cx, cy), 2 * rx, 2 * ry, theta1=160, theta2=250, color=INK, lw=LW, ls=DASH, zorder=3))
    for ang in np.linspace(265, 505, 6):
        t = np.radians(ang)
        heading = np.degrees(np.arctan2(ry * np.cos(t), -rx * np.sin(t)))             # tangent, counter-clockwise
        c.ax.plot(cx + rx * np.cos(t), cy + ry * np.sin(t), ls="none", marker=(3, 0, heading - 90), ms=4.2,
                  mfc="#9cc3e4", mec=DBLUE, mew=0.6, zorder=4)
    c.text(cx, cy, "loop closure", color=NOTE)


# ----------------------------------------------------------------------------------------------- Fig. 1
def fig1(ck, us):
    """Round 3 (fig1_layout_round3.md): two rows; (b) on one line, arrow labels as symbols only."""
    W, H = DOUBLE, 2.75
    c = Canvas(W, H, y0=0.15)                           # the empty band above the legend is cut
    rgb, dep, crd = (read_rgb(THUMBS / f"thumb_{k}.png") for k in ("rgb", "depth", "coords"))
    probe = read_rgb(THUMBS / "probe.png")
    ya, yb = 2.25, 1.05                                  # main line of (a) and (b)

    # ---- row (a): once per room ------------------------------------------------------------------------------
    c.text(0.05, 2.82, "(a)  Before the examination, once per room", ha="left", fs=FS_TITLE, weight="bold")
    ph = 0.4
    pw = ph * probe.shape[1] / probe.shape[0]
    c.ax.imshow(probe, extent=(0.45 - pw / 2, 0.45 + pw / 2, 2.25, 2.25 + ph), zorder=2, interpolation="antialiased")
    for t0, t1 in ((25, 155), (205, 335)):
        c.ax.add_patch(Arc((0.45, 2.45), 0.74, 0.46, theta1=t0, theta2=t1, color=GREYC, lw=LW, ls=DASH))
    c.text(0.45, 2.18, "RGB-D room scan,\n60–90 s, along the\nexamination views", va="top")
    c.arrow([(0.9, ya), (1.12, ya)])
    h = c.image(rgb, 1.14, ya + 0.02, 0.6)
    c.image(dep, 1.14, ya - 0.02 - h, 0.6)
    c.text(1.44, ya - 0.06 - h, "RGB-D images", va="top")
    c.arrow([(1.74, ya), (1.94, ya)])
    c.box(1.94, 1.85, 3.1, 2.65, "Self-mapping\n(Algorithm 1)", step=1, ty=2.47)
    mapping_icon(c, 2.52, 2.08, 0.45, 0.14)
    c.arrow([(3.1, ya), (4.15, ya)])
    c.text(3.625, ya + 0.05, f"camera poses {TWC}\nof the scan images", va="bottom")
    c.box(4.15, 1.85, 5.55, 2.65, "Train the network", step=2, ty=2.52)            # round 4: words -> drawing
    ht = c.image(rgb, 4.35, 2.1, 0.4)
    c.image(crd, 4.95, 2.1, 0.4)
    c.arrow([(4.75, 2.1 + ht / 2), (4.95, 2.1 + ht / 2)])
    c.text(4.85, 1.97, "target: poses + depth", color=NOTE)
    c.arrow([(5.55, ya), (5.85, ya)])
    c.net(5.9, 2.1, 0.95, 0.34)
    c.text(6.375, 2.04, "room model (network)", va="top")
    c.text(6.375, 1.915, "stored in the weights", va="top", style="italic", color=NOTE)

    c.ax.plot([0.05, W - 0.05], [1.70, 1.70], color="#bbbbbb", lw=0.5, zorder=0)       # (a) | (b)

    # ---- row (b): one line, steps 3 and 4 --------------------------------------------------------------------
    c.text(0.05, 1.57, "(b)  During the examination, for every RGB-D image of a sweep", ha="left", fs=FS_TITLE,
           weight="bold")
    c.text(0.33, yb, "RGB-D\nimage")
    c.arrow([(0.6, yb), (0.85, yb)])                                                   # RGB
    c.text(0.725, yb + 0.04, r"$I$", va="bottom")                         # colour image
    c.net(0.87, yb - 0.15, 0.68, 0.3)
    c.text(1.21, yb - 0.21, "room model (step 2)", va="top")
    c.arrow([(1.55, yb), (1.78, yb)])
    h = c.image(crd, 1.8, yb - 0.17, 0.6)
    c.text(2.1, yb - 0.21, "room points", va="top")
    c.arrow([(2.4, yb), (2.6, yb)])
    c.box(2.6, yb - 0.25, 3.64, yb + 0.25, "Rigid fit\n(Kabsch, RANSAC)", step=3)
    c.arrow([(0.33, yb - 0.13), (0.33, 0.58), (2.8, 0.58), (2.8, yb - 0.25)], ls=DASH)   # depth, lower left of (3)
    c.text(0.38, 0.78, r"$D$", ha="left")                                  # depth image
    c.arrow([(3.64, yb), (4.02, yb)])
    c.text(3.78, yb + 0.05, TWC, va="bottom")
    c.box(4.02, yb - 0.2, 4.7, yb + 0.2, "Smoothing", step=4)
    c.arrow([(4.7, yb), (4.98, yb)])
    c.text(4.84, yb + 0.05, TWC, va="bottom")
    c.box(4.98, yb - 0.17, 5.44, yb + 0.17, "× " + TCU)
    c.box(4.91, yb + 0.25, 5.51, yb + 0.42, "calibration", kind="given")
    c.arrow([(5.21, yb + 0.25), (5.21, yb + 0.17)])
    c.arrow([(5.44, yb), (5.78, yb)])
    c.text(5.61, yb + 0.05, TWU, va="bottom")
    c.box(5.78, yb - 0.17, 6.5, yb + 0.17, "Compounding")
    hu = 0.3 * us.shape[0] / us.shape[1]
    c.image(us, 5.99, yb + 0.26, 0.3)
    c.arrow([(6.14, yb + 0.26), (6.14, yb + 0.17)])
    c.text(6.34, yb + 0.26 + hu / 2, "US images,\npixel size", ha="left")
    c.arrow([(6.5, yb), (6.68, yb)])
    c.volume(6.7, yb - 0.2, 0.4, 0.38)
    c.text(6.83, yb - 0.25, "3D US volume", va="top")

    for x, kind, s in ((0.25, "learned", "learned"), (1.05, "geo", "geometry"), (1.95, "given", "given, measured once")):
        c.box(x, 0.27, x + 0.2, 0.37, kind=kind)
        c.text(x + 0.26, 0.32, s, ha="left")
    c.text(W - 0.05, 0.32, "no tracker, no odometry", ha="right", style="italic")
    c.checks(ck, "Fig. 1")
    return c.fig

# ----------------------------------------------------------------------------------------------- Fig. S1
def fig_s1(ck):
    W, H = DOUBLE, 2.25
    c = Canvas(W, H)
    rgb, dep, crd = (read_rgb(THUMBS / f"thumb_{k}.png") for k in ("rgb", "depth", "coords"))
    c.text(0.05, 2.16, "Network, labels and loss (training, once per room)", ha="left", fs=FS_TITLE, weight="bold")

    c.image(rgb, 0.08, 1.0, 0.72)
    c.text(0.44, 1.46, "image, 360 × 640", va="bottom")
    c.text(0.44, 0.945, "photometric aug.", va="top", color=NOTE)
    c.arrow([(0.8, 1.21), (0.97, 1.21)])
    c.ax.add_patch(Polygon([(0.97, 0.8), (0.97, 1.64), (1.97, 1.5), (1.97, 0.94)], closed=True, fc=LBLUE, ec=DBLUE,
                           lw=LW, zorder=2))
    c.text(1.45, 1.22, "EfficientNet-B0\nblocks 0–5\nImageNet init.")
    c.text(1.47, 0.76, r"encoder $E_\phi$", va="top", color=DBLUE)
    c.box(2.08, 1.38, 3.12, 1.56, r"$\mathbf{F}_8$: 45 × 80 × 40", kind="learned")
    c.box(2.08, 0.88, 3.34, 1.06, r"$\mathbf{F}_{16}$: 23 × 40 × 112, ↑", kind="learned")
    c.arrow([(1.97, 1.4), (2.08, 1.47)])
    c.arrow([(1.97, 1.04), (2.08, 0.97)])
    c.ax.add_patch(Circle((3.52, 1.22), 0.06, fc="white", ec=DBLUE, lw=LW, zorder=3))
    c.text(3.52, 1.215, "c", color=DBLUE)
    c.arrow([(3.12, 1.47), (3.47, 1.26)])
    c.arrow([(3.34, 0.97), (3.47, 1.18)])
    c.arrow([(3.58, 1.22), (3.66, 1.22)])
    c.ax.add_patch(Rectangle((3.66, 0.95), 0.07, 0.55, fc=MBLUE, ec=DBLUE, lw=LW, zorder=2))        # 152 -> 512
    for i in range(4):                                                                             # residual blocks
        x = 3.83 + i * 0.23
        for j in range(2):
            c.ax.add_patch(Rectangle((x + j * 0.09, 0.95), 0.06, 0.55, fc=LBLUE, ec=DBLUE, lw=LW, zorder=2))
        c.ax.add_patch(FancyArrowPatch((x - 0.02, 1.53), (x + 0.17, 1.53), connectionstyle="arc3,rad=-0.6",
                                       arrowstyle="-|>,head_length=2.5,head_width=1.5", color=DBLUE, lw=LW, zorder=3))
    c.ax.add_patch(Rectangle((4.75, 1.12), 0.06, 0.2, fc=MBLUE, ec=DBLUE, lw=LW, zorder=2))         # 512 -> 3
    c.text(3.75, 0.86, "concatenated (152 ch.); head $H_\\psi$:\n1 × 1 convs, 152$\\rightarrow$512, 4 residual\n"
                       "blocks, 512$\\rightarrow$3; 3.0 M parameters", va="top")
    c.line([(0.97, 1.78), (0.97, 1.84), (4.81, 1.84), (4.81, 1.78)], color=DBLUE)
    c.text(1.6, 1.88, r"$\theta=(\phi,\psi)$", va="bottom", color=DBLUE)

    c.arrow([(4.81, 1.22), (5.0, 1.22)])
    c.image(crd, 5.0, 1.02, 0.72)
    c.text(5.36, 1.47, "predicted room points", va="bottom")
    c.image(dep, 5.0, 0.44, 0.72)
    c.text(5.36, 0.40, "depth", va="top")
    c.arrow([(5.72, 1.22), (5.95, 1.22)])
    c.box(5.95, 0.94, 7.12, 1.5, "loss: mean of\n" r"$\|\hat{\mathbf{y}}_k(\mathbf{u})-\mathbf{y}_k(\mathbf{u})\|_2$"
          "\nover labelled cells", linespacing=1.35)
    c.box(5.95, 0.05, 7.12, 0.72, r"label $\mathbf{y}_k(\mathbf{u})=$" "\n"
          r"$\mathbf{T}_k\,\pi^{-1}(\mathbf{u},D_k(\mathbf{u}))$" "\ndepth 0.1–2 m,\nnot on a depth edge")
    c.arrow([(5.72, 0.62), (5.95, 0.62)])
    c.arrow([(6.535, 0.72), (6.535, 0.94)])
    c.box(3.2, 0.04, 4.85, 0.38, f"camera poses {TWC}\nof the scan images (step 1)")
    c.arrow([(4.85, 0.21), (5.95, 0.21)])
    c.arrow([(6.535, 1.5), (6.535, 1.98), (2.7, 1.98), (2.7, 1.85)], color=DBLUE, ls=DASH)
    c.text(4.9, 2.01, "training only: gradient of the loss, AdamW", va="bottom", color=DBLUE)
    c.checks(ck, "Fig. S1")
    return c.fig


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="paper", help="folder of the PDFs (main.tex and supp.tex read them from paper/)")
    ap.add_argument("--force", action="store_true", help="write the PDFs even if a check failed")
    args = ap.parse_args()
    style()
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": [FONT], "mathtext.fontset": "custom",
                         "mathtext.rm": FONT, "mathtext.it": f"{FONT}:italic", "mathtext.bf": f"{FONT}:bold",
                         "mathtext.sf": FONT, "mathtext.fallback": "stixsans"})
    ck = Checks("fig_overview")
    for k in ("probe", "thumb_rgb", "thumb_depth", "thumb_coords"):
        p = THUMBS / f"{k}.png"
        ck.true(f"input {p.name}", p.exists())
    f1 = fig1(ck, us_thumbnail(ck))
    s1 = fig_s1(ck)
    ck.say(f"\nsizes: Fig. 1 {f1.get_figwidth():.2f} x {f1.get_figheight():.2f} in, "
           f"Fig. S1 {s1.get_figwidth():.2f} x {s1.get_figheight():.2f} in")
    ck.true("both 7.16 in wide (figure*)", f1.get_figwidth() == DOUBLE and s1.get_figwidth() == DOUBLE)
    save(s1, args.out, "fig_s1_network.pdf", ck, args.force)          # writes the report; stops if a check failed
    save(f1, args.out, "fig_overview.pdf", ck, args.force)


if __name__ == "__main__":
    main()
