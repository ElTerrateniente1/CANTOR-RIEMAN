"""Marco común de los videos del curso de Saveliev (Tomo 1, Mecánica).

Cada capítulo es una escena de Manim que hereda de ``Leccion``. La narración se
sintetiza sin conexión con una voz neuronal Piper (vía sherpa-onnx) y se guarda
en caché; la duración de cada audio fija el ritmo de las animaciones.

Variables de entorno:
    VOZ_DIR    carpeta del modelo, p. ej. .../vits-piper-es_MX-claude-high
    CACHE_VOZ  carpeta para los .wav generados (por defecto Video/.cache_voz)
"""

from __future__ import annotations

import hashlib
import os
import re
import wave
from contextlib import contextmanager

import numpy as np
from manim import *  # noqa: F401,F403

# ----------------------------------------------------------------------------
# Estilo
# ----------------------------------------------------------------------------
FONDO = "#0e1320"
TEXTO = "#e9edf2"
TENUE = "#8d98a8"
ORO = "#f2c14e"
AZUL = "#4fc3f7"
VERDE = "#81c784"
ROJO = "#ff7043"
LILA = "#ce93d8"
ROSA = "#f48fb1"
CIAN = "#4dd0e1"
FUENTE = "Lato"

config.background_color = FONDO

PLANTILLA = TexTemplate()
PLANTILLA.preamble = r"""
\usepackage[spanish,es-noshorthands]{babel}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{bm}
\usepackage{xcolor}
\usepackage{ragged2e}
\newcommand{\vb}[1]{\mathbf{#1}}
\newcommand{\vg}[1]{\bm{#1}}
\newcommand{\dd}{\mathrm{d}}
\newcommand{\ee}{\mathrm{e}}
\renewcommand{\sin}{\operatorname{sen}}
\renewcommand{\tan}{\operatorname{tg}}
\renewcommand{\cot}{\operatorname{ctg}}
\renewcommand{\sinh}{\operatorname{senh}}
"""

# ----------------------------------------------------------------------------
# Voz
# ----------------------------------------------------------------------------
RAIZ = os.path.dirname(os.path.abspath(__file__))
CACHE_VOZ = os.environ.get("CACHE_VOZ", os.path.join(RAIZ, "..", ".cache_voz"))

# Sustituciones solo para el audio (el subtítulo conserva la grafía correcta).
PRONUNCIACION = {
    "Saveliev": "Savéliev",
    "Newton": "Niúton",
    "newton": "niúton",
    "Hooke": "Juk",
    "Kepler": "Képler",
    "Cavendish": "Cávendish",
    "Lorentz": "Lórents",
    "Einstein": "Áinstain",
    "Michelson": "Máikelson",
    "Morley": "Mórli",
    "Coriolis": "Coriolís",
    "Foucault": "Fucó",
    "Steiner": "Stáiner",
    "Huygens": "Jóiguens",
    "Bernoulli": "Bernuli",
    "Torricelli": "Torrichéli",
    "Poiseuille": "Puaséi",
    "Reynolds": "Réinolds",
    "Stokes": "Stóuks",
    "Pitot": "Pitó",
    "Venturi": "Ventúri",
    "Eötvös": "Étvesh",
    "Joule": "Yul",
    "joule": "yul",
    "joules": "yuls",
    "Watt": "Uát",
    "watt": "uát",
    "Lissajous": "Lisayú",
    "Noether": "Néter",
    "Euler": "Óiler",
    "Maxwell": "Máxuel",
    "Minkowski": "Minkóvski",
    "Planck": "Plank",
    "Broglie": "Broglí",
    "Heisenberg": "Jáisenberg",
    "Galileo": "Galiléo",
    "Copérnico": "Copérnico",
    "Zhukovski": "Yukovski",
    "Magnus": "Mágnus",
    "Dzhanibékov": "Yanibékov",
    "Tsiolkovski": "Tsiolkovski",
    "Meshcherski": "Meshcherski",
    "Arquímedes": "Arquímedes",
    "Pascal": "Pascál",
    "Mir": "Mir",
    "SI": "ese i",
    "MRU": "eme erre u",
    "MRUV": "eme erre u ve",
    "MICROSCOPE": "Microscop",
    "GPS": "ge pe ese",
}


def _pronunciar(texto: str) -> str:
    for k, v in PRONUNCIACION.items():
        texto = re.sub(rf"\b{re.escape(k)}\b", v, texto)
    texto = texto.replace("§", "parágrafo ")
    return texto


class _Voz:
    def __init__(self):
        self._tts = None

    def _cargar(self):
        if self._tts is None:
            import sherpa_onnx

            d = os.environ.get("VOZ_DIR")
            if not d:
                raise RuntimeError("Defina VOZ_DIR con la carpeta del modelo Piper")
            nombre = os.path.basename(d.rstrip("/")).replace("vits-piper-", "")
            cfg = sherpa_onnx.OfflineTtsConfig(
                model=sherpa_onnx.OfflineTtsModelConfig(
                    vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                        model=f"{d}/{nombre}.onnx",
                        tokens=f"{d}/tokens.txt",
                        data_dir=f"{d}/espeak-ng-data",
                    ),
                    num_threads=2,
                ),
                max_num_sentences=2,
            )
            self._tts = sherpa_onnx.OfflineTts(cfg)
        return self._tts

    def sintetizar(self, texto: str, velocidad: float = 1.0):
        os.makedirs(CACHE_VOZ, exist_ok=True)
        pron = _pronunciar(texto)
        h = hashlib.sha1(f"{velocidad}|{pron}".encode()).hexdigest()[:16]
        ruta = os.path.join(CACHE_VOZ, f"{h}.wav")
        if not os.path.exists(ruta):
            audio = self._cargar().generate(pron, sid=0, speed=velocidad)
            s = np.asarray(audio.samples, dtype=np.float32)
            s = np.clip(s * 0.95, -1, 1)
            # 0.15 s de silencio al inicio para que no corte la primera sílaba
            sr = audio.sample_rate
            s = np.concatenate([np.zeros(int(0.15 * sr), np.float32), s])
            with wave.open(ruta + ".tmp", "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(sr)
                w.writeframes((s * 32767).astype(np.int16).tobytes())
            os.replace(ruta + ".tmp", ruta)
        with wave.open(ruta) as w:
            dur = w.getnframes() / w.getframerate()
        return ruta, dur


VOZ = _Voz()

# ----------------------------------------------------------------------------
# Constructores de texto
# ----------------------------------------------------------------------------


def T(texto, size=30, color=TEXTO, bold=False, **kw):
    """Texto Lato (títulos y etiquetas)."""
    return Text(texto, font=FUENTE, font_size=size, color=color,
                weight=BOLD if bold else NORMAL, **kw)


def M(*tex, size=40, color=TEXTO, **kw):
    """Fórmula LaTeX en modo matemático."""
    return MathTex(*tex, font_size=size, color=color, tex_template=PLANTILLA, **kw)


def X(texto, size=32, color=TEXTO, ancho=None, **kw):
    """Texto LaTeX con matemáticas en línea ($...$). ``ancho`` (en unidades de
    Manim) produce un párrafo con salto automático de línea."""
    if ancho:
        cm = ancho * 32 / (0.937 * size)
        texto = r"\parbox{%.2fcm}{\RaggedRight %s}" % (cm, texto)
    return Tex(texto, font_size=size, color=color, tex_template=PLANTILLA, **kw)


def vineta(contenido, color=ORO):
    punto = Dot(radius=0.06, color=color)
    g = VGroup(punto, contenido).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    punto.align_to(contenido, UP).shift(DOWN * 0.13)
    return g


def caja(m, color=ORO, buff=0.18):
    return SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.1,
                                stroke_width=2.5)


def flecha(inicio, fin, color=AZUL, grosor=5, **kw):
    return Arrow(inicio, fin, buff=0, color=color, stroke_width=grosor,
                 max_tip_length_to_length_ratio=0.18, **kw)


def etiqueta(m, tex, direccion=UP, color=None, size=34, buff=0.12):
    e = M(tex, size=size, color=color or m.get_color())
    e.next_to(m, direccion, buff=buff)
    return e


# Proyección 3D sencilla (sin ThreeDScene): vista axonométrica fija.
# x hacia el observador y a la derecha, y hacia la derecha y al fondo, z arriba.
_AZ, _EL = np.radians(-35), np.radians(22)


def a_camara(p, az=_AZ, el=_EL):
    """Devuelve (x_pantalla, y_pantalla, cercanía al observador)."""
    x, y, z = p
    xa = x * np.cos(az) - y * np.sin(az)
    ya = x * np.sin(az) + y * np.cos(az)
    return np.array([xa, z * np.cos(el) + ya * np.sin(el), -ya * np.cos(el) + z * np.sin(el)])


def proyectar(p, escala=1.0, centro=ORIGIN, az=_AZ, el=_EL):
    c = a_camara(p, az, el)
    return np.array([c[0], c[1], 0]) * escala + centro, c[2]


def P3(p, escala=1.0, centro=ORIGIN):
    return proyectar(p, escala, centro)[0]


_COLORES_CUBO = ["#ff7043", "#f2c14e", "#81c784", "#4fc3f7", "#ce93d8", "#eceff1"]


def cubo(R, centro=ORIGIN, escala=1.0, colores=_COLORES_CUBO):
    """Cubo unitario girado por la matriz R, con caras de colores distintos."""
    caras = VGroup()
    datos = []
    for i in range(3):
        for k, sgn in enumerate((1, -1)):
            j, l = [a for a in range(3) if a != i]
            pts = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                v = np.zeros(3)
                v[i] = sgn * 0.5
                v[j] = a * 0.5
                v[l] = b * 0.5
                pts.append(R @ v)
            n = np.zeros(3)
            n[i] = sgn
            n = R @ n
            if a_camara(n)[2] > 1e-6:
                col = colores[2 * i + k]
                poly = Polygon(*[P3(q, escala, centro) for q in pts], fill_color=col,
                               fill_opacity=0.95, stroke_color=FONDO, stroke_width=3)
                datos.append((a_camara(R @ (n * 0.5))[2], poly))
    for _, poly in sorted(datos, key=lambda d: d[0]):
        caras.add(poly)
    return caras


def rot(eje, ang):
    eje = np.asarray(eje, float)
    eje = eje / np.linalg.norm(eje)
    x, y, z = eje
    c, s = np.cos(ang), np.sin(ang)
    C = 1 - c
    return np.array([
        [c + x * x * C, x * y * C - z * s, x * z * C + y * s],
        [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
        [z * x * C - y * s, z * y * C + x * s, c + z * z * C],
    ])


# ----------------------------------------------------------------------------
# Escena base
# ----------------------------------------------------------------------------


class Leccion(Scene):
    CAP = "I"
    TITULO_CAP = ""

    def setup(self):
        self.cabecera = VGroup()
        self.marca_cap = T(f"Saveliev · Cap. {self.CAP} · {self.TITULO_CAP}",
                           size=18, color=TENUE).to_corner(DR, buff=0.25)
        self.tag_extra = None

    # --- narración ---------------------------------------------------------
    @contextmanager
    def voz(self, texto, pausa=0.35, velocidad=1.0):
        ruta, dur = VOZ.sintetizar(texto, velocidad)
        self.add_sound(ruta)
        self._subtitular(texto, dur)
        t0 = self.renderer.time
        yield dur
        resto = dur + pausa - (self.renderer.time - t0)
        if resto > 0.02:
            self.wait(resto)

    def _subtitular(self, texto, dur):
        frases = [f.strip() for f in re.split(r"(?<=[.!?;])\s+", texto) if f.strip()]
        total = sum(len(f) for f in frases) or 1
        t = 0.15
        for f in frases:
            d = (dur - 0.15) * len(f) / total
            self.add_subcaption(f, duration=d, offset=t)
            t += d

    def decir(self, texto, *animaciones, run_time=None, pausa=0.35, **kw):
        """Narra ``texto`` mientras se reproducen ``animaciones``."""
        with self.voz(texto, pausa=pausa) as d:
            if animaciones:
                rt = run_time or min(max(1.0, 0.45 * d), 3.0)
                self.play(*animaciones, run_time=min(rt, d), **kw)
        return d

    # --- estructura --------------------------------------------------------
    def portada(self, numero, titulo, secciones, intro):
        libro = T("I. V. Saveliev · Curso de Física General · Tomo 1", size=24, color=TENUE)
        cap = T(f"Capítulo {numero}", size=40, color=ORO, bold=True)
        tit = T(titulo, size=64, bold=True)
        if tit.width > 13:
            tit.scale_to_fit_width(13)
        cab = VGroup(libro, cap, tit).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.6)
        textos = [T(s, size=22, color=TEXTO) for s in secciones]
        lineas = VGroup(*textos)
        lineas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        if len(secciones) > 7:
            mitad = (len(secciones) + 1) // 2
            c1 = VGroup(*lineas[:mitad]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            c2 = VGroup(*lineas[mitad:]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            lineas = VGroup(c1, c2).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        lineas.next_to(cab, DOWN, buff=0.6)
        if lineas.width > 13:
            lineas.scale_to_fit_width(13)
        raya = Line(LEFT * 3, RIGHT * 3, color=ORO, stroke_width=2).next_to(tit, DOWN, buff=0.2)
        with self.voz(intro[0]) as d:
            self.play(FadeIn(libro, shift=DOWN * 0.3), run_time=1)
            self.play(Write(cap), FadeIn(tit, scale=1.1), Create(raya), run_time=min(2, d))
        with self.voz(intro[1]) as d:
            self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in textos],
                                  lag_ratio=0.12), run_time=min(d * 0.8, 4))
        for frase in intro[2:]:
            with self.voz(frase):
                pass
        self.play(FadeOut(VGroup(cab, raya, lineas)), run_time=0.8)
        self.add(self.marca_cap)

    def seccion(self, num, titulo, texto=None):
        self.limpiar(cabecera=True)
        t = T(titulo, size=46, bold=True)
        if num is None:
            g = VGroup(t)
            nueva = T(titulo, size=22, color=ORO).to_corner(UL, buff=0.3)
        else:
            n = T(f"§ {num}", size=72, color=ORO, bold=True)
            g = VGroup(n, t).arrange(DOWN, buff=0.35)
            nueva = T(f"§ {num}  ·  {titulo}", size=22, color=ORO).to_corner(UL, buff=0.3)
        if g.width > 12.5:
            g.scale_to_fit_width(12.5)
        if nueva.width > 9.5:
            nueva.scale_to_fit_width(9.5).to_corner(UL, buff=0.3)
        with self.voz(texto or f"Parágrafo {num}. {titulo}.") as d:
            self.play(*[FadeIn(m, scale=1.2) for m in g], run_time=1.0)
        self.play(ReplacementTransform(g, nueva), run_time=0.8)
        self.cabecera = nueva

    def complemento(self, texto="Complemento"):
        """Etiqueta que señala contenido añadido que no es del libro."""
        if self.tag_extra is not None:
            return
        tag = T(texto, size=18, color=FONDO, bold=True)
        fondo = RoundedRectangle(width=tag.width + 0.35, height=tag.height + 0.2,
                                 corner_radius=0.08, fill_color=CIAN,
                                 fill_opacity=1, stroke_width=0)
        self.tag_extra = VGroup(fondo, tag).to_corner(UR, buff=0.28)
        self.play(FadeIn(self.tag_extra), run_time=0.4)

    def fin_complemento(self):
        if self.tag_extra is not None:
            self.play(FadeOut(self.tag_extra), run_time=0.3)
            self.tag_extra = None

    def limpiar(self, cabecera=False, run_time=0.6):
        fijos = [self.marca_cap]
        if not cabecera:
            fijos.append(self.cabecera)
        if self.tag_extra is not None and cabecera:
            self.tag_extra = None
        elif self.tag_extra is not None:
            fijos.append(self.tag_extra)
        resto = [m for m in self.mobjects if m not in fijos]
        if resto:
            self.play(*[FadeOut(m) for m in resto], run_time=run_time)
        if cabecera:
            self.cabecera = VGroup()

    def lista(self, items, titulo=None, inicio=None, size=32, ancho=None, buff=0.35,
              anclar=UL):
        """Muestra viñetas una a una. ``items`` = [(tex, narración), ...]."""
        objs = []
        tope = (self.cabecera.get_bottom()[1] - 0.35) if len(self.cabecera) else 3.4
        y = tope
        if titulo:
            tt = T(titulo, size=34, color=ORO, bold=True)
            tt.move_to([0, y - tt.height / 2, 0]).to_edge(LEFT, buff=0.8)
            with self.voz(titulo + ".") if inicio is None else self.voz(inicio):
                self.play(FadeIn(tt, shift=RIGHT * 0.2), run_time=0.7)
            objs.append(tt)
            y = tt.get_bottom()[1] - 0.35
        grupo = VGroup()
        for tex, narr in items:
            cont = X(tex, size=size, ancho=ancho or 12.0) if isinstance(tex, str) else tex
            v = vineta(cont)
            v.move_to([0, y - v.height / 2, 0]).to_edge(LEFT, buff=0.9)
            with self.voz(narr):
                self.play(FadeIn(v, shift=RIGHT * 0.2), run_time=0.7)
            y = v.get_bottom()[1] - buff
            grupo.add(v)
            objs.append(v)
        return VGroup(*objs)

    def pasos(self, pasos, posicion=ORIGIN, size=44, transformar=True):
        """Derivación: [(latex, narración), ...]. Cada paso transforma al anterior."""
        actual = None
        for tex, narr in pasos:
            nuevo = M(tex, size=size).move_to(posicion) if isinstance(tex, str) else tex
            with self.voz(narr) as d:
                if actual is None:
                    self.play(Write(nuevo), run_time=min(2.0, d))
                elif transformar:
                    self.play(TransformMatchingTex(actual, nuevo), run_time=min(1.6, d))
                else:
                    self.play(FadeOut(actual, shift=UP * 0.3), FadeIn(nuevo, shift=UP * 0.3),
                              run_time=min(1.2, d))
            actual = nuevo
        return actual

    def resumen(self, titulo, formulas, narracion):
        self.limpiar(cabecera=True)
        tt = T(titulo, size=44, color=ORO, bold=True).to_edge(UP, buff=0.5)
        filas = VGroup()
        for tex in formulas:
            filas.add(X(tex, size=30, ancho=12.5))
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        filas.next_to(tt, DOWN, buff=0.45)
        if filas.height > 6.3:
            filas.scale_to_fit_height(6.3).next_to(tt, DOWN, buff=0.4)
        if filas.width > 13.2:
            filas.scale_to_fit_width(13.2)
        filas.set_x(0)
        with self.voz(narracion[0]):
            self.play(FadeIn(tt), run_time=0.6)
        resto = narracion[1:]
        n = len(filas)
        bloques = np.array_split(np.arange(n), max(1, len(resto)))
        for frase, idx in zip(resto, bloques):
            with self.voz(frase) as d:
                if len(idx):
                    self.play(LaggedStart(*[FadeIn(filas[i], shift=RIGHT * 0.15) for i in idx],
                                          lag_ratio=0.3), run_time=min(d * 0.7, 3))
        self.wait(1.0)

    def cierre(self, texto):
        self.limpiar(cabecera=True)
        a = T("Fin del capítulo", size=48, color=ORO, bold=True)
        b = T("Basado en I. V. Saveliev, Curso de Física General, t. 1 (Mir, 1984)",
              size=22, color=TENUE)
        c = T("Narración con voz sintética · Las etiquetas «Complemento» marcan material añadido",
              size=20, color=TENUE)
        g = VGroup(a, b, c).arrange(DOWN, buff=0.35)
        with self.voz(texto):
            self.play(FadeIn(g), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(g), FadeOut(self.marca_cap), run_time=1)


# ----------------------------------------------------------------------------
# Otros ayudantes gráficos
# ----------------------------------------------------------------------------


def tarjeta(titulo, cuerpo, color=AZUL, ancho=3.8, alto=2.4, size=26):
    """Rectángulo redondeado con título y texto."""
    rect = RoundedRectangle(width=ancho, height=alto, corner_radius=0.15,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=0.08)
    t = T(titulo, size=28, color=color, bold=True)
    if t.width > ancho - 0.3:
        t.scale_to_fit_width(ancho - 0.3)
    c = X(cuerpo, size=size, ancho=ancho - 0.5)
    g = VGroup(t, c).arrange(DOWN, buff=0.2)
    if g.height > alto - 0.3:
        g.scale_to_fit_height(alto - 0.3)
    g.move_to(rect)
    return VGroup(rect, g)


def ejes3d(escala=1.0, centro=ORIGIN, largo=2.2, etiquetas=("x", "y", "z"), color=TENUE):
    g = VGroup()
    for i, nombre in enumerate(etiquetas):
        v = np.zeros(3)
        v[i] = largo
        a = flecha(P3(np.zeros(3), escala, centro), P3(v, escala, centro), color=color, grosor=3)
        lab = M(nombre, size=32, color=color).move_to(P3(v * 1.12, escala, centro))
        g.add(a, lab)
    return g


def reloj(radio=0.4, color=TEXTO):
    c = Circle(radius=radio, color=color, stroke_width=3)
    h1 = Line(ORIGIN, UP * radio * 0.75, color=color, stroke_width=3)
    h2 = Line(ORIGIN, RIGHT * radio * 0.5, color=color, stroke_width=3)
    return VGroup(c, h1, h2)


def curvatura(f, t, h=1e-3):
    """Para una curva plana f(t) -> np.array, devuelve (punto, tau, n, R, centro)."""
    p = f(t)
    d1 = (f(t + h) - f(t - h)) / (2 * h)
    d2 = (f(t + h) - 2 * p + f(t - h)) / h ** 2
    vel = np.linalg.norm(d1[:2])
    tau = d1 / vel
    k = (d1[0] * d2[1] - d1[1] * d2[0]) / vel ** 3
    n = np.array([-tau[1], tau[0], 0]) * np.sign(k if k != 0 else 1)
    R = 1 / abs(k) if abs(k) > 1e-9 else 1e9
    return p, tau, n, R, p + n * R


def resorte(p1, p2, vueltas=10, amp=0.16, color=TENUE, grosor=3):
    """Resorte en zigzag entre p1 y p2."""
    p1, p2 = np.asarray(p1, float), np.asarray(p2, float)
    d = p2 - p1
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0], 0])
    pts = [p1, p1 + u * L * 0.08]
    for i in range(2 * vueltas):
        s = 0.08 + 0.84 * (i + 0.5) / (2 * vueltas)
        pts.append(p1 + u * L * s + n * amp * (1 if i % 2 == 0 else -1))
    pts += [p1 + u * L * 0.92, p2]
    return VMobject(color=color, stroke_width=grosor).set_points_as_corners(pts)


def bloque(ancho=1.2, alto=0.8, color=AZUL, texto=None, size=30):
    r = Rectangle(width=ancho, height=alto, color=color, fill_color=color, fill_opacity=0.35)
    if texto:
        return VGroup(r, M(texto, size=size).move_to(r))
    return VGroup(r)
