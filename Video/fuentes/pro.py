"""Marco ampliado para las lecciones «profundas» (v2).

Añade sobre ``comun.py``:
  * maquetación previa (los bloques se ajustan al área útil antes de revelarse),
  * derivaciones encadenadas paso a paso, con anotaciones al margen,
  * cajas de hipótesis, de sutilezas y de errores frecuentes,
  * problemas resueltos,
  * diagramas de Minkowski, campos vectoriales, superficies y elipsoides 3D,
  * tablas comparativas y barras de energía animadas.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from comun import *  # noqa: F401,F403
from comun import (ORO, AZUL, VERDE, ROJO, LILA, CIAN, ROSA, TEXTO, TENUE, FONDO,
                   Leccion, M, T, X, caja, flecha, vineta, P3, a_camara, rot)  # noqa: F401

import numpy as np
from manim import *  # noqa: F401,F403

# ----------------------------------------------------------------------------
# Área útil de la pantalla (deja sitio a la cabecera y a la marca del capítulo)
# ----------------------------------------------------------------------------
Y_TITULO = 3.02
Y_TOP = 2.45
Y_BOT = -3.40
X_IZQ = -6.85
X_DER = 6.85
ANCHO = X_DER - X_IZQ
ALTO = Y_TOP - Y_BOT


def _ajustar(g, ancho=ANCHO, alto=ALTO, centro=None):
    """Escala ``g`` para que quepa y lo centra en el área útil."""
    if g.width > ancho:
        g.scale_to_fit_width(ancho)
    if g.height > alto:
        g.scale_to_fit_height(alto)
    g.move_to(centro if centro is not None else np.array([0, (Y_TOP + Y_BOT) / 2, 0]))
    return g


# ----------------------------------------------------------------------------
# Cajas con estilo
# ----------------------------------------------------------------------------


def marco(contenido, color=ORO, titulo=None, buff=0.28, opacidad=0.07, size_tit=24):
    """Recuadro redondeado alrededor de ``contenido``, con rótulo opcional."""
    r = RoundedRectangle(width=contenido.width + 2 * buff, height=contenido.height + 2 * buff,
                         corner_radius=0.14, stroke_color=color, stroke_width=2.5,
                         fill_color=color, fill_opacity=opacidad)
    r.move_to(contenido)
    g = VGroup(r, contenido)
    if titulo:
        t = T(titulo, size=size_tit, color=color, bold=True)
        fondo = Rectangle(width=t.width + 0.3, height=t.height + 0.12, fill_color=FONDO,
                          fill_opacity=1, stroke_width=0)
        et = VGroup(fondo, t).move_to(r.get_corner(UL) + RIGHT * (t.width / 2 + 0.45))
        g.add(et)
    return g


def hipotesis(items, color=VERDE, ancho=5.6, size=26, titulo="Hipótesis"):
    """Caja con la lista de supuestos bajo los que vale un resultado."""
    cuerpo = VGroup(*[vineta(X(t, size=size, ancho=ancho), color=color) for t in items])
    cuerpo.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    return marco(cuerpo, color=color, titulo=titulo)


def sutileza(texto, color=CIAN, ancho=5.6, size=26, titulo="Punto sutil"):
    return marco(X(texto, size=size, ancho=ancho), color=color, titulo=titulo)


def error_frecuente(texto, color=ROJO, ancho=5.6, size=26, titulo="Error frecuente"):
    return marco(X(texto, size=size, ancho=ancho), color=color, titulo=titulo)


def resultado(tex, color=ORO, size=48):
    m = M(tex, size=size, color=color)
    return VGroup(m, caja(m, color=color))


# ----------------------------------------------------------------------------
# Gráficas
# ----------------------------------------------------------------------------


def grafica(x_range, y_range, x_label=None, y_label=None, x_len=6.5, y_len=3.8,
            centro=ORIGIN, ticks=False, numeros_x=None, numeros_y=None, size_lab=30):
    """Ejes con etiquetas listas para usar. Devuelve (ax, grupo_con_etiquetas)."""
    cfg = {"color": TENUE, "include_ticks": ticks, "stroke_width": 2.5}
    axx = dict(cfg)
    axy = dict(cfg)
    if numeros_x:
        axx = dict(cfg, include_ticks=True, numbers_to_include=numeros_x, font_size=22,
                   decimal_number_config={"num_decimal_places": 1})
    if numeros_y:
        axy = dict(cfg, include_ticks=True, numbers_to_include=numeros_y, font_size=22,
                   decimal_number_config={"num_decimal_places": 1})
    ax = Axes(x_range=x_range, y_range=y_range, x_length=x_len, y_length=y_len,
              axis_config=cfg, x_axis_config=axx, y_axis_config=axy, tips=True)
    ax.move_to(centro)
    g = VGroup(ax)
    if x_label:
        g.add(M(x_label, size=size_lab, color=TENUE).next_to(ax.x_axis.get_end(), DR, buff=0.12))
    if y_label:
        g.add(M(y_label, size=size_lab, color=TENUE).next_to(ax.y_axis.get_end(), UL, buff=0.12))
    return ax, g


def barras(get_valores, etiquetas, colores, base, alto_max=3.4, val_max=1.0, ancho=0.7, sep=1.15):
    """Barras verticales animadas. ``get_valores`` devuelve la lista de valores."""
    def construir():
        vals = get_valores()
        g = VGroup()
        for i, (v, c) in enumerate(zip(vals, colores)):
            h = max(min(v / val_max, 1.25) * alto_max, 0.002)
            r = Rectangle(width=ancho, height=h, color=c, fill_color=c, fill_opacity=0.75,
                          stroke_width=1.5)
            r.move_to(base + RIGHT * sep * i, aligned_edge=DOWN)
            g.add(r)
        return g
    rot_et = VGroup(*[M(e, size=32, color=c).move_to(base + RIGHT * sep * i + DOWN * 0.33)
                      for i, (e, c) in enumerate(zip(etiquetas, colores))])
    return always_redraw(construir), rot_et


# ----------------------------------------------------------------------------
# Tablas
# ----------------------------------------------------------------------------


def tabla(filas, cabeceras=None, colores=None, size=30, buff_col=1.1, buff_fil=0.3):
    """``filas`` = lista de listas de cadenas LaTeX (modo matemático o texto)."""
    cols = len(filas[0])
    colores = colores or [TEXTO] * cols
    celdas = []
    if cabeceras:
        celdas.append([X(r"\textbf{%s}" % c, size=size, color=colores[i]) for i, c in enumerate(cabeceras)])
    for f in filas:
        celdas.append([X(c, size=size, color=colores[i]) if isinstance(c, str) else c
                       for i, c in enumerate(f)])
    anchos = [max(celdas[r][c].width for r in range(len(celdas))) for c in range(cols)]
    altos = [max(celdas[r][c].height for c in range(cols)) for r in range(len(celdas))]
    g = VGroup()
    y = 0.0
    for r, fila in enumerate(celdas):
        x = 0.0
        for c, m in enumerate(fila):
            m.move_to([x + anchos[c] / 2, y - altos[r] / 2, 0])
            g.add(m)
            x += anchos[c] + buff_col
        y -= altos[r] + buff_fil
    if cabeceras:
        linea = Line(g.get_corner(UL) + DOWN * (altos[0] + buff_fil * 0.45),
                     g.get_corner(UR) + DOWN * (altos[0] + buff_fil * 0.45), color=TENUE)
        g.add(linea)
    return g.move_to(ORIGIN)


# ----------------------------------------------------------------------------
# Campos vectoriales y curvas
# ----------------------------------------------------------------------------


def campo(f, x_range=(-5, 5, 1.0), y_range=(-3, 3, 1.0), escala=0.5, color=AZUL,
          centro=ORIGIN, max_long=0.95, grosor=3, colorear=False):
    """Campo vectorial 2D. ``f(p)`` devuelve un np.array de 3 componentes."""
    g = VGroup()
    for x in np.arange(x_range[0], x_range[1] + 1e-9, x_range[2]):
        for y in np.arange(y_range[0], y_range[1] + 1e-9, y_range[2]):
            p = np.array([x, y, 0.0])
            v = np.asarray(f(p), float)
            n = np.linalg.norm(v)
            if n < 1e-9:
                continue
            L = min(n * escala, max_long)
            col = color
            if colorear:
                col = interpolate_color(ManimColor(AZUL), ManimColor(ROJO), min(n / 3.0, 1))
            g.add(flecha(centro + p, centro + p + v / n * L, color=col, grosor=grosor))
    return g


def curva(f, t_range, color=ORO, grosor=3, puntos=300):
    ts = np.linspace(t_range[0], t_range[1], puntos)
    return VMobject(color=color, stroke_width=grosor).set_points_smoothly([f(t) for t in ts])


# ----------------------------------------------------------------------------
# 3D: superficies, elipsoides, flechas
# ----------------------------------------------------------------------------


def flecha3d(p0, p1, escala=1.0, centro=ORIGIN, color=AZUL, grosor=5):
    return flecha(P3(np.asarray(p0, float), escala, centro),
                  P3(np.asarray(p1, float), escala, centro), color=color, grosor=grosor)


def malla(f, u_range, v_range, nu=18, nv=28, escala=1.0, centro=ORIGIN,
          color=AZUL, grosor=1.8, atenuar=True):
    """Malla de alambre de una superficie paramétrica f(u,v) -> np.array(3)."""
    g = VGroup()
    us = np.linspace(u_range[0], u_range[1], nu)
    vs = np.linspace(v_range[0], v_range[1], nv)

    def linea(puntos):
        prof = np.mean([a_camara(p)[2] for p in puntos])
        op = 1.0 if not atenuar else float(np.clip(0.28 + 0.72 * (prof + 1.2) / 2.4, 0.16, 1.0))
        m = VMobject(color=color, stroke_width=grosor, stroke_opacity=op)
        m.set_points_smoothly([P3(p, escala, centro) for p in puntos])
        return m, prof
    piezas = []
    for u in us:
        piezas.append(linea([f(u, v) for v in vs]))
    for v in vs[::2]:
        piezas.append(linea([f(u, v) for u in us]))
    for m, _ in sorted(piezas, key=lambda d: d[1]):
        g.add(m)
    return g


def elipsoide(semiejes, R=None, escala=1.0, centro=ORIGIN, color=LILA, nu=14, nv=24, grosor=1.8):
    a, b, c = semiejes
    R = np.eye(3) if R is None else R

    def f(u, v):
        p = np.array([a * np.sin(u) * np.cos(v), b * np.sin(u) * np.sin(v), c * np.cos(u)])
        return R @ p
    return malla(f, (1e-3, PI - 1e-3), (0, 2 * PI), nu=nu, nv=nv, escala=escala,
                 centro=centro, color=color, grosor=grosor)


def esfera_alambre(r=1.0, R=None, escala=1.0, centro=ORIGIN, color=AZUL, nu=12, nv=20):
    return elipsoide((r, r, r), R=R, escala=escala, centro=centro, color=color, nu=nu, nv=nv)


def ejes3d_pro(largo=2.4, escala=1.0, centro=ORIGIN, etiquetas=("x", "y", "z"), color=TENUE,
               grosor=3, size=30):
    g = VGroup()
    for i, nom in enumerate(etiquetas):
        v = np.zeros(3)
        v[i] = largo
        g.add(flecha3d(np.zeros(3), v, escala, centro, color=color, grosor=grosor))
        g.add(M(nom, size=size, color=color).move_to(P3(v * 1.13, escala, centro)))
    return g


# ----------------------------------------------------------------------------
# Diagrama de Minkowski
# ----------------------------------------------------------------------------


class Minkowski:
    """Diagrama espacio-temporal: eje horizontal x, eje vertical ct."""

    def __init__(self, centro=ORIGIN, escala=0.95, xmax=3.4, tmax=3.2, beta=0.6):
        self.c = np.asarray(centro, float)
        self.e = escala
        self.xmax, self.tmax, self.beta = xmax, tmax, beta

    def p(self, x, ct):
        return self.c + self.e * np.array([x, ct, 0.0])

    def ejes(self, color=TENUE, size=30, etiquetas=("x", "ct")):
        g = VGroup(flecha(self.p(-self.xmax, 0), self.p(self.xmax, 0), color=color, grosor=2.5),
                   flecha(self.p(0, -self.tmax), self.p(0, self.tmax), color=color, grosor=2.5))
        g.add(M(etiquetas[0], size=size, color=color).next_to(self.p(self.xmax, 0), DOWN, buff=0.12))
        g.add(M(etiquetas[1], size=size, color=color).next_to(self.p(0, self.tmax), LEFT, buff=0.12))
        return g

    def cono(self, color=ORO, opac=0.1):
        L = min(self.xmax, self.tmax)
        fut = Polygon(self.p(0, 0), self.p(L, L), self.p(-L, L), color=color,
                      fill_opacity=opac, stroke_width=0)
        pas = Polygon(self.p(0, 0), self.p(L, -L), self.p(-L, -L), color=color,
                      fill_opacity=opac, stroke_width=0)
        r1 = Line(self.p(-L, -L), self.p(L, L), color=color, stroke_width=2.5)
        r2 = Line(self.p(L, -L), self.p(-L, L), color=color, stroke_width=2.5)
        return VGroup(fut, pas, r1, r2)

    def ejes_primados(self, beta=None, color=VERDE, size=30):
        b = self.beta if beta is None else beta
        L = self.xmax
        xp = Line(self.p(-L, -b * L), self.p(L, b * L), color=color, stroke_width=3)
        tp = Line(self.p(-b * self.tmax, -self.tmax), self.p(b * self.tmax, self.tmax),
                  color=color, stroke_width=3)
        lx = M("x'", size=size, color=color).next_to(self.p(L, b * L), RIGHT, buff=0.1)
        lt = M("ct'", size=size, color=color).next_to(self.p(b * self.tmax, self.tmax), UP, buff=0.1)
        return VGroup(xp, tp, lx, lt)

    def hiperbola(self, s, tipo="temporal", color=LILA, rango=2.6, grosor=2):
        """s^2 = (ct)^2 - x^2 = ±s² (curvas de calibración)."""
        pts = []
        for u in np.linspace(-rango, rango, 160):
            if tipo == "temporal":
                x = s * np.sinh(u)
                ct = s * np.cosh(u)
            else:
                x = s * np.cosh(u)
                ct = s * np.sinh(u)
            if abs(x) <= self.xmax and abs(ct) <= self.tmax:
                pts.append(self.p(x, ct))
        if len(pts) < 2:
            return VGroup()
        return VMobject(color=color, stroke_width=grosor).set_points_smoothly(pts)

    def linea_universo(self, f, t_range, color=AZUL, grosor=4, puntos=200):
        ts = np.linspace(t_range[0], t_range[1], puntos)
        return VMobject(color=color, stroke_width=grosor).set_points_smoothly(
            [self.p(*f(t)) for t in ts])

    def simultaneas(self, beta=None, color=VERDE, n=3, opac=0.5):
        """Rectas de simultaneidad del sistema primado (paralelas a x')."""
        b = self.beta if beta is None else beta
        g = VGroup()
        for k in range(-n, n + 1):
            if k == 0:
                continue
            ct0 = k * self.tmax / (n + 0.5)
            g.add(Line(self.p(-self.xmax, ct0 - b * self.xmax), self.p(self.xmax, ct0 + b * self.xmax),
                       color=color, stroke_width=1.4, stroke_opacity=opac))
        return g


# ----------------------------------------------------------------------------
# Escena base ampliada
# ----------------------------------------------------------------------------


class LeccionPro(Leccion):
    """Lección con maquetación previa y bloques de alto nivel."""

    # -- títulos ------------------------------------------------------------
    def titulo(self, texto, narr=None, color=ORO, size=34):
        t = T(texto, size=size, color=color, bold=True)
        if t.width > 13.2:
            t.scale_to_fit_width(13.2)
        t.move_to([0, Y_TITULO, 0])
        if narr:
            self.decir(narr, FadeIn(t, shift=DOWN * 0.15))
        else:
            self.play(FadeIn(t, shift=DOWN * 0.15), run_time=0.5)
        return t

    # -- índice visual del capítulo ----------------------------------------
    def mapa(self, bloques, narraciones):
        """``bloques`` = [(titulo, [sub1, sub2, ...], color), ...]."""
        self.limpiar(cabecera=True)
        tit = T("Mapa del capítulo", size=36, color=ORO, bold=True).move_to([0, Y_TITULO + 0.2, 0])
        cajas = VGroup()
        for nombre, subs, col in bloques:
            cuerpo = VGroup(T(nombre, size=27, color=col, bold=True),
                            *[X(s, size=23, ancho=3.3) for s in subs])
            cuerpo.arrange(DOWN, buff=0.14)
            cajas.add(marco(cuerpo, color=col, buff=0.22))
        cajas.arrange(RIGHT, buff=0.35, aligned_edge=UP)
        _ajustar(cajas, ancho=13.6, alto=4.9, centro=np.array([0, 0.1, 0]))
        flechas = VGroup()
        for a, b in zip(cajas[:-1], cajas[1:]):
            flechas.add(flecha(a.get_right() + RIGHT * 0.02, b.get_left() - RIGHT * 0.02,
                               color=TENUE, grosor=3))
        with self.voz(narraciones[0]):
            self.play(FadeIn(tit), run_time=0.6)
        resto = narraciones[1:]
        grupos = np.array_split(np.arange(len(cajas)), max(1, len(resto)))
        for frase, idx in zip(resto, grupos):
            with self.voz(frase) as d:
                anim = [FadeIn(cajas[i], shift=UP * 0.2) for i in idx]
                anim += [GrowArrow(flechas[i - 1]) for i in idx if 0 < i <= len(flechas)]
                if anim:
                    self.play(LaggedStart(*anim, lag_ratio=0.3), run_time=min(d * 0.8, 3))
        self.wait(0.4)
        self.limpiar(cabecera=True)

    # -- listas maquetadas de antemano -------------------------------------
    def puntos(self, items, titulo=None, size=30, ancho=12.2, buff=0.3, color=ORO,
               x=None, anchura_caja=None, narr_titulo=None, alto=None, centro_y=None):
        """``items`` = [(tex, narración), ...]. Se maqueta todo antes de revelar."""
        objs = VGroup()
        for tex, _ in items:
            cont = X(tex, size=size, ancho=ancho) if isinstance(tex, str) else tex
            objs.add(vineta(cont, color=color))
        objs.arrange(DOWN, aligned_edge=LEFT, buff=buff)
        tit = None
        if titulo:
            tit = T(titulo, size=32, color=color, bold=True)
        grupo = VGroup(*([tit] if tit else []), objs)
        if tit:
            grupo.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        _ajustar(grupo, ancho=(anchura_caja or ANCHO),
                 alto=(ALTO - 0.1 if alto is None else alto),
                 centro=np.array([x if x is not None else 0,
                                  (Y_TOP + Y_BOT) / 2 if centro_y is None else centro_y, 0]))
        if tit:
            with self.voz(narr_titulo or (titulo + ".")):
                self.play(FadeIn(tit, shift=RIGHT * 0.2), run_time=0.6)
        for obj, (_, narr) in zip(objs, items):
            with self.voz(narr):
                self.play(FadeIn(obj, shift=RIGHT * 0.2), run_time=0.65)
        return grupo

    # -- derivación encadenada ---------------------------------------------
    def cadena(self, pasos, size=42, buff=0.42, x=0.0, centro_y=None, ancho=12.6,
               notas_x=None, color_final=ORO, alto=None):
        """Derivación: [(tex, narración, nota|None), ...]. Todos los pasos quedan
        visibles; el último se resalta."""
        cuerpos = VGroup()
        notas = []
        for p in pasos:
            tex, narr, nota = (p + (None,))[:3] if len(p) < 3 else p
            m = M(tex, size=size) if isinstance(tex, str) else tex
            cuerpos.add(m)
            notas.append(nota)
        cuerpos.arrange(DOWN, buff=buff)
        cy = centro_y if centro_y is not None else (Y_TOP + Y_BOT) / 2
        _ajustar(cuerpos, ancho=ancho, alto=(ALTO - 0.1 if alto is None else alto),
                 centro=np.array([x, cy, 0]))
        nx = notas_x if notas_x is not None else (cuerpos.get_right()[0] + 0.5)
        for i, (p, m) in enumerate(zip(pasos, cuerpos)):
            narr = p[1]
            nota = notas[i]
            extra = []
            if nota:
                n = X(nota, size=24, ancho=3.5, color=TENUE)
                n.next_to(m, RIGHT, buff=0.4)
                if n.get_right()[0] > X_DER:
                    n.next_to(m, DOWN, buff=0.12).align_to(m, LEFT)
                extra.append(FadeIn(n))
            with self.voz(narr) as d:
                if i == 0:
                    self.play(Write(m), *extra, run_time=min(1.8, max(d * 0.6, 0.8)))
                else:
                    self.play(FadeIn(m, shift=UP * 0.25), *extra,
                              run_time=min(1.2, max(d * 0.5, 0.6)))
        self.play(FadeIn(caja(cuerpos[-1], color=color_final)), run_time=0.5)
        return cuerpos

    # -- transformación de una ecuación en el sitio ------------------------
    def transformar(self, pasos, size=48, posicion=None, color_final=ORO):
        """Una sola ecuación que va cambiando (para manipulaciones algebraicas)."""
        pos = posicion if posicion is not None else np.array([0, (Y_TOP + Y_BOT) / 2, 0])
        actual = None
        for tex, narr in pasos:
            nuevo = M(tex, size=size).move_to(pos)
            if nuevo.width > ANCHO:
                nuevo.scale_to_fit_width(ANCHO)
            with self.voz(narr) as d:
                if actual is None:
                    self.play(Write(nuevo), run_time=min(2.0, d))
                else:
                    self.play(TransformMatchingTex(actual, nuevo), run_time=min(1.6, d))
            actual = nuevo
        self.play(FadeIn(caja(actual, color=color_final)), run_time=0.4)
        return actual

    # -- cajas laterales ----------------------------------------------------
    def nota(self, caja_mobj, narr, lado=RIGHT, ref=None, buff=0.4):
        if ref is not None:
            caja_mobj.next_to(ref, lado, buff=buff)
        self.decir(narr, FadeIn(caja_mobj, shift=-lado * 0.2))
        return caja_mobj

    # -- problema resuelto --------------------------------------------------
    def problema(self, enunciado, pasos, respuesta, narr_enunciado=None, titulo="Problema resuelto",
                 figura=None, narr_figura=None):
        """Problema completo: enunciado, resolución paso a paso y respuesta."""
        self.limpiar(cabecera=True)
        tit = T(titulo, size=32, color=ROSA, bold=True).move_to([0, Y_TITULO, 0])
        enun = X(enunciado, size=28, ancho=12.0)
        cuadro = marco(enun, color=ROSA, buff=0.25)
        cuadro.next_to(tit, DOWN, buff=0.3)
        if cuadro.width > ANCHO:
            cuadro.scale_to_fit_width(ANCHO)
        with self.voz(narr_enunciado or enunciado.replace("$", "")):
            self.play(FadeIn(tit), FadeIn(cuadro), run_time=0.8)
        if figura is not None:
            figura.next_to(cuadro, DOWN, buff=0.35)
            if figura.get_bottom()[1] < Y_BOT:
                figura.scale_to_fit_height(max(cuadro.get_bottom()[1] - Y_BOT - 0.3, 0.8))
                figura.next_to(cuadro, DOWN, buff=0.3)
            self.decir(narr_figura or "Hagamos un esquema.", FadeIn(figura))
            self.play(FadeOut(figura), run_time=0.4)
        cuerpos = VGroup(*[M(t, size=40) if isinstance(t, str) else t for t, _ in pasos])
        res = M(respuesta[0], size=44, color=VERDE)
        todo = VGroup(*cuerpos, res).arrange(DOWN, buff=0.33)
        tope = cuadro.get_bottom()[1] - 0.3
        _ajustar(todo, ancho=ANCHO, alto=tope - Y_BOT - 0.15,
                 centro=np.array([0, (tope + Y_BOT) / 2, 0]))
        for m, (_, narr) in zip(cuerpos, pasos):
            with self.voz(narr) as d:
                self.play(FadeIn(m, shift=UP * 0.2), run_time=min(1.1, max(d * 0.5, 0.5)))
        with self.voz(respuesta[1]):
            self.play(Write(res), run_time=0.9)
            self.play(FadeIn(caja(res, color=VERDE)), run_time=0.4)
        self.wait(0.6)

    # -- comparación en dos columnas ---------------------------------------
    def dos_columnas(self, izq, der, titulos=("", ""), colores=(AZUL, ROJO), narr=None):
        cols = VGroup()
        for cont, tit, col in ((izq, titulos[0], colores[0]), (der, titulos[1], colores[1])):
            g = VGroup()
            if tit:
                g.add(T(tit, size=28, color=col, bold=True))
            g.add(cont)
            g.arrange(DOWN, buff=0.3)
            cols.add(marco(g, color=col, buff=0.25))
        cols.arrange(RIGHT, buff=0.45)
        _ajustar(cols, ancho=ANCHO, alto=ALTO - 0.2)
        if narr:
            self.decir(narr, FadeIn(cols[0], shift=RIGHT * 0.2), FadeIn(cols[1], shift=LEFT * 0.2))
        else:
            self.play(FadeIn(cols), run_time=0.8)
        return cols

    # -- cierre de capítulo con formulario ---------------------------------
    def formulario(self, titulo, grupos, narraciones):
        """``grupos`` = [(subtitulo, [formulas...]), ...]."""
        self.limpiar(cabecera=True)
        tit = T(titulo, size=38, color=ORO, bold=True).move_to([0, Y_TITULO + 0.25, 0])
        bloques = VGroup()
        for sub, formulas in grupos:
            cuerpo = VGroup(T(sub, size=25, color=ORO, bold=True),
                            *[X(f, size=24, ancho=5.6) for f in formulas])
            cuerpo.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            bloques.add(marco(cuerpo, color=ORO, buff=0.2, opacidad=0.05))
        n = len(bloques)
        filas = 2 if n > 3 else 1
        por_fila = int(np.ceil(n / filas))
        rejilla = VGroup()
        for i in range(filas):
            fila = VGroup(*bloques[i * por_fila:(i + 1) * por_fila]).arrange(RIGHT, buff=0.3, aligned_edge=UP)
            rejilla.add(fila)
        rejilla.arrange(DOWN, buff=0.3)
        _ajustar(rejilla, ancho=13.8, alto=5.6, centro=np.array([0, -0.35, 0]))
        with self.voz(narraciones[0]):
            self.play(FadeIn(tit), run_time=0.6)
        resto = narraciones[1:]
        idxs = np.array_split(np.arange(n), max(1, len(resto)))
        for frase, idx in zip(resto, idxs):
            with self.voz(frase) as d:
                if len(idx):
                    self.play(LaggedStart(*[FadeIn(bloques[i], shift=UP * 0.15) for i in idx],
                                          lag_ratio=0.25), run_time=min(d * 0.75, 3))
        self.wait(1.2)


ajustar = _ajustar
