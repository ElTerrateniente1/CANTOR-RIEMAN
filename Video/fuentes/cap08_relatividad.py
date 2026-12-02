"""Capítulo VIII. Mecánica relativista (§ 62 – § 71). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


class Cap08Relatividad(LeccionPro):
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
             "Este capítulo no corrige un detalle de la mecánica de Newton: corrige sus cimientos. Vamos a renunciar "
             "al tiempo absoluto, y a cambio obtendremos una teoría que funciona a cualquier velocidad.",
             "Conviene decir desde el principio qué no cambia. Las tres leyes de conservación del capítulo tres "
             "sobreviven intactas. Lo que cambia son las expresiones de la cantidad de movimiento y de la energía, "
             "y la relación entre el espacio y el tiempo."])
        self.mapa(
            [("El problema", ["Maxwell y el éter", "Michelson-Morley"], TENUE),
             ("Postulados", ["relatividad", r"$c$ invariante"], ORO),
             ("Cinemática", ["Lorentz", "simultaneidad, longitud, tiempo", "intervalo"], AZUL),
             ("Dinámica", [r"$\vb p=\gamma m\vb v$", r"$E=\gamma mc^2$", r"$E^2-p^2c^2=m^2c^4$"], ROJO),
             ("Consecuencias", [r"$\Delta E=\Delta mc^2$", r"$m=0\Rightarrow v=c$"], VERDE)],
            ["El plan del capítulo es histórico y lógico a la vez.",
             "Primero el conflicto que había a finales del siglo diecinueve, y los dos postulados con los que Einstein "
             "lo resolvió. De ellos salen las transformaciones de Lorentz y toda la cinemática nueva.",
             "Después la dinámica: cómo hay que redefinir la cantidad de movimiento y la energía para que las leyes de "
             "conservación sigan en pie. Y por último, las consecuencias."])
        self.s62()
        self.s63()
        self.s64()
        self.s65()
        self.s66()
        self.s67()
        self.s68()
        self.s69()
        self.s70()
        self.s71()
        self.final()

    # ================================================================== § 62
    def s62(self):
        self.seccion(62, "Teoría especial de la relatividad")
        self.titulo("El conflicto de 1900")
        pts = [(r"La mecánica de Newton es \textbf{invariante} frente a las transformaciones de Galileo. El "
                r"electromagnetismo de Maxwell (1864), \textbf{no}.",
                "A finales del siglo diecinueve la física tenía dos edificios, y no encajaban. La mecánica de Newton "
                "conserva su forma al pasar de un sistema inercial a otro mediante las transformaciones de Galileo. "
                "Las ecuaciones de Maxwell, no."),
               (r"Las ecuaciones de Maxwell predicen ondas que viajan a $c=1/\sqrt{\varepsilon_0\mu_0}\approx3\cdot10^8$ "
                r"m/s, \emph{sin decir respecto de qué}.",
                "Y hay algo peor: las ecuaciones de Maxwell predicen ondas electromagnéticas que viajan a una "
                "velocidad determinada por dos constantes del vacío. Pero no dicen respecto de qué sistema de "
                "referencia."),
               (r"Salida natural: existe un medio, el \textbf{éter}, en reposo absoluto, donde la luz vale $c$. En "
                r"cualquier otro sistema debería valer $c\pm V$.",
                "La salida natural era suponer un medio, el éter, en el que la luz valiera ce. En cualquier otro "
                "sistema debería valer ce más o menos la velocidad relativa. Y eso es medible: la Tierra se mueve a "
                "treinta kilómetros por segundo alrededor del Sol.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.38)
        self.limpiar()
        self.titulo("Michelson y Morley (1887)")
        B = LEFT * 2.6 + DOWN * 0.6
        S = B + LEFT * 3.1
        M1 = B + RIGHT * 2.7
        M2 = B + UP * 2.4
        D = B + DOWN * 2.3
        fuente = VGroup(Dot(S, radius=0.14, color=ORO), T("fuente", size=20, color=TENUE).next_to(S, DOWN, buff=0.15))
        div = Line(B + np.array([-0.38, -0.38, 0]), B + np.array([0.38, 0.38, 0]), color=CIAN, stroke_width=5)
        ldiv = T("divisor", size=20, color=TENUE).next_to(div, DR, buff=0.08)
        e1 = VGroup(Line(M1 + UP * 0.45, M1 + DOWN * 0.45, color=TEXTO, stroke_width=7),
                    T("espejo", size=20, color=TENUE).next_to(M1, RIGHT, buff=0.12))
        e2 = VGroup(Line(M2 + LEFT * 0.45, M2 + RIGHT * 0.45, color=TEXTO, stroke_width=7),
                    T("espejo", size=20, color=TENUE).next_to(M2, UP, buff=0.12))
        det = VGroup(Square(side_length=0.45, color=VERDE, fill_opacity=0.5).move_to(D),
                     T("detector", size=20, color=TENUE).next_to(D, DOWN, buff=0.12))
        rayos = VGroup(Line(S, B, color=ORO), Line(B, M1, color=ORO),
                       Line(M1, B, color=ROJO).shift(DOWN * 0.09), Line(B, M2, color=ORO),
                       Line(M2, B, color=ROJO).shift(RIGHT * 0.09), Line(B, D, color=ROJO))
        vT = flecha(np.array([-6.35, 2.35, 0]), np.array([-4.65, 2.35, 0]), color=LILA, grosor=4)
        lvT = X(r"movimiento de la Tierra respecto del éter", size=21, ancho=2.6,
                color=LILA).next_to(vT, DOWN, buff=0.1)
        txt = VGroup(
            X(r"Un rayo se divide, recorre dos brazos perpendiculares, vuelve e \textbf{interfiere}.", size=27, ancho=4.9),
            X(r"Si hubiera éter, los tiempos de ida y vuelta diferirían en $\Delta t\approx\dfrac{L}{c}\dfrac{V^2}{c^2}$; "
              r"al \emph{girar} el aparato $90^\circ$ las franjas deberían desplazarse.", size=27, ancho=4.9),
            X(r"Desplazamiento esperado: $\sim0{,}4$ franjas. \ Observado: $<0{,}02$ (y «probablemente» "
              r"$<0{,}01$). \textbf{Nada}.", size=27, ancho=4.9, color=ORO),
            X(r"Repetido durante décadas, con precisión creciente, siempre con el mismo resultado.", size=26, ancho=4.9, color=TENUE),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.0, 0.3, 0])
        self.decir("Michelson y Morley diseñaron el experimento decisivo. Un rayo de luz se divide en dos, cada uno "
                   "recorre un brazo perpendicular, se reflejan, vuelven y se recombinan produciendo franjas de "
                   "interferencia.",
                   FadeIn(fuente), Create(div), FadeIn(ldiv), FadeIn(e1), FadeIn(e2), FadeIn(det),
                   LaggedStart(*[Create(r) for r in rayos], lag_ratio=0.25), FadeIn(txt[0]), run_time=4)
        self.decir("Si existiera el éter, los tiempos de recorrido serían distintos en los dos brazos, con una "
                   "diferencia proporcional al cuadrado de ve sobre ce. Al girar el aparato noventa grados, las "
                   "franjas deberían desplazarse.", GrowArrow(vT), FadeIn(lvT), FadeIn(txt[1]), run_time=2.5)
        self.decir("El desplazamiento esperado era de unas cuatro décimas de franja, perfectamente medible. Lo "
                   "observado fue menos de dos centésimas, y según los propios autores probablemente menos de una: "
                   "nada. El experimento se ha repetido durante más de un "
                   "siglo con precisión creciente, y el resultado es siempre el mismo.", FadeIn(txt[2:]), run_time=3)
        self.limpiar()
        self.titulo("Los dos postulados de Einstein (1905)")
        post = VGroup(
            marco(VGroup(T("1. Principio de relatividad", size=27, color=AZUL, bold=True),
                         X(r"\textbf{Todas} las leyes de la naturaleza —no sólo las mecánicas— tienen la misma forma "
                           r"en todos los sistemas inerciales.", size=27, ancho=4.9)).arrange(DOWN, buff=0.2), color=AZUL),
            marco(VGroup(T("2. Constancia de c", size=27, color=ORO, bold=True),
                         X(r"La velocidad de la luz en el vacío es la misma en todos los sistemas inerciales, y no "
                           r"depende del movimiento de la fuente.", size=27, ancho=4.9)).arrange(DOWN, buff=0.2), color=ORO),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.5, 0])
        self.decir("Einstein no intentó explicar el resultado nulo: lo tomó como punto de partida. Su primer "
                   "postulado extiende el principio de relatividad de Galileo de la mecánica a toda la física.",
                   FadeIn(post[0]))
        self.decir("El segundo afirma que la velocidad de la luz es la misma en todos los sistemas inerciales, sin "
                   "importar cómo se mueva la fuente. Esto contradice frontalmente la suma de velocidades de "
                   "Galileo.", FadeIn(post[1]))
        s = sutileza(r"Los dos postulados son \emph{incompatibles} con la ley clásica $\vb v=\vb v'+\vb V$. Algo tiene "
                     r"que ceder, y Einstein identificó qué: la hipótesis oculta de que el tiempo es el mismo en "
                     r"todos los sistemas, $t=t'$. \textbf{El tiempo absoluto es la víctima.}", ancho=11.0)
        s.move_to([0, -1.9, 0])
        self.decir("Los dos postulados juntos son incompatibles con la suma clásica de velocidades. Algo tiene que "
                   "ceder, y Einstein identificó exactamente qué: la hipótesis oculta, nunca discutida desde Newton, "
                   "de que el tiempo es el mismo para todos. El tiempo absoluto es la víctima.", FadeIn(s), run_time=3)
        self.limpiar()
        self.titulo("La simultaneidad deja de ser absoluta")
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 2.2)
        t = ValueTracker(0)
        V = 0.42
        L = 2.9
        x0 = -1.8

        def escena():
            tt = t.get_value()
            xc = x0 + V * tt
            vag = Rectangle(width=2 * L, height=1.5, color=AZUL, fill_opacity=0.07).move_to([xc, -1.45, 0])
            g = VGroup(vag, Dot([xc, -1.45, 0], radius=0.09, color=ORO))
            if tt > 0:
                xl, xr = x0 - tt, x0 + tt
                ei, ed = xc - L, xc + L
                g.add(Dot([max(xl, ei), -1.45, 0], radius=0.11, color=ORO),
                      Dot([min(xr, ed), -1.45, 0], radius=0.11, color=ORO))
                if xl <= ei:
                    g.add(Dot([ei, -1.45, 0], radius=0.2, color=ROJO))
                if xr >= ed:
                    g.add(Dot([ed, -1.45, 0], radius=0.2, color=VERDE))
            return g
        sc = always_redraw(escena)
        txt = VGroup(
            X(r"Una lámpara en el centro de un vagón se enciende.", size=28, ancho=11.5),
            X(r"\textbf{Para el pasajero}: la luz recorre lo mismo hacia los dos extremos, con la misma $c$. Llega "
              r"\emph{a la vez}.", size=28, ancho=11.5, color=AZUL),
            X(r"\textbf{Para el andén}: la luz también va a $c$ en ambos sentidos, pero la pared trasera \emph{va al "
              r"encuentro} y la delantera \emph{huye}. Llega \textbf{antes} atrás.", size=28, ancho=11.5, color=ROJO),
            X(r"Dos sucesos simultáneos en un sistema \textbf{no lo son} en otro. La simultaneidad es relativa.",
              size=28, ancho=11.5, color=ORO),
        ).arrange(DOWN, buff=0.22).move_to([0, 1.4, 0])
        with self.voz("Aquí está el experimento mental que lo decide todo. Una lámpara en el centro de un vagón se "
                      "enciende. Para el pasajero, la luz recorre la misma distancia hacia los dos extremos, con la "
                      "misma velocidad, y llega a la vez.") as d:
            self.play(Create(suelo), FadeIn(sc), FadeIn(txt[:2]), run_time=1.2)
            self.play(t.animate.set_value(L / (1 - V) * 0.55), run_time=min(d - 1.4, 3), rate_func=linear)
        with self.voz("Pero desde el andén la luz también viaja a ce en los dos sentidos, mientras la pared trasera "
                      "avanza hacia ella y la delantera se aleja. La luz llega antes atrás. No es una ilusión óptica "
                      "ni un retraso de la señal: los dos observadores están en desacuerdo sobre qué es simultáneo.") as d:
            self.play(FadeIn(txt[2]), run_time=0.8)
            self.play(t.animate.set_value(L / (1 - V) + 0.4), run_time=min(d - 1.2, 4), rate_func=linear)
        sc.clear_updaters()
        self.play(FadeIn(txt[3]), run_time=0.8)
        self.wait(0.6)
        self.limpiar()

    # ================================================================== § 63
    def s63(self):
        self.seccion(63, "Transformaciones de Lorentz")
        pasos = [(r"x'=\gamma\,(x-Vt),\qquad x=\gamma\,(x'+Vt')",
                  "Busquemos las transformaciones compatibles con los postulados. Deben ser lineales, porque el "
                  "espacio y el tiempo son homogéneos; y por el principio de relatividad el mismo coeficiente gamma "
                  "debe valer en los dos sentidos, ya que ninguno de los dos sistemas es privilegiado."),
                 (r"\text{Destello en }t=t'=0:\qquad x=ct,\quad x'=ct'",
                  "Ahora imponemos el segundo postulado. En el instante en que coinciden los orígenes sale un "
                  "destello. Su frente avanza a ce en los dos sistemas."),
                 (r"ct'=\gamma\,(c-V)\,t,\qquad ct=\gamma\,(c+V)\,t'",
                  "Sustituyendo en las dos transformaciones."),
                 (r"c^2tt'=\gamma^2(c-V)(c+V)\,tt'\ \Rightarrow\ \gamma^2=\frac{c^2}{c^2-V^2}",
                  "Multiplicando las dos ecuaciones, los tiempos se cancelan y queda gamma despejada."),
                 (r"\gamma=\frac{1}{\sqrt{1-V^2/c^2}}",
                  "Éste es el factor de Lorentz. Todo lo que sigue en el capítulo está contenido en este número.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()
        eqs = M(r"x'=\frac{x-Vt}{\sqrt{1-V^2/c^2}},\quad y'=y,\quad z'=z,\quad "
                r"t'=\frac{t-Vx/c^2}{\sqrt{1-V^2/c^2}}", size=38, color=ORO)
        eqs.move_to([0, 2.2, 0])
        self.decir("Despejando también el tiempo, quedan las transformaciones de Lorentz completas.", Write(eqs))
        self.play(FadeIn(caja(eqs)), run_time=0.4)
        obs = VGroup(
            vineta(X(r"Lo radicalmente nuevo es el \textbf{segundo término de $t'$}: el tiempo en $K'$ depende "
                     r"también de \emph{dónde} se mide. Ahí está la relatividad de la simultaneidad.", size=27, ancho=10.5), color=ROJO),
            vineta(X(r"Si $V\ll c$: $\gamma\to1$ y $Vx/c^2\to0$; se recuperan las transformaciones de Galileo. "
                     r"\emph{Principio de correspondencia}.", size=27, ancho=10.5), color=VERDE),
            vineta(X(r"Si $V>c$ serían imaginarias: \textbf{ningún sistema de referencia} puede moverse más rápido "
                     r"que la luz.", size=27, ancho=10.5), color=AZUL),
            vineta(X(r"Espacio y tiempo se mezclan: no son independientes. Minkowski (1908) propuso tratarlos como un "
                     r"único \emph{espacio-tiempo} de cuatro dimensiones.", size=27, ancho=10.5), color=LILA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0, -0.9, 0])
        self.decir("Cuatro observaciones. Lo radicalmente nuevo es el segundo término del tiempo: te prima depende "
                   "también de la posición. Ahí está, escrita, la relatividad de la simultaneidad.", FadeIn(obs[0]))
        self.decir("Para velocidades pequeñas se recuperan las transformaciones de Galileo, como exige el principio "
                   "de correspondencia. Para velocidades mayores que la luz serían imaginarias. Y espacio y tiempo "
                   "quedan mezclados: Minkowski propuso tratarlos como un único espacio-tiempo de cuatro dimensiones.",
                   FadeIn(obs[1:]), run_time=3.5)
        self.limpiar()
        self.titulo("El factor γ, con números")
        ax, g = grafica([0, 1, 0.2], [0, 7.5, 1], "V/c", r"\gamma", 7.0, 4.2, centro=LEFT * 2.0 + DOWN * 0.6,
                        numeros_x=[0.2, 0.4, 0.6, 0.8], numeros_y=[1, 3, 5, 7])
        gr = ax.plot(lambda b: 1 / np.sqrt(1 - b * b), x_range=[0, 0.991, 0.0015], color=ORO, stroke_width=4)
        t = tabla([[r"$0{,}01\,c$ (3000 km/s)", r"$1{,}00005$"], [r"$0{,}1\,c$", r"$1{,}005$"],
                   [r"$0{,}5\,c$", r"$1{,}155$"], [r"$0{,}9\,c$", r"$2{,}294$"],
                   [r"$0{,}99\,c$", r"$7{,}089$"], [r"$0{,}999\,c$", r"$22{,}37$"]],
                  cabeceras=["Velocidad", r"$\gamma$"], colores=[TEXTO, ORO], size=26)
        ajustar(t, ancho=5.0, alto=3.6, centro=np.array([4.3, -0.4, 0]))
        self.decir("Conviene tener en la cabeza los valores de gamma. Hasta un décimo de la velocidad de la luz "
                   "difiere de uno en medio por ciento: por eso toda la física cotidiana, y toda la ingeniería "
                   "clásica, es newtoniana. Pero a nueve décimos de ce vale dos coma tres, y a partir de ahí crece "
                   "sin límite.", Create(g), Create(gr), FadeIn(t), run_time=4)
        self.limpiar()

    # ================================================================== § 64
    def s64(self):
        self.seccion(64, "Corolarios de las transformaciones de Lorentz")
        self.titulo("El reloj de luz: dilatación del tiempo")
        H = 2.3
        C1 = LEFT * 5.2 + DOWN * 0.3
        t = ValueTracker(0)
        V = 0.6
        g = 1 / np.sqrt(1 - V * V)

        def reloj1():
            tt = t.get_value() % (2 * H)
            y = tt if tt < H else 2 * H - tt
            return VGroup(Line(C1 + LEFT * 0.55 + DOWN * H / 2, C1 + RIGHT * 0.55 + DOWN * H / 2, color=TEXTO, stroke_width=5),
                          Line(C1 + LEFT * 0.55 + UP * H / 2, C1 + RIGHT * 0.55 + UP * H / 2, color=TEXTO, stroke_width=5),
                          Dot(C1 + DOWN * H / 2 + UP * y, radius=0.1, color=ORO))
        r1 = always_redraw(reloj1)
        x2 = LEFT * 2.3 + DOWN * 0.3

        def p2(tt):
            per = 2 * H * g
            fase = tt % per
            yy = fase / g if fase < per / 2 else (per - fase) / g
            return x2 + RIGHT * V * tt + DOWN * H / 2 + UP * yy

        def reloj2():
            tt = t.get_value()
            xc = x2 + RIGHT * V * tt
            return VGroup(Line(xc + LEFT * 0.55 + DOWN * H / 2, xc + RIGHT * 0.55 + DOWN * H / 2, color=TEXTO, stroke_width=5),
                          Line(xc + LEFT * 0.55 + UP * H / 2, xc + RIGHT * 0.55 + UP * H / 2, color=TEXTO, stroke_width=5),
                          Dot(p2(tt), radius=0.1, color=ORO))
        r2 = always_redraw(reloj2)
        tr = TracedPath(lambda: p2(t.get_value()), stroke_color=ORO, stroke_width=2)
        l1 = T("en reposo", size=22).next_to(C1 + DOWN * H / 2, DOWN, buff=0.25)
        pasos = VGroup(
            X(r"Un destello rebota entre dos espejos: cada «tic» es un viaje de ida y vuelta.", size=26, ancho=4.9),
            M(r"\left(\frac{c\,\Delta t}{2}\right)^2=\left(\frac{c\,\Delta\tau}{2}\right)^2+\left(\frac{V\Delta t}{2}\right)^2", size=28),
            M(r"\Delta t=\frac{\Delta\tau}{\sqrt{1-V^2/c^2}}=\gamma\,\Delta\tau", size=34, color=ORO),
            X(r"$\Delta\tau$ es el \textbf{tiempo propio}: el que mide un reloj \emph{en reposo} respecto del proceso. "
              r"Es siempre el \emph{menor}.", size=26, ancho=4.9, color=CIAN),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.9, 0.4, 0])
        self.decir("Hay una manera de ver la dilatación del tiempo sin ninguna fórmula. Un reloj de luz: un destello "
                   "que rebota entre dos espejos, y cada ida y vuelta es un tic.",
                   FadeIn(r1), FadeIn(l1), FadeIn(pasos[0]))
        self.add(tr)
        with self.voz("Pongamos ahora el mismo reloj en movimiento. Visto desde fuera, la luz recorre un camino en "
                      "zigzag, que es más largo. Pero su velocidad sigue siendo ce, ni un metro por segundo más. "
                      "Entonces cada tic tiene que durar más. Aplicando Pitágoras al triángulo sale exactamente el "
                      "factor gamma, sin usar las transformaciones de Lorentz.") as d:
            self.play(FadeIn(r2), run_time=0.6)
            self.play(t.animate.set_value(2 * H * g * 1.05), FadeIn(pasos[1]), run_time=max(d - 1.2, 4), rate_func=linear)
        self.play(FadeIn(pasos[2:]), run_time=1)
        for m in (r1, r2, tr):
            m.clear_updaters()
        self.limpiar()
        self.titulo("Contracción de las longitudes")
        pasos = [(r"\text{Medir una barra móvil}=\text{anotar sus dos extremos}\ \textbf{en el mismo instante}",
                  "La contracción de las longitudes exige una definición cuidadosa. Medir una barra en movimiento "
                  "significa anotar las posiciones de sus dos extremos en el mismo instante de nuestro sistema. Y "
                  "como «el mismo instante» es relativo, aquí está el origen del fenómeno."),
                 (r"x'_2-x'_1=\gamma\left[(x_2-x_1)-V(t_2-t_1)\right],\quad t_2=t_1",
                  "Aplicamos la transformación de Lorentz a los dos extremos con el mismo tiempo en nuestro sistema."),
                 (r"l_0=\gamma\,l\ \Longrightarrow\ l=l_0\sqrt{1-V^2/c^2}",
                  "Y resulta que la longitud propia, la medida en el sistema donde la barra está en reposo, es gamma "
                  "veces la que medimos nosotros. La barra en movimiento parece más corta."),
                 (r"\text{Sólo en la dirección del movimiento: } y'=y,\ z'=z",
                  "Y sólo se contrae en la dirección del movimiento. Las dimensiones transversales no cambian, como "
                  "se ve directamente en las transformaciones.")]
        self.cadena(pasos, size=32, centro_y=0.5)
        s = sutileza(r"No es una ilusión óptica ni una compresión física de la barra: es que los dos observadores "
                     r"\emph{no miden los mismos dos sucesos}. Cada uno marca los extremos en instantes que el otro "
                     r"considera distintos.", ancho=11.0)
        s.move_to([0, -2.6, 0])
        self.decir("Y conviene insistir: no es una ilusión óptica, ni la barra se comprime físicamente. Es que los "
                   "dos observadores no están midiendo los mismos dos sucesos. Cada uno marca los extremos en "
                   "instantes que el otro considera distintos.", FadeIn(s))
        self.limpiar()
        self.titulo("La paradoja de los relojes, y su resolución")
        izq = VGroup(X(r"$K$ dice: «el reloj de $K'$ atrasa».", size=27, ancho=4.3, color=AZUL),
                     X(r"$K'$ dice: «el reloj de $K$ atrasa».", size=27, ancho=4.3, color=ROJO),
                     X(r"\textbf{Los dos tienen razón.} ¿Contradicción?", size=27, ancho=4.3, color=ORO))
        izq.arrange(DOWN, buff=0.25)
        der = VGroup(X(r"No, porque \emph{no están comparando lo mismo}.", size=27, ancho=4.3),
                     X(r"Comparar un reloj móvil con \emph{dos} relojes fijos exige que esos dos estén "
                       r"\textbf{sincronizados}... y la sincronización es relativa.", size=27, ancho=4.3, color=VERDE),
                     X(r"Cada uno usa su propia pareja de relojes, que el otro considera \emph{desincronizados}.",
                       size=27, ancho=4.3, color=VERDE))
        der.arrange(DOWN, buff=0.25)
        self.dos_columnas(izq, der, ("La aparente paradoja", "Dónde está la trampa"), (ROJO, VERDE),
                          narr="Aquí aparece la objeción que todo el mundo plantea. Si ka dice que el reloj de ka "
                               "prima atrasa, ka prima dirá exactamente lo mismo del reloj de ka, porque la situación "
                               "es simétrica. ¿No es una contradicción? No lo es, porque no están comparando lo "
                               "mismo. Comparar un reloj en movimiento con el tiempo de otro sistema exige dos "
                               "relojes fijos sincronizados, y la sincronización es justamente lo que depende del "
                               "sistema. Cada uno usa una pareja de relojes que el otro considera desincronizados.")
        self.limpiar()
        self.titulo("Los muones: la prueba de todos los días")
        pasos = [(r"\text{Creados a }10\text{--}15\ \text{km};\quad \tau_0=2{,}2\ \mu\text{s en reposo}",
                  "Los rayos cósmicos crean muones en la alta atmósfera, a unos diez o quince kilómetros. En reposo, "
                  "un muón vive dos coma dos microsegundos."),
                 (r"\text{Sin relatividad: } c\,\tau_0\approx660\ \text{m}",
                  "Aunque viajaran a la velocidad de la luz, en ese tiempo recorrerían sólo seiscientos sesenta "
                  "metros. Prácticamente ninguno debería llegar al suelo."),
                 (r"v=0{,}998c\ \Rightarrow\ \gamma\approx15{,}8;\qquad \tau=\gamma\tau_0\approx35\ \mu\text{s}",
                  "Pero a cero coma novecientos noventa y ocho ce, gamma vale casi dieciséis, y su vida media medida "
                  "desde la Tierra es de unos treinta y cinco microsegundos."),
                 (r"d=v\tau\approx10\ \text{km}\ \ \textbf{: llegan al suelo}",
                  "Eso les da unos diez kilómetros de recorrido, y en efecto llegan al suelo en cantidades que se "
                  "miden con detectores de sobremesa."),
                 (r"\text{Desde el muón: } \tau_0\ \text{sin dilatar, pero la atmósfera mide }10\ \text{km}/\gamma\approx630\ \text{m}",
                  "Y aquí está la coherencia del asunto. Desde el sistema del propio muón, su vida es la normal, dos "
                  "coma dos microsegundos; lo que ocurre es que la atmósfera, que viene hacia él, está contraída a "
                  "unos seiscientos treinta metros. Los dos observadores discrepan en la explicación, pero coinciden "
                  "en el hecho: el muón llega.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()

    # ================================================================== § 65
    def s65(self):
        self.seccion(65, "Intervalo")
        self.titulo("Lo que sí es absoluto")
        pasos = [(r"s_{12}^2\equiv c^2t_{12}^2-l_{12}^2",
                  "Las longitudes cambian, los tiempos cambian, la simultaneidad cambia. ¿Queda algo que no cambie? "
                  "Sí: esta combinación, llamada intervalo entre dos sucesos."),
                 (r"c^2t'^2-l'^2=c^2t^2-l^2",
                  "Sustituyendo las transformaciones de Lorentz y operando, se comprueba que el intervalo toma el "
                  "mismo valor en todos los sistemas inerciales."),
                 (r"\text{Compárese con } \Delta x^2+\Delta y^2+\Delta z^2\ \text{invariante frente a \emph{giros}}",
                  "Compáralo con la geometría ordinaria: al girar los ejes cambian las coordenadas, pero la distancia "
                  "no. Aquí ocurre lo mismo, con una diferencia crucial: el signo menos. La geometría del "
                  "espacio-tiempo no es euclídea.")]
        self.cadena(pasos, size=34, centro_y=0.8)
        tipos = tabla([[r"$s^2>0$", r"\textbf{temporal}", r"Puede haber relación causal. Existe un sistema donde ocurren en el \emph{mismo lugar}."],
                       [r"$s^2<0$", r"\textbf{espacial}", r"Ninguna señal puede unirlos. Existe un sistema donde son \emph{simultáneos}."],
                       [r"$s^2=0$", r"\textbf{nulo}", r"Los une exactamente una señal luminosa."]],
                      cabeceras=["Signo", "Tipo", "Significado"], colores=[ORO, TEXTO, TENUE], size=26)
        ajustar(tipos, ancho=12.4, alto=2.6, centro=np.array([0, -2.1, 0]))
        self.decir("Y el signo del intervalo clasifica las parejas de sucesos. Si es positivo, el intervalo es de "
                   "tipo temporal: puede haber relación causal entre ellos, y existe un sistema en el que ocurren en "
                   "el mismo lugar. Si es negativo, es espacial: ninguna señal puede unirlos, y existe un sistema en "
                   "el que son simultáneos; su orden temporal depende del observador. Y si es nulo, los une "
                   "exactamente un rayo de luz.", FadeIn(tipos), run_time=4.5)
        self.limpiar()
        self.titulo("El diagrama de Minkowski")
        mk = Minkowski(centro=LEFT * 3.0 + DOWN * 0.3, escala=0.92, xmax=3.3, tmax=3.0, beta=0.5)
        ejes = mk.ejes()
        cono = mk.cono()
        A = VGroup(Dot(mk.p(0.5, 2.0), color=VERDE, radius=0.09), M("A", size=26, color=VERDE).next_to(mk.p(0.5, 2.0), UL, buff=0.08))
        B = VGroup(Dot(mk.p(2.5, 0.6), color=ROJO, radius=0.09), M("B", size=26, color=ROJO).next_to(mk.p(2.5, 0.6), UR, buff=0.08))
        lu = mk.linea_universo(lambda t: (0.8 * np.tanh(0.8 * t), t), (-2.6, 2.6), color=AZUL, grosor=4)
        txt = VGroup(
            X(r"Eje vertical $ct$, horizontal $x$. La luz viaja a $45^\circ$: es el \textbf{cono de luz}.", size=26, ancho=5.0),
            X(r"La historia de una partícula es su \textbf{línea de universo}, siempre \emph{dentro} del cono "
              r"(porque $v<c$).", size=26, ancho=5.0, color=AZUL),
            X(r"{\color[HTML]{81C784}$A$}: dentro del cono, \emph{temporal}; puede ser efecto del origen.",
              size=26, ancho=5.0),
            X(r"{\color[HTML]{FF7043}$B$}: fuera, \emph{espacial}; ningún efecto puede llegar de uno a otro.",
              size=26, ancho=5.0),
            M(r"\dd\tau=\dd s/c:\ \text{tiempo propio}", size=28, color=ORO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.9, 0.2, 0])
        self.decir("El diagrama de Minkowski hace visible toda la estructura. En vertical, ce te; en horizontal, "
                   "equis. Con esas unidades, la luz viaja a cuarenta y cinco grados y dibuja el cono de luz.",
                   FadeIn(ejes), FadeIn(cono), FadeIn(txt[0]))
        self.decir("La historia de una partícula es su línea de universo, y siempre queda dentro del cono, porque su "
                   "velocidad es menor que la de la luz. El suceso a, dentro del cono, puede ser efecto del origen. "
                   "El suceso be, fuera, no: ninguna influencia puede ir de uno a otro, y su orden temporal depende "
                   "del observador.", Create(lu), FadeIn(A), FadeIn(B), FadeIn(txt[1:4]), run_time=4)
        self.decir("Y el intervalo medido a lo largo de una línea de universo, dividido por ce, es el tiempo propio: "
                   "el que marca un reloj que viaja con la partícula.", FadeIn(txt[4]))
        self.limpiar()
        self.titulo("Los ejes del otro observador")
        mk = Minkowski(centro=LEFT * 2.6 + DOWN * 0.2, escala=0.95, xmax=3.2, tmax=2.9, beta=0.55)
        ejes = mk.ejes()
        cono = mk.cono(opac=0.07)
        prim = mk.ejes_primados()
        hip = VGroup(mk.hiperbola(1.0, "temporal", color=LILA), mk.hiperbola(1.0, "espacial", color=LILA))
        sim = mk.simultaneas(n=2)
        txt = VGroup(
            X(r"Para $K'$, el eje $ct'$ es su propia línea de universo ($x'=0$), inclinada un ángulo $\arctan\beta$.",
              size=26, ancho=5.0, color=VERDE),
            X(r"Y el eje $x'$ (los sucesos con $t'=0$, es decir \emph{simultáneos} para $K'$) se inclina el "
              r"\textbf{mismo ángulo}, pero hacia el otro lado.", size=26, ancho=5.0, color=VERDE),
            X(r"Las líneas verdes finas son los «ahora» sucesivos de $K'$: \emph{no} son horizontales.", size=26, ancho=5.0),
            X(r"Las {\color[HTML]{CE93D8}hipérbolas} $c^2t^2-x^2=\pm s^2$ son las curvas de calibración: unen todos "
              r"los sucesos con el \emph{mismo intervalo} al origen, y sirven para marcar las unidades en los ejes "
              r"inclinados.", size=26, ancho=5.0, color=LILA),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([4.0, 0.1, 0])
        self.decir("Ahora dibujemos en el mismo diagrama los ejes de un observador en movimiento. Su eje temporal es "
                   "su propia línea de universo, inclinada. Y su eje espacial, formado por los sucesos que él "
                   "considera simultáneos, se inclina el mismo ángulo hacia el otro lado, de modo que la bisectriz, "
                   "el rayo de luz, queda fija. Esa es la construcción geométrica del segundo postulado.",
                   FadeIn(ejes), FadeIn(cono), Create(prim), FadeIn(txt[:2]), run_time=4)
        self.decir("Las líneas verdes finas son los sucesivos ahora del observador móvil: no son horizontales, y por "
                   "eso discrepa con nosotros sobre qué es simultáneo. Y las hipérbolas moradas unen todos los "
                   "sucesos con el mismo intervalo al origen: con ellas se marcan las unidades sobre los ejes "
                   "inclinados, igual que con un compás se marcan distancias iguales al girar unos ejes ordinarios.",
                   Create(sim), Create(hip), FadeIn(txt[2:]), run_time=4)
        self.limpiar()
        self.complemento()
        self.titulo("La paradoja de los gemelos, resuelta en el diagrama")
        mk = Minkowski(centro=LEFT * 2.8 + DOWN * 2.3, escala=1.0, xmax=2.6, tmax=5.2, beta=0.6)
        ejes = mk.ejes(etiquetas=("x", "ct"))
        beta = 0.6
        Tm = 2.4
        casa = mk.linea_universo(lambda t: (0.0, t), (0, 2 * Tm), color=AZUL, grosor=5)
        ida = Line(mk.p(0, 0), mk.p(beta * Tm, Tm), color=ROJO, stroke_width=5)
        vuelta = Line(mk.p(beta * Tm, Tm), mk.p(0, 2 * Tm), color=ROJO, stroke_width=5)
        enc = VGroup(Dot(mk.p(0, 0), color=ORO, radius=0.09), Dot(mk.p(0, 2 * Tm), color=ORO, radius=0.09),
                     Dot(mk.p(beta * Tm, Tm), color=ROJO, radius=0.09))
        l1 = M(r"\tau_{\text{casa}}=2T", size=28, color=AZUL).next_to(mk.p(0, 2 * Tm), LEFT, buff=0.25)
        l2 = M(r"\tau_{\text{viaje}}=2T\sqrt{1-\beta^2}", size=28, color=ROJO).next_to(mk.p(beta * Tm, Tm), RIGHT, buff=0.2)
        txt = VGroup(
            X(r"Los dos gemelos parten del mismo suceso y se reencuentran en otro. Pero recorren \textbf{líneas de "
              r"universo distintas}.", size=26, ancho=4.9),
            X(r"El tiempo propio es la «longitud» de cada línea en la métrica de Minkowski:", size=26, ancho=4.9),
            M(r"\tau=\int\sqrt{\dd t^2-\dd x^2/c^2}", size=30, color=ORO),
            X(r"Por el signo menos, la línea \textbf{recta} es la de \emph{mayor} tiempo propio (al revés que en "
              r"geometría euclídea). El que viaja vuelve \textbf{más joven}.", size=26, ancho=4.9, color=CIAN),
            X(r"\textbf{No hay simetría}: el viajero \emph{cambia de sistema inercial} al dar la vuelta; el que se "
              r"queda, no. Ahí se rompe la paradoja.", size=26, ancho=4.9, color=ROJO),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([4.0, 0.2, 0])
        self.decir("Y con esto podemos resolver la paradoja de los gemelos, que casi nunca se explica bien. Los dos "
                   "parten del mismo suceso y se reencuentran en otro, pero recorren líneas de universo distintas.",
                   FadeIn(ejes), Create(casa), Create(ida), Create(vuelta), FadeIn(enc), FadeIn(txt[0]), run_time=3)
        self.decir("El tiempo que marca cada reloj es el tiempo propio, que es la longitud de su línea de universo en "
                   "la métrica de Minkowski. Y por culpa del signo menos, la línea recta es la de mayor tiempo "
                   "propio, justo al revés que en geometría euclídea, donde la recta es la más corta. El que viaja "
                   "vuelve más joven.", FadeIn(txt[1:4]), FadeIn(l1), FadeIn(l2), run_time=4)
        self.decir("Y la asimetría, que es lo que muchos no ven: el viajero cambia de sistema inercial al dar la "
                   "vuelta, y el que se queda no. Sus situaciones no son equivalentes, de modo que no hay ninguna "
                   "contradicción.", FadeIn(txt[4]), run_time=2.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 66
    def s66(self):
        self.seccion(66, "Transformación y composición de velocidades")
        pasos = [(r"\dd x=\gamma(\dd x'+V\dd t'),\qquad \dd t=\gamma\left(\dd t'+\frac{V}{c^2}\dd x'\right)",
                  "Diferenciamos las transformaciones inversas de Lorentz."),
                 (r"v_x=\frac{\dd x}{\dd t}=\frac{\dd x'+V\dd t'}{\dd t'+V\dd x'/c^2}",
                  "Y dividimos la primera por la segunda. El factor gamma se cancela."),
                 (r"v_x=\frac{v'_x+V}{1+Vv'_x/c^2},\qquad v_y=\frac{v'_y\sqrt{1-V^2/c^2}}{1+Vv'_x/c^2}",
                  "Dividiendo numerador y denominador por d te prima aparecen las velocidades. Observa que la "
                  "componente transversal también cambia, aunque las coordenadas transversales no lo hagan: es "
                  "porque el tiempo sí cambia.")]
        self.cadena(pasos, size=32, centro_y=1.3)
        ejemplos = VGroup(
            marco(VGroup(X(r"$v'_x=0{,}9c$ y $V=0{,}9c$:", size=27, ancho=4.5),
                         M(r"v_x=\frac{1{,}8c}{1+0{,}81}\approx0{,}994\,c", size=30, color=ORO),
                         X(r"No $1{,}8c$. El denominador es el que salva la situación.", size=25, ancho=4.5)
                         ).arrange(DOWN, buff=0.15), color=ORO),
            marco(VGroup(X(r"$v'_x=c$ (un rayo de luz):", size=27, ancho=4.5),
                         M(r"v_x=\frac{c+V}{1+V/c}=c", size=30, color=VERDE),
                         X(r"\textbf{Para cualquier $V$}. La ley es coherente con el segundo postulado.", size=25, ancho=4.5)
                         ).arrange(DOWN, buff=0.15), color=VERDE),
        ).arrange(RIGHT, buff=0.5).move_to([0, -1.9, 0])
        self.decir("Dos ejemplos que conviene hacer. Dos velocidades de nueve décimos de ce se componen en cero coma "
                   "novecientos noventa y cuatro ce, no en uno coma ocho. Y si lo que se mueve es un rayo de luz, el "
                   "resultado es ce para cualquier velocidad del sistema: la ley reproduce el segundo postulado, como "
                   "tenía que ser.", FadeIn(ejemplos), run_time=4)
        self.limpiar()

    # ================================================================== § 67
    def s67(self):
        self.seccion(67, "Expresión relativista para la cantidad de movimiento")
        self.titulo("Por qué hay que cambiar p = mv")
        raz = VGroup(
            X(r"Exigimos que la \textbf{conservación de $\vb p$} valga en \emph{todos} los sistemas inerciales, como "
              r"exige el primer postulado.", size=28, ancho=11.0),
            X(r"Si se mantiene $\vb p=m\vb v$ y se transforman las velocidades con la ley relativista, un choque que "
              r"conserva $\sum\vb p$ en $K$ \textbf{no} la conserva en $K'$. Hay que modificar la definición.",
              size=28, ancho=11.0, color=ROJO),
            M(r"\vb p=\frac{m\vb v}{\sqrt{1-v^2/c^2}}=\gamma\,m\vb v", size=44, color=ORO),
            X(r"Con esta definición la conservación es \emph{covariante}: si vale en un sistema inercial, vale en "
              r"todos. Y para $v\ll c$ se reduce a $m\vb v$.", size=28, ancho=11.0, color=VERDE),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
        self.decir("Hasta aquí la cinemática. Ahora la dinámica, y el razonamiento es muy elegante: exigimos que la "
                   "conservación de la cantidad de movimiento valga en todos los sistemas inerciales, como pide el "
                   "primer postulado.", FadeIn(raz[0]))
        self.decir("Si mantuviéramos eme ve y transformáramos las velocidades con la ley relativista, un choque que "
                   "conserva la cantidad de movimiento en un sistema no la conservaría en otro. La ley de "
                   "conservación es sagrada, así que lo que hay que cambiar es la definición.", FadeIn(raz[1]), run_time=2.5)
        self.decir("La definición correcta lleva el factor gamma delante. Con ella la conservación es covariante, y "
                   "para velocidades pequeñas se reduce a la clásica.", FadeIn(raz[2:]), run_time=2.5)
        self.limpiar()
        self.titulo("La velocidad límite, en una gráfica")
        ax, g = grafica([0, 6, 1], [0, 2.3, 0.5], "t", "v", 7.4, 3.4, centro=LEFT * 2.2 + DOWN * 0.8)
        gN = ax.plot(lambda t: 0.62 * t, x_range=[0, 3.7], color=TENUE, stroke_width=3)
        gR = ax.plot(lambda t: 0.62 * t / np.sqrt(1 + (0.62 * t) ** 2), x_range=[0, 6], color=ORO, stroke_width=4)
        c = DashedLine(ax.c2p(0, 1), ax.c2p(6, 1), color=ROJO)
        lc = M("c", size=30, color=ROJO).next_to(c, RIGHT, buff=0.1)
        txt = VGroup(
            X(r"Fuerza \textbf{constante}, desde el reposo.", size=27, ancho=4.5),
            X(r"{\color[HTML]{8D98A8}Newton}: $v=Ft/m$, crece sin límite.", size=27, ancho=4.5),
            X(r"{\color[HTML]{F2C14E}Relatividad}: $p=Ft$ crece sin límite, pero $v=\dfrac{p/m}{\sqrt{1+(p/mc)^2}}$ "
              r"tiende a $c$ \emph{sin alcanzarla}.", size=27, ancho=4.5, color=ORO),
            M(r"\frac{\dd\vb p}{\dd t}=\vb F\ \ \text{sigue valiendo}", size=30, color=VERDE),
            X(r"Pero $\vb F=m\vb w$ \textbf{no}: la aceleración ya no es paralela a la fuerza si $\vb F$ no es "
              r"paralela a $\vb v$.", size=26, ancho=4.5, color=ROJO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([4.2, 0.1, 0])
        self.decir("La consecuencia se ve mejor en una gráfica. Apliquemos una fuerza constante a un cuerpo en "
                   "reposo. Según Newton, la velocidad crecería indefinidamente.",
                   Create(g), Create(gN), Create(c), FadeIn(lc), FadeIn(txt[:2]), run_time=2.5)
        self.decir("Relativísticamente, la ecuación del movimiento sigue siendo la derivada de pe igual a efe, de modo "
                   "que la cantidad de movimiento sí crece sin límite. Pero la velocidad se acerca a ce sin "
                   "alcanzarla nunca. Y una advertencia: efe igual a eme doble ve deja de valer; la aceleración ni "
                   "siquiera es paralela a la fuerza si ésta no es paralela a la velocidad.",
                   Create(gR), FadeIn(txt[2:]), run_time=4)
        self.limpiar()

    # ================================================================== § 68
    def s68(self):
        self.seccion(68, "Expresión relativista para la energía")
        pasos = [(r"\dd T=\vb F\,\dd\vb s=\frac{\dd\vb p}{\dd t}\,\dd\vb s=\vb v\,\dd\vb p",
                  "Repitamos el razonamiento del capítulo tres: el incremento de energía cinética es el trabajo de la "
                  "fuerza."),
                 (r"\vb p=\gamma m\vb v\ \Rightarrow\ \dd T=\dd\!\left(\frac{mc^2}{\sqrt{1-v^2/c^2}}\right)",
                  "Sustituimos la nueva cantidad de movimiento e integramos. El cálculo es algo laborioso, pero el "
                  "resultado es asombrosamente limpio: lo que aparece bajo la diferencial es gamma eme ce cuadrado."),
                 (r"T=\frac{mc^2}{\sqrt{1-v^2/c^2}}-mc^2=(\gamma-1)\,mc^2",
                  "Imponiendo que la energía cinética sea nula en reposo, queda la diferencia de dos términos."),
                 (r"E\equiv\gamma mc^2=T+mc^2",
                  "Einstein dio el paso decisivo: interpretar el primer término como la energía total de la "
                  "partícula, y el segundo, eme ce cuadrado, como una energía que el cuerpo posee por el solo hecho "
                  "de tener masa. La energía en reposo."),
                 (r"T\approx\frac{mv^2}{2}+\frac38\frac{mv^4}{c^2}+\dots\quad (v\ll c)",
                  "Y desarrollando en serie para velocidades pequeñas, el primer término es exactamente la energía "
                  "cinética clásica. La mecánica de Newton vuelve a aparecer como caso límite.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()
        self.titulo("La energía en reposo no es un adorno")
        ax, g = grafica([0, 1, 0.2], [0, 3.2, 1], "v/c", "T/mc^2", 6.6, 3.6, centro=LEFT * 2.6 + DOWN * 0.8,
                        numeros_x=[0.2, 0.4, 0.6, 0.8], numeros_y=[1, 2, 3])
        gN = ax.plot(lambda b: 0.5 * b * b, x_range=[0, 1], color=TENUE, stroke_width=3)
        gR = ax.plot(lambda b: 1 / np.sqrt(1 - b * b) - 1, x_range=[0, 0.955, 0.002], color=ORO, stroke_width=4)
        txt = VGroup(
            X(r"{\color[HTML]{8D98A8}$mv^2/2$} y {\color[HTML]{F2C14E}la expresión relativista} coinciden hasta "
              r"$\sim0{,}3c$.", size=27, ancho=4.9),
            X(r"Acelerar un cuerpo hasta $c$ exigiría \textbf{energía infinita}: ésa es la razón física de que $c$ sea "
              r"inalcanzable para una partícula con masa.", size=27, ancho=4.9, color=ROJO),
            M(r"E_0=mc^2", size=42, color=VERDE),
            X(r"Para $1$ g: $E_0=9\cdot10^{13}$ J $\approx$ la energía de $20$ kilotones. La masa es una forma "
              r"\emph{extraordinariamente concentrada} de energía.", size=27, ancho=4.9, color=VERDE),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.0, 0.2, 0])
        self.decir("Comparemos las dos expresiones. Coinciden hasta aproximadamente un tercio de la velocidad de la "
                   "luz. Pero la relativista crece sin límite al acercarse a ce: acelerar una partícula con masa "
                   "hasta la velocidad de la luz exigiría energía infinita. Ésa es la razón física de que ce sea "
                   "inalcanzable.", Create(g), Create(gN), Create(gR), FadeIn(txt[:2]), run_time=4)
        self.decir("Y la energía en reposo no es un término formal. Para un solo gramo de materia vale nueve por diez "
                   "a la trece julios, el equivalente a unos veinte kilotones. La masa es una forma extraordinariamente "
                   "concentrada de energía.", FadeIn(txt[2:]), run_time=3)
        self.limpiar()

    # ================================================================== § 69
    def s69(self):
        self.seccion(69, "Transformaciones de la cantidad de movimiento y de la energía")
        eqs = M(r"p'_x=\frac{p_x-VE/c^2}{\sqrt{1-V^2/c^2}},\quad p'_y=p_y,\quad p'_z=p_z,\quad "
                r"E'=\frac{E-Vp_x}{\sqrt{1-V^2/c^2}}", size=34)
        eqs.move_to([0, 2.3, 0])
        self.decir("La cantidad de movimiento y la energía también se transforman al cambiar de sistema. Y lo hacen "
                   "exactamente con la misma estructura que las coordenadas y el tiempo: compara pe equis con equis, "
                   "y e sobre ce con ce te.", Write(eqs), run_time=3)
        pasos = [(r"(ct,\ x,\ y,\ z)\quad\longleftrightarrow\quad \left(\frac Ec,\ p_x,\ p_y,\ p_z\right)",
                  "La analogía es exacta: ambos conjuntos forman lo que Minkowski llamó un cuadrivector. El primero "
                  "es el cuadrivector posición; el segundo, el cuadrimomento."),
                 (r"c^2t^2-l^2=\text{inv}\quad\Longrightarrow\quad E^2-p^2c^2=\text{inv}",
                  "Y si una combinación es invariante para el primero, la misma combinación lo es para el segundo."),
                 (r"E^2-p^2c^2=m^2c^4",
                  "Evaluando en el sistema en que la partícula está en reposo, donde la cantidad de movimiento es "
                  "nula y la energía es eme ce cuadrado, se identifica el valor del invariante. Ésta es, "
                  "probablemente, la fórmula más útil de toda la física de partículas."),
                 (r"E=\sqrt{p^2c^2+m^2c^4},\qquad \vb p=\frac{E\,\vb v}{c^2}",
                  "De ella se despeja la energía en función de la cantidad de movimiento, y se obtiene una relación "
                  "compacta entre ambas y la velocidad que usaremos enseguida.")]
        self.cadena(pasos, size=32, centro_y=-0.7)
        self.limpiar()

    # ================================================================== § 70
    def s70(self):
        self.seccion(70, "Interacción entre masa y energía")
        pasos = [(r"\Delta E=\Delta m\,c^2",
                  "Si un cuerpo en reposo gana o pierde energía, su masa cambia. Y esto no es una metáfora: es una "
                  "igualdad cuantitativa."),
                 (r"M_{\text{sistema}}\ne\sum m_i",
                  "La consecuencia más chocante es que la masa deja de ser aditiva. La masa de un sistema no es la "
                  "suma de las masas de sus partes."),
                 (r"E_{\text{enl}}=\left(\sum m_i-M\right)c^2",
                  "En un sistema ligado, la masa total es menor que la suma de las masas de los componentes libres. "
                  "La diferencia, el defecto de masa, multiplicada por ce cuadrado, es la energía de enlace: la que "
                  "habría que aportar para separar las piezas.")]
        self.cadena(pasos, size=38, centro_y=1.45, alto=1.95)
        t = tabla([[r"Deuterón ($p+n$)", r"$0{,}0024$ u", r"$2{,}2$ MeV", r"$\sim0{,}1~\%$"],
                   [r"Fisión de $^{235}$U", r"---", r"$\approx200$ MeV", r"$\sim0{,}09~\%$"],
                   [r"Fusión $4p\to{}^4$He (Sol)", r"---", r"$26{,}7$ MeV", r"$0{,}7~\%$"],
                   [r"Combustión de carbón", r"---", r"$\sim4$ eV/átomo", r"$\sim10^{-10}$"],
                   [r"Calentar 1 kg de agua 100 K", r"$5\cdot10^{-12}$ kg", r"$4{,}2\cdot10^5$ J", r"inmedible"]],
                  cabeceras=["Proceso", "Defecto de masa", "Energía", r"Fracción de $mc^2$"],
                  colores=[TEXTO, TENUE, ORO, VERDE], size=25)
        ajustar(t, ancho=12.6, alto=3.1, centro=np.array([0, -1.78, 0]))
        self.decir("Y aquí están los números, que es lo que da sentido al asunto. En el deuterón, el defecto de masa "
                   "es una milésima; en la fisión del uranio, una parte en mil; en la fusión solar, siete partes en "
                   "mil. En cambio, en la combustión del carbón la fracción es de diez a la menos diez, y calentar un "
                   "kilo de agua cien grados aumenta su masa en cinco billonésimas de kilogramo. Por eso en química y "
                   "en termodinámica la masa parece conservarse: el efecto existe, pero es inmedible.",
                   FadeIn(t), run_time=5)
        self.limpiar()
        sol = marco(VGroup(
            T("El Sol, en cifras", size=28, color=ORO, bold=True),
            X(r"Potencia radiada: $3{,}8\cdot10^{26}$ W $\Rightarrow$ pierde $\dfrac{P}{c^2}\approx4{,}2\cdot10^9$ kg "
              r"de masa \textbf{cada segundo}.", size=28, ancho=10.0),
            X(r"En $4{,}6\cdot10^9$ años ha convertido en energía unos $6\cdot10^{26}$ kg: tres diezmilésimas de "
              r"su masa, el $0{,}03$~\% (algo menos, porque antes brillaba menos). Le queda combustible para unos "
              r"$5\cdot10^9$ años más.", size=28, ancho=10.0),
            X(r"Toda la luz que ves, y toda la vida en la Tierra, viene de ese defecto de masa.", size=28, ancho=10.0, color=CIAN),
        ).arrange(DOWN, buff=0.22), color=ORO)
        sol.move_to([0, 0.3, 0])
        self.decir("Pongamos un ejemplo que da la escala. El Sol radia tres coma ocho por diez a la veintiséis "
                   "vatios, lo que equivale a perder más de cuatro millones de toneladas de masa cada segundo. En sus "
                   "cuatro mil seiscientos millones de años de vida ha convertido en energía unos seis por diez a la "
                   "veintiséis kilogramos: tres diezmilésimas de su masa, un cero coma cero tres por ciento. Toda la luz que ves y toda la vida de la Tierra vienen de ese defecto de masa.",
                   FadeIn(sol), run_time=4.5)
        self.limpiar()

    # ================================================================== § 71
    def s71(self):
        self.seccion(71, "Partículas con masa en reposo nula")
        pasos = [(r"E^2-p^2c^2=m^2c^4\ \xrightarrow{\ m=0\ }\ E=pc",
                  "La relación entre energía y cantidad de movimiento admite un caso que la mecánica clásica no puede "
                  "ni plantear: masa en reposo nula."),
                 (r"\vb p=\frac{E\vb v}{c^2}\ \Rightarrow\ p=\frac{pc\cdot v}{c^2}\ \Rightarrow\ v=c",
                  "Combinándolo con la relación entre cantidad de movimiento, energía y velocidad, resulta que su "
                  "velocidad es exactamente ce. Siempre, en todos los sistemas."),
                 (r"\text{No pueden estar en reposo, ni frenarse, ni acelerarse}",
                  "Una partícula sin masa no puede existir en reposo: nace a la velocidad de la luz y sólo puede ser "
                  "absorbida o emitida, nunca frenada."),
                 (r"E=h\nu=\hbar\omega,\qquad p=\frac{h\nu}{c}=\frac{h}{\lambda}",
                  "El ejemplo es el fotón, el cuanto de luz, cuya energía y cantidad de movimiento se relacionan con "
                  "la frecuencia y la longitud de onda mediante la constante de Planck. Que la luz transporte "
                  "cantidad de movimiento es lo que permite las velas solares y explica la presión de radiación.")]
        self.cadena(pasos, size=34, centro_y=0.4)
        self.complemento("Actualización")
        nota = marco(X(r"En la época del libro se discutía si los \textbf{neutrinos} tenían masa nula. Las "
                       r"\emph{oscilaciones de neutrinos}, observadas desde 1998 (Super-Kamiokande; Nobel 2015), "
                       r"demuestran que su masa es muy pequeña pero \textbf{no nula}. Hoy las únicas partículas "
                       r"conocidas sin masa son el \textbf{fotón} y el \textbf{gluón}.", size=27, ancho=11.0),
                    color=CIAN)
        nota.move_to([0, -2.6, 0])
        self.decir("Y una actualización respecto de la época del libro. Entonces se discutía si los neutrinos tenían "
                   "masa nula. Las oscilaciones de neutrinos, observadas desde mil novecientos noventa y ocho y "
                   "premiadas con el Nobel en dos mil quince, demuestran que tienen una masa muy pequeña pero no "
                   "nula. Hoy, las únicas partículas conocidas sin masa son el fotón y el gluón.", FadeIn(nota), run_time=4)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo VIII", [
            ("Postulados", [r"Todas las leyes iguales en todo sistema inercial",
                            r"$c$ la misma para todos (Michelson--Morley)",
                            r"Precio: el tiempo deja de ser absoluto"]),
            ("Lorentz", [r"$x'=\gamma(x-Vt)$, \ $t'=\gamma(t-Vx/c^2)$",
                         r"$\gamma=1/\sqrt{1-V^2/c^2}$",
                         r"$V\ll c$ $\Rightarrow$ Galileo"]),
            ("Corolarios", [r"Simultaneidad relativa",
                            r"$l=l_0/\gamma$ (sólo en la dirección del movimiento)",
                            r"$\Delta t=\gamma\,\Delta\tau$ (muones)"]),
            ("Intervalo", [r"$s^2=c^2t^2-l^2$ invariante",
                           r"temporal / espacial / nulo; cono de luz",
                           r"Gemelos: la recta es el \emph{mayor} tiempo propio"]),
            ("Dinámica", [r"$\vb p=\gamma m\vb v$, \ $\dd\vb p/\dd t=\vb F$",
                          r"$E=\gamma mc^2=T+mc^2$",
                          r"$E^2-p^2c^2=m^2c^4$, \ $\vb p=E\vb v/c^2$",
                          r"$v_x=(v'_x+V)/(1+Vv'_x/c^2)$"]),
            ("Masa y energía", [r"$\Delta E=\Delta m\,c^2$; defecto de masa",
                                r"Sol: $-4\cdot10^9$ kg/s",
                                r"$m=0\Rightarrow E=pc$, \ $v=c$ (fotón)"]),
        ], ["Recojamos el capítulo.",
            "Dos postulados, uno de los cuales parecía absurdo, obligan a abandonar el tiempo absoluto y conducen a "
            "las transformaciones de Lorentz.",
            "De ellas salen la relatividad de la simultaneidad, la contracción de longitudes y la dilatación del "
            "tiempo, comprobada todos los días con los muones. Lo que no cambia es el intervalo.",
            "En dinámica, exigir que las leyes de conservación sobrevivan obliga a redefinir la cantidad de "
            "movimiento y la energía, y aparece la energía en reposo.",
            "Y de ahí el defecto de masa, que alimenta al Sol, y las partículas sin masa, que viajan siempre a la "
            "velocidad de la luz."])
        self.cierre("Hemos llevado la mecánica hasta su límite de velocidad. En el capítulo nueve, el último de este "
                    "recorrido, volvemos a velocidades cotidianas para estudiar un sistema con infinitos grados de "
                    "libertad: un fluido en movimiento.")
