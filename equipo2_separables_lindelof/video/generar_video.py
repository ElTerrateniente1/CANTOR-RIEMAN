#!/usr/bin/env python3
"""Genera el video explicativo «Contar para cubrir» (MP4, 1920x1080, 24 fps).

Pasos: (1) narración con espeak-ng + MBROLA (voz mb-mx2), frase por frase;
(2) cada escena se dibuja con matplotlib y se codifica con ffmpeg;
(3) se unen escenas y audio, y se escribe el archivo de subtítulos .srt.

Requisitos: ffmpeg, espeak-ng, mbrola-mx2, matplotlib, numpy, pillow.
Uso:  python3 generar_video.py            (todo)
      python3 generar_video.py --muestras (sólo fotogramas de prueba)
"""
import math
import re
import subprocess
import sys
import textwrap
import wave
from math import gcd
from multiprocessing import Pool
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Wedge
from PIL import Image

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from guion_narracion import ESCENAS  # noqa: E402

BUILD = AQUI / "build"
TTS = BUILD / "tts"
ESC = BUILD / "escenas"
ILU = AQUI.parent / "ilustraciones" / "png"
SALIDA = AQUI / "Video_Separables_y_Lindelof.mp4"
SRT = AQUI / "Video_Separables_y_Lindelof.srt"

W, H, FPS = 1920, 1080, 24
SR = 16000
VOZ, VELOCIDAD = "mb-mx2", "140"
LEAD, GAP, TAIL = 0.7, 0.5, 1.3

NAVY, TEAL, ORANGE, GOLD = "#1d3557", "#2a9d8f", "#e76f51", "#e9c46a"
SKY, RED, GRAY, PURPLE, BG = "#a8dadc", "#c1121f", "#6c757d", "#6a4c93", "#fbfaf7"

plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "stixsans", "font.size": 20})


# ------------------------------------------------------------------ audio
def leer_wav(p):
    with wave.open(str(p)) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)


def escribir_wav(p, datos):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(datos.astype(np.int16).tobytes())


def hablar(texto, destino):
    """espeak-ng genera los fonemas y MBROLA la voz.

    Con espeak-ng 1.51, las voces MBROLA en español reciben vocales con barra («e/», «o/»)
    que la base mx2 no conoce y que, si se usa «espeak-ng -v mb-mx2 -w», se sustituyen
    por silencios. Por eso se exportan los fonemas (--pho), se quitan las barras y se
    sintetiza con mbrola directamente.
    """
    pho = subprocess.run(["espeak-ng", "-v", VOZ, "-s", VELOCIDAD, "-q", "--pho", texto],
                         check=True, capture_output=True, text=True).stdout
    pho = re.sub(r"(?m)^([A-Za-z]+)/", r"\1", pho)
    pho = re.sub(r"(?m)^l\^", "j", pho)  # «ll» con yeísmo, como en el español de Panamá
    archivo_pho = destino.with_suffix(".pho")
    archivo_pho.write_text(pho, encoding="utf-8")
    base = f"/usr/share/mbrola/{VOZ[3:]}/{VOZ[3:]}"
    r = subprocess.run(["mbrola", base, str(archivo_pho), str(destino)], capture_output=True, text=True)
    if r.returncode != 0:
        print("    aviso MBROLA (se reintenta ignorando difonos desconocidos):", r.stderr.strip()[:90])
        r = subprocess.run(["mbrola", "-e", base, str(archivo_pho), str(destino)],
                           check=True, capture_output=True, text=True)
    if "unknown" in r.stderr:
        print("    aviso MBROLA:", r.stderr.strip().splitlines()[0])


def sintetizar():
    TTS.mkdir(parents=True, exist_ok=True)
    tiempos = []
    for k, (clave, titulo, frases) in enumerate(ESCENAS):
        piezas, starts, ends = [], [], []
        t = LEAD
        piezas.append(np.zeros(int(LEAD * SR), np.int16))
        for i, (sub, voz, pausa) in enumerate(frases):
            f = TTS / f"{k:02d}_{i:02d}.wav"
            hablar(voz or sub, f)
            a = leer_wav(f)
            starts.append(t)
            t += len(a) / SR
            ends.append(t)
            piezas.append(a)
            sil = (GAP + pausa) if i < len(frases) - 1 else (pausa + TAIL)
            piezas.append(np.zeros(int(sil * SR), np.int16))
            t += sil
        n_frames = math.ceil(t * FPS)
        dur = n_frames / FPS
        audio = np.concatenate(piezas)
        audio = np.pad(audio, (0, max(0, int(round(dur * SR)) - len(audio))))[: int(round(dur * SR))]
        escribir_wav(BUILD / f"escena_{k:02d}.wav", audio)
        tiempos.append(dict(clave=clave, titulo=titulo, subs=[f[0] for f in frases],
                            starts=starts, ends=ends, dur=dur, frames=n_frames))
    return tiempos


# ------------------------------------------------------------------ utilidades de dibujo
_IMG = {}


def imagen(nombre, ancho, alto):
    clave = (nombre, ancho, alto)
    if clave not in _IMG:
        im = Image.open(ILU / f"{nombre}.png").convert("RGBA")
        esc = min(ancho / im.width, alto / im.height)
        im = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
        _IMG[clave] = np.asarray(im).astype(np.float32) / 255.0
    return _IMG[clave]


def poner_imagen(fig, nombre, x, y, ancho, alto, alpha=1.0, centrar=True):
    """Coloca una ilustración en la caja (x, y, ancho, alto); y se mide desde arriba."""
    if alpha <= 0.01:
        return
    arr = imagen(nombre, ancho, alto)
    h, w = arr.shape[:2]
    xo = x + (ancho - w) // 2 if centrar else x
    yo = y + (alto - h) // 2 if centrar else y
    a = arr.copy()
    a[..., 3] *= alpha
    fig.figimage(a, xo=xo, yo=H - yo - h, origin="upper", zorder=2)


def txt(fig, x, y, s, **kw):
    kw.setdefault("color", NAVY)
    kw.setdefault("va", "center")
    return fig.text(x / W, 1 - y / H, s, **kw)


def ejes(fig, x, y, w, h):
    ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H])
    ax.set_axis_off()
    return ax


def rect(fig, x, y, w, h, **kw):
    fig.add_artist(Rectangle((x / W, 1 - (y + h) / H), w / W, h / H, transform=fig.transFigure, **kw))


def tarjeta(fig, x, y, w, h, fc="white", ec=NAVY, lw=2.5, alpha=1.0, r=0.012, zorder=-1):
    if alpha <= 0.01:
        return
    fig.add_artist(FancyBboxPatch((x / W, 1 - (y + h) / H), w / W, h / H, transform=fig.transFigure,
                                  boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, alpha=alpha,
                                  zorder=zorder))


class Ctx:
    def __init__(self, info, t, g0, gtotal):
        self.t, self.info = t, info
        self.starts, self.ends, self.dur = info["starts"], info["ends"], info["dur"]
        self.global_frac = (g0 + t) / gtotal

    def a(self, i, d=0.6, delay=0.0):
        if i >= len(self.starts):
            return 0.0
        return float(np.clip((self.t - self.starts[i] - delay) / d, 0, 1))

    def span(self, i, j=None):
        j = i if j is None else j
        s, e = self.starts[i], self.ends[j]
        return float(np.clip((self.t - s) / max(e - s, 1e-6), 0, 1))

    def actual(self):
        k = -1
        for i, s in enumerate(self.starts):
            if self.t >= s - 0.05:
                k = i
        return k


def suave(x):
    return x * x * (3 - 2 * x)


def marco(fig, ctx, titulo, oscuro=False):
    fig.patch.set_facecolor(NAVY if oscuro else BG)
    if not oscuro:
        rect(fig, 0, 0, W, 108, color=NAVY, zorder=0)
        rect(fig, 0, 108, W, 5, color=TEAL, zorder=0)
        txt(fig, 60, 56, titulo, color="white", fontsize=36, fontweight="bold")
        txt(fig, W - 60, 56, "Explorando la Topología · Equipo 2", color=GOLD, fontsize=17, ha="right")
    k = ctx.actual()
    rect(fig, 0, H - 178, W, 170, color="#0f1f33", alpha=0.94, zorder=5)
    if k >= 0:
        sub = ctx.info["subs"][k]
        lineas = textwrap.wrap(sub, 78)
        fig.text(0.5, (178 - 88) / H, "\n".join(lineas), ha="center", va="center", color="white",
                 fontsize=27, zorder=6, linespacing=1.35)
    rect(fig, 0, H - 8, W * ctx.global_frac, 8, color=TEAL, zorder=6)


def recta_ax(ax, x0, x1, y=0, color=NAVY, lw=2.2):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw, mutation_scale=22))


def intervalo(ax, a, b, y, color, lw=7, alpha=1.0, ms=9, izq_abierto=True):
    if alpha <= 0.01:
        return
    ax.plot([a, b], [y, y], color=color, lw=lw, alpha=alpha, solid_capstyle="butt")
    ax.plot([a], [y], "o", ms=ms, mec=color, mfc="white" if izq_abierto else color, mew=2.2, alpha=alpha)
    ax.plot([b], [y], "o", ms=ms, mec=color, mfc="white", mew=2.2, alpha=alpha)


def vinetas(fig, x, y0, items, ctx, paso=78, fs=27, ancho=40):
    """items: lista de (indice_frase, texto, color)."""
    y = y0
    for i, s, col in items:
        al = ctx.a(i)
        if al > 0:
            lineas = textwrap.wrap(s, ancho)
            txt(fig, x, y, "•", color=col, fontsize=fs + 4, alpha=al, va="top")
            txt(fig, x + 34, y, "\n".join(lineas), color=col, fontsize=fs, alpha=al, va="top", linespacing=1.3)
        y += paso * max(1, len(textwrap.wrap(s, ancho))) * 0.62 + paso * 0.45


# ------------------------------------------------------------------ escenas
def esc_titulo(fig, ctx):
    marco(fig, ctx, "", oscuro=True)
    ax = ejes(fig, 160, 560, 1600, 300)
    qmax = 2 + int(55 * suave(min(1, ctx.t / (ctx.dur * 0.85))))
    xs, ys = [], []
    for q in range(1, qmax + 1):
        for p in range(0, q + 1):
            if gcd(p, q) == 1:
                xs.append(p / q)
                ys.append(1 / q)
    ax.vlines(xs, 0, ys, color=SKY, lw=1.0, alpha=0.7)
    ax.plot(xs, ys, "o", ms=2.6, color=GOLD)
    ax.plot([-0.02, 1.02], [0, 0], color="white", lw=1.5)
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(0, 1.05)
    al = suave(min(1, ctx.t / 1.2))
    txt(fig, W / 2, 250, "Contar para cubrir", color="white", fontsize=84, fontweight="bold", ha="center", alpha=al)
    txt(fig, W / 2, 360, "Espacios separables y de Lindelöf", color=GOLD, fontsize=46, ha="center", alpha=al)
    txt(fig, W / 2, 440, "Explorando la Topología  ·  Topología General  ·  Universidad de Panamá",
        color=SKY, fontsize=22, ha="center", alpha=al)


def esc_numerable(fig, ctx):
    marco(fig, ctx, ESCENAS[1][1])
    ax = ejes(fig, 80, 140, 900, 730)
    N = 6
    camino = []
    for s in range(2, N + 2):
        diag = [(p, s - p) for p in range(1, s) if 1 <= p <= N and 1 <= s - p <= N]
        camino += diag[::-1] if s % 2 == 1 else diag
    mostrados = int(round(len(camino) * ctx.span(1))) if ctx.t >= ctx.starts[1] else 0
    orden, k = {}, 0
    for pq in camino:
        if gcd(*pq) == 1:
            k += 1
            orden[pq] = k
    visibles = set(camino[:mostrados])
    for p in range(1, N + 1):
        for q in range(1, N + 1):
            red = gcd(p, q) == 1
            col = NAVY if red else "#b8bec4"
            ax.text(p, -q, rf"$\frac{{{p}}}{{{q}}}$", ha="center", va="center", fontsize=42, color=col)
            if (p, q) in visibles and (p, q) in orden:
                ax.text(p + 0.36, -q - 0.34, str(orden[(p, q)]), fontsize=17, color=TEAL, fontweight="bold",
                        ha="center", va="center")
    for (p1, q1), (p2, q2) in zip(camino[:mostrados], camino[1:mostrados]):
        ax.annotate("", xy=(p2, -q2), xytext=(p1, -q1),
                    arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.2, shrinkA=26, shrinkB=26,
                                    mutation_scale=18))
    ax.set_xlim(0.4, N + 0.7)
    ax.set_ylim(-N - 0.7, -0.3)
    vinetas(fig, 1060, 190, [
        (0, "Numerable: se puede listar  a₁, a₂, a₃, …", NAVY),
        (1, "ℚ es numerable (recorrido diagonal de Cantor)", TEAL),
        (2, "ℝ no es numerable (Cantor, 1874)", ORANGE),
    ], ctx, fs=28, ancho=34)
    al = ctx.a(3)
    if al:
        tarjeta(fig, 1060, 640, 760, 140, fc="#fff8e6", ec=GOLD, alpha=al)
        txt(fig, 1440, 710, r"$|\mathbb{N}|=\aleph_0\ <\ \mathfrak{c}=|\mathbb{R}|$", fontsize=44, ha="center", alpha=al)


def esc_repaso(fig, ctx):
    marco(fig, ctx, ESCENAS[2][1])
    titulos = ["Topología", "Denso", "Cubierta abierta"]
    textos = [
        "(A1)  ∅ y X son abiertos\n(A2)  uniones arbitrarias\n         de abiertos\n(A3)  intersecciones finitas\n         de abiertos",
        "D es denso si corta a\ntodo abierto no vacío:\n\nD ∩ U ≠ ∅",
        "Familia de abiertos cuya\nunión es X.\nSubcubierta: una parte\nque todavía cubre.",
    ]
    cols = [NAVY, TEAL, ORANGE]
    rng = np.random.default_rng(4)
    for i in range(3):
        al = ctx.a(i)
        if al <= 0:
            continue
        x = 70 + i * 600
        tarjeta(fig, x, 140, 570, 740, ec=cols[i], alpha=al)
        txt(fig, x + 285, 190, titulos[i], color=cols[i], fontsize=34, fontweight="bold", ha="center", alpha=al)
        txt(fig, x + 40, 250, textos[i], fontsize=24, va="top", alpha=al, linespacing=1.45)
        ax = ejes(fig, x + 40, 520, 490, 330)
        if i == 0:
            ax.add_patch(Circle((-0.45, 0), 1, fc=SKY, ec=NAVY, lw=2, alpha=0.5 * al))
            ax.add_patch(Circle((0.45, 0), 1, fc=GOLD, ec=NAVY, lw=2, alpha=0.5 * al))
            ax.text(-1.0, 0, "U", fontsize=30, color=NAVY, alpha=al, ha="center", va="center")
            ax.text(1.0, 0, "V", fontsize=30, color=NAVY, alpha=al, ha="center", va="center")
            ax.text(0, 0, "U∩V", fontsize=20, color=NAVY, alpha=al, ha="center", va="center")
            ax.set_xlim(-1.7, 1.7)
            ax.set_ylim(-1.15, 1.15)
            ax.set_aspect("equal")
        elif i == 1:
            P = rng.uniform(0, 1, (160, 2))
            ax.plot(P[:, 0], P[:, 1], "o", ms=4, color=TEAL, alpha=al)
            ax.add_patch(Circle((0.62, 0.45), 0.16, fc="none", ec=ORANGE, lw=3, alpha=al))
            ax.text(0.83, 0.62, "U", fontsize=26, color=ORANGE, alpha=al)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.set_aspect("equal")
        else:
            recta_ax(ax, -0.3, 10.3)
            Us = [(-0.5, 2.2), (1.5, 4.0), (3.2, 5.9), (5.0, 7.8), (7.0, 10.5), (2.4, 6.6), (6.2, 9.0)]
            for j, (a, b) in enumerate(Us):
                sub = j < 5
                intervalo(ax, a, b, 0.8 + 0.55 * j, ORANGE if sub else GRAY, lw=5, alpha=al * (1 if sub else 0.45), ms=6)
            ax.set_xlim(-0.6, 10.8)
            ax.set_ylim(-0.6, 5.0)


def esc_separable(fig, ctx):
    marco(fig, ctx, ESCENAS[3][1])
    al = ctx.a(0)
    tarjeta(fig, 260, 140, 1400, 100, fc="#eef7f5", ec=TEAL, alpha=al)
    txt(fig, W / 2, 190, "X es separable  ⟺  existe D ⊆ X numerable y denso", fontsize=32, ha="center",
        alpha=al, fontweight="bold")
    s = ctx.span(1, 2) if ctx.t >= ctx.starts[1] else 0.0
    qmax = 1 + int(59 * suave(min(1, ctx.t / max(ctx.starts[2], 1))))
    ax = ejes(fig, 110, 280, 1700, 200)
    pts = [(p / q, 1 / q) for q in range(1, qmax + 1) for p in range(0, q + 1) if gcd(p, q) == 1]
    x, y = zip(*pts)
    ax.vlines(x, 0, y, color=NAVY, lw=0.8, alpha=0.6)
    ax.plot(x, y, "o", ms=2.6, color=NAVY)
    ax.plot([0, 1], [0, 0], color=NAVY, lw=1.5)
    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(0, 1.08)
    for v, lab in ((0, "0"), (0.5, "1/2"), (1, "1")):
        ax.text(v, -0.12, lab, ha="center", va="top", fontsize=18, color=GRAY)
    if ctx.t >= ctx.starts[1]:
        c = 3 / 7
        hw = 0.15 * (0.015 / 0.15) ** suave(s)
        a_, b_ = c - hw, c + hw
        ax.axvspan(a_, b_, color=GOLD, alpha=0.4)
        az = ejes(fig, 110, 540, 1700, 210)
        Q = int(math.sqrt(500 / (0.3 * 2 * hw)))
        pz = [(p / q, 1 / q) for q in range(1, Q + 1) for p in range(int(a_ * q), int(b_ * q) + 2)
              if gcd(p, q) == 1 and a_ < p / q < b_]
        if pz:
            xz, yz = zip(*pz)
            az.vlines(xz, 0, yz, color=TEAL, lw=1.0, alpha=0.75)
            az.plot(xz, yz, "o", ms=3.2, color=TEAL)
        az.plot([a_, b_], [0, 0], color=TEAL, lw=1.5)
        top = max(yz) if pz else 1
        az.set_xlim(a_, b_)
        az.set_ylim(0, top * 1.15)
        az.text(a_, -0.05 * top, f"{a_:.4f}", ha="left", va="top", fontsize=16, color=GRAY)
        az.text(b_, -0.05 * top, f"{b_:.4f}", ha="right", va="top", fontsize=16, color=GRAY)
        az.text((a_ + b_) / 2, top * 1.12, "ampliación del intervalo amarillo: siempre hay racionales",
                ha="center", va="top", fontsize=19, color=TEAL)
        inv = fig.transFigure.inverted()
        for xa, xb in ((a_, a_), (b_, b_)):
            p1 = inv.transform(ax.transData.transform((xa, 0)))
            p2 = inv.transform(az.transData.transform((xb, top * 1.15)))
            fig.add_artist(Line2D([p1[0], p2[0]], [p1[1], p2[1]], color=GOLD, lw=1.5, ls="--",
                                  transform=fig.transFigure))
    al3 = ctx.a(3)
    if al3:
        tarjeta(fig, 160, 790, 1600, 88, fc="#fdecea", ec=RED, alpha=al3)
        txt(fig, W / 2, 834, "«Separable»  ≠  axiomas de separación (T₀, T₁, Hausdorff…)", fontsize=27,
            color=RED, ha="center", alpha=al3, fontweight="bold")


def esc_lindelof(fig, ctx):
    marco(fig, ctx, ESCENAS[4][1])
    al = ctx.a(0)
    tarjeta(fig, 60, 140, 1800, 100, fc="#fdf1ec", ec=ORANGE, alpha=al)
    txt(fig, W / 2, 190, "X es de Lindelöf  ⟺  toda cubierta abierta tiene una subcubierta numerable",
        fontsize=28, ha="center", alpha=al, fontweight="bold")
    ax = ejes(fig, 100, 270, 1720, 520)
    recta_ax(ax, -0.6, 10.6)
    rng = np.random.default_rng(7)
    cover = [(rng.uniform(0, 10), 0.25 + 0.85 * rng.random()) for _ in range(40)]
    nvis = int(len(cover) * min(1, max(0, (ctx.t - ctx.starts[0]) / (ctx.ends[1] - ctx.starts[0]))))
    a_r = 0.55 * (1 - 0.8 * ctx.a(3, 1.0))
    cols = [NAVY, TEAL, PURPLE, "#457b9d"]
    for j, (c, r) in enumerate(cover[:nvis]):
        intervalo(ax, c - r, c + r, 2.9 + (j % 8) * 0.42, cols[j % 4], lw=4, alpha=a_r, ms=5)
    Us = [(-0.3, 1.6), (1.2, 3.1), (2.7, 4.6), (4.1, 6.0), (5.6, 7.4), (7.0, 8.9), (8.4, 10.3)]
    Bs = [(0, 1.5), (1.5, 3), (3, 4.5), (4.5, 6), (6, 7), (7, 8.5), (8.5, 10)]
    a_u = min(1, nvis / 10)
    resalte = ctx.a(3, 1.0)
    for j, ((u0, u1), (b0, b1)) in enumerate(zip(Us, Bs), start=1):
        h = 1.55 if j % 2 else 2.15
        intervalo(ax, u0, u1, h, ORANGE if resalte > 0.5 else GRAY, lw=4 + 3 * resalte,
                  alpha=a_u * (0.5 + 0.5 * resalte), ms=6 + 2 * resalte)
        if resalte > 0:
            ax.text((u0 + u1) / 2, h + 0.28, rf"$U_{{B_{j}}}$", ha="center", fontsize=19, color=ORANGE, alpha=resalte)
        ab = ctx.a(2, 0.8, delay=0.12 * j)
        intervalo(ax, b0, b1, 0.65, TEAL, lw=5, alpha=ab, ms=6)
        if ab:
            ax.text((b0 + b1) / 2, 0.2, rf"$B_{j}$", ha="center", fontsize=17, color=TEAL, alpha=ab)
    ax.set_xlim(-0.7, 10.8)
    ax.set_ylim(-0.5, 6.4)
    if ctx.a(2):
        txt(fig, 1810, 812, "intervalos con extremos racionales: numerables", color=TEAL, fontsize=20,
            ha="right", alpha=ctx.a(2))
    al4 = ctx.a(4)
    if al4:
        tarjeta(fig, 260, 640, 1400, 150, fc="#fff8e6", ec=GOLD, alpha=al4, zorder=2.5)
        txt(fig, W / 2, 690, "Ernst Lindelöf (1870–1946)", fontsize=32, fontweight="bold", ha="center", alpha=al4)
        txt(fig, W / 2, 745, "«Sur quelques points de la théorie des ensembles», Comptes Rendus 137 (1903)",
            fontsize=23, ha="center", alpha=al4, color=GRAY)


def esc_base(fig, ctx):
    marco(fig, ctx, ESCENAS[5][1])
    poner_imagen(fig, "f03_base_numerable_R2", 70, 135, 780, 750, alpha=ctx.a(0))
    ax = ejes(fig, 900, 140, 960, 740)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)

    def caja(x, y, s, col, al, w=4.2, h=1.25, fs=24):
        if al <= 0:
            return
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.05,rounding_size=0.25",
                                    fc="white", ec=col, lw=3, alpha=al))
        ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=col, alpha=al, fontweight="bold")

    caja(5, 6.9, "Base numerable\n" r"$\mathscr{B}=\{B_1,B_2,B_3,\dots\}$", NAVY, ctx.a(0), w=6, h=1.6)
    a1, a2 = ctx.a(1), ctx.a(2)
    if a1:
        ax.annotate("", xy=(2.5, 4.1), xytext=(4.0, 6.05), arrowprops=dict(arrowstyle="-|>", lw=3, color=TEAL,
                    mutation_scale=25, alpha=a1))
        caja(2.4, 3.5, "Separable", TEAL, a1)
        ax.text(2.4, 2.2, "elegir $d_n\\in B_n$\n$D=\\{d_1,d_2,\\dots\\}$ es denso", ha="center", va="center",
                fontsize=22, color=TEAL, alpha=a1)
    if a2:
        ax.annotate("", xy=(7.5, 4.1), xytext=(6.0, 6.05), arrowprops=dict(arrowstyle="-|>", lw=3, color=ORANGE,
                    mutation_scale=25, alpha=a2))
        caja(7.6, 3.5, "Lindelöf", ORANGE, a2)
        ax.text(7.6, 2.2, "un abierto de la cubierta\npor cada básico útil", ha="center", va="center",
                fontsize=22, color=ORANGE, alpha=a2)
    if ctx.a(2, delay=1.5):
        ax.text(5, 0.7, "segundo axioma de numerabilidad\n⇒  separable  y  Lindelöf", ha="center", va="center", fontsize=24,
                color=NAVY, alpha=ctx.a(2, delay=1.5), fontweight="bold")


def _centros(r):
    paso = r * 1.3
    cs = []
    for i, y in enumerate(np.arange(-2.3, 2.4, paso * 0.87)):
        for x in np.arange(-3.6 + (i % 2) * paso / 2, 3.7, paso):
            if (x / 3.3) ** 2 + (y / 2.2) ** 2 < 1.12:
                cs.append((x, y))
    return cs


def esc_metricos(fig, ctx):
    marco(fig, ctx, ESCENAS[6][1])
    ax = ejes(fig, 60, 135, 960, 760)
    t = np.linspace(0, 2 * np.pi, 300)
    bx = 3.2 * np.cos(t) + 0.4 * np.cos(3 * t)
    by = 2.1 * np.sin(t) + 0.25 * np.sin(2 * t)
    ax.fill(bx, by, color="#e8eef4", zorder=0)
    ax.plot(bx, by, color=NAVY, lw=2.5)
    ax.text(-3.4, 2.5, "X", fontsize=34, color=NAVY)
    s = ctx.span(1) if ctx.t >= ctx.starts[1] else 0
    capas = [(1.0, TEAL, 0.0), (0.5, ORANGE, 0.4), (0.27, PURPLE, 0.72)]
    for r, col, umbral in capas:
        if s > umbral or ctx.t > ctx.ends[1]:
            frac = 1.0 if ctx.t > ctx.ends[1] else min(1, (s - umbral) / 0.25)
            cs = _centros(r)
            nn = int(len(cs) * frac)
            actual = (r == [c for c in capas if s > c[2]][-1][0]) and ctx.t <= ctx.ends[1] + 0.3
            for c in cs[:nn]:
                if actual:
                    ax.add_patch(Circle(c, r, fc=col, alpha=0.10, ec=col, lw=0.8))
                ax.plot(*c, "o", ms=4.5, color=col)
    if ctx.t >= ctx.starts[2]:
        al = ctx.a(2)
        y0 = np.array([0.95, -0.62])
        eps = 0.42
        ax.add_patch(Circle(y0, eps, fc="none", ec=RED, lw=3, alpha=al))
        ax.plot(*y0, "*", ms=20, color=RED, alpha=al)
        ax.text(y0[0] + 0.5, y0[1] - 0.3, "B(y, ε)", fontsize=22, color=RED, alpha=al)
    ax.set_xlim(-4.0, 4.0)
    ax.set_ylim(-3.0, 3.0)
    ax.set_aspect("equal")
    vinetas(fig, 1060, 180, [
        (0, "Métrico: hay bolas de cualquier radio", NAVY),
        (1, "Lindelöf ⇒ numerables bolas de radio 1/n cubren X (centros Dₙ)", TEAL),
        (2, "D = ⋃ Dₙ es numerable y denso: toda bola B(y, ε) contiene un centro", ORANGE),
    ], ctx, fs=26, ancho=36)
    al = ctx.a(3)
    if al:
        tarjeta(fig, 1040, 690, 840, 150, fc="#fff8e6", ec=GOLD, alpha=al)
        txt(fig, 1460, 735, "En espacios métricos:", fontsize=26, ha="center", alpha=al)
        txt(fig, 1460, 790, "separable ⟺ Lindelöf ⟺ base numerable", fontsize=25, ha="center",
            alpha=al, fontweight="bold")


def esc_contraejemplos(fig, ctx):
    marco(fig, ctx, ESCENAS[7][1])
    al0 = ctx.a(0)
    txt(fig, W / 2, 160, "Las dos propiedades son independientes", fontsize=32, ha="center", alpha=al0,
        fontweight="bold")
    poner_imagen(fig, "f08_punto_particular", 40, 280, 900, 540, alpha=ctx.a(1))
    poner_imagen(fig, "f09_conumerable", 975, 300, 905, 470, alpha=ctx.a(4))
    a2, a3 = ctx.a(2), ctx.a(3)
    if a2:
        tarjeta(fig, 200, 205, 280, 60, fc=TEAL, ec=TEAL, alpha=a2)
        txt(fig, 340, 235, "✔ separable", color="white", fontsize=25, ha="center", alpha=a2, fontweight="bold")
    if a3:
        tarjeta(fig, 500, 205, 300, 60, fc=RED, ec=RED, alpha=a3)
        txt(fig, 650, 235, "✘ no Lindelöf", color="white", fontsize=25, ha="center", alpha=a3, fontweight="bold")
    a5 = ctx.a(5)
    if a5:
        tarjeta(fig, 1110, 205, 280, 60, fc=ORANGE, ec=ORANGE, alpha=a5)
        txt(fig, 1250, 235, "✔ Lindelöf", color="white", fontsize=25, ha="center", alpha=a5, fontweight="bold")
        a5b = ctx.a(5, delay=2.5)
        tarjeta(fig, 1410, 205, 320, 60, fc=RED, ec=RED, alpha=a5b)
        txt(fig, 1570, 235, "✘ no separable", color="white", fontsize=25, ha="center", alpha=a5b, fontweight="bold")


def esc_sorgenfrey(fig, ctx):
    marco(fig, ctx, ESCENAS[8][1])
    aB = ctx.a(2, 0.8)
    poner_imagen(fig, "f06_recta_sorgenfrey", 110, 130, 1700, 760, alpha=ctx.a(0) * (1 - aB))
    if aB <= 0:
        return
    ax = ejes(fig, 70, 130, 900, 760)
    ax.plot([-0.8, 3.9], [0, 0], color=GRAY, lw=1.2, alpha=aB)
    ax.plot([0, 0], [-3.9, 1.0], color=GRAY, lw=1.2, alpha=aB)
    ax.plot([-0.6, 3.7], [0.6, -3.7], color=ORANGE, lw=4, alpha=aB)
    ax.text(3.6, -3.4, "L", fontsize=34, color=ORANGE, alpha=aB)
    g = np.arange(-0.6, 3.8, 0.3)
    X, Y = np.meshgrid(g, -g)
    ax.plot(X, Y, ".", ms=2.5, color=GRAY, alpha=0.5 * aB)
    s3 = ctx.span(3) if ctx.t >= ctx.starts[3] else 0
    s_ = 0.6
    xs = [0.0, 0.7, 1.4, 2.1, 2.8]
    for j, x in enumerate(xs):
        aj = float(np.clip(s3 * len(xs) * 1.3 - j, 0, 1)) if ctx.t <= ctx.ends[3] else 1.0
        if aj <= 0:
            continue
        y = -x
        ax.add_patch(Rectangle((x, y), s_, s_, fc=TEAL, alpha=0.3 * aj, ec="none"))
        ax.plot([x, x + s_], [y, y], color=TEAL, lw=3, alpha=aj)
        ax.plot([x, x], [y, y + s_], color=TEAL, lw=3, alpha=aj)
        ax.plot([x + s_, x + s_, x], [y, y + s_, y + s_], color=TEAL, lw=2, ls="--", alpha=aj)
        ax.plot([x], [y], "o", ms=11, color=NAVY, alpha=aj)
    ax.set_xlim(-0.9, 4.1)
    ax.set_ylim(-4.0, 1.1)
    ax.set_aspect("equal")
    vinetas(fig, 1020, 180, [
        (2, "Plano de Sorgenfrey: separable (ℚ × ℚ es denso)", NAVY),
        (2, "L = {(x, −x)}: cerrado, discreto y no numerable", ORANGE),
        (3, "Cada cuadrado [x, x+ε) × [−x, −x+ε) toca L en un solo punto ⇒ no es Lindelöf", TEAL),
    ], ctx, fs=26, ancho=36)
    al = ctx.a(4)
    if al:
        tarjeta(fig, 1000, 700, 880, 120, fc="#fdecea", ec=RED, alpha=al)
        txt(fig, 1440, 760, "Lindelöf × Lindelöf  ⇏  Lindelöf", fontsize=30, color=RED, ha="center",
            alpha=al, fontweight="bold")


def esc_permanencia(fig, ctx):
    marco(fig, ctx, ESCENAS[9][1])
    filas = ["Subespacios arbitrarios", "Subespacios abiertos", "Subespacios cerrados", "Imágenes continuas",
             "Productos finitos", "Productos numerables", "Productos arbitrarios", "Uniones numerables"]
    sep = ["n", "s", "n", "s", "s", "s", "≤ |ℝ| factores", "s"]
    lin = ["n", "n", "s", "s", "n", "n", "n", "s"]
    al = ctx.a(0)
    x0, y0, w0, wc, h = 330, 160, 560, 400, 78
    rect(fig, x0 + w0, y0, wc, h, color=TEAL, alpha=al)
    rect(fig, x0 + w0 + wc, y0, wc, h, color=ORANGE, alpha=al)
    txt(fig, x0 + w0 + wc / 2, y0 + h / 2, "Separable", color="white", fontsize=30, fontweight="bold", ha="center", alpha=al)
    txt(fig, x0 + w0 + 1.5 * wc, y0 + h / 2, "Lindelöf", color="white", fontsize=30, fontweight="bold", ha="center", alpha=al)
    a1, a2, a3 = ctx.a(1), ctx.a(2), ctx.a(3)
    for i, nom in enumerate(filas):
        y = y0 + h * (i + 1)
        resalta = a3 * (nom in ("Imágenes continuas", "Uniones numerables"))
        fondo = "#f1f3f5" if i % 2 == 0 else "white"
        rect(fig, x0, y, w0 + 2 * wc, h, color=fondo, alpha=al)
        if resalta:
            rect(fig, x0, y, w0 + 2 * wc, h, color=GOLD, alpha=0.45 * resalta)
        txt(fig, x0 + 20, y + h / 2, nom, fontsize=26, alpha=al)
        for j, (v, aa, col) in enumerate(((sep[i], a1, TEAL), (lin[i], a2, ORANGE))):
            cx = x0 + w0 + j * wc + wc / 2
            if aa:
                rect(fig, x0 + w0 + j * wc, y, wc, h, color=col, alpha=0.12 * aa)
            if v == "s":
                txt(fig, cx, y + h / 2, "✔", color=TEAL, fontsize=34, ha="center", alpha=al)
            elif v == "n":
                txt(fig, cx, y + h / 2, "✘", color=ORANGE, fontsize=32, ha="center", alpha=al)
            else:
                txt(fig, cx, y + h / 2, "✔ " + v, color=TEAL, fontsize=22, ha="center", alpha=al)


def esc_conexiones(fig, ctx):
    marco(fig, ctx, ESCENAS[10][1])
    txt(fig, W / 2, 165, "Lindelöf dentro del mapa de la topología", fontsize=30, ha="center", alpha=ctx.a(0),
        fontweight="bold")
    poner_imagen(fig, "f20_compacto_lindelof", 50, 220, 880, 640, alpha=ctx.a(1))
    poner_imagen(fig, "f15_regular_lindelof_normal", 980, 220, 890, 640, alpha=ctx.a(2))


def esc_frontera(fig, ctx):
    marco(fig, ctx, ESCENAS[11][1])
    a0 = ctx.a(0) * (1 - ctx.a(1))
    if a0:
        txt(fig, W / 2, 480, "La historia continúa…", fontsize=60, ha="center", alpha=a0, color=NAVY)
    a1 = ctx.a(1)
    aT = ctx.a(3, 0.8)
    if a1:
        txt(fig, W / 2, 165, "¿hereditariamente separable  ⟺  hereditariamente Lindelöf?", fontsize=32,
            ha="center", alpha=a1 * (1 - aT), fontweight="bold")
        poner_imagen(fig, "f19_espacios_S_L", 260, 200, 1400, 560, alpha=a1 * (1 - aT))
    a2 = ctx.a(2) * (1 - aT)
    if a2:
        tarjeta(fig, 180, 770, 760, 80, fc="#eef7f5", ec=TEAL, alpha=a2)
        txt(fig, 560, 810, "Espacios S: independientes de ZFC", fontsize=26, ha="center", alpha=a2, color="#1b4d47")
        a2b = ctx.a(2, delay=3.0) * (1 - aT)
        tarjeta(fig, 980, 770, 760, 80, fc="#fdf1ec", ec=ORANGE, alpha=a2b)
        txt(fig, 1360, 810, "Espacios L: existen en ZFC (Moore, 2006)", fontsize=26, ha="center", alpha=a2b,
            color="#7a2e1b")
    if aT:
        poner_imagen(fig, "f17_linea_tiempo", 60, 150, 1800, 720, alpha=aT)


def esc_desafio(fig, ctx):
    marco(fig, ctx, ESCENAS[12][1])
    al = ctx.a(0)
    tarjeta(fig, 140, 150, 1640, 330, fc="#fff8e6", ec=GOLD, lw=3, alpha=al)
    txt(fig, 250, 205, "DESAFÍO", fontsize=30, color="#b8860b", fontweight="bold", alpha=al)
    txt(fig, 250, 290, "Sea ℝ con la topología co-numerable (abiertos: ∅ y los complementos\n"
        "de conjuntos numerables). ¿Es separable? ¿Es de Lindelöf?", fontsize=29, va="top", alpha=al,
        linespacing=1.5)
    if ctx.t >= ctx.starts[1] and ctx.t < ctx.starts[2] + 0.5:
        frac = float(np.clip((ctx.t - ctx.starts[1]) / (ctx.starts[2] - ctx.starts[1]), 0, 1))
        ax = ejes(fig, 860, 520, 200, 200)
        ax.add_patch(Circle((0, 0), 1, fc="none", ec="#dee2e6", lw=10))
        ax.add_patch(Wedge((0, 0), 1, 90, 90 + 360 * (1 - frac), width=0.18, color=TEAL))
        ax.text(0, 0, f"{max(0, math.ceil((1 - frac) * (ctx.starts[2] - ctx.starts[1])))}", ha="center",
                va="center", fontsize=40, color=NAVY)
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.set_aspect("equal")
    a2 = ctx.a(2)
    if a2:
        tarjeta(fig, 140, 520, 1640, 300, fc="white", ec=TEAL, lw=3, alpha=a2)
        txt(fig, 250, 590, "✔  Es de Lindelöf: un abierto deja fuera sólo numerables puntos;\n"
            "     cada uno se cubre con otro abierto.", fontsize=28, color=TEAL, va="top", alpha=a2, linespacing=1.4)
        txt(fig, 250, 710, "✘  No es separable: todo conjunto numerable es cerrado, así que\n"
            "     su clausura es él mismo y no puede ser denso.", fontsize=28, color=ORANGE, va="top",
            alpha=ctx.a(2, delay=1.5), linespacing=1.4)


def esc_cierre(fig, ctx):
    marco(fig, ctx, ESCENAS[13][1])
    poner_imagen(fig, "f04_diagrama_implicaciones", 960, 140, 920, 700, alpha=ctx.a(0))
    vinetas(fig, 80, 175, [
        (0, "Separable: pocos puntos se acercan a todo", TEAL),
        (0, "Lindelöf: pocas piezas bastan para cubrir", ORANGE),
        (1, "Base numerable ⇒ ambas", NAVY),
        (1, "En métricos son equivalentes", NAVY),
        (1, "En general son independientes", NAVY),
    ], ctx, fs=29, ancho=32, paso=82)
    al = ctx.a(2)
    if al:
        txt(fig, 450, 760, "¡Gracias!", fontsize=58, color=NAVY, fontweight="bold", ha="center", alpha=al)
        txt(fig, 450, 830, "Guía, bibliografía y atlas de ilustraciones · Equipo 2", fontsize=20, color=GRAY,
            ha="center", alpha=al)


DIBUJOS = [esc_titulo, esc_numerable, esc_repaso, esc_separable, esc_lindelof, esc_base, esc_metricos,
           esc_contraejemplos, esc_sorgenfrey, esc_permanencia, esc_conexiones, esc_frontera, esc_desafio,
           esc_cierre]
assert len(DIBUJOS) == len(ESCENAS)


# ------------------------------------------------------------------ render
def nueva_figura():
    return plt.figure(figsize=(W / 100, H / 100), dpi=100)


def render_escena(args):
    k, info, g0, gtotal = args
    fig = nueva_figura()
    destino = ESC / f"escena_{k:02d}.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                             "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), str(destino)],
                            stdin=subprocess.PIPE)
    for n in range(info["frames"]):
        t = n / FPS
        fig.clf()
        DIBUJOS[k](fig, Ctx(info, t, g0, gtotal))
        fig.canvas.draw()
        proc.stdin.write(bytes(fig.canvas.buffer_rgba()))
    proc.stdin.close()
    proc.wait()
    plt.close(fig)
    return k, info["frames"]


def muestras(tiempos):
    """Guarda fotogramas de prueba (a mitad de cada frase) en build/muestras."""
    out = BUILD / "muestras"
    out.mkdir(parents=True, exist_ok=True)
    gtotal = sum(i["dur"] for i in tiempos)
    g0 = 0
    fig = nueva_figura()
    for k, info in enumerate(tiempos):
        for i, (s, e) in enumerate(zip(info["starts"], info["ends"])):
            t = e - 0.05 if i == len(info["starts"]) - 1 else (s + e) / 2
            fig.clf()
            DIBUJOS[k](fig, Ctx(info, t, g0, gtotal))
            fig.savefig(out / f"m_{k:02d}_{i}.png", dpi=100)
        g0 += info["dur"]
    plt.close(fig)
    print("Muestras en", out)


def srt(tiempos):
    def fmt(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    lineas, n, g0 = [], 1, 0.0
    for info in tiempos:
        for s, e, sub in zip(info["starts"], info["ends"], info["subs"]):
            lineas += [str(n), f"{fmt(g0 + s)} --> {fmt(g0 + e + 0.3)}", "\n".join(textwrap.wrap(sub, 60)), ""]
            n += 1
        g0 += info["dur"]
    SRT.write_text("\n".join(lineas), encoding="utf-8")


def main():
    BUILD.mkdir(exist_ok=True)
    ESC.mkdir(exist_ok=True)
    print("1/4 Sintetizando narración…")
    tiempos = sintetizar()
    gtotal = sum(i["dur"] for i in tiempos)
    print(f"    duración total: {gtotal:.1f} s ({gtotal / 60:.2f} min)")
    if "--muestras" in sys.argv:
        muestras(tiempos)
        return
    print("2/4 Dibujando escenas…")
    trabajos, g0 = [], 0.0
    for k, info in enumerate(tiempos):
        trabajos.append((k, info, g0, gtotal))
        g0 += info["dur"]
    trabajos.sort(key=lambda a: -a[1]["frames"])
    with Pool(4) as pool:
        for k, nf in pool.imap_unordered(render_escena, trabajos):
            print(f"    escena {k:02d} lista ({nf} fotogramas)")
    print("3/4 Uniendo escenas y audio…")
    lista = BUILD / "lista.txt"
    lista.write_text("".join(f"file '{ESC / f'escena_{k:02d}.mp4'}'\n" for k in range(len(tiempos))))
    narr = np.concatenate([leer_wav(BUILD / f"escena_{k:02d}.wav") for k in range(len(tiempos))])
    escribir_wav(BUILD / "narracion.wav", narr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-i", str(BUILD / "narracion.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "highpass=f=70,lowpass=f=7600,loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(SALIDA)], check=True)
    print("4/4 Subtítulos .srt…")
    srt(tiempos)
    print("Listo:", SALIDA)


if __name__ == "__main__":
    main()
