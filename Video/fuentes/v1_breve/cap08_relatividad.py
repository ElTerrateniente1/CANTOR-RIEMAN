"""Capítulo VIII. Mecánica relativista (§ 62 – § 71)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


class Cap08Relatividad(Leccion):
    CAP = "VIII"
    TITULO_CAP = "Mecánica relativista"

    def construct(self):
        self.portada(
            "VIII", "Mecánica relativista",
            ["§ 62. Teoría especial de la relatividad", "§ 63. Transformaciones de Lorentz",
             "§ 64. Corolarios de las transformaciones de Lorentz", "§ 65. Intervalo",
             "§ 66. Transformación y composición de velocidades",
             "§ 67. Expresión relativista para la cantidad de movimiento",
             "§ 68. Expresión relativista para la energía",
             "§ 69. Transformaciones de la cantidad de movimiento y de la energía",
             "§ 70. Interacción entre masa y energía", "§ 71. Partículas con masa en reposo nula"],
            ["Capítulo ocho: la mecánica relativista.",
             "Veremos por qué la mecánica de Newton falla a velocidades comparables con la de la luz, los postulados de "
             "Einstein, las transformaciones de Lorentz y sus consecuencias, el intervalo, la composición de velocidades, "
             "y las nuevas expresiones de la cantidad de movimiento y de la energía, incluida la famosa e igual a eme ce "
             "cuadrado.",
             "La mecánica clásica reaparecerá siempre como el caso límite de velocidades pequeñas."])
        self.s62()
        self.s63()
        self.s64()
        self.s65()
        self.s66()
        self.s67_68()
        self.s69()
        self.s70()
        self.s71()
        self.final()

    # ------------------------------------------------------------------ § 62
    def s62(self):
        self.seccion(62, "Teoría especial de la relatividad")
        self.lista([
            (r"Según Galileo, $\vb v=\vb v'+\vb V$: la luz debería tener distinta velocidad en distintos sistemas inerciales.",
             "Según la ley clásica de composición de velocidades, la luz debería moverse con distinta velocidad en distintos "
             "sistemas inerciales."),
            (r"Las ecuaciones de Maxwell (1864) dan $c\approx3\cdot10^8$ m/s y \textbf{no} son invariantes frente a las "
             r"transformaciones de Galileo: ¿existe un sistema privilegiado, el «éter»?",
             "Pero las ecuaciones del electromagnetismo de Maxwell dan para la luz una velocidad fija, ce, y no conservan su "
             "forma bajo las transformaciones de Galileo. Parecía existir un sistema privilegiado, el del supuesto éter, en "
             "el que la luz tendría velocidad ce."),
        ], titulo="El problema", inicio="El problema a finales del siglo diecinueve.", size=30)
        self.limpiar()

        tit = T("Experimento de Michelson y Morley (1887)", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        S = LEFT * 5.8 + DOWN * 0.8
        B = LEFT * 2.6 + DOWN * 0.8
        M1 = RIGHT * 0.2 + DOWN * 0.8
        M2 = LEFT * 2.6 + UP * 2.0
        D = LEFT * 2.6 + DOWN * 3.3
        fuente = Dot(S, radius=0.15, color=ORO)
        div = Line(B + np.array([-0.35, -0.35, 0]), B + np.array([0.35, 0.35, 0]), color=CIAN, stroke_width=5)
        e1 = Line(M1 + UP * 0.4, M1 + DOWN * 0.4, color=TEXTO, stroke_width=6)
        e2 = Line(M2 + LEFT * 0.4, M2 + RIGHT * 0.4, color=TEXTO, stroke_width=6)
        det = Square(side_length=0.4, color=VERDE, fill_opacity=0.5).move_to(D)
        etqs = VGroup(T("fuente", size=20, color=TENUE).next_to(fuente, DOWN), T("divisor", size=20, color=TENUE).next_to(div, DR, buff=0.05),
                      T("espejo", size=20, color=TENUE).next_to(e1, RIGHT), T("espejo", size=20, color=TENUE).next_to(e2, UP),
                      T("detector", size=20, color=TENUE).next_to(det, LEFT))
        rayos = VGroup(Line(S, B, color=ORO), Line(B, M1, color=ORO), Line(M1, B, color=ROJO).shift(DOWN * 0.08),
                       Line(B, M2, color=ORO), Line(M2, B, color=ROJO).shift(RIGHT * 0.08), Line(B, D, color=ROJO))
        txt = VGroup(
            X(r"Si la Tierra se moviera a través del éter, los tiempos de ida y vuelta en los dos brazos serían distintos "
              r"y, al girar el aparato, las franjas de interferencia se desplazarían.", size=27, ancho=5.8),
            X(r"Resultado: \textbf{ningún desplazamiento} (dentro de la precisión, muy inferior al esperado).", size=27, ancho=5.8, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 4.3 + DOWN * 0.3)
        self.decir("Michelson y Morley intentaron detectar el movimiento de la Tierra respecto del éter. Un rayo de luz se divide "
                   "en dos, que recorren dos brazos perpendiculares, se reflejan y vuelven a juntarse en un detector, donde "
                   "interfieren.", FadeIn(tit), FadeIn(fuente), Create(div), Create(e1), Create(e2), FadeIn(det), FadeIn(etqs),
                   LaggedStart(*[Create(r) for r in rayos], lag_ratio=0.3), run_time=4)
        self.decir("Si la Tierra se moviera respecto del éter, la luz tardaría tiempos distintos en los dos brazos, y al girar el "
                   "aparato las franjas de interferencia se desplazarían. No se observó ningún desplazamiento: no hay viento "
                   "de éter.", FadeIn(txt))
        self.limpiar()
        post = VGroup(
            tarjeta("1. Principio de relatividad", r"Todas las leyes de la naturaleza (no sólo las mecánicas) son iguales en todos los sistemas inerciales.", AZUL, 6.0, 2.4, 28),
            tarjeta("2. Constancia de la velocidad de la luz", r"La velocidad de la luz en el vacío es la misma en todos los sistemas inerciales y no depende del movimiento de la fuente.", ORO, 6.0, 2.4, 28),
        ).arrange(RIGHT, buff=0.4).shift(UP * 0.8)
        self.decir("Einstein, en mil novecientos cinco, resolvió el problema con dos postulados. Primero: el principio de "
                   "relatividad se extiende a todas las leyes de la naturaleza.", FadeIn(post[0], shift=UP * 0.2))
        self.decir("Segundo: la velocidad de la luz en el vacío es la misma en todos los sistemas inerciales, sin importar cómo "
                   "se mueva la fuente.", FadeIn(post[1], shift=UP * 0.2))
        nota = X(r"Precio: el tiempo deja de ser absoluto; la simultaneidad es relativa.", size=32, color=ROJO).shift(DOWN * 2.0)
        self.decir("Ambos postulados son incompatibles con la ley clásica de suma de velocidades. El precio es abandonar el "
                   "tiempo absoluto de Newton.", FadeIn(nota))
        self.limpiar()

        tit = T("La simultaneidad es relativa", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 1.6)
        t = ValueTracker(0)
        V = 0.45
        L = 3.0
        x0 = -2.2

        def escena():
            tt = t.get_value()
            xc = x0 + V * tt
            vag = Rectangle(width=2 * L, height=1.6, color=AZUL, fill_opacity=0.08).move_to([xc, -0.75, 0])
            g = VGroup(vag, Dot([xc, -0.75, 0], radius=0.08, color=ORO))
            if tt > 0:
                xl = x0 - tt
                xr = x0 + tt
                ext_izq = xc - L
                ext_der = xc + L
                xl_d = max(xl, ext_izq)
                xr_d = min(xr, ext_der)
                g.add(Dot([xl_d, -0.75, 0], radius=0.1, color=ORO), Dot([xr_d, -0.75, 0], radius=0.1, color=ORO))
                if xl <= ext_izq:
                    g.add(Dot([ext_izq, -0.75, 0], radius=0.18, color=ROJO))
                if xr >= ext_der:
                    g.add(Dot([ext_der, -0.75, 0], radius=0.18, color=VERDE))
            return g
        sc = always_redraw(escena)
        txt = VGroup(
            X(r"Desde el vagón: la luz llega a la vez a los dos extremos.", size=28, ancho=10.5),
            X(r"Desde el andén: la pared trasera va al encuentro de la luz y la recibe \textbf{antes} que la delantera.", size=28, ancho=10.5),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_edge(DOWN, buff=0.55).to_edge(LEFT, buff=0.8)
        self.decir("Una consecuencia inmediata. En el centro de un vagón que se mueve se enciende una lámpara. Para un "
                   "pasajero, la luz recorre la misma distancia hacia los dos extremos, con la misma velocidad: llega a la vez.",
                   FadeIn(tit), Create(suelo), FadeIn(sc), FadeIn(txt[0]))
        with self.voz("Pero visto desde el andén, la luz también va con velocidad ce en los dos sentidos, mientras la pared "
                      "trasera avanza hacia ella y la delantera se aleja. La luz llega antes atrás. Dos sucesos simultáneos en "
                      "un sistema no lo son en otro.") as d:
            self.play(t.animate.set_value(L / (1 - V) + 0.3), FadeIn(txt[1]), run_time=min(d, 6), rate_func=linear)
        sc.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 63
    def s63(self):
        self.seccion(63, "Transformaciones de Lorentz")
        pasos = [
            (r"x'=\gamma\,(x-Vt),\qquad x=\gamma\,(x'+Vt')", "Busquemos las transformaciones compatibles con los postulados. "
             "Deben ser lineales, por la homogeneidad del espacio y del tiempo, y reducirse a las de Galileo para velocidades "
             "pequeñas. Por el principio de relatividad, el mismo coeficiente gamma vale en ambos sentidos."),
            (r"x=ct,\quad x'=ct'\ \Rightarrow\ c^2tt'=\gamma^2(c-V)(c+V)\,tt'", "Ahora un destello sale del origen común en el "
             "instante cero. Por el segundo postulado, su frente cumple equis igual a ce te en ka, y equis prima igual a ce te "
             "prima en ka prima. Sustituyendo y multiplicando las dos ecuaciones,"),
            (r"\gamma=\frac{1}{\sqrt{1-V^2/c^2}}", "obtenemos el factor de Lorentz, gamma, igual a uno sobre la raíz de uno menos "
             "ve cuadrado sobre ce cuadrado."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=44, transformar=False)
        eqs = VGroup(
            M(r"x'=\frac{x-Vt}{\sqrt{1-V^2/c^2}},\quad y'=y,\quad z'=z,\quad t'=\frac{t-Vx/c^2}{\sqrt{1-V^2/c^2}}", size=40, color=ORO),
        ).shift(DOWN * 0.4)
        self.decir("Despejando también el tiempo, resultan las transformaciones de Lorentz. Lo nuevo es que el tiempo en ka "
                   "prima depende también de la posición: te prima igual a te menos ve equis sobre ce cuadrado, dividido por "
                   "la raíz.", Write(eqs[0]))
        self.play(FadeIn(caja(eqs[0])))
        notas = VGroup(
            X(r"Si $V\ll c$: $\gamma\to1$ y se recuperan las transformaciones de Galileo.", size=30),
            X(r"Para $V>c$ serían imaginarias: ningún sistema de referencia se mueve más rápido que la luz.", size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 2.3)
        self.decir("Si ve es mucho menor que ce, gamma tiende a uno y recuperamos a Galileo. Y si ve superara a ce, las "
                   "transformaciones darían valores imaginarios: la velocidad de la luz es una velocidad límite.", FadeIn(notas))
        self.limpiar()
        self.complemento()
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 7, 1], x_length=7, y_length=4.4, axis_config={"color": TENUE},
                  x_axis_config={"numbers_to_include": [0.2, 0.4, 0.6, 0.8, 1.0], "font_size": 24},
                  y_axis_config={"numbers_to_include": [1, 3, 5, 7], "font_size": 24}).shift(DOWN * 0.5 + LEFT * 1.5)
        g = ax.plot(lambda b: 1 / np.sqrt(1 - b * b), x_range=[0, 0.989, 0.002], color=ORO)
        lx = M("V/c", size=30).next_to(ax.x_axis.get_end(), DOWN)
        ly = M(r"\gamma", size=34).next_to(ax.y_axis.get_end(), LEFT)
        datos = X(r"$V=0{,}1c$: $\gamma=1{,}005$\\ $V=0{,}5c$: $\gamma=1{,}15$\\ $V=0{,}9c$: $\gamma=2{,}29$\\ $V=0{,}99c$: $\gamma=7{,}09$",
                  size=30).move_to(RIGHT * 4.6 + UP * 0.3)
        self.decir("Como complemento, la gráfica de gamma. Hasta un décimo de la velocidad de la luz, gamma difiere de uno en "
                   "medio por ciento: por eso la física cotidiana es newtoniana. Pero cerca de ce, gamma crece sin límite.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(g), FadeIn(datos), run_time=3)
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 64
    def s64(self):
        self.seccion(64, "Corolarios de las transformaciones de Lorentz")
        self.lista([
            (r"\textbf{Simultaneidad}: $\Delta t'=\gamma\left(\Delta t-\dfrac{V\Delta x}{c^2}\right)$; si $\Delta t=0$ y $\Delta x\ne0$, entonces $\Delta t'\ne0$.",
             "Primera consecuencia: la relatividad de la simultaneidad. Dos sucesos simultáneos en ka, pero en lugares "
             "distintos, no son simultáneos en ka prima."),
            (r"\textbf{Contracción de las longitudes}: $l=l_0\sqrt{1-V^2/c^2}$ \ ($l_0$: longitud propia, en reposo).",
             "Segunda: la contracción de las longitudes. Una barra que se mueve a lo largo de su longitud mide menos que en "
             "reposo, al medir sus dos extremos en el mismo instante. Las dimensiones transversales no cambian."),
            (r"\textbf{Dilatación del tiempo}: $\Delta t=\dfrac{\Delta\tau}{\sqrt{1-V^2/c^2}}$ \ ($\Delta\tau$: tiempo propio, medido por un reloj en reposo respecto del proceso).",
             "Y tercera: la dilatación del tiempo. Un proceso dura el mínimo, el tiempo propio, en el sistema en que ocurre en "
             "un mismo lugar; en cualquier otro sistema dura más."),
        ], titulo="Tres consecuencias", inicio="Tres consecuencias de las transformaciones de Lorentz.", size=30)
        self.limpiar()

        tit = T("El reloj de luz", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        H = 2.6
        C1 = LEFT * 5.0 + DOWN * 0.5
        t = ValueTracker(0)
        V = 0.6

        def reloj1():
            tt = t.get_value() % (2 * H)
            y = tt if tt < H else 2 * H - tt
            return VGroup(Line(C1 + LEFT * 0.5 + DOWN * H / 2, C1 + RIGHT * 0.5 + DOWN * H / 2, color=TEXTO, stroke_width=5),
                          Line(C1 + LEFT * 0.5 + UP * H / 2, C1 + RIGHT * 0.5 + UP * H / 2, color=TEXTO, stroke_width=5),
                          Dot(C1 + DOWN * H / 2 + UP * y, radius=0.1, color=ORO))
        r1 = always_redraw(reloj1)
        x2 = LEFT * 2.2 + DOWN * 0.5
        g = 1 / np.sqrt(1 - V * V)

        def p2(tt):
            per = 2 * H * g
            fase = tt % per
            yy = fase / g if fase < per / 2 else (per - fase) / g
            return x2 + RIGHT * V * tt + DOWN * H / 2 + UP * yy

        def reloj2():
            tt = t.get_value()
            xc = x2 + RIGHT * V * tt
            return VGroup(Line(xc + LEFT * 0.5 + DOWN * H / 2, xc + RIGHT * 0.5 + DOWN * H / 2, color=TEXTO, stroke_width=5),
                          Line(xc + LEFT * 0.5 + UP * H / 2, xc + RIGHT * 0.5 + UP * H / 2, color=TEXTO, stroke_width=5),
                          Dot(p2(tt), radius=0.1, color=ORO))
        r2 = always_redraw(reloj2)
        tr = TracedPath(lambda: p2(t.get_value()), stroke_color=ORO, stroke_width=2)
        l1 = T("en reposo", size=22).next_to(C1 + DOWN * H / 2, DOWN, buff=0.2)
        l2 = T("en movimiento (visto desde fuera)", size=22).next_to(x2 + DOWN * H / 2, DOWN, buff=0.2).shift(RIGHT * 2.0)
        eq = M(r"\left(\frac{c\Delta t}{2}\right)^2=\left(\frac{c\Delta\tau}{2}\right)^2+\left(\frac{V\Delta t}{2}\right)^2"
               r"\ \Rightarrow\ \Delta t=\frac{\Delta\tau}{\sqrt{1-V^2/c^2}}", size=34, color=ORO).to_edge(DOWN, buff=0.35)
        self.decir("Un reloj de luz lo hace evidente: un destello rebota entre dos espejos. En reposo, cada tic es un viaje "
                   "de ida y vuelta vertical.", FadeIn(tit), FadeIn(r1), FadeIn(l1))
        self.add(tr)
        with self.voz("Visto desde un sistema en el que el reloj se mueve, la luz recorre un camino en zigzag, más largo, con la "
                      "misma velocidad ce: cada tic dura más. Por el teorema de Pitágoras sale exactamente el factor gamma.") as d:
            self.play(FadeIn(r2), FadeIn(l2), run_time=0.6)
            self.play(t.animate.set_value(min(d - 0.8, 2 * H * g * 1.0)), run_time=max(d - 0.8, 3), rate_func=linear)
        self.play(Write(eq))
        for m in (r1, r2, tr):
            m.clear_updaters()
        self.limpiar()
        self.lista([
            (r"Los muones se crean a $\sim10$--$15$ km de altura y viven $\tau_0\approx2{,}2\ \mu$s en reposo.",
             "Una confirmación experimental: los muones. Se producen en la alta atmósfera, a unos diez o quince kilómetros, "
             "y en reposo viven en promedio dos coma dos microsegundos."),
            (r"Sin dilatación: recorrerían $c\tau_0\approx660$ m antes de desintegrarse.",
             "Sin dilatación del tiempo, aun moviéndose casi a la velocidad de la luz recorrerían unos seiscientos sesenta "
             "metros, y casi ninguno llegaría al suelo."),
            (r"Con $v=0{,}998c$: $\gamma\approx16$, viven $\approx35\ \mu$s y recorren $\approx10$ km: \textbf{llegan al suelo}, como se observa.",
             "Pero a cero coma novecientos noventa y ocho ce, gamma vale unos dieciséis, y su vida media en el sistema "
             "terrestre se alarga a unos treinta y cinco microsegundos: recorren unos diez kilómetros y llegan al suelo, "
             "como se observa. Desde el sistema del muón, lo que se contrae es el espesor de la atmósfera."),
        ], titulo="Ejemplo: los muones cósmicos", inicio="Un ejemplo real.", size=31)
        self.limpiar()

    # ------------------------------------------------------------------ § 65
    def s65(self):
        self.seccion(65, "Intervalo")
        pasos = [
            (r"s_{12}^2=c^2t_{12}^2-l_{12}^2", "Entre dos sucesos, separados un tiempo te uno dos y una distancia ele uno dos, "
             "definimos el intervalo: ese cuadrado igual a ce cuadrado te cuadrado menos ele cuadrado."),
            (r"c^2t'^2-l'^2=c^2t^2-l^2", "Usando las transformaciones de Lorentz se comprueba que el intervalo es invariante: "
             "tiene el mismo valor en todos los sistemas inerciales, aunque tiempos y distancias por separado cambien."),
        ]
        self.pasos(pasos, posicion=UP * 2.2, size=48)
        O = LEFT * 2.8 + DOWN * 1.4
        E = 2.3
        cono = VGroup(Polygon(O, O + np.array([E, E, 0]), O + np.array([-E, E, 0]), color=ORO, fill_opacity=0.12, stroke_width=0),
                      Polygon(O, O + np.array([E, -E, 0]), O + np.array([-E, -E, 0]), color=ORO, fill_opacity=0.12, stroke_width=0),
                      Line(O + np.array([-E, -E, 0]), O + np.array([E, E, 0]), color=ORO),
                      Line(O + np.array([E, -E, 0]), O + np.array([-E, E, 0]), color=ORO))
        ejes = VGroup(flecha(O + LEFT * 2.6, O + RIGHT * 2.8, color=TENUE, grosor=2), flecha(O + DOWN * 2.4, O + UP * 2.6, color=TENUE, grosor=2),
                      M("x", size=28, color=TENUE).next_to(O + RIGHT * 2.8, DOWN), M("ct", size=28, color=TENUE).next_to(O + UP * 2.6, LEFT))
        linea = VMobject(color=AZUL, stroke_width=4).set_points_smoothly([O + np.array([0.1, -2.3, 0]), O + np.array([-0.3, -1, 0]), O, O + np.array([0.5, 1.2, 0]), O + np.array([0.4, 2.3, 0])])
        A = Dot(O + np.array([0.4, 1.6, 0]), color=VERDE)
        Bd = Dot(O + np.array([2.2, 0.6, 0]), color=ROJO)
        txt = VGroup(
            X(r"$s^2>0$: \textbf{temporal}; puede haber relación causal; existe un sistema en que ocurren en el mismo lugar.", size=27, ancho=6.0, color=VERDE),
            X(r"$s^2<0$: \textbf{espacial}; no puede haber relación causal; existe un sistema en que son simultáneos.", size=27, ancho=6.0, color=ROJO),
            X(r"$s^2=0$: \textbf{nulo}; los une una señal luminosa.", size=27, ancho=6.0, color=ORO),
            X(r"Tiempo propio: $\dd\tau=\dd s/c$.", size=27, ancho=6.0),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 3.7 + DOWN * 1.2)
        self.decir("En un diagrama con ce te en vertical y equis en horizontal, la luz que sale del origen describe las "
                   "diagonales: el cono de luz. La historia de una partícula, su línea de universo, siempre queda dentro.",
                   FadeIn(ejes), FadeIn(cono), Create(linea), run_time=2.5)
        self.decir("Si el intervalo al cuadrado es positivo, es de tipo temporal: el suceso está dentro del cono, y puede ser "
                   "efecto del origen. Si es negativo, es espacial: ninguna señal puede conectarlos, y su orden temporal "
                   "depende del sistema. Si es nulo, los une un rayo de luz.", FadeIn(A), FadeIn(Bd), FadeIn(txt[:3]), run_time=2)
        self.decir("Además, el intervalo a lo largo de la línea de universo, dividido por ce, es el tiempo propio que marca un "
                   "reloj que viaja con la partícula.", FadeIn(txt[3]))
        self.limpiar()

    # ------------------------------------------------------------------ § 66
    def s66(self):
        self.seccion(66, "Transformación y composición de velocidades")
        pasos = [
            (r"\dd x=\gamma(\dd x'+V\dd t'),\qquad \dd t=\gamma\left(\dd t'+\frac{V}{c^2}\dd x'\right)", "Diferenciamos las "
             "transformaciones inversas de Lorentz y dividimos dx entre dt."),
            (r"v_x=\frac{v_x'+V}{1+Vv_x'/c^2},\qquad v_y=\frac{v_y'\sqrt{1-V^2/c^2}}{1+Vv_x'/c^2}", "Resulta la ley relativista "
             "de composición de velocidades. Para velocidades pequeñas, el denominador es casi uno y recuperamos la suma de "
             "Galileo."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=42, transformar=False)
        ejemplos = VGroup(
            X(r"$v_x'=0{,}9c$, \ $V=0{,}9c$: \ $v_x=\dfrac{1{,}8c}{1+0{,}81}\approx0{,}994\,c$ \ (no $1{,}8c$)", size=32),
            X(r"$v_x'=c$: \ $v_x=\dfrac{c+V}{1+V/c}=c$ \ para cualquier $V$: \textbf{se cumple el segundo postulado}.", size=32, color=ORO),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).shift(DOWN * 1.2)
        self.decir("Ejemplo: dos velocidades de cero coma nueve ce se componen en cero coma novecientos noventa y cuatro ce, no "
                   "en uno coma ocho ce.", FadeIn(ejemplos[0]))
        self.decir("Y si lo que se mueve es la luz, el resultado es ce para cualquier ve: la ley es coherente con el segundo "
                   "postulado. Ninguna composición de velocidades menores que ce da una velocidad mayor que ce.", FadeIn(ejemplos[1]))
        self.limpiar()

    # ------------------------------------------------------------------ § 67-68
    def s67_68(self):
        self.seccion(67, "Expresión relativista para la cantidad de movimiento")
        pasos = [
            (r"\vb p=\frac{m\vb v}{\sqrt{1-v^2/c^2}}", "Para que la cantidad de movimiento de un sistema cerrado se conserve en "
             "todos los sistemas inerciales, la expresión eme ve debe modificarse: pe es eme ve dividido por la raíz de uno "
             "menos ve cuadrado sobre ce cuadrado. Para ve pequeña, vuelve a ser eme ve."),
            (r"\frac{\dd\vb p}{\dd t}=\vb F", "La ecuación del movimiento conserva la forma de Newton, la derivada de pe es "
             "efe; pero ya no equivale a eme doble ve igual a efe."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=50)
        nota = X(r"Aquí $m$ es la masa en reposo, un invariante. Algunos textos (incluidas ediciones antiguas) llaman "
                 r"«masa relativista» a $m/\sqrt{1-v^2/c^2}$; hoy se prefiere evitar ese término.", size=27, ancho=11, color=TENUE)
        nota.to_edge(DOWN, buff=0.6)
        self.decir("Un aviso sobre notación: aquí eme es la masa en reposo, que no depende de la velocidad. Algunos libros, "
                   "sobre todo antiguos, llaman masa relativista al cociente eme sobre la raíz; no estoy seguro de qué "
                   "convenio sigue exactamente esta edición de Saveliev, así que conviene comprobarlo en el texto. La física "
                   "es la misma.", FadeIn(nota))
        self.play(FadeOut(nota))
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 2.2, 0.5], x_length=7, y_length=2.8,
                  axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 1.6 + LEFT * 1.0)
        gN = ax.plot(lambda t: t * 0.6, x_range=[0, 3.6], color=TENUE)
        gR = ax.plot(lambda t: 0.6 * t / np.sqrt(1 + (0.6 * t) ** 2), x_range=[0, 6], color=ORO)
        c = DashedLine(ax.c2p(0, 1), ax.c2p(6, 1), color=ROJO)
        lc = M("c", size=30, color=ROJO).next_to(c, RIGHT, buff=0.1)
        lx = M("t", size=28).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("v", size=28).next_to(ax.y_axis.get_end(), LEFT)
        leyenda = X(r"{\color[HTML]{8D98A8}Newton} \quad {\color[HTML]{F2C14E}relativista}", size=28).next_to(ax, RIGHT, buff=0.2).shift(UP * 0.8)
        self.decir("Consecuencia: con una fuerza constante, según Newton la velocidad crecería sin límite. Relativísticamente, "
                   "la cantidad de movimiento crece linealmente, pero la velocidad se acerca a ce sin alcanzarla nunca.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(gN), Create(c), FadeIn(lc), Create(gR), FadeIn(leyenda), run_time=3)

        self.seccion(68, "Expresión relativista para la energía")
        pasos = [
            (r"\dd T=\vb F\dd\vb s=\vb v\,\dd\vb p", "Como antes, el incremento de energía cinética es el trabajo: efe d ese, "
             "que es ve d pe."),
            (r"T=\frac{mc^2}{\sqrt{1-v^2/c^2}}-mc^2", "Integrando con la nueva expresión de pe, la energía cinética resulta la "
             "diferencia entre dos términos."),
            (r"E=\frac{mc^2}{\sqrt{1-v^2/c^2}}=T+mc^2", "Einstein interpretó el primero como la energía total de la partícula, "
             "y el segundo, eme ce cuadrado, como su energía en reposo: un cuerpo tiene energía por el solo hecho de tener "
             "masa."),
            (r"T\approx\frac{mv^2}{2}+\frac{3}{8}\frac{mv^4}{c^2}+\dots", "Desarrollando en serie para velocidades pequeñas, el "
             "primer término es eme ve cuadrado medios: la energía cinética clásica."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=48)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 3, 1], x_length=7, y_length=3.0,
                  axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 1.6 + LEFT * 1.0)
        gN = ax.plot(lambda b: 0.5 * b * b, x_range=[0, 1], color=TENUE)
        gR = ax.plot(lambda b: 1 / np.sqrt(1 - b * b) - 1, x_range=[0, 0.97, 0.002], color=ORO)
        lx = M("v/c", size=28).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("T/mc^2", size=28).next_to(ax.y_axis.get_end(), LEFT)
        leyenda = X(r"{\color[HTML]{8D98A8}$mv^2/2$} \quad {\color[HTML]{F2C14E}relativista}", size=28).next_to(ax, RIGHT, buff=0.2).shift(UP * 0.8)
        self.decir("En la gráfica, las dos expresiones coinciden a velocidades pequeñas, pero la relativista crece sin límite "
                   "al acercarse a ce: para alcanzar la velocidad de la luz haría falta una energía infinita.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(gN), Create(gR), FadeIn(leyenda), run_time=3)
        self.limpiar()

    # ------------------------------------------------------------------ § 69
    def s69(self):
        self.seccion(69, "Transformaciones de la cantidad de movimiento y de la energía")
        eqs = VGroup(
            M(r"p_x'=\frac{p_x-VE/c^2}{\sqrt{1-V^2/c^2}},\quad p_y'=p_y,\quad p_z'=p_z,\quad E'=\frac{E-Vp_x}{\sqrt{1-V^2/c^2}}", size=38),
        ).shift(UP * 1.8)
        self.decir("La cantidad de movimiento y la energía también se transforman al cambiar de sistema inercial, y lo hacen "
                   "exactamente como las coordenadas y el tiempo: pe equis con equis, y e sobre ce con ce te.", Write(eqs[0]))
        pasos = [
            (r"E^2-p^2c^2=m^2c^4", "Por eso, igual que el intervalo, la combinación e cuadrado menos pe cuadrado ce cuadrado es un "
             "invariante: vale eme cuadrado ce a la cuarta en todos los sistemas."),
            (r"E=\sqrt{p^2c^2+m^2c^4},\qquad \vb p=\frac{E\,\vb v}{c^2}", "De aquí, la energía en función de la cantidad de "
             "movimiento, y una relación muy útil: pe es e ve sobre ce cuadrado."),
        ]
        self.pasos(pasos, posicion=DOWN * 0.6, size=50)
        nota = X(r"$(E/c,\ p_x,\ p_y,\ p_z)$ forman un \textbf{cuadrivector}, como $(ct,\ x,\ y,\ z)$.", size=30, color=CIAN).to_edge(DOWN, buff=0.7)
        self.decir("En el lenguaje de Minkowski, la energía sobre ce y las tres componentes de pe forman un cuadrivector, el "
                   "cuadrimomento.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 70
    def s70(self):
        self.seccion(70, "Interacción entre masa y energía")
        pasos = [
            (r"\Delta E=\Delta m\,c^2", "Si un cuerpo en reposo gana o pierde energía, su masa cambia en delta e sobre ce "
             "cuadrado. La masa de un sistema no es simplemente la suma de las masas de sus partes."),
            (r"E_{\text{enl}}=\Big(\sum m_i-M\Big)c^2", "En un sistema ligado, como un núcleo atómico, la masa es menor que la "
             "suma de las masas de sus componentes libres. La diferencia, el defecto de masa, por ce cuadrado, es la energía "
             "de enlace."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=50)
        self.limpiar()
        self.lista([
            (r"Deuterón: $m_p+m_n-m_d\approx0{,}0024$ u $\Rightarrow$ $E_{\text{enl}}\approx2{,}2$ MeV.",
             "Ejemplos. En el deuterón, un protón y un neutrón unidos, el defecto de masa es de unas dos milésimas de unidad "
             "de masa atómica, lo que corresponde a dos coma dos megaelectronvoltios."),
            (r"Fisión de un núcleo de $^{235}$U: $\approx200$ MeV, cerca del $0{,}1$~\% de su energía en reposo.",
             "En la fisión de un núcleo de uranio doscientos treinta y cinco se liberan unos doscientos megaelectronvoltios, "
             "aproximadamente una milésima de su energía en reposo."),
            (r"Calentar 1 kg de agua 100 K: $\Delta E\approx4{,}2\cdot10^5$ J $\Rightarrow$ $\Delta m\approx5\cdot10^{-12}$ kg (inmedible).",
             "En cambio, en los procesos químicos y térmicos el cambio de masa es inmedible: calentar un kilogramo de agua cien "
             "grados aumenta su masa en unos cinco billonésimos de kilogramo."),
            (r"El Sol radia $\approx3{,}8\cdot10^{26}$ W: pierde $\approx4\cdot10^9$ kg de masa por segundo.",
             "Y el Sol, que radia unos tres coma ocho por diez a la veintiséis vatios, pierde unos cuatro millones de toneladas "
             "de masa cada segundo."),
        ], size=29, buff=0.28)
        self.limpiar()

    # ------------------------------------------------------------------ § 71
    def s71(self):
        self.seccion(71, "Partículas con masa en reposo nula")
        pasos = [
            (r"m=0\ \Rightarrow\ E=pc", "La relación entre energía y cantidad de movimiento admite partículas con masa en reposo "
             "nula: para ellas, e igual a pe ce."),
            (r"\vb p=\frac{E\vb v}{c^2}\ \Rightarrow\ v=c", "Y como pe es e ve sobre ce cuadrado, su velocidad es siempre ce, en "
             "todos los sistemas inerciales. No pueden estar en reposo ni frenarse."),
            (r"E=h\nu=\hbar\omega,\qquad p=\frac{h\nu}{c}=\frac{h}{\lambda}", "El ejemplo es el fotón, el cuanto de luz, con "
             "energía hache ni y cantidad de movimiento hache sobre lambda, donde hache es la constante de Planck."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=50)
        nota = X(r"\emph{Actualización}: en 1984 se discutía si los neutrinos tenían masa nula; las oscilaciones de neutrinos "
                 r"(detectadas en 1998; premio Nobel 2015) muestran que su masa es pequeña pero \textbf{no nula}. "
                 r"Sin masa: el fotón y el gluón.", size=28, ancho=12.5, color=CIAN).to_edge(DOWN, buff=0.6)
        self.complemento("Actualización")
        self.decir("Una actualización respecto de la época del libro: entonces se discutía si los neutrinos tenían masa nula. Las "
                   "oscilaciones de neutrinos, observadas desde mil novecientos noventa y ocho, demuestran que tienen una masa "
                   "muy pequeña, pero no nula. Las partículas sin masa conocidas son el fotón y el gluón.", FadeIn(nota))
        self.fin_complemento()

    def final(self):
        self.resumen("Resumen del capítulo VIII", [
            r"Postulados: relatividad de todas las leyes y $c$ igual en todo sistema inercial (Michelson--Morley).",
            r"Lorentz: $x'=\gamma(x-Vt)$, $t'=\gamma(t-Vx/c^2)$, $\gamma=1/\sqrt{1-V^2/c^2}$.",
            r"Simultaneidad relativa; $l=l_0/\gamma$; $\Delta t=\gamma\Delta\tau$ (muones).",
            r"Intervalo invariante $s^2=c^2t^2-l^2$; temporal, espacial, nulo.",
            r"$v_x=(v_x'+V)/(1+Vv_x'/c^2)$: $c$ es la velocidad límite.",
            r"$\vb p=\gamma m\vb v$, $E=\gamma mc^2$, $T=E-mc^2$; $E^2-p^2c^2=m^2c^4$.",
            r"$\Delta E=\Delta m\,c^2$: defecto de masa; $m=0\Rightarrow E=pc$, $v=c$.",
        ], ["Resumamos el capítulo ocho.",
            "Los postulados de Einstein llevan a las transformaciones de Lorentz, que se reducen a las de Galileo para "
            "velocidades pequeñas.",
            "De ellas salen la relatividad de la simultaneidad, la contracción de las longitudes y la dilatación del tiempo; "
            "lo que no cambia es el intervalo.",
            "Las velocidades se componen sin superar nunca a ce, y la cantidad de movimiento y la energía adoptan nuevas "
            "expresiones.",
            "La energía en reposo, eme ce cuadrado, explica la energía nuclear, y las partículas sin masa viajan siempre a la "
            "velocidad de la luz."])
        self.cierre("En el último capítulo del bloque de mecánica estudiaremos el movimiento de los líquidos: la hidrodinámica.")
