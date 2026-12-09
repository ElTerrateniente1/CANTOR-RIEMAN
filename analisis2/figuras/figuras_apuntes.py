"""Figuras de los apuntes desarrollados (Lema 1, ejemplos y Teoremas 2-8)."""
import os

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from estilo import TEXTO, TEXTO2, REJILLA, INF, SUP, AQUA, ROJO, CURVA

AQUI = os.path.dirname(os.path.abspath(__file__))


def guardar(fig, nombre):
    fig.savefig(os.path.join(os.environ.get("FIG_DIR", AQUI), nombre + ".pdf"))
    plt.close(fig)


def darboux(ax, f, a, b, n, creciente=None, muestras=200):
    """Dibuja L (azul) y U-L (naranja) para la partición uniforme."""
    pts = np.linspace(a, b, n + 1)
    L = U = 0.0
    for p, q in zip(pts[:-1], pts[1:]):
        t = np.linspace(p, q, muestras)
        m, M = f(t).min(), f(t).max()
        L += m * (q - p)
        U += M * (q - p)
        ax.add_patch(Rectangle((p, 0), q - p, m, facecolor=INF, alpha=0.5, edgecolor="white",
                               lw=0.6))
        ax.add_patch(Rectangle((p, m), q - p, M - m, facecolor=SUP, alpha=0.5,
                               edgecolor="white", lw=0.6))
    x = np.linspace(a, b, 400)
    ax.plot(x, f(x), color=CURVA)
    return L, U


def a01():
    g = lambda t: 1.0 + 0.9 * (t - 1.1) ** 2 + 0.2 * np.sin(4 * t)
    a, b, z = 0.0, 3.0, 1.9
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw={"wspace": 0.15}, sharey=True)
    x = np.linspace(a, b, 400)
    for ax, partir in zip(axs, [False, True]):
        if not partir:
            m = g(x).min()
            ax.add_patch(Rectangle((a, 0), b - a, m, facecolor=INF, alpha=0.5, lw=0))
            ax.text((a + b) / 2, m / 2, r"$m_k(x_k-x_{k-1})$", ha="center", va="center")
            ax.set_title(r"$P$: un solo subintervalo $[x_{k-1},x_k]$", fontsize=10)
        else:
            t1 = np.linspace(a, z, 300)
            t2 = np.linspace(z, b, 300)
            m1, m2 = g(t1).min(), g(t2).min()
            m = g(x).min()
            ax.add_patch(Rectangle((a, 0), z - a, m1, facecolor=INF, alpha=0.5, lw=0))
            ax.add_patch(Rectangle((z, 0), b - z, m2, facecolor=INF, alpha=0.5, lw=0))
            ax.add_patch(Rectangle((z, m), b - z, m2 - m, facecolor=AQUA, alpha=0.6, lw=0))
            ax.axvline(z, color=SUP, ls="--", lw=1.2)
            ax.text(z, -0.32, "$z$", ha="center", fontsize=11)
            ax.text((z + b) / 2, m + (m2 - m) / 2, "ganancia", ha="center", va="center",
                    fontsize=9)
            ax.set_title(r"$Q=P\cup\{z\}$: $m'=\inf_{[x_{k-1},z]}$, $m''=\inf_{[z,x_k]}$",
                         fontsize=10)
        ax.plot(x, g(x), color=CURVA)
        ax.set_xticks([a, b])
        ax.set_xticklabels(["$x_{k-1}$", "$x_k$"])
        ax.set_yticks([])
        ax.set_ylim(0, 4.6)
    guardar(fig, "a01_lema1")


def a02():
    f = lambda t: t ** 2
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw={"wspace": 0.18}, sharey=True)
    pts = np.linspace(0, 1, 9)
    for ax, tipo in zip(axs, ["L", "U"]):
        for p, q in zip(pts[:-1], pts[1:]):
            h = p ** 2 if tipo == "L" else q ** 2
            ax.add_patch(Rectangle((p, 0), q - p, h, facecolor=INF if tipo == "L" else SUP,
                                   alpha=0.55, edgecolor="white", lw=0.8))
            ax.text((p + q) / 2, h + 0.02, f"${int(round(64*h))}$", ha="center", fontsize=7,
                    color=TEXTO2)
        x = np.linspace(0, 1, 200)
        ax.plot(x, x ** 2, color=CURVA)
        ax.set_xticks(pts)
        ax.set_xticklabels(["0"] + [rf"$\frac{{{k}}}{{8}}$" for k in range(1, 8)] + ["1"],
                           fontsize=8)
    axs[0].set_title(r"$L(f,P_8)=\frac{140}{512}=\frac{35}{128}\approx0.273$", fontsize=10)
    axs[1].set_title(r"$U(f,P_8)=\frac{204}{512}=\frac{51}{128}\approx0.398$", fontsize=10)
    axs[0].text(0.02, 0.9, r"alturas $\times 64$", fontsize=8, color=TEXTO2)
    guardar(fig, "a02_x2_n8")


def a03():
    n = np.arange(1, 41)
    s = (n + 1) * (2 * n + 1) / (6 * n ** 2)
    fig, ax = plt.subplots(figsize=(5.4, 2.6))
    eps = 0.05
    ax.axhspan(1 / 3 - eps, 1 / 3 + eps, color=AQUA, alpha=0.15, lw=0)
    ax.axhline(1 / 3, color=TEXTO2, ls="--", lw=1)
    N = int(np.ceil(2 / (3 * eps)))
    ax.axvline(N, color=SUP, lw=1, ls=":")
    ax.text(N + 0.5, 0.9, rf"$N=\lceil 2/(3\varepsilon)\rceil={N}$", fontsize=9)
    ax.plot(n, s, "o-", color=SUP, ms=3, lw=1.2)
    ax.text(40, 1 / 3 - 0.09, r"$\frac{1}{3}\pm\varepsilon$, $\varepsilon=0.05$", ha="right",
            fontsize=9)
    ax.set_xlabel("$n$")
    ax.set_ylabel("$s_n$")
    ax.set_ylim(0.15, 1.05)
    ax.set_title(r"$s_n=\frac{1}{3}+\frac{1}{2n}+\frac{1}{6n^2}\to\frac{1}{3}$", fontsize=10)
    guardar(fig, "a03_limite_sn")


def a04():
    f = lambda t: np.exp(-t)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw={"wspace": 0.18}, sharey=True)
    pts = np.linspace(0, 2, 5)
    for ax, tipo in zip(axs, ["L", "U"]):
        for p, q in zip(pts[:-1], pts[1:]):
            h = f(q) if tipo == "L" else f(p)
            ax.add_patch(Rectangle((p, 0), q - p, h, facecolor=INF if tipo == "L" else SUP,
                                   alpha=0.55, edgecolor="white", lw=0.8))
        x = np.linspace(0, 2, 200)
        ax.plot(x, f(x), color=CURVA)
        ax.set_xticks(pts)
        ax.set_xticklabels(["0", r"$\frac{1}{2}$", "1", r"$\frac{3}{2}$", "2"])
    axs[0].set_title(r"$L(f,P_4)\approx 0.6664$ (extremo derecho)", fontsize=10)
    axs[1].set_title(r"$U(f,P_4)\approx 1.0988$ (extremo izquierdo)", fontsize=10)
    guardar(fig, "a04_exp_n4")


def a05():
    f = lambda t: 1.4 + 0.8 * np.sin(1.7 * t) + 0.15 * t
    a, b, n = 0.0, 4.0, 12
    pts = np.linspace(a, b, n + 1)
    fig, ax = plt.subplots(figsize=(6.0, 2.8))
    x = np.linspace(a, b, 600)
    for p, q in zip(pts[:-1], pts[1:]):
        t = np.linspace(p, q, 100)
        m, M = f(t).min(), f(t).max()
        ax.add_patch(Rectangle((p, m), q - p, M - m, facecolor=SUP, alpha=0.45,
                               edgecolor=SUP, lw=0.6))
    ax.plot(x, f(x), color=CURVA)
    ax.set_xticks([a, b])
    ax.set_xticklabels(["$a$", "$b$"])
    ax.set_yticks([])
    ax.set_title(r"si $|x-y|<\delta\Rightarrow|f(x)-f(y)|<\frac{\varepsilon}{b-a}$, "
                 r"cada caja mide $<\frac{\varepsilon}{b-a}$ de alto", fontsize=9.5)
    guardar(fig, "a05_continua")


def a06():
    a, b, c = 0.0, 4.0, 1.6

    def f(t):
        return np.where(t < c, 0.6 + 0.3 * t, -0.8 + 0.2 * np.sin(2 * t))

    x = np.linspace(a, b, 2000)
    F = np.concatenate([[0], np.cumsum((f(x[1:]) + f(x[:-1])) / 2 * np.diff(x))])
    K = np.abs(f(x)).max()
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw={"wspace": 0.25})
    axs[0].plot(x[x < c], f(x[x < c]), color=CURVA)
    axs[0].plot(x[x >= c], f(x[x >= c]), color=CURVA)
    axs[0].axhline(0, color=TEXTO2, lw=0.7)
    axs[0].axhspan(-K, K, color=AQUA, alpha=0.12, lw=0)
    axs[0].text(3.9, K - 0.15, r"$|f|\leq K$", ha="right", fontsize=9)
    axs[0].set_title(r"$f$ integrable (con un salto)", fontsize=10)
    ax = axs[1]
    ax.plot(x, F, color=INF)
    x0 = 2.6
    F0 = np.interp(x0, x, F)
    xx = np.linspace(x0 - 1.0, x0 + 1.0, 50)
    ax.fill_between(xx, F0 - K * np.abs(xx - x0), F0 + K * np.abs(xx - x0), color=SUP,
                    alpha=0.2, lw=0)
    ax.plot([x0], [F0], "o", color=SUP)
    ax.text(x0 + 0.1, F0 + 0.7, r"$|F(x)-F(x_0)|\leq K|x-x_0|$", fontsize=9)
    ax.axvline(c, color=REJILLA, lw=1, ls="--")
    ax.set_title(r"$F(x)=\int_a^x f$: continua (con esquina en el salto)", fontsize=10)
    for ax in axs:
        ax.set_xticks([a, c, b])
        ax.set_xticklabels(["$a$", "$c$", "$b$"])
    guardar(fig, "a06_teorema8")


def a07():
    f = lambda t: 1 + 0.6 * np.sin(2.4 * t)
    x = np.linspace(0, 3, 400)
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    ax.plot(x, f(x), color=INF, label="$f$")
    ax.plot(x, -1.5 * f(x), color=SUP, label=r"$cf$, $c=-\frac{3}{2}$")
    ax.axhline(0, color=TEXTO2, lw=0.7)
    i = np.argmax(f(x))
    ax.plot([x[i], x[i]], [f(x[i]), -1.5 * f(x[i])], color=TEXTO2, ls=":", lw=1)
    ax.plot([x[i]], [f(x[i])], "o", color=INF)
    ax.plot([x[i]], [-1.5 * f(x[i])], "o", color=SUP)
    ax.text(x[i] + 0.08, -1.5 * f(x[i]) - 0.1, r"$\inf(cf)=c\,\sup f$", fontsize=9)
    ax.legend(fontsize=9, loc="center right")
    ax.set_yticks([])
    ax.set_title(r"con $c<0$ los papeles de $\inf$ y $\sup$ se intercambian", fontsize=10)
    guardar(fig, "a07_teorema6")


TODAS = [a01, a02, a03, a04, a05, a06, a07]

if __name__ == "__main__":
    for fn in TODAS:
        fn()
        print("ok", fn.__name__)
