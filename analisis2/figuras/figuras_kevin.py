"""Gráficas de los problemas propuestos dibujadas «a la manera de Kevin».

Imita lo que se ve en sus dibujos (figuras/dibujos/): sólo tinta negra; los ejes
se cruzan y se pasan un poco del origen; las marcas cruzan el eje; decimales con
coma; los rectángulos se dibujan con cuatro trazos que se pasan en las esquinas;
las regiones se rayan en diagonal en vez de colorearse; las líneas tiemblan un poco.
Sólo se rehacen las que se parecen a las suyas (funciones de una variable con
rectángulos de Darboux o áreas); las de rejillas, 3D y mapas de color se quitaron.

Una sola pluma: todas las líneas miden PLUMA pt y la letra (Letra Kevin Trazo, de pluma
fina) lleva un contorno que completa el mismo grosor a cualquier tamaño, igual que en el
documento. Cada figura se dibuja a su tamaño final (ANCHO) y LaTeX la incluye sin escalar,
así el grosor no cambia al meterla en la página.

Uso:  FIG_DIR=../figuras_kevin python3 figuras_kevin.py
"""
import glob
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib import patheffects  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402
from matplotlib.text import Text  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "..", "..", "fuente")
SALIDA = os.environ.get("FIG_DIR", os.path.join(AQUI, "..", "figuras_kevin"))

PLUMA = 0.72 * 72 / 72.27   # 0,72 pt de TeX en puntos de matplotlib (bp): como apuntes_mano.sty
PLUMA_FINA = 24             # pluma de Letra Kevin Trazo (unidades por cada 1000)
ANCHO_TEXTO = 472.36 / 72.27  # \linewidth del documento, en pulgadas

for f in glob.glob(os.path.join(FUENTE, "LetraKevinTrazo-*.ttf")):
    font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Letra Kevin Trazo", "font.size": 10,
    "mathtext.fontset": "custom", "mathtext.rm": "Letra Kevin Trazo",
    "mathtext.it": "Letra Kevin Trazo:italic", "mathtext.bf": "Letra Kevin Trazo",
    "mathtext.sf": "Letra Kevin Trazo", "mathtext.fallback": "cm",
    "lines.linewidth": PLUMA, "lines.solid_capstyle": "round", "lines.dash_capstyle": "round",
    "lines.scale_dashes": False,
    "path.sketch": (0.7, 70, 1.2),       # temblor del bolígrafo
    "savefig.bbox": "tight", "savefig.pad_inches": 0.04, "pdf.fonttype": 42,
})
TINTA = "black"
rng = np.random.default_rng(1204)


def coma(v):
    """0.5 -> «0,5» (decimales con coma, como en sus dibujos)."""
    s = f"{v:g}"
    return s.replace(".", ",")


# ---------------------------------------------------------------- trazos a mano
def trazo(ax, xs, ys, lw=None, ls="-", temblor=0.004, **kw):
    """Polilínea con una ondulación lenta (además del temblor de path.sketch).
    El grosor es siempre PLUMA (el argumento lw se ignora: una sola pluma)."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    if len(xs) == 2:
        t = np.linspace(0, 1, 30)
        xs, ys = xs[0] + (xs[1] - xs[0]) * t, ys[0] + (ys[1] - ys[0]) * t
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    t = np.linspace(0, 1, len(xs))
    f, fase = rng.uniform(0.6, 1.6), rng.uniform(0, 2 * np.pi)
    a = rng.uniform(0.4, 1.0) * temblor
    dx = a * (x1 - x0) * np.sin(2 * np.pi * f * t + fase)
    dy = a * (y1 - y0) * np.sin(2 * np.pi * f * t + fase + 1.3)
    return ax.plot(xs + dx * 0.3, ys + dy, color=TINTA, lw=PLUMA, ls=ls, **kw)


def segmento(ax, p, q, sobra=0.0, **kw):
    """Recta de p a q que se pasa un poquito en los extremos (como al dibujar rápido)."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    a, b = rng.uniform(0, sobra), rng.uniform(0, sobra)
    return trazo(ax, [p[0] - a * d[0], q[0] + b * d[0]], [p[1] - a * d[1], q[1] + b * d[1]], **kw)


def rectangulo(ax, x, y, w, h, **kw):
    s = 0.05
    segmento(ax, (x, y), (x, y + h), sobra=s, **kw)
    segmento(ax, (x + w, y), (x + w, y + h), sobra=s, **kw)
    segmento(ax, (x, y + h), (x + w, y + h), sobra=s, **kw)


def rayado(ax, xs, ys, ang=55, sep=None, lw=0.6):
    """Raya en diagonal la región del polígono (xs, ys), como en su dibujo de las cotas."""
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    # se raya en coordenadas «de papel» (0-1) para que el ángulo se vea igual
    u = (np.asarray(xs) - x0) / (x1 - x0)
    v = (np.asarray(ys) - y0) / (y1 - y0)
    asp = ax.get_window_extent().height / ax.get_window_extent().width
    pol = Polygon(np.c_[xs, ys], closed=True, fill=False, lw=0, transform=ax.transData)
    ax.add_patch(pol)
    sep = sep or 0.035
    th = np.radians(ang)
    d = np.array([np.cos(th), np.sin(th) / asp])
    nrm = np.array([-d[1], d[0]])
    proy = np.c_[u, v] @ nrm
    c = proy.min()
    while c < proy.max():
        cc = c + rng.uniform(-0.2, 0.2) * sep
        p0 = nrm * cc - d * 3
        p1 = nrm * cc + d * 3
        X = [x0 + p0[0] * (x1 - x0), x0 + p1[0] * (x1 - x0)]
        Y = [y0 + p0[1] * (y1 - y0), y0 + p1[1] * (y1 - y0)]
        ln, = ax.plot(X, Y, color=TINTA, lw=PLUMA, solid_capstyle="round")
        ln.set_clip_path(pol)
        c += sep * rng.uniform(0.8, 1.25)


def ejes(ax, xr, yr, xticks=(), yticks=(), ox=0.0, oy=0.0):
    """Ejes que se cruzan y se pasan del origen; marcas que cruzan el eje."""
    ax.set_xlim(*xr)
    ax.set_ylim(*yr)
    ax.axis("off")
    W, H = xr[1] - xr[0], yr[1] - yr[0]
    segmento(ax, (xr[0] + 0.02 * W, oy), (xr[1], oy + rng.uniform(-0.006, 0.006) * H))
    segmento(ax, (ox, yr[0] + 0.02 * H), (ox + rng.uniform(-0.006, 0.006) * W, yr[1]))
    for v, et in xticks:
        segmento(ax, (v, oy - 0.025 * H), (v, oy + 0.025 * H), lw=1.0)
        ax.text(v + rng.uniform(-0.006, 0.006) * W, oy - 0.07 * H, et, ha="center", va="top",
                rotation=rng.uniform(-4, 4))
    for v, et in yticks:
        segmento(ax, (ox - 0.012 * W, v), (ox + 0.012 * W, v), lw=1.0)
        ax.text(ox - 0.03 * W, v + rng.uniform(-0.008, 0.008) * H, et, ha="right", va="center",
                rotation=rng.uniform(-4, 4))


def punto(ax, x, y, lleno=True):
    ax.plot([x], [y], "o", ms=4.0, mfc=TINTA if lleno else "white", mec=TINTA, mew=PLUMA)


def titulo(ax, s, y=1.04):
    ax.text(0.5, y, s, transform=ax.transAxes, ha="center", va="bottom",
            rotation=rng.uniform(-1.5, 1.5))


ESCALA = [1.0]   # factor del tamaño de la figura (lo ajusta __main__ para llegar a OBJETIVO)
# ancho final (fracción de \linewidth) de cada figura: el que tenían en el documento
OBJETIVO = {"p08_salto_puntual": 0.92, "p11_monotona": 0.92, "p13_linealidad": 0.86,
            "p14_producto": 0.8, "p15_salto": 0.8, "p17_separable": 0.5}


def lienzo(*args, figsize=(6, 3), **kw):
    return plt.subplots(*args, figsize=(figsize[0] * ESCALA[0], figsize[1] * ESCALA[0]), **kw)


def con_pluma(fig):
    """Contorno a cada texto para que el trazo de la letra mida PLUMA (como en LaTeX)."""
    for t in fig.findobj(Text):
        if not t.get_text():
            continue
        w = max(PLUMA - PLUMA_FINA / 1000 * t.get_fontsize(), 0.02)
        t.set_path_effects([patheffects.Stroke(linewidth=w, foreground=TINTA,
                                               capstyle="round", joinstyle="round"),
                            patheffects.Normal()])


def guardar(fig, nombre):
    os.makedirs(SALIDA, exist_ok=True)
    con_pluma(fig)
    ruta = os.path.join(SALIDA, nombre + ".pdf")
    fig.savefig(ruta)
    plt.close(fig)
    # se incluye sin escalar: no puede ser más ancha que el texto
    caja = re.search(rb"/MediaBox \[ *0 0 ([\d.]+) ([\d.]+)", open(ruta, "rb").read())
    ancho = float(caja[1]) / 72
    return ancho


# ---------------------------------------------------------------- problema 23
def p08():
    fig, axs = lienzo(1, 2, figsize=(0.92 * ANCHO_TEXTO, 2.45), gridspec_kw={"wspace": 0.25})
    x = np.linspace(0, 1, 200)
    for ax, n in zip(axs, [8, 32]):
        ejes(ax, (-0.08, 1.1), (-1.0, 8.0),
             [(0, "0"), (0.5, "1/2"), (1, "1")], [(1, "1"), (7, "7")])
        pts = np.linspace(0, 1, n + 1)
        for a, b in zip(pts[:-1], pts[1:]):
            if a <= 0.5 <= b:
                rectangulo(ax, a, 0, b - a, 7, lw=0.9)
                rayado(ax, [a, b, b, a], [b ** 2, b ** 2, 7, 7], ang=60, sep=0.03, lw=0.5)
        trazo(ax, x, x ** 2)
        punto(ax, 0.5, 0.25, lleno=False)
        punto(ax, 0.5, 7)
        titulo(ax, rf"$n={n}$: el pico aporta $\leq 2\cdot 7/n$ a $S-s$")
    return guardar(fig, "p08_salto_puntual")


# ---------------------------------------------------------------- problema 26
def p11():
    f = lambda t: 0.5 + 0.55 * t + 0.35 * np.sin(1.6 * t)
    a, b, n = 0.0, 4.0, 8
    pts = np.linspace(a, b, n + 1)
    d = (b - a) / n
    fig, axs = lienzo(1, 2, figsize=(0.92 * ANCHO_TEXTO, 2.45),
                            gridspec_kw={"wspace": 0.12, "width_ratios": [3, 1.3]})
    ax = axs[0]
    ejes(ax, (-0.3, 4.4), (-0.4, 3.2), [(a, "a"), (b, "b")], [])
    for p, q in zip(pts[:-1], pts[1:]):
        rectangulo(ax, p, 0, d, f(q), lw=0.9)
        segmento(ax, (p, f(p)), (q, f(p)), lw=0.9, sobra=0.04)
        rayado(ax, [p, q, q, p], [f(p), f(p), f(q), f(q)], ang=55, sep=0.022, lw=0.5)
    x = np.linspace(a, b, 300)
    trazo(ax, x, f(x))
    titulo(ax, r"$f$ creciente: $m_k=f(x_{k-1})$, $M_k=f(x_k)$")
    ax = axs[1]
    ax.set_xlim(-0.1, 1.6)
    ax.set_ylim(-0.4, 3.2)
    ax.axis("off")
    y0 = f(a)
    for p, q in zip(pts[:-1], pts[1:]):
        h = f(q) - f(p)
        rectangulo(ax, 0, y0, d, h, lw=0.9)
        segmento(ax, (0, y0), (d, y0), lw=0.9)
        rayado(ax, [0, d, d, 0], [y0, y0, y0 + h, y0 + h], ang=55, sep=0.05, lw=0.5)
        y0 += h
    segmento(ax, (d + 0.12, f(a)), (d + 0.12, f(b)), lw=0.9)
    for yy in (f(a), f(b)):
        segmento(ax, (d + 0.06, yy), (d + 0.18, yy), lw=0.9)
    ax.text(d + 0.22, (f(a) + f(b)) / 2, r"$f(b)-f(a)$", va="center", rotation=-3)
    ax.text(d / 2, f(a) - 0.3, r"$\Delta=\frac{b-a}{n}$", ha="center")
    titulo(ax, r"apilados: $S-s=\Delta\,(f(b)-f(a))$")
    return guardar(fig, "p11_monotona")


# ---------------------------------------------------------------- problema 28
def p13():
    x = np.linspace(0, 1, 300)
    f = 1.2 + 0.8 * np.cos(2 * np.pi * x)
    g = 1.2 - 0.8 * np.cos(2 * np.pi * x) + 0.2 * x
    fig, ax = lienzo(figsize=(0.86 * ANCHO_TEXTO, 2.9))
    ejes(ax, (-0.06, 1.35), (-0.3, 3.6), [], [])
    trazo(ax, x, f)
    # g con rayitas cruzadas, como su «+++ f»
    trazo(ax, x, g, lw=1.0)
    for t in np.linspace(0.03, 0.97, 22):
        gy = 1.2 - 0.8 * np.cos(2 * np.pi * t) + 0.2 * t
        segmento(ax, (t - 0.006, gy - 0.07), (t + 0.006, gy + 0.07), lw=0.8)
    trazo(ax, x, f + g, ls=(0, (5, 3)))
    for y, et in ((f.min(), r"$\inf f=\inf g$"),
                  (f.min() + g.min(), r"$\inf f+\inf g$"), ((f + g).min(), r"$\inf(f+g)$")):
        trazo(ax, [0, 1.02], [y, y], lw=0.7, ls=(0, (2, 3)))
        ax.text(1.04, y, et, va="center", fontsize=9)
    ax.text(0.04, 3.35, r"—— $f$      $+\!+\!+$ $g$      - - - $f+g$", fontsize=9)
    titulo(ax, r"los ínfimos se alcanzan en puntos distintos: $\inf(f+g)\geq\inf f+\inf g$")
    return guardar(fig, "p13_linealidad")


# ---------------------------------------------------------------- problema 29
def p14():
    x = np.linspace(0.012, 1, 300)
    fig, axs = lienzo(1, 2, figsize=(0.8 * ANCHO_TEXTO, 2.35), gridspec_kw={"wspace": 0.3})
    for ax, fx, tit in ((axs[0], 1 / np.sqrt(x), r"$f=g=x^{-1/2}$: área impropia $=2$"),
                        (axs[1], 1 / x, r"$fg=x^{-1}$: área $=+\infty$")):
        ejes(ax, (-0.1, 1.15), (-1.0, 12.5), [(0, "0"), (1, "1")], [(5, "5"), (10, "10")])
        m = fx <= 12
        trazo(ax, x[m], fx[m])
        rayado(ax, np.r_[x[m], 1, x[m][0]], np.r_[fx[m], 0, 0], ang=60, sep=0.03, lw=0.5)
        titulo(ax, tit)
    return guardar(fig, "p14_producto")


# ---------------------------------------------------------------- problema 30
def p15():
    def f(t):
        return t if t < 0 else t + 2
    n = 6
    fig, ax = lienzo(figsize=(0.8 * ANCHO_TEXTO, 2.6))
    ejes(ax, (-1.2, 2.3), (-1.5, 4.6), [(-1, "-1"), (0, "0"), (1, "1"), (2, "2")],
         [(2, "2"), (4, "4")])
    for pts in (np.linspace(-1, 0, n + 1), np.linspace(0, 2, n + 1)):
        for a, b in zip(pts[:-1], pts[1:]):
            m, M = f(a), (2 if b == 0 else f(b))
            rectangulo(ax, a, 0, b - a, m, lw=0.8)
            segmento(ax, (a, m), (a, M), lw=0.8)
            segmento(ax, (b, m), (b, M), lw=0.8)
            segmento(ax, (a, M), (b, M), lw=0.8, sobra=0.04)
            rayado(ax, [a, b, b, a], [m, m, M, M], ang=55, sep=0.02, lw=0.45)
    x1 = np.linspace(-1, -0.001, 50)
    x2 = np.linspace(0, 2, 80)
    trazo(ax, x1, x1)
    trazo(ax, x2, x2 + 2)
    punto(ax, 0, 0, lleno=False)
    punto(ax, 0, 2)
    titulo(ax, r"salto en $0$: la última celda de $[-1,0]$ tiene $M=f(0)=2$; $S-s=7/n$")
    return guardar(fig, "p15_salto")


# ---------------------------------------------------------------- problema 32
def p17():
    fig, ax = lienzo(figsize=(0.5 * ANCHO_TEXTO, 2.4))
    ejes(ax, (-0.15, 2.3), (-2.0, 17.5), [(0, "0"), (1, "1"), (2, "2")],
         [(4, "4"), (8, "8"), (16, "16")])
    x = np.linspace(0, 2, 150)
    trazo(ax, x, 4 * x ** 2)
    segmento(ax, (2, 0), (2, 16), lw=0.8)
    rayado(ax, np.r_[x, 2], np.r_[4 * x ** 2, 0], ang=60, sep=0.03, lw=0.5)
    ax.text(1.0, 12, r"$A(x)=4x^2$", ha="right")
    titulo(ax, r"$A(x)=\int_1^3x^2y\,dy=4x^2$;   $\int_0^2A=\frac{32}{3}$")
    return guardar(fig, "p17_separable")


TODAS = [p08, p11, p13, p14, p15, p17]

if __name__ == "__main__":
    for i, fn in enumerate(TODAS):
        ESCALA[0] = 1.0
        for _ in range(4):
            rng = np.random.default_rng(1204 + i)   # el mismo temblor en cada intento
            globals()["rng"] = rng
            ancho = fn() / ANCHO_TEXTO
            nombre = [n for n in OBJETIVO if n.startswith(fn.__name__ + "_")][0]
            if abs(ancho - OBJETIVO[nombre]) < 0.005:
                break
            ESCALA[0] *= OBJETIVO[nombre] / ancho
        print("ok", nombre, f"{ancho:.3f} del ancho de texto")
