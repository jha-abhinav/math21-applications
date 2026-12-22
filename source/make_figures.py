#!/usr/bin/env python3
"""Draw one model figure per problem from the model equations (Matplotlib, SVG)."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle, Polygon, FancyArrowPatch, FancyBboxPatch, Rectangle, Arc
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

OUT = Path(__file__).resolve().parents[1] / "dist" / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
PNG = Path(__file__).resolve().parent / "figures_png"  # raster copies for the PDFs (not served)
PNG.mkdir(exist_ok=True)
INK, TEAL, ACC, MUTED, LIGHT, GOLD = "#173d38", "#1d7165", "#b34a2c", "#566860", "#e4eee6", "#876110"
MIN_FONT = 11.0  # smallest type allowed in any figure; anything smaller is raised in save()
plt.rcParams.update({
    "font.size": 12.0, "axes.labelsize": 12.5, "axes.titlesize": 13.0,
    "xtick.labelsize": 11.5, "ytick.labelsize": 11.5, "legend.fontsize": 11.5,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK, "axes.titlecolor": INK, "text.color": INK,
    "axes.linewidth": 0.9, "xtick.color": MUTED, "ytick.color": MUTED,
    "xtick.major.width": 0.8, "ytick.major.width": 0.8, "xtick.major.size": 3.5, "ytick.major.size": 3.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "lines.solid_capstyle": "round", "patch.linewidth": 0.9,
    "figure.facecolor": "white", "savefig.facecolor": "white",
    "svg.fonttype": "path", "svg.hashsalt": "math-applications-figures-v1",
    "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
    "figure.dpi": 100})
FIGS = {}

def fig(name):
    def deco(fn):
        FIGS[name] = fn
        return fn
    return deco

def arrow(ax, p, q, color=INK, lw=2, **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14, color=color, lw=lw, **kw))

def save(f, name):
    from matplotlib.text import Text
    for t in f.findobj(Text):
        if t.get_fontsize() < MIN_FONT:
            t.set_fontsize(MIN_FONT)
    f.savefig(OUT / f"{name}.svg", bbox_inches="tight", pad_inches=0.1, metadata={"Date": None})
    f.savefig(PNG / f"{name}.png", bbox_inches="tight", pad_inches=0.1, dpi=220)
    plt.close(f)

BLUE = "#426c98"
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def arrow3(ax, p, q, color=INK, lw=2, label=None, off=(0, 0, 0), fs=11):
    p, q = np.asarray(p, float), np.asarray(q, float)
    ax.quiver(*p, *(q - p), color=color, lw=lw, arrow_length_ratio=0.12)
    if label:
        ax.text(*(q + np.asarray(off)), label, color=color, fontsize=fs)

def clean3(ax):
    ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.pane.set_visible(False); a.line.set_color((1, 1, 1, 0))
    ax.grid(False)

# ------------------------------------------------------------------ Week 2
@fig("w02-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    cmax = 50 / 0.26
    c = np.linspace(0, 205, 300)
    u = 150000 / 529 + 2 * c / 529; d = (50 - 0.26 * c) / 0.46; m = (50 - 0.26 * c) / 0.60
    ok = c <= cmax
    ax.axvspan(0, cmax, color=LIGHT, zorder=0)
    for y, col, dash, lab in ((u, INK, "-", "urea $u$"), (d, TEAL, "--", "DAP $d$"), (m, ACC, "-.", "muriate of potash $m$")):
        ax.plot(c[ok], y[ok], color=col, lw=2.2, ls=dash, label=lab)
        ax.plot(c[~ok], y[~ok], color=col, lw=1.2, ls=":")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.plot([cmax], [0], "o", color=INK, ms=5)
    ax.annotate("DAP and potash\nreach 0 together", (cmax, 1), (120, 108), color=INK, fontsize=11,
                ha="center", va="center", arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.text(96, -30, "admissible blends", color=TEAL, fontsize=11.5, ha="center")
    ax.set_xlabel("10:26:26 complex, $c$ (kg/ha)"); ax.set_ylabel("product (kg/ha)")
    ax.set_xlim(0, 205); ax.set_ylim(-55, 315)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              handlelength=1.5, columnspacing=1.2)
    save(f, "w02-p1")

@fig("w02-p2")
def _():
    from matplotlib.patches import Patch
    f, ax = plt.subplots(figsize=(6.8, 3.6), constrained_layout=True)
    M = [[12, 0, -1, 0], [26, 0, 0, -2], [0, 2, -2, -1]]
    rows = ["C", "H", "O"]; cols = ["C$_{12}$H$_{26}$\n$x_1$", "O$_2$\n$x_2$", "CO$_2$\n$x_3$", "H$_2$O\n$x_4$"]
    for i in range(3):
        for j in range(4):
            v = M[i][j]
            ax.add_patch(Rectangle((j, 2 - i), 0.94, 0.9, fc="#ffffff" if v == 0 else (ACC if v > 0 else BLUE), ec="#c9d3cc"))
            ax.text(j + 0.47, 2 - i + 0.45, f"{v}".replace("-", "−"), ha="center", va="center", color=INK if v == 0 else "white", fontsize=13)
    ax.set_xticks(np.arange(4) + 0.47); ax.set_xticklabels(cols); ax.xaxis.tick_top()
    ax.set_yticks(2 - np.arange(3) + 0.45); ax.set_yticklabels([f"{r} atoms" for r in rows], fontsize=12)
    ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_xlim(-0.05, 3.99); ax.set_ylim(-0.05, 3.0)
    ax.legend(handles=[Patch(fc=ACC, label="atoms used (fuel, O$_2$)"),
                       Patch(fc=BLUE, label="atoms made (products)")],
              frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, columnspacing=1.5)
    save(f, "w02-p2")

@fig("w02-p3")
def _():
    f, ax = plt.subplots(figsize=(7.2, 3.6), constrained_layout=True)
    y0 = 0
    nodes = {"Mongalla": 0, "Malakal": 3.45, "Khartoum": 5.45, "Atbara\nmouth": 7.15, "Dongola": 9.15}
    # River drawn in two reaches so the Sudd patch sits cleanly over the wetland.
    ax.plot([0, 0.95], [y0, y0], color=BLUE, lw=5, solid_capstyle="round", zorder=1)
    ax.plot([2.15, 9.2], [y0, y0], color=BLUE, lw=5, solid_capstyle="round", zorder=1)
    for name, x in nodes.items():
        ax.plot([x], [y0], "o", color=INK, ms=7, zorder=3)
        # Tributaries arrive from below at Khartoum and the Atbara mouth, so those names go above the river.
        above = name in ("Khartoum", "Atbara\nmouth")
        ax.text(x, y0 + (0.24 if above else -0.48), name, ha="center", va="bottom" if above else "top", color=INK, fontsize=11.5)
    ax.add_patch(Ellipse((1.55, y0), 1.2, 0.58, fc="#cfe0c4", ec=TEAL, zorder=2))
    ax.text(1.55, y0, "Sudd", ha="center", va="center", color=INK, fontsize=11.5, zorder=4)
    for x, lab, ha in ((1.55, "loss $L$", "left"), (8.1, "loss $E$", "left")):
        arrow(ax, (x, y0 + 0.32), (x, y0 + 1.25), ACC)
        ax.text(x + 0.12, y0 + 0.95, lab, color=ACC, fontsize=11.5, style="italic", ha=ha, va="center")
    for xj, xt, lab, ha in ((2.55, 2.0, "Sobat $S$", "right"),
                            (5.45, 4.85, "Blue Nile 50.1", "right"),
                            (7.15, 6.55, "Atbara 10.6", "right")):
        arrow(ax, (xj - 0.45, y0 - 1.45), (xj, y0 - 0.12), BLUE, lw=2.4)
        ax.text(xt, y0 - 1.62, lab, color=BLUE, fontsize=11.5, ha=ha, va="center")
    for x, lab in ((0.45, "33.1"), (3.6, "29.6"), (8.75, "82.7")):
        ax.text(x, y0 + 0.30, lab, color=INK, fontsize=11.5, ha="center")
    arrow(ax, (9.2, y0), (9.75, y0), BLUE, lw=3)
    ax.text(9.88, y0, "to Egypt", va="center", color=MUTED, fontsize=11.5)
    ax.set_xlim(-0.85, 11.0); ax.set_ylim(-2.15, 1.75); ax.axis("off")
    save(f, "w02-p3")

# ------------------------------------------------------------------ Week 3
@fig("w03-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.3), constrained_layout=True)
    comps = [("gold", GOLD, [6, 0, 0]), ("silver", "#9aa6ab", [505, 507, 0]), ("bronze alloy", "#a05a2c", [0, 0, 437]),
             ("Eiffel Tower iron", "#4b4f52", [18, 18, 18])]
    x = np.arange(3); bottom = np.zeros(3)
    for lab, col, vals in comps:
        ax.bar(x, vals, 0.55, bottom=bottom, color=col, label=lab, edgecolor="white", lw=0.8)
        for i, v in enumerate(vals):
            if v > 18:
                ax.text(x[i], bottom[i] + v / 2, f"{v} g", ha="center", va="center", color=INK if lab == "silver" else "white", fontsize=11.5)
        bottom += vals
    ax.annotate("6 g\ngold", (0.2, 4), (0.5, 70), color=GOLD, fontsize=11, ha="center", va="center",
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.2))
    for i, tot in enumerate([529, 525, 455]):
        ax.text(x[i], tot + 14, f"total {tot} g", ha="center", color=INK, fontsize=11.5)
    ax.annotate("18 g iron\nin each", (2.26, 447), xytext=(2.62, 505), color=INK, fontsize=11,
                ha="center", va="center", arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))
    ax.set_xticks(x); ax.set_xticklabels([r"gold medal $\mathbf{g}$", r"silver medal $\mathbf{s}$", r"bronze medal $\mathbf{b}$"])
    ax.set_ylabel("grams"); ax.set_ylim(0, 620); ax.set_xlim(-0.55, 3.15)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=4,
              handlelength=1.3, columnspacing=1.0)
    save(f, "w03-p1")

@fig("w03-p2")
def _():
    f, ax = plt.subplots(figsize=(6.4, 4.4), constrained_layout=True)
    r1 = np.array([-1, -1, 1, 3, 0, 0]); r2 = np.array([0, -1, -1, 1, 1, 0]); r3 = np.array([-1, 0, 1, 2, 0, -0.5])
    M = np.column_stack([r1, r2, r3, r1 + r2])
    species = ["CH$_4$", "H$_2$O", "CO", "H$_2$", "CO$_2$", "O$_2$"]
    cols = [r"$\mathbf{r}_1$" + "\nreforming", r"$\mathbf{r}_2$" + "\nshift", r"$\mathbf{r}_3$" + "\npartial ox.",
            r"$\mathbf{r}_1+\mathbf{r}_2$"]
    for i in range(6):
        for j in range(4):
            v = M[i, j]
            fc = "#ffffff" if v == 0 else (BLUE if v < 0 else ACC)
            al = {0: 1, 0.5: 0.25, 1: 0.35, 2: 0.5}.get(abs(v), 1)
            ax.add_patch(Rectangle((j, 5 - i), 0.94, 0.9, fc=fc, alpha=al, ec="#c9d3cc"))
            txt = {-0.5: "−½", 0.5: "½"}.get(v, f"{int(v):+d}".replace("-", "−") if v else "0")
            ax.text(j + 0.47, 5 - i + 0.45, txt, ha="center", va="center", color="white" if abs(v) > 2 else INK, fontsize=12)
    ax.axvline(3 - 0.03, color=INK, lw=1.2)
    ax.set_xticks(np.arange(4) + 0.47); ax.set_xticklabels(cols); ax.xaxis.tick_top()
    ax.set_yticks(5 - np.arange(6) + 0.45); ax.set_yticklabels(species, fontsize=12)
    ax.set_xlim(-0.05, 4); ax.set_ylim(-0.05, 6); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(fc=BLUE, alpha=0.75, label="moles used"),
                       Patch(fc=ACC, alpha=0.75, label="moles made")],
              frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, columnspacing=1.8)
    save(f, "w03-p2")

@fig("w03-p3")
def _():
    f = plt.figure(figsize=(7.4, 3.7), constrained_layout=True)
    a1 = f.add_subplot(121, projection="3d", computed_zorder=False); a2 = f.add_subplot(122)
    d = np.radians
    s = np.array([np.sin(d(130)), np.cos(d(130)), 0]); u = np.array([-np.cos(d(70)) * np.sin(d(220)), -np.cos(d(70)) * np.cos(d(220)), np.sin(d(70))])
    w = -1.6 * s + 1.2 * u
    corners = [a * s + b * u for a, b in ((-2.2, -1.2), (1.6, -1.2), (1.6, 1.6), (-2.2, 1.6))]
    a1.add_collection3d(Poly3DCollection([corners], facecolor="#cfe0d6", edgecolor=TEAL, alpha=0.4))
    for vec, lab in (((0, 2.6, 0), "N"), ((2.6, 0, 0), "E"), ((0, 0, 2.3), "up")):
        arrow3(a1, (0, 0, 0), vec, MUTED, lw=1, label=lab, off=(0.08, 0.08, 0.05), fs=11.5)
    for vec, col, lw, lab, off in ((s, INK, 2, r"$\mathbf{s}$", (0.05, 0, -0.45)), (u, INK, 2, r"$\mathbf{u}$", (0.12, 0, 0.02)), (w, ACC, 2.6, r"$\mathbf{w}$", (-0.42, 0, -0.25))):
        arrow3(a1, (0, 0, 0), vec, col, lw=lw, label=lab, off=off, fs=13)
    a1.set_xlim(-1.5, 1.9); a1.set_ylim(-1.4, 2.0); a1.set_zlim(-1.1, 1.9); a1.view_init(elev=20, azim=-62)
    clean3(a1); a1.set_box_aspect((1, 1, 0.88), zoom=1.25); a1.set_title("The fault in space", color=INK, fontsize=12.5)
    a2.add_patch(Rectangle((-2.2, -0.5), 3.8, 2.1, fc="#cfe0d6", ec=TEAL, alpha=0.4))
    for p, q in (((-1.6, 0), (-1.6, 1.2)), ((0, 1.2), (-1.6, 1.2))):
        a2.plot(*zip(p, q), color=MUTED, ls=":", lw=1.4)
    arrow(a2, (0, 0), (-1.6, 0), MUTED, lw=1.2); arrow(a2, (0, 0), (0, 1.2), MUTED, lw=1.2)
    arrow(a2, (0, 0), (1, 0), INK); arrow(a2, (0, 0), (0, 1), INK); arrow(a2, (0, 0), (-1.6, 1.2), ACC, lw=2.6)
    a2.text(1.12, 0, r"$\mathbf{s}$", va="center", fontsize=13); a2.text(0.12, 0.93, r"$\mathbf{u}$", va="center", fontsize=13)
    a2.text(-0.62, 0.72, r"$\mathbf{w}$", color=ACC, fontsize=13, ha="center"); a2.text(-0.8, -0.25, r"$-1.6\,\mathbf{s}$", ha="center", va="center", fontsize=12)
    a2.text(-0.02, 1.40, r"$1.2\,\mathbf{u}$", ha="center", va="center", fontsize=12)
    a2.set_xlim(-2.4, 1.8); a2.set_ylim(-0.7, 1.8); a2.set_aspect("equal"); a2.axis("off")
    a2.set_title("Looking straight at the fault", color=INK, fontsize=12.5)
    save(f, "w03-p3")

# ------------------------------------------------------------------ Week 4
@fig("w04-p1")
def _():
    f = plt.figure(figsize=(7.2, 4.4), constrained_layout=True)
    a1 = f.add_subplot(121, projection="3d"); a2 = f.add_subplot(122, projection="3d", computed_zorder=False)
    R = np.array([0.4124, 0.2126, 0.0193]); G = np.array([0.3576, 0.7152, 0.1192]); B = np.array([0.1805, 0.0722, 0.9505])
    W = R + G + B
    arrow3(a1, (0, 0, 0), R, "#c0392b", label="red", off=(0.02, 0, 0.03), fs=11.5)
    arrow3(a1, (0, 0, 0), G, "#237a4b", label="green", off=(0.02, 0, 0.03), fs=11.5)
    arrow3(a1, (0, 0, 0), B, BLUE, label="blue", off=(0.02, 0, 0.03), fs=11.5)
    for p, q in ((R, R + G), (R + G, W)):
        a1.plot(*np.column_stack([p, q]), color=MUTED, ls=":")
    arrow3(a1, (0, 0, 0), W, INK, lw=2.4, label="sum = white", off=(-0.32, 0, 0.06), fs=11.5)
    a1.set_xlabel("X"); a1.set_ylabel("Y"); a1.set_zlabel("Z"); a1.set_xlim(0, 1); a1.set_ylim(0, 1); a1.set_zlim(0, 1.1)
    a1.set_xticks([0, 0.5, 1]); a1.set_yticks([0, 0.5, 1]); a1.set_zticks([0, 0.5, 1])
    a1.view_init(elev=20, azim=-60); a1.set_title("Columns of $M$ add to white", color=INK, fontsize=12.5)
    wv = np.array([0.2126, 0.7152, 0.0722]); nhat = wv / np.linalg.norm(wv)
    e1 = np.cross(nhat, [0, 0, 1]); e1 /= np.linalg.norm(e1); e2 = np.cross(nhat, e1)
    sq = [0.32 * (a * e1 + b * e2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    a2.add_collection3d(Poly3DCollection([sq], facecolor="#cfe0d6", edgecolor=TEAL, alpha=0.35))
    arrow3(a2, (0, 0, 0), 0.3 * nhat, INK, label="weights of $L$", off=(-0.02, 0.0, 0.05), fs=11.5)
    v = np.array([0.1, -0.05, 0.2008])
    arrow3(a2, (0, 0, 0), v, ACC, lw=2.6, label="$(0.1,-0.05,b)$", off=(-0.17, 0, 0.05), fs=11.5)
    a2.text(*(-0.17 * e1 + 0.22 * e2), r"$\operatorname{Nul}L$", color=TEAL, fontsize=12.5, ha="center")
    a2.set_xlim(-0.3, 0.3); a2.set_ylim(-0.3, 0.3); a2.set_zlim(-0.3, 0.3); a2.view_init(elev=18, azim=-50)
    a2.set_xticks([]); a2.set_yticks([]); a2.set_zticks([])
    a2.set_xlabel("$r$", labelpad=-8); a2.set_ylabel("$g$", labelpad=-8); a2.set_zlabel("$b$", labelpad=-8)
    a2.set_title("Null space of $L$ is a plane", color=INK, fontsize=12.5)
    save(f, "w04-p1")

@fig("w04-p2")
def _():
    f = plt.figure(figsize=(6.2, 4.7), constrained_layout=True); ax = f.add_subplot(111, projection="3d")
    uu, vv = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    ax.plot_wireframe(np.cos(uu) * np.sin(vv), np.sin(uu) * np.sin(vv), np.cos(vv), color="#c9d8cc", lw=0.5)
    for vec, lab in (((1.5, 0, 0), "$x$"), ((0, 1.5, 0), "$y$"), ((0, 0, 1.5), "$z$ (North Pole)")):
        arrow3(ax, (0, 0, 0), vec, MUTED, lw=1.2, label=lab, off=(0.03, 0.03, 0.03), fs=12)
    ph, la = np.radians(-23.029), np.radians(-67.755)
    p = np.array([np.cos(ph) * np.cos(la), np.cos(ph) * np.sin(la), np.sin(ph)])
    e = np.array([-np.sin(la), np.cos(la), 0]); n = np.array([-np.sin(ph) * np.cos(la), -np.sin(ph) * np.sin(la), np.cos(ph)])
    ax.scatter(*p, color=ACC, s=40); ax.text(*(p + np.array([0.05, -0.1, -0.15])), "ALMA", color=ACC, fontsize=12)
    sc = 0.55
    arrow3(ax, p, p + sc * e, TEAL, label=r"$\hat{\mathbf{e}}$", off=(0.02, 0, 0.02), fs=12)
    arrow3(ax, p, p + sc * n, TEAL, label=r"$\hat{\mathbf{n}}$", off=(0.02, 0, 0.03), fs=12)
    arrow3(ax, p, p + sc * p, INK, label=r"$\hat{\mathbf{u}}$", off=(0.02, 0, -0.08), fs=12)
    eq = np.linspace(0, 2 * np.pi, 200); ax.plot(np.cos(eq), np.sin(eq), 0 * eq, color=MUTED, lw=0.8, ls="--")
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_zlim(-1.1, 1.1); ax.view_init(elev=8, azim=-40)
    clean3(ax); ax.set_box_aspect((1, 1, 1))
    save(f, "w04-p2")

@fig("w04-p3")
def _():
    f = plt.figure(figsize=(7.2, 4.6), constrained_layout=True); ax = f.add_subplot(111, projection="3d")
    ph, H = np.radians(26.925), np.radians(45)
    s = np.array([-np.sin(H), -np.sin(ph) * np.cos(H), np.cos(ph) * np.cos(H)])
    P = lambda x: x - x[2] / s[2] * s
    top = np.array([0, 44.71, 19.1]); y0 = 3.5 / np.tan(ph); foot = np.array([0, y0, 0]); back = np.array([0, 44.71, 0])
    ax.add_collection3d(Poly3DCollection([[foot, back, top]], facecolor="#e7d9bf", edgecolor=INK, alpha=0.9))
    gx, gy = np.meshgrid([-5, 40], [-5, 70])
    ax.plot_surface(gx, gy, 0 * gx, color="#e8f0ea", alpha=0.35)
    st = P(top)
    ax.add_collection3d(Poly3DCollection([[foot, back, st]], facecolor="#9aa6ab", edgecolor="none", alpha=0.6))
    ax.plot(*np.column_stack([foot, st]), color=INK, lw=2)
    for frac in (0.35, 0.7, 1.0):
        q = foot + frac * (top - foot); ax.plot(*np.column_stack([q + 14 * s, P(q)]), color=GOLD, lw=1.1)
    ax.scatter(*st, color=ACC, s=30, depthshade=False); ax.text(*(st + np.array([3, -4, -1])), "shadow of\nthe top", color=ACC, fontsize=11.5, va="top", zorder=50)
    ax.plot([0, 0], [y0, 70], [0, 0], color=MUTED, ls="--", lw=0.9); ax.text(0, 70, 0.5, "north", color=INK, fontsize=11.5, zorder=50)
    ax.text(*(top + np.array([2, 1, 1.5])), "top of the wall", color=INK, fontsize=11.5)
    ax.text(*(top + 14 * s + np.array([-2, -3, 2.5])), "sunlight", color=GOLD, fontsize=11.5)
    ax.set_xlim(-12, 38); ax.set_ylim(-5, 70); ax.set_zlim(0, 30); ax.view_init(elev=32, azim=-58)
    clean3(ax); ax.set_box_aspect((50, 75, 30))
    from mpl_toolkits.mplot3d import proj3d
    tx, ty, _z = proj3d.proj_transform(2.6, y0 + 19, 0, ax.get_proj())  # in the plane of the page, so that no surface dims it
    ax.annotate(r"$\theta$", (tx, ty), color=INK, fontsize=13, ha="center", va="center", zorder=50)
    save(f, "w04-p3")

# ------------------------------------------------------------------ Week 5
@fig("w05-p1")
def _():
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    f, ax = plt.subplots(figsize=(7.2, 4.3), constrained_layout=True)
    ions = ["sodium", "chloride", "potassium", "citrate", "glucose"]
    got = [1000 * 2.6 / 58.44 + 3000 * 2.9 / 294.099, 1000 * 2.6 / 58.44 + 1000 * 1.5 / 74.548, 1000 * 1.5 / 74.548, 1000 * 2.9 / 294.099, 1000 * 13.5 / 180.156]
    tgt = [75, 65, 20, 10, 75]
    x = np.arange(5)
    for i in range(5):
        ax.plot([x[i] - 0.38, x[i] + 0.38], [tgt[i]] * 2, color=TEAL, lw=2)
    ax.bar(x, got, 0.36, color=ACC)
    ax.set_xticks(x); ax.set_xticklabels(ions); ax.set_ylabel("mmol per liter"); ax.set_ylim(0, 88); ax.set_xlim(-0.55, 4.55)
    ax.legend(handles=[Patch(fc=ACC, label="published recipe, $A\\mathbf{g}$"),
                       Line2D([0], [0], color=TEAL, lw=2, label="target")],
              frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              handlelength=1.5, columnspacing=1.4)
    save(f, "w05-p1")

@fig("w05-p2")
def _():
    f, ax = plt.subplots(figsize=(7.2, 3.2), constrained_layout=True)
    boxes = [(0.9, "linear\nscreen RGB"), (4.0, "XYZ\nunder D65"), (7.1, "XYZ\nunder D50")]
    for x, lab in boxes:
        ax.add_patch(FancyBboxPatch((x - 1.05, 1.55), 2.1, 1.05, boxstyle="round,pad=0.05", fc=LIGHT, ec=TEAL))
        ax.text(x, 2.075, lab, ha="center", va="center", color=INK, fontsize=12)
    arrow(ax, (2.0, 2.35), (2.85, 2.35), INK); ax.text(2.42, 2.52, "$M$", ha="center", color=INK, fontsize=12.5)
    arrow(ax, (5.1, 2.35), (5.95, 2.35), INK); ax.text(5.52, 2.52, "$A$", ha="center", color=INK, fontsize=12.5)
    arrow(ax, (5.95, 1.85), (5.1, 1.85), ACC); ax.text(5.52, 1.43, "$B=A^{-1}$", ha="center", color=ACC, fontsize=12)
    arrow(ax, (2.85, 1.85), (2.0, 1.85), ACC); ax.text(2.42, 1.43, "$M^{-1}$", ha="center", color=ACC, fontsize=12)
    ax.text(0.15, 0.45, r"$\mathbf{w}_{65}=(0.950,\ 1,\ 1.089)$", color=INK, fontsize=12, va="center")
    arrow(ax, (3.45, 0.45), (4.35, 0.45), INK, lw=1.5); ax.text(3.9, 0.62, "$A$", ha="center", color=INK, fontsize=12.5)
    ax.text(4.6, 0.45, r"$A\mathbf{w}_{65}$: white of D50 light", color=INK, fontsize=12, va="center")
    ax.set_xlim(-0.25, 8.25); ax.set_ylim(0, 2.95); ax.axis("off")
    save(f, "w05-p2")

@fig("w05-p3")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.9), constrained_layout=True)
    labs = [r"$\mu_1$", r"$\mu_2$", r"$\mu_3$", r"$\mu_4$"]; pos = [(0, 1), (1, 1), (0, 0), (1, 0)]
    lpos = [(0.75, 1.78), (1.25, 1.78), (0.75, 0.78), (1.76, 0.78)]
    for (x, y), (lx, ly), lab in zip(pos, lpos, labs):
        a1.add_patch(Rectangle((x, y), 1, 1, fc="#f3efe4", ec=INK))
        a1.text(lx, ly, lab, ha="center", va="center", fontsize=12.5, color=INK)
    for y, lab in ((1.5, "top"), (0.5, "bottom")):
        arrow(a1, (-0.35, y), (2.35, y), TEAL, lw=1.4); a1.text(2.46, y, lab, va="center", color=TEAL, fontsize=12.5)
    for x, lab in ((0.5, "left"), (1.5, "right")):
        arrow(a1, (x, 2.35), (x, -0.35), TEAL, lw=1.4); a1.text(x, -0.48, lab, ha="center", va="top", color=TEAL, fontsize=12.5)
    arrow(a1, (-0.25, 2.25), (2.25, -0.25), ACC, lw=1.8)
    a1.text(2.35, -0.60, "diagonal", color=ACC, fontsize=11.5, ha="center")
    a1.set_xlim(-0.55, 2.95); a1.set_ylim(-0.95, 2.45); a1.set_aspect("equal"); a1.axis("off")
    a1.set_title("Beams through a 2 × 2 slice", color=INK, fontsize=12.5)
    for (x, y), lab in zip(pos, labs):
        a2.add_patch(Rectangle((x, y), 1, 1, fc="#f3efe4", ec=INK))
        a2.text(x + 0.5, y + 0.5, lab + " = ?", ha="center", va="center", fontsize=12.5, color=INK)
    for y, v in ((1.5, "0.38"), (0.5, "0.59")):
        a2.text(2.15, y, f"beam {v}", va="center", color=TEAL, fontsize=11.5)
    for x, v in ((0.5, "0.38"), (1.5, "0.59")):
        a2.text(x, -0.15, f"beam\n{v}", ha="center", va="top", color=TEAL, fontsize=11.5)
    a2.text(1.20, 2.30, r"diagonal: $\sqrt{2}\,(\mu_1+\mu_4)=0.59\sqrt{2}$", color=ACC, fontsize=11.5, ha="center")
    a2.set_xlim(-0.35, 3.55); a2.set_ylim(-0.95, 2.65); a2.set_aspect("equal"); a2.axis("off")
    a2.set_title("The five measurements (cm⁻¹ × cm)", color=INK, fontsize=12.5)
    save(f, "w05-p3")

# ------------------------------------------------------------------ Week 6
@fig("w06-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 3.6), constrained_layout=True)
    a = np.array([5.670, 0]); be = np.radians(118.60); c = 6.533 * np.array([np.cos(be), np.sin(be)]); c2 = c + 2 * a
    ax.add_patch(Polygon([[0, 0], a, a + c, c], fc=TEAL, alpha=0.25, ec=TEAL, lw=1.5))
    ax.add_patch(Polygon([[0, 0], a, a + c2, c2], fc=ACC, alpha=0.15, ec=ACC, lw=1.5, ls="--"))
    arrow(ax, (0, 0), tuple(a), INK); ax.text(2.6, -0.75, r"$\mathbf{a}$", color=INK, fontsize=13)
    arrow(ax, (0, 0), tuple(c), TEAL); ax.text(c[0] - 0.25, c[1] + 0.55, r"$\mathbf{c}$", color=TEAL, fontsize=13, ha="center")
    arrow(ax, (0, 0), tuple(c2), ACC); ax.text(c2[0] + 0.4, c2[1] + 0.60, r"$\mathbf{c}'=\mathbf{c}+2\mathbf{a}$", color=ACC, fontsize=12, ha="center")
    ax.add_patch(Arc((0, 0), 2.4, 2.4, theta1=0, theta2=118.6, color=TEAL))
    ax.text(1.05, 1.85, r"$\beta=118.6^\circ$", color=TEAL, fontsize=11.5, ha="center")
    ax.add_patch(Arc((0, 0), 4.2, 4.2, theta1=0, theta2=34.93, color=ACC))
    ax.text(2.35, 0.70, r"$\beta'$", color=ACC, fontsize=12, ha="left")
    ax.plot([-4, 18], [c[1], c[1]], color=MUTED, lw=0.8, ls=":"); ax.text(15.2, c[1] + 0.55, "same height", color=MUTED, fontsize=11.5, ha="center")
    ax.set_xlim(-4.5, 19); ax.set_ylim(-1.8, 7.2); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w06-p1")

@fig("w06-p2")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.9), constrained_layout=True, gridspec_kw={"width_ratios": [1.15, 1]})
    for (o, p, q), col, lab in ((((0, 0), (319.6, 1214), (3226.56, 693.44)), TEAL, "660 / 940 nm"),
                                (((0, 0), (816, 1214), (761.72, 693.44)), GOLD, "800 / 940 nm")):
        p, q = np.array(p), np.array(q)
        a1.add_patch(Polygon([[0, 0], p, p + q, q], fc=col, alpha=0.18, ec=col, lw=1.4, label=lab))
        arrow(a1, (0, 0), tuple(p), col, lw=1.5); arrow(a1, (0, 0), tuple(q), col, lw=1.5)
    a1.text(300, 1460, "with", color=TEAL, fontsize=11.5, ha="center")
    a1.text(1060, 1400, "with", color=GOLD, fontsize=11.5, ha="center")
    a1.text(3150, 480, "without", color=TEAL, fontsize=11.5, ha="center")
    a1.text(1110, 470, "without", color=GOLD, fontsize=11.5, ha="center")
    a1.set_xlabel("absorption at the first wavelength"); a1.set_ylabel("absorption at 940 nm")
    a1.set_xlim(0, 3700); a1.set_ylim(0, 2800)
    a1.legend(frameon=False, loc="upper right", handlelength=1.4)
    a1.set_title("Columns of $E$ and the area they span", color=INK, fontsize=12.5)
    wl = [660, 800, 940]; hbo = [319.6, 816, 1214]; hb = [3226.56, 761.72, 693.44]
    a2.plot(wl, hbo, "o-", color=ACC, lw=2, label="with oxygen")
    a2.plot(wl, hb, "s--", color=BLUE, lw=2, label="without oxygen")
    a2.set_yscale("log"); a2.set_xticks(wl); a2.set_xlabel("wavelength (nm)"); a2.set_ylabel("absorption")
    a2.legend(frameon=False, loc="upper right", handlelength=1.4)
    a2.set_title("Three tabulated wavelengths", color=INK, fontsize=12.5)
    save(f, "w06-p2")

def _ortho(lat, lon, lat0, lon0):
    lat, lon = np.radians(lat), np.radians(lon); lat0, lon0 = np.radians(lat0), np.radians(lon0)
    x = np.cos(lat) * np.sin(lon - lon0); y = np.cos(lat0) * np.sin(lat) - np.sin(lat0) * np.cos(lat) * np.cos(lon - lon0)
    vis = np.sin(lat0) * np.sin(lat) + np.cos(lat0) * np.cos(lat) * np.cos(lon - lon0) > 0
    return x, y, vis

@fig("w06-p3")
def _():
    import shapefile
    shp = Path(__import__("site").getsitepackages()[0]) / "geopandas/datasets/naturalearth_lowres/naturalearth_lowres.shp"
    lat0, lon0 = -8, -150
    f = plt.figure(figsize=(7.4, 4.8))
    ax = f.add_axes([0.015, 0.02, 0.57, 0.96])
    ax.add_patch(Circle((0, 0), 1, fc="#e3eef2", ec=MUTED, lw=1))
    for sh in shapefile.Reader(str(shp)).shapes():
        pts = np.array(sh.points); parts = list(sh.parts) + [len(pts)]
        for a_, b_ in zip(parts[:-1], parts[1:]):
            ring = pts[a_:b_]; x, y, vis = _ortho(ring[:, 1], ring[:, 0], lat0, lon0)
            if vis.all():
                ax.add_patch(Polygon(np.column_stack([x, y]), fc="#c9d8cc", ec="#9fb3a5", lw=0.5))
            elif vis.any():
                xs, ys = np.where(vis, x, np.nan), np.where(vis, y, np.nan); ax.plot(xs, ys, color="#9fb3a5", lw=0.6)
    for la in range(-60, 90, 30):
        lo = np.linspace(-180, 180, 361); x, y, v = _ortho(np.full_like(lo, la), lo, lat0, lon0); ax.plot(np.where(v, x, np.nan), np.where(v, y, np.nan), color="#d5dfe3", lw=0.5)
    for lo_ in range(-180, 180, 30):
        la = np.linspace(-90, 90, 181); x, y, v = _ortho(la, np.full_like(la, lo_), lat0, lon0); ax.plot(np.where(v, x, np.nan), np.where(v, y, np.nan), color="#d5dfe3", lw=0.5)
    def unit(la, lo):
        la, lo = np.radians(la), np.radians(lo); return np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])
    cities = [("Honolulu", 21.300, -157.850), ("Hanga Roa", -27.133, -109.417), ("Auckland", -36.8492, 174.7653)]
    vecs = [unit(la, lo) for _, la, lo in cities]
    arc_pts = []
    for i in range(3):
        p, q = vecs[i], vecs[(i + 1) % 3]; om = np.arccos(np.clip(p @ q, -1, 1))
        for t in np.linspace(0, 1, 60):
            v = (np.sin((1 - t) * om) * p + np.sin(t * om) * q) / np.sin(om)
            arc_pts.append((np.degrees(np.arcsin(v[2])), np.degrees(np.arctan2(v[1], v[0]))))
    arc_pts = np.array(arc_pts); x, y, _v = _ortho(arc_pts[:, 0], arc_pts[:, 1], lat0, lon0)
    ax.add_patch(Polygon(np.column_stack([x, y]), fc=ACC, alpha=0.18, ec=ACC, lw=2))
    lbbox = dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.85)
    label_pos = {"Honolulu": (-0.07, 0.13, "right"), "Hanga Roa": (0.0, -0.14, "center"), "Auckland": (0.0, -0.14, "center")}
    for name, la, lo in cities:
        x, y, _v = _ortho(la, lo, lat0, lon0); ax.plot(x, y, "o", color=ACC, ms=6)
        dx, dy, ha = label_pos[name]
        ax.text(x + dx, y + dy, name, color=INK, fontsize=11.5, ha=ha, va="center", bbox=lbbox)
    ax.text(0.02, -0.03, "Polynesian\nTriangle", color=ACC, fontsize=11.5, ha="center", va="center", bbox=lbbox)
    ins = f.add_axes([0.64, 0.14, 0.34, 0.72]); ins.add_patch(Circle((0, 0), 1, fc="none", ec=MUTED))
    for (name, la, lo), lab in zip(cities, (r"$\mathbf{h}$", r"$\mathbf{r}$", r"$\mathbf{a}$")):
        x, y, _v = _ortho(la, lo, lat0, lon0); arrow(ins, (0, 0), (x, y), INK, lw=1.5)
        ins.text(x * 1.22, y * 1.22, lab, ha="center", va="center", fontsize=13)
    ins.plot(0, 0, "o", color=INK, ms=3.5); ins.set_xlim(-1.42, 1.42); ins.set_ylim(-1.42, 1.42); ins.set_aspect("equal"); ins.axis("off")
    ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w06-p3")

# ------------------------------------------------------------------ Week 7
@fig("w07-p1")
def _():
    f, ax = plt.subplots(figsize=(5.6, 4.8), constrained_layout=True)
    centers = {1: (-0.55, 0.35), 2: (0.55, 0.35), 3: (0, -0.55)}
    for k, (x, y) in centers.items():
        ax.add_patch(Circle((x, y), 1.0, fc=TEAL, alpha=0.12, ec=TEAL, lw=2))
    ax.text(-1.65, 1.18, "check 1", color=TEAL, fontsize=11.5, ha="center")
    ax.text(1.65, 1.18, "check 2", color=TEAL, fontsize=11.5, ha="center")
    ax.text(0, -1.80, "check 3", color=TEAL, fontsize=11.5, ha="center")
    places = {1: (-0.95, 0.65), 2: (0.95, 0.65), 4: (0, -1.05), 3: (0, 0.8), 5: (-0.62, -0.38), 6: (0.62, -0.38), 7: (0, 0.0)}
    for pos, (x, y) in places.items():
        ax.add_patch(Circle((x, y), 0.2, fc="white", ec=INK, lw=1))
        ax.text(x, y + 0.02, f"{pos}", ha="center", va="center", fontsize=12, color=INK, weight="bold")
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.05, 1.55); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w07-p1")

@fig("w07-p2")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    t = np.linspace(0, 48, 1000)
    m2 = 0.491 * np.cos(np.radians(28.984104 * t - 309.4)); k1 = 0.366 * np.cos(np.radians(15.041069 * t - 99.3))
    ax.plot(t, m2, color=TEAL, lw=1.3, ls="--", label="M2: 0.491 m, period 12.42 h")
    ax.plot(t, k1, color=GOLD, lw=1.5, ls="-.", label="K1: 0.366 m, period 23.93 h")
    ax.plot(t, m2 + k1, color=INK, lw=2.4, label="$h(t)$ = M2 + K1")
    h12 = 0.491 * np.cos(np.radians(28.984104 * 12 - 309.4)) + 0.366 * np.cos(np.radians(15.041069 * 12 - 99.3))
    ax.plot([12], [h12], "o", color=ACC, ms=7)
    ax.annotate("$t=12$ h", (12, h12), xytext=(15, 1.04), color=ACC, fontsize=11.5, ha="center",
                arrowprops=dict(arrowstyle="->", color=ACC))
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("hours after the reference time"); ax.set_ylabel("height above mean (m)"); ax.set_xlim(0, 48); ax.set_ylim(-1.0, 1.25)
    ax.set_xticks(range(0, 49, 6))
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              handlelength=1.5, columnspacing=1.2)
    save(f, "w07-p2")

@fig("w07-p3")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.4), constrained_layout=True)
    pos = {"ClO": (-1.6, 1.0), "(ClO)$_2$": (1.6, 1.0), "ClOO": (1.6, -1.0), "Cl": (-1.6, -1.0)}
    for name, (x, y) in pos.items():
        ax.add_patch(FancyBboxPatch((x - 0.55, y - 0.28), 1.1, 0.56, boxstyle="round,pad=0.05", fc=LIGHT, ec=TEAL, lw=1.5))
        ax.text(x, y, name, ha="center", va="center", fontsize=13, color=INK)
    def edge(p, q, lab, side, w):
        p, q = np.array(p, float), np.array(q, float); dv = (q - p) / np.linalg.norm(q - p)
        arrow(ax, tuple(p + 0.7 * dv), tuple(q - 0.7 * dv), INK, lw=1.8)
        mid = (p + q) / 2 + np.array(side)
        ax.text(*mid, lab, ha="center", va="center", fontsize=11.5, color=INK)
        ax.text(*(mid + np.array(side) * 0.9), w, ha="center", va="center", fontsize=12.5, color=ACC)
    edge(pos["ClO"], pos["(ClO)$_2$"], "ClO + ClO → (ClO)$_2$", (0, 0.40), "$x_1$")
    edge(pos["(ClO)$_2$"], pos["ClOO"], "sunlight:\n→ ClOO + Cl", (0.85, 0), "$x_2$")
    edge(pos["ClOO"], pos["Cl"], "ClOO → Cl + O$_2$", (0, -0.40), "$x_3$")
    edge(pos["Cl"], pos["ClO"], "Cl + O$_3$\n→ ClO + O$_2$", (-0.95, 0), "$x_4$")
    ax.text(0, 0.05, "every Cl species\nreturns", ha="center", va="center", fontsize=11.5, color=ACC)
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-1.85, 1.95); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w07-p3")

# ------------------------------------------------------------------ Week 8
@fig("w08-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    rows = [(r"translation ($\lambda=0$)", (1, 1, 1), None),
            (r"symmetric stretch ($\lambda=k/m_O$)", (-1, 0, 1), "1333 cm⁻¹"),
            (r"antisymmetric stretch ($\lambda=k(1/m_O+2/m_C)$)", (1, -1.6, 1), "2349 cm⁻¹")]
    xs = [0, 2.2, 4.4]
    rads = (0.32, 0.27, 0.32)
    for r, (title, v, freq) in enumerate(rows):
        y = -1.7 * r
        ax.plot([xs[0] + rads[0], xs[1] - rads[1]], [y, y], color="#b7c2bb", lw=3, zorder=0)
        ax.plot([xs[1] + rads[1], xs[2] - rads[2]], [y, y], color="#b7c2bb", lw=3, zorder=0)
        for x, lab, col, rad in zip(xs, ("O", "C", "O"), (ACC, INK, ACC), rads):
            ax.add_patch(Circle((x, y), rad, fc=col, ec="white", zorder=2))
            ax.text(x, y, lab, ha="center", va="center", color="white", fontsize=12, zorder=3)
        for x, comp in zip(xs, v):
            if comp:
                arrow(ax, (x, y + 0.48), (x + 0.42 * comp, y + 0.48), TEAL, lw=2)
        ax.text(-0.6, y + 0.85, title, color=INK, fontsize=12.5)
        if freq:
            ax.text(5.4, y, f"measured {freq}", va="center", color=MUTED, fontsize=11.5)
    ax.set_xlim(-0.8, 8.6); ax.set_ylim(-4.1, 1.25); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w08-p1")

@fig("w08-p2")
def _():
    A = np.array([[0, 0, 0, 4.665, 61.896], [0.675, 0.703, 0, 0, 0], [0, 0.047, 0.657, 0, 0], [0, 0, 0.019, 0.682, 0], [0, 0, 0, 0.061, 0.8091]])
    n = np.array([0, 0, 0, 0, 1000.]); hist = [n]
    for _k in range(60): n = A @ n; hist.append(n)
    hist = np.array(hist); tot = hist.sum(1); share = hist / tot[:, None]
    f, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.9), constrained_layout=True)
    names = ["eggs", "small juv.", "large juv.", "subadult", "adult"]; cols = [GOLD, TEAL, BLUE, ACC, INK]
    for i in range(5):
        a1.plot(np.arange(61)[1:], 100 * share[1:, i], color=cols[i], lw=2)
        a1.text(63, 100 * share[60, i], names[i], color=cols[i], fontsize=11, va="center", ha="left")
    a1.set_yscale("log"); a1.set_ylim(0.05, 150); a1.set_xlim(0, 86)
    a1.set_xticks([0, 20, 40, 60]); a1.set_xlabel("years"); a1.set_ylabel("share of population (%)")
    a1.set_title("Stage mix settles to $\\mathbf{w}$", color=INK, fontsize=12.5)
    a2.semilogy(tot, color=INK, lw=2)
    a2.semilogy(np.arange(61), tot[40] * 0.95158 ** (np.arange(61) - 40), color=ACC, ls="--", lw=1.2,
                label=r"constant slope $\lambda$")
    a2.set_xlabel("years"); a2.set_ylabel("total females (start: 1000)"); a2.legend(frameon=False, loc="upper right", handlelength=1.5)
    a2.set_title("Total shrinks by $\\lambda$ each year", color=INK, fontsize=12.5)
    save(f, "w08-p2")

@fig("w08-p3")
def _():
    f, ax = plt.subplots(figsize=(5.6, 4.8), constrained_layout=True)
    E = np.array([[2.3434, -0.2342], [-0.2342, 2.6138]]); lam, V = np.linalg.eigh(E)
    th = np.linspace(0, 2 * np.pi, 400); pts = V @ np.vstack([np.cos(th) / np.sqrt(lam[0]), np.sin(th) / np.sqrt(lam[1])])
    ax.fill(pts[0], pts[1], color=LIGHT); ax.plot(pts[0], pts[1], color=TEAL, lw=2)
    v_axis = V[:, 0] * np.sign(V[0, 0]); v_perp = V[:, 1] * np.sign(V[1, 1])
    arrow(ax, (0, 0), tuple(v_axis / np.sqrt(lam[0])), ACC, lw=2.4)
    ax.text(0.80, 0.70, "optic axis\n(smaller $\\lambda$)", color=ACC, fontsize=11, ha="right", va="center")
    arrow(ax, (0, 0), tuple(v_perp / np.sqrt(lam[1])), INK, lw=2.2)
    ax.text(-0.80, 0.70, "larger\neigenvalue", color=INK, fontsize=11, ha="left", va="center")
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=30, color=ACC))
    ax.text(0.27, 0.03, r"$\theta$", color=ACC, fontsize=12)
    ax.add_patch(Arc((0, 0), 0.34, 0.34, theta1=30, theta2=120, color=MUTED))
    ax.text(0.04, 0.14, "90°", color=MUTED, fontsize=11)
    ax.axhline(0, color=MUTED, lw=0.7); ax.axvline(0, color=MUTED, lw=0.7)
    ax.text(0.68, -0.07, "$x$", color=MUTED, fontsize=12); ax.text(0.02, 0.68, "$y$", color=MUTED, fontsize=12)
    ax.text(-0.75, -0.74, r"$\mathbf{x}^TE\mathbf{x}=1$", color=TEAL, fontsize=12.5)
    ax.set_xlim(-0.85, 0.85); ax.set_ylim(-0.85, 0.85); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w08-p3")

# ------------------------------------------------------------------ Week 9
@fig("w09-p1")
def _():
    f, (ax, ins) = plt.subplots(1, 2, figsize=(7.4, 4.2), constrained_layout=True,
                                gridspec_kw={"width_ratios": [1, 1.25]})
    pr = {"A": 0.3725, "B": 0.1958, "C": 0.3941, "D": 0.0375}
    pos = {"A": (0, 1.6), "B": (2.4, 1.9), "C": (1.4, 0), "D": (-1.0, -0.9)}
    rad = {k: 0.9 * np.sqrt(v) for k, v in pr.items()}
    for k, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), rad[k], fc=ACC if k == "C" else TEAL, ec="white"))
        big = rad[k] > 0.3
        ax.text(x if big else x - 0.32, y + 0.03 if big else y, k, ha="center", va="center",
                color="white" if big else INK, fontsize=13 if big else 12)
    for a_, b_ in (("A", "B"), ("A", "C"), ("B", "C"), ("C", "A"), ("D", "C")):
        p, q = np.array(pos[a_]), np.array(pos[b_]); dv = (q - p) / np.linalg.norm(q - p)
        nrm = np.array([-dv[1], dv[0]]) * (0.09 if (a_, b_) in (("A", "C"), ("C", "A")) else 0)
        arrow(ax, tuple(p + (rad[a_] + 0.03) * dv + nrm), tuple(q - (rad[b_] + 0.04) * dv + nrm), INK, lw=1.6)
    ax.set_xlim(-1.65, 3.1); ax.set_ylim(-1.35, 2.55); ax.set_aspect("equal"); ax.axis("off")
    d = 0.85; L = np.array([[0, 0, 1, 0], [0.5, 0, 0, 0], [0.5, 1, 0, 1], [0, 0, 0, 0]]); G = d * L + (1 - d) / 4
    x = np.linalg.solve(np.eye(4) - d * L, np.full(4, (1 - d) / 4)); v = np.array([0, 0, 0, 1.]); dist = []
    for _k in range(16): dist.append(np.abs(v - x).sum()); v = G @ v
    ins.semilogy(dist, "o-", color=INK, ms=3.5, lw=1.2, label="start on D")
    ins.semilogy(np.arange(16), dist[2] * 0.601 ** (np.arange(16) - 2), color=ACC, ls="--", lw=1.2,
                 label=r"factor $|\lambda|$ per click")
    ins.set_xlabel("clicks $k$"); ins.set_ylabel("distance to steady-state vector")
    ins.legend(frameon=False, loc="upper right", handlelength=1.5)
    ins.set_title("Convergence", color=INK, fontsize=12.5)
    save(f, "w09-p1")

@fig("w09-p2")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.9), constrained_layout=True,
                               gridspec_kw={"width_ratios": [1, 1.2]})
    phi = (1 + np.sqrt(5)) / 2; ang = 2 * np.pi * (1 - 1 / phi); k = np.arange(1, 501)
    a1.scatter(np.sqrt(k) * np.cos(k * ang), np.sqrt(k) * np.sin(k * ang), s=10 + 0.03 * k, color=GOLD, edgecolor="#8a6a1f", lw=0.4)
    a1.set_aspect("equal"); a1.axis("off"); a1.set_title("Seed head: one fixed angle", color=INK, fontsize=12.5)
    F = [1, 1]
    while len(F) < 16: F.append(F[-1] + F[-2])
    rat = [F[i + 1] / F[i] for i in range(15)]
    a2.plot(range(1, 16), rat, "o-", color=TEAL, lw=1.6); a2.axhline(phi, color=ACC, ls="--")
    a2.text(9, 1.82, r"dominant eigenvalue $\varphi$", color=ACC, fontsize=11.5, ha="center")
    a2.set_xlabel("$n$"); a2.set_ylabel("$F_{n+1}/F_n$"); a2.set_ylim(0.9, 2.1)
    a2.set_title("Ratios approach $\\varphi$", color=INK, fontsize=12.5)
    save(f, "w09-p2")

@fig("w09-p3")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    k = np.linspace(0, 150, 600); l1, l2 = 98 / 99, 21 / 22
    m = l1 ** k; h = 2 / 7 * (l1 ** k - l2 ** k)
    ax.plot(k, m, color=TEAL, lw=2.2, label="Lake Michigan, $m_k$"); ax.plot(k, h, color=ACC, lw=2.2, ls="--", label="Lake Huron, $h_k$")
    ax.text(108, 0.78, "after the fast mode fades,\n$h_k$ follows $m_k$ at a fixed ratio", color=ACC, fontsize=11.5,
            ha="center", va="center")
    ax.set_xlabel("years after the pollutant enters Lake Michigan"); ax.set_ylabel("fraction of the initial amount")
    ax.set_xlim(0, 150); ax.set_ylim(0, 1.05)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, handlelength=1.5)
    save(f, "w09-p3")

# ------------------------------------------------------------------ Week 10
@fig("w10-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.4), constrained_layout=True)
    names = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn"]
    a = np.array([57.9, 108.2, 149.6, 228.0, 778.5, 1432.0]); T = np.array([88.0, 224.7, 365.2, 687.0, 4331, 10747])
    x, y = np.log10(a), np.log10(T); m, c = np.polyfit(x, y, 1)
    xx = np.linspace(1.6, 3.6, 50); ax.plot(xx, m * xx + c, color=TEAL, lw=1.8, label="least-squares fit")
    ax.plot(x, y, "o", color=INK, ms=7, label="six classical planets")
    offsets = [(0.05, -0.20), (0.05, -0.20), (0.05, -0.20), (0.05, -0.20), (0.05, -0.20), (0.04, -0.20)]
    for xi, yi, nm, (dx, dy) in zip(x, y, names, offsets):
        ax.text(xi + dx, yi + dy, nm, color=INK, fontsize=11.5, ha="left", va="center")
    xu, yu = np.log10(2867.0), np.log10(30589)
    ax.plot([xu], [yu], "*", color=ACC, ms=14, label="Uranus (not in fit)")
    ax.text(xu - 0.10, yu + 0.18, "Uranus", color=ACC, fontsize=11.5, ha="right", va="center")
    ax.set_xlabel(r"$x=\log_{10}a$  ($a$ in $10^6$ km)"); ax.set_ylabel(r"$y=\log_{10}T$  ($T$ in days)")
    ax.set_xlim(1.6, 3.65); ax.set_ylim(1.65, 4.85)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              handlelength=1.5, columnspacing=1.2)
    save(f, "w10-p1")

@fig("w10-p2")
def _():
    f, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    yv = np.array([16.5, 17.1, 19.5, 23.0, 26.3, 28.3, 28.9, 28.7, 27.9, 25.7, 22.2, 18.2]); k = np.arange(12)
    c = np.cos(2 * np.pi * k / 12); s = np.sin(2 * np.pi * k / 12); a0, a1, b1 = yv.mean(), yv @ c / 6, yv @ s / 6
    t = np.linspace(-0.3, 11.6, 400); fit = a0 + a1 * np.cos(2 * np.pi * t / 12) + b1 * np.sin(2 * np.pi * t / 12)
    ax.plot(t, fit, color=TEAL, lw=2, label="least-squares fit")
    fk = a0 + a1 * c + b1 * s
    for ki in k: ax.plot([ki, ki], [fk[ki], yv[ki]], color=ACC, lw=1.4)
    ax.plot(k, yv, "o", color=INK, ms=6, label="monthly normals, 1991–2020")
    ax.axhline(a0, color=MUTED, ls="--", lw=1.1, label="mean of the months")
    ax.set_xticks(k); ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.set_ylabel("mean temperature (°C)"); ax.set_ylim(15, 31.5)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              handlelength=1.5, columnspacing=1.2)
    save(f, "w10-p2")

@fig("w10-p3")
def _():
    f, ax = plt.subplots(figsize=(5.8, 4.8), constrained_layout=True)
    pos = {"ARG": (-1.6, 1.2), "POL": (1.6, 1.2), "MEX": (1.6, -1.2), "KSA": (-1.6, -1.2)}
    names = {"ARG": "Argentina", "POL": "Poland", "MEX": "Mexico", "KSA": "Saudi Arabia"}
    games = [("ARG", "KSA", "1–2"), ("MEX", "POL", "0–0"), ("POL", "KSA", "2–0"),
             ("ARG", "MEX", "2–0"), ("ARG", "POL", "2–0"), ("MEX", "KSA", "2–1")]
    lpos = {("POL", "KSA"): (-0.52, -0.39), ("ARG", "MEX"): (0.52, -0.39)}
    for a_, b_, score in games:
        p, q = np.array(pos[a_]), np.array(pos[b_]); hi = (a_, b_) == ("ARG", "KSA")
        dv = (q - p) / np.linalg.norm(q - p)
        ax.plot(*np.column_stack([p + 0.45 * dv, q - 0.45 * dv]), color=ACC if hi else TEAL,
                lw=2.6 if hi else 1.6, zorder=1)
        mid = lpos.get((a_, b_), (p + q) / 2)
        ax.text(*mid, f"{a_}–{b_}\n{score}", ha="center", va="center", fontsize=11, color=ACC if hi else INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none"), zorder=3)
    for k_, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.42, fc=LIGHT, ec=TEAL, lw=1.6, zorder=2))
        ax.text(x, y + 0.02, f"$r_{{\\mathrm{{{k_}}}}}$", ha="center", va="center", fontsize=11.5, color=INK, zorder=4)
        ax.text(x, y + (0.64 if y > 0 else -0.64), names[k_], ha="center", va="center", fontsize=11.5, color=INK)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.15, 2.05); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w10-p3")

def _draw(name):
    FIGS[name]()
    return name

if __name__ == "__main__":
    names = sys.argv[1:] or sorted(FIGS)
    workers = min(len(names), os.cpu_count() or 1, 8)
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            list(pool.map(_draw, names))
    else:
        for n in names:
            _draw(n)
    print(f"Drew {len(names)} figures into {OUT}")
