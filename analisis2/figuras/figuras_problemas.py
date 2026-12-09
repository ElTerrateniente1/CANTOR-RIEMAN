"""Figuras del solucionario (Problemas 1-20)."""
import os
from fractions import Fraction

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

from estilo import (TEXTO, TEXTO2, REJILLA, INF, SUP, AQUA, ROJO, CURVA,
                    AZULES, DIVERGENTE)

AQUI = os.path.dirname(os.path.abspath(__file__))


def guardar(fig, nombre):
    fig.savefig(os.path.join(os.environ.get("FIG_DIR", AQUI), nombre + ".pdf"))
    plt.close(fig)


def malla(ax, xs, ys, color=TEXTO2, lw=0.8):
    for x in xs:
        ax.plot([x, x], [ys[0], ys[-1]], color=color, lw=lw)
    for y in ys:
        ax.plot([xs[0], xs[-1]], [y, y], color=color, lw=lw)


# ---------------------------------------------------------------- Problema 1
def p01():
    f = lambda x, y: x + 2 * y
    fig = plt.figure(figsize=(7.2, 4.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[3, 1.1], hspace=0.45, wspace=0.18)
    for k, (xs, ys, tit) in enumerate([
            ([0, 1, 2], [0, 1], r"$P=P_x\times P_y$  (2 bloques, área 1)"),
            ([0, .5, 1, 1.5, 2], [0, .5, 1], r"$Q=Q_x\times Q_y$  (8 bloques, área 1/4)")]):
        ax = fig.add_subplot(gs[0, k])
        for i in range(len(xs) - 1):
            for j in range(len(ys) - 1):
                a, b, c, d = xs[i], xs[i + 1], ys[j], ys[j + 1]
                m, M = f(a, c), f(b, d)
                ax.add_patch(Rectangle((a, c), b - a, d - c, facecolor=AZULES(0.12 + 0.12 * m),
                                       edgecolor="white", lw=2))
                fs = 11 if k == 0 else 8
                ax.text((a + b) / 2, (c + d) / 2 + (d - c) * 0.14, f"$m={m:g}$", ha="center",
                        va="center", fontsize=fs, color=TEXTO)
                ax.text((a + b) / 2, (c + d) / 2 - (d - c) * 0.16, f"$M={M:g}$", ha="center",
                        va="center", fontsize=fs, color=TEXTO)
                ax.plot([a], [c], "o", ms=4, color=INF)
                ax.plot([b], [d], "s", ms=4, color=SUP)
        ax.set_xlim(-0.05, 2.05)
        ax.set_ylim(-0.05, 1.05)
        ax.set_aspect("equal")
        ax.set_xticks(xs)
        ax.set_yticks(ys)
        ax.set_title(tit, fontsize=10)
    # recta numérica
    ax = fig.add_subplot(gs[1, :])
    vals = [(1, r"$s(f,P)=1$", INF, 1), (2.5, r"$s(f,Q)=\frac{5}{2}$", INF, -1),
            (4, r"$\int_I f=4$", TEXTO, 1), (5.5, r"$S(f,Q)=\frac{11}{2}$", SUP, -1),
            (7, r"$S(f,P)=7$", SUP, 1)]
    ax.axhline(0, color=TEXTO2, lw=1)
    for v, lab, col, s in vals:
        ax.plot([v], [0], "o", color=col, ms=7)
        ax.annotate(lab, (v, 0), (v, 0.55 * s), ha="center", va="center", fontsize=10,
                    arrowprops=dict(arrowstyle="-", color=REJILLA))
    ax.set_xlim(0.3, 7.7)
    ax.set_ylim(-1, 1)
    ax.axis("off")
    ax.set_title(r"Refinamiento: $s(f,P)\leq s(f,Q)\leq S(f,Q)\leq S(f,P)$ cuando $Q$ refina a $P$",
                 fontsize=10)
    guardar(fig, "p01_particiones")


# ---------------------------------------------------------------- Problema 2
def p02():
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={"wspace": 0.3})
    ax = axs[0]
    ax.add_patch(Rectangle((0, 0), 3, 2, facecolor=AZULES(0.15), edgecolor=TEXTO, lw=2))
    for x in [1.1, 2.2]:
        ax.plot([x, x], [0, 2], color=SUP, lw=1.2, ls="--")
    ax.plot([0, 3], [0.8, 0.8], color=SUP, lw=1.2, ls="--")
    ax.text(1.5, 2.15, r"bloque $R$ de $P$", ha="center", fontsize=10)
    for (x, y, t) in [(0.55, 0.4, r"$R'_1$"), (1.65, 0.4, r"$R'_2$"), (2.6, 0.4, r"$R'_3$"),
                      (0.55, 1.4, r"$R'_4$"), (1.65, 1.4, r"$R'_5$"), (2.6, 1.4, r"$R'_6$")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=10)
    ax.text(1.5, -0.35, r"$\mathrm{vol}(R)=\sum_k \mathrm{vol}(R'_k)$,  $R'_k\subset R$",
            ha="center", fontsize=10)
    ax.set_xlim(-0.1, 3.1)
    ax.set_ylim(-0.55, 2.4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax = axs[1]
    x = np.linspace(0, 3, 400)
    g = lambda t: 1.2 + 0.6 * np.sin(2.2 * t) + 0.25 * t
    ax.plot(x, g(x), color=CURVA)
    cortes = [0, 1.1, 2.2, 3]
    mR = g(x).min()
    ax.hlines(mR, 0, 3, color=INF, lw=2)
    ax.text(3.05, mR, r"$m_R$", va="center", color=TEXTO, fontsize=10)
    for a, b in zip(cortes[:-1], cortes[1:]):
        t = np.linspace(a, b, 200)
        mk = g(t).min()
        ax.add_patch(Rectangle((a, mR), b - a, mk - mR, facecolor=INF, alpha=0.18, lw=0))
        ax.hlines(mk, a, b, color=INF, lw=2, ls="--")
    for c in cortes[1:-1]:
        ax.axvline(c, color=SUP, lw=1, ls="--")
    ax.text(1.65, 0.25, r"$m_{R'}\geq m_R$ porque $R'\subset R$", ha="center", fontsize=10)
    ax.set_ylim(0, 2.6)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("corte unidimensional: el ínfimo sube al refinar", fontsize=10)
    guardar(fig, "p02_refinamiento")


# ---------------------------------------------------------------- Problema 3
def p03():
    Px, Py = [0, .4, 1], [0, .6, 1]
    Qx, Qy = [0, .7, 1], [0, .3, 1]
    Tx, Ty = sorted(set(Px) | set(Qx)), sorted(set(Py) | set(Qy))
    fig, axs = plt.subplots(1, 4, figsize=(7.6, 2.3), gridspec_kw={"wspace": 0.12})
    for ax in axs:
        ax.set_xlim(-0.04, 1.04)
        ax.set_ylim(-0.04, 1.04)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
    malla(axs[0], Px, Py, color=INF, lw=1.6)
    axs[0].set_title(r"$P$", fontsize=11)
    malla(axs[1], Qx, Qy, color=SUP, lw=1.6)
    axs[1].set_title(r"$Q$", fontsize=11)
    ax = axs[2]
    for xs, ys, col, hatch in [(Px, Py, INF, "////"), (Qx, Qy, SUP, "\\\\\\\\")]:
        for i in range(2):
            for j in range(2):
                ax.add_patch(Rectangle((xs[i], ys[j]), xs[i + 1] - xs[i], ys[j + 1] - ys[j],
                                       facecolor="none", hatch=hatch, edgecolor=col, lw=1.4))
    ax.text(0.5, -0.13, r"$\sum\mathrm{vol}=2\,\mathrm{vol}(I)$", ha="center", va="top",
            fontsize=9, transform=ax.transAxes)
    ax.set_title(r"bloques de $P\cup Q$", fontsize=10)
    ax = axs[3]
    malla(ax, Tx, Ty, color=AQUA, lw=1.6)
    vp = {(x, y) for x in Px for y in Py} | {(x, y) for x in Qx for y in Qy}
    for x in Tx:
        for y in Ty:
            if (x, y) in vp:
                ax.plot(x, y, "o", color=TEXTO, ms=4)
            else:
                ax.plot(x, y, "o", mfc="white", mec=ROJO, mew=1.5, ms=6)
    ax.set_title(r"$T=P\vee Q$", fontsize=10)
    ax.text(0.5, -0.13, "o: vértices que faltan en $P\\cup Q$", ha="center", va="top",
            fontsize=8.5, color=TEXTO, transform=ax.transAxes)
    for ax in axs:
        for s in ax.spines.values():
            s.set_visible(False)
    guardar(fig, "p03_particion_comun")


# ---------------------------------------------------------------- Problema 4
def p04():
    fig = plt.figure(figsize=(7.4, 3.1))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    n = 4
    h = 1 / n
    for i in range(n):
        for j in range(n):
            a, c = i * h, j * h
            M = (a + h) ** 2 + (c + h) ** 2
            m = a ** 2 + c ** 2
            ax.bar3d(a, c, 0, h, h, m, color=INF, alpha=0.55, shade=True, edgecolor="white",
                     linewidth=0.3)
            ax.bar3d(a, c, m, h, h, M - m, color=SUP, alpha=0.25, shade=True, edgecolor=SUP,
                     linewidth=0.3)
    X, Y = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 30))
    ax.plot_wireframe(X, Y, X ** 2 + Y ** 2, color=TEXTO, lw=0.4, rstride=3, cstride=3)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_zlabel("$z$")
    ax.view_init(24, -128)
    ax.set_title(r"$f=x^2+y^2$, $P_4$: azul $=s$, naranja $=S-s$", fontsize=9)
    ax = fig.add_subplot(1, 2, 2)
    ns = np.arange(1, 31)
    S = (ns + 1) * (2 * ns + 1) / (3 * ns ** 2)
    s = (ns - 1) * (2 * ns - 1) / (3 * ns ** 2)
    ax.plot(ns, S, "o-", color=SUP, ms=3, lw=1.5, label=r"$S(f,P_n)=\frac{(n+1)(2n+1)}{3n^2}$")
    ax.plot(ns, s, "o-", color=INF, ms=3, lw=1.5, label=r"$s(f,P_n)=\frac{(n-1)(2n-1)}{3n^2}$")
    ax.axhline(2 / 3, color=TEXTO2, lw=1, ls="--")
    ax.text(30, 2 / 3 + 0.04, r"$\frac{2}{3}$", ha="right", fontsize=11)
    ax.set_xlabel("$n$")
    ax.legend(fontsize=8.5, loc="upper right")
    ax.set_ylim(0, 2.1)
    ax.set_title(r"$S-s=\frac{2}{n}\to 0$", fontsize=10)
    guardar(fig, "p04_darboux_2d")


# ---------------------------------------------------------------- Problema 6
def p06():
    n = 8
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0), gridspec_kw={"wspace": 0.25})
    for ax, nn in zip(axs, [8, 16]):
        h = 1 / nn
        for i in range(1, nn + 1):
            for j in range(1, nn + 1):
                if abs(i - j) <= 1:
                    ax.add_patch(Rectangle(((i - 1) * h, (j - 1) * h), h, h, facecolor=SUP,
                                           alpha=0.55 if i == j else 0.3, lw=0))
        malla(ax, np.linspace(0, 1, nn + 1), np.linspace(0, 1, nn + 1), color=REJILLA, lw=0.6)
        ax.plot([0, 1], [0, 1], color=CURVA, lw=2)
        ax.set_aspect("equal")
        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])
        ax.set_title(rf"$n={nn}$: $3n-2={3*nn-2}$ bloques, $S={3*nn-2}/{nn*nn}$", fontsize=9.5)
    guardar(fig, "p06_diagonal")


# ---------------------------------------------------------------- Problema 7
def p07():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0), gridspec_kw={"wspace": 0.25})
    for ax, n in zip(axs, [6, 12]):
        h = 1 / n
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if i + j <= n:
                    col, al = INF, 0.55
                elif i + j <= n + 2:
                    col, al = SUP, 0.5
                else:
                    continue
                ax.add_patch(Rectangle(((i - 1) * h, (j - 1) * h), h, h, facecolor=col,
                                       alpha=al, lw=0))
        malla(ax, np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1), color=REJILLA, lw=0.6)
        ax.plot([0, 1], [1, 0], color=CURVA, lw=2)
        ax.set_aspect("equal")
        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])
        ax.set_title(rf"$n={n}$: azul ${n*(n-1)//2}$, naranja $2n-1={2*n-1}$", fontsize=9.5)
    guardar(fig, "p07_triangulo")


# ---------------------------------------------------------------- Problema 8
def p08():
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={"wspace": 0.22})
    x = np.linspace(0, 1, 400)
    for ax, n in zip(axs, [8, 32]):
        pts = np.linspace(0, 1, n + 1)
        for a, b in zip(pts[:-1], pts[1:]):
            m = a ** 2
            M = 7 if a <= 0.5 <= b else b ** 2
            ax.add_patch(Rectangle((a, 0), b - a, M, facecolor=SUP, alpha=0.3,
                                   edgecolor=SUP, lw=0.6))
            ax.add_patch(Rectangle((a, 0), b - a, m, facecolor=INF, alpha=0.55, lw=0))
        ax.plot(x, x ** 2, color=CURVA)
        ax.plot([0.5], [0.25], "o", mfc="white", mec=CURVA, ms=5)
        ax.plot([0.5], [7], "o", color=ROJO, ms=5)
        ax.set_ylim(0, 7.6)
        ax.set_title(rf"$n={n}$: el pico aporta $\leq 2\cdot 7/n$ a $S-s$", fontsize=10)
        ax.set_xticks([0, 0.5, 1])
    guardar(fig, "p08_salto_puntual")


# ---------------------------------------------------------------- Problema 9
def p09():
    def racionales(qmax, lo=0, hi=1):
        out = set()
        for q in range(1, qmax + 1):
            for p in range(0, q + 1):
                v = Fraction(p, q)
                if lo <= v <= hi:
                    out.add(float(v))
        return np.array(sorted(out))

    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.1), gridspec_kw={"wspace": 0.25})
    r = racionales(14)
    X, Y = np.meshgrid(r, r)
    axs[0].plot(X.ravel(), Y.ravel(), ".", color=SUP, ms=1.2)
    a, b, c, d = 0.55, 0.65, 0.30, 0.40
    axs[0].add_patch(Rectangle((a, c), b - a, d - c, fill=False, edgecolor=INF, lw=1.8))
    axs[0].set_aspect("equal")
    axs[0].set_title(r"puntos con $x,y\in\mathbb{Q}$ (denominador $\leq 14$)", fontsize=9)
    rx = racionales(90, a, b)
    ry = racionales(90, c, d)
    X, Y = np.meshgrid(rx, ry)
    axs[1].plot(X.ravel(), Y.ravel(), ".", color=SUP, ms=0.6)
    rng = np.random.default_rng(3)
    ix = a + (b - a) * rng.random(160)
    iy = c + (d - c) * rng.random(160)
    axs[1].plot(ix, iy, "x", color=INF, ms=3, mew=0.8)
    axs[1].set_xlim(a, b)
    axs[1].set_ylim(c, d)
    axs[1].set_aspect("equal")
    axs[1].set_title(r"en todo bloque: $f=1$ (naranja) y $f=0$ (azul)", fontsize=9)
    for s in axs[1].spines.values():
        s.set_visible(True)
        s.set_color(INF)
    guardar(fig, "p09_dirichlet")


# ---------------------------------------------------------------- Problema 10
def p10():
    f = lambda x, y: np.sin(3 * x) * np.cos(2 * y) + 0.5 * x * y
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw={"wspace": 0.3})
    vmax = 1.4
    for ax, n in zip(axs, [4, 16]):
        osc = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                xs = np.linspace(i / n, (i + 1) / n, 25)
                ys = np.linspace(j / n, (j + 1) / n, 25)
                X, Y = np.meshgrid(xs, ys)
                Z = f(2 * X, 2 * Y)
                osc[j, i] = Z.max() - Z.min()
        im = ax.imshow(osc, origin="lower", extent=[0, 1, 0, 1], cmap=AZULES, vmin=0, vmax=vmax)
        ax.set_title(rf"$n={n}$: $\max_R(M_R-m_R)\approx{osc.max():.2f}$", fontsize=10)
        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])
    cb = fig.colorbar(im, ax=axs, shrink=0.85)
    cb.set_label(r"oscilación $M_R-m_R$")
    guardar(fig, "p10_continuidad_uniforme")


# ---------------------------------------------------------------- Problema 11
def p11():
    f = lambda t: 0.5 + 0.55 * t + 0.35 * np.sin(1.6 * t)
    a, b, n = 0.0, 4.0, 8
    pts = np.linspace(a, b, n + 1)
    d = (b - a) / n
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"wspace": 0.2,
                                                                   "width_ratios": [3, 1.3]})
    ax = axs[0]
    x = np.linspace(a, b, 400)
    for p, q in zip(pts[:-1], pts[1:]):
        ax.add_patch(Rectangle((p, 0), d, f(p), facecolor=INF, alpha=0.5, lw=0))
        ax.add_patch(Rectangle((p, f(p)), d, f(q) - f(p), facecolor=SUP, alpha=0.6,
                               edgecolor="white", lw=0.8))
    ax.plot(x, f(x), color=CURVA)
    ax.set_xticks(pts)
    ax.set_xticklabels(["$a$"] + [""] * (n - 1) + ["$b$"])
    ax.set_title(r"$f$ creciente: $m_k=f(x_{k-1})$, $M_k=f(x_k)$", fontsize=10)
    ax.set_ylim(0, 3.2)
    ax = axs[1]
    y0 = f(a)
    for p, q in zip(pts[:-1], pts[1:]):
        ax.add_patch(Rectangle((0, y0), d, f(q) - f(p), facecolor=SUP, alpha=0.6,
                               edgecolor="white", lw=0.8))
        y0 += f(q) - f(p)
    ax.annotate("", (d + 0.08, f(a)), (d + 0.08, f(b)),
                arrowprops=dict(arrowstyle="<->", color=TEXTO))
    ax.text(d + 0.15, (f(a) + f(b)) / 2, r"$f(b)-f(a)$", va="center", fontsize=10)
    ax.text(d / 2, f(a) - 0.25, r"$\Delta=\frac{b-a}{n}$", ha="center", fontsize=10)
    ax.set_xlim(-0.1, 1.6)
    ax.set_ylim(0, 3.2)
    ax.axis("off")
    ax.set_title(r"apilados: $S-s=\Delta\,(f(b)-f(a))$", fontsize=10)
    guardar(fig, "p11_monotona")


# ---------------------------------------------------------------- Problema 12
def p12():
    f = lambda t: 1.6 + 0.7 * np.sin(2.1 * t) + 0.25 * np.cos(5 * t)
    a, b = 0.3, 3.7
    x = np.linspace(a, b, 400)
    m, M = f(x).min(), f(x).max()
    fig, ax = plt.subplots(figsize=(5.2, 2.7))
    ax.add_patch(Rectangle((a, 0), b - a, M, fill=False, edgecolor=SUP, lw=1.6, ls="--"))
    ax.fill_between(x, 0, f(x), color=AQUA, alpha=0.35, lw=0)
    ax.add_patch(Rectangle((a, 0), b - a, m, facecolor=INF, alpha=0.35, lw=0))
    ax.plot(x, f(x), color=CURVA)
    ax.text(b + 0.05, M, r"$M$", va="center", fontsize=11)
    ax.text(b + 0.05, m, r"$m$", va="center", fontsize=11)
    ax.text((a + b) / 2, m / 2, r"$m\,\mathrm{vol}(I)$", ha="center", va="center", fontsize=10)
    ax.set_xticks([a, b])
    ax.set_xticklabels(["$a$", "$b$"])
    ax.set_yticks([])
    ax.set_title(r"$m\,\mathrm{vol}(I)\leq\int_I f\leq M\,\mathrm{vol}(I)$", fontsize=10)
    ax.set_xlim(0, 4.1)
    guardar(fig, "p12_cotas")


# ---------------------------------------------------------------- Problema 13
def p13():
    x = np.linspace(0, 1, 400)
    f = 1.2 + 0.8 * np.cos(2 * np.pi * x)
    g = 1.2 - 0.8 * np.cos(2 * np.pi * x) + 0.2 * x
    fig, ax = plt.subplots(figsize=(5.2, 2.7))
    ax.plot(x, f, color=INF, label="$f$")
    ax.plot(x, g, color=SUP, label="$g$")
    ax.plot(x, f + g, color=AQUA, label="$f+g$")
    ax.axhline(f.min(), color=INF, lw=1, ls="--")
    ax.axhline(g.min(), color=SUP, lw=1, ls="--")
    ax.axhline(f.min() + g.min(), color=TEXTO2, lw=1, ls=":")
    ax.text(1.02, f.min() + g.min(), r"$\inf f+\inf g$", va="center", fontsize=9)
    ax.text(1.02, (f + g).min() + 0.08, r"$\inf(f+g)$", va="center", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.legend(loc="upper center", ncol=3, fontsize=9)
    ax.set_ylim(0, 3.4)
    ax.set_xlim(0, 1.25)
    ax.set_title(r"los ínfimos se alcanzan en puntos distintos: $\inf(f+g)\geq\inf f+\inf g$",
                 fontsize=9.5)
    guardar(fig, "p13_linealidad")


# ---------------------------------------------------------------- Problema 14
def p14():
    x = np.linspace(0.004, 1, 500)
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.7), gridspec_kw={"wspace": 0.25})
    axs[0].fill_between(x, 0, 1 / np.sqrt(x), color=INF, alpha=0.35, lw=0)
    axs[0].plot(x, 1 / np.sqrt(x), color=CURVA)
    axs[0].set_ylim(0, 12)
    axs[0].set_title(r"$f=g=x^{-1/2}$: área impropia $=2$", fontsize=10)
    axs[1].fill_between(x, 0, 1 / x, color=SUP, alpha=0.35, lw=0)
    axs[1].plot(x, 1 / x, color=CURVA)
    axs[1].set_ylim(0, 12)
    axs[1].set_title(r"$fg=x^{-1}$: área $=+\infty$", fontsize=10)
    for ax in axs:
        ax.set_xticks([0, 1])
    guardar(fig, "p14_producto")


# ---------------------------------------------------------------- Problema 15
def p15():
    def f(t):
        return np.where(t < 0, t, t + 2)
    n = 6
    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    izq = np.linspace(-1, 0, n + 1)
    der = np.linspace(0, 2, n + 1)
    for pts in (izq, der):
        for a, b in zip(pts[:-1], pts[1:]):
            m = float(f(np.array(a)))
            M = float(f(np.array(b)))
            lo, hi = min(m, M), max(m, M)
            ax.add_patch(Rectangle((a, 0), b - a, m, facecolor=INF, alpha=0.45,
                                   edgecolor="white", lw=0.5))
            ax.add_patch(Rectangle((a, m), b - a, M - m, facecolor=SUP, alpha=0.45,
                                   edgecolor="white", lw=0.5))
    x1 = np.linspace(-1, -1e-9, 100)
    x2 = np.linspace(0, 2, 100)
    ax.plot(x1, x1, color=CURVA)
    ax.plot(x2, x2 + 2, color=CURVA)
    ax.plot([0], [0], "o", mfc="white", mec=CURVA, ms=5)
    ax.plot([0], [2], "o", color=CURVA, ms=5)
    ax.axhline(0, color=TEXTO2, lw=0.8)
    ax.set_xticks([-1, 0, 1, 2])
    ax.set_title(r"salto en $0$: la última celda de $[-1,0]$ tiene $M=f(0)=2$; $S-s=7/n$",
                 fontsize=10)
    guardar(fig, "p15_salto")


# ---------------------------------------------------------------- Problema 16
def p16():
    d = 0.06
    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    ax.add_patch(Rectangle((1 / 3 - d, 0), 2 * d, 1, facecolor=SUP, alpha=0.35, lw=0))
    ax.add_patch(Rectangle((0, 2 / 3 - d), 1, 2 * d, facecolor=SUP, alpha=0.35, lw=0))
    xs = [0, 1 / 3 - d, 1 / 3 + d, 1]
    ys = [0, 2 / 3 - d, 2 / 3 + d, 1]
    for i in range(3):
        for j in range(3):
            if i == 1 or j == 1:
                continue
            a, b, c, e = xs[i], xs[i + 1], ys[j], ys[j + 1]
            ax.add_patch(Rectangle((a, c), b - a, e - c, facecolor=INF, alpha=0.15, lw=0))
            for t in np.linspace(a, b, 6):
                ax.plot([t, t], [c, e], color=INF, lw=0.4)
            for t in np.linspace(c, e, 6):
                ax.plot([a, b], [t, t], color=INF, lw=0.4)
    ax.plot([1 / 3, 1 / 3], [0, 1], color=ROJO, lw=2)
    ax.plot([0, 1], [2 / 3, 2 / 3], color=ROJO, lw=2)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1 / 3, 1])
    ax.set_xticklabels(["0", r"$\frac{1}{3}$", "1"])
    ax.set_yticks([0, 2 / 3, 1])
    ax.set_yticklabels(["0", r"$\frac{2}{3}$", "1"])
    ax.set_title(r"franjas de área $\leq 4\delta$ + 4 compactos", fontsize=10)
    guardar(fig, "p16_rectas")


# ---------------------------------------------------------------- Problema 17
def p17():
    fig = plt.figure(figsize=(6.6, 3.2))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    X, Y = np.meshgrid(np.linspace(0, 2, 40), np.linspace(1, 3, 40))
    ax.plot_surface(X, Y, X ** 2 * Y, cmap=AZULES, alpha=0.9, lw=0)
    x0 = 1.3
    ys = np.linspace(1, 3, 50)
    verts = [(x0, 1, 0)] + [(x0, y, x0 ** 2 * y) for y in ys] + [(x0, 3, 0)]
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    ax.add_collection3d(Poly3DCollection([verts], facecolor=SUP, alpha=0.6, edgecolor=SUP))
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.view_init(22, -60)
    ax.set_title(r"$f=x^2y$ y la sección $x=1.3$", fontsize=10)
    ax = fig.add_subplot(1, 2, 2)
    x = np.linspace(0, 2, 200)
    ax.fill_between(x, 0, 4 * x ** 2, color=SUP, alpha=0.35, lw=0)
    ax.plot(x, 4 * x ** 2, color=CURVA)
    ax.set_title(r"$A(x)=\int_1^3x^2y\,dy=4x^2$; $\int_0^2A=\frac{32}{3}$", fontsize=10)
    guardar(fig, "p17_separable")


# ---------------------------------------------------------------- Problema 18
def p18():
    fig, ax = plt.subplots(figsize=(4.4, 3.6))
    X, Y = np.meshgrid(np.linspace(0, 1, 300), np.linspace(0, 1, 300))
    Z = np.where((Y >= X ** 2) & (Y <= X), X + Y, np.nan)
    im = ax.imshow(Z, origin="lower", extent=[0, 1, 0, 1], cmap=AZULES, vmin=0, vmax=2)
    x = np.linspace(0, 1, 200)
    ax.plot(x, x, color=CURVA, lw=1.6)
    ax.plot(x, x ** 2, color=CURVA, lw=1.6)
    x0 = 0.6
    ax.plot([x0, x0], [x0 ** 2, x0], color=SUP, lw=3)
    ax.text(x0 + 0.02, (x0 + x0 ** 2) / 2, r"$y\in[x^2,x]$", fontsize=9, va="center")
    ax.text(0.68, 0.84, r"$y=x$", fontsize=10)
    ax.text(0.78, 0.42, r"$y=x^2$", fontsize=10)
    ax.set_aspect("equal")
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label(r"$f=x+y$ en $D$")
    ax.set_title(r"$\iint_D(x+y)\,dA=\frac{3}{20}$", fontsize=10)
    guardar(fig, "p18_region")


# ---------------------------------------------------------------- Problema 19
def p19():
    z0 = 0.7
    fig, ax = plt.subplots(figsize=(4.4, 3.6))
    X, Y = np.meshgrid(np.linspace(-1, 1, 300), np.linspace(-1, 1, 300))
    im = ax.imshow(X * Y * z0, origin="lower", extent=[-1, 1, -1, 1], cmap=DIVERGENTE,
                   vmin=-0.7, vmax=0.7)
    n = 4
    malla(ax, np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1), color="white", lw=1)
    ax.add_patch(Rectangle((0.5, 0), 0.5, 0.5, fill=False, edgecolor=TEXTO, lw=2))
    ax.add_patch(Rectangle((-1, 0), 0.5, 0.5, fill=False, edgecolor=TEXTO, lw=2, ls="--"))
    ax.text(0.75, 0.25, "$R$", ha="center", va="center", fontsize=12)
    ax.text(-0.75, 0.25, "$T(R)$", ha="center", va="center", fontsize=11)
    ax.annotate("", (-0.55, 0.6), (0.55, 0.6),
                arrowprops=dict(arrowstyle="->", color=TEXTO, connectionstyle="arc3,rad=0.3"))
    ax.text(0, 0.82, r"$T(x,y,z)=(-x,y,z)$", ha="center", fontsize=9)
    ax.set_aspect("equal")
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label(rf"$xyz$ en el corte $z={z0}$")
    ax.set_title(r"$g\circ T=-g$: $\inf_{T(R)}g=-\sup_R g$", fontsize=10)
    guardar(fig, "p19_simetria")


# ---------------------------------------------------------------- Problema 20
def p20():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0), gridspec_kw={"wspace": 0.3})
    ax = axs[0]
    ax.plot([0, 1], [0, 1], color=SUP, lw=2.5)
    x0 = 0.35
    ax.plot([x0, x0], [0, 1], color=INF, lw=1.2, ls="--")
    ax.plot([x0], [x0], "o", color=ROJO, ms=6)
    ax.text(x0 + 0.03, 0.08, r"sección $y\mapsto f(x_0,y)$:" + "\n" + r"vale 1 sólo en $y=x_0$",
            fontsize=8.5)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    ax.set_title(r"$f=\mathbf{1}_{\{x=y\}}$", fontsize=10)
    ax = axs[1]
    d = 0.05
    ax.add_patch(Rectangle((0.5 - d, 0), 2 * d, 1, facecolor=SUP, alpha=0.3, lw=0))
    ys = np.array(sorted({float(Fraction(p, q)) for q in range(1, 40) for p in range(q + 1)}))
    ax.plot(np.full_like(ys, 0.5), ys, ".", color=ROJO, ms=1.5)
    ax.set_aspect("equal")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([0, 0.5, 1])
    ax.set_yticks([0, 1])
    ax.set_title(r"$g=1$ en $\{\frac{1}{2}\}\times(\mathbb{Q}\cap[0,1])$", fontsize=10)
    guardar(fig, "p20_secciones")


TODAS = [p01, p02, p03, p04, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18,
         p19, p20]

if __name__ == "__main__":
    for fn in TODAS:
        fn()
        print("ok", fn.__name__)
