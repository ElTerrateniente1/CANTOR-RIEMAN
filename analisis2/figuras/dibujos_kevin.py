"""Figuras de la Parte I (lemas y teoremas) a partir de los dibujos a mano de Kevin.

Lee las fotos de figuras/dibujos/, quita la sombra y el gris del papel, recorta cada
dibujo y lo adelgaza hasta la pluma del documento (PLUMA pt, la de la letra) al tamaño al
que entra en el documento: ver repasar(). La forma de cada línea es la de su dibujo; sólo
cambia el grosor. Se guarda en figuras_kevin/ como PNG de 600 ppp.

Correcciones hechas con sus propios trazos (no se añade letra de imprenta):
  * hoja 2, L(f,P4): decía «0,6064»; el valor es 0,6664 -> el tercer decimal se
    reemplaza por una copia (levemente girada) del «6» que está al lado;
  * hoja 4, «con equina en el salto» -> «esquina»: se inserta la «s» de «salto».
"""
import os

import sys

import cv2
import numpy as np
from skimage.filters import apply_hysteresis_threshold
from skimage.morphology import remove_small_holes, skeletonize

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, "dibujos")
SALIDA = os.environ.get("FIG_DIR", os.path.join(AQUI, "..", "figuras_kevin"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "fuente"))
from construir_fuente import podar  # noqa: E402

PLUMA = 0.72          # grosor del trazo en pt (el mismo que la letra: apuntes_mano.sty)
ANCHO_TEXTO = 472.36  # \linewidth en pt (A4 con márgenes de 2,2 cm)
PPP = 600
T_PX = PLUMA / 72.27 * PPP   # diámetro de la pluma en píxeles de la salida
UMBRAL_OSCURO = 50   # núcleo de la tinta (limpiar() ya dejó el papel en 255, la tinta en 0)
UMBRAL_CLARO = 190   # trazo gris (lápiz) que sí cuenta si está lejos de la tinta oscura
HALO = 3             # px de la foto: ancho del desenfoque gris alrededor de la tinta
HUECO_MIN = 12       # px de la foto: huecos más chicos son poros del trazo, no bucles
LAPIZ = {"a01_lema1"}  # dibujos hechos a lápiz: el núcleo se mide relativo a su gris
# fracción de \linewidth con la que entra cada figura (\figura[...] en el documento)
FRACCION = {"a01_lema1": 0.92, "a02_x2_n8": 0.92, "a03_limite_sn": 0.75, "a04_exp_n4": 0.92,
            "a05_continua": 0.85, "a07_teorema6": 0.7, "p12_cotas": 0.62, "a06_teorema8": 0.92}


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


def disco(radio):
    n = 2 * int(np.ceil(radio)) + 1
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))


def repasar(img, fraccion, diag=None, lapiz=False):
    """Adelgaza el dibujo hasta la pluma del documento, al tamaño con que entra en él.

    1. Tinta: el núcleo oscuro de cada trazo (gris < UMBRAL_OSCURO), que deja abiertos los
       huecos de los números pequeños y separa trazos vecinos; el desenfoque de la foto
       (halo gris alrededor de la tinta) se descarta. Los trazos sólo grises (lápiz, rayas
       finas) se toman con UMBRAL_CLARO cuando están lejos de la tinta oscura. Si el dibujo
       es de lápiz (lapiz=True), el núcleo se mide relativo al gris máximo de la zona.
    2. Cada trazo se describe por su línea central (esqueleto) y su grosor en cada punto y
       se vuelve a dibujar con el grosor reducido en la misma cantidad r en todas partes:
       el trazo normal queda de PLUMA pt y nunca más fino que eso; lo que él hizo más grueso
       que lo normal (números rellenos, el eje repasado) queda más grueso en la misma medida.
    La forma (bucles, números, el temblor del pulso) es la de su dibujo.
    """
    h, w = img.shape
    W = int(round(fraccion * ANCHO_TEXTO / 72.27 * PPP))
    k = W / w
    if lapiz:
        osc = cv2.GaussianBlur(255 - img.astype(np.float32), (0, 0), 1.5)
        tope = cv2.GaussianBlur(cv2.dilate(osc, disco(20)), (0, 0), 8)
        nucleo = (osc > np.maximum(0.5 * tope, 40)).astype(np.float32)
    img = cv2.resize(img, (W, int(round(h * k))), interpolation=cv2.INTER_CUBIC)
    tam = (img.shape[1], img.shape[0])
    suave = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0) > 0.5  # noqa: E731
    if lapiz:
        oscura = cv2.resize(nucleo, tam, interpolation=cv2.INTER_LINEAR) > 0.5
    else:
        oscura = suave(img < UMBRAL_OSCURO)
    clara = suave(img < UMBRAL_CLARO)
    # lo gris cuenta sólo lejos de la tinta oscura (trazo de lápiz), no como halo
    lejos = clara & ~cv2.dilate(oscura.astype(np.uint8), disco(HALO * k)).astype(bool)
    n, lab, st, _ = cv2.connectedComponentsWithStats(lejos.astype(np.uint8), 8)
    lejos = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 60 * k * k])
    lejos = cv2.dilate(lejos.astype(np.uint8), disco(HALO * k + 1)).astype(bool) & clara
    tinta = oscura | lejos
    n, lab, st, _ = cv2.connectedComponentsWithStats(tinta.astype(np.uint8), 8)
    tinta[np.isin(lab, [i for i in range(1, n) if st[i, 4] < 40 * k * k])] = False
    tinta = remove_small_holes(tinta, max_size=int(HUECO_MIN * k * k))
    dist = cv2.distanceTransform(tinta.astype(np.uint8), cv2.DIST_L2, 5)
    esq = skeletonize(tinta)
    normal = 2 * np.median(dist[esq])            # grosor típico de su trazo (px)
    esq = podar(esq, int(10 * k))                # sin las ramitas que salen del borde
    r = max(0.0, (normal - T_PX) / 2)
    # discos sobre el esqueleto, con radio = grosor local - r (y al menos la pluma)
    S = 2                                         # sobremuestreo para suavizar el borde
    lienzo = np.zeros((img.shape[0] * S, img.shape[1] * S), np.uint8)
    ys, xs = np.nonzero(esq)
    rad = np.maximum(dist[ys, xs] - r, T_PX / 2)
    for x, y, q in zip(xs, ys, rad):
        cv2.circle(lienzo, (int(x * S * 16 + 8), int(y * S * 16 + 8)), int(q * S * 16), 255, -1,
                   cv2.LINE_8, shift=4)
    a = cv2.resize(lienzo, tam, interpolation=cv2.INTER_AREA) / 255.0
    if diag is not None:
        diag.update(grueso=normal, r=r)
    return (255 * (1 - a)).astype(np.uint8)


def guardar(img, nombre):
    os.makedirs(SALIDA, exist_ok=True)
    d = {}
    out = repasar(img, FRACCION[nombre], d, lapiz=nombre in LAPIZ)
    print(f"{nombre}: trazo original {d['grueso'] / PPP * 72.27:.2f} pt -> pluma {PLUMA} pt")
    cv2.imwrite(os.path.join(SALIDA, nombre + ".png"), out)
    # resolución para LaTeX: con \figura[f] el ancho ya es f·\linewidth; los ppp sólo
    # fijan la nitidez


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
