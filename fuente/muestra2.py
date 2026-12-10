"""Glifos de la segunda hoja manuscrita (muestra_simbolos.jpg, recortada por
segmentar_simbolos.py en mascaras2/) y variantes para que la letra no se repita.

- Cada símbolo se escala según su clase (relación centrada en el eje matemático,
  operador grande, griega con o sin ascendente/descendente, flecha por ancho...) y
  se vuelve a trazar con el mismo bolígrafo que el resto de la fuente.
- Las letras de la segunda hoja quedan como variantes de las de la primera.
- `deformar` hace variantes suaves (giro de 1-2 grados, ±3 % de escala y una
  ondulación de ~1 % del cuerpo) de cualquier glifo: el mismo carácter escrito dos
  veces nunca sale idéntico.
"""
import json
import math
import os

import cv2
import numpy as np

import construir_fuente as cf
from construir_fuente import (Glifo, LSB, R, XH, DESC, CAP, colocar, esqueleto_de,
                              glifo_de_esqueleto, glifo_punto, glifo_trazos, vectorizar)

AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = os.path.join(AQUI, "mascaras2")
EJE = 265          # eje matemático (centro de + - = < >) en unidades de fuente

# clase: ('b', alto, y_abajo) | ('c', alto, y_centro) | ('w', ancho, y_centro); maxw opcional
B = lambda alto, abajo, maxw=900: ("b", alto, abajo, maxw)
C = lambda alto, centro=EJE, maxw=900: ("c", alto, centro, maxw)
W = lambda ancho, centro=EJE: ("w", ancho, centro, 2000)

CLASES = {
    # relaciones y operadores binarios
    "≤": C(500), "≤2": C(500), "≥": C(500), "∈": C(440), "⊂": C(440), "⊃": C(440),
    "⊆": C(540), "⊇": C(540), "≈": W(520), "≡": W(500), "≅": W(520), "=": W(470),
    "+": C(500), "−": W(470), "±": C(580), "∓": C(580), "×": C(400), "∗": C(360, EJE + 70),
    "∘": C(250), "∩": B(480, 10), "∪": B(480, 10), "∨": B(470, 10), "∧": B(470, 10),
    "⊻": B(540, -40),
    # flechas
    "→": W(820), "→2": W(820), "↦": W(820), "↦2": W(820), "⇒": W(860), "⇒2": W(860),
    "⇐": W(860), "⇔": W(1000), "↔": W(1000), "↓": B(760, -120),
    "∞": W(760, 250), "∞2": W(760, 250),
    # barras y paréntesis (variantes de los de la primera hoja)
    "/": B(900, -170), "(": B(940, -210), ")": B(940, -210), "[": B(940, -210),
    "]": B(940, -210), "{": B(940, -210), "{2": B(940, -210), "}": B(940, -210),
    "√": B(950, -215),
    # griegas
    "Σ": B(CAP, 0), "Σ2": B(CAP, 0), "Σs": B(CAP, 0), "Π": B(CAP, 0), "Π2": B(CAP, 0),
    "Γ": B(CAP, 0), "Δ": B(CAP, 0), "Δ2": B(CAP, 0),
    "α": B(XH, 0, 640), "ε": B(XH, 0), "ε2": B(XH, 0), "π": B(XH, 0, 640),
    "β": B(965, -235), "φ": B(965, -235), "γ": B(705, -235), "η": B(705, -235),
    "ρ": B(705, -235), "δ": B(730, 0), "δ2": B(730, 0), "ℓ": B(730, 0),
    # integrales y operadores grandes (tamaño de texto; en display se agrandan)
    "∫": C(1000), "∫2": C(1000), "∬": C(1000), "∬2": C(1000), "∭": C(1000), "∭2": C(1000),
    # conjuntos, lógica, letras especiales
    "ℚ": B(760, -60), "ℝ": B(CAP, 0), "ℤ": B(CAP, 0), "ℕ": B(CAP, 0), "𝕀": B(CAP, 0),
    "ℂ": B(CAP, 0), "ℛ": B(720, 0), "ℒ": B(720, 0), "𝒰": B(720, 0), "∀": B(CAP, 0),
    "∃": B(CAP, 0), "∅": B(780, -40),
}
RELLENO = {"■": B(440, 0)}           # se vectoriza la mancha, sin esqueleto
# operadores grandes: el mismo trazo que la letra griega, centrado en el eje
OPERADORES = {"∑": ("Σ", C(820)), "∏": ("Π", C(820))}
# carácter Unicode de cada clave (las claves con «2» o «s» son segundas versiones)
UNICODE = {"≤2": None, "→2": None, "↦2": None, "⇒2": None, "∞2": None, "{2": None,
           "Σ2": None, "Σs": None, "Π2": None, "Δ2": None, "ε2": None, "δ2": None,
           "∫2": None, "∬2": None, "∭2": None}
# primera opción -> variantes (segunda versión del mismo símbolo en la hoja)
DUPLICADOS = {"≤": ["≤2"], "→": ["→2"], "↦": ["↦2"], "⇒": ["⇒2"], "∞": ["∞2"],
              "{": ["{2"], "Σ": ["Σ2", "Σs"], "Π": ["Π2"], "Δ": ["Δ2"], "ε": ["ε2"],
              "δ": ["δ2"], "∫": ["∫2"], "∬": ["∬2"], "∭": ["∭2"]}
# en estos la segunda versión es la principal (más limpia en la foto)
PRINCIPAL = {"Δ": "Δ2", "∭": "∭2", "∫": "∫2", "ε": "ε2", "δ": "δ2"}
# trazos que el esqueleto deforma (la ε chica) o que se leen como otro signo (la δ chica
# parece un 8): no se usan ni como variante
DESCARTADOS = {"ε", "δ"}
# letras de la segunda hoja que al recortarlas o vectorizarlas se leen como otra
# (la n parece r, la u parece a, la m parece n...): no se usan como variante
LETRAS_DESCARTADAS = set("Qgimnu")
# piezas legítimas pequeñas: no se borran como manchas
CON_PUNTOS = set(";:·ij±∓÷")


def _indice():
    return json.load(open(os.path.join(CARPETA, "indice.json")))


def mascara2(clave, indice):
    m = cv2.imread(os.path.join(CARPETA, indice[clave]["archivo"]), cv2.IMREAD_GRAYSCALE) > 127
    m = m.astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 2 and clave not in CON_PUNTOS:
        areas = st[1:, 4]
        mayor = areas.max()
        umbral = 0.07 * mayor
        if clave in ("∈", "→2"):
            umbral = 0.5 * mayor           # una sola pieza: fuera la coma pegada
        limpio = np.zeros_like(m)
        for i in range(1, n):
            if st[i, 4] >= umbral:
                limpio[lab == i] = 1
        m = limpio
    return cf.recortar(m)


def _escala(m, clase):
    tipo, v, _, maxw = clase
    h, w = m.shape
    if tipo == "w":
        return v / w, v / w
    s = v / h
    return (s if w * s <= maxw else maxw / w), s


def _colocar(g, clase):
    tipo, _, ancla, _ = clase
    if tipo == "b":
        return colocar(g, abajo=ancla)
    x0, y0, x1, y1 = g.caja()
    return g.mover(LSB - x0, ancla - (y0 + y1) / 2)


def glifo_mascara(m, clase, pluma):
    sx, sy = _escala(m, clase)
    esq, pe = esqueleto_de(m, sx, sy)
    return _colocar(glifo_de_esqueleto(esq, pe, pluma, 0, 0), clase)


def glifo_relleno(m, clase, k=1.0):
    """Mancha vectorizada tal cual (cuadrito, puntos)."""
    sx, sy = _escala(m, clase)
    sx, sy = sx * k, sy * k
    h, w = m.shape
    nw, nh = max(2, int(round(w * sx * R))), max(2, int(round(h * sy * R)))
    mm = cv2.resize(m.astype(np.float32), (nw, nh), interpolation=cv2.INTER_AREA)
    tinta = cv2.GaussianBlur(np.pad(mm, 8), (0, 0), 1.0) > 0.5
    g = Glifo.desde_pixeles(vectorizar(tinta), -8 / R, 8 / R)
    return _colocar(g, clase)


def _piezas_punto_coma(indice):
    """Separa el «;» manuscrito en el punto (arriba) y la colita (abajo)."""
    m = mascara2(";", indice)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    orden = sorted(range(1, n), key=lambda i: st[i, 1])
    punto = cf.recortar((lab == orden[0]).astype(np.uint8))
    cola = np.zeros_like(m)
    for i in orden[1:]:
        cola[lab == i] = 1
    return punto, cf.recortar(cola)


def _punto(punto_m, pluma, cy):
    d = 1.45 * pluma
    g = glifo_relleno(punto_m, ("c", d, cy, 2000))
    return g


def letra_muestra2(m, ch, pluma):
    """Letra de la segunda hoja con las mismas clases que las de la primera."""
    if ch in "ij":
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        orden = sorted(range(1, n), key=lambda i: st[i, 1])
        cuerpo = np.zeros_like(m)
        for i in orden[1:]:
            cuerpo[lab == i] = 1
        cuerpo = cf.recortar(cuerpo)
        alto = XH if ch == "i" else XH - DESC
        s = alto / cuerpo.shape[0]
        esq, pe = esqueleto_de(cuerpo, s, s)
        g = colocar(glifo_de_esqueleto(esq, pe, pluma, 0, 0), arriba=XH)
        x0, _, x1, _ = g.caja()
        cx = x1 - 0.32 * (x1 - x0) if ch == "j" else (x0 + x1) / 2 + 10
        return g + glifo_punto(pluma, cx, XH + 175, 1.15)
    h, w = m.shape
    if ch in cf.MAYUS:
        alto = {"Q": 760, "J": 720}.get(ch, CAP)
        abajo = {"Q": -60, "J": -15}.get(ch, 0)
        maxw = 860
    elif ch in cf.XLET:
        alto, abajo, maxw = XH, 0, 760
    elif ch in cf.ASCEN:
        alto, abajo, maxw = cf.ASCEN[ch], 0, 640
    else:  # gpqy
        alto, abajo, maxw = XH - DESC, DESC, 640
    return glifo_mascara(m, ("b", alto, abajo, maxw), pluma)


def construir2(pluma, glifos):
    """Añade a `glifos` los símbolos de la segunda hoja; devuelve las variantes
    manuscritas {carácter: [Glifo, ...]} (segundas versiones y letras de la hoja 2)."""
    indice = _indice()
    variantes = {}
    hechos = {}
    for clave, clase in CLASES.items():
        if clave not in indice:
            continue
        hechos[clave] = glifo_mascara(mascara2(clave, indice), clase, pluma)
    for clave, clase in RELLENO.items():
        hechos[clave] = glifo_relleno(mascara2(clave, indice), clase)
    # principales y variantes
    for clave, g in hechos.items():
        if clave in UNICODE:
            continue
        principal = PRINCIPAL.get(clave, clave)
        otros = [clave] + DUPLICADOS.get(clave, [])
        if clave in "()[]{}" and clave in glifos:
            # paréntesis: los de la primera hoja siguen siendo los principales
            principal = None
        else:
            glifos[clave] = hechos[principal]
        otros = [o for o in otros if o != principal and o in hechos and o not in DESCARTADOS]
        if otros:
            variantes[clave] = [hechos[o] for o in otros]
    for ch, (base, clase) in OPERADORES.items():
        m = mascara2(base, indice)
        glifos[ch] = glifo_mascara(m, clase, pluma)
        if base in DUPLICADOS:
            variantes[ch] = [glifo_mascara(mascara2(o, indice), clase, pluma)
                             for o in DUPLICADOS[base] if o != "Σs"]
    # mismos glifos con otro código
    for a, b in (("ϵ", "ε"), ("∆", "Δ"), ("ϕ", "φ"), ("⋅", "·"), ("∣", "|")):
        if b in glifos:
            glifos[a] = glifos[b]
            if b in variantes:
                variantes[a] = variantes[b]
    # puntuación con el «;» manuscrito
    punto, cola = _piezas_punto_coma(indice)
    pt0 = _punto(punto, pluma, 0.72 * pluma)
    coma = glifo_mascara(cola, ("b", 150, -100, 200), pluma)
    x0, y0, x1, y1 = coma.caja()
    glifos["."] = pt0
    glifos[","] = coma
    alto_dos = 380
    glifos[":"] = pt0 + _punto(punto, pluma, alto_dos)
    p_arriba = _punto(punto, pluma, alto_dos)
    px0, _, px1, _ = p_arriba.caja()
    glifos[";"] = coma + p_arriba.mover((x0 + x1) / 2 + 12 - (px0 + px1) / 2, 0)
    glifos["·"] = _punto(punto, pluma, EJE)
    glifos["⋅"] = glifos["·"]
    glifos["…"] = pt0 + pt0.mover(180, 0) + pt0.mover(360, 0)
    p_eje = glifos["·"]
    glifos["⋯"] = p_eje + p_eje.mover(170, 0) + p_eje.mover(340, 0)
    # guiones con el «−» manuscrito
    menos = mascara2("−", indice)
    glifos["-"] = glifo_mascara(menos, W(240, 300), pluma)
    glifos["–"] = glifo_mascara(menos, W(440, 290), pluma)
    glifos["—"] = glifo_mascara(menos, W(800, 290), pluma)
    # letras de la segunda hoja: variantes de las de la primera
    for ch in cf.MAYUS + "abcdefghijklmnopqrstuvwxyz":
        if ch in indice and ch not in LETRAS_DESCARTADAS:
            variantes.setdefault(ch, []).append(letra_muestra2(mascara2(ch, indice), ch, pluma))
    # compuestos
    igual, barra = glifos["="], glifos["/"]
    ix0, iy0, ix1, iy1 = igual.caja()
    bx0, by0, bx1, by1 = barra.caja()
    k = 600 / (by1 - by0)
    b2 = barra.escalar(k)
    bx0, by0, bx1, by1 = b2.caja()
    glifos["≠"] = igual + b2.mover((ix0 + ix1) / 2 - (bx0 + bx1) / 2, EJE - (by0 + by1) / 2)
    return variantes


def trazos_extra():
    """Signos que tampoco están en la segunda hoja: se trazan con el mismo bolígrafo."""
    T = {}
    T["⌈"] = [[(150, 742), (60, 744), (8, 738), (6, 300), (2, -200)]]
    T["⌉"] = [[(0, 742), (90, 744), (142, 738), (146, 300), (150, -200)]]
    T["⌊"] = [[(6, 742), (4, 300), (2, -196), (60, -200), (150, -198)]]
    T["⌋"] = [[(146, 742), (148, 300), (150, -196), (90, -200), (0, -198)]]
    T["✓"] = [[(0, 300), (70, 200), (140, 70), (250, 330), (430, 680)]]
    T["′"] = [[(170, 610), (125, 420), (60, 200)]]
    T["″"] = [[(150, 600), (115, 400), (70, 150)], [(270, 600), (235, 400), (190, 150)]]
    T["‖"] = [[(0, 760), (4, 300), (0, -200)], [(130, 760), (128, 300), (132, -200)]]
    T["⟨"] = [[(200, 740), (90, 400), (4, 265), (90, 130), (200, -200)]]
    T["⟩"] = [[(0, 740), (110, 400), (196, 265), (110, 130), (0, -200)]]
    T["∖"] = [[(0, 700), (160, 330), (330, -60)]]
    T["¬"] = [[(0, 330), (200, 334), (400, 330), (402, 150)]]
    T["∂"] = [[(80, 600), (200, 690), (330, 620), (360, 400), (300, 120), (180, 0), (60, 40),
               (40, 180), (150, 290), (290, 260), (350, 200)]]
    return T


def deformar(g, rng, amp=10.0):
    """Variante suave del glifo: giro, escala y una ondulación lenta."""
    x0, y0, x1, y1 = g.caja()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ang = math.radians(rng.uniform(-2.0, 2.0))
    ca, sa = math.cos(ang), math.sin(ang)
    kx, ky = rng.uniform(0.965, 1.03), rng.uniform(0.97, 1.03)
    f1, f2 = rng.uniform(0.004, 0.010), rng.uniform(0.004, 0.010)
    p1, p2 = rng.uniform(0, 2 * math.pi), rng.uniform(0, 2 * math.pi)
    a1, a2 = rng.uniform(0.5, 1) * amp, rng.uniform(0.5, 1) * amp
    dy = rng.uniform(-6, 6)

    def f(p):
        x, y = (p[0] - cx) * kx, (p[1] - cy) * ky
        x, y = x * ca - y * sa, x * sa + y * ca
        x += a1 * math.sin(f1 * y + p1)
        y += a2 * math.sin(f2 * x + p2)
        return (cx + x, cy + y + dy)
    return g.transformar(f)
