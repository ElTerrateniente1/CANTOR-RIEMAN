"""Dibujo de cada escena del video (1920x1080).

Cada función dibuja(fig, b, u) pinta el estado del beat b con progreso de
animación u en [0, 1]; lo de los beats anteriores queda visible.
"""
import os
import sys
from fractions import Fraction

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "analisis2", "figuras"))
from estilo import (TEXTO, TEXTO2, REJILLA, INF, SUP, AQUA, ROJO, CURVA, TINTA,  # noqa: E402
                    AZULES, aplicar_estilo)
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch  # noqa: E402

aplicar_estilo(base=22)
plt.rcParams.update({"lines.linewidth": 3.0, "axes.linewidth": 1.4,
                     "xtick.labelsize": 18, "ytick.labelsize": 18,
                     "savefig.bbox": "standard"})

FIGS = os.path.join(AQUI, "build", "fig")
_cache_img = {}


def img(nombre):
    if nombre not in _cache_img:
        _cache_img[nombre] = plt.imread(os.path.join(FIGS, nombre + ".png"))
    return _cache_img[nombre]


def suave(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ utilidades
def marco(fig, titulo, k, total):
    fig.patch.set_facecolor("white")
    fig.text(0.045, 0.915, titulo, fontsize=40, color=TINTA, weight="bold", va="center")
    fig.add_artist(plt.Line2D([0.045, 0.955], [0.865, 0.865], color=TINTA, lw=2.5))
    fig.text(0.955, 0.915, f"{k} / {total}", fontsize=20, color=TEXTO2, ha="right",
             va="center")
    fig.text(0.045, 0.035, "De la integral de Riemann al análisis funcional", fontsize=16,
             color=TEXTO2, va="center")
    fig.text(0.955, 0.035, "Análisis II", fontsize=16, color=TEXTO2, ha="right", va="center")


def texto(fig, x, y, s, size=28, color=TEXTO, alpha=1.0, **kw):
    return fig.text(x, y, s, fontsize=size, color=color, alpha=alpha, va="center", **kw)


def caja(fig, x, y, w, h, s, size=28, color=TINTA, fondo="#f4f8fe", alpha=1.0, ha="center"):
    """Caja de esquinas redondeadas (radio fijo de 14 px).

    s puede ser una cadena (se centra) o una lista de líneas: cada línea se coloca
    en su propia franja, así las fórmulas con fracciones no se pisan.
    """
    ax = fig.add_axes([x, y, w, h])
    ax.set_axis_off()
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ancho, alto = w * 1920, h * 1080
    ax.add_patch(FancyBboxPatch((0.004, 0.01), 0.992, 0.98,
                                boxstyle=f"round,pad=0,rounding_size={14 / ancho:.5f}",
                                facecolor=fondo, edgecolor=color, lw=2.5, alpha=alpha,
                                transform=ax.transAxes, mutation_aspect=ancho / alto))
    tx = 0.5 if ha == "center" else 0.03
    lineas = s if isinstance(s, (list, tuple)) else [s]
    n = len(lineas)
    for i, linea in enumerate(lineas):
        ax.text(tx, 1 - (i + 0.5) / n, linea, fontsize=size, color=TEXTO, ha=ha, va="center",
                alpha=alpha, linespacing=1.5)
    return ax


def imagen(fig, rect, nombre, alpha=1.0):
    ax = fig.add_axes(rect)
    ax.imshow(img(nombre), alpha=alpha)
    ax.set_axis_off()
    return ax


def ejes(fig, rect):
    ax = fig.add_axes(rect)
    return ax


def darboux_1d(ax, f, a, b, n, alto_inf=1.0, alto_sup=1.0, creciente=True):
    pts = np.linspace(a, b, n + 1)
    L = U = 0
    for p, q in zip(pts[:-1], pts[1:]):
        t = np.linspace(p, q, 60)
        m, M = f(t).min(), f(t).max()
        L += m * (q - p)
        U += M * (q - p)
        if alto_inf > 0:
            ax.add_patch(Rectangle((p, 0), q - p, m * alto_inf, facecolor=INF, alpha=0.55,
                                   edgecolor="white", lw=1.5))
        if alto_sup > 0:
            ax.add_patch(Rectangle((p, m), q - p, (M - m) * alto_sup, facecolor=SUP, alpha=0.55,
                                   edgecolor="white", lw=1.5))
    return L, U


# ======================================================================= escenas
def e_portada(fig, b, u):
    fig.texts.clear()
    fig.patch.set_facecolor("white")
    if b == 0:
        texto(fig, 0.5, 0.60, "De la integral de Riemann", size=64, color=TINTA, ha="center",
              weight="bold")
        texto(fig, 0.5, 0.49, "al análisis funcional", size=64, color=TINTA, ha="center",
              weight="bold")
        texto(fig, 0.5, 0.36, r"sumas de Darboux  $\to$  funcionales  $\to$  Banach y Hilbert  "
              r"$\to$  operadores", size=28, color=TEXTO2, ha="center")
        texto(fig, 0.5, 0.12, "Análisis II · Licenciatura en Matemática", size=22,
              color=TEXTO2, ha="center")
        return
    texto(fig, 0.045, 0.915, "La ruta", size=40, color=TINTA, weight="bold")
    fig.add_artist(plt.Line2D([0.045, 0.955], [0.865, 0.865], color=TINTA, lw=2.5))
    nodos = [(0.17, 0.66, "Integral de Riemann\n" + r"$s(f,P)\leq\int f\leq S(f,P)$"),
             (0.50, 0.66, "La integral es un\nfuncional lineal acotado"),
             (0.83, 0.66, "Espacios de Banach\ny de Hilbert"),
             (0.17, 0.33, "Volterra, Fourier,\necuaciones integrales"),
             (0.50, 0.33, "Falta completitud:\nLebesgue, " + r"$L^p$"),
             (0.83, 0.33, "Operadores, dual,\ngrandes teoremas")]
    orden = [0, 1, 4, 2, 5, 3]
    flechas = [((0.17, 0.66), (0.50, 0.66)), ((0.50, 0.66), (0.50, 0.33)),
               ((0.50, 0.33), (0.83, 0.66)), ((0.83, 0.66), (0.83, 0.33)),
               ((0.83, 0.33), (0.17, 0.33))]
    k_vis = 6 if b >= 2 else max(1, int(np.ceil(suave(u) * 6)))
    for j in orden[:k_vis]:
        x, y, s = nodos[j]
        caja(fig, x - 0.13, y - 0.08, 0.26, 0.16, s.split("\n"), size=24)
    for (p, q), j in zip(flechas, range(5)):
        if j + 1 < k_vis:
            fig.add_artist(FancyArrowPatch(
                (p[0] + (0.13 if q[0] > p[0] else 0 if q[0] == p[0] else -0.13),
                 p[1] - (0.08 if q[1] < p[1] else 0) + (0.08 if q[1] > p[1] else 0)),
                (q[0] - (0.13 if q[0] > p[0] else 0 if q[0] == p[0] else -0.13),
                 q[1] + (0.08 if q[1] < p[1] else 0) - (0.08 if q[1] > p[1] else 0)),
                arrowstyle="-|>", mutation_scale=30, color=TINTA, lw=2.5,
                transform=fig.transFigure))
    if b >= 2:
        a = suave(u)
        for i, s in enumerate(["Solucionario (20 problemas)", "Apuntes desarrollados",
                               "Guía: Riemann → análisis funcional"]):
            caja(fig, 0.08 + 0.29 * i, 0.08, 0.26, 0.09, s, size=21, color=AQUA,
                 fondo="#effaf6", alpha=a)


def e_darboux(fig, b, u):
    f = lambda t: t ** 2
    ax = ejes(fig, [0.06, 0.13, 0.50, 0.68])
    x = np.linspace(0, 1, 300)
    ax.plot(x, f(x), color=CURVA, zorder=5)
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0, 1.08)
    n = 8 if b >= 3 else 4
    pts = np.linspace(0, 1, n + 1)
    if b == 0:
        k = int(np.ceil(suave(u) * (n + 1)))
        ax.plot(pts[:k], np.zeros(k), "o", color=TINTA, ms=12, zorder=6, clip_on=False)
    else:
        ax.plot(pts, np.zeros_like(pts), "o", color=TINTA, ms=12, zorder=6, clip_on=False)
    ax.set_xticks(pts)
    ax.set_xticklabels([f"{t:g}" if n == 4 else rf"$\frac{{{k}}}{{8}}$" for k, t in
                        enumerate(pts)])
    if b >= 1:
        ui = suave(min(1, 2 * u)) if b == 1 else 1
        us = suave(max(0, 2 * u - 1)) if b == 1 else 1
        L, U = darboux_1d(ax, f, 0, 1, n, ui, us)
    tx = 0.62
    texto(fig, tx, 0.78, r"$P=\{t_0<t_1<\cdots<t_n\}$", size=30)
    if b >= 1:
        texto(fig, tx, 0.68, r"$m_i=\inf_{[t_{i-1},t_i]}f$,   $M_i=\sup_{[t_{i-1},t_i]}f$", size=28)
    if b >= 2:
        texto(fig, tx, 0.56, r"$L(f,P)=\sum_i m_i\,(t_i-t_{i-1})$", size=30, color=INF)
        texto(fig, tx, 0.47, r"$U(f,P)=\sum_i M_i\,(t_i-t_{i-1})$", size=30, color=SUP)
        texto(fig, tx, 0.39, r"(en $\mathbb{R}^n$: $s(f,P)$ y $S(f,P)$)", size=24, color=TEXTO2)
    if b == 2:
        texto(fig, tx, 0.26, rf"$n=4$:  $L={L:.4f}$,  $U={U:.4f}$", size=28)
    if b >= 3:
        texto(fig, tx, 0.26, r"$n=8$:  $L=\frac{35}{128}\approx0.273$", size=30, color=INF)
        texto(fig, tx, 0.17, r"$U=\frac{51}{128}\approx0.398$,   $\frac{1}{3}\approx0.333$",
              size=30, color=SUP)
        ax.axhline(1 / 3, color=AQUA, ls="--", lw=2.5)


def e_refinar(fig, b, u):
    f = lambda t: t ** 2
    if b <= 1:
        g = lambda t: 1.0 + 0.9 * (t - 1.1) ** 2 + 0.2 * np.sin(4 * t)
        ax = ejes(fig, [0.06, 0.14, 0.52, 0.66])
        a_, b_, z = 0.0, 3.0, 1.9
        x = np.linspace(a_, b_, 400)
        m = g(x).min()
        t2 = np.linspace(z, b_, 300)
        m2 = g(t2).min()
        ax.add_patch(Rectangle((a_, 0), b_ - a_, m, facecolor=INF, alpha=0.55, lw=0))
        ax.add_patch(Rectangle((z, m), b_ - z, (m2 - m) * suave(u if b == 0 else 1),
                               facecolor=AQUA, alpha=0.75, lw=0))
        ax.axvline(z, color=SUP, ls="--", lw=2.5)
        ax.plot(x, g(x), color=CURVA)
        ax.text(z, -0.3, "$z$", ha="center", fontsize=28)
        ax.set_xticks([a_, b_])
        ax.set_xticklabels(["$t_{k-1}$", "$t_k$"])
        ax.set_yticks([])
        ax.set_ylim(0, 4.6)
        texto(fig, 0.62, 0.74, r"$P\subset Q\ \Rightarrow$", size=32)
        texto(fig, 0.62, 0.64, r"$L(f,P)\leq L(f,Q)$", size=32, color=INF)
        texto(fig, 0.62, 0.55, r"$U(f,Q)\leq U(f,P)$", size=32, color=SUP)
        if b >= 1:
            texto(fig, 0.62, 0.40, r"$[t_{k-1},z]\subset[t_{k-1},t_k]$", size=28)
            texto(fig, 0.62, 0.31, r"$\Rightarrow\ \inf_{[t_{k-1},z]}f\ \geq\ \inf_{[t_{k-1},t_k]}f$",
                  size=28)
            texto(fig, 0.62, 0.20, "ganancia de la suma inferior (aqua)", size=24, color=TEXTO2)
        return
    ns = [2, 4, 8, 16, 32, 64]
    k = len(ns) - 1 if b >= 3 else min(len(ns) - 1, int(suave(u) * len(ns)))
    n = ns[k]
    ax = ejes(fig, [0.06, 0.14, 0.46, 0.66])
    L, U = darboux_1d(ax, f, 0, 1, n)
    x = np.linspace(0, 1, 300)
    ax.plot(x, f(x), color=CURVA)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.05)
    ax.set_title(rf"$n={n}$:   $U-L={U-L:.4f}=\frac{{1}}{{{n}}}$", fontsize=28)
    ax2 = ejes(fig, [0.60, 0.42, 0.34, 0.38])
    ax2.plot(ns[:k + 1], [1 / m for m in ns[:k + 1]], "o-", color=SUP, ms=10)
    ax2.set_xscale("log", base=2)
    ax2.set_xlim(1.6, 80)
    ax2.set_ylim(0, 0.55)
    ax2.set_xlabel("$n$", fontsize=22)
    ax2.set_title(r"$U(f,P_n)-L(f,P_n)=\frac{1}{n}$", fontsize=26)
    if b >= 3:
        texto(fig, 0.56, 0.24, r"$L(f,P_1)\leq L(f,P_1\cup P_2)\leq U(f,P_1\cup P_2)\leq U(f,P_2)$",
              size=26, alpha=suave(u))


def e_criterio(fig, b, u):
    caja(fig, 0.06, 0.66, 0.88, 0.14,
         r"$f$ integrable  $\Longleftrightarrow$  $\sup_P L(f,P)=\inf_P U(f,P)$", size=32)
    if b >= 1:
        caja(fig, 0.06, 0.48, 0.88, 0.14,
             r"$\Longleftrightarrow\quad\forall\varepsilon>0\ \ \exists P:\ \ U(f,P)-L(f,P)<\varepsilon$",
             size=32, color=SUP, fondo="#fff4ec", alpha=suave(u) if b == 1 else 1)
    if b == 2:
        ax = ejes(fig, [0.08, 0.12, 0.84, 0.30])
        ax.set_axis_off()
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1, 1)
        ax.axhline(0, color=TEXTO2, lw=2)
        s = suave(u)
        xl = -0.9 + 0.45 * s
        xu = 0.95 - 0.45 * s
        ax.plot([xl], [0], "o", color=INF, ms=18)
        ax.plot([xu], [0], "o", color=SUP, ms=18)
        ax.plot([0], [0], "o", color=TEXTO, ms=14)
        ax.text(0, 0.45, r"$A=\int f$", ha="center", fontsize=28)
        ax.text(xl, -0.55, r"$L(f,P_1\cup P_2)$" if s > 0.5 else r"$L(f,P_1)$", ha="center",
                fontsize=26, color=INF)
        ax.text(xu, -0.55, r"$U(f,P_1\cup P_2)$" if s > 0.5 else r"$U(f,P_2)$", ha="center",
                fontsize=26, color=SUP)
        ax.text(0, -0.95, "la partición común acerca las dos sumas a la vez", ha="center",
                fontsize=22, color=TEXTO2)
    if b >= 3:
        a = suave(u)
        imagen(fig, [0.03, 0.08, 0.47, 0.36], "a05_continua", alpha=a)
        imagen(fig, [0.52, 0.08, 0.45, 0.36], "p11_monotona", alpha=a)


def _malla(ax, xs, ys, color, lw=3):
    for xx in xs:
        ax.plot([xx, xx], [ys[0], ys[-1]], color=color, lw=lw)
    for yy in ys:
        ax.plot([xs[0], xs[-1]], [yy, yy], color=color, lw=lw)


def e_rn(fig, b, u):
    Px, Py = [0, .4, 1], [0, .6, 1]
    Qx, Qy = [0, .7, 1], [0, .3, 1]
    Tx, Ty = [0, .4, .7, 1], [0, .3, .6, 1]
    if b >= 3:
        imagen(fig, [0.03, 0.10, 0.60, 0.72], "p04_darboux_2d")
        texto(fig, 0.66, 0.66, r"$f=x^2+y^2$ en $[0,1]^2$", size=30)
        texto(fig, 0.66, 0.54, r"$S(f,P_n)-s(f,P_n)=\frac{2}{n}$", size=34, color=SUP)
        texto(fig, 0.66, 0.42, r"$\int_{[0,1]^2}f=\frac{2}{3}$", size=34, color=INF)
        return
    paneles = [[0.05, 0.16, 0.27, 0.56], [0.365, 0.16, 0.27, 0.56], [0.68, 0.16, 0.27, 0.56]]
    titulos = [r"$P=P_x\times P_y$", r"$P\cup Q$ (bloques)", r"$T=(P_x\cup Q_x)\times(P_y\cup Q_y)$"]
    for j in range(min(b + 1, 3)):
        ax = ejes(fig, paneles[j])
        ax.set_xlim(-0.03, 1.03)
        ax.set_ylim(-0.03, 1.03)
        ax.set_aspect("equal")
        ax.set_axis_off()
        al = suave(u) if j == b else 1
        if j == 0:
            for i in range(2):
                for k in range(2):
                    ax.add_patch(Rectangle((Px[i], Py[k]), Px[i + 1] - Px[i], Py[k + 1] - Py[k],
                                           facecolor=AZULES(0.2 + 0.2 * (i + k)), alpha=al,
                                           edgecolor="white", lw=4))
        elif j == 1:
            for xs, ys, col, h in [(Px, Py, INF, "//"), (Qx, Qy, SUP, "\\\\")]:
                for i in range(2):
                    for k in range(2):
                        ax.add_patch(Rectangle((xs[i], ys[k]), xs[i + 1] - xs[i], ys[k + 1] - ys[k],
                                               facecolor="none", hatch=h, edgecolor=col, lw=3,
                                               alpha=al))
            ax.text(0.5, -0.12, r"$\sum\mathrm{vol}=2\,\mathrm{vol}(I)$", ha="center", fontsize=24)
        else:
            _malla(ax, Tx, Ty, AQUA)
            vp = {(x, y) for x in Px for y in Py} | {(x, y) for x in Qx for y in Qy}
            for x in Tx:
                for y in Ty:
                    if (x, y) in vp:
                        ax.plot(x, y, "o", color=TEXTO, ms=10)
                    else:
                        ax.plot(x, y, "o", mfc="white", mec=ROJO, mew=3, ms=16, alpha=al)
            ax.text(0.5, -0.12, "rojo: vértices que no están en P ni en Q", ha="center",
                    fontsize=20, color=TEXTO2)
        ax.set_title(titulos[j], fontsize=24)


def e_fronteras(fig, b, u):
    if b >= 3:
        caja(fig, 0.06, 0.50, 0.88, 0.26,
             ["Criterio de Lebesgue: $f$ acotada es integrable  $\\Longleftrightarrow$",
              "sus discontinuidades forman un conjunto de medida cero"], size=32)
        texto(fig, 0.08, 0.36, "medida cero: rectas, segmentos, gráficas de funciones continuas,",
              size=26, alpha=suave(u))
        texto(fig, 0.08, 0.28, "conjuntos numerables (como los racionales)", size=26,
              alpha=suave(u))
        return
    if b <= 1:
        n = 6
    else:
        ns = [6, 8, 12, 16, 24, 32, 48]
        n = ns[min(len(ns) - 1, int(suave(u) * len(ns)))]
    ax = ejes(fig, [0.05, 0.08, 0.40, 0.68])
    h = 1 / n
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if b >= 1 and i + j <= n:
                ax.add_patch(Rectangle(((i - 1) * h, (j - 1) * h), h, h, facecolor=INF, alpha=0.6,
                                       lw=0))
            elif b >= 1 and i + j <= n + 2:
                ax.add_patch(Rectangle(((i - 1) * h, (j - 1) * h), h, h, facecolor=SUP,
                                       alpha=0.6 * (suave(u) if b == 1 else 1), lw=0))
    for t in np.linspace(0, 1, n + 1):
        ax.plot([t, t], [0, 1], color=REJILLA, lw=1)
        ax.plot([0, 1], [t, t], color=REJILLA, lw=1)
    ax.fill([0, 1, 0], [0, 0, 1], color=AQUA, alpha=0.12 if b == 0 else 0)
    ax.plot([0, 1], [1, 0], color=CURVA, lw=3)
    ax.set_aspect("equal")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    ax.set_title(r"$f=\mathbf{1}_D$,  $D=\{x+y\leq 1\}$", fontsize=26)
    texto(fig, 0.50, 0.74, rf"$n={n}$", size=32)
    if b >= 1:
        texto(fig, 0.50, 0.64, rf"azul (dentro): $\frac{{n(n-1)}}{{2}}={n*(n-1)//2}$", size=28,
              color=INF)
        texto(fig, 0.50, 0.55, rf"naranja (frontera): $2n-1={2*n-1}$", size=28, color=SUP)
        texto(fig, 0.50, 0.44, rf"$S-s=\frac{{2n-1}}{{n^2}}={(2*n-1)/n**2:.4f}$", size=30)
    if b >= 2:
        texto(fig, 0.50, 0.33, r"$\int_{[0,1]^2}\mathbf{1}_D=\frac{1}{2}$", size=30, color=INF)
        ax2 = ejes(fig, [0.76, 0.12, 0.20, 0.30])
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if abs(i - j) <= 1:
                    ax2.add_patch(Rectangle(((i - 1) * h, (j - 1) * h), h, h, facecolor=SUP,
                                            alpha=0.6, lw=0))
        ax2.plot([0, 1], [0, 1], color=CURVA, lw=2)
        ax2.set_aspect("equal")
        ax2.set_xticks([])
        ax2.set_yticks([])
        ax2.set_title(rf"diagonal: $\frac{{3n-2}}{{n^2}}={(3*n-2)/n**2:.3f}$", fontsize=20)


def _racionales(lo, hi, qmax):
    out = set()
    for q in range(1, qmax + 1):
        for p in range(int(np.ceil(lo * q)), int(np.floor(hi * q)) + 1):
            out.add(p / q)
    return np.array(sorted(out))


def e_dirichlet(fig, b, u):
    cx, cy = 0.6180339, 0.3819660
    if b == 0:
        w = 1.0
        x0, y0 = 0.0, 0.0
    elif b == 1:
        w = 10 ** (-3.5 * suave(u))
        x0, y0 = cx - w * cx, cy - w * cy
    else:
        w = 10 ** -3.5
        x0, y0 = cx - w * cx, cy - w * cy
    ax = ejes(fig, [0.05, 0.08, 0.40, 0.70])
    q = int(np.sqrt(120 / w)) if w < 1 else 18
    rx = _racionales(x0, x0 + w, q)
    ry = _racionales(y0, y0 + w, q)
    X, Y = np.meshgrid(rx, ry)
    ax.plot(X.ravel(), Y.ravel(), ".", color=SUP, ms=4)
    rng = np.random.default_rng(int(1e6 * w) % 1000)
    ax.plot(x0 + w * rng.random(150), y0 + w * rng.random(150), "x", color=INF, ms=8, mew=2)
    ax.set_xlim(x0, x0 + w)
    ax.set_ylim(y0, y0 + w)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(True)
        s.set_color(TINTA)
    if w > 0.999:
        ax.set_title(r"ventana $[0,1]^2$", fontsize=24)
    else:
        num = f"{1 / w:,.0f}".replace(",", r"\,")
        ax.set_title(rf"zoom $\times{num}$", fontsize=24)
    texto(fig, 0.52, 0.74, r"$f(x,y)=1$ si $x,y\in\mathbb{Q}$;  $0$ si no", size=30)
    texto(fig, 0.52, 0.64, "naranja: f = 1     azul: f = 0", size=26, color=TEXTO2)
    if b >= 1:
        texto(fig, 0.52, 0.52, r"en todo bloque $R$:  $m_R=0$,  $M_R=1$", size=30)
    if b >= 2:
        caja(fig, 0.52, 0.20, 0.42, 0.22,
             [r"$s(f,P)=0,\quad S(f,P)=1$", "para toda partición: no integrable"], size=28,
             color=ROJO, fondo="#fdeeee", alpha=suave(u))


def e_fubini(fig, b, u):
    caja(fig, 0.05, 0.70, 0.90, 0.12,
         r"$\int_{A\times B}f=\int_A\left(\int_B f(x,y)\,dy\right)dx$   (si las secciones son integrables)",
         size=28)
    if b == 1:
        imagen(fig, [0.03, 0.18, 0.45, 0.46], "p17_separable", alpha=suave(u))
        imagen(fig, [0.52, 0.16, 0.30, 0.50], "p18_region", alpha=suave(u))
        texto(fig, 0.83, 0.52, r"$\frac{32}{3}$ y $\frac{3}{20}$", size=34)
    if b >= 2:
        imagen(fig, [0.03, 0.12, 0.55, 0.52], "p20_secciones")
        texto(fig, 0.60, 0.55, r"$h=1$ en $\{\frac{1}{2}\}\times(\mathbb{Q}\cap[0,1])$", size=28)
        texto(fig, 0.60, 0.45, r"$\iint h=0$, pero $y\mapsto h(\frac{1}{2},y)$", size=28)
        texto(fig, 0.60, 0.37, "es la función de Dirichlet", size=28, color=ROJO)
    if b >= 3:
        texto(fig, 0.60, 0.25, r"Fubini: $\int f=\int_A\underline{\mathcal{L}}(x)\,dx=\int_A\overline{\mathcal{U}}(x)\,dx$",
              size=26, alpha=suave(u))
        texto(fig, 0.60, 0.17, "secciones: casi todo x, no todo x", size=24, color=TEXTO2,
              alpha=suave(u))


def e_puente(fig, b, u):
    ax = ejes(fig, [0.05, 0.56, 0.90, 0.27])
    ax.set_axis_off()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    x = np.linspace(0.3, 2.5, 100)
    ax.plot(x, 1.3 + 0.6 * np.sin(2.6 * x), color=INF, lw=4)
    ax.text(1.4, 0.3, r"$f\in\mathcal{R}(I)$", fontsize=28, ha="center")
    s = suave(u) if b == 0 else 1
    ax.add_patch(FancyBboxPatch((4.0, 0.6), 2.0, 1.8, boxstyle="round,pad=0.1",
                                facecolor="#f4f8fe", edgecolor=TINTA, lw=3, alpha=s))
    ax.text(5.0, 1.5, r"$\int_I$", fontsize=56, ha="center", va="center", alpha=s, color=TINTA)
    ax.annotate("", (3.9, 1.5), (2.8, 1.5), arrowprops=dict(arrowstyle="-|>", lw=3, color=TINTA),
                alpha=s)
    ax.annotate("", (7.4, 1.5), (6.2, 1.5), arrowprops=dict(arrowstyle="-|>", lw=3, color=TINTA),
                alpha=s)
    ax.text(8.4, 1.5, r"$\in\mathbb{R}$", fontsize=40, ha="center", va="center", alpha=s)
    if b >= 1:
        texto(fig, 0.06, 0.48, r"lineal:  $\int(\alpha f+\beta g)=\alpha\int f+\beta\int g$", size=30,
              alpha=suave(u) if b == 1 else 1)
    if b >= 2:
        texto(fig, 0.06, 0.38, r"acotado:  $\left|\int_I f\right|\leq \mathrm{vol}(I)\,\|f\|_\infty$,"
              r"   (norma $\mathrm{vol}(I)$)", size=28, alpha=suave(u) if b == 2 else 1)
        texto(fig, 0.06, 0.29, r"positivo:  $f\geq0\ \Rightarrow\ \int f\geq0$", size=30,
              alpha=suave(u) if b == 2 else 1)
    if b >= 3:
        ax2 = ejes(fig, [0.62, 0.10, 0.34, 0.36])
        xx = np.linspace(0, 1, 300)
        g = 0.5 + 0.3 * np.sin(6 * xx)
        eps = 0.12
        ax2.fill_between(xx, g - eps, g + eps, color=AQUA, alpha=0.2, lw=0)
        ax2.plot(xx, g, color=CURVA)
        nn = 1 + int(8 * suave(u))
        for k in range(1, nn + 1):
            ax2.plot(xx, g + 0.5 / k * np.cos(15 * xx + k), color=SUP, lw=1.5, alpha=0.3 + 0.07 * k)
        ax2.set_xticks([])
        ax2.set_yticks([])
        ax2.set_title(r"$\|f_n-f\|_\infty\to0\ \Rightarrow\ \int f_n\to\int f$", fontsize=24)
        texto(fig, 0.06, 0.18, r"$\left|\int f_n-\int f\right|\leq\mathrm{vol}(I)\,\|f_n-f\|_\infty$",
              size=28)


def e_completitud(fig, b, u):
    if b <= 1:
        lista = []
        for q in range(1, 60):
            for p in range(q + 1):
                v = Fraction(p, q)
                if v not in lista:
                    lista.append(v)
        n = int(1 + 399 * suave(u) ** 2) if b == 0 else 400
        ax = ejes(fig, [0.06, 0.14, 0.55, 0.62])
        r = np.array([float(v) for v in lista[:n]])
        ax.vlines(r, 0, 1, color=SUP, lw=2 if n < 60 else 0.8)
        ax.set_ylim(0, 1.1)
        ax.set_xlim(0, 1)
        ax.set_title(rf"$f_n=\mathbf{{1}}_{{\{{r_1,\ldots,r_n\}}}}$,  $n={n}$", fontsize=28)
        texto(fig, 0.66, 0.70, r"$\int_0^1 f_n=0$ para todo $n$", size=30)
        if b >= 1:
            texto(fig, 0.66, 0.58, r"$f_n\uparrow\mathbf{1}_{\mathbb{Q}\cap[0,1]}$", size=32)
            texto(fig, 0.66, 0.48, "(Dirichlet: no integrable)", size=28, color=ROJO)
            texto(fig, 0.66, 0.34, r"$\mathcal{R}[0,1]$ no es cerrado", size=30)
            texto(fig, 0.66, 0.26, "bajo límites puntuales", size=30)
        return
    ax = ejes(fig, [0.06, 0.14, 0.55, 0.62])
    x = np.linspace(0, 1, 800)
    nmax = 2 + int(60 * suave(u)) if b == 2 else 62
    for k, n in enumerate([2, 4, 8, 16, 32, 62]):
        if n <= nmax:
            ax.plot(x, np.clip(n * (x - 0.5) + 0.5, 0, 1), color=AZULES(0.3 + 0.12 * k), lw=2.5)
    ax.plot([0, 0.5], [0, 0], color=SUP, lw=5, alpha=0.8)
    ax.plot([0.5, 1], [1, 1], color=SUP, lw=5, alpha=0.8)
    ax.set_title(r"rampas $f_n$ en $(C[0,1],\|\cdot\|_1)$", fontsize=28)
    ax.set_xticks([0, 0.5, 1])
    texto(fig, 0.66, 0.70, r"$\|f\|_1=\int_0^1|f|$", size=32)
    texto(fig, 0.66, 0.60, r"$\|f_n-f_m\|_1\leq\frac{1}{\min(n,m)}$: Cauchy", size=28)
    texto(fig, 0.66, 0.50, "límite: un escalón (no continuo)", size=28, color=ROJO)
    if b >= 3:
        caja(fig, 0.64, 0.16, 0.32, 0.24,
             ["Lebesgue:", r"$L^1$ es completo y es la", r"completación de $(C,\|\cdot\|_1)$"],
             size=26, color=AQUA, fondo="#effaf6", alpha=suave(u))


def e_normas(fig, b, u):
    if b == 0 or b == 3:
        texto(fig, 0.06, 0.74, r"(N1)  $\|x\|=0\Leftrightarrow x=0$", size=32)
        texto(fig, 0.06, 0.64, r"(N2)  $\|\lambda x\|=|\lambda|\,\|x\|$", size=32)
        texto(fig, 0.06, 0.54, r"(N3)  $\|x+y\|\leq\|x\|+\|y\|$", size=32)
        if b == 3:
            caja(fig, 0.06, 0.12, 0.88, 0.30,
                 ["Banach = normado completo (toda sucesión de Cauchy converge)",
                  r"$(C[a,b],\|\cdot\|_\infty)$: Banach      $(C[a,b],\|\cdot\|_1)$: no"],
                 size=30, alpha=suave(u))
        return
    if b == 1:
        ax = ejes(fig, [0.06, 0.08, 0.40, 0.70])
        t = np.linspace(0, 2 * np.pi, 800)
        c, s = np.cos(t), np.sin(t)
        for p, col in [(1, INF), (2, SUP)]:
            r = 1 / (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
            ax.plot(r * c, r * s, color=col, lw=2, alpha=0.5)
        ax.plot([1, -1, -1, 1, 1], [1, 1, -1, -1, 1], color=AQUA, lw=2, alpha=0.5)
        lp = np.log(1) + (np.log(40) - np.log(1)) * suave(u)
        p = np.exp(lp)
        r = 1 / (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
        ax.plot(r * c, r * s, color=TINTA, lw=4)
        ax.set_aspect("equal")
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.axhline(0, color=REJILLA, lw=1)
        ax.axvline(0, color=REJILLA, lw=1)
        ax.set_title(rf"$\{{\|x\|_p\leq1\}}$,  $p={p:.2f}$", fontsize=28)
        texto(fig, 0.54, 0.70, r"$\|x\|_p=(|x_1|^p+|x_2|^p)^{1/p}$", size=30)
        texto(fig, 0.54, 0.58, r"$p=1$: rombo   $p=2$: círculo   $p=\infty$: cuadrado", size=26)
        texto(fig, 0.54, 0.44, "dimensión finita: todas las normas", size=28)
        texto(fig, 0.54, 0.36, r"son equivalentes: $c\|x\|_a\leq\|x\|_b\leq C\|x\|_a$", size=28)
        return
    ax = ejes(fig, [0.06, 0.10, 0.50, 0.64])
    x = np.linspace(0, 1, 400)
    nmax = 1 + int(59 * suave(u))
    for n in [1, 2, 4, 8, 16, 32, 60]:
        if n <= nmax:
            ax.plot(x, x ** n, color=AZULES(0.25 + 0.7 * np.log(n) / np.log(60)), lw=2.5)
    ax.set_title(rf"$f_n(x)=x^n$,  $n={nmax}$", fontsize=28)
    texto(fig, 0.60, 0.66, rf"$\|f_n\|_\infty=1$", size=34, color=SUP)
    texto(fig, 0.60, 0.54, rf"$\|f_n\|_1=\frac{{1}}{{n+1}}={1/(nmax+1):.3f}$", size=34, color=INF)
    texto(fig, 0.60, 0.40, r"no existe $c>0$ con $c\|f\|_\infty\leq\|f\|_1$", size=28)


def e_hilbert(fig, b, u):
    if b <= 1:
        texto(fig, 0.06, 0.76, r"$\langle f,g\rangle=\int_a^b f\,g$,   $\|f\|_2=\sqrt{\langle f,f\rangle}$",
              size=30)
        texto(fig, 0.06, 0.66, r"Cauchy–Schwarz: $|\langle f,g\rangle|\leq\|f\|_2\,\|g\|_2$", size=30)
        texto(fig, 0.06, 0.56, "Hilbert = producto interno + completo  (ej.: " + r"$L^2$, $\ell^2$)",
              size=28)
        if b >= 1:
            imagen(fig, [0.50, 0.08, 0.46, 0.44], "g10_proyeccion", alpha=suave(u) if b == 1 else 1)
            texto(fig, 0.06, 0.40, r"$M$ cerrado: existe $P_Mx$ más cercano", size=28)
            texto(fig, 0.06, 0.32, r"y $x-P_Mx\perp M$", size=28)
        return
    ax = ejes(fig, [0.06, 0.14, 0.56, 0.62])
    x = np.linspace(-np.pi, np.pi, 1500)
    ax.plot(x, np.sign(x), color=TEXTO2, lw=2, ls="--")
    N = 1 + 2 * int(30 * suave(u)) if b == 2 else 61
    S = sum(4 / (np.pi * m) * np.sin(m * x) for m in range(1, N + 1, 2))
    ax.plot(x, S, color=SUP, lw=3)
    ax.set_ylim(-1.4, 1.4)
    ax.set_xticks([-np.pi, 0, np.pi])
    ax.set_xticklabels([r"$-\pi$", "0", r"$\pi$"])
    ax.set_title(rf"$S_N=\sum_{{k\ \mathrm{{impar}}\leq N}}\frac{{4}}{{\pi k}}\sin kx$,  $N={N}$",
                 fontsize=26)
    err = np.sqrt(np.trapezoid((np.sign(x) - S) ** 2, x))
    texto(fig, 0.66, 0.70, rf"$\|f-S_N\|_2\approx{err:.3f}$", size=32)
    texto(fig, 0.66, 0.60, "pico de Gibbs: no uniforme", size=26, color=TEXTO2)
    if b >= 3:
        caja(fig, 0.64, 0.12, 0.33, 0.38,
             ["Parseval:", r"$\frac{1}{\pi}\int_{-\pi}^{\pi}|f|^2=2=\frac{16}{\pi^2}\,\sum_{k\ \mathrm{impar}}\frac{1}{k^2}$",
              r"$\Rightarrow\ \sum_{k\ \mathrm{impar}}\frac{1}{k^2}=\frac{\pi^2}{8}$"],
             size=26, alpha=suave(u))


def e_operadores(fig, b, u):
    texto(fig, 0.06, 0.78, r"$T$ continuo $\Leftrightarrow$ acotado: $\|Tx\|\leq C\|x\|$", size=30)
    if b == 1:
        ax = ejes(fig, [0.06, 0.12, 0.56, 0.56])
        x = np.linspace(0, 1, 800)
        f = np.where(x < 0.5, 1.0, -1.0) + 0.3 * np.sin(12 * x)
        dx = x[1] - x[0]
        V = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) * dx])
        k = max(2, int(len(x) * suave(u)))
        ax.plot(x, f, color=TEXTO2, lw=2, label="$f$ (discontinua)")
        ax.plot(x[:k], 3 * V[:k], color=INF, lw=4, label=r"$3\,Vf$ (continua)")
        ax.axhline(0, color=REJILLA, lw=1)
        ax.legend(fontsize=22, loc="lower left")
        ax.set_xlim(0, 1)
        ax.set_ylim(-1.5, 1.6)
        texto(fig, 0.66, 0.60, r"$(Vf)(x)=\int_a^x f$", size=34, color=INF)
        texto(fig, 0.66, 0.50, r"$\|Vf\|_\infty\leq(b-a)\|f\|_\infty$", size=30)
        texto(fig, 0.66, 0.40, "(Teorema 8 de los apuntes)", size=24, color=TEXTO2)
    elif b == 2:
        ax = ejes(fig, [0.06, 0.12, 0.40, 0.56])
        ax2 = ejes(fig, [0.55, 0.12, 0.40, 0.56])
        x = np.linspace(0, 2 * np.pi, 1000)
        n = 1 + int(9 * suave(u))
        ax.plot(x, np.sin(n * x), color=INF, lw=2.5)
        ax2.plot(x, n * np.cos(n * x), color=SUP, lw=2.5)
        ax.set_ylim(-10.5, 10.5)
        ax2.set_ylim(-10.5, 10.5)
        ax.set_title(rf"$\sin({n}x)$:  norma $1$", fontsize=26)
        ax2.set_title(rf"$D\sin({n}x)={n}\cos({n}x)$:  norma ${n}$", fontsize=26)
        for a in (ax, ax2):
            a.set_xticks([])
    elif b == 3:
        ax = ejes(fig, [0.06, 0.12, 0.46, 0.56])
        x = np.linspace(0, 1, 300)
        N = int(6 * suave(u))
        ax.plot(x, np.exp(x), color=TEXTO2, lw=2, ls="--", label="$e^x$")
        from math import factorial
        S = sum(x ** k / factorial(k) for k in range(N + 1))
        ax.plot(x, S, color=SUP, lw=3.5, label=rf"$\sum_{{k\leq {N}}}V^k1$")
        ax.legend(fontsize=22, loc="upper left")
        texto(fig, 0.56, 0.62, r"$u=1+\lambda Vu\ \Rightarrow\ u=\sum_k\lambda^kV^k1$", size=28)
        texto(fig, 0.56, 0.52, r"$\|V^n\|\leq\frac{(b-a)^n}{n!}$: converge para todo $\lambda$",
              size=26)
        texto(fig, 0.56, 0.42, r"$V^k1=\frac{x^k}{k!}\ \Rightarrow\ u=e^{\lambda x}$", size=30,
              color=SUP)
    else:
        texto(fig, 0.06, 0.66, r"$\|T\|=\sup_{\|x\|\leq1}\|Tx\|$", size=30)
        texto(fig, 0.06, 0.56, r"$\mathcal{B}(X,Y)$ es Banach si $Y$ lo es", size=30)


def e_dual(fig, b, u):
    texto(fig, 0.06, 0.78, r"$X^*=\{\varphi:X\to\mathbb{R}$ lineal y continuo$\}$", size=30)
    if b >= 0:
        texto(fig, 0.06, 0.68, r"Riesz (Hilbert):  $\varphi(x)=\langle x,y\rangle$;  en $L^2$: "
              r"$\varphi(f)=\int f\,g$", size=28)
    if b >= 1:
        texto(fig, 0.06, 0.58, r"Riesz (1909) en $C[a,b]$:  $\varphi(f)=\int_a^b f\,dg$  "
              r"(Riemann–Stieltjes)", size=28, alpha=suave(u) if b == 1 else 1)
    if b == 2:
        caja(fig, 0.06, 0.22, 0.88, 0.26,
             [r"$\overline{J}(f)=\inf_P S(f,P)$ es sublineal  $\Rightarrow$  Hahn–Banach:",
              r"existe $\Phi$ lineal en las acotadas con $\underline{J}(f)\leq\Phi(f)\leq\overline{J}(f)$"],
             size=27, alpha=suave(u))
    if b >= 3:
        texto(fig, 0.06, 0.48, r"Hahn–Banach: $\overline{J}$ sublineal $\Rightarrow$ $\int$ se extiende"
              " a todas las acotadas", size=26, color=TEXTO2)
        # Riemann–Lebesgue dibujado aquí mismo: f(x) = 1 + x^2 en [0, 1]
        n = 1 + int(29 * suave(u))
        x = np.linspace(0, 1, 3000)
        f = 1 + x ** 2
        y = f * np.sin(2 * np.pi * n * x)
        ax = ejes(fig, [0.06, 0.10, 0.42, 0.28])
        ax.fill_between(x, 0, y, where=y >= 0, color=SUP, alpha=0.45, lw=0, interpolate=True)
        ax.fill_between(x, 0, y, where=y < 0, color=INF, alpha=0.45, lw=0, interpolate=True)
        ax.plot(x, f, color=TEXTO2, lw=1.5, ls="--")
        ax.plot(x, -f, color=TEXTO2, lw=1.5, ls="--")
        ax.set_xlim(0, 1)
        ax.set_ylim(-2.2, 2.2)
        ax.set_title(rf"$f(x)\sin(2\pi n x)$,  $f=1+x^2$,  $n={n}$", fontsize=24)
        ns = np.arange(1, n + 1)
        I = [np.trapezoid(f * np.sin(2 * np.pi * m * x), x) for m in ns]
        ax2 = ejes(fig, [0.56, 0.10, 0.20, 0.26])
        ax2.axhline(0, color=REJILLA, lw=1)
        ax2.plot(ns, I, "o-", color=SUP, ms=6, lw=2)
        ax2.set_xlim(0, 31)
        ax2.set_ylim(-0.2, 0.05)
        ax2.set_title(r"$\int_0^1 f(x)\sin(2\pi nx)\,dx$", fontsize=22)
        texto(fig, 0.79, 0.34, "Riemann–Lebesgue:", size=24, color=TEXTO2)
        texto(fig, 0.79, 0.26, r"$\int f\,\sin(nx)\to0$", size=28, color=SUP)
        texto(fig, 0.79, 0.17, r"$\sin(nx)\rightharpoonup0$ (débil)", size=24, color=TEXTO2)


_LEB = {}


def _constantes_lebesgue():
    if not _LEB:
        Ns = np.arange(1, 201)
        tt = np.linspace(1e-6, np.pi, 40001)
        _LEB["v"] = (Ns, [np.trapezoid(np.abs(np.sin((k + 0.5) * tt) / np.sin(tt / 2)), tt) / np.pi
                          for k in Ns])
    return _LEB["v"]


def e_grandes(fig, b, u):
    texto(fig, 0.06, 0.78, "Baire: un métrico completo no es unión numerable de cerrados "
          "sin interior", size=26)
    if b == 1:
        ax = ejes(fig, [0.06, 0.09, 0.42, 0.48])
        t = np.linspace(-np.pi, np.pi, 3000)
        N = 1 + int(14 * suave(u))
        D = np.sin((N + 0.5) * t) / np.sin(t / 2)
        ax.plot(t, D, color=INF, lw=2)
        ax.set_title(rf"núcleo de Dirichlet $D_{{{N}}}$", fontsize=26)
        ax.set_xticks([])
        ax2 = ejes(fig, [0.56, 0.09, 0.40, 0.48])
        Ns, Ls = _constantes_lebesgue()
        m = max(2, int(200 * suave(u)))
        ax2.plot(Ns[:m], Ls[:m], color=SUP, lw=3)
        ax2.set_xlim(0, 200)
        ax2.set_ylim(1, 3.6)
        ax2.set_title(r"$L_N=\frac{1}{2\pi}\int|D_N|\sim\frac{4}{\pi^2}\log N$", fontsize=26)
        texto(fig, 0.06, 0.68, r"Banach–Steinhaus: si $\sup_n\|T_n x\|<\infty$ para cada $x$,"
              r" entonces $\sup_n\|T_n\|<\infty$", size=26)
        return
    if b >= 2 or b == 0:
        if b >= 1:
            texto(fig, 0.06, 0.67, r"Banach–Steinhaus: acotada punto a punto $\Rightarrow$ "
                  "acotada en norma (Fourier diverge en un punto)", size=26)
        if b >= 2:
            texto(fig, 0.06, 0.56, r"Aplicación abierta: $T$ acotado y sobre $\Rightarrow$ abierto; "
                  r"biyectivo $\Rightarrow T^{-1}$ acotado", size=26, alpha=suave(u) if b == 2 else 1)
        if b >= 3:
            texto(fig, 0.06, 0.45, r"Gráfico cerrado: gráfico cerrado entre Banach $\Rightarrow$ acotado",
                  size=26, alpha=suave(u))
            caja(fig, 0.06, 0.10, 0.88, 0.24,
                 [r"$D:C^1\to C$ tiene gráfico cerrado y no es acotada:",
                  r"no hay contradicción porque $(C^1,\|\cdot\|_\infty)$ no es completo"],
                 size=28, color=SUP, fondo="#fff4ec", alpha=suave(u))


def e_compactos(fig, b, u):
    texto(fig, 0.06, 0.78, r"$K$ compacto: manda acotados en relativamente compactos", size=28)
    if b >= 1:
        texto(fig, 0.06, 0.69, r"Arzelà–Ascoli $\Rightarrow$ $(Kf)(x)=\int\,k(x,y)f(y)\,dy$ es compacto"
              r" ($k$ continuo);   $\sigma(V)=\{0\}$", size=26, alpha=suave(u) if b == 1 else 1)
    if b >= 2:
        ax = ejes(fig, [0.06, 0.08, 0.50, 0.46])
        x = np.linspace(0, 1, 400)
        kmax = 1 + int(4 * suave(u)) if b == 2 else 5
        for k in range(1, kmax + 1):
            ax.plot(x, np.sqrt(2) * np.sin((k - 0.5) * np.pi * x), lw=2.5,
                    color=[INF, SUP, AQUA, TINTA, ROJO][k - 1], label=rf"$e_{k}$")
        ax.legend(fontsize=18, ncol=5, loc="lower left")
        ax.set_ylim(-2.2, 1.7)
        ax.set_title(r"$(Kf)(x)=\int_0^1\min(x,y)f(y)\,dy$", fontsize=26)
        texto(fig, 0.60, 0.52, r"$e_k=\sqrt{2}\,\sin\left((k-\frac{1}{2})\pi x\right)$", size=30)
        texto(fig, 0.60, 0.42, r"$\lambda_k=\frac{1}{(k-\frac{1}{2})^2\pi^2}$", size=32)
    if b >= 3:
        caja(fig, 0.60, 0.08, 0.36, 0.26,
             [r"$\lambda_1+\lambda_2+\cdots=\frac{4}{\pi^2}\cdot\frac{\pi^2}{8}=\frac{1}{2}$",
              r"$=\int_0^1\min(x,x)\,dx$"], size=28, alpha=suave(u))


def e_cierre(fig, b, u):
    filas = [("Linealidad (Problema 13)", "funcional lineal"),
             ("Cota (Problema 12, Teorema 7)", "acotado, de norma vol(I)"),
             ("Dirichlet (Problema 9)", "falta completitud: Lebesgue"),
             ("Teorema 8", "operador de Volterra"),
             ("Integral superior", "sublineal: Hahn–Banach"),
             ("Fubini (Problemas 17–20)", "operadores con núcleo")]
    k = len(filas) if b >= 1 else max(1, int(np.ceil(suave(u) * len(filas))))
    texto(fig, 0.08, 0.80, "Riemann", size=30, color=TINTA, weight="bold")
    texto(fig, 0.55, 0.80, "Análisis funcional", size=30, color=TINTA, weight="bold")
    for i, (a, c) in enumerate(filas[:k]):
        y = 0.71 - 0.075 * i
        texto(fig, 0.08, y, a, size=26)
        texto(fig, 0.47, y, r"$\to$", size=26, color=TINTA)
        texto(fig, 0.55, y, c, size=26)
    if b >= 2:
        caja(fig, 0.08, 0.08, 0.84, 0.17,
             ["1) solucionario de los 20 problemas   2) guía + diccionario   3) diez ejercicios",
              "¡Gracias por ver!"], size=26, color=AQUA, fondo="#effaf6", alpha=suave(u))


DIBUJOS = {"portada": e_portada, "darboux": e_darboux, "refinar": e_refinar,
           "criterio": e_criterio, "rn": e_rn, "fronteras": e_fronteras,
           "dirichlet": e_dirichlet, "fubini": e_fubini, "puente": e_puente,
           "completitud": e_completitud, "normas": e_normas, "hilbert": e_hilbert,
           "operadores": e_operadores, "dual": e_dual, "grandes": e_grandes,
           "compactos": e_compactos, "cierre": e_cierre}


def render(id_escena, titulo, k, total, b, u, ruta):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    if id_escena != "portada":
        marco(fig, titulo, k, total)
    DIBUJOS[id_escena](fig, b, u)
    if id_escena == "portada":
        fig.text(0.045, 0.035, "De la integral de Riemann al análisis funcional", fontsize=16,
                 color=TEXTO2, va="center")
    fig.savefig(ruta, dpi=100, facecolor="white")
    plt.close(fig)
