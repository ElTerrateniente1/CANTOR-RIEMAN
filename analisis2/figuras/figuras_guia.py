"""Figuras de la guía «De la integral de Riemann al análisis funcional»."""
import os

import numpy as np
import matplotlib.pyplot as plt

from estilo import TEXTO, TEXTO2, REJILLA, INF, SUP, AQUA, ROJO, CURVA, AZULES

AQUI = os.path.dirname(os.path.abspath(__file__))


def guardar(fig, nombre):
    fig.savefig(os.path.join(os.environ.get("FIG_DIR", AQUI), nombre + ".pdf"))
    plt.close(fig)


def g01():
    fig, ax = plt.subplots(figsize=(3.6, 3.6))
    t = np.linspace(0, 2 * np.pi, 800)
    estilos = [(1, INF, r"$p=1$"), (2, SUP, r"$p=2$"), (np.inf, AQUA, r"$p=\infty$")]
    for p, col, lab in estilos:
        if np.isinf(p):
            x = np.array([1, -1, -1, 1, 1])
            y = np.array([1, 1, -1, -1, 1])
        else:
            c, s = np.cos(t), np.sin(t)
            r = 1 / (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
            x, y = r * c, r * s
        ax.plot(x, y, color=col, label=lab)
    for p in [1.4, 4]:
        c, s = np.cos(t), np.sin(t)
        r = 1 / (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
        ax.plot(r * c, r * s, color=REJILLA, lw=1)
    ax.axhline(0, color=TEXTO2, lw=0.6)
    ax.axvline(0, color=TEXTO2, lw=0.6)
    ax.set_aspect("equal")
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(1.0, 1.0))
    ax.set_title(r"bolas unidad $\{\|x\|_p\leq 1\}$ en $\mathbb{R}^2$", fontsize=10)
    guardar(fig, "g01_bolas")


def g02():
    x = np.linspace(0, 1, 400)
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    ns = [1, 2, 4, 8, 16, 40]
    for k, n in enumerate(ns):
        ax.plot(x, x ** n, color=AZULES(0.25 + 0.75 * k / (len(ns) - 1)), lw=1.6)
        ax.text(0.3 + 0.1 * k, 0.3 ** 1, "", fontsize=8)
    ax.text(0.02, 0.85, r"$\|x^n\|_\infty=1$ para todo $n$" + "\n" +
            r"$\|x^n\|_1=\frac{1}{n+1}\to0$", fontsize=10)
    ax.set_title(r"$f_n(x)=x^n$ en $C[0,1]$: $\|\cdot\|_1$ y $\|\cdot\|_\infty$ "
                 r"no son equivalentes", fontsize=10)
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    guardar(fig, "g02_xn_normas")


def g03():
    x = np.linspace(0, 1, 600)
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    for k, n in enumerate([2, 4, 8, 32]):
        f = np.clip(n * (x - 0.5) + 0.5, 0, 1)
        ax.plot(x, f, color=AZULES(0.3 + 0.23 * k), lw=1.6, label=rf"$f_{{{n}}}$")
    ax.plot([0, 0.5], [0, 0], color=SUP, lw=2.5)
    ax.plot([0.5, 1], [1, 1], color=SUP, lw=2.5, label=r"límite $\mathbf{1}_{[1/2,1]}$")
    ax.legend(fontsize=8.5, loc="upper left")
    ax.set_title(r"Cauchy en $(C[0,1],\|\cdot\|_1)$, sin límite continuo", fontsize=10)
    ax.set_xticks([0, 0.5, 1])
    ax.set_yticks([0, 1])
    guardar(fig, "g03_no_completo")


def g04():
    rng = np.random.default_rng(1)
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.2), sharey=True, gridspec_kw={"wspace": 0.1})
    from fractions import Fraction
    lista = []
    for q in range(1, 60):
        for p in range(q + 1):
            v = Fraction(p, q)
            if v not in lista:
                lista.append(v)
    for ax, n in zip(axs, [5, 25, 400]):
        r = np.array([float(v) for v in lista[:n]])
        ax.vlines(r, 0, 1, color=SUP, lw=0.8 if n < 100 else 0.3)
        ax.set_title(rf"$f_{{{n}}}=\mathbf{{1}}_{{\{{r_1,\dots,r_{{{n}}}\}}}}$, $\int f_{{{n}}}=0$",
                     fontsize=9.5)
        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])
    guardar(fig, "g04_racionales")


def g05():
    x = np.linspace(-np.pi, np.pi, 2000)
    fig, ax = plt.subplots(figsize=(6.0, 2.8))
    ax.plot(x, np.sign(x), color=TEXTO2, lw=1.2, ls="--", label="onda cuadrada")
    for k, N in enumerate([1, 3, 9, 41]):
        S = sum(4 / (np.pi * m) * np.sin(m * x) for m in range(1, N + 1, 2))
        ax.plot(x, S, color=[INF, AQUA, SUP, ROJO][k], lw=1.3, label=rf"$S_{{{N}}}$")
    ax.legend(fontsize=8.5, ncol=5, loc="lower center", bbox_to_anchor=(0.5, -0.38))
    ax.set_xticks([-np.pi, 0, np.pi])
    ax.set_xticklabels([r"$-\pi$", "0", r"$\pi$"])
    ax.set_title(r"Fourier en $L^2$: $\|f-S_N\|_2\to0$ aunque persiste el pico de Gibbs",
                 fontsize=10)
    guardar(fig, "g05_fourier")


def g06():
    x = np.linspace(0, 1, 800)
    f = np.where(x < 0.5, 1.0, -1.0) + 0.3 * np.sin(12 * x)
    dx = x[1] - x[0]
    V = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) * dx])
    V2 = np.concatenate([[0], np.cumsum((V[1:] + V[:-1]) / 2) * dx])
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    ax.plot(x, f, color=TEXTO2, lw=1.2, label="$f$ (discontinua)")
    ax.plot(x, 3 * V, color=INF, label=r"$3\,Vf$ (continua)")
    ax.plot(x, 12 * V2, color=SUP, label=r"$12\,V^2f$ (de clase $C^1$)")
    ax.axhline(0, color=REJILLA, lw=0.8)
    ax.legend(fontsize=8.5, loc="lower left")
    ax.set_title(r"operador de Volterra $(Vf)(x)=\int_0^x f$: suaviza", fontsize=10)
    ax.set_xticks([0, 1])
    guardar(fig, "g06_volterra")


def g07():
    x = np.linspace(0, 2 * np.pi, 1000)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={"wspace": 0.2})
    for k, n in enumerate([1, 3, 8]):
        col = [INF, AQUA, SUP][k]
        axs[0].plot(x, np.sin(n * x), color=col, lw=1.2, label=rf"$n={n}$")
        axs[1].plot(x, n * np.cos(n * x), color=col, lw=1.2)
    axs[0].set_title(r"$f_n=\sin(nx)$, $\|f_n\|_\infty=1$", fontsize=10)
    axs[1].set_title(r"$Df_n=n\cos(nx)$, $\|Df_n\|_\infty=n$", fontsize=10)
    axs[0].legend(fontsize=8, loc="lower left")
    for ax in axs:
        ax.set_xticks([])
    guardar(fig, "g07_derivada")


def g08():
    x = np.linspace(0, 1, 3000)
    g = 1 + x ** 2
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={"wspace": 0.25})
    n = 30
    axs[0].fill_between(x, 0, g * np.sin(2 * np.pi * n * x), color=INF, alpha=0.4, lw=0)
    axs[0].plot(x, g, color=TEXTO2, lw=1)
    axs[0].plot(x, -g, color=TEXTO2, lw=1)
    axs[0].set_title(r"$g(x)\sin(2\pi n x)$: las áreas se cancelan", fontsize=10)
    ns = np.arange(1, 61)
    vals = [np.trapezoid(g * np.sin(2 * np.pi * k * x), x) for k in ns]
    axs[1].plot(ns, vals, "o-", ms=2.5, color=SUP, lw=1)
    axs[1].axhline(0, color=TEXTO2, lw=0.8)
    axs[1].set_title(r"$\int_0^1 g(x)\sin(2\pi nx)\,dx\to0$", fontsize=10)
    axs[1].set_xlabel("$n$")
    guardar(fig, "g08_riemann_lebesgue")


def g09():
    Ns = np.arange(1, 201)
    t = np.linspace(1e-6, np.pi, 200001)
    L = []
    for N in Ns:
        D = np.abs(np.sin((N + 0.5) * t) / np.sin(t / 2))
        L.append(np.trapezoid(D, t) / np.pi)
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    ax.plot(Ns, L, color=INF, label=r"$\|S_N\|=\frac{1}{2\pi}\int_{-\pi}^{\pi}|D_N|$")
    ax.plot(Ns, 4 / np.pi ** 2 * np.log(Ns) + 1.27, color=SUP, ls="--",
            label=r"$\frac{4}{\pi^2}\log N+1.27$")
    ax.set_xlabel("$N$")
    ax.legend(fontsize=9, loc="lower right")
    ax.set_title("constantes de Lebesgue: no acotadas (Banach–Steinhaus)", fontsize=10)
    guardar(fig, "g09_lebesgue")


def g10():
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.plot([-0.4, 3.6], [-0.1, 0.9], color=AQUA, lw=2)
    ax.text(3.55, 0.95, "$M$", fontsize=12, color=TEXTO)
    x = np.array([1.4, 2.4])
    u = np.array([4.0, 1.0]) / np.hypot(4, 1)
    p = (x @ u) * u
    ax.annotate("", x, (0, 0), arrowprops=dict(arrowstyle="-|>", color=INF, lw=2))
    ax.annotate("", p, (0, 0), arrowprops=dict(arrowstyle="-|>", color=SUP, lw=2))
    ax.plot([x[0], p[0]], [x[1], p[1]], color=TEXTO2, ls="--", lw=1.2)
    ax.text(x[0] + 0.05, x[1] + 0.05, "$x$", fontsize=12)
    ax.text(p[0] + 0.05, p[1] - 0.3, "$P_Mx$", fontsize=12)
    ax.text((x[0] + p[0]) / 2 + 0.07, (x[1] + p[1]) / 2, r"$x-P_Mx\perp M$", fontsize=10)
    ax.set_aspect("equal")
    ax.set_xlim(-0.5, 3.9)
    ax.set_ylim(-0.6, 2.8)
    ax.axis("off")
    ax.set_title("proyección ortogonal: el punto más cercano", fontsize=10)
    guardar(fig, "g10_proyeccion")


TODAS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10]

if __name__ == "__main__":
    for fn in TODAS:
        fn()
        print("ok", fn.__name__)
