"""Figuras de la Parte I (lemas y teoremas) a partir de los dibujos a mano de Kevin.

Lee las fotos de figuras/dibujos/, quita la sombra y el gris del papel (blanco y
negro, conservando el gris del lápiz en los sombreados), recorta cada dibujo y lo
guarda en figuras_kevin/ como PNG.

Correcciones hechas con sus propios trazos (no se añade letra de imprenta):
  * hoja 2, L(f,P4): decía «0,6064»; el valor es 0,6664 -> el tercer decimal se
    reemplaza por una copia (levemente girada) del «6» que está al lado;
  * hoja 4, «con equina en el salto» -> «esquina»: se inserta la «s» de «salto».
"""
import os

import cv2
import numpy as np
from skimage.filters import apply_hysteresis_threshold

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, "dibujos")
SALIDA = os.environ.get("FIG_DIR", os.path.join(AQUI, "..", "figuras_kevin"))


def oscuridad(ruta):
    """0 = papel, 255 = tinta; sin la sombra de la foto."""
    g = cv2.imread(ruta, cv2.IMREAD_GRAYSCALE).astype(np.float32)
    small = cv2.resize(g, None, fx=0.125, fy=0.125, interpolation=cv2.INTER_AREA)
    bg = cv2.medianBlur(small.astype(np.uint8), 31).astype(np.float32)
    bg = cv2.resize(bg, (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC)
    norm = np.clip(g / np.maximum(bg, 1) * 255, 0, 255)
    return 255 - cv2.GaussianBlur(norm, (0, 0), 0.8)


def limpiar(osc):
    """Página en blanco y negro: el papel blanco, la tinta negra, el lápiz gris."""
    tinta = apply_hysteresis_threshold(osc, 24, 48)
    n, lab, st, _ = cv2.connectedComponentsWithStats(tinta.astype(np.uint8), 8)
    chicos = np.isin(lab, [i for i in range(1, n) if st[i, 4] < 25])
    v = np.clip((osc - 18) / (75 - 18), 0, 1) ** 0.7
    v[chicos | ~cv2.dilate(tinta.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)] = 0
    return (255 * (1 - v)).astype(np.uint8), tinta


def corte_columna(tinta, y0, y1, xa, xb):
    """Columna con menos tinta entre xa y xb: separa dos letras pegadas."""
    return xa + int(np.argmin(tinta[y0:y1, xa:xb].sum(axis=0)))


def girar(parche, ang, k):
    h, w = parche.shape
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, k)
    return cv2.warpAffine(parche, M, (w, h), borderValue=255)


def corregir_valor_L(img, tinta):
    """«0,6064» -> «0,6664» (hoja 2). El «6» y el «0» del medio están pegados
    (x 996-1072); el «6» suelto que sigue ocupa x 1077-1119."""
    y0, y1 = 1436, 1510
    corte = corte_columna(tinta, y0, y1, 1022, 1052)
    img[y0:y1, corte:1075] = 255
    parche = girar(img[y0:y1, 1074:1124].copy(), 4.0, 0.95)
    zona = img[y0:y1, corte:corte + parche.shape[1]]
    np.minimum(zona, parche, out=zona)


def insertar_s(img, tinta):
    """«equina» -> «esquina» (hoja 4). La «e» termina en x 1668 y la «q» empieza en
    1674; la «s» sale de «salto» (pegada a la «a», desde x 2214), mismo renglón."""
    y0, y1 = 1676, 1866
    corte = corte_columna(tinta, 1726, 1812, 2240, 2268)
    s = img[1722:1814, 2208:corte].copy()
    q = 1671
    ancho = s.shape[1] + 6
    franja = img[y0:y1, q:2600].copy()
    img[y0:y1, q:2600 + ancho] = 255
    img[y0:y1, q + ancho:2600 + ancho] = franja
    zona = img[1722:1814, q + 2:q + 2 + s.shape[1]]
    np.minimum(zona, girar(s, -3.0, 0.97), out=zona)


def recortar(img, caja, margen=30):
    x0, y0, x1, y1 = caja
    r = img[y0:y1, x0:x1].copy()
    # una raya larga y delgada que toca el borde del recorte es el canto del papel
    n, lab, st, _ = cv2.connectedComponentsWithStats((r < 230).astype(np.uint8), 8)
    h, w = r.shape
    for i in range(1, n):
        x, y, cw, ch, _ = st[i]
        borde = x == 0 or y == 0 or x + cw >= w or y + ch >= h
        delgado = min(cw, ch) < 0.06 * max(w, h) and (cw > 0.3 * w or ch > 0.3 * h)
        if borde and delgado:
            r[lab == i] = 255
    ys, xs = np.nonzero(r < 200)
    return r[max(0, ys.min() - margen):ys.max() + margen, max(0, xs.min() - margen):xs.max() + margen]


def lado_a_lado(a, b, sep=60):
    h = max(a.shape[0], b.shape[0])
    out = np.full((h, a.shape[1] + sep + b.shape[1]), 255, np.uint8)
    out[(h - a.shape[0]) // 2:(h - a.shape[0]) // 2 + a.shape[0], :a.shape[1]] = a
    out[(h - b.shape[0]) // 2:(h - b.shape[0]) // 2 + b.shape[0], a.shape[1] + sep:] = b
    return out


def guardar(img, nombre):
    os.makedirs(SALIDA, exist_ok=True)
    # 0.5: las fotos tienen ~500 ppp a tamaño de figura; 250 ppp bastan para imprimir
    img = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(SALIDA, nombre + ".png"), img)


def pagina(nombre):
    return limpiar(oscuridad(os.path.join(FOTOS, nombre)))


def main():
    h1, _ = pagina("hoja1_lema1_x2.jpg")
    guardar(recortar(h1, (122, 459, 2640, 1285)), "a01_lema1")
    guardar(lado_a_lado(recortar(h1, (92, 1392, 1622, 2525)),
                        recortar(h1, (15, 2616, 1469, 3862))), "a02_x2_n8")

    h2, t2 = pagina("hoja2_sn_exp_continua.jpg")
    corregir_valor_L(h2, t2)
    guardar(recortar(h2, (22, 152, 2723, 1255)), "a03_limite_sn")
    guardar(recortar(h2, (92, 1340, 2754, 2402)), "a04_exp_n4")
    guardar(recortar(h2, (306, 2494, 2984, 3749)), "a05_continua")

    h3, _ = pagina("hoja3_teo6_cotas.jpg")
    guardar(recortar(h3, (122, 612, 3014, 1958)), "a07_teorema6")
    guardar(recortar(h3, (122, 2142, 2142, 3519)), "p12_cotas")

    h4, t4 = pagina("hoja4_teo8.jpg")
    insertar_s(h4, t4)
    guardar(lado_a_lado(recortar(h4, (153, 260, 1836, 1591)),
                        recortar(h4, (122, 1698, 2620, 3060))), "a06_teorema8")


if __name__ == "__main__":
    main()
