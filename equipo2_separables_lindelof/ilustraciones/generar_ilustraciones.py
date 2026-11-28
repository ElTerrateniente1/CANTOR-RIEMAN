#!/usr/bin/env python3
"""Genera las ilustraciones sobre espacios separables y de Lindelöf.

Salida: png/<nombre>.png (200 dpi) y pdf/<nombre>.pdf (vectorial).
Uso:    python3 generar_ilustraciones.py
"""
from math import gcd
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

AQUI = Path(__file__).resolve().parent
PNG = AQUI / "png"
PDF = AQUI / "pdf"
PNG.mkdir(exist_ok=True)
PDF.mkdir(exist_ok=True)

# Paleta común a toda la revista del equipo
NAVY = "#1d3557"
TEAL = "#2a9d8f"
ORANGE = "#e76f51"
GOLD = "#e9c46a"
SKY = "#a8dadc"
RED = "#c1121f"
GRAY = "#6c757d"
LIGHT = "#f1faee"
PURPLE = "#6a4c93"

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "STIXGeneral",
    "font.size": 13,
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})

SIMB = {"family": "DejaVu Sans"}  # para ✓ y ✗

FIGURAS = []


def figura(func):
    FIGURAS.append(func)
    return func


def guardar(fig, nombre):
    fig.savefig(PNG / f"{nombre}.png", dpi=200, bbox_inches="tight")
    fig.savefig(PDF / f"{nombre}.pdf", bbox_inches="tight")
    plt.close(fig)
    print("  ✓", nombre)


def limpio(ax):
    ax.set_axis_off()


def caja(ax, x, y, texto, ancho=2.2, alto=0.9, color=NAVY, fondo="white", fs=13, lw=2, **kw):
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0.08,rounding_size=0.18",
                                fc=fondo, ec=color, lw=lw, zorder=3))
    ax.text(x, y, texto, ha="center", va="center", fontsize=fs, color=color, zorder=4, **kw)


def flecha(ax, p, q, color=NAVY, lw=2, estilo="-|>", ls="-", rad=0.0, shrink=4, zorder=2):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle=estilo, color=color, lw=lw, ls=ls,
                                shrinkA=shrink, shrinkB=shrink,
                                connectionstyle=f"arc3,rad={rad}", mutation_scale=18),
                zorder=zorder)


def intervalo(ax, a, b, y, color, lw=7, abierto_izq=True, abierto_der=True, alpha=1.0, ms=8):
    ax.plot([a, b], [y, y], color=color, lw=lw, alpha=alpha, solid_capstyle="butt", zorder=2)
    for x, abierto in ((a, abierto_izq), (b, abierto_der)):
        ax.plot([x], [y], "o", ms=ms, mec=color, mfc="white" if abierto else color,
                mew=2, alpha=alpha, zorder=3)


def recta(ax, x0, x1, y=0, color=NAVY, lw=1.6):
    flecha(ax, (x0, y), (x1, y), color=color, lw=lw, estilo="<|-|>", shrink=0)


# ---------------------------------------------------------------- 00
@figura
def f00_enumeracion_Q():
    fig, ax = plt.subplots(figsize=(8.6, 7.2))
    N = 6
    camino = []
    for s in range(2, N + 2):
        diag = [(p, s - p) for p in range(1, s) if 1 <= p <= N and 1 <= s - p <= N]
        if s % 2 == 1:
            diag = diag[::-1]
        camino += diag
    orden = {}
    k = 0
    for p, q in camino:
        if gcd(p, q) == 1:
            k += 1
            orden[(p, q)] = k
    for p in range(1, N + 1):
        for q in range(1, N + 1):
            en_camino = (p, q) in camino
            reducida = gcd(p, q) == 1
            color = NAVY if (en_camino and reducida) else ("#adb5bd" if en_camino else "#ced4da")
            ax.text(p, -q, rf"$\frac{{{p}}}{{{q}}}$", ha="center", va="center", fontsize=22, color=color)
            if en_camino and not reducida:
                ax.plot([p - 0.22, p + 0.22], [-q - 0.22, -q + 0.22], color=ORANGE, lw=1.5, alpha=0.7)
            if (p, q) in orden:
                ax.text(p + 0.3, -q - 0.3, str(orden[(p, q)]), fontsize=11, color=TEAL,
                        ha="center", va="center", fontweight="bold")
    for (p1, q1), (p2, q2) in zip(camino, camino[1:]):
        flecha(ax, (p1, -q1), (p2, -q2), color=ORANGE, lw=1.6, shrink=19)
    for q in range(1, N + 1):
        ax.text(N + 0.75, -q, r"$\cdots$", fontsize=18, color=GRAY, va="center")
    for p in range(1, N + 1):
        ax.text(p, -N - 0.75, r"$\vdots$", fontsize=18, color=GRAY, ha="center")
    ax.set_xlim(0.4, N + 1.2)
    ax.set_ylim(-N - 1.1, -0.3)
    ax.set_title(r"$\mathbb{Q}^{+}$ es numerable: el recorrido diagonal de Cantor")
    ax.text(0.4, -N - 1.45,
            "Número verde: lugar en la lista. Fracciones tachadas: no reducidas (ese racional ya fue contado).\n"
            r"Así se construye una biyección $\mathbb{N}\to\mathbb{Q}^{+}$; con 0 y los negativos se obtiene que $\mathbb{Q}$ es numerable.",
            fontsize=11.5, color=GRAY, va="top")
    limpio(ax)
    guardar(fig, "f00_enumeracion_Q")


# ---------------------------------------------------------------- 01
@figura
def f01_densidad_Q():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.8), gridspec_kw=dict(height_ratios=[1.1, 1]))
    pts = [(p / q, 1 / q) for q in range(1, 90) for p in range(0, q + 1) if gcd(p, q) == 1]
    x, y = zip(*pts)
    a1.vlines(x, 0, y, color=NAVY, lw=0.5, alpha=0.65)
    a1.plot(x, y, "o", ms=1.8, color=NAVY)
    a, b = 0.40, 0.46
    a1.axvspan(a, b, color=GOLD, alpha=0.35)
    a1.text((a + b) / 2, 1.04, r"$(a,b)$", ha="center", fontsize=14, color=ORANGE)
    a1.set_xlim(-0.02, 1.02)
    a1.set_ylim(0, 1.12)
    a1.set_yticks([])
    a1.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
    for s in ("left", "right", "top"):
        a1.spines[s].set_visible(False)
    a1.set_title(r"Los racionales $p/q$ de $[0,1]$ (altura $1/q$, función de Thomae)")
    pts2 = [(p / q, 1 / q) for q in range(1, 260) for p in range(int(a * q), int(b * q) + 2)
            if gcd(p, q) == 1 and a < p / q < b]
    x2, y2 = zip(*pts2)
    a2.vlines(x2, 0, y2, color=TEAL, lw=0.5, alpha=0.7)
    a2.plot(x2, y2, "o", ms=2, color=TEAL)
    for p, q in ((3, 7), (5, 12), (4, 9), (7, 16), (9, 20)):
        a2.annotate(rf"$\frac{{{p}}}{{{q}}}$", (p / q, 1 / q), xytext=(0, 8), textcoords="offset points",
                    ha="center", fontsize=15, color=NAVY)
    a2.set_xlim(a, b)
    a2.set_yticks([])
    a2.set_ylim(0, 0.17)
    for s in ("left", "right", "top"):
        a2.spines[s].set_visible(False)
    a2.set_title(r"Ampliación de $(0.40,\,0.46)$: siguen apareciendo infinitos racionales")
    fig.text(0.5, -0.02,
             r"Todo intervalo abierto no vacío contiene racionales $\Rightarrow$ $\overline{\mathbb{Q}}=\mathbb{R}$. "
             r"Como $\mathbb{Q}$ es numerable, $\mathbb{R}$ es separable.",
             ha="center", fontsize=14, color=NAVY)
    fig.tight_layout()
    guardar(fig, "f01_densidad_Q")


# ---------------------------------------------------------------- 02
@figura
def f02_lindelof_R():
    fig, axs = plt.subplots(3, 1, figsize=(11, 8.4), gridspec_kw=dict(height_ratios=[1.25, 0.9, 1.15]))
    cols = [NAVY, TEAL, ORANGE, PURPLE, "#457b9d"]
    rng = np.random.default_rng(7)
    ax = axs[0]
    for i in range(46):
        c = rng.uniform(0, 10)
        r = 0.25 + 0.85 * rng.random()
        intervalo(ax, c - r, c + r, 0.6 + (i % 8) * 0.42, cols[i % 5], lw=4, alpha=0.55, ms=5)
    recta(ax, -0.6, 10.6)
    ax.set_xlim(-0.7, 10.7)
    ax.set_ylim(-0.4, 4.3)
    ax.set_title(r"(a) Una cubierta abierta $\mathcal{U}$ de $\mathbb{R}$: puede tener una cantidad no numerable de abiertos")
    limpio(ax)

    ax = axs[1]
    recta(ax, -0.6, 10.6)
    intervalo(ax, 1.5, 8.5, 1.9, TEAL, lw=8)
    ax.text(8.75, 1.9, r"$U\in\mathcal{U}$", va="center", fontsize=15, color=TEAL)
    intervalo(ax, 3.5, 5.0, 1.0, ORANGE, lw=8)
    ax.text(5.25, 1.0, r"$B=(\frac{7}{2},\,5)\in\mathscr{B}$  (extremos racionales)", va="center", fontsize=14, color=ORANGE)
    ax.plot([4.3], [0], "o", ms=10, color=NAVY, zorder=5)
    ax.text(4.3, -0.45, r"$x$", ha="center", fontsize=16, color=NAVY)
    ax.vlines(4.3, 0, 1.9, color=NAVY, ls=":", lw=1.2)
    ax.set_xlim(-0.7, 10.7)
    ax.set_ylim(-0.7, 2.5)
    ax.set_title(r"(b) Si $x\in U$, existe un intervalo racional $B$ con $x\in B\subseteq U$")
    limpio(ax)

    ax = axs[2]
    recta(ax, -0.6, 10.6)
    Us = [(-0.3, 1.6), (1.2, 3.1), (2.7, 4.6), (4.1, 6.0), (5.6, 7.4), (7.0, 8.9), (8.4, 10.3)]
    Bs = [(0, 1.5), (1.5, 3), (3, 4.5), (4.5, 6), (6, 7), (7, 8.5), (8.5, 10)]
    for k, ((u0, u1), (b0, b1)) in enumerate(zip(Us, Bs), start=1):
        h = 2.1 if k % 2 else 2.75
        intervalo(ax, u0, u1, h, TEAL, lw=6, alpha=0.85)
        ax.text((u0 + u1) / 2, h + 0.32, rf"$U_{{B_{k}}}$", ha="center", fontsize=13, color=TEAL)
        intervalo(ax, b0, b1, 0.85, ORANGE, lw=4, ms=6)
        ax.text((b0 + b1) / 2, 0.35, rf"$B_{k}$", ha="center", fontsize=12, color=ORANGE)
    ax.text(10.45, 2.4, r"$\cdots$", fontsize=18, color=GRAY)
    ax.set_xlim(-0.7, 10.9)
    ax.set_ylim(-0.4, 3.4)
    ax.set_title(r"(c) Por cada $B\in\mathscr{B}$ que cabe en algún miembro de $\mathcal{U}$ se elige uno, $U_B$: subcubierta numerable")
    limpio(ax)
    fig.text(0.5, 0.0,
             r"$\mathscr{B}=\{(p,q):p<q,\ p,q\in\mathbb{Q}\}$ es numerable $\Rightarrow$ $\{U_B\}$ es numerable y cubre $\mathbb{R}$. "
             r"Este es el lema de Lindelöf (1903).",
             ha="center", fontsize=14, color=NAVY)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    guardar(fig, "f02_lindelof_R")


# ---------------------------------------------------------------- 03
@figura
def f03_base_numerable_R2():
    fig, ax = plt.subplots(figsize=(7.6, 7.2))
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1.6 * (1 + 0.22 * np.sin(3 * t) + 0.12 * np.cos(5 * t))
    ax.fill(r * np.cos(t), r * np.sin(t), color=SKY, alpha=0.55, zorder=1)
    ax.plot(r * np.cos(t), r * np.sin(t), color=TEAL, lw=2, ls="--", zorder=2)
    g = np.arange(-2.5, 2.51, 0.25)
    X, Y = np.meshgrid(g, g)
    ax.plot(X, Y, ".", ms=2.2, color=GRAY, alpha=0.6, zorder=1)
    q = (0.5, 0.25)
    x = (0.62, 0.33)
    ax.add_patch(Circle(q, 0.3, fc=GOLD, ec=ORANGE, lw=2, alpha=0.75, zorder=3))
    ax.plot(*q, "s", ms=6, color=ORANGE, zorder=4)
    ax.plot(*x, "o", ms=8, color=NAVY, zorder=5)
    ax.text(x[0] + 0.05, x[1] + 0.06, r"$x$", fontsize=17, color=NAVY, zorder=6)
    ax.text(q[0] - 0.05, q[1] - 0.14, r"$q$", fontsize=15, color=ORANGE, ha="right", zorder=6)
    ax.annotate(r"$B(q,r)$, $q\in\mathbb{Q}^2$, $r\in\mathbb{Q}^{+}$", xy=(0.72, 0.05), xytext=(0.9, -1.6),
                fontsize=15, color=ORANGE, arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.5),
                bbox=dict(fc="white", ec="none", alpha=0.85))
    ax.text(-1.25, 0.55, r"$U$ abierto", fontsize=18, color=TEAL)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.6, 2.6)
    ax.set_aspect("equal")
    ax.set_title(r"$\mathbb{R}^2$ tiene una base numerable")
    ax.text(-2.6, -2.95,
            r"$\mathscr{B}=\{B(q,r): q\in\mathbb{Q}^2,\ r\in\mathbb{Q}^{+}\}$ es numerable y, si $x\in U$ abierto," "\n"
            r"hay $B\in\mathscr{B}$ con $x\in B\subseteq U$. Puntos grises: una muestra de $\mathbb{Q}^2$.",
            fontsize=13, color=NAVY, va="top")
    limpio(ax)
    guardar(fig, "f03_base_numerable_R2")


# ---------------------------------------------------------------- 04
@figura
def f04_diagrama_implicaciones():
    fig, ax = plt.subplots(figsize=(12, 8.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.1, 8.5)
    P = {"2AN": (5.8, 7.7), "1AN": (1.2, 5.2), "SEP": (3.7, 5.2), "LIN": (7.9, 5.2),
         "COMP": (10.75, 7.7), "SIGMA": (10.75, 5.2), "CCC": (3.7, 3.0), "PARA": (8.7, 3.0)}
    caja(ax, *P["2AN"], "Segundo axioma (2AN)\nbase numerable", ancho=3.2, alto=1.05, fondo=LIGHT)
    caja(ax, *P["1AN"], "Primer axioma\n(1AN)", ancho=1.8, alto=1.0, color=GRAY)
    caja(ax, *P["SEP"], "Separable\n" r"$d(X)=\aleph_0$", ancho=2.2, alto=1.05, color=TEAL)
    caja(ax, *P["LIN"], "Lindelöf\n" r"$L(X)=\aleph_0$", ancho=2.2, alto=1.05, color=ORANGE)
    caja(ax, *P["COMP"], "Compacto", ancho=1.9, alto=0.8, color=PURPLE)
    caja(ax, *P["SIGMA"], r"$\sigma$-compacto", ancho=1.9, alto=0.8, color=PURPLE)
    caja(ax, *P["CCC"], "ccc\n(condición de cadena\nnumerable)", ancho=2.6, alto=1.15, color=GRAY, fs=12)
    caja(ax, *P["PARA"], "Si además es regular:\nparacompacto ⇒ normal", ancho=3.3, alto=1.0, color=NAVY, fs=12)
    flecha(ax, (4.35, 7.2), (1.55, 5.75))
    flecha(ax, (5.2, 7.15), (3.95, 5.78))
    flecha(ax, (6.4, 7.15), (7.65, 5.78))
    flecha(ax, (10.75, 7.28), (10.75, 5.62), color=PURPLE)
    flecha(ax, (9.78, 5.2), (9.02, 5.2), color=PURPLE, shrink=2)
    flecha(ax, (3.7, 4.66), (3.7, 3.6), color=GRAY)
    flecha(ax, (8.1, 4.66), (8.5, 3.52), color=NAVY)
    flecha(ax, (4.85, 5.45), (6.75, 5.45), color=RED, ls="--", rad=-0.5, lw=1.6)
    ax.text(5.8, 5.93, "✗", fontdict=SIMB, fontsize=17, color=RED, ha="center", va="center")
    ax.text(5.8, 6.22, "plano de Sorgenfrey", fontsize=11.5, color=RED, ha="center")
    flecha(ax, (6.75, 4.95), (4.85, 4.95), color=RED, ls="--", rad=-0.5, lw=1.6)
    ax.text(5.8, 4.47, "✗", fontdict=SIMB, fontsize=17, color=RED, ha="center", va="center")
    ax.text(5.8, 4.0, r"$[0,\omega_1]$, co-numerable", fontsize=11.5, color=RED, ha="center")
    ax.text(6.0, 1.85, "Las flechas hacia arriba fallan: la recta de Sorgenfrey es separable, Lindelöf y 1AN, pero no 2AN.",
            fontsize=12.5, color=RED, ha="center")
    caja(ax, 6.0, 0.75, "Si X es metrizable:   2AN  ⟺  separable  ⟺  Lindelöf  ⟺  ccc",
         ancho=10.4, alto=0.95, color=NAVY, fondo="#fff8e6", fs=15, lw=2.4)
    ax.set_title("Mapa de implicaciones (flecha llena: siempre; roja punteada: falla en general)")
    limpio(ax)
    guardar(fig, "f04_diagrama_implicaciones")


# ---------------------------------------------------------------- 05
@figura
def f05_venn_ejemplos():
    fig, ax = plt.subplots(figsize=(12.4, 7.6))
    ax.add_patch(Rectangle((0, 0), 12, 7, fc="#fbfbfb", ec=GRAY, lw=1.5))
    ax.text(0.2, 6.75, "Espacios topológicos", fontsize=13, color=GRAY, va="top")
    ax.add_patch(Ellipse((4.3, 3.45), 6.6, 5.2, fc=TEAL, alpha=0.13, ec=TEAL, lw=2.4))
    ax.add_patch(Ellipse((7.7, 3.45), 6.6, 5.2, fc=ORANGE, alpha=0.13, ec=ORANGE, lw=2.4))
    ax.add_patch(Ellipse((6.0, 2.9), 2.3, 2.5, fc=GOLD, alpha=0.4, ec=NAVY, lw=2))
    ax.text(2.1, 5.7, "SEPARABLE", fontsize=16, color=TEAL, fontweight="bold")
    ax.text(8.25, 5.7, "LINDELÖF", fontsize=16, color=ORANGE, fontweight="bold")
    ax.text(6.0, 3.85, "2AN", fontsize=14, color=NAVY, fontweight="bold", ha="center")
    ax.text(6.0, 2.75, "ℝⁿ,  ℚ\nconjunto de Cantor\n" r"cubo $[0,1]^{\mathbb{N}}$", fontsize=11.5,
            color=NAVY, ha="center", va="center", linespacing=1.4)
    ax.text(6.0, 5.05, "recta de Sorgenfrey\nℝ cofinita,  βℕ", fontsize=11.5, color=NAVY,
            ha="center", va="center", linespacing=1.35)
    ax.text(2.75, 3.1, "plano de Sorgenfrey\nplano de Niemytzki\npunto particular\n(X no numerable)",
            fontsize=12, color="#1b4d47", ha="center", va="center", linespacing=1.45)
    ax.text(9.25, 3.1, r"$[0,\omega_1]$" "\nco-numerable en ℝ\n" r"$A(D)$, $D$ no numerable" "\n"
            r"$[0,1]^{2^{\mathfrak{c}}}$", fontsize=12, color="#7a2e1b", ha="center", va="center",
            linespacing=1.45)
    ax.text(11.8, 0.25, "Ninguna de las dos:\ndiscreto no numerable,  " r"$[0,\omega_1)$" ",\n"
            r"$\ell^\infty$" ",  recta larga", fontsize=11.5, color=GRAY, ha="right", va="bottom",
            linespacing=1.35)
    ax.set_xlim(-0.1, 12.1)
    ax.set_ylim(-0.1, 7.1)
    ax.set_aspect("equal")
    ax.set_title("¿Dónde vive cada ejemplo?")
    limpio(ax)
    guardar(fig, "f05_venn_ejemplos")


# ---------------------------------------------------------------- 06
@figura
def f06_recta_sorgenfrey():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.4))
    recta(a1, -0.4, 10.4)
    for (a, b, h, c) in ((0.5, 2.0, 0.9, TEAL), (1.5, 3.4, 1.6, NAVY), (4.0, 5.0, 0.9, ORANGE),
                         (5.6, 7.8, 1.3, PURPLE), (8.2, 9.6, 0.9, TEAL)):
        intervalo(a1, a, b, h, c, abierto_izq=False, abierto_der=True)
        a1.text((a + b) / 2, h + 0.3, rf"$[{a:g},\,{b:g})$", ha="center", fontsize=13, color=c)
    a1.set_xlim(-0.5, 10.5)
    a1.set_ylim(-0.4, 2.3)
    a1.set_title(r"Recta de Sorgenfrey $\mathbb{R}_\ell$: base $\{[a,b): a<b\}$ (punto lleno: incluido; vacío: excluido)")
    limpio(a1)
    recta(a2, -0.4, 10.4)
    for x, ancho, h, c, nom in ((2.5, 2.2, 0.9, TEAL, "x"), (3.4, 1.6, 1.6, ORANGE, "y")):
        intervalo(a2, x, x + ancho, h, c, abierto_izq=False)
        a2.text(x + ancho / 2, h + 0.3, rf"$B_{nom}$,  $\min B_{nom}={nom}$", ha="center", fontsize=14, color=c)
        a2.plot([x], [0], "o", ms=8, color=c)
        a2.text(x, -0.42, rf"${nom}$", ha="center", fontsize=15, color=c)
        a2.vlines(x, 0, h, color=c, ls=":", lw=1.2)
    a2.text(6.6, 1.0,
            r"Si $\mathscr{B}$ es una base, para cada $x$ existe" "\n"
            r"$B_x\in\mathscr{B}$ con $x\in B_x\subseteq[x,x+1)$." "\n"
            r"Entonces $x=\min B_x$: $x\mapsto B_x$ es inyectiva" "\n"
            r"y $|\mathscr{B}|\geq|\mathbb{R}|=\mathfrak{c}$.  No es 2AN.",
            fontsize=13.5, color=NAVY, va="center")
    a2.set_xlim(-0.5, 10.5)
    a2.set_ylim(-0.7, 2.3)
    a2.set_title(r"$\mathbb{R}_\ell$ es separable ($\mathbb{Q}$ es denso) y Lindelöf, pero no tiene base numerable")
    limpio(a2)
    fig.tight_layout()
    guardar(fig, "f06_recta_sorgenfrey")


# ---------------------------------------------------------------- 07
@figura
def f07_plano_sorgenfrey():
    fig, ax = plt.subplots(figsize=(12.5, 7.4))
    ax.plot([-0.9, 4.3], [0, 0], color=GRAY, lw=1)
    ax.plot([0, 0], [-4.1, 1.3], color=GRAY, lw=1)
    ax.plot([-0.6, 3.9], [0.6, -3.9], color=ORANGE, lw=3, zorder=3)
    ax.text(3.95, -3.75, r"$L=\{(x,-x):x\in\mathbb{R}\}$", fontsize=16, color=ORANGE, ha="left")
    s_ = 0.62
    for x in (0.0, 0.75, 1.5, 2.25, 3.0):
        y = -x
        ax.add_patch(Rectangle((x, y), s_, s_, fc=TEAL, alpha=0.25, ec="none", zorder=2))
        ax.plot([x, x + s_], [y, y], color=TEAL, lw=2.4, zorder=4)
        ax.plot([x, x], [y, y + s_], color=TEAL, lw=2.4, zorder=4)
        ax.plot([x + s_, x + s_], [y, y + s_], color=TEAL, lw=1.6, ls="--", zorder=4)
        ax.plot([x, x + s_], [y + s_, y + s_], color=TEAL, lw=1.6, ls="--", zorder=4)
        ax.plot([x], [y], "o", ms=8, color=NAVY, zorder=5)
    ax.annotate(r"$[x,x+\varepsilon)\times[-x,-x+\varepsilon)$ corta a $L$ sólo en $(x,-x)$",
                xy=(1.8, -1.2), xytext=(1.2, 0.85), fontsize=14, color=TEAL,
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5))
    ax.text(4.7, -0.3,
            "• ℚ × ℚ es denso ⇒ separable.\n"
            "• L es cerrado y discreto, con |L| = 𝔠.\n"
            "• La cubierta  {ℝ² ∖ L} ∪ {[x, x+1) × [−x, −x+1)}\n"
            "   no tiene subcubierta numerable ⇒ no Lindelöf.\n"
            "• Es el producto de dos espacios de Lindelöf:\n"
            "   la propiedad no se conserva en productos.\n"
            "• Por el lema de Jones, tampoco es normal.",
            fontsize=13.5, color=NAVY, va="top", linespacing=1.55)
    ax.set_xlim(-1.0, 10.2)
    ax.set_ylim(-4.2, 1.4)
    ax.set_aspect("equal")
    ax.set_title(r"Plano de Sorgenfrey $\mathbb{R}_\ell\times\mathbb{R}_\ell$")
    limpio(ax)
    guardar(fig, "f07_plano_sorgenfrey")


# ---------------------------------------------------------------- 08
@figura
def f08_punto_particular():
    fig, ax = plt.subplots(figsize=(11.5, 7.2))
    n = 22
    R = 3.0
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False) + 0.1
    for k, t in enumerate(ang):
        x, y = R * np.cos(t), R * np.sin(t)
        ax.add_patch(Ellipse((x / 2, y / 2), R + 0.75, 0.62, angle=np.degrees(t),
                             fc=[TEAL, SKY][k % 2], alpha=0.28, ec=TEAL, lw=0.8))
        ax.plot(x, y, "o", ms=7, color=NAVY, zorder=4)
    fino = np.linspace(0, 2 * np.pi, 220)
    ax.plot(3.45 * np.cos(fino), 3.45 * np.sin(fino), ".", ms=1.8, color=GRAY, alpha=0.6)
    ax.plot(0, 0, "o", ms=16, color=GOLD, mec=ORANGE, mew=2, zorder=5)
    ax.text(0.25, -0.5, r"$p$", fontsize=20, color=ORANGE, zorder=6)
    ax.text(R * np.cos(ang[2]) + 0.2, R * np.sin(ang[2]) + 0.15, r"$x$", fontsize=16, color=NAVY)
    ax.text(R * np.cos(ang[2]) / 2 - 0.5, R * np.sin(ang[2]) / 2 + 0.55, r"$\{p,x\}$", fontsize=14, color=TEAL)
    ax.text(4.2, 2.6,
            r"$X$ no numerable, $p\in X$ fijo." "\n" r"Abiertos: $\varnothing$ y los $A\subseteq X$ con $p\in A$." "\n\n"
            r"• $\{p\}$ es denso $\Rightarrow$ $X$ es separable." "\n"
            r"• $\mathcal{U}=\{\{p,x\}:x\in X\}$ cubre $X$;" "\n"
            r"   cada $x\neq p$ está en un único miembro" "\n"
            r"   $\Rightarrow$ no hay subcubierta numerable:" "\n"
            r"   $X$ no es Lindelöf." "\n"
            r"• $X\setminus\{p\}$ es discreto no numerable:" "\n"
            r"   la separabilidad no se hereda.",
            fontsize=14, color=NAVY, va="top", linespacing=1.45)
    ax.set_xlim(-3.8, 11.2)
    ax.set_ylim(-3.8, 3.8)
    ax.set_aspect("equal")
    ax.set_title("Topología del punto particular: separable pero no Lindelöf")
    limpio(ax)
    guardar(fig, "f08_punto_particular")


# ---------------------------------------------------------------- 09
@figura
def f09_conumerable():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.6, 5.6))
    rng = np.random.default_rng(2)
    for ax in (a1, a2):
        ax.add_patch(FancyBboxPatch((0, 0), 10, 6, boxstyle="round,pad=0.1,rounding_size=0.5",
                                    fc="#fbfbfb", ec=GRAY, lw=1.5))
        ax.text(0.3, 5.55, r"$\mathbb{R}$ (topología co-numerable)", fontsize=13, color=GRAY)
        ax.set_xlim(-0.3, 10.3)
        ax.set_ylim(-1.9, 6.3)
        ax.set_aspect("equal")
        limpio(ax)
    a1.add_patch(FancyBboxPatch((0.25, 0.25), 9.5, 5.0, boxstyle="round,pad=0.05,rounding_size=0.4",
                                fc=TEAL, alpha=0.18, ec=TEAL, lw=2))
    a1.text(7.8, 4.65, r"$U_0\in\mathcal{U}$", fontsize=16, color=TEAL)
    huecos = [(1.5, 1.5), (3.2, 3.6), (4.6, 1.2), (6.3, 3.0), (8.1, 1.7)]
    for k, (x, y) in enumerate(huecos, start=1):
        a1.add_patch(Circle((x, y), 0.55, fc=ORANGE, alpha=0.25, ec=ORANGE, lw=1.5))
        a1.plot(x, y, "o", ms=9, mfc="white", mec=RED, mew=2)
        a1.text(x + 0.12, y - 0.95, rf"$x_{k}\in U_{k}$", fontsize=12, color=RED, ha="center")
    a1.text(9.1, 3.6, r"$\cdots$", fontsize=18, color=RED)
    a1.text(5, -0.6, r"$X\setminus U_0$ es numerable: $\{x_1,x_2,\dots\}$." "\n"
            r"$\{U_0,U_1,U_2,\dots\}$ es una subcubierta numerable.", ha="center", va="top",
            fontsize=13, color=NAVY)
    a1.set_title("Es Lindelöf")
    A = rng.uniform([0.6, 0.6], [9.4, 5.0], size=(26, 2))
    a2.plot(A[:, 0], A[:, 1], "o", ms=6, color=NAVY)
    a2.text(5, -0.6, r"Todo $A$ numerable es cerrado: $\overline{A}=A\neq\mathbb{R}$." "\n"
            r"Ningún numerable es denso. Tampoco es Hausdorff.", ha="center", va="top",
            fontsize=13, color=NAVY)
    a2.text(7.6, 5.0, r"$A=\overline{A}$", fontsize=16, color=NAVY)
    a2.set_title("No es separable")
    fig.suptitle("Topología co-numerable en ℝ: abiertos = ∅ y complementos de conjuntos numerables",
                 fontsize=15, color=NAVY, fontweight="bold")
    fig.tight_layout()
    guardar(fig, "f09_conumerable")


# ---------------------------------------------------------------- 10
@figura
def f10_ordinal_omega1():
    fig, ax = plt.subplots(figsize=(12, 5.4))
    pos = {"0": 0, "1": 0.45, "2": 0.8, "3": 1.07, r"\omega": 2.0, r"\omega+1": 2.45, r"\omega\cdot2": 3.3,
           r"\omega^2": 4.6, r"\omega^\omega": 5.9, r"\varepsilon_0": 7.0}
    ax.plot([0, 9.4], [0, 0], color=NAVY, lw=2)
    for lab, x in pos.items():
        ax.plot([x, x], [-0.08, 0.08], color=NAVY, lw=1.5)
        ax.text(x, -0.35, f"${lab}$", ha="center", fontsize=14, color=NAVY)
    for x in (1.3, 1.5, 1.65, 1.77, 1.86):
        ax.plot([x, x], [-0.04, 0.04], color=NAVY, lw=1)
    for x0, x1 in ((2.6, 3.2), (3.5, 4.5), (4.8, 5.8), (6.1, 6.9), (7.2, 9.2)):
        ax.text((x0 + x1) / 2, -0.35, r"$\cdots$", ha="center", fontsize=14, color=GRAY)
    ax.plot([9.6], [0], "o", ms=11, mfc="white", mec=ORANGE, mew=2.5)
    ax.text(9.6, -0.38, r"$\omega_1$", ha="center", fontsize=16, color=ORANGE)
    ax.text(9.6, 0.25, "no pertenece", ha="center", fontsize=11, color=ORANGE)
    for k, (lab, x) in enumerate(((r"\omega", 2.0), (r"\omega\cdot2", 3.3), (r"\omega^2", 4.6),
                                  (r"\omega^\omega", 5.9), (r"\varepsilon_0", 7.0)), start=1):
        y = 0.35 + 0.42 * k
        intervalo(ax, 0, x, y, [TEAL, NAVY, PURPLE, ORANGE, TEAL][k - 1], lw=5,
                  abierto_izq=False, abierto_der=True, ms=7)
        ax.text(x + 0.12, y, rf"$[0,{lab})$", va="center", fontsize=13, color=GRAY)
    ax.text(0.0, 3.4,
            r"$\mathcal{U}=\{[0,\alpha):\alpha<\omega_1\}$ cubre $[0,\omega_1)$. Si tomamos sólo numerables $[0,\alpha_n)$," "\n"
            r"$\beta=\sup_n\alpha_n<\omega_1$ (unión numerable de numerables es numerable) y $\beta\notin\bigcup_n[0,\alpha_n)$.",
            fontsize=13.5, color=NAVY, va="top")
    ax.set_xlim(-0.3, 10.1)
    ax.set_ylim(-0.75, 3.55)
    ax.set_title(r"El espacio ordinal $[0,\omega_1)$ no es Lindelöf (aunque es numerablemente compacto)")
    limpio(ax)
    guardar(fig, "f10_ordinal_omega1")


# ---------------------------------------------------------------- 11
@figura
def f11_plano_niemytzki():
    fig, ax = plt.subplots(figsize=(11, 5.8))
    ax.add_patch(Rectangle((-0.2, 0), 6.6, 2.6, fc=SKY, alpha=0.18, ec="none"))
    g = np.arange(0.1, 6.3, 0.2)
    h = np.arange(0.15, 2.5, 0.2)
    X, Y = np.meshgrid(g, h)
    ax.plot(X, Y, ".", ms=1.6, color=GRAY, alpha=0.55)
    ax.plot([-0.2, 6.4], [0, 0], color=ORANGE, lw=3.2)
    for x, r in ((0.8, 0.6), (2.1, 0.45), (3.3, 0.72), (4.6, 0.35), (5.6, 0.5)):
        ax.add_patch(Circle((x, r), r, fc=TEAL, alpha=0.3, ec=TEAL, lw=1.8))
        ax.plot([x], [0], "o", ms=8, color=NAVY, zorder=5)
    for (x, y, r) in ((1.5, 1.9, 0.25), (4.0, 1.75, 0.3), (5.4, 2.05, 0.2)):
        ax.add_patch(Circle((x, y), r, fc=PURPLE, alpha=0.25, ec=PURPLE, lw=1.5))
    ax.text(0.1, 2.78, r"Entornos básicos: discos abiertos en $y>0$ y, en cada punto del eje,"
            "\n" r"un disco tangente al eje unido con el punto de tangencia.", fontsize=12.5, color=NAVY, va="bottom")
    ax.text(3.2, -0.42, r"eje $x$: cerrado, discreto, con $\mathfrak{c}$ puntos", fontsize=14, color=ORANGE, ha="center")
    ax.text(6.6, 1.2,
            r"• $\mathbb{Q}\times\mathbb{Q}^{+}$ es denso" "\n" r"   $\Rightarrow$ separable." "\n"
            r"• Eje $x$ cerrado discreto" "\n" r"   no numerable $\Rightarrow$" "\n" r"   no Lindelöf." "\n"
            r"• Tychonoff, pero no" "\n" r"   normal (lema de Jones).",
            fontsize=13, color=NAVY, va="center", linespacing=1.4)
    ax.set_xlim(-0.3, 8.6)
    ax.set_ylim(-0.6, 3.5)
    ax.set_aspect("equal")
    ax.set_title("Plano de Niemytzki (de los discos tangentes)")
    limpio(ax)
    guardar(fig, "f11_plano_niemytzki")


# ---------------------------------------------------------------- 12
@figura
def f12_metrico_lindelof_separable():
    fig, axs = plt.subplots(1, 2, figsize=(12.4, 6.0))
    t = np.linspace(0, 2 * np.pi, 300)
    bx = 3.2 * np.cos(t) + 0.4 * np.cos(3 * t)
    by = 2.1 * np.sin(t) + 0.25 * np.sin(2 * t)
    for ax, r, col, n in ((axs[0], 1.0, TEAL, 1), (axs[1], 0.5, ORANGE, 2)):
        ax.fill(bx, by, color="#eef3f7", zorder=0)
        ax.plot(bx, by, color=NAVY, lw=2)
        paso = r * 1.3
        centros = []
        for i, y in enumerate(np.arange(-2.3, 2.4, paso * 0.87)):
            for x in np.arange(-3.6 + (i % 2) * paso / 2, 3.7, paso):
                if (x / 3.3) ** 2 + (y / 2.2) ** 2 < 1.12:
                    centros.append((x, y))
        for c in centros:
            ax.add_patch(Circle(c, r, fc=col, alpha=0.12, ec=col, lw=0.9))
            ax.plot(*c, "o", ms=3.5, color=col)
        ax.set_xlim(-4.3, 4.3)
        ax.set_ylim(-3.2, 3.0)
        ax.set_aspect("equal")
        ax.set_title(rf"$n={n}$: bolas de radio ${"1" if n == 1 else "1/" + str(n)}$; centros $D_{n}$ (numerable)")
        limpio(ax)
    fig.text(0.5, 0.02,
             r"$X$ métrico y Lindelöf: cada cubierta $\{B(x,1/n):x\in X\}$ tiene subcubierta numerable con centros $D_n$." "\n"
             r"$D=\bigcup_n D_n$ es numerable y denso: dada $B(y,\varepsilon)$, con $1/n<\varepsilon$ algún $d\in D_n$ cumple $y\in B(d,1/n)$, luego $d\in B(y,\varepsilon)$.",
             ha="center", fontsize=13, color=NAVY)
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    guardar(fig, "f12_metrico_lindelof_separable")


# ---------------------------------------------------------------- 13
@figura
def f13_ell_infinito():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
    conjuntos = [("pares", lambda k: k % 2 == 0), ("primos", lambda k: k in (2, 3, 5, 7, 11, 13)),
                 (r"$\{1,2,3\}$", lambda k: k <= 3), ("múltiplos de 3", lambda k: k % 3 == 0)]
    for i, (nom, f) in enumerate(conjuntos):
        y = 3 - i
        a1.text(-0.4, y, rf"$\chi_{{A_{i+1}}}$", ha="right", va="center", fontsize=15, color=NAVY)
        a1.text(16.8, y, nom, va="center", fontsize=12, color=GRAY)
        for k in range(1, 16):
            v = 1 if f(k) else 0
            a1.add_patch(Rectangle((k - 0.45, y - 0.35), 0.9, 0.7, fc=TEAL if v else "white", ec=NAVY, lw=0.8))
            a1.text(k, y, str(v), ha="center", va="center", fontsize=11, color="white" if v else NAVY)
        a1.text(16.1, y, r"$\cdots$", va="center", fontsize=14, color=GRAY)
    for k in range(1, 16):
        a1.text(k, 3.75, str(k), ha="center", fontsize=10, color=GRAY)
    a1.text(0.3, -1.35, r"Si $A\neq B\subseteq\mathbb{N}$: $\|\chi_A-\chi_B\|_\infty=1$.  Hay $2^{\aleph_0}=\mathfrak{c}$ subconjuntos de $\mathbb{N}$.",
            fontsize=13.5, color=NAVY)
    a1.set_xlim(-1.2, 19.5)
    a1.set_ylim(-1.7, 4.1)
    a1.set_title(r"Sucesiones de ceros y unos dentro de $\ell^\infty$")
    limpio(a1)
    rng = np.random.default_rng(11)
    pts = []
    while len(pts) < 23:
        p = rng.uniform([0, 0], [6, 4.6])
        if all(np.hypot(*(p - q)) > 1.02 for q in pts):
            pts.append(p)
    for p in pts:
        a2.add_patch(Circle(p, 0.48, fc=ORANGE, alpha=0.2, ec=ORANGE, lw=1.4))
        a2.plot(*p, "o", ms=4, color=NAVY)
    a2.text(3, -0.85, "Bolas de radio 1/2, disjuntas dos a dos.\nUn denso tendría que tocar cada una: "
            "no puede\nser numerable. " r"$\ell^\infty$ no es separable (ni Lindelöf).",
            ha="center", va="top", fontsize=12.5, color=NAVY)
    a2.set_xlim(-0.7, 6.7)
    a2.set_ylim(-2.4, 5.2)
    a2.set_aspect("equal")
    a2.set_title(r"$\mathfrak{c}$ bolas disjuntas")
    limpio(a2)
    fig.tight_layout()
    guardar(fig, "f13_ell_infinito")


# ---------------------------------------------------------------- 14
@figura
def f14_lindelof_por_compacto():
    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    ax.add_patch(Rectangle((0, 0), 10, 4, fc="#f7f9fb", ec=NAVY, lw=2))
    ax.text(10.15, -0.25, r"$X$ (Lindelöf)", fontsize=15, color=NAVY)
    ax.text(-0.25, 4.15, r"$K$ (compacto)", fontsize=15, color=NAVY, ha="right")
    x0 = 3.0
    cajas = [(2.2, 4.1, 0.0, 1.6), (2.5, 3.7, 1.3, 2.9), (2.0, 4.3, 2.6, 4.0)]
    for (a, b, c, d), col in zip(cajas, (TEAL, ORANGE, PURPLE)):
        ax.add_patch(Rectangle((a, c), b - a, d - c, fc=col, alpha=0.16, ec=col, lw=2.2, zorder=3))
    ax.add_patch(Rectangle((2.5, 0), 1.2, 4, fc=GOLD, alpha=0.35, ec=ORANGE, lw=2.2, hatch="//", zorder=1))
    ax.plot([x0, x0], [0, 4], color=NAVY, lw=3)
    ax.text(x0, -0.35, r"$x$", ha="center", fontsize=16, color=NAVY)
    ax.annotate(r"tubo $W_x\times K$", xy=(3.7, 3.4), xytext=(4.6, 4.45), fontsize=14, color=ORANGE,
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.5))
    for xx, w in ((5.6, 0.9), (7.0, 1.3), (8.7, 0.8), (0.9, 1.0)):
        ax.add_patch(Rectangle((xx - w / 2, 0), w, 4, fc=GOLD, alpha=0.18, ec=ORANGE, lw=1.2, ls="--"))
    ax.text(5.0, -1.0,
            r"1) $\{x\}\times K$ es compacto: lo cubren finitos abiertos básicos $U_i\times V_i$.   "
            r"2) Lema del tubo: $W_x=\bigcap_i U_i$ da $W_x\times K$ cubierto por finitos." "\n"
            r"3) $\{W_x\}_{x\in X}$ cubre $X$ Lindelöf: bastan numerables $W_{x_n}$.   "
            r"4) Numerables tubos $\times$ finitos abiertos = subcubierta numerable.",
            ha="center", va="top", fontsize=12.5, color=NAVY)
    ax.set_xlim(-1.8, 12)
    ax.set_ylim(-2.1, 4.8)
    ax.set_aspect("equal")
    ax.set_title(r"Lindelöf $\times$ compacto es Lindelöf")
    limpio(ax)
    guardar(fig, "f14_lindelof_por_compacto")


# ---------------------------------------------------------------- 15
@figura
def f15_regular_lindelof_normal():
    fig, ax = plt.subplots(figsize=(12, 6.8))
    t = np.linspace(0, 2 * np.pi, 200)
    ax.fill(2.0 + 1.2 * np.cos(t) + 0.2 * np.cos(3 * t), 3 + 1.6 * np.sin(t), color=TEAL, alpha=0.35)
    ax.fill(9.0 + 1.1 * np.cos(t), 3 + 1.4 * np.sin(t) + 0.2 * np.sin(2 * t), color=ORANGE, alpha=0.35)
    ax.text(1.8, 2.9, r"$A$", fontsize=22, color=TEAL)
    ax.text(8.9, 2.9, r"$B$", fontsize=22, color=ORANGE)
    for (x, y, r) in ((1.6, 4.2, 0.75), (2.7, 3.4, 0.8), (1.4, 2.4, 0.8), (2.4, 1.7, 0.7)):
        ax.add_patch(Circle((x, y), r, fc="none", ec=TEAL, lw=1.6, ls="--"))
    for (x, y, r) in ((8.6, 4.1, 0.75), (9.6, 3.2, 0.7), (8.7, 2.1, 0.8)):
        ax.add_patch(Circle((x, y), r, fc="none", ec=ORANGE, lw=1.6, ls="--"))
    ax.text(0.4, 5.4, r"$U_n$: $\overline{U_n}\cap B=\varnothing$", fontsize=14, color=TEAL)
    ax.text(7.8, 5.4, r"$V_n$: $\overline{V_n}\cap A=\varnothing$", fontsize=14, color=ORANGE)
    ax.text(5.55, 3.1, "Regularidad: cada punto de A\ntiene un entorno cuya\nclausura no toca B.\n\n"
            "Lindelöf (A y B son cerrados):\nbastan numerables entornos.",
            ha="center", va="center", fontsize=12, color=GRAY, linespacing=1.35)
    ax.text(5.5, 0.5, r"$U_n^{*}=U_n\setminus\bigcup_{k\leq n}\overline{V_k}$,      $V_n^{*}=V_n\setminus\bigcup_{k\leq n}\overline{U_k}$",
            ha="center", va="top", fontsize=15, color=NAVY)
    ax.text(5.5, -0.55, r"$U^{*}=\bigcup_n U_n^{*}\supseteq A$  y  $V^{*}=\bigcup_n V_n^{*}\supseteq B$  son abiertos disjuntos.",
            ha="center", va="top", fontsize=15, color=NAVY)
    ax.set_xlim(0, 11)
    ax.set_ylim(-1.8, 5.9)
    ax.set_aspect("equal")
    ax.set_title("Todo espacio regular y Lindelöf es normal")
    limpio(ax)
    guardar(fig, "f15_regular_lindelof_normal")


# ---------------------------------------------------------------- 16
@figura
def f16_tabla_permanencia():
    columnas = ["Separable", "Lindelöf", "2AN", "1AN", "Compacto"]
    filas = [
        ("Subespacios arbitrarios", ["n", "n", "s", "s", "n"]),
        ("Subespacios abiertos", ["s", "n", "s", "s", "n"]),
        ("Subespacios cerrados", ["n", "s", "s", "s", "s"]),
        ("Imágenes continuas", ["s", "s", "n", "n", "s"]),
        ("Productos finitos", ["s", "n", "s", "s", "s"]),
        ("Productos numerables", ["s", "n", "s", "s", "s"]),
        ("Productos arbitrarios", ["≤𝔠", "n", "n", "n", "s"]),
        ("Uniones numerables", ["s", "s", "n", "n", "n"]),
    ]
    fig, ax = plt.subplots(figsize=(12, 6.8))
    x0, w0, w, h = 0, 3.6, 1.7, 0.72
    ny = len(filas)
    for j, c in enumerate(columnas):
        ax.add_patch(Rectangle((w0 + j * w, ny * h), w, h, fc=NAVY, ec="white"))
        ax.text(w0 + j * w + w / 2, ny * h + h / 2, c, ha="center", va="center", color="white", fontsize=14,
                fontweight="bold")
    for i, (nom, vals) in enumerate(filas):
        y = (ny - 1 - i) * h
        fondo = "#f4f6f8" if i % 2 == 0 else "white"
        ax.add_patch(Rectangle((x0, y), w0, h, fc=fondo, ec="#dee2e6"))
        ax.text(0.15, y + h / 2, nom, va="center", fontsize=13.5, color=NAVY)
        for j, v in enumerate(vals):
            ax.add_patch(Rectangle((w0 + j * w, y), w, h, fc=fondo, ec="#dee2e6"))
            cx, cy = w0 + j * w + w / 2, y + h / 2
            if v == "s":
                ax.text(cx, cy, "✓", fontdict=SIMB, ha="center", va="center", fontsize=20, color=TEAL)
            elif v == "n":
                ax.text(cx, cy, "✗", fontdict=SIMB, ha="center", va="center", fontsize=19, color=ORANGE)
            else:
                ax.text(cx, cy, "✓ si hay ≤ 𝔠\nfactores", ha="center", va="center", fontsize=11, color=TEAL)
    ax.text(0, -0.25,
            r"Uniones numerables: $X=\bigcup_n A_n$ con cada subespacio $A_n$ con la propiedad. Para compacidad, las uniones finitas sí funcionan." "\n"
            r"Contraejemplos (ver documento): punto particular, plano de Sorgenfrey, $[0,\omega_1)\subset[0,\omega_1]$, $\mathbb{R}/\mathbb{Z}$, $A(D)$, $\mathbb{R}=\bigcup_n[-n,n]$.",
            fontsize=11.5, color=GRAY, va="top")
    ax.set_xlim(-0.05, w0 + len(columnas) * w + 0.05)
    ax.set_ylim(-1.1, (ny + 1) * h + 0.05)
    ax.set_title("¿Qué operaciones conservan cada propiedad?")
    limpio(ax)
    guardar(fig, "f16_tabla_permanencia")


# ---------------------------------------------------------------- 17
@figura
def f17_linea_tiempo():
    eventos = [
        (1874, "Cantor: ℝ no es\nnumerable"),
        (1883, "Cantor–Bendixson:\npuntos de condensación"),
        (1903, "Lindelöf: subcubiertas\nnumerables en ℝⁿ"),
        (1906, "Fréchet: espacios\nmétricos (tesis)"),
        (1914, "Hausdorff: espacios\ntopológicos y axiomas\nde numerabilidad"),
        (1925, "Urysohn: metrización\n(regular + 2AN)"),
        (1929, "Alexandroff–Urysohn:\nmemoria sobre\ncompacidad"),
        (1937, "Jones: lema sobre\nseparables normales"),
        (1946, "Hewitt–Marczewski–\nPondiczery (1944–47)"),
        (1947, "Sorgenfrey: el plano\nque lleva su nombre"),
        (1963, "Michael: producto\nno normal"),
        (1969, "Arhangel'skii:\n|X| ≤ 2^(L(X)·χ(X))"),
        (1983, "Todorčević: bajo PFA\nno hay espacios S"),
        (2006, "Moore: existe un\nespacio L en ZFC"),
    ]
    fig, ax = plt.subplots(figsize=(15, 6.4))
    xs = np.linspace(0, 14, len(eventos))
    ax.plot([-0.4, 14.4], [0, 0], color=NAVY, lw=3)
    for k, ((anio, txt), x) in enumerate(zip(eventos, xs)):
        arriba = k % 2 == 0
        y = 1.15 if arriba else -1.15
        col = [TEAL, ORANGE, PURPLE][k % 3]
        ax.plot([x, x], [0, y * 0.62], color=col, lw=1.5)
        ax.plot(x, 0, "o", ms=11, color=col, mec="white", mew=2, zorder=3)
        ax.text(x, y * 0.7, str(anio), ha="center", va="bottom" if arriba else "top", fontsize=14,
                color=col, fontweight="bold")
        ax.text(x, y * 1.05, txt, ha="center", va="bottom" if arriba else "top", fontsize=11, color=NAVY,
                linespacing=1.25)
    ax.set_xlim(-0.8, 14.8)
    ax.set_ylim(-3.0, 3.0)
    ax.set_title("Línea de tiempo: de Cantor a los espacios L  (posiciones no proporcionales a los años)")
    ax.text(-0.8, -3.0, "Fechas de publicación de los trabajos citados en la bibliografía; la de Todorčević es aproximada "
            "(véase el documento de bibliografía).", fontsize=10.5, color=GRAY)
    limpio(ax)
    guardar(fig, "f17_linea_tiempo")


# ---------------------------------------------------------------- 18
@figura
def f18_funciones_cardinales():
    fig, ax = plt.subplots(figsize=(11.5, 7.6))
    P = {"w": (5, 6.2), "hL": (2.9, 4.6), "hd": (7.1, 4.6), "L": (1.3, 3.0), "s": (5, 3.0),
         "d": (8.7, 3.0), "e": (2.9, 1.4), "c": (7.1, 1.4)}
    nombres = {"w": "peso", "hL": "Lindelöf hereditario", "hd": "densidad hereditaria",
               "L": "número de Lindelöf", "s": "extensión (spread)", "d": "densidad",
               "e": "extent", "c": "celularidad"}
    for a, b in (("w", "hL"), ("w", "hd"), ("hL", "L"), ("hL", "s"), ("hd", "s"), ("hd", "d"),
                 ("L", "e"), ("s", "e"), ("s", "c"), ("d", "c")):
        flecha(ax, P[b], P[a], color=GRAY, lw=1.6, shrink=24)
    for k, (x, y) in P.items():
        col = ORANGE if k == "L" else (TEAL if k == "d" else NAVY)
        ax.add_patch(Circle((x, y), 0.48, fc="white", ec=col, lw=2.4, zorder=3))
        ax.text(x, y, rf"${k}$", ha="center", va="center", fontsize=19, color=col, zorder=4)
        ax.text(x, y - 0.6, nombres[k], ha="center", va="top", fontsize=11.5, color=GRAY, zorder=5,
                bbox=dict(fc="white", ec="none", pad=1.5))
    ax.text(5, -0.15,
            r"Flecha hacia arriba: $\leq$.   $X$ separable $\Leftrightarrow d(X)=\aleph_0$;   $X$ Lindelöf $\Leftrightarrow L(X)=\aleph_0$." "\n"
            r"En espacios metrizables todas coinciden con el peso $w(X)$.",
            ha="center", va="top", fontsize=13.5, color=NAVY, linespacing=1.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.3, 7.0)
    ax.set_aspect("equal")
    ax.set_title("Funciones cardinales: desigualdades válidas en todo espacio")
    limpio(ax)
    guardar(fig, "f18_funciones_cardinales")


# ---------------------------------------------------------------- 19
@figura
def f19_espacios_S_L():
    fig, ax = plt.subplots(figsize=(12, 6.8))
    ax.add_patch(Circle((4.1, 3.1), 2.9, fc=TEAL, alpha=0.14, ec=TEAL, lw=2.4))
    ax.add_patch(Circle((7.9, 3.1), 2.9, fc=ORANGE, alpha=0.14, ec=ORANGE, lw=2.4))
    ax.text(2.0, 6.2, "hereditariamente separable", fontsize=14, color=TEAL, fontweight="bold", ha="center")
    ax.text(10.0, 6.2, "hereditariamente Lindelöf", fontsize=14, color=ORANGE, fontweight="bold", ha="center")
    ax.text(6.0, 3.1, "metrizables\nseparables\n\nrecta de\nSorgenfrey", ha="center", va="center", fontsize=12.5,
            color=NAVY, linespacing=1.3)
    ax.text(2.9, 3.1, "ESPACIOS S\n(regulares)\n\nexisten bajo CH;\nno existen bajo PFA\n(Todorčević)",
            ha="center", va="center", fontsize=12.5, color="#1b4d47", linespacing=1.3)
    ax.text(9.1, 3.1, "ESPACIOS L\n(regulares)\n\nexisten en ZFC\n(Moore, 2006)",
            ha="center", va="center", fontsize=12.5, color="#7a2e1b", linespacing=1.3)
    ax.text(6.0, -0.2, "Para espacios métricos ambas nociones coinciden. Para espacios regulares la simetría se rompe:\n"
            "la existencia de espacios S no se decide en ZFC, mientras que los espacios L existen sin hipótesis adicionales.",
            ha="center", va="top", fontsize=12, color=GRAY)
    ax.set_xlim(0, 12)
    ax.set_ylim(-1.2, 6.6)
    ax.set_aspect("equal")
    ax.set_title("Frontera de investigación: el problema S y L")
    limpio(ax)
    guardar(fig, "f19_espacios_S_L")


# ---------------------------------------------------------------- 20
@figura
def f20_compacto_lindelof():
    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    ax.add_patch(Ellipse((4.2, 3), 5.6, 4.4, fc=ORANGE, alpha=0.14, ec=ORANGE, lw=2.4))
    ax.add_patch(Ellipse((7.4, 3), 5.6, 4.4, fc=PURPLE, alpha=0.12, ec=PURPLE, lw=2.4))
    ax.text(2.5, 5.45, "Lindelöf", fontsize=16, color=ORANGE, fontweight="bold", ha="center")
    ax.text(9.2, 5.45, "numerablemente compacto", fontsize=15, color=PURPLE, fontweight="bold", ha="center")
    ax.text(5.8, 3.4, "COMPACTO", fontsize=15, color=NAVY, fontweight="bold", ha="center")
    ax.text(5.8, 2.6, r"$[0,1]$,  $[0,\omega_1]$", fontsize=13.5, color=NAVY, ha="center")
    ax.text(2.7, 3.0, r"$\mathbb{R}$,  $\mathbb{N}$ discreto" "\n" r"$\mathbb{R}_\ell$", fontsize=13.5,
            color="#7a2e1b", ha="center", va="center", linespacing=1.4)
    ax.text(8.9, 3.0, r"$[0,\omega_1)$", fontsize=14, color=PURPLE, ha="center", va="center")
    ax.text(5.8, 0.35, "compacto  =  Lindelöf  +  numerablemente compacto\n"
            "(una cubierta se reduce primero a numerable y luego a finita)",
            ha="center", va="top", fontsize=13.5, color=NAVY, linespacing=1.5)
    ax.set_xlim(0.8, 10.8)
    ax.set_ylim(-0.9, 5.9)
    ax.set_aspect("equal")
    ax.set_title("Lindelöf como «compacidad numerable»")
    limpio(ax)
    guardar(fig, "f20_compacto_lindelof")


# ---------------------------------------------------------------- 21
@figura
def f21_compactacion_un_punto():
    fig, ax = plt.subplots(figsize=(11.5, 6.6))
    n = 40
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    R = 2.6
    excluidos = {3, 11, 24}
    poly = []
    for k, t in enumerate(ang):
        poly.append((R * 1.12 * np.cos(t), R * 1.12 * np.sin(t)))
    ax.add_patch(Polygon(poly, closed=True, fc=GOLD, alpha=0.22, ec=ORANGE, lw=1.5, ls="--"))
    for k, t in enumerate(ang):
        x, y = R * np.cos(t), R * np.sin(t)
        if k in excluidos:
            ax.plot(x, y, "o", ms=9, mfc="white", mec=RED, mew=2, zorder=4)
        else:
            ax.plot(x, y, "o", ms=6, color=NAVY, zorder=4)
    ax.plot(0, 0, "*", ms=22, color=ORANGE, mec=NAVY, zorder=5)
    ax.text(0.25, 0.2, r"$\infty$", fontsize=22, color=ORANGE)
    ax.text(3.6, 2.3,
            r"$D$ discreto no numerable, $A(D)=D\cup\{\infty\}$." "\n"
            r"Entornos de $\infty$: complementos de finitos" "\n"
            r"(zona amarilla: se excluyen los puntos rojos)." "\n\n"
            r"• Compacto y Hausdorff $\Rightarrow$ Lindelöf." "\n"
            r"• No separable: los puntos de $D$ son aislados," "\n"
            r"   todo denso contiene a $D$." "\n"
            r"• $D$ es abierto y no es Lindelöf: Lindelöf" "\n"
            r"   no pasa a subespacios abiertos." "\n"
            r"• $\{\{d\}:d\in D\}$: $|D|$ abiertos disjuntos (no ccc).",
            fontsize=13.5, color=NAVY, va="top", linespacing=1.4)
    ax.set_xlim(-3.3, 11.6)
    ax.set_ylim(-3.3, 3.3)
    ax.set_aspect("equal")
    ax.set_title("Compactación de un punto de un discreto no numerable")
    limpio(ax)
    guardar(fig, "f21_compactacion_un_punto")


# ---------------------------------------------------------------- 22
@figura
def f22_lema_jones():
    fig, ax = plt.subplots(figsize=(12.5, 5.4))
    caja(ax, 1.45, 2.6, r"$A\subseteq D$" "\n" r"$\mathcal{P}(D)$" "\n" r"$2^{|D|}$ elementos", ancho=2.4, alto=1.8,
         color=NAVY, fs=15)
    caja(ax, 6.1, 2.6, r"$f_A:X\to[0,1]$ continua" "\n" r"$f_A=1$ en $A$, $0$ en $D\setminus A$" "\n"
         "(Tietze: X normal, D cerrado)", ancho=4.1, alto=1.8, color=TEAL, fs=14)
    caja(ax, 10.65, 2.6, r"$f_A|_{Q}\in\mathbb{R}^{Q}$" "\n" r"$Q$ denso numerable" "\n"
         r"$|\mathbb{R}^Q|=\mathfrak{c}^{\aleph_0}=\mathfrak{c}$", ancho=2.7, alto=1.8, color=ORANGE, fs=15)
    flecha(ax, (2.8, 2.6), (3.95, 2.6), lw=2.2)
    flecha(ax, (8.3, 2.6), (9.2, 2.6), lw=2.2)
    ax.text(3.37, 2.78, "inyectiva", ha="center", fontsize=10.5, color=GRAY)
    ax.text(8.75, 2.78, "inyectiva", ha="center", fontsize=10.5, color=GRAY)
    ax.text(6.0, 0.95,
            r"Dos funciones continuas a $\mathbb{R}$ que coinciden en un denso son iguales. Por tanto $2^{|D|}\leq 2^{\aleph_0}$," "\n"
            r"y como $|D|<2^{|D|}$, todo cerrado discreto $D$ de un espacio separable y normal cumple $|D|<\mathfrak{c}$." "\n"
            r"Consecuencia: los planos de Sorgenfrey y de Niemytzki (con cerrados discretos de tamaño $\mathfrak{c}$) no son normales.",
            ha="center", va="top", fontsize=13, color=NAVY, linespacing=1.5)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(-0.9, 3.8)
    ax.set_title("Lema de Jones (1937): separable + normal limita los cerrados discretos")
    limpio(ax)
    guardar(fig, "f22_lema_jones")


if __name__ == "__main__":
    print("Generando ilustraciones en", AQUI)
    for f in FIGURAS:
        f()
    print(f"Listo: {len(FIGURAS)} figuras.")
