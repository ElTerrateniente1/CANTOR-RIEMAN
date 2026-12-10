"""Construye la fuente «Letra Kevin» a partir de la foto de la hoja de muestra.

Pasos por carácter:
  1. normalizar la iluminación de la foto y umbralizar con histéresis;
  2. recortar la caja del carácter (cajas.py) y quitar manchas;
  3. escalarlo a las métricas de la fuente (mayúsculas 700, altura x 470, ...);
  4. esqueletizar y volver a trazar con un «bolígrafo» de grosor constante
     (así todas las letras tienen el mismo peso, aunque en la foto unas se
     escribieron con más presión que otras);
  5. vectorizar con potrace y guardar como TrueType (cúbicas -> cuadráticas).

Los signos que no están en la muestra (puntuación, acentos, ¿ ¡, + = < >) se
dibujan con el mismo bolígrafo a partir de trazos a mano alzada definidos aquí.

Uso:  python3 construir_fuente.py muestra.jpg carpeta_salida [--prueba]
"""
import math
import os
import sys

import cv2
import numpy as np
import potrace
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from skimage.filters import apply_hysteresis_threshold
from skimage.morphology import remove_small_holes, skeletonize

from cajas import CAJAS

UPM = 1000
PLUMA_FINA = 24     # pluma de la versión «Trazo» (unidades de fuente)
CAP, XH, ASC, DESC = 700, 470, 730, -235
R = 0.5            # píxeles de trabajo por unidad de fuente
LSB = 42           # margen lateral

UMBRALES = {"A": (11, 28), "W": (18, 36), "O": (20, 40)}
MAYUS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
XLET = "acemnorsuvwxz"
ASCEN = {"b": 720, "d": 720, "f": 730, "h": 720, "k": 720, "l": 720, "t": 610}
DESCEN = "gpqy"


# --------------------------------------------------------------- imagen -> máscaras
def mapa_oscuridad(ruta):
    im = cv2.imread(ruta)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    small = cv2.resize(g, None, fx=0.125, fy=0.125, interpolation=cv2.INTER_AREA)
    bg = cv2.medianBlur(small.astype(np.uint8), 31).astype(np.float32)
    bg = cv2.resize(bg, (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC)
    norm = np.clip(g / np.maximum(bg, 1) * 255, 0, 255)
    return 255 - cv2.GaussianBlur(norm, (0, 0), 2.0)


def mascara(oscuro, ch):
    x0, y0, x1, y1 = CAJAS[ch]
    bajo, alto = UMBRALES.get(ch, (26, 45))
    m = apply_hysteresis_threshold(oscuro[y0:y1, x0:x1], bajo, alto).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n <= 1:
        raise ValueError(f"sin tinta en {ch!r}")
    total = st[1:, 4].sum()
    limpio = np.zeros_like(m)
    piezas = []
    for i in range(1, n):
        if st[i, 4] >= max(70, 0.03 * total):
            limpio[lab == i] = 1
            piezas.append((st[i, 1], st[i, 4], lab == i))
    return limpio, piezas


def recortar(m):
    ys, xs = np.nonzero(m)
    return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


# --------------------------------------------------------------- esqueleto y trazo
def podar(esq, largo):
    """Quita ramitas (espolones) del esqueleto más cortas que `largo` píxeles."""
    esq = esq.copy().astype(np.uint8)
    k = np.ones((3, 3), np.uint8)
    for _ in range(2):
        vec = cv2.filter2D(esq, -1, k, borderType=cv2.BORDER_CONSTANT) - esq
        extremos = list(zip(*np.nonzero((esq == 1) & (vec == 1))))
        for (y, x) in extremos:
            camino = [(y, x)]
            py, px = y, x
            prev = None
            while True:
                vecinos = [(py + dy, px + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                           if (dy or dx) and 0 <= py + dy < esq.shape[0] and 0 <= px + dx < esq.shape[1]
                           and esq[py + dy, px + dx] and (py + dy, px + dx) != prev
                           and (py + dy, px + dx) not in camino]
                if len(vecinos) != 1:
                    rama = len(vecinos) >= 2
                    break
                prev = (py, px)
                py, px = vecinos[0]
                camino.append((py, px))
                if len(camino) > largo:
                    rama = False
                    break
            if rama and len(camino) < largo:
                for (yy, xx) in camino[:-1]:
                    esq[yy, xx] = 0
    return esq.astype(bool)


def trazar_con_pluma(esq, pluma):
    """Dilata el esqueleto con un disco de diámetro `pluma` (en unidades de fuente)."""
    r = pluma / 2 * R
    pad = int(r) + 6
    esq = np.pad(esq, pad)
    dist = cv2.distanceTransform((~esq).astype(np.uint8), cv2.DIST_L2, 5)
    tinta = (dist <= r).astype(np.float32)
    tinta = cv2.GaussianBlur(tinta, (0, 0), 1.0) > 0.5
    return tinta, pad


def esqueleto_de(m, sx, sy):
    """Escala la máscara (factores en unidades de fuente por píxel) y la esqueletiza."""
    h, w = m.shape
    nw, nh = max(2, int(round(w * sx * R))), max(2, int(round(h * sy * R)))
    m = cv2.resize(m.astype(np.float32), (nw, nh), interpolation=cv2.INTER_AREA)
    m = cv2.GaussianBlur(np.pad(m, 8), (0, 0), 1.6) > 0.45
    m = remove_small_holes(m, max_size=40)
    esq = skeletonize(m)
    return podar(esq, int(26 * R)), 8


def esqueleto_de_trazos(trazos, suavizar=True):
    """Trazos (listas de puntos en unidades de fuente) -> esqueleto en píxeles.

    Devuelve (esqueleto, x_min, y_max) para poder volver a unidades de fuente.
    """
    pts = [p for t in trazos for p in t]
    xmin = min(p[0] for p in pts) - 10
    ymax = max(p[1] for p in pts) + 10
    xmax = max(p[0] for p in pts) + 10
    ymin = min(p[1] for p in pts) - 10
    W = int((xmax - xmin) * R) + 3
    H = int((ymax - ymin) * R) + 3
    img = np.zeros((H, W), np.uint8)
    for t in trazos:
        t = np.array(t, float)
        if suavizar and len(t) >= 3:
            t = catmull_rom(t)
        q = np.stack([(t[:, 0] - xmin) * R, (ymax - t[:, 1]) * R], 1)
        q = np.round(q * 8).astype(np.int32)
        if len(q) == 1:
            q = np.vstack([q, q + 1])
        cv2.polylines(img, [q.reshape(-1, 1, 2)], False, 1, 1, cv2.LINE_8, shift=3)
    return img.astype(bool), xmin, ymax


def catmull_rom(p, n=12):
    p = np.vstack([p[0], p, p[-1]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(p[-2])
    return np.array(out)


# --------------------------------------------------------------- vectorizar
def vectorizar(tinta):
    """Máscara booleana (True = tinta) -> lista de contornos en píxeles (y hacia abajo)."""
    bm = potrace.Bitmap(~tinta)
    camino = bm.trace(turdsize=6, alphamax=1.05, opticurve=True, opttolerance=0.25)
    contornos = []
    for curva in camino:
        segs = []
        ini = (curva.start_point.x, curva.start_point.y)
        for s in curva:
            if s.is_corner:
                segs.append(("L", (s.c.x, s.c.y)))
                segs.append(("L", (s.end_point.x, s.end_point.y)))
            else:
                segs.append(("C", (s.c1.x, s.c1.y), (s.c2.x, s.c2.y), (s.end_point.x, s.end_point.y)))
        contornos.append((ini, segs))
    return contornos


class Glifo:
    """Contornos en unidades de fuente (y hacia arriba)."""

    def __init__(self, contornos=None):
        self.c = contornos or []

    @staticmethod
    def desde_pixeles(contornos_px, origen_x, origen_y):
        """origen: unidades de fuente del píxel (0, 0); x crece, y decrece hacia abajo."""
        f = lambda p: (origen_x + p[0] / R, origen_y - p[1] / R)
        out = []
        for ini, segs in contornos_px:
            out.append((f(ini), [(s[0],) + tuple(f(q) for q in s[1:]) for s in segs]))
        return Glifo(out)

    def puntos(self):
        for ini, segs in self.c:
            yield ini
            for s in segs:
                yield from s[1:]

    def caja(self):
        pts = list(self.puntos())
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs), min(ys), max(xs), max(ys)

    def mover(self, dx, dy):
        return self.transformar(lambda p: (p[0] + dx, p[1] + dy))

    def transformar(self, f):
        return Glifo([(f(ini), [(s[0],) + tuple(f(q) for q in s[1:]) for s in segs])
                      for ini, segs in self.c])

    def escalar(self, k, cx=0, cy=0):
        return self.transformar(lambda p: (cx + (p[0] - cx) * k, cy + (p[1] - cy) * k))

    def inclinar(self, ang):
        t = math.tan(math.radians(ang))
        return self.transformar(lambda p: (p[0] + t * p[1], p[1]))

    def rotar180(self, cx, cy):
        return self.transformar(lambda p: (2 * cx - p[0], 2 * cy - p[1]))

    def espejo(self, cx):
        g = self.transformar(lambda p: (2 * cx - p[0], p[1]))
        return g.invertir_sentido()

    def invertir_sentido(self):
        out = []
        for ini, segs in self.c:
            pts = [ini] + [s[-1] for s in segs]
            nuevos = []
            for i in range(len(segs) - 1, -1, -1):
                s = segs[i]
                destino = pts[i]
                if s[0] == "L":
                    nuevos.append(("L", destino))
                else:
                    nuevos.append(("C", s[2], s[1], destino))
            out.append((pts[-1], nuevos))
        return Glifo(out)

    def __add__(self, otro):
        return Glifo(self.c + otro.c)

    def area_firmada(self):
        a = 0.0
        for ini, segs in self.c:
            pts = [ini] + [s[-1] for s in segs]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                a += x1 * y2 - x2 * y1
        return a / 2

    def dibujar(self, pen):
        for ini, segs in self.c:
            pen.moveTo(ini)
            for s in segs:
                if s[0] == "L":
                    pen.lineTo(s[1])
                else:
                    pen.curveTo(s[1], s[2], s[3])
            pen.closePath()


def glifo_de_esqueleto(esq, pad_esq, pluma, origen_x, origen_y):
    tinta, pad = trazar_con_pluma(esq, pluma)
    total = pad + pad_esq
    return Glifo.desde_pixeles(vectorizar(tinta), origen_x - total / R, origen_y + total / R)


def colocar(g, abajo=None, arriba=None, izq=LSB):
    x0, y0, x1, y1 = g.caja()
    dy = 0
    if abajo is not None:
        dy = abajo - y0
    elif arriba is not None:
        dy = arriba - y1
    return g.mover(izq - x0, dy)


# --------------------------------------------------------------- glifos de la muestra
def glifo_muestra(oscuro, ch, pluma):
    m, piezas = mascara(oscuro, ch)
    if ch in "ij":
        # el punto es la pieza más alta y pequeña: se procesa aparte
        piezas.sort(key=lambda p: p[0])
        punto, resto = piezas[0], piezas[1:]
        cuerpo = np.zeros_like(m)
        for p in resto:
            cuerpo[p[2]] = 1
        cuerpo = recortar(cuerpo)
        h = cuerpo.shape[0]
        alto = XH if ch == "i" else XH - DESC
        s = alto / h
        esq, pe = esqueleto_de(cuerpo, s, s)
        g = glifo_de_esqueleto(esq, pe, pluma, 0, 0)
        g = colocar(g, arriba=XH)
        x0, _, x1, _ = g.caja()
        cx = x1 - 0.32 * (x1 - x0) if ch == "j" else (x0 + x1) / 2 + 10
        dot = glifo_punto(pluma, cx, XH + 175, 1.15)
        return g, g + dot
    m = recortar(m)
    h, w = m.shape
    if ch in MAYUS:
        alto = {"Q": 760, "J": 720}.get(ch, CAP)
        abajo = {"Q": -60, "J": -15}.get(ch, 0)
        maxw = 860
    elif ch in XLET:
        alto, abajo, maxw = XH, 0, 760
    elif ch in ASCEN:
        alto, abajo, maxw = ASCEN[ch], 0, 640
    elif ch in DESCEN:
        alto, abajo, maxw = XH - DESC, DESC, 640
    elif ch.isdigit():
        alto, abajo, maxw = 680, 0, 560
    elif ch in "()[]{}":
        alto, abajo, maxw = 940, -210, 400
    elif ch == "#":
        alto, abajo, maxw = 640, 0, 800
    elif ch == "@":
        alto, abajo, maxw = 760, -110, 800
    elif ch == "*":
        alto, abajo, maxw = 420, 290, 500
    elif ch == "%":
        alto, abajo, maxw = 700, 0, 620
    else:
        alto, abajo, maxw = CAP, 0, 800
    s = alto / h
    sx = s if w * s <= maxw else maxw / w
    esq, pe = esqueleto_de(m, sx, s)
    g = glifo_de_esqueleto(esq, pe, pluma, 0, 0)
    g = colocar(g, abajo=abajo)
    return g, g


def glifo_punto(pluma, cx, cy, k=1.25):
    """Un punto redondo de diámetro k * pluma."""
    r = k * pluma / 2
    n = 8
    c = 0.5523 * r
    # círculo con 4 cúbicas, sentido horario (y hacia arriba)
    p = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    segs = [("C", (cx + c, cy + r), (cx + r, cy + c), p[1]),
            ("C", (cx + r, cy - c), (cx + c, cy - r), p[2]),
            ("C", (cx - c, cy - r), (cx - r, cy - c), p[3]),
            ("C", (cx - r, cy + c), (cx - c, cy + r), p[0])]
    del n
    return Glifo([(p[0], segs)])


def glifo_trazos(trazos, pluma, puntos=(), suavizar=True):
    g = Glifo()
    if trazos:
        esq, xmin, ymax = esqueleto_de_trazos(trazos, suavizar)
        g = glifo_de_esqueleto(esq, 0, pluma, xmin, ymax)
    for (x, y) in puntos:
        g = g + glifo_punto(pluma, x, y)
    return g


# --------------------------------------------------------------- signos a mano alzada
def trazos_sinteticos():
    """Signos que no están en la muestra. Coordenadas en unidades (línea base y = 0)."""
    T = {}
    T["."] = ([], [(0, 32)])
    T[","] = ([[(14, 44), (20, 10), (6, -40), (-22, -95)]], [(6, 36)])
    T[":"] = ([], [(0, 32), (0, 380)])
    T[";"] = ([[(14, 44), (20, 10), (6, -40), (-22, -95)]], [(6, 36), (10, 380)])
    T["!"] = ([[(30, 700), (24, 450), (16, 210)]], [(12, 32)])
    T["?"] = ([[(0, 560), (40, 660), (150, 705), (260, 640), (270, 520), (180, 420), (130, 330), (128, 220)]],
              [(128, 32)])
    T["-"] = ([[(0, 300), (90, 306), (190, 300), (240, 304)]], [])
    T["–"] = ([[(0, 290), (150, 296), (300, 292), (440, 296)]], [])
    T["−"] = ([[(0, 300), (120, 305), (250, 300), (330, 303)]], [])
    T["—"] = ([[(0, 290), (250, 297), (500, 291), (800, 296)]], [])
    T["+"] = ([[(0, 300), (150, 305), (330, 300)], [(168, 120), (164, 300), (170, 490)]], [])
    T["="] = ([[(0, 210), (160, 214), (320, 208)], [(4, 390), (160, 396), (324, 390)]], [])
    T["<"] = ([[(330, 520), (160, 410), (0, 310), (170, 210), (330, 100)]], [])
    T[">"] = ([[(0, 520), (170, 410), (330, 310), (160, 210), (0, 100)]], [])
    T["/"] = ([[(0, -60), (180, 330), (360, 740)]], [])
    T["\\"] = ([[(0, 740), (180, 330), (360, -60)]], [])
    T["|"] = ([[(0, 760), (4, 300), (0, -200)]], [])
    T["_"] = ([[(0, -90), (250, -84), (500, -90)]], [])
    T["'"] = ([[(20, 720), (14, 640), (6, 560)]], [])
    T['"'] = ([[(20, 720), (14, 640), (6, 560)], [(120, 720), (114, 640), (106, 560)]], [])
    T["‘"] = ([[(40, 560), (10, 620), (30, 700)]], [(40, 590)])
    T["’"] = ([[(20, 700), (50, 640), (30, 560)]], [(20, 670)])
    T["“"] = ([[(40, 560), (10, 620), (30, 700)], [(140, 560), (110, 620), (130, 700)]], [(40, 590), (140, 590)])
    T["”"] = ([[(20, 700), (50, 640), (30, 560)], [(120, 700), (150, 640), (130, 560)]], [(20, 670), (120, 670)])
    T["~"] = ([[(0, 300), (60, 350), (130, 330), (200, 290), (270, 300), (330, 350)]], [])
    T["^"] = ([[(0, 520), (110, 680), (220, 520)]], [])
    T["`"] = ([[(0, 700), (90, 600)]], [])
    T["°"] = ([[(80, 700), (20, 650), (30, 570), (100, 550), (150, 610), (130, 690), (80, 700)]], [])
    T["·"] = ([], [(0, 300)])
    T["•"] = ([[(30, 300), (55, 325), (30, 350), (5, 325), (30, 300)]], [])
    T["×"] = ([[(0, 110), (150, 280), (300, 450)], [(0, 450), (150, 280), (300, 110)]], [])
    T["…"] = ([], [(0, 32), (180, 32), (360, 32)])
    T["&"] = ([[(520, 0), (330, 210), (150, 430), (130, 600), (220, 690), (300, 610), (240, 460),
                (60, 300), (20, 120), (130, 10), (300, 60), (450, 300)]], [])
    T["$"] = None  # se compone con la S
    T["«"] = ([[(130, 470), (20, 300), (130, 130)], [(280, 470), (170, 300), (280, 130)]], [])
    T["»"] = ([[(0, 470), (110, 300), (0, 130)], [(150, 470), (260, 300), (150, 130)]], [])
    return T


ACENTOS = {
    "agudo": [[(0, 0), (60, 55), (130, 120)]],
    "grave": [[(130, 120), (70, 55), (0, 0)]],
    "tilde": [[(0, 20), (50, 70), (120, 50), (190, 20), (250, 40), (300, 90)]],
    "circ": [[(0, 0), (90, 110), (180, 0)]],
}


def glifo_acento(nombre, pluma):
    if nombre == "dier":
        return glifo_trazos([], pluma, [(0, 0), (150, 0)])
    return glifo_trazos(ACENTOS[nombre], pluma)


# --------------------------------------------------------------- delimitadores estirados
# Para paréntesis, corchetes, llaves, barras y la raíz altos: se estira el ESQUELETO y se vuelve
# a trazar con la misma pluma, así el trazo no engorda (lo que sí pasa si se estira el glifo).
ESTIRABLES = "()[]{}|‖⌈⌉⌊⌋⟨⟩√"
FACTORES = [1.2 ** k for k in range(1, 11)]        # alto: ×1,2 … ×6,2
ESTIRADO_BASE = 0xF000                               # código = F000 + 16·índice + k


def rasterizar(g, margen=20):
    """Contornos del glifo -> máscara en píxeles de trabajo (y el origen en unidades)."""
    x0, y0, x1, y1 = g.caja()
    ox, oy = x0 - margen, y1 + margen
    W = int((x1 - x0 + 2 * margen) * R) + 3
    H = int((y1 - y0 + 2 * margen) * R) + 3
    polis = []
    for ini, segs in g.c:
        pts, cur = [ini], ini
        for s in segs:
            if s[0] == "L":
                pts.append(s[1])
            else:
                p0, p1, p2, p3 = (np.array(q, float) for q in (cur, s[1], s[2], s[3]))
                for t in np.linspace(0, 1, 12)[1:]:
                    pts.append(tuple((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1
                                     + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3))
            cur = s[-1]
        polis.append(np.array([[(x - ox) * R * 8, (oy - y) * R * 8] for x, y in pts], np.int32))
    img = np.zeros((H, W), np.uint8)
    cv2.fillPoly(img, polis, 1, cv2.LINE_8, shift=3)
    return img.astype(bool), ox, oy


# zonas (alto relativo, 0 = abajo) que NO se estiran: las puntas de los corchetes, el pico de
# las llaves y la «v» de la raíz conservan su forma; se alarga sólo el tramo recto
ZONAS_FIJAS = {
    "[": [(0, .16), (.84, 1)], "]": [(0, .16), (.84, 1)],
    "⌈": [(.84, 1)], "⌉": [(.84, 1)], "⌊": [(0, .16)], "⌋": [(0, .16)],
    "{": [(0, .12), (.38, .62), (.88, 1)], "}": [(0, .12), (.38, .62), (.88, 1)],
    "√": [(0, .5)],
}


def estirar(g, fx, fy, pluma, fijas=()):
    m, ox, oy = rasterizar(g)
    esq = podar(skeletonize(m), int(26 * R))
    ys, xs = np.nonzero(esq)
    X, Y = ox + xs / R, oy - ys / R
    cx, cy = (X.min() + X.max()) / 2, (Y.min() + Y.max()) / 2
    y0, h = Y.min(), Y.max() - Y.min()
    # escala vertical por tramos: fx en las zonas fijas, lo que falte en el resto
    K = sum(b - a for a, b in fijas)
    sr = (fy - fx * K) / (1 - K)
    u = np.linspace(0, 1, 401)
    esc = np.full_like(u, sr)
    for a, b in fijas:
        esc[(u >= a) & (u <= b)] = fx
    acum = np.concatenate([[0], np.cumsum((esc[1:] + esc[:-1]) / 2 * np.diff(u))])
    Y2 = y0 + h * np.interp((Y - y0) / h, u, acum)
    Y2 += cy - (Y2.min() + Y2.max()) / 2
    X2 = cx + (X - cx) * fx
    marg = 10
    nox, noy = X2.min() - marg, Y2.max() + marg
    W = int((X2.max() - nox + marg) * R) + 3
    H = int((noy - Y2.min() + marg) * R) + 3
    img = np.zeros((H, W), np.uint8)
    P = np.stack([(X2 - nox) * R * 8, (noy - Y2) * R * 8], 1).round().astype(np.int32)
    indice = {(y, x): i for i, (y, x) in enumerate(zip(ys, xs))}
    for i, (y, x) in enumerate(zip(ys, xs)):
        for dy, dx in ((0, 1), (1, -1), (1, 0), (1, 1)):
            j = indice.get((y + dy, x + dx))
            if j is not None:
                cv2.line(img, tuple(map(int, P[i])), tuple(map(int, P[j])), 1, 1, cv2.LINE_8, shift=3)
    return glifo_de_esqueleto(skeletonize(img > 0), 0, pluma, nox, noy)


def estirados(glifos, pluma):
    """{código: (carácter base, k, Glifo)} con los delimitadores estirados."""
    out = {}
    for i, ch in enumerate(ESTIRABLES):
        if ch not in glifos:
            continue
        for k, F in enumerate(FACTORES, 1):
            fx = 1.0 if ch in "|‖" else min(1.25 if ch == "√" else 1.35, math.sqrt(F))
            out[ESTIRADO_BASE + 16 * i + k] = (ch, k, estirar(glifos[ch], fx, F, pluma,
                                                             ZONAS_FIJAS.get(ch, ())))
    return out


# --------------------------------------------------------------- ensamblar la fuente
def construir(oscuro, pluma, inclinacion=0.0):
    glifos = {}
    base_sin_punto = {}
    for ch in CAJAS:
        sin, con = glifo_muestra(oscuro, ch, pluma)
        glifos[ch] = con
        base_sin_punto[ch] = sin
    for ch, v in trazos_sinteticos().items():
        if v is None:
            continue
        tr, pts = v
        g = glifo_trazos(tr, pluma, pts)
        abajo = None
        if ch in ".,;:!?…":
            abajo = None
        glifos[ch] = colocar(g, abajo=abajo) if abajo is not None else colocar(g, abajo=g.caja()[1])
    # ¿ ¡ son el ? y el ! girados
    for a, b in (("¿", "?"), ("¡", "!")):
        g = glifos[b]
        x0, y0, x1, y1 = g.caja()
        glifos[a] = colocar(g.rotar180((x0 + x1) / 2, (y0 + y1) / 2), abajo=-230)
    # $ = S pequeña + barra
    s = glifos["S"].escalar(0.82)
    x0, y0, x1, y1 = s.caja()
    barra = glifo_trazos([[((x0 + x1) / 2 + 10, y1 + 70), ((x0 + x1) / 2, y0 - 70)]], pluma)
    glifos["$"] = colocar(s + barra, abajo=-70)
    # i sin punto y j sin punto para los acentos
    glifos["ı"] = base_sin_punto["i"]
    # segunda hoja: símbolos matemáticos, puntuación y letras alternativas
    import muestra2
    variantes = muestra2.construir2(pluma, glifos)
    for ch, tr in muestra2.trazos_extra().items():
        g = glifo_trazos(tr, pluma)
        glifos[ch] = colocar(g, abajo=g.caja()[1])
    # letras acentuadas
    acentuadas = {"á": ("a", "agudo"), "é": ("e", "agudo"), "í": ("ı", "agudo"), "ó": ("o", "agudo"),
                  "ú": ("u", "agudo"), "ü": ("u", "dier"), "ñ": ("n", "tilde"), "à": ("a", "grave"),
                  "è": ("e", "grave"), "Á": ("A", "agudo"), "É": ("E", "agudo"), "Í": ("I", "agudo"),
                  "Ó": ("O", "agudo"), "Ú": ("U", "agudo"), "Ü": ("U", "dier"), "Ñ": ("N", "tilde"),
                  "ç": ("c", None), "â": ("a", "circ"), "ê": ("e", "circ")}
    def acentuar(g, base, ac):
        x0, y0, x1, y1 = g.caja()
        a = glifo_acento(ac, pluma)
        ax0, ay0, ax1, ay1 = a.caja()
        cx = (x0 + x1) / 2 + (25 if ac in ("agudo", "grave") else 0)
        y = (XH + 95) if base.islower() or base == "ı" else (y1 + 70)
        return g + a.mover(cx - (ax0 + ax1) / 2, y - ay0)

    for ch, (base, ac) in acentuadas.items():
        if ac is None:
            continue
        glifos[ch] = acentuar(glifos[base], base, ac)
        if base in variantes:          # la letra de la segunda hoja, acentuada
            variantes[ch] = [acentuar(variantes[base][-1], base, ac)]
    # variantes deformadas: el mismo carácter nunca sale dos veces idéntico
    import random
    for ch, g in glifos.items():
        if ch in " ":
            continue
        rng = random.Random(ord(ch) * 7919 + 17)
        extra = [muestra2.deformar(g, rng) for _ in range(2)]
        if ch in variantes and ch.isalpha():
            extra.append(muestra2.deformar(variantes[ch][0], rng))
        variantes[ch] = variantes.get(ch, []) + extra
    altos = estirados(glifos, pluma)
    if inclinacion:
        glifos = {k: v.inclinar(inclinacion) for k, v in glifos.items()}
        variantes = {k: [v.inclinar(inclinacion) for v in vs] for k, vs in variantes.items()}
        altos = {c: (ch, k, g.inclinar(inclinacion)) for c, (ch, k, g) in altos.items()}
    return glifos, variantes, altos


def nombre_glifo(cp):
    return f"uni{cp:04X}" if cp <= 0xFFFF else f"u{cp:05X}"


PUA = 0xE000


def tabla_variantes(variantes):
    """{código: [códigos de uso privado de sus variantes]}, igual en los cuatro estilos."""
    tabla, sig = {}, PUA
    for ch in sorted(variantes, key=ord):
        tabla[ord(ch)] = list(range(sig, sig + len(variantes[ch])))
        sig += len(variantes[ch])
    return tabla


def escribir_lua(tabla, ruta):
    with open(ruta, "w") as f:
        f.write("-- Variantes de cada carácter de Letra Kevin (códigos de uso privado).\n"
                "-- Las genera construir_fuente.py; mismo ancho de avance que el original.\n"
                "return {\n")
        for cp, alts in tabla.items():
            f.write(f"  [{cp}] = {{{', '.join(map(str, alts))}}},\n")
        f.write("}\n")


def guardar(glifos, ruta, familia, estilo, pluma, variantes=None, altos=None):
    variantes = variantes or {}
    altos = altos or {}
    tabla = tabla_variantes(variantes)
    orden = [".notdef", "space"]
    cmap = {32: "space", 160: "space"}
    for ch in glifos:
        n = nombre_glifo(ord(ch))
        orden.append(n)
        cmap[ord(ch)] = n
    # «uni0061.alt1»: con el nombre base, el PDF sabe que la variante es una «a» (texto copiable)
    nombre_var = {a: f"{nombre_glifo(cp)}.alt{i + 1}"
                  for cp, alts in tabla.items() for i, a in enumerate(alts)}
    for cp, alts in tabla.items():
        for a in alts:
            orden.append(nombre_var[a])
            cmap[a] = nombre_var[a]
    nombre_alto = {c: f"{nombre_glifo(ord(ch))}.v{k}" for c, (ch, k, _) in altos.items()}
    for c in altos:
        orden.append(nombre_alto[c])
        cmap[c] = nombre_alto[c]
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(orden)
    fb.setupCharacterMap(cmap)
    tt = {}
    hm = {}
    # .notdef: rectángulo
    p = TTGlyphPen(None)
    p.moveTo((50, 0)); p.lineTo((50, 700)); p.lineTo((450, 700)); p.lineTo((450, 0)); p.closePath()
    p.moveTo((100, 50)); p.lineTo((400, 50)); p.lineTo((400, 650)); p.lineTo((100, 650)); p.closePath()
    tt[".notdef"] = p.glyph()
    hm[".notdef"] = (500, 50)
    tt["space"] = TTGlyphPen(None).glyph()
    hm["space"] = (290, 0)
    def pluma_tt(g):
        if g.area_firmada() > 0:      # TrueType: contornos exteriores en sentido horario
            g = g.invertir_sentido()
        tp = TTGlyphPen(None)
        g.dibujar(Cu2QuPen(tp, max_err=1.0, reverse_direction=False))
        return tp.glyph()

    for ch, g in glifos.items():
        n = nombre_glifo(ord(ch))
        x0, y0, x1, y1 = g.caja()
        w = x1 - x0
        ancho = int(round(w + 2 * LSB))
        if ch in ".,;:":
            ancho = int(round(w + 1.4 * LSB))
        izq = (ancho - w) / 2
        tt[n] = pluma_tt(g.mover(izq - x0, 0))
        hm[n] = (ancho, int(round(izq)))
        # variantes: mismo avance, tinta centrada donde estaba la del original
        for gv, cp in zip(variantes.get(ch, []), tabla.get(ord(ch), [])):
            vx0, vy0, vx1, vy1 = gv.caja()
            wv = vx1 - vx0
            if wv > w + 50:
                gv = gv.transformar(lambda p, k=(w + 50) / wv, c=vx0: (c + (p[0] - c) * k, p[1]))
                wv = w + 50
            iz = izq + (w - wv) / 2
            nv = nombre_var[cp]
            tt[nv] = pluma_tt(gv.mover(iz - vx0, 0))
            hm[nv] = (ancho, int(round(iz)))
    for c, (ch, k, g) in altos.items():
        x0, y0, x1, y1 = g.caja()
        ancho = int(round(x1 - x0 + 2 * LSB))
        tt[nombre_alto[c]] = pluma_tt(g.mover(LSB - x0, 0))
        hm[nombre_alto[c]] = (ancho, LSB)
    fb.setupGlyf(tt)
    fb.setupHorizontalMetrics(hm)
    fb.setupHorizontalHeader(ascent=950, descent=-300, lineGap=0)
    nombre_ps = (familia + "-" + estilo).replace(" ", "")
    fb.setupNameTable({"familyName": familia, "styleName": estilo,
                       "uniqueFontIdentifier": nombre_ps, "fullName": f"{familia} {estilo}",
                       "psName": nombre_ps, "version": "Version 1.000",
                       "copyright": "Letra manuscrita de Kevin, digitalizada para uso personal"})
    negrita = "Bold" in estilo
    italica = "Italic" in estilo
    fs = (0x20 if negrita else 0) | (0x01 if italica else 0) or 0x40
    fb.setupOS2(version=4, sTypoAscender=ASC + 70, sTypoDescender=DESC - 25, sTypoLineGap=200,
                usWinAscent=950, usWinDescent=300, sxHeight=XH, sCapHeight=CAP,
                usWeightClass=700 if negrita else 400, fsSelection=fs | 0x80,
                achVendID="KEVN")
    fb.setupPost(italicAngle=-12 if italica else 0, underlinePosition=-120, underlineThickness=int(pluma))
    fb.setupHead(unitsPerEm=UPM, macStyle=(1 if negrita else 0) | (2 if italica else 0))
    fb.save(ruta)


def hoja_de_prueba(ruta_ttf, ruta_png, texto):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(ruta_ttf, 64)
    lineas = texto.split("\n")
    img = Image.new("L", (2400, 110 * len(lineas) + 40), 255)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lineas):
        d.text((30, 20 + 110 * i), l, font=f, fill=0)
    img.save(ruta_png)


PRUEBA = """ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz 0123456789
áéíóú ñ Ñ ü ¿Qué pasa? ¡Bien! (a+b)=c; [x] {y} 5% #3 @ * & $
Planteamiento del problema 1: si Q contiene a P, entonces
L(f,P) <= L(f,Q) y U(f,P) >= U(f,Q). Demostración: sea m_k = inf f.
La función de Dirichlet no es integrable — «sumas» de Darboux…
≤ ≥ ≠ ≈ ≡ ∈ ⊂ ⊆ ⊃ ⊇ ∩ ∪ ± × · ∘ → ⇒ ⇐ ⇔ ↦ ∀ ∃ ∅ ∞ ■ √ ∫ ∑ ∏ ⌈x⌉ ✓ f′
α β γ δ ε η π ρ φ ℓ Γ Δ Σ Π ℝ ℚ ℕ ℤ ℂ ℒ 𝒰 ℛ ‖x‖ |x| ⟨u,v⟩"""


if __name__ == "__main__":
    muestra, salida = sys.argv[1], sys.argv[2]
    os.makedirs(salida, exist_ok=True)
    oscuro = mapa_oscuridad(muestra)
    # «Letra Kevin»: pluma de 60 unidades, para usar la letra sola (sin negrita: una sola pluma).
    # «Letra Kevin Trazo»: el mismo esqueleto con una pluma fina (PLUMA_FINA); el documento le
    # añade un trazo de ancho fijo en el PDF, así el grosor es el mismo a cualquier tamaño.
    variantes = [("Letra Kevin", "Regular", 60, 0.0), ("Letra Kevin", "Italic", 60, 11.0),
                 ("Letra Kevin Trazo", "Regular", PLUMA_FINA, 0.0),
                 ("Letra Kevin Trazo", "Italic", PLUMA_FINA, 11.0)]
    if "--prueba" in sys.argv:
        variantes = variantes[:1]
    for familia, estilo, pluma, inc in variantes:
        glifos, alternos, altos = construir(oscuro, pluma, inc)
        ruta = os.path.join(salida, f"{familia.replace(' ', '')}-{estilo.replace(' ', '')}.ttf")
        guardar(glifos, ruta, familia, estilo, pluma, alternos, altos)
        if (familia, estilo) == ("Letra Kevin", "Regular"):
            escribir_lua(tabla_variantes(alternos), os.path.join(salida, "variantes_kevin.lua"))
        print("escrita", ruta, len(glifos), "glifos +", sum(map(len, alternos.values())), "variantes +", len(altos), "estirados")
    hoja_de_prueba(os.path.join(salida, "LetraKevin-Regular.ttf"),
                   os.path.join(salida, "prueba.png"), PRUEBA)
