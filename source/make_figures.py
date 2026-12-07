#!/usr/bin/env python3
"""Draw one model figure per problem from the model equations (Matplotlib, SVG)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle, Polygon, FancyArrowPatch, FancyBboxPatch, Rectangle, Wedge, Arc
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

OUT = Path(__file__).resolve().parents[1] / "dist" / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
PNG = Path(__file__).resolve().parent / "figures_png"  # raster copies for the PDFs (not served)
PNG.mkdir(exist_ok=True)
INK, TEAL, ACC, MUTED, LIGHT, GOLD = "#173d38", "#1d7165", "#c55d40", "#60726a", "#e4eee6", "#b8892b"
plt.rcParams.update({"font.size": 10.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                     "svg.fonttype": "path", "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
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
    f.savefig(OUT / f"{name}.svg", bbox_inches="tight", pad_inches=0.08)
    f.savefig(PNG / f"{name}.png", bbox_inches="tight", pad_inches=0.08, dpi=150)
    plt.close(f)

BLUE = "#4a78a8"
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
    f, ax = plt.subplots(figsize=(8.5, 4.2))
    cmax = 50 / 0.26
    c = np.linspace(0, 205, 300)
    u = 150000 / 529 + 2 * c / 529; d = (50 - 0.26 * c) / 0.46; m = (50 - 0.26 * c) / 0.60
    ok = c <= cmax
    ax.axvspan(0, cmax, color=LIGHT, zorder=0)
    for y, col, lab in ((u, INK, "urea $u$"), (d, TEAL, "DAP $d$"), (m, ACC, "muriate of potash $m$")):
        ax.plot(c[ok], y[ok], color=col, lw=2.2, label=lab)
        ax.plot(c[~ok], y[~ok], color=col, lw=1.2, ls=":")
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.plot([cmax], [0], "o", color=INK, ms=5)
    ax.annotate("$c=50/0.26\\approx192.3$", (cmax, 0), (128, 40), color=INK, fontsize=10,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.text(8, 255, "$u\\approx283.55+0.0038\\,c$", color=INK, fontsize=10)
    ax.text(95, -38, "admissible blends: every amount $\\geq 0$", color=TEAL, fontsize=9.5, ha="center")
    ax.set_xlabel("10:26:26 complex, $c$ (kg/ha)"); ax.set_ylabel("product (kg/ha)")
    ax.set_xlim(0, 205); ax.set_ylim(-55, 310); ax.legend(frameon=False, loc="center right", fontsize=9.5)
    save(f, "w02-p1")

@fig("w02-p2")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.0), gridspec_kw={"width_ratios": [1, 1.1]})
    atoms = ["C", "H", "O"]; left = [24, 52, 74]; right = [24, 52, 74]
    x = np.arange(3)
    a1.bar(x - 0.18, left, 0.34, color=TEAL, label="2 C$_{12}$H$_{26}$ + 37 O$_2$")
    a1.bar(x + 0.18, right, 0.34, color=ACC, label="24 CO$_2$ + 26 H$_2$O")
    for i in range(3):
        a1.text(x[i] - 0.18, left[i] + 1.5, str(left[i]), ha="center", color=TEAL, fontsize=9.5)
        a1.text(x[i] + 0.18, right[i] + 1.5, str(right[i]), ha="center", color=ACC, fontsize=9.5)
    a1.set_xticks(x); a1.set_xticklabels(atoms); a1.set_ylabel("atoms"); a1.set_ylim(0, 92)
    a1.legend(frameon=False, fontsize=9, loc="upper left"); a1.set_title("Each atom balances", color=INK, fontsize=11)
    t = np.linspace(0, 3, 50); v = np.array([1, 18.5, 12, 13])
    labs = ["$x_1$ (fuel)", "$x_2$ (O$_2$)", "$x_3$ (CO$_2$)", "$x_4$ (H$_2$O)"]; cols = [INK, TEAL, ACC, GOLD]
    for vi, lab, col, dy in zip(v, labs, cols, (-1.2, -1.2, -3.0, 1.0)):
        a2.plot(t, vi * t, color=col, lw=2, label=lab)
        a2.plot([2], [2 * vi], "o", color=col, ms=6)
        a2.text(2.07, 2 * vi + dy, f"{int(2 * vi)}", color=col, fontsize=9.5)
    a2.axvline(2, color=MUTED, lw=0.8, ls="--"); a2.text(2.05, 52, "$t=2$", color=MUTED, fontsize=10)
    a2.set_xlabel("parameter $t$"); a2.set_ylabel("coefficient"); a2.set_xlim(0, 3); a2.set_ylim(0, 58)
    a2.legend(frameon=False, fontsize=9, loc="upper left")
    a2.set_title(r"Solutions $\mathbf{x}=t\,(1,\,18.5,\,12,\,13)$", color=INK, fontsize=11)
    save(f, "w02-p2")

@fig("w02-p3")
def _():
    f, ax = plt.subplots(figsize=(10, 3.6))
    y0 = 0
    nodes = {"Mongalla": 0, "Malakal": 3.2, "Khartoum": 5.2, "Atbara\nmouth": 6.8, "Dongola": 9}
    ax.plot([0, 9], [y0, y0], color=BLUE, lw=5, solid_capstyle="round", zorder=1)
    for name, x in nodes.items():
        ax.plot([x], [y0], "o", color=INK, ms=7, zorder=3)
        ax.text(x, y0 - 0.5, name, ha="center", va="top", color=INK, fontsize=9.5)
    ax.add_patch(Ellipse((1.4, y0), 1.5, 0.7, fc="#cfe0c4", ec=TEAL, zorder=2)); ax.text(1.4, y0, "Sudd", ha="center", va="center", color=INK, fontsize=10, zorder=4)
    for x, lab in ((1.4, "loss $L$"), (7.9, "loss $E$")):
        arrow(ax, (x, y0 + 0.3), (x, y0 + 1.3), ACC); ax.text(x + 0.1, y0 + 1.0, lab, color=ACC, fontsize=10.5, style="italic")
    for x, lab in ((2.5, "Sobat $S$"), (5.2, "Blue Nile 50.1"), (6.8, "Atbara 10.6")):
        arrow(ax, (x + 0.9, y0 - 1.6), (x + 0.05, y0 - 0.12), BLUE, lw=2.5)
        ax.text(x + 0.95, y0 - 1.75, lab, color=BLUE, fontsize=10, va="top")
    for x, lab in ((0.2, "33.1"), (2.3, ""), (3.9, "29.6"), (8.4, "82.7")):
        if lab:
            ax.text(x + 0.25, y0 + 0.18, lab, color=INK, fontsize=10)
    arrow(ax, (8.7, y0), (9.6, y0), BLUE, lw=3); ax.text(9.65, y0, "to Egypt", va="center", color=MUTED, fontsize=9.5)
    ax.text(0, 1.6, "Gauged flows in km³/yr; unknowns in italics (not to scale)", color=MUTED, fontsize=9.5)
    ax.set_xlim(-0.5, 10.6); ax.set_ylim(-2.4, 1.9); ax.axis("off")
    save(f, "w02-p3")

# ------------------------------------------------------------------ Week 3
@fig("w03-p1")
def _():
    f, ax = plt.subplots(figsize=(8, 4.2))
    comps = [("gold", GOLD, [6, 0, 0]), ("silver", "#9aa6ab", [505, 507, 0]), ("bronze alloy", "#b0693a", [0, 0, 437]),
             ("Eiffel Tower iron", "#4b4f52", [18, 18, 18])]
    x = np.arange(3); bottom = np.zeros(3)
    for lab, col, vals in comps:
        ax.bar(x, vals, 0.55, bottom=bottom, color=col, label=lab, edgecolor="white", lw=0.8)
        for i, v in enumerate(vals):
            if v > 18:
                ax.text(x[i], bottom[i] + v / 2, f"{v} g", ha="center", va="center", color="white", fontsize=9.5)
        bottom += vals
    ax.annotate("6 g of gold plating", (0 + 0.28, 529), (0.45, 575), color=INK, fontsize=9.5, arrowprops=dict(arrowstyle="->", color=MUTED))
    for i, tot in enumerate([529, 525, 455]):
        ax.text(x[i], tot + 10, f"total {tot} g", ha="center", color=INK, fontsize=9.5)
    ax.set_xticks(x); ax.set_xticklabels([r"gold medal $\mathbf{g}$", r"silver medal $\mathbf{s}$", r"bronze medal $\mathbf{b}$"])
    ax.annotate("18 g of iron in every medal", (2 + 0.28, 446), (1.45, 575), color=INK, fontsize=9.5, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_ylabel("grams"); ax.set_ylim(0, 640); ax.set_xlim(-0.5, 3.6); ax.legend(frameon=False, fontsize=9, loc="center right")
    save(f, "w03-p1")

@fig("w03-p2")
def _():
    f, ax = plt.subplots(figsize=(8, 4.6))
    r1 = np.array([-1, -1, 1, 3, 0, 0]); r2 = np.array([0, -1, -1, 1, 1, 0]); r3 = np.array([-1, 0, 1, 2, 0, -0.5])
    M = np.column_stack([r1, r2, r3, r1 + r2, r3 + r2])
    species = ["CH$_4$", "H$_2$O", "CO", "H$_2$", "CO$_2$", "O$_2$"]
    cols = [r"$\mathbf{r}_1$" + "\nreforming", r"$\mathbf{r}_2$" + "\nshift", r"$\mathbf{r}_3$" + "\npartial ox.",
            r"$\mathbf{r}_1+\mathbf{r}_2$", r"$\mathbf{r}_3+\mathbf{r}_2$"]
    for i in range(6):
        for j in range(5):
            v = M[i, j]
            fc = "#ffffff" if v == 0 else (BLUE if v < 0 else ACC)
            al = 0 if v == 0 else min(1, 0.35 + 0.18 * abs(v))
            ax.add_patch(Rectangle((j, 5 - i), 0.94, 0.9, fc=fc, alpha=al if v else 1, ec="#c9d3cc"))
            txt = {-0.5: "−½", 0.5: "½"}.get(v, f"{int(v):+d}".replace("-", "−") if v else "0")
            ax.text(j + 0.47, 5 - i + 0.45, txt, ha="center", va="center", color=INK if v == 0 else "white", fontsize=11)
    ax.axvline(3 - 0.03, color=INK, lw=1.2)
    ax.set_xticks(np.arange(5) + 0.47); ax.set_xticklabels(cols, fontsize=9.5); ax.xaxis.tick_top()
    ax.set_yticks(5 - np.arange(6) + 0.45); ax.set_yticklabels(species)
    ax.set_xlim(-0.05, 5); ax.set_ylim(-0.05, 6); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.text(0, -0.45, "blue: moles used   orange: moles made", color=MUTED, fontsize=9.5)
    save(f, "w03-p2")

@fig("w03-p3")
def _():
    f = plt.figure(figsize=(8, 6)); ax = f.add_subplot(111, projection="3d", computed_zorder=False)
    d = np.radians
    s = np.array([np.sin(d(130)), np.cos(d(130)), 0]); u = np.array([-np.cos(d(70)) * np.sin(d(220)), -np.cos(d(70)) * np.cos(d(220)), np.sin(d(70))])
    n = np.cross(s, u); w = -1.6 * s + 1.2 * u
    corners = [a * s + b * u for a, b in ((-2.2, -1.2), (2.0, -1.2), (2.0, 1.6), (-2.2, 1.6))]
    ax.add_collection3d(Poly3DCollection([corners], facecolor="#cfe0d6", edgecolor=TEAL, alpha=0.4))
    arrow3(ax, (0, 0, 0), s, INK, label=r"$\mathbf{s}$ (strike)", off=(0.05, 0, 0.05))
    arrow3(ax, (0, 0, 0), u, INK, label=r"$\mathbf{u}$ (up dip)", off=(0.05, 0, 0.08))
    arrow3(ax, (0, 0, 0), w, ACC, lw=2.6, label=r"$\mathbf{w}=-1.6\mathbf{s}+1.2\mathbf{u}$", off=(-0.9, 0.3, 0.25))
    ax.plot(*np.column_stack([-1.6 * s, w]), color=MUTED, ls=":"); ax.plot(*np.column_stack([1.2 * u, w]), color=MUTED, ls=":")
    arrow3(ax, (0, 0, 0), 0.9 * n, GOLD, label=r"$\mathbf{n}=\mathbf{s}\times\mathbf{u}$", off=(0, -0.1, 0.05))
    for vec, lab in ((np.array([0, 2.3, 0]), "N"), (np.array([2.3, 0, 0]), "E"), (np.array([0, 0, 1.8]), "up")):
        ax.plot(*np.column_stack([0 * vec, vec]), color="#b7c2bb", lw=0.8); ax.text(*vec, lab, color=MUTED, fontsize=9.5)
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_zlim(-1.3, 1.8); ax.view_init(elev=22, azim=-68)
    clean3(ax); ax.set_box_aspect((1, 1, 0.8))
    save(f, "w03-p3")

# ------------------------------------------------------------------ Week 4
@fig("w04-p1")
def _():
    f = plt.figure(figsize=(10, 4.8))
    a1 = f.add_subplot(121, projection="3d"); a2 = f.add_subplot(122, projection="3d", computed_zorder=False)
    R = np.array([0.4124, 0.2126, 0.0193]); G = np.array([0.3576, 0.7152, 0.1192]); B = np.array([0.1805, 0.0722, 0.9505])
    W = R + G + B
    arrow3(a1, (0, 0, 0), R, "#c0392b", label="red", off=(0.02, 0, 0.03))
    arrow3(a1, (0, 0, 0), G, "#2e8b57", label="green", off=(0.02, 0, 0.03))
    arrow3(a1, (0, 0, 0), B, BLUE, label="blue", off=(0.02, 0, 0.03))
    for p, q in ((R, R + G), (R + G, W)):
        a1.plot(*np.column_stack([p, q]), color=MUTED, ls=":")
    arrow3(a1, (0, 0, 0), W, INK, lw=2.4, label="D65 white\n(0.9505, 1, 1.0891)", off=(-0.25, 0, 0.06), fs=9.5)
    a1.set_xlabel("X"); a1.set_ylabel("Y"); a1.set_zlabel("Z"); a1.set_xlim(0, 1); a1.set_ylim(0, 1); a1.set_zlim(0, 1.1)
    a1.view_init(elev=20, azim=-60); a1.set_title("Columns of $M$ add to white", color=INK, fontsize=11)
    for ax in (a1,):
        ax.tick_params(labelsize=8)
    wv = np.array([0.2126, 0.7152, 0.0722]); nhat = wv / np.linalg.norm(wv)
    e1 = np.cross(nhat, [0, 0, 1]); e1 /= np.linalg.norm(e1); e2 = np.cross(nhat, e1)
    sq = [0.32 * (a * e1 + b * e2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    a2.add_collection3d(Poly3DCollection([sq], facecolor="#cfe0d6", edgecolor=TEAL, alpha=0.35))
    arrow3(a2, (0, 0, 0), 0.3 * nhat, INK, label="luminance\nweights", off=(0.02, 0, -0.1), fs=9.5)
    v = np.array([0.1, -0.05, 0.2008])
    arrow3(a2, (0, 0, 0), v, ACC, lw=2.6, label="(0.1, −0.05, 0.2008)", off=(-0.2, 0, 0.05), fs=9.5)
    a2.text(*(sq[0] + np.array([0, 0, -0.06])), r"$\ker L$ (a plane)", color=TEAL, fontsize=11)
    a2.set_xlim(-0.3, 0.3); a2.set_ylim(-0.3, 0.3); a2.set_zlim(-0.3, 0.3); a2.view_init(elev=18, azim=-50)
    a2.set_xlabel("$r$"); a2.set_ylabel("$g$"); a2.set_zlabel("$b$"); a2.tick_params(labelsize=8)
    a2.set_title("Changes that keep luminance fixed", color=INK, fontsize=11)
    save(f, "w04-p1")

@fig("w04-p2")
def _():
    f = plt.figure(figsize=(7, 6.5)); ax = f.add_subplot(111, projection="3d")
    uu, vv = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    ax.plot_wireframe(np.cos(uu) * np.sin(vv), np.sin(uu) * np.sin(vv), np.cos(vv), color="#c9d8cc", lw=0.5)
    for vec, lab in (((1.5, 0, 0), "$x$"), ((0, 1.5, 0), "$y$"), ((0, 0, 1.5), "$z$ (North Pole)")):
        arrow3(ax, (0, 0, 0), vec, MUTED, lw=1.2, label=lab, off=(0.03, 0.03, 0.03), fs=10)
    ph, la = np.radians(-23.029), np.radians(-67.755)
    p = np.array([np.cos(ph) * np.cos(la), np.cos(ph) * np.sin(la), np.sin(ph)])
    e = np.array([-np.sin(la), np.cos(la), 0]); n = np.array([-np.sin(ph) * np.cos(la), -np.sin(ph) * np.sin(la), np.cos(ph)])
    ax.scatter(*p, color=ACC, s=40); ax.text(*(p + np.array([0.05, -0.1, -0.15])), "ALMA", color=ACC, fontsize=11)
    sc = 0.55
    arrow3(ax, p, p + sc * e, TEAL, label=r"$\hat{\mathbf{e}}$", off=(0.02, 0, 0.02))
    arrow3(ax, p, p + sc * n, TEAL, label=r"$\hat{\mathbf{n}}$", off=(0.02, 0, 0.03))
    arrow3(ax, p, p + sc * p, INK, label=r"$\hat{\mathbf{u}}$", off=(0.02, 0, -0.08))
    eq = np.linspace(0, 2 * np.pi, 200); ax.plot(np.cos(eq), np.sin(eq), 0 * eq, color=MUTED, lw=0.8, ls="--")
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_zlim(-1.1, 1.1); ax.view_init(elev=8, azim=-40)
    clean3(ax); ax.set_box_aspect((1, 1, 1))
    save(f, "w04-p2")

@fig("w04-p3")
def _():
    f = plt.figure(figsize=(8.5, 6)); ax = f.add_subplot(111, projection="3d")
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
    ax.scatter(*st, color=ACC, s=30); ax.text(*(st + np.array([1, 1, 1.5])), "shadow of the top\n(21.4, 54.4)", color=ACC, fontsize=9.5)
    ax.plot([0, 0], [y0, 70], [0, 0], color=MUTED, ls="--", lw=0.9); ax.text(0, 70, 0.5, "north", color=MUTED, fontsize=9.5)
    ax.text(*(top + np.array([-2, -8, 2])), "top of the wall", color=INK, fontsize=9.5)
    ax.text(*(top + 14 * s + np.array([0, -4, 1])), "sunlight", color=GOLD, fontsize=9.5)
    ax.text(3.5, y0 + 16, 0, "24.4°", color=ACC, fontsize=10)
    ax.set_xlim(-12, 38); ax.set_ylim(-5, 70); ax.set_zlim(0, 30); ax.view_init(elev=32, azim=-58)
    clean3(ax); ax.set_box_aspect((50, 75, 30))
    save(f, "w04-p3")

# ------------------------------------------------------------------ Week 5
@fig("w05-p1")
def _():
    f, ax = plt.subplots(figsize=(8.5, 4))
    ions = ["sodium", "chloride", "potassium", "citrate", "glucose"]
    got = [1000 * 2.6 / 58.44 + 3000 * 2.9 / 294.099, 1000 * 2.6 / 58.44 + 1000 * 1.5 / 74.548, 1000 * 1.5 / 74.548, 1000 * 2.9 / 294.099, 1000 * 13.5 / 180.156]
    tgt = [75, 65, 20, 10, 75]
    x = np.arange(5)
    for i in range(5):
        ax.add_patch(Rectangle((x[i] - 0.38, 0.9 * tgt[i]), 0.76, 0.2 * tgt[i], fc=LIGHT, ec="none"))
        ax.plot([x[i] - 0.38, x[i] + 0.38], [tgt[i]] * 2, color=TEAL, lw=2)
        ax.text(x[i] + 0.4, tgt[i], f"target {tgt[i]}", va="center", color=TEAL, fontsize=8.5)
    ax.bar(x, got, 0.36, color=ACC)
    for i in range(5):
        ax.text(x[i], got[i] / 2, f"{got[i]:.1f}", ha="center", va="center", color="white", fontsize=9.5, rotation=90 if got[i] < 15 else 0)
    ax.set_xticks(x); ax.set_xticklabels(ions); ax.set_ylabel("mmol per liter"); ax.set_ylim(0, 90); ax.set_xlim(-0.6, 4.95)
    ax.text(-0.5, 85, "bars: published recipe, $A\\mathbf{g}$;  band: target ±10%", color=MUTED, fontsize=9.5)
    save(f, "w05-p1")

@fig("w05-p2")
def _():
    f, ax = plt.subplots(figsize=(9.5, 4.2))
    boxes = [(0.6, "linear\nscreen RGB"), (4.0, "XYZ\nunder D65"), (7.4, "XYZ\nunder D50")]
    for x, lab in boxes:
        ax.add_patch(FancyBboxPatch((x - 0.9, 1.6), 1.8, 1.0, boxstyle="round,pad=0.05", fc=LIGHT, ec=TEAL))
        ax.text(x, 2.1, lab, ha="center", va="center", color=INK, fontsize=10.5)
    arrow(ax, (1.55, 2.35), (3.05, 2.35), INK); ax.text(2.3, 2.5, "$M$", ha="center", color=INK, fontsize=12)
    arrow(ax, (4.95, 2.35), (6.45, 2.35), INK); ax.text(5.7, 2.5, "$A$", ha="center", color=INK, fontsize=12)
    arrow(ax, (6.45, 1.85), (4.95, 1.85), ACC); ax.text(5.7, 1.45, "$B=A^{-1}$", ha="center", color=ACC, fontsize=11)
    arrow(ax, (3.05, 1.85), (1.55, 1.85), ACC); ax.text(2.3, 1.45, "$M^{-1}$", ha="center", color=ACC, fontsize=11)
    ax.text(4.0, 3.05, "forward: $AM$", ha="center", color=INK, fontsize=10.5)
    ax.text(4.0, 0.95, "back: $(AM)^{-1}=M^{-1}B$", ha="center", color=ACC, fontsize=10.5)
    ax.text(0.2, 0.25, r"$\mathbf{w}_{65}=(0.950,\ 1,\ 1.089)$", color=INK, fontsize=10.5)
    arrow(ax, (3.6, 0.33), (4.6, 0.33), INK, lw=1.5); ax.text(4.05, 0.45, "$A$", color=INK, fontsize=11)
    ax.text(4.9, 0.25, r"$\mathbf{w}_{50}=(0.964,\ 1,\ 0.825)$", color=INK, fontsize=10.5)
    ax.set_xlim(-0.5, 8.5); ax.set_ylim(0, 3.3); ax.axis("off")
    save(f, "w05-p2")

@fig("w05-p3")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.2))
    labs = [r"$\mu_1$", r"$\mu_2$", r"$\mu_3$", r"$\mu_4$"]; pos = [(0, 1), (1, 1), (0, 0), (1, 0)]
    for (x, y), lab in zip(pos, labs):
        a1.add_patch(Rectangle((x, y), 1, 1, fc="#f3efe4", ec=INK)); a1.text(x + 0.27, y + 0.75, lab, ha="center", va="center", fontsize=13, color=INK)
    for y, lab in ((1.5, "$r_1$"), (0.5, "$r_2$")):
        arrow(a1, (-0.6, y), (2.5, y), TEAL, lw=1.4); a1.text(2.55, y, lab, va="center", color=TEAL, fontsize=12)
    for x, lab in ((0.5, "$c_1$"), (1.5, "$c_2$")):
        arrow(a1, (x, 2.6), (x, -0.5), TEAL, lw=1.4); a1.text(x, -0.62, lab, ha="center", va="top", color=TEAL, fontsize=12)
    arrow(a1, (-0.45, 2.45), (2.45, -0.45), ACC, lw=1.8); a1.text(2.45, -0.3, "diagonal", color=ACC, fontsize=10.5)
    a1.set_xlim(-0.8, 3.3); a1.set_ylim(-1, 2.8); a1.set_aspect("equal"); a1.axis("off"); a1.set_title("Beams through a 2 × 2 slice", color=INK, fontsize=11)
    signs = ["+1", "−1", "−1", "+1"]
    for (x, y), sg in zip(pos, signs):
        a2.add_patch(Rectangle((x, y), 1, 1, fc=ACC if sg == "+1" else BLUE, alpha=0.75, ec="white", lw=2))
        a2.text(x + 0.5, y + 0.5, sg, ha="center", va="center", fontsize=15, color="white")
    for y in (1.5, 0.5): a2.text(2.15, y, "row sum 0", va="center", color=TEAL, fontsize=10)
    for x in (0.5, 1.5): a2.text(x, -0.15, "col.\nsum 0", ha="center", va="top", color=TEAL, fontsize=9.5)
    a2.text(-0.15, 2.25, "diagonal sum +2", color=ACC, fontsize=10.5)
    a2.set_xlim(-0.4, 3.2); a2.set_ylim(-0.9, 2.5); a2.set_aspect("equal"); a2.axis("off"); a2.set_title(r"The checkerboard in $\mathrm{Nul}\,S$", color=INK, fontsize=11)
    save(f, "w05-p3")

# ------------------------------------------------------------------ Week 6
@fig("w06-p1")
def _():
    f, ax = plt.subplots(figsize=(9, 4.4))
    a = np.array([5.670, 0]); be = np.radians(118.60); c = 6.533 * np.array([np.cos(be), np.sin(be)]); c2 = c + 2 * a
    ax.add_patch(Polygon([[0, 0], a, a + c, c], fc=TEAL, alpha=0.25, ec=TEAL, lw=1.5))
    ax.add_patch(Polygon([[0, 0], a, a + c2, c2], fc=ACC, alpha=0.15, ec=ACC, lw=1.5, ls="--"))
    arrow(ax, (0, 0), tuple(a), INK); ax.text(2.6, -0.55, r"$\mathbf{a}$", color=INK, fontsize=13)
    arrow(ax, (0, 0), tuple(c), TEAL); ax.text(c[0] - 0.7, c[1] - 0.2, r"$\mathbf{c}$", color=TEAL, fontsize=13)
    arrow(ax, (0, 0), tuple(c2), ACC); ax.text(c2[0] + 0.15, c2[1] - 0.1, r"$\mathbf{c}'=\mathbf{c}+2\mathbf{a}$", color=ACC, fontsize=12)
    ax.add_patch(Arc((0, 0), 2.2, 2.2, theta1=0, theta2=118.6, color=TEAL)); ax.text(0.2, 1.25, r"$\beta=118.6^\circ$", color=TEAL, fontsize=10.5)
    ax.add_patch(Arc((0, 0), 4.2, 4.2, theta1=0, theta2=34.93, color=ACC)); ax.text(2.2, 0.55, r"$\beta'\approx34.9^\circ$", color=ACC, fontsize=10.5)
    ax.plot([-4, 18], [c[1], c[1]], color=MUTED, lw=0.8, ls=":"); ax.text(15.2, c[1] + 0.15, "same height", color=MUTED, fontsize=9.5)
    ax.text(-3.6, -1.5, r"view along $\mathbf{b}$ (Å);  area $=|\mathbf{a}|\,c\sin\beta$ for both cells", color=MUTED, fontsize=9.5)
    ax.set_xlim(-4.5, 19); ax.set_ylim(-1.9, 6.8); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w06-p1")

@fig("w06-p2")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={"width_ratios": [1.2, 1]})
    for (o, p, q), col, lab in ((((0, 0), (319.6, 1214), (3226.56, 693.44)), TEAL, "660 / 940 nm"),
                                (((0, 0), (816, 1214), (761.72, 693.44)), ACC, "800 / 940 nm")):
        p, q = np.array(p), np.array(q)
        a1.add_patch(Polygon([[0, 0], p, p + q, q], fc=col, alpha=0.2, ec=col, lw=1.4, label=f"{lab}: |det| = {abs(p[0]*q[1]-p[1]*q[0])/1e6:.2f}×10⁶"))
        arrow(a1, (0, 0), tuple(p), col); arrow(a1, (0, 0), tuple(q), col)
    a1.text(250, 1290, "HbO$_2$", color=TEAL, fontsize=10); a1.text(3000, 560, "Hb", color=TEAL, fontsize=10)
    a1.text(700, 1300, "HbO$_2$", color=ACC, fontsize=10); a1.text(650, 520, "Hb", color=ACC, fontsize=10)
    a1.set_xlabel("absorption at the first wavelength"); a1.set_ylabel("absorption at 940 nm")
    a1.set_xlim(0, 3700); a1.set_ylim(0, 2750); a1.legend(frameon=False, fontsize=9, loc="upper right")
    a1.set_title("Columns of $E$ and the area they span", color=INK, fontsize=11)
    wl = [660, 800, 940]; hbo = [319.6, 816, 1214]; hb = [3226.56, 761.72, 693.44]
    a2.plot(wl, hbo, "o-", color=ACC, lw=2, label="HbO$_2$ (oxygenated)"); a2.plot(wl, hb, "s-", color=BLUE, lw=2, label="Hb (deoxygenated)")
    a2.set_yscale("log"); a2.set_xticks(wl); a2.set_xlabel("wavelength (nm)"); a2.set_ylabel("molar extinction (cm⁻¹/M)")
    a2.legend(frameon=False, fontsize=9); a2.set_title("Three tabulated wavelengths", color=INK, fontsize=11)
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
    f, ax = plt.subplots(figsize=(7.2, 7.2))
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
    for (name, la, lo), dx in zip(cities, (0.04, 0.04, -0.33)):
        x, y, _v = _ortho(la, lo, lat0, lon0); ax.plot(x, y, "o", color=ACC, ms=6); ax.text(x + dx, y + 0.03, name, color=INK, fontsize=10.5)
    ax.text(-0.15, -0.05, "Polynesian\nTriangle", color=ACC, fontsize=11, ha="center")
    ins = f.add_axes([0.70, 0.70, 0.24, 0.24]); ins.add_patch(Circle((0, 0), 1, fc="none", ec=MUTED))
    for (name, la, lo), lab in zip(cities, (r"$\mathbf{h}$", r"$\mathbf{r}$", r"$\mathbf{a}$")):
        x, y, _v = _ortho(la, lo, lat0, lon0); arrow(ins, (0, 0), (x, y), INK, lw=1.4); ins.text(x * 1.18, y * 1.18, lab, ha="center", va="center", fontsize=11)
    ins.plot(0, 0, "o", color=INK, ms=3); ins.set_xlim(-1.2, 1.2); ins.set_ylim(-1.2, 1.2); ins.set_aspect("equal"); ins.axis("off")
    ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w06-p3")

# ------------------------------------------------------------------ Week 7
@fig("w07-p1")
def _():
    f, ax = plt.subplots(figsize=(7.2, 6.4))
    centers = {1: (-0.55, 0.35), 2: (0.55, 0.35), 3: (0, -0.55)}
    fail = {1: False, 2: True, 3: True}
    for k, (x, y) in centers.items():
        ax.add_patch(Circle((x, y), 1.0, fc=ACC if fail[k] else TEAL, alpha=0.12, ec=ACC if fail[k] else TEAL, lw=2))
    ax.text(-1.75, 1.3, "check 1\n(passes)", color=TEAL, fontsize=10.5); ax.text(1.25, 1.3, "check 2\n(fails)", color=ACC, fontsize=10.5)
    ax.text(0.85, -1.65, "check 3 (fails)", color=ACC, fontsize=10.5)
    places = {1: (-0.95, 0.65), 2: (0.95, 0.65), 4: (0, -1.05), 3: (0, 0.8), 5: (-0.62, -0.38), 6: (0.62, -0.38), 7: (0, 0.0)}
    r = {1: 0, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 0}
    for pos, (x, y) in places.items():
        hi = pos == 6
        ax.add_patch(Circle((x, y), 0.2, fc="white", ec=ACC if hi else INK, lw=2.5 if hi else 1))
        ax.text(x, y + 0.02, f"{pos}", ha="center", va="center", fontsize=12, color=ACC if hi else INK, weight="bold")
        ax.text(x, y - 0.3, f"bit {r[pos]}", ha="center", va="center", fontsize=8.5, color=MUTED)
    ax.text(-1.9, -2.0, "received 0111110: checks 3, 2, 1 read 1 1 0 = 6", color=INK, fontsize=10.5)
    ax.set_xlim(-2, 2.1); ax.set_ylim(-2.2, 1.9); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w07-p1")

@fig("w07-p2")
def _():
    f, ax = plt.subplots(figsize=(9.5, 4))
    t = np.linspace(0, 48, 1000)
    m2 = 0.491 * np.cos(np.radians(28.984104 * t - 309.4)); k1 = 0.366 * np.cos(np.radians(15.041069 * t - 99.3))
    ax.plot(t, m2, color=TEAL, lw=1.3, ls="--", label="M2: 0.491 m, period 12.42 h")
    ax.plot(t, k1, color=GOLD, lw=1.3, ls="--", label="K1: 0.366 m, period 23.93 h")
    ax.plot(t, m2 + k1, color=INK, lw=2.4, label="$h(t)$ = M2 + K1")
    h12 = 0.491 * np.cos(np.radians(28.984104 * 12 - 309.4)) + 0.366 * np.cos(np.radians(15.041069 * 12 - 99.3))
    ax.plot([12], [h12], "o", color=ACC, ms=7); ax.annotate(f"$h(12)\\approx{h12:.3f}$ m", (12, h12), (14.5, 0.86), color=ACC, arrowprops=dict(arrowstyle="->", color=ACC))
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("hours after the reference time"); ax.set_ylabel("height above mean (m)"); ax.set_xlim(0, 48); ax.set_ylim(-1.0, 1.3)
    ax.set_xticks(range(0, 49, 6)); ax.legend(frameon=False, fontsize=9, loc="upper center", ncol=3)
    save(f, "w07-p2")

@fig("w07-p3")
def _():
    f, ax = plt.subplots(figsize=(8, 6))
    pos = {"ClO": (-1.6, 1.0), "(ClO)$_2$": (1.6, 1.0), "ClOO": (1.6, -1.0), "Cl": (-1.6, -1.0)}
    for name, (x, y) in pos.items():
        ax.add_patch(FancyBboxPatch((x - 0.55, y - 0.28), 1.1, 0.56, boxstyle="round,pad=0.05", fc=LIGHT, ec=TEAL, lw=1.5))
        ax.text(x, y, name, ha="center", va="center", fontsize=13, color=INK)
    def edge(p, q, lab, side, w):
        p, q = np.array(p, float), np.array(q, float); dv = (q - p) / np.linalg.norm(q - p)
        arrow(ax, tuple(p + 0.7 * dv), tuple(q - 0.7 * dv), INK, lw=1.8)
        mid = (p + q) / 2 + np.array(side)
        ax.text(*mid, lab, ha="center", va="center", fontsize=10, color=INK)
        ax.text(*(mid + np.array(side) * 0.9), w, ha="center", va="center", fontsize=12, color=ACC, weight="bold")
    edge(pos["ClO"], pos["(ClO)$_2$"], "ClO + ClO → (ClO)$_2$", (0, 0.35), "×1")
    edge(pos["(ClO)$_2$"], pos["ClOO"], "sunlight:\n→ ClOO + Cl", (0.75, 0), "×1")
    edge(pos["ClOO"], pos["Cl"], "ClOO → Cl + O$_2$", (0, -0.35), "×1")
    edge(pos["Cl"], pos["ClO"], "Cl + O$_3$\n→ ClO + O$_2$", (-0.85, 0), "×2")
    ax.text(0, 0.05, "net:\n2 O$_3$ → 3 O$_2$", ha="center", va="center", fontsize=13, color=ACC)
    ax.text(0, -2.15, r"weights $\mathbf{x}=(1,1,1,2)$ span $\mathrm{Nul}\,N_{\mathrm{Cl}}$", ha="center", fontsize=11, color=INK)
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-2.5, 2.0); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w07-p3")

# ------------------------------------------------------------------ Week 8
@fig("w08-p1")
def _():
    f, ax = plt.subplots(figsize=(8.5, 5))
    rows = [("translation, $\\lambda=0$", (1, 1, 1), None), ("symmetric stretch, $\\lambda=k/m_O$", (-1, 0, 1), "1333 cm⁻¹"),
            ("antisymmetric stretch, $\\lambda=k(1/m_O+2/m_C)$", (1, -2.664, 1), "2349 cm⁻¹")]
    xs = [0, 2.2, 4.4]
    for r, (title, v, freq) in enumerate(rows):
        y = -1.7 * r
        ax.plot([xs[0], xs[2]], [y, y], color="#b7c2bb", lw=3, zorder=0)
        for x, lab, col, rad in zip(xs, ("O", "C", "O"), (ACC, INK, ACC), (0.32, 0.27, 0.32)):
            ax.add_patch(Circle((x, y), rad, fc=col, ec="white", zorder=2)); ax.text(x, y, lab, ha="center", va="center", color="white", fontsize=11, zorder=3)
        for x, comp in zip(xs, v):
            if comp:
                arrow(ax, (x, y + 0.48), (x + 0.42 * comp, y + 0.48), TEAL, lw=2)
        ax.text(-0.6, y + 0.85, title, color=INK, fontsize=10.5)
        if freq:
            ax.text(5.4, y, f"measured {freq}", va="center", color=MUTED, fontsize=10)
    ax.text(5.4, -1.7 * 2 - 0.75, "carbon moves 2.66× as far,\nopposite to the oxygens", color=TEAL, fontsize=9.5)
    ax.set_xlim(-0.8, 8.3); ax.set_ylim(-4.5, 1.3); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w08-p1")

@fig("w08-p2")
def _():
    A = np.array([[0, 0, 0, 4.665, 61.896], [0.675, 0.703, 0, 0, 0], [0, 0.047, 0.657, 0, 0], [0, 0, 0.019, 0.682, 0], [0, 0, 0, 0.061, 0.8091]])
    n = np.array([0, 0, 0, 0, 1000.]); hist = [n]
    for _k in range(60): n = A @ n; hist.append(n)
    hist = np.array(hist); tot = hist.sum(1); share = hist / tot[:, None]
    f, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
    names = ["eggs/hatchlings", "small juveniles", "large juveniles", "subadults", "adults"]; cols = [GOLD, TEAL, BLUE, ACC, INK]
    for i in range(5): a1.plot(np.arange(61)[1:], 100 * share[1:, i], color=cols[i], lw=2, label=names[i])
    a1.set_yscale("log"); a1.set_ylim(0.05, 120); a1.set_xlabel("years"); a1.set_ylabel("share of population (%)")
    a1.legend(frameon=False, fontsize=8.5, loc="lower right", ncol=2); a1.set_title("Stage mix settles to $\\mathbf{w}$", color=INK, fontsize=11)
    a2.semilogy(tot, color=INK, lw=2); a2.semilogy(np.arange(61), tot[40] * 0.95158 ** (np.arange(61) - 40), color=ACC, ls="--", lw=1.2, label=r"slope $\lambda\approx0.952$ per year")
    a2.set_xlabel("years"); a2.set_ylabel("total females (start: 1000 adults)"); a2.legend(frameon=False, fontsize=9)
    a2.set_title("Total shrinks by $\\lambda$ each year", color=INK, fontsize=11)
    save(f, "w08-p2")

@fig("w08-p3")
def _():
    f, ax = plt.subplots(figsize=(6.4, 6))
    E = np.array([[2.3434, -0.2342], [-0.2342, 2.6138]]); lam, V = np.linalg.eigh(E)
    th = np.linspace(0, 2 * np.pi, 400); pts = V @ np.vstack([np.cos(th) / np.sqrt(lam[0]), np.sin(th) / np.sqrt(lam[1])])
    ax.fill(pts[0], pts[1], color=LIGHT); ax.plot(pts[0], pts[1], color=TEAL, lw=2)
    v_axis = V[:, 0] * np.sign(V[0, 0]); v_perp = V[:, 1] * np.sign(V[1, 1])
    arrow(ax, (0, 0), tuple(v_axis / np.sqrt(lam[0])), ACC, lw=2.4); ax.text(*(v_axis * 0.76), "optic axis, 30°\n$n_\\varepsilon^2=2.2082$", color=ACC, fontsize=10)
    arrow(ax, (0, 0), tuple(v_perp / np.sqrt(lam[1])), INK, lw=2.2); ax.text(*(v_perp * 0.62 + np.array([-0.04, 0.03])), "120°\n$n_\\omega^2=2.7490$", color=INK, fontsize=10, ha="right")
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=30, color=ACC)); ax.add_patch(Arc((0, 0), 0.34, 0.34, theta1=30, theta2=120, color=MUTED))
    ax.text(0.03, 0.1, "90°", color=MUTED, fontsize=9)
    ax.axhline(0, color=MUTED, lw=0.7); ax.axvline(0, color=MUTED, lw=0.7)
    ax.text(0.68, -0.07, "$x$", color=MUTED); ax.text(0.02, 0.7, "$y$", color=MUTED)
    ax.text(-0.75, -0.75, r"$\mathbf{x}^TE\mathbf{x}=1$", color=TEAL, fontsize=12)
    ax.set_xlim(-0.8, 0.8); ax.set_ylim(-0.8, 0.8); ax.set_aspect("equal"); ax.axis("off")
    save(f, "w08-p3")

# ------------------------------------------------------------------ Week 9
@fig("w09-p1")
def _():
    f = plt.figure(figsize=(10, 5.2)); ax = f.add_axes([0.0, 0.0, 0.58, 1.0])
    pr = {"A": 0.3725, "B": 0.1958, "C": 0.3941, "D": 0.0375}
    pos = {"A": (0, 1.6), "B": (2.4, 1.9), "C": (1.4, 0), "D": (-1.0, -0.9)}
    rad = {k: 0.9 * np.sqrt(v) for k, v in pr.items()}
    for k, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), rad[k], fc=ACC if k == "C" else TEAL, alpha=0.85, ec="white"))
        big = rad[k] > 0.3
        ax.text(x if big else x - 0.25, y + 0.03 if big else y - 0.32, f"{k}\n{pr[k]:.2f}" if big else f"{k}: {pr[k]:.4f}", ha="center", va="center",
                color="white" if big else INK, fontsize=11 if big else 9.5)
    for a_, b_ in (("A", "B"), ("A", "C"), ("B", "C"), ("C", "A"), ("D", "C")):
        p, q = np.array(pos[a_]), np.array(pos[b_]); dv = (q - p) / np.linalg.norm(q - p)
        nrm = np.array([-dv[1], dv[0]]) * (0.09 if (a_, b_) in (("A", "C"), ("C", "A")) else 0)
        arrow(ax, tuple(p + (rad[a_] + 0.03) * dv + nrm), tuple(q - (rad[b_] + 0.04) * dv + nrm), INK, lw=1.6)
    ax.set_xlim(-1.6, 3.2); ax.set_ylim(-1.5, 2.7); ax.set_aspect("equal"); ax.axis("off")
    d = 0.85; L = np.array([[0, 0, 1, 0], [0.5, 0, 0, 0], [0.5, 1, 0, 1], [0, 0, 0, 0]]); G = d * L + (1 - d) / 4
    x = np.linalg.solve(np.eye(4) - d * L, np.full(4, (1 - d) / 4)); v = np.array([0, 0, 0, 1.]); dist = []
    for _k in range(16): dist.append(np.abs(v - x).sum()); v = G @ v
    ins = f.add_axes([0.67, 0.18, 0.31, 0.62]); ins.semilogy(dist, "o-", color=INK, ms=3.5, lw=1.2, label="surfer starting on D")
    ins.semilogy(np.arange(16), dist[2] * 0.601 ** (np.arange(16) - 2), color=ACC, ls="--", lw=1.1, label=r"$0.601^k$ (slope $|\lambda|$)")
    ins.set_xlabel("clicks $k$"); ins.set_ylabel("distance to the steady state")
    ins.legend(frameon=False, fontsize=9); ins.set_title("Convergence", color=INK, fontsize=11)
    save(f, "w09-p1")

@fig("w09-p2")
def _():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw={"width_ratios": [1, 1.2]})
    phi = (1 + np.sqrt(5)) / 2; ang = 2 * np.pi * (1 - 1 / phi); k = np.arange(1, 501)
    a1.scatter(np.sqrt(k) * np.cos(k * ang), np.sqrt(k) * np.sin(k * ang), s=10 + 0.03 * k, color=GOLD, edgecolor="#8a6a1f", lw=0.4)
    a1.set_aspect("equal"); a1.axis("off"); a1.set_title("500 seeds, turned by 137.5° each", color=INK, fontsize=11)
    F = [1, 1]
    while len(F) < 16: F.append(F[-1] + F[-2])
    rat = [F[i + 1] / F[i] for i in range(15)]
    a2.plot(range(1, 16), rat, "o-", color=TEAL, lw=1.6); a2.axhline(phi, color=ACC, ls="--"); a2.text(10, phi + 0.05, r"$\varphi\approx1.618$", color=ACC, fontsize=11)
    a2.set_xlabel("$n$"); a2.set_ylabel("$F_{n+1}/F_n$"); a2.set_ylim(0.9, 2.1); a2.set_title("Ratios approach the dominant eigenvalue", color=INK, fontsize=11)
    save(f, "w09-p2")

@fig("w09-p3")
def _():
    f, ax = plt.subplots(figsize=(9, 4))
    k = np.linspace(0, 150, 600); l1, l2 = 98 / 99, 21 / 22
    m = l1 ** k; h = 2 / 7 * (l1 ** k - l2 ** k)
    ax.plot(k, m, color=TEAL, lw=2.2, label="Lake Michigan, $m_k$"); ax.plot(k, h, color=ACC, lw=2.2, label="Lake Huron, $h_k$")
    ax.plot(k, 2 / 7 * m, color=MUTED, ls="--", lw=1, label=r"$\frac{2}{7}m_k$ (slow eigenvector's ratio)")
    kp = 41.855; hp = 2 / 7 * (l1 ** kp - l2 ** kp)
    ax.plot([kp], [hp], "o", color=ACC); ax.annotate(f"peak: $k\\approx41.9$, $h\\approx{hp:.3f}$", (kp, hp), (55, 0.33), color=ACC, arrowprops=dict(arrowstyle="->", color=ACC))
    ax.plot([20], [2 / 7 * (l1 ** 20 - l2 ** 20)], "s", color=INK, ms=5); ax.text(21, 0.075, "$h_{20}\\approx0.121$", color=INK, fontsize=9.5)
    ax.set_xlabel("years after the pollutant enters Lake Michigan"); ax.set_ylabel("fraction of the initial amount")
    ax.set_xlim(0, 150); ax.set_ylim(0, 1.02); ax.legend(frameon=False, fontsize=9.5)
    save(f, "w09-p3")

# ------------------------------------------------------------------ Week 10
@fig("w10-p1")
def _():
    f, ax = plt.subplots(figsize=(8.5, 4.8))
    names = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn"]
    a = np.array([57.9, 108.2, 149.6, 228.0, 778.5, 1432.0]); T = np.array([88.0, 224.7, 365.2, 687.0, 4331, 10747])
    x, y = np.log10(a), np.log10(T); m, c = np.polyfit(x, y, 1)
    xx = np.linspace(1.6, 3.6, 50); ax.plot(xx, m * xx + c, color=TEAL, lw=1.8, label=f"least squares: slope {m:.3f}, intercept {c:.3f}")
    ax.plot(x, y, "o", color=INK, ms=7, label="six classical planets")
    for xi, yi, nm in zip(x, y, names): ax.text(xi + 0.04, yi - 0.13, nm, color=INK, fontsize=9.5)
    ax.plot([np.log10(2867.0)], [np.log10(30589)], "*", color=ACC, ms=14, label="Uranus (not used in the fit)")
    ax.text(np.log10(2867.0) - 0.35, np.log10(30589) + 0.08, "Uranus", color=ACC, fontsize=10)
    ax.set_xlabel(r"$x=\log_{10}a$  ($a$ in $10^6$ km)"); ax.set_ylabel(r"$y=\log_{10}T$  ($T$ in days)")
    ax.set_xlim(1.6, 3.6); ax.set_ylim(1.7, 4.75); ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    save(f, "w10-p1")

@fig("w10-p2")
def _():
    f, ax = plt.subplots(figsize=(9, 4.2))
    yv = np.array([16.5, 17.1, 19.5, 23.0, 26.3, 28.3, 28.9, 28.7, 27.9, 25.7, 22.2, 18.2]); k = np.arange(12)
    c = np.cos(2 * np.pi * k / 12); s = np.sin(2 * np.pi * k / 12); a0, a1, b1 = yv.mean(), yv @ c / 6, yv @ s / 6
    t = np.linspace(-0.3, 11.6, 400); fit = a0 + a1 * np.cos(2 * np.pi * t / 12) + b1 * np.sin(2 * np.pi * t / 12)
    ax.plot(t, fit, color=TEAL, lw=2, label=f"fit: {a0:.2f} − {-a1:.2f} c − {-b1:.2f} s".replace(" c ", " $\\mathbf{{c}}$ ").replace(" s", " $\\mathbf{{s}}$"))
    fk = a0 + a1 * c + b1 * s
    for ki in k: ax.plot([ki, ki], [fk[ki], yv[ki]], color=ACC, lw=1.4)
    ax.plot(k, yv, "o", color=INK, ms=6, label="monthly normals, 1991–2020")
    ax.axhline(a0, color=MUTED, ls="--", lw=0.9); ax.text(-0.2, a0 + 0.3, f"mean {a0:.1f} °C", color=MUTED, fontsize=9.5)
    ax.axvline(6.36, color=ACC, ls=":", lw=1); ax.text(6.45, 17.2, "peak $k\\approx6.36$", color=ACC, fontsize=9.5)
    ax.set_xticks(k); ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.set_ylabel("mean temperature (°C)"); ax.set_ylim(15, 31.5); ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    save(f, "w10-p2")

@fig("w10-p3")
def _():
    f, ax = plt.subplots(figsize=(10, 5))
    SC = 2.0
    r = {k_: SC * v for k_, v in {"ARG": 0.75, "POL": 0.0, "MEX": -0.25, "KSA": -0.5}.items()}
    ax.plot([-0.6 * SC, 0.85 * SC], [7, 7], color=MUTED, lw=1)
    for k_, v in r.items():
        ax.plot([v], [7], "o", color=INK, ms=9)
        ax.text(v, 7.3, f"{k_}\n{v / SC:+.2f}".replace("+0.00", "0").replace("-", "−"), ha="center", va="bottom", fontsize=10, color=INK)
    ax.text(-0.6 * SC, 8.55, "least-squares ratings (goals), with $\\sum r_i=0$", color=MUTED, fontsize=9.5)
    games = [("Argentina–Saudi Arabia, 1–2", "ARG", "KSA", -1), ("Mexico–Poland, 0–0", "MEX", "POL", 0), ("Poland–Saudi Arabia, 2–0", "POL", "KSA", 2),
             ("Argentina–Mexico, 2–0", "ARG", "MEX", 2), ("Argentina–Poland, 2–0", "ARG", "POL", 2), ("Mexico–Saudi Arabia, 2–1", "MEX", "KSA", 1)]
    for i, (lab, a_, b_, gd) in enumerate(games):
        y = 5.6 - i; hi = i == 0; col = ACC if hi else TEAL
        ax.plot([r[b_], r[a_]], [y, y], color=col, lw=3 if hi else 2, solid_capstyle="round")
        ax.plot([r[a_], r[b_]], [y, y], "o", color=col, ms=6)
        ax.text(-0.62 * SC, y, lab, ha="right", va="center", fontsize=10, color=INK)
        pred = (r[a_] - r[b_]) / SC
        ax.text(0.92 * SC, y, f"actual {gd:+d}, predicted {pred:+.2f}, residual {gd - pred:+.2f}".replace("actual +0,", "actual 0,").replace("-", "−"), va="center", fontsize=9.5,
                color=ACC if hi else INK, weight="bold" if hi else "normal")
    ax.text(-0.62 * SC, -0.3, "each segment joins the two teams’ ratings; predicted difference = first team’s rating minus second’s", ha="left", color=MUTED, fontsize=9)
    ax.set_xlim(-3.3, 3.9); ax.set_ylim(-0.7, 9.0); ax.axis("off")
    save(f, "w10-p3")

if __name__ == "__main__":
    names = sys.argv[1:] or sorted(FIGS)
    for n in names:
        FIGS[n]()
    print(f"Drew {len(names)} figures into {OUT}")
