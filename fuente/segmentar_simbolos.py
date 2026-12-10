"""Recorta los símbolos de la segunda hoja manuscrita (muestra_simbolos.jpg).

Cada entrada de M dice dónde está el símbolo: el número de un grupo de tinta
(mascaras2/grupos.json, hallado por componentes conexas) o una caja a mano en
píxeles de la foto. 'l'/'r'/'t'/'b' quitan el «;» pegado (se queda con el lado
tras el mayor hueco); 'recortar' corta los trazos que salen de la caja.
Escribe una máscara PNG por símbolo en mascaras2/ y el índice mascaras2/indice.json.
"""
import json, os, sys
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construir_fuente import mapa_oscuridad
from skimage.filters import apply_hysteresis_threshold
CL = {c['id']: c['box'] for c in json.load(open(os.path.join(AQUI, 'mascaras2', 'grupos.json')))}
# 'r'/'l'/'t'/'b': quedarse con el lado tras el mayor hueco (quita el ';' pegado)
M = {
 # fila 1-2
 '≤': ('box', [712, 522, 797, 636]), '∈': ('box', [826, 525, 893, 632], 'recortar'), '■': 16, 'ε': 17, '∫': 6, '{': 4,
 '≤2': 12, '≥': 13, '≈': 23, 'δ': 21, 'Δ': 11,
 '∬': 25, '∭': 26, '↦': 36, 'ℚ': 28, 'ℝ': 33, 'ℤ': (35, 'b'), 'ℕ': 29, '𝕀': 31, 'ℂ': 32,
 # mayúsculas
 'A': 44, 'B': 45, 'C': 54, 'D': 56, 'E': 57, 'F': 55, 'G': 58, 'H': 52, 'I': 53, 'J': 49, 'K': 46,
 'L': 50, 'M': 51, 'N': 47, 'O': 72, 'P': 73, 'Q': (70, 'b'), 'R': 80, 'S': ('box', [1015, 1090, 1110, 1200]), 'T': 81,
 'U': (63, 'bl'), 'V': (75, 'r'), 'W': 76, 'X': 79, 'Y': 74, 'Z': 82,
 # minúsculas
 'a': 105, 'b': 98, 'c': 111, 'd': (104, 'r'), 'e': 117, 'f': ('box', [918, 1290, 990, 1405]), 'g': ('box', [1038, 1322, 1103, 1490], 'recortar'), 'h': 99,
 'i': 101, 'j': 100, 'k': 102, 'l': 106, 'm': ('box', [1795, 1355, 1892, 1440]), 'n': (126, 'l'), 'o': 122, 'p': 124,
 'q': 116, 'r': 125, 's': 118, 't': 103, 'u': 134, 'v': 135, 'w': 138, 'x': 139, 'y': 140, 'z': (109, 'b'),
 # griegas y otros
 'Σ': 145, 'Π': 147, '∞': 161, '+': 157, '−': 163, 'π': 158, '∅': 150, 'Γ': 146, 'Δ2': 148,
 'α': 171, 'β': 169, 'γ': (167, 'b'), 'δ2': 172, 'η': 185, 'ρ': 176, 'ε2': 175, 'φ': 173, 'ℓ': 170,
 '→': 206, '↓': 203, '⇐': 207, '⇒': 201, '∞2': 197, 'Σs': 196, 'Σ2': 192, 'Π2': 194, '∫2': 193,
 '∨': 221, '∧': 220, '→2': (218, 'r'), '⇒2': 213, '⇔': ('box', [1860, 2462, 2080, 2549], 'recortar'), '↔': ('box', [1555, 2450, 1775, 2535]), '⊻': ('box', [2180, 2435, 2275, 2540]),
 '∘': 233, '≡': 230, '⊂': (225, 'b'), '⊆': 226, '⊃': 227, '⊇': 229,
 '∓': 235, '±': 238, '∗': 244, '×': 247, '·': 249,
 '=': 270, '≅': 263, '∩': 264, '∪': 261, '(': 255, '[': 253, '{2': ('box', [2250, 2815, 2335, 2970], 'recortar'), '}': ('box', [2425, 2815, 2500, 2972], 'recortar'), ')': ('box', [1790, 2835, 1845, 2965]), ']': ('box', [2070, 2830, 2135, 2960]), '√': ('box', [1240, 2830, 1302, 2985], 'recortar'), ':': ('box', [2725, 3100, 2775, 3215]), ';': 15,
 'ℛ': 275, 'ℒ': 277, '∬2': 278, '∭2': 279, '∀': 280, '∃': 281, '𝒰': 282, '↦2': 291, '/': 273,
}
osc = mapa_oscuridad(os.path.join(AQUI, 'muestra_simbolos.jpg'))
MASK = apply_hysteresis_threshold(osc, 26, 45).astype(np.uint8)

def comps(box):
    x0, y0, x1, y1 = box
    sub = MASK[y0:y1, x0:x1]
    n, lab, st, _ = cv2.connectedComponentsWithStats(sub, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 15: continue
        out.append(dict(x0=x, y0=y, x1=x + w, y1=y + h, a=a, m=(lab == i)))
    return out, sub.shape

def separar(cs, modo):
    for k in modo:
        ax = 'x' if k in 'lr' else 'y'
        cs = sorted(cs, key=lambda c: c[ax + '0'])
        # mayor hueco entre grupos consecutivos
        mejor, corte = -1, None
        fin = cs[0][ax + '1']
        for j in range(1, len(cs)):
            hueco = cs[j][ax + '0'] - fin
            if hueco > mejor: mejor, corte = hueco, j
            fin = max(fin, cs[j][ax + '1'])
        if corte is None: continue
        cs = cs[corte:] if k in 'rb' else cs[:corte]
    return cs

def recorte(nombre):
    v = M[nombre]
    modo = ''
    if isinstance(v, tuple) and v[0] == 'box':
        box = v[1]
        x0, y0, x1, y1 = box
        G = 80
        big = [x0 - G, y0 - G, x1 + G, y1 + G]
        cs, shp = comps(big)
        dentro = []
        for c in cs:
            ys, xs = np.nonzero(c['m'])
            fr = ((xs + big[0] >= x0) & (xs + big[0] < x1) & (ys + big[1] >= y0) & (ys + big[1] < y1)).mean()
            if fr >= 0.8: dentro.append(c)
        m = np.zeros(shp, np.uint8)
        for c in dentro: m[c['m']] = 1
        if not dentro or v[-1] == 'recortar':
            # recortar trazos que cruzan la caja (p. ej. la barra de la raíz)
            for c in cs: m[c['m']] = 1
            clip = np.zeros_like(m); clip[G:G + (y1 - y0), G:G + (x1 - x0)] = 1
            m = m * clip
            print('recortado:', nombre)
        ys, xs = np.nonzero(m)
        caja = [int(big[0] + xs.min()), int(big[1] + ys.min()), int(big[0] + xs.max() + 1), int(big[1] + ys.max() + 1)]
        return caja, m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    else:
        if isinstance(v, tuple): v, modo = v
        x0, y0, x1, y1 = CL[v]
        box = [x0 - 4, y0 - 4, x1 + 4, y1 + 4]
    cs, shp = comps(box)
    if modo: cs = separar(cs, modo)
    m = np.zeros(shp, np.uint8)
    for c in cs: m[c['m']] = 1
    ys, xs = np.nonzero(m)
    x0, y0 = box[0], box[1]
    caja = [int(x0 + xs.min()), int(y0 + ys.min()), int(x0 + xs.max() + 1), int(y0 + ys.max() + 1)]
    return caja, m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

if __name__ == '__main__':
    from PIL import Image
    indice = {}
    for j, k in enumerate(M):
        caja, m = recorte(k)
        nombre = f'{j:03d}.png'
        Image.fromarray((m * 255).astype(np.uint8)).save(os.path.join(AQUI, 'mascaras2', nombre))
        indice[k] = dict(archivo=nombre, caja=caja)
    json.dump(indice, open(os.path.join(AQUI, 'mascaras2', 'indice.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(indice), 'máscaras')
