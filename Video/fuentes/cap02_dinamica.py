"""Capítulo II. Dinámica de un punto material (§ 6 – § 17). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


class Cap02Dinamica(LeccionPro):
    CAP = "II"
    TITULO_CAP = "Dinámica de un punto material"

    def construct(self):
        self.portada(
            "II", "Dinámica de un punto material",
            ["§ 6. Mecánica clásica. Límites de su aplicación",
             "§ 7. Primera ley de Newton. Sistemas inerciales",
             "§ 8. Masa y cantidad de movimiento", "§ 9. Segunda ley de Newton",
             "§ 10. Unidades y dimensiones", "§ 11. Tercera ley de Newton",
             "§ 12. Principio de relatividad de Galileo", "§ 13. Fuerzas",
             "§ 14. Fuerzas elásticas", "§ 15. Fuerzas de rozamiento",
             "§ 16. Fuerza de gravedad y peso", "§ 17. Aplicación práctica de las leyes de Newton"],
            ["Capítulo dos: dinámica de un punto material.",
             "Ahora sí preguntamos por qué. La dinámica introduce dos conceptos nuevos, la masa y la fuerza, y tres "
             "leyes que los relacionan. Pero esas leyes no son evidentes ni universales: tienen un dominio de validez, "
             "y empezaremos por delimitarlo.",
             "Veremos también que la primera ley no es un caso particular de la segunda, que la tercera puede fallar, "
             "y que el análisis dimensional, bien usado, permite adivinar resultados sin resolver una sola ecuación."])
        self.mapa(
            [("Dominio", ["clásica vs cuántica", r"clásica vs relativista"], LILA),
             ("Tres leyes", ["sistemas inerciales", r"$\dd\vb p/\dd t=\vb F$", r"$\vb F_{12}=-\vb F_{21}$"], ORO),
             ("Simetría", ["Galileo", r"$\vb w=\vb w'$"], VERDE),
             ("Fuerzas", ["elásticas", "rozamiento", "gravedad y peso"], AZUL),
             ("Método", ["sólo fuerzas reales", "proyectar y resolver"], ROJO)],
            ["Éste es el plan.",
             "Primero delimitamos dónde vale la mecánica de Newton. Después las tres leyes, que son el núcleo, y la "
             "simetría que las acompaña: el principio de relatividad de Galileo.",
             "Luego bajamos a las fuerzas concretas que aparecen en los problemas, y terminamos con un método de "
             "resolución y tres problemas trabajados a fondo."])
        self.s6()
        self.s7()
        self.s8()
        self.s9()
        self.s10()
        self.s11()
        self.s12()
        self.s13_14()
        self.s15()
        self.s16()
        self.s17()
        self.final()

    # ================================================================== § 6
    def s6(self):
        self.seccion(6, "Mecánica clásica. Límites de su aplicación")
        self.titulo("El mapa de las mecánicas")
        ax_o = LEFT * 5.4 + DOWN * 2.8
        ejx = flecha(ax_o, ax_o + RIGHT * 10.8, color=TENUE, grosor=3)
        ejy = flecha(ax_o, ax_o + UP * 5.4, color=TENUE, grosor=3)
        lx = VGroup(X(r"$v\ll c$", size=26, color=TENUE).move_to(ax_o + RIGHT * 2.7 + DOWN * 0.32),
                    X(r"$v\sim c$", size=26, color=TENUE).move_to(ax_o + RIGHT * 8.1 + DOWN * 0.32),
                    X(r"velocidad", size=24, color=TENUE).move_to(ax_o + RIGHT * 10.3 + DOWN * 0.35))
        ly = VGroup(X(r"macro", size=24, color=TENUE).rotate(PI / 2).move_to(ax_o + LEFT * 0.4 + UP * 4.0),
                    X(r"micro", size=24, color=TENUE).rotate(PI / 2).move_to(ax_o + LEFT * 0.4 + UP * 1.3))
        w, h = 5.0, 2.4
        c1 = ax_o + np.array([0.35 + w / 2, 0.35 + h + 0.2 + h / 2, 0])
        c2 = c1 + RIGHT * (w + 0.25)
        c3 = c1 + DOWN * (h + 0.2)
        c4 = c3 + RIGHT * (w + 0.25)

        def zona(c, titulo, sub, col):
            cuerpo = VGroup(T(titulo, size=27, color=col, bold=True), X(sub, size=24, ancho=4.3))
            cuerpo.arrange(DOWN, buff=0.14)
            r = RoundedRectangle(width=w, height=h, corner_radius=0.12, color=col, fill_color=col,
                                 fill_opacity=0.13).move_to(c)
            cuerpo.move_to(c)
            return VGroup(r, cuerpo)
        z1 = zona(c1, "Mecánica clásica", r"Newton (1687): cuerpos macroscópicos, $v\ll c$", ORO)
        z2 = zona(c2, "Mecánica relativista", r"Einstein (1905)", AZUL)
        z3 = zona(c3, "Mecánica cuántica", r"Schrödinger, Heisenberg (1925--26)", VERDE)
        z4 = zona(c4, "Teoría cuántica de campos", r"Dirac (1928) y sucesores", LILA)
        self.decir("La mecánica de Newton no es la física entera: es una esquina del mapa. Situémosla.",
                   Create(ejx), Create(ejy), FadeIn(lx), FadeIn(ly), run_time=1.5)
        self.decir("Si el cuerpo es macroscópico y su velocidad es mucho menor que la de la luz, vale la mecánica "
                   "clásica, y lo hace con una precisión extraordinaria: con ella se calculan las trayectorias de las "
                   "sondas interplanetarias.", FadeIn(z1, shift=UP * 0.2))
        self.decir("Si la velocidad se acerca a la de la luz, hace falta la relatividad especial, que veremos en el "
                   "capítulo ocho. Si el objeto es microscópico, la mecánica cuántica. Y si se dan las dos cosas a la "
                   "vez, la teoría cuántica de campos.",
                   FadeIn(z2, shift=LEFT * 0.2), FadeIn(z3, shift=UP * 0.2), FadeIn(z4, shift=UP * 0.2), run_time=2.5)
        self.limpiar()

        self.titulo("Los dos criterios, con números")
        crit = VGroup(
            marco(VGroup(M(r"\frac{v}{c}\ll1", size=46, color=AZUL),
                         X(r"Criterio relativista. El error relativo al usar la mecánica clásica es del orden de "
                           r"$v^2/c^2$.", size=26, ancho=4.6),
                         X(r"Avión: $v/c\sim10^{-6}$ $\Rightarrow$ error $\sim10^{-12}$.", size=26, ancho=4.6, color=TENUE)
                         ).arrange(DOWN, buff=0.22), color=AZUL),
            marco(VGroup(M(r"\lambda=\frac{h}{p}\ll\ell", size=46, color=VERDE),
                         X(r"Criterio cuántico: la longitud de onda de De Broglie debe ser despreciable frente al "
                           r"tamaño del sistema.", size=26, ancho=4.6),
                         X(r"Electrón en el átomo: $\lambda\sim10^{-10}$ m $\sim\ell$ $\Rightarrow$ \textbf{hace falta "
                           r"la cuántica}.", size=26, ancho=4.6, color=TENUE)
                         ).arrange(DOWN, buff=0.22), color=VERDE),
        ).arrange(RIGHT, buff=0.5).move_to([0, 0.9, 0])
        self.decir("Los dos criterios son cuantitativos. El relativista compara la velocidad con la de la luz: el error "
                   "que cometemos al usar la mecánica clásica es del orden de ve cuadrado sobre ce cuadrado. Para un "
                   "avión, eso es una parte en un billón.", FadeIn(crit[0]), run_time=2)
        self.decir("El cuántico compara la longitud de onda de De Broglie, hache sobre pe, con el tamaño del sistema. "
                   "Para un electrón en un átomo son comparables, y por eso hace falta la mecánica cuántica. Para una "
                   "bala de un gramo a cien metros por segundo, la longitud de onda vale diez elevado a menos treinta "
                   "y tres metros: absolutamente despreciable.", FadeIn(crit[1]), run_time=2.5)
        corr = marco(VGroup(T("Principio de correspondencia", size=28, color=ORO, bold=True),
                            X(r"La mecánica clásica no queda \emph{refutada}: es el \textbf{caso límite} de las dos "
                              r"teorías más generales cuando $v/c\to0$ y cuando $\lambda/\ell\to0$. Una teoría nueva "
                              r"debe reproducir la vieja donde ésta funcionaba.", size=27, ancho=10.5)
                            ).arrange(DOWN, buff=0.2), color=ORO)
        corr.move_to([0, -2.3, 0])
        self.decir("Y esto lleva a una idea que gobierna toda la física moderna: el principio de correspondencia. La "
                   "mecánica clásica no queda refutada, queda contenida. Una teoría nueva debe reproducir a la vieja "
                   "en el dominio donde la vieja funcionaba. Si no lo hiciera, sería la teoría nueva la que estaría "
                   "mal.", FadeIn(corr), run_time=2.5)
        self.limpiar()

    # ================================================================== § 7
    def s7(self):
        self.seccion(7, "Primera ley de Newton. Sistemas inerciales")
        self.titulo("El enunciado, y lo que de verdad afirma")
        ley = marco(X(r"\textbf{Primera ley}: todo cuerpo mantiene su estado de reposo o de movimiento rectilíneo "
                      r"uniforme mientras la acción de otros cuerpos no lo obligue a cambiarlo.", size=30, ancho=11.0),
                    color=ORO)
        ley.move_to([0, 2.0, 0])
        self.decir("La primera ley afirma que todo cuerpo conserva su estado de reposo o de movimiento rectilíneo "
                   "uniforme mientras otros cuerpos no lo obliguen a cambiarlo.", FadeIn(ley))
        hielo = Line(LEFT * 6.6, RIGHT * 6.6, color=CIAN).shift(DOWN * 0.9)
        disco = Ellipse(width=0.8, height=0.3, color=ORO, fill_opacity=0.8).next_to(hielo, UP, buff=0).shift(LEFT * 5.9)
        marcas = VGroup()
        self.add(hielo)
        with self.voz("Sobre hielo casi sin rozamiento, un disco fotografiado a intervalos iguales recorre distancias "
                      "iguales: sin interacción, la aceleración es cero.") as d:
            self.play(Create(hielo), FadeIn(disco), run_time=0.8)
            for i in range(8):
                marcas.add(disco.copy().set_opacity(0.25))
                self.add(marcas[-1])
                self.play(disco.animate.shift(RIGHT * 1.5), run_time=min(0.5, (d - 1) / 8), rate_func=linear)
        self.limpiar()
        self.titulo("Pero no vale en cualquier sistema de referencia")
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 2.9)
        t = ValueTracker(0)

        def bus():
            tt = t.get_value()
            # el autobús frena: x(t) con desaceleración constante a partir de t=1
            if tt < 1:
                x = -3.0 + 2.0 * tt
                a = 0.0
            else:
                s_ = min(tt - 1, 2.0)
                x = -1.0 + 2.0 * s_ - 0.5 * 1.0 * s_ ** 2
                a = -1.0
            caja_ = Rectangle(width=4.2, height=2.2, color=AZUL, fill_opacity=0.06).move_to([x, -1.75, 0])
            ruedas = VGroup(Circle(radius=0.19, color=AZUL).move_to([x - 1.4, -2.71, 0]),
                            Circle(radius=0.19, color=AZUL).move_to([x + 1.4, -2.71, 0]))
            # la pelota conserva su velocidad: rueda hacia adelante dentro del bus
            if tt < 1:
                xb = x - 1.0
            else:
                s_ = min(tt - 1, 2.0)
                xb = -1.0 - 1.0 + 2.0 * s_
                xb = min(xb, x + 1.7)
            bola = Dot([xb, -2.5, 0], radius=0.16, color=ORO)
            return VGroup(caja_, ruedas, bola)
        bs = always_redraw(bus)
        txt = VGroup(
            X(r"El autobús frena. Dentro, la pelota \emph{acelera} hacia adelante...", size=28, ancho=11.0),
            X(r"...sin que ningún cuerpo la empuje. En el sistema del autobús, \textbf{la primera ley falla}.",
              size=28, ancho=11.0, color=ROJO),
        ).arrange(DOWN, buff=0.22).move_to([0, 1.5, 0])
        with self.voz("Observa este autobús que frena. Para un pasajero, la pelota del suelo arranca sola hacia "
                      "adelante, sin que ningún cuerpo la empuje. En el sistema de referencia del autobús, la primera "
                      "ley es falsa.") as d:
            self.play(FadeIn(bs), Create(suelo), FadeIn(txt[0]), run_time=1)
            self.play(t.animate.set_value(3.0), run_time=min(d - 1.2, 4.5), rate_func=linear)
            self.play(FadeIn(txt[1]), run_time=0.6)
        bs.clear_updaters()
        self.limpiar()
        self.titulo("El contenido físico de la primera ley")
        pts = [(r"\textbf{Sistema inercial}: aquel en el que se cumple la primera ley.",
                "Los sistemas en que se cumple la primera ley se llaman inerciales."),
               (r"La ley no es una perogrullada ni un caso particular de la segunda: afirma que \textbf{tales sistemas "
                r"existen}. Es una afirmación sobre el mundo, contrastable.",
                "Y aquí está la clave que casi todos los libros pasan por alto. Si la primera ley fuera sólo el caso "
                "efe igual a cero de la segunda, sería una trivialidad. Su verdadero contenido es afirmar que existen "
                "sistemas de referencia en los que esto se cumple. Eso es una afirmación sobre el mundo, y puede ser "
                "falsa."),
               (r"La segunda ley sólo tiene sentido \emph{dentro} de un sistema inercial. La primera define el "
                r"escenario; la segunda, la obra.",
                "Además, la primera ley es lógicamente previa: la segunda sólo tiene sentido dentro de un sistema "
                "inercial. La primera define el escenario, la segunda escribe la obra."),
               (r"El sistema \textbf{heliocéntrico} (origen en el Sol, ejes a estrellas lejanas) es inercial con gran "
                r"precisión. Todo sistema en MRU respecto de uno inercial también lo es: hay \textbf{infinitos}.",
                "Con gran precisión es inercial el sistema heliocéntrico, con origen en el Sol y ejes dirigidos a "
                "estrellas lejanas. Y cualquier sistema que se mueva respecto de él en línea recta con velocidad "
                "constante es también inercial: existen infinitos, todos equivalentes.")]
        self.puntos(pts, size=29, ancho=11.5, buff=0.42)
        self.limpiar()
        self.complemento()
        self.titulo("¿Y la Tierra? Cuánto se equivoca uno al llamarla inercial")
        t = tabla([[r"Rotación diaria (ecuador)", r"$\omega^2R$", r"$3{,}4\cdot10^{-2}$ m/s$^2$", r"$0{,}35~\%$ de $g$"],
                   [r"Órbita alrededor del Sol", r"$\Omega^2 d$", r"$5{,}9\cdot10^{-3}$ m/s$^2$", r"$0{,}06~\%$ de $g$"],
                   [r"Sol en la Galaxia", r"---", r"$\sim2\cdot10^{-10}$ m/s$^2$", r"despreciable"]],
                  cabeceras=["Efecto", "Orden", "Aceleración", r"Frente a $g=9{,}8$ m/s$^2$"],
                  colores=[TEXTO, TENUE, ORO, VERDE], size=27)
        ajustar(t, ancho=12.4, alto=3.2, centro=np.array([0, 0.5, 0]))
        self.decir("Pongamos números. Un punto del ecuador tiene, por la rotación diaria, una aceleración de tres "
                   "coma cuatro centésimas de metro por segundo cuadrado: un tercio de uno por ciento de ge. Por la "
                   "órbita terrestre, seis milésimas. Y por el giro del Sol en la Galaxia, diez órdenes de magnitud "
                   "menos.", FadeIn(t), run_time=3)
        s = sutileza(r"Por eso un laboratorio terrestre es inercial \emph{a efectos prácticos}, pero no exactamente: "
                     r"el péndulo de Foucault y los ciclones delatan la diferencia. En el capítulo IV la trataremos "
                     r"como se debe, con fuerzas de inercia.", ancho=10.5)
        s.move_to([0, -2.3, 0])
        self.decir("Por eso un laboratorio terrestre es inercial a efectos prácticos, pero no exactamente. El péndulo "
                   "de Foucault y el giro de los ciclones delatan la diferencia, y en el capítulo cuatro la trataremos "
                   "como corresponde.", FadeIn(s))
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 8
    def s8(self):
        self.seccion(8, "Masa y cantidad de movimiento de un cuerpo")
        self.titulo("Cómo se mide una masa sin usar una balanza")
        suelo = Line(LEFT * 6.6, RIGHT * 6.6, color=TENUE).shift(DOWN * 1.9)
        b1 = bloque(1.0, 0.8, AZUL, "m_1").next_to(suelo, UP, buff=0.05).shift(LEFT * 0.95)
        b2 = bloque(1.7, 1.0, ROJO, "m_2").next_to(suelo, UP, buff=0.05).shift(RIGHT * 1.15)
        hilo = Line(b1[0].get_right() + DOWN * 0.3, b2[0].get_left() + DOWN * 0.3, color=TEXTO, stroke_width=1.5)
        res = resorte(b1[0].get_right() + UP * 0.12, b2[0].get_left() + UP * 0.12, vueltas=6, amp=0.12)
        hip = hipotesis([r"superficie sin rozamiento", r"el sistema de los dos cuerpos es \textbf{cerrado}",
                         r"parten del reposo"], ancho=4.2)
        hip.move_to([4.2, 1.6, 0])
        self.decir("La masa se define midiendo, no pesando. Dos cuerpos en reposo sobre una superficie sin rozamiento "
                   "se mantienen juntos con un resorte comprimido y un hilo. Forman un sistema cerrado: sólo "
                   "interactúan entre sí.", Create(suelo), FadeIn(b1), FadeIn(b2), FadeIn(res), Create(hilo), FadeIn(hip))
        v1, v2 = -2.2, 1.1
        with self.voz("Quemamos el hilo. Salen despedidos en sentidos opuestos, y el más masivo adquiere menos "
                      "velocidad.") as d:
            self.play(FadeOut(hilo), run_time=0.3)
            self.play(b1.animate.shift(RIGHT * v1 * 1.3), b2.animate.shift(RIGHT * v2 * 1.3), FadeOut(res),
                      run_time=1.6, rate_func=rush_from)
        v1f = flecha(b1.get_center() + UP * 0.9, b1.get_center() + UP * 0.9 + RIGHT * v1 * 0.75, color=AZUL)
        v2f = flecha(b2.get_center() + UP * 0.9, b2.get_center() + UP * 0.9 + RIGHT * v2 * 0.75, color=ROJO)
        self.play(GrowArrow(v1f), GrowArrow(v2f), run_time=0.8)
        self.limpiar()
        pasos = [(r"\frac{|\Delta\vb v_2|}{|\Delta\vb v_1|}=\text{const}\ \ \text{(para esos dos cuerpos)}",
                  "El hecho experimental es que esa razón de velocidades sale siempre la misma para esos dos cuerpos, "
                  "no importa cómo de comprimido estuviera el resorte, ni si usamos un imán o un explosivo en su lugar."),
                 (r"\frac{m_1}{m_2}\equiv\frac{|\Delta\vb v_2|}{|\Delta\vb v_1|}",
                  "Eso permite definir el cociente de masas como la razón inversa de los cambios de velocidad. "
                  "Eligiendo un cuerpo patrón, queda definida la masa de cualquier otro."),
                 (r"m_1\Delta\vb v_1=-m_2\Delta\vb v_2",
                  "Escrito con vectores, los cambios son opuestos."),
                 (r"\vb p\equiv m\vb v\ \Rightarrow\ \Delta\vb p_1+\Delta\vb p_2=0",
                  "Esto sugiere definir la cantidad de movimiento, pe igual a eme ve. Entonces los cambios de las dos "
                  "cantidades de movimiento suman cero."),
                 (r"\vb p_1+\vb p_2=\text{const}",
                  "Es decir: la cantidad de movimiento total de este sistema cerrado se conserva. En el capítulo tres "
                  "lo generalizaremos a ene cuerpos.")]
        self.cadena(pasos, size=38, centro_y=-0.1)
        self.limpiar()
        props = VGroup(
            vineta(X(r"La masa es \textbf{aditiva}: la de un cuerpo es la suma de las de sus partes "
                     r"(en mecánica clásica).", size=28, ancho=11.0), color=VERDE),
            vineta(X(r"Es una \textbf{propiedad del cuerpo}: no depende de su velocidad ni de dónde esté.", size=28, ancho=11.0), color=VERDE),
            vineta(X(r"Mide la \textbf{inercia}: la resistencia a cambiar de velocidad.", size=28, ancho=11.0), color=VERDE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 1.4, 0])
        self.decir("Tres propiedades que conviene fijar. La masa es aditiva en mecánica clásica; es una propiedad del "
                   "cuerpo, no de su estado de movimiento; y mide la inercia, es decir, la resistencia a cambiar de "
                   "velocidad.", FadeIn(props), run_time=2.5)
        s = sutileza(r"Esta masa es la \textbf{masa inercial}. En el § 16 aparecerá otra, la \emph{gravitatoria}, "
                     r"definida por la atracción. Que sean iguales es un hecho experimental asombroso, no una "
                     r"tautología: es la base de la relatividad general (§ 47).", ancho=10.5)
        s.move_to([0, -1.9, 0])
        self.decir("Y una advertencia que daremos por buena hasta el capítulo seis: ésta es la masa inercial. Hay otra "
                   "masa, la gravitatoria, definida por la atracción entre cuerpos. Que ambas coincidan es un hecho "
                   "experimental asombroso, no una tautología, y es la base de la relatividad general.", FadeIn(s))
        self.limpiar()

    # ================================================================== § 9
    def s9(self):
        self.seccion(9, "Segunda ley de Newton")
        self.titulo("La ecuación central de la mecánica")
        ley = resultado(r"\frac{\dd\vb p}{\dd t}=\vb F", size=76)
        ley.move_to([0, 1.9, 0])
        self.decir("La segunda ley dice que la rapidez de variación de la cantidad de movimiento es igual a la fuerza "
                   "que actúa sobre el cuerpo. La fuerza es, por definición, la medida de la acción de los otros "
                   "cuerpos.", FadeIn(ley))
        caso = VGroup(M(r"m=\text{const}\ \Longrightarrow\ m\frac{\dd\vb v}{\dd t}=m\vb w=\vb F", size=46),
                      X(r"La aceleración tiene la dirección de la fuerza y es inversamente proporcional a la masa.",
                        size=28, ancho=10.5))
        caso.arrange(DOWN, buff=0.3).move_to([0, -0.4, 0])
        self.decir("Si la masa es constante, sale de la derivada y recuperamos la forma que todos conocemos: eme "
                   "doble ve igual a efe. La aceleración tiene la dirección de la fuerza y es inversamente "
                   "proporcional a la masa.", FadeIn(caso), run_time=2)
        s = sutileza(r"¿Por qué escribir $\dd\vb p/\dd t$ y no $m\vb w$? Porque la forma con $\vb p$ sigue siendo "
                     r"válida en relatividad (§ 67), donde $\vb p=\gamma m\vb v$. La forma $m\vb w=\vb F$ es el caso "
                     r"particular de masa constante y $v\ll c$.", ancho=10.5)
        s.move_to([0, -2.5, 0])
        self.decir("¿Y por qué escribirla con la cantidad de movimiento en vez de con la aceleración? Porque la forma "
                   "con pe sobrevive a la relatividad, donde la cantidad de movimiento ya no es eme ve. La forma eme "
                   "doble ve igual a efe es el caso particular de masa constante y velocidades pequeñas.", FadeIn(s))
        self.limpiar()

        self.complemento()
        self.titulo("La trampa de la masa variable")
        err = error_frecuente(r"«Para un cohete, como $m$ cambia, basta escribir "
                              r"$\dfrac{\dd(m\vb v)}{\dd t}=\vb F_{\text{ext}}$.» \textbf{Falso}.", ancho=10.5)
        err.move_to([0, 2.0, 0])
        self.decir("Aquí conviene detenerse, porque es un error que aparece hasta en libros de texto. Si la masa del "
                   "cuerpo cambia, mucha gente escribe directamente la derivada de eme ve igual a la fuerza exterior. "
                   "Eso es falso.", FadeIn(err))
        raz = VGroup(
            X(r"La segunda ley vale para un \textbf{sistema de masa fija}. Un cohete que expulsa gas es un sistema "
              r"\emph{abierto}: la materia que sale se lleva cantidad de movimiento.", size=28, ancho=11.0),
            X(r"Lo correcto es aplicar la conservación al sistema cerrado \textbf{cohete + gas expulsado}:", size=28, ancho=11.0),
            M(r"m\,\dd\vb v=-\vb u\,\dd m+\vb F_{\text{ext}}\dd t", size=42, color=ORO),
            X(r"con $\vb u$ la velocidad del gas \emph{relativa al cohete}. De aquí sale la ecuación de Tsiolkovski, "
              r"$v=u\ln(m_0/m)$, que no se obtiene de la fórmula ingenua.", size=28, ancho=11.0),
        ).arrange(DOWN, buff=0.28).move_to([0, -0.6, 0])
        self.decir("La razón es que la segunda ley vale para un sistema de masa fija. Un cohete que expulsa gas es un "
                   "sistema abierto, y la materia que sale se lleva cantidad de movimiento. Lo correcto es aplicar la "
                   "conservación al sistema cerrado formado por el cohete y el gas expulsado.", FadeIn(raz[:2]), run_time=2.5)
        self.decir("Así aparece el término menos u d eme, con u la velocidad del gas relativa al cohete. De ahí sale la "
                   "ecuación de Tsiolkovski, que volveremos a encontrar en el capítulo tres y que la fórmula ingenua "
                   "no reproduce.", FadeIn(raz[2:]), run_time=2.5)
        self.fin_complemento()
        self.limpiar()

        self.titulo("Superposición: las fuerzas no se estorban")
        O = LEFT * 4.3 + DOWN * 2.0
        f1 = flecha(O, O + np.array([2.6, 0.5, 0]), color=AZUL)
        f2 = flecha(O, O + np.array([0.6, 2.3, 0]), color=VERDE)
        fr = flecha(O, O + np.array([3.2, 2.8, 0]), color=ROJO)
        cuerpo = Dot(O, radius=0.13, color=TEXTO)
        l1 = M(r"\vb F_1", color=AZUL, size=32).next_to(f1.get_end(), DOWN, buff=0.1)
        l2 = M(r"\vb F_2", color=VERDE, size=32).next_to(f2.get_end(), LEFT, buff=0.1)
        lr = M(r"\vb F=\sum\vb F_i", color=ROJO, size=32).next_to(fr.get_end(), RIGHT, buff=0.1)
        txt = VGroup(
            X(r"\textbf{Principio de superposición}: si varias fuerzas actúan a la vez, el cuerpo se mueve como si "
              r"actuara una sola, su \emph{resultante}.", size=28, ancho=5.3),
            X(r"Equivale a decir que cada fuerza produce su aceleración \emph{con independencia} de las demás.",
              size=28, ancho=5.3),
            M(r"m\vb w=\sum_i\vb F_i", size=40, color=ORO),
            X(r"No es un teorema: es un hecho experimental, y además define lo que entendemos por «fuerza».",
              size=26, ancho=5.3, color=TENUE),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.9, 0.4, 0])
        self.decir("Si sobre el cuerpo actúan varias fuerzas, se mueve como si actuara una sola: su resultante, la "
                   "suma vectorial. Dicho de otro modo, cada fuerza produce su aceleración con independencia de las "
                   "demás.", FadeIn(cuerpo), GrowArrow(f1), GrowArrow(f2), FadeIn(l1), FadeIn(l2), FadeIn(txt[:2]), run_time=2.5)
        self.decir("No es un teorema que se demuestre: es un hecho experimental, y de paso es lo que da sentido a la "
                   "propia palabra fuerza.", GrowArrow(fr), FadeIn(lr), FadeIn(txt[2:]), run_time=2)
        self.limpiar()

        self.titulo("La segunda ley es una ecuación diferencial: determinismo")
        eq = M(r"m\,\ddot{\vb r}=\vb F\left(\vb r,\dot{\vb r},t\right)", size=50, color=ORO).move_to([0, 2.2, 0])
        self.decir("Mirada de cerca, la segunda ley es una ecuación diferencial de segundo orden: la fuerza puede "
                   "depender de la posición, de la velocidad y del tiempo.", Write(eq))
        ax, g = grafica([0, 6, 1], [-3, 3, 1], "t", "x", 6.4, 3.4, centro=LEFT * 3.0 + DOWN * 1.1)
        curvas = VGroup()
        cols = [ORO, AZUL, VERDE, ROJO, LILA]
        for i, (x0, v0) in enumerate([(0, 1.1), (0, 0.6), (0.8, 0.0), (-0.8, 0.9), (0, -0.5)]):
            curvas.add(ax.plot(lambda t, x0=x0, v0=v0: x0 * np.cos(1.3 * t) + v0 / 1.3 * np.sin(1.3 * t),
                               x_range=[0, 6], color=cols[i], stroke_width=3))
        txt = VGroup(
            X(r"La \emph{misma} ecuación, con \textbf{condiciones iniciales} distintas, da trayectorias distintas.",
              size=28, ancho=4.8),
            M(r"\vb r(0),\ \dot{\vb r}(0)\ \Longrightarrow\ \vb r(t)\ \text{única}", size=34, color=ORO),
            X(r"Por eso el \textbf{estado mecánico} se define con posición \emph{y} velocidad: conocido en un "
              r"instante, determina todo el futuro (y todo el pasado).", size=28, ancho=4.8),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.0, -0.7, 0])
        self.decir("Resolverla exige dos datos adicionales: la posición y la velocidad iniciales. Aquí ves la misma "
                   "ecuación resuelta con cinco condiciones iniciales distintas.",
                   Create(g), LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.25), FadeIn(txt[0]), run_time=3)
        self.decir("Dadas esas dos cosas, la solución es única. Por eso el estado mecánico se define con posición y "
                   "velocidad: conocido en un instante, determina todo el futuro y también todo el pasado. Esto es el "
                   "determinismo de la mecánica clásica.", FadeIn(txt[1:]), run_time=2.5)
        self.limpiar()
        imp = VGroup(M(r"\dd\vb p=\vb F\,\dd t", size=44),
                     M(r"\vb p_2-\vb p_1=\int_{t_1}^{t_2}\vb F\,\dd t\equiv\text{impulso}", size=44, color=ORO),
                     X(r"Útil cuando la fuerza es intensa y breve, y no se conoce su detalle: un choque, un golpe de "
                       r"raqueta. Sólo importa el área bajo $F(t)$.", size=28, ancho=10.5))
        imp.arrange(DOWN, buff=0.35).move_to([0, 0.5, 0])
        self.decir("Una forma equivalente y muy práctica: el cambio de cantidad de movimiento es igual al impulso de "
                   "la fuerza, su integral en el tiempo. Es la forma que se usa cuando la fuerza es intensa y breve y "
                   "no conocemos su detalle, como en un choque o un golpe de raqueta: sólo importa el área bajo la "
                   "curva.", FadeIn(imp), run_time=3)
        self.limpiar()

    # ================================================================== § 10
    def s10(self):
        self.seccion(10, "Unidades y dimensiones de las magnitudes físicas")
        self.titulo("Básicas, derivadas y fórmula dimensional")
        pts = [(r"En mecánica bastan \textbf{tres} magnitudes básicas. En el SI: longitud (m), masa (kg), tiempo (s).",
                "Para medir hace falta elegir unidades. En mecánica bastan tres magnitudes básicas: longitud, masa y "
                "tiempo, con el metro, el kilogramo y el segundo."),
               (r"Las demás son \textbf{derivadas}, a través de las fórmulas físicas: "
                r"$1\ \text{N}=1\ \text{kg}\cdot\text{m}/\text{s}^2$ (segunda ley).",
                "Todas las demás son derivadas, a través de las fórmulas. El newton se define por la segunda ley: la "
                "fuerza que da a un kilogramo una aceleración de un metro por segundo cuadrado."),
               (r"\textbf{Fórmula dimensional}: $[F]=\mathsf{L\,M\,T^{-2}}$, \ $[v]=\mathsf{L\,T^{-1}}$, \ "
                r"$[p]=\mathsf{L\,M\,T^{-1}}$, \ $[A]=\mathsf{L^2MT^{-2}}$.",
                "La fórmula dimensional indica cómo depende una magnitud de las básicas. La de la fuerza es longitud "
                "por masa partido por tiempo al cuadrado."),
               (r"\textbf{Homogeneidad}: los dos miembros de toda ecuación física, y todos los sumandos, han de tener "
                r"la misma dimensión. Es la primera comprobación de cualquier resultado.",
                "Y la regla de oro: los dos miembros de una ecuación física, y cada uno de sus sumandos, deben tener "
                "la misma dimensión. Es la primera comprobación que hay que hacer a cualquier resultado; detecta la "
                "mayoría de los errores de álgebra.")]
        self.puntos(pts, size=29, ancho=11.5, buff=0.4)
        self.limpiar()
        self.titulo("Análisis dimensional: adivinar sin resolver")
        pasos = [(r"\tau=C\,l^{\alpha}g^{\beta}m^{\gamma}",
                  "¿De qué depende el período de un péndulo? Supongamos que puede depender de la longitud, de ge y de "
                  "la masa, con exponentes desconocidos y una constante sin dimensiones."),
                 (r"\mathsf{T}=\mathsf{L}^{\alpha}\left(\mathsf{L}\,\mathsf{T}^{-2}\right)^{\beta}\mathsf{M}^{\gamma}",
                  "Escribimos la igualdad entre dimensiones."),
                 (r"\mathsf{M}:\ \gamma=0;\quad \mathsf{T}:\ -2\beta=1;\quad \mathsf{L}:\ \alpha+\beta=0",
                  "Comparando los exponentes de masa, tiempo y longitud queda un sistema de tres ecuaciones."),
                 (r"\gamma=0,\quad \beta=-\tfrac12,\quad \alpha=\tfrac12",
                  "Y se resuelve de inmediato."),
                 (r"\tau=C\sqrt{\frac{l}{g}}",
                  "Resultado: el período es proporcional a la raíz de ele sobre ge, y no depende de la masa. Lo hemos "
                  "obtenido sin escribir una sola ecuación de movimiento.")]
        self.cadena(pasos, size=38, centro_y=-0.2)
        self.limpiar()
        lim = VGroup(
            marco(VGroup(T("Lo que da", size=27, color=VERDE, bold=True),
                         X(r"La \textbf{forma} de la ley: de qué depende y con qué potencias. Permite escalar "
                           r"resultados y comprobar fórmulas.", size=27, ancho=4.6)).arrange(DOWN, buff=0.2), color=VERDE),
            marco(VGroup(T("Lo que no da", size=27, color=ROJO, bold=True),
                         X(r"La constante $C$ (aquí $2\pi$) ni los factores adimensionales. Y falla si se olvida una "
                           r"variable relevante.", size=27, ancho=4.6)).arrange(DOWN, buff=0.2), color=ROJO),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.5, 0])
        self.decir("Conviene ser honestos sobre su alcance. El análisis dimensional da la forma de la ley: de qué "
                   "depende y con qué potencias. No da la constante numérica, que aquí vale dos pi, y falla si "
                   "olvidamos una variable relevante, por ejemplo la amplitud.", FadeIn(lim), run_time=3)
        self.complemento()
        tay = marco(VGroup(
            T("Un caso célebre: G. I. Taylor, 1950", size=27, color=CIAN, bold=True),
            X(r"A partir de fotografías publicadas de la primera explosión nuclear, con el radio $R$ de la bola de "
              r"fuego, el tiempo $t$ y la densidad del aire $\rho$, el único grupo adimensional posible da", size=26, ancho=10.0),
            M(r"E\sim\frac{\rho R^5}{t^2}", size=40, color=CIAN),
            X(r"Taylor obtuvo $\approx17$ kt, frente a las 21 kt publicadas entonces y las $\approx25$ kt que se "
              r"estiman hoy: un $20$–$30$~\% de error \emph{sin conocer la constante} y con fotos de prensa.",
              size=26, ancho=10.0),
        ).arrange(DOWN, buff=0.2), color=CIAN)
        tay.move_to([0, -1.6, 0])
        self.decir("Y un caso célebre que muestra hasta dónde llega. En mil novecientos cincuenta, Geoffrey Taylor "
                   "tomó fotografías publicadas de la primera explosión nuclear, con el radio de la bola de fuego y "
                   "los tiempos. Con sólo el radio, el tiempo y la densidad del aire, el único grupo adimensional "
                   "posible da la energía como ro erre a la quinta sobre te cuadrado. Así dedujo la energía liberada, "
                   "que era información clasificada: unas diecisiete kilotoneladas, frente a las veintiuna que se "
                   "publicaron entonces y las veinticinco que se estiman hoy. Un error del veinte al treinta por "
                   "ciento, sin conocer la constante numérica y a partir de fotografías de prensa.",
                   FadeIn(tay), run_time=4)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 11
    def s11(self):
        self.seccion(11, "Tercera ley de Newton")
        self.titulo("Acción y reacción, con todas las letras")
        ley = resultado(r"\vb F_{12}=-\vb F_{21}", size=64)
        ley.move_to([0, 2.3, 0])
        self.decir("La tercera ley: las fuerzas con que interactúan dos cuerpos son iguales en módulo y opuestas en "
                   "sentido.", FadeIn(ley))
        c1 = Circle(radius=0.5, color=AZUL, fill_opacity=0.4).move_to(LEFT * 3.2 + DOWN * 0.9)
        c2 = Circle(radius=0.75, color=ROJO, fill_opacity=0.4).move_to(RIGHT * 2.6 + DOWN * 0.9)
        l1 = M("1", size=34).move_to(c1)
        l2 = M("2", size=34).move_to(c2)
        recta = DashedLine(LEFT * 6.2, RIGHT * 6.0, color=TENUE).shift(DOWN * 0.9)
        f12 = flecha(c1.get_right(), c1.get_right() + RIGHT * 1.7, color=AZUL)
        f21 = flecha(c2.get_left(), c2.get_left() + LEFT * 1.7, color=ROJO)
        lf12 = M(r"\vb F_{12}", color=AZUL, size=32).next_to(f12, UP, buff=0.1)
        lf21 = M(r"\vb F_{21}", color=ROJO, size=32).next_to(f21, UP, buff=0.1)
        self.decir("Y, en su forma fuerte, actúan además a lo largo de la recta que une los cuerpos.",
                   FadeIn(c1), FadeIn(c2), FadeIn(l1), FadeIn(l2), Create(recta),
                   GrowArrow(f12), GrowArrow(f21), FadeIn(lf12), FadeIn(lf21), run_time=2)
        err = error_frecuente(r"«Si las fuerzas son iguales y opuestas, se anulan y nada se mueve.» Actúan sobre "
                              r"\textbf{cuerpos distintos}: nunca se suman en la ecuación de un mismo cuerpo. Sólo se "
                              r"cancelan al sumar sobre \emph{todo} el sistema.", ancho=10.5)
        err.move_to([0, -2.45, 0])
        self.decir("Y el malentendido clásico: si son iguales y opuestas, ¿por qué no se anulan? Porque actúan sobre "
                   "cuerpos distintos. Nunca se suman en la ecuación de un mismo cuerpo. Sólo se cancelan cuando "
                   "sumamos las ecuaciones de todo el sistema, y de ahí saldrá la conservación de la cantidad de "
                   "movimiento.", FadeIn(err))
        self.limpiar()
        self.titulo("Las dos formas, y para qué sirve cada una")
        izq = VGroup(M(r"\vb F_{12}=-\vb F_{21}", size=38, color=AZUL),
                     X(r"\textbf{Forma débil}. Basta para que se conserve la \emph{cantidad de movimiento} total.",
                       size=27, ancho=4.3))
        izq.arrange(DOWN, buff=0.3)
        der = VGroup(M(r"\vb F_{12}\parallel(\vb r_1-\vb r_2)", size=38, color=VERDE),
                     X(r"\textbf{Forma fuerte} (colineal). Hace falta además para que se conserve el \emph{momento "
                       r"angular} (§ 29).", size=27, ancho=4.3))
        der.arrange(DOWN, buff=0.3)
        self.dos_columnas(izq, der, ("Iguales y opuestas", "Y sobre la misma recta"), (AZUL, VERDE),
                          narr="Conviene distinguir dos versiones. La forma débil, iguales y opuestas, basta para que "
                               "se conserve la cantidad de movimiento. La forma fuerte añade que están sobre la misma "
                               "recta, y hace falta para que se conserve el momento angular, como veremos en el "
                               "parágrafo veintinueve.")
        self.limpiar()
        self.complemento()
        self.titulo("Dónde falla la tercera ley")
        O = LEFT * 3.4 + DOWN * 0.8
        q1 = Dot(O, radius=0.16, color=AZUL)
        q2 = Dot(O + RIGHT * 3.0 + UP * 1.4, radius=0.16, color=ROJO)
        v1 = flecha(q1.get_center(), q1.get_center() + RIGHT * 1.3, color=AZUL, grosor=4)
        v2 = flecha(q2.get_center(), q2.get_center() + UP * 1.3, color=ROJO, grosor=4)
        lv1 = M(r"\vb v_1", size=28, color=AZUL).next_to(v1, DOWN, buff=0.08)
        lv2 = M(r"\vb v_2", size=28, color=ROJO).next_to(v2, RIGHT, buff=0.08)
        fm1 = flecha(q1.get_center(), q1.get_center() + UP * 1.0, color=CIAN, grosor=5)
        fm2 = VGroup()
        txt = VGroup(
            X(r"Dos cargas en movimiento con velocidades \emph{perpendiculares}: la fuerza magnética que una ejerce "
              r"sobre la otra no es opuesta a la recíproca. Incluso puede ser \textbf{nula en un sentido y no en el "
              r"otro}.", size=27, ancho=5.2),
            X(r"La causa: las interacciones se transmiten por \textbf{campos}, con velocidad finita $\le c$. Durante "
              r"el retardo, «acción» y «reacción» no son simultáneas.", size=27, ancho=5.2),
            X(r"La conservación de $\vb p$ se salva si se cuenta la cantidad de movimiento que transporta el "
              r"\emph{propio campo}.", size=27, ancho=5.2, color=ORO),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.8, 0.3, 0])
        self.decir("La tercera ley no es una verdad absoluta. Tomemos dos cargas eléctricas que se mueven con "
                   "velocidades perpendiculares. La fuerza magnética que una ejerce sobre la otra no es opuesta a la "
                   "recíproca: en esta configuración una de ellas puede ser nula mientras la otra no lo es.",
                   FadeIn(q1), FadeIn(q2), GrowArrow(v1), GrowArrow(v2), FadeIn(lv1), FadeIn(lv2),
                   GrowArrow(fm1), FadeIn(txt[0]), run_time=3)
        self.decir("La causa es que las interacciones se transmiten mediante campos, con velocidad finita, como mucho "
                   "la de la luz. Mientras dura el retardo, acción y reacción no son simultáneas, y hablar de que son "
                   "opuestas pierde sentido.", FadeIn(txt[1]), run_time=2)
        self.decir("La conservación de la cantidad de movimiento, en cambio, se salva: basta contar también la que "
                   "transporta el propio campo electromagnético. Es una lección profunda: las leyes de conservación "
                   "son más robustas que las leyes de fuerzas.", FadeIn(txt[2]), run_time=2.5)
        self.fin_complemento()
        hip = hipotesis([r"$v\ll c$ para todos los cuerpos", r"la interacción puede tratarse como \emph{instantánea}"],
                        ancho=5.0, titulo="Dominio de validez de la 3.ª ley")
        hip.move_to([0, -2.9, 0])
        self.decir("Para la mecánica clásica, con velocidades mucho menores que la de la luz, el retardo es "
                   "despreciable, la interacción puede tratarse como instantánea, y la tercera ley se cumple con "
                   "excelente aproximación.", FadeIn(hip))
        self.limpiar()

    # ================================================================== § 12
    def s12(self):
        self.seccion(12, "Principio de relatividad de Galileo")
        self.titulo("Las transformaciones de Galileo")
        O = LEFT * 5.8 + DOWN * 2.5
        V = 0.72
        t = ValueTracker(0)
        K = VGroup(flecha(O, O + RIGHT * 6.4, color=TENUE, grosor=3), flecha(O, O + UP * 4.3, color=TENUE, grosor=3))
        lK = VGroup(M("x", size=28, color=TENUE).next_to(K[0].get_end(), DOWN, buff=0.1),
                    M("y", size=28, color=TENUE).next_to(K[1].get_end(), LEFT, buff=0.1),
                    M("K", size=32, color=TENUE).next_to(O, DL, buff=0.1))

        def kp():
            o = O + RIGHT * (0.5 + V * t.get_value()) + UP * 0.18
            return VGroup(flecha(o, o + RIGHT * 3.9, color=AZUL, grosor=3), flecha(o, o + UP * 3.6, color=AZUL, grosor=3),
                          M("K'", size=30, color=AZUL).next_to(o, DR, buff=0.06),
                          M("x'", size=28, color=AZUL).next_to(o + RIGHT * 3.9, DOWN, buff=0.08))
        Kp = always_redraw(kp)
        Vf = always_redraw(lambda: flecha(O + RIGHT * (0.5 + V * t.get_value()) + UP * 4.0,
                                          O + RIGHT * (1.6 + V * t.get_value()) + UP * 4.0, color=AZUL, grosor=4))
        lV = always_redraw(lambda: M(r"\vb V", size=30, color=AZUL).next_to(Vf, UP, buff=0.05))
        P = O + RIGHT * 4.4 + UP * 2.5
        pP = Dot(P, color=ORO)
        r = flecha(O, P, color=ORO, grosor=3)
        rp = always_redraw(lambda: flecha(O + RIGHT * (0.5 + V * t.get_value()) + UP * 0.18, P, color=VERDE, grosor=3))
        eqs = VGroup(
            M(r"x=x'+Vt,\quad y=y',\quad z=z'", size=34),
            M(r"t=t'\quad\text{(tiempo absoluto)}", size=34, color=ROJO),
            M(r"\vb r=\vb r'+\vb Vt", size=34),
            M(r"\vb v=\vb v'+\vb V", size=38, color=VERDE),
            M(r"\vb w=\vb w'", size=44, color=ORO),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.1, 0.1, 0])
        self.decir("Tomemos dos sistemas: ka, inercial, y ka prima, que se mueve respecto de él con velocidad "
                   "constante a lo largo del eje equis. En el instante cero sus orígenes coinciden.",
                   FadeIn(K), FadeIn(lK), FadeIn(Kp), FadeIn(Vf), FadeIn(lV))
        with self.voz("Las coordenadas de un mismo punto se relacionan por las transformaciones de Galileo. Y aquí "
                      "está la hipótesis oculta de toda la mecánica clásica: el tiempo es el mismo en los dos "
                      "sistemas. Te igual a te prima.") as d:
            self.play(FadeIn(pP), GrowArrow(r), FadeIn(rp), run_time=1)
            self.play(t.animate.set_value(3.2), Write(eqs[0]), Write(eqs[1]), run_time=min(4, d - 1.2), rate_func=linear)
        self.decir("En forma vectorial, erre igual a erre prima más ve te. Derivando una vez, las velocidades se "
                   "suman: es la ley clásica de composición de velocidades.", Write(eqs[2]), Write(eqs[3]))
        self.decir("Y derivando otra vez, como ve mayúscula es constante, su derivada se anula: las aceleraciones son "
                   "iguales en ambos sistemas. La aceleración es invariante galileana.", Write(eqs[4]))
        self.play(FadeIn(caja(eqs[4])), run_time=0.5)
        for m in (Kp, Vf, lV, rp):
            m.clear_updaters()
        self.limpiar()
        self.titulo("De la invariancia a la covariancia de las leyes")
        pasos = [(r"m'=m,\qquad \vb F'=\vb F",
                  "En mecánica clásica, la masa no depende del sistema de referencia, y las fuerzas tampoco: dependen "
                  "de distancias relativas y de velocidades relativas, que son las mismas en ka y en ka prima."),
                 (r"m\vb w=\vb F\quad\Longleftrightarrow\quad m'\vb w'=\vb F'",
                  "Entonces, si la segunda ley vale en ka, al transformar queda idéntica en ka prima. Se dice que es "
                  "covariante: conserva su forma."),
                 (r"\Rightarrow\ \text{ningún experimento mecánico interno distingue reposo de MRU}",
                  "Y de ahí el principio de relatividad de Galileo: ningún experimento mecánico realizado dentro de un "
                  "sistema inercial permite saber si está en reposo o en movimiento rectilíneo uniforme.")]
        self.cadena(pasos, size=36, centro_y=0.6)
        s = sutileza(r"Cuidado: el principio \textbf{no} dice que «todo sea relativo». La \emph{velocidad} es "
                     r"relativa, pero la \emph{aceleración} es absoluta en mecánica clásica: todos los sistemas "
                     r"inerciales coinciden en ella, y un sistema acelerado se delata solo (§ 32).", ancho=10.5)
        s.move_to([0, -2.6, 0])
        self.decir("Y una precisión importante: el principio no dice que todo sea relativo. La velocidad es relativa, "
                   "pero la aceleración es absoluta: todos los sistemas inerciales coinciden en ella, y un sistema "
                   "acelerado se delata a sí mismo, como vimos con el autobús.", FadeIn(s))
        self.limpiar()
        self.titulo("La prueba del vagón")
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 3.0)
        tt = ValueTracker(0)
        Vb = 1.5
        x0 = -5.4
        g = 1.7

        def vagon():
            x = x0 + Vb * tt.get_value()
            caja_ = Rectangle(width=3.4, height=2.8, color=AZUL, fill_opacity=0.07).move_to([x, -1.55, 0])
            ruedas = VGroup(Circle(radius=0.16, color=AZUL).move_to([x - 1.2, -2.85, 0]),
                            Circle(radius=0.16, color=AZUL).move_to([x + 1.2, -2.85, 0]))
            return VGroup(caja_, ruedas)
        vg = always_redraw(vagon)

        def bola_pos():
            tau = tt.get_value()
            return np.array([x0 + Vb * tau, -0.3 - 0.5 * g * min(tau, 1.6) ** 2, 0])
        bola = always_redraw(lambda: Dot(bola_pos(), color=ORO, radius=0.11))
        traza = TracedPath(bola_pos, stroke_color=ORO, stroke_width=3)
        vert = always_redraw(lambda: DashedLine([x0 + Vb * tt.get_value(), -0.3, 0],
                                                [x0 + Vb * tt.get_value(), -2.85, 0], color=VERDE, stroke_width=2))
        self.decir("Dentro de un vagón que avanza con velocidad constante, soltamos una pelota.",
                   Create(suelo), FadeIn(vg), FadeIn(bola), FadeIn(vert))
        self.add(traza)
        with self.voz("Desde el andén describe una parábola. Desde el vagón cae en línea recta y aterriza justo "
                      "debajo del punto de partida, exactamente igual que si el vagón estuviera parado. El "
                      "experimento no distingue las dos situaciones.") as d:
            self.play(tt.animate.set_value(1.6), run_time=min(3, d * 0.45), rate_func=linear)
            self.wait(0.4)
        traza.clear_updaters()
        vg.clear_updaters()
        bola.clear_updaters()
        vert.clear_updaters()
        prin = marco(X(r"\textbf{Principio de relatividad de Galileo}: todas las leyes de la mecánica tienen la misma "
                       r"forma en todos los sistemas inerciales. Galileo lo ilustró con el camarote de un barco que "
                       r"navega suavemente: las moscas vuelan igual, el agua gotea igual, y nada delata el movimiento.",
                       size=28, ancho=11.0), color=ORO)
        prin.move_to([0, 1.5, 0])
        self.decir("Galileo lo ilustró con el camarote de un barco que navega suavemente: las moscas vuelan igual, el "
                   "agua gotea igual, y nada delata el movimiento. En el capítulo ocho, Einstein extenderá este "
                   "principio de la mecánica a toda la física, y el precio será el tiempo absoluto.", FadeIn(prin), run_time=3)
        self.limpiar()

    # ================================================================== § 13-14
    def s13_14(self):
        self.seccion(13, "Fuerzas")
        self.titulo("Cuatro interacciones fundamentales")
        t = tabla([[r"Fuerte", r"$1$", r"$\sim10^{-15}$ m", r"une los núcleos"],
                   [r"Electromagnética", r"$\sim10^{-2}$", r"infinito ($1/r^2$)", r"estructura de la materia"],
                   [r"Débil", r"$\sim10^{-6}$", r"$\sim10^{-18}$ m", r"desintegración $\beta$"],
                   [r"Gravitatoria", r"$\sim10^{-38}$", r"infinito ($1/r^2$)", r"astronomía"]],
                  cabeceras=["Interacción", "Intensidad relativa", "Alcance", "Dominio"],
                  colores=[ORO, TEXTO, TEXTO, TENUE], size=27)
        ajustar(t, ancho=12.4, alto=3.4, centro=np.array([0, 1.1, 0]))
        self.decir("Todas las interacciones conocidas se reducen a cuatro tipos. Mira la columna de intensidades: la "
                   "gravitación es, con enorme diferencia, la más débil de todas, treinta y seis órdenes de magnitud "
                   "por debajo de la electromagnética. Domina el universo a gran escala sólo porque es siempre "
                   "atractiva y de alcance infinito, mientras que las cargas eléctricas se apantallan.",
                   FadeIn(t), run_time=4)
        meca = VGroup(
            X(r"En mecánica aparecen tres: \textbf{gravitatorias}, \textbf{elásticas} y de \textbf{rozamiento}.", size=29, ancho=11.0),
            X(r"Las dos últimas no son fundamentales: son el efecto macroscópico, promediado, de las fuerzas "
              r"\emph{electromagnéticas} entre moléculas. Por eso sus leyes son empíricas y aproximadas.",
              size=29, ancho=11.0, color=CIAN),
        ).arrange(DOWN, buff=0.3).move_to([0, -1.9, 0])
        self.decir("En mecánica aparecen tres clases: gravitatorias, elásticas y de rozamiento. Y conviene saber que "
                   "las dos últimas no son fundamentales: son el efecto macroscópico, promediado sobre billones de "
                   "moléculas, de las fuerzas electromagnéticas. Por eso sus leyes son empíricas y aproximadas, no "
                   "exactas.", FadeIn(meca), run_time=3)
        self.limpiar()

        self.seccion(14, "Fuerzas elásticas")
        self.titulo("De la ley de Hooke a los módulos del material")
        pared = Rectangle(width=0.28, height=2.0, color=TENUE, fill_opacity=0.6).move_to(LEFT * 5.6 + UP * 0.9)
        x = ValueTracker(0)
        x_eq = -1.6

        def masa():
            return bloque(1.1, 0.9, AZUL, "m").move_to([x_eq + x.get_value(), 0.4, 0])
        bl = always_redraw(masa)
        rs = always_redraw(lambda: resorte(pared.get_right() + DOWN * 0.45,
                                           [x_eq + x.get_value() - 0.55, 0.4, 0], vueltas=9))
        eq = DashedLine([x_eq, 1.7, 0], [x_eq, -0.6, 0], color=TENUE)
        fz = always_redraw(lambda: flecha([x_eq + x.get_value() + 0.6, 1.2, 0],
                                          [x_eq + x.get_value() + 0.6 - 1.2 * x.get_value(), 1.2, 0], color=ROJO)
                           if abs(x.get_value()) > 0.05 else VGroup())
        ley = M(r"F_x=-k\,x", size=52, color=ORO).move_to([3.6, 2.1, 0])
        self.decir("Un cuerpo deformado ejerce fuerzas que tienden a devolverle su forma. Para deformaciones pequeñas "
                   "de un resorte vale la ley de Hooke: la fuerza es proporcional al alargamiento y opuesta a él.",
                   FadeIn(pared), FadeIn(rs), FadeIn(bl), Create(eq))
        with self.voz("La constante ka es la rigidez. Y subraya la palabra pequeñas: la ley de Hooke es el primer "
                      "término de un desarrollo en serie, no una ley exacta.") as d:
            self.play(x.animate.set_value(1.5), Write(ley), run_time=1.4)
            self.add(fz)
            self.play(x.animate.set_value(-1.0), run_time=1.2)
            self.play(x.animate.set_value(1.1), run_time=1.0)
        for m in (bl, rs, fz):
            m.clear_updaters()
        self.limpiar()
        pasos = [(r"\sigma=\frac{F}{S}\ \ \text{(tensión normal)},\qquad \varepsilon=\frac{\Delta l}{l_0}\ \ "
                  r"\text{(alargamiento relativo)}",
                  "Para una barra, la ley de Hooke se escribe con magnitudes que no dependen del tamaño: la tensión "
                  "normal, fuerza por unidad de área, y el alargamiento relativo."),
                 (r"\sigma=E\,\varepsilon",
                  "La ley queda sigma igual a e por épsilon, donde e es el módulo de Young, una propiedad del material. "
                  "Para el acero vale unos doscientos gigapascales."),
                 (r"k=\frac{ES}{l_0}",
                  "Comparando con la ley del resorte, la rigidez de una barra es e ese sobre ele cero: proporcional a "
                  "la sección e inversamente proporcional a la longitud. Por eso un cable largo se estira más."),
                 (r"\tau=\frac{F_\tau}{S}=G\,\gamma",
                  "Si la fuerza es tangente a la superficie, el cuerpo se cizalla: la tensión tangencial es ge por el "
                  "ángulo de cizalladura, con ge el módulo de cizalladura."),
                 (r"\frac{\Delta d}{d}=-\mu\,\varepsilon,\qquad G=\frac{E}{2(1+\mu)}",
                  "Y al estirar una barra, ésta se adelgaza: la razón entre el estrechamiento y el alargamiento "
                  "relativos es el coeficiente de Poisson. Para un material isótropo, los tres módulos no son "
                  "independientes: ge vale e partido por dos por uno más mu.")]
        self.cadena(pasos, size=34, centro_y=0.0)
        self.limpiar()
        self.titulo("Hasta dónde vale la ley de Hooke")
        ax, g = grafica([0, 10, 2], [0, 10, 2], r"\varepsilon", r"\sigma", 6.4, 4.0, centro=LEFT * 2.9 + DOWN * 0.5)

        def curva_se(e):
            if e <= 2.5:
                return 2.4 * e
            if e <= 3.2:
                return 6 + 1.0 * (e - 2.5)
            if e <= 5:
                return 6.7 + 0.05 * (e - 3.2)
            return 6.8 + 2.3 * np.sin(min((e - 5) / 4.2, 1) * PI * 0.62)
        gr = ax.plot(curva_se, x_range=[0, 9.2, 0.02], color=ORO)
        hooke = ax.plot(lambda e: 2.4 * e, x_range=[0, 3.0], color=VERDE, stroke_width=2)
        pts = [(2.5, "A"), (3.2, "B"), (4.2, "C"), (9.2, "D")]
        marcas = VGroup(*[VGroup(Dot(ax.c2p(e, curva_se(e)), color=ROJO),
                                 T(n, size=22, color=ROJO).next_to(ax.c2p(e, curva_se(e)), UL, buff=0.06))
                          for e, n in pts])
        ley = VGroup(X(r"\textbf{A}: límite de proporcionalidad. Hasta aquí vale $\sigma=E\varepsilon$.", size=26, ancho=4.9),
                     X(r"\textbf{B}: límite elástico. Hasta aquí la deformación \emph{desaparece} al descargar.", size=26, ancho=4.9),
                     X(r"\textbf{C}: fluencia: el material se alarga casi sin aumentar la carga.", size=26, ancho=4.9),
                     X(r"\textbf{D}: rotura.", size=26, ancho=4.9),
                     X(r"Entre A y B hay elasticidad \emph{no lineal}; pasada B, deformación \textbf{plástica} "
                       r"permanente.", size=26, ancho=4.9, color=CIAN)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.1, -0.3, 0])
        self.decir("Éste es el diagrama de tensión y deformación de un metal dúctil, y conviene leerlo con cuidado. "
                   "La recta verde es la ley de Hooke: sólo vale hasta el punto a, el límite de proporcionalidad.",
                   Create(g), Create(gr), Create(hooke), FadeIn(marcas[0]), FadeIn(ley[0]), run_time=3)
        self.decir("Hasta el punto be, el límite elástico, la deformación todavía desaparece al descargar, aunque la "
                   "relación ya no sea lineal. Pasado ese punto, el material queda deformado para siempre.",
                   FadeIn(marcas[1]), FadeIn(ley[1]), FadeIn(ley[4]), run_time=2.5)
        self.decir("En ce el material fluye: se alarga casi sin que aumente la carga. Y en de se rompe. Los ingenieros "
                   "trabajan siempre muy por debajo del punto a, con un coeficiente de seguridad.",
                   FadeIn(marcas[2:]), FadeIn(ley[2:4]), run_time=2.5)
        self.limpiar()

    # ================================================================== § 15
    def s15(self):
        self.seccion(15, "Fuerzas de rozamiento")
        self.titulo("Rozamiento seco: tres leyes empíricas")
        mesa = Line(LEFT * 6.8, LEFT * 0.2, color=TENUE).shift(DOWN * 0.3)
        F = ValueTracker(0)
        k0N, kN = 3.0, 2.3
        pos = ValueTracker(-5.2)
        bl = always_redraw(lambda: bloque(1.3, 0.9, AZUL, "m").next_to(mesa, UP, buff=0).set_x(pos.get_value()))
        fap = always_redraw(lambda: flecha(bl.get_right(), bl.get_right() + RIGHT * 0.42 * F.get_value(), color=VERDE)
                            if F.get_value() > 0.05 else VGroup())

        def froz():
            f = F.get_value()
            fr = f if f < k0N else kN
            return (flecha(bl.get_left() + DOWN * 0.3, bl.get_left() + DOWN * 0.3 + LEFT * 0.42 * fr, color=ROJO)
                    if fr > 0.05 else VGroup())
        fro = always_redraw(froz)
        ax, g = grafica([0, 5, 1], [0, 4, 1], r"F_{\text{aplicada}}", r"F_{\text{roz}}", 5.0, 3.4,
                        centro=RIGHT * 3.6 + DOWN * 0.9)
        g1 = ax.plot(lambda f: f, x_range=[0, k0N], color=ROJO)
        g2 = ax.plot(lambda f: kN, x_range=[k0N, 5], color=ROJO)
        salto = DashedLine(ax.c2p(k0N, k0N), ax.c2p(k0N, kN), color=ROJO)
        punto = always_redraw(lambda: Dot(ax.c2p(F.get_value(), F.get_value() if F.get_value() < k0N else kN), color=ORO))
        e1 = X(r"Reposo: $F_{\text{roz}}=F$ \ (se ajusta sola), hasta $F_{\max}=k_0F_n$", size=26, ancho=6.0).move_to([-3.4, 2.1, 0])
        e2 = X(r"Deslizamiento: $F_{\text{roz}}=k\,F_n$, con $k<k_0$ y casi independiente de $v$", size=26, ancho=6.0).move_to([-3.4, 1.4, 0])
        self.decir("Empujemos un bloque con fuerza creciente. Mientras no se mueve, el rozamiento estático iguala "
                   "exactamente a la fuerza aplicada: se ajusta solo, como una ligadura.",
                   Create(mesa), FadeIn(bl), FadeIn(fap), FadeIn(fro), Create(g), FadeIn(punto), FadeIn(e1), run_time=2.5)
        with self.voz("Pero tiene un máximo, ka cero por la fuerza normal. Al superarlo, el bloque desliza y el "
                      "rozamiento cae bruscamente a un valor algo menor, ka por la normal, prácticamente independiente "
                      "de la velocidad. Ese salto es la razón de que cueste más arrancar que mantener el movimiento.") as d:
            self.play(F.animate.set_value(k0N - 0.01), Create(g1), run_time=2.5, rate_func=linear)
            self.play(F.animate.set_value(4.2), pos.animate.set_value(-2.2), Create(salto), Create(g2), FadeIn(e2),
                      run_time=2.5, rate_func=linear)
        for m in (bl, fap, fro, punto):
            m.clear_updaters()
        self.limpiar()
        self.titulo("Por qué no depende del área de contacto")
        izq = VGroup(
            X(r"Ley de Amontons: $F_{\text{roz}}$ es \textbf{independiente del área aparente} de contacto.", size=27, ancho=4.5),
            X(r"Parece absurdo: más superficie, ¿no debería rozar más?", size=27, ancho=4.5, color=TENUE))
        izq.arrange(DOWN, buff=0.25)
        der = VGroup(
            X(r"Las superficies reales son rugosas: el contacto \emph{real} ocurre sólo en pequeñas asperezas.", size=27, ancho=4.5),
            X(r"Esas asperezas se aplastan plásticamente hasta que $S_{\text{real}}\propto F_n$. Y como "
              r"$F_{\text{roz}}\propto S_{\text{real}}$, resulta $F_{\text{roz}}\propto F_n$, sin rastro del área "
              r"aparente.", size=27, ancho=4.5, color=VERDE))
        der.arrange(DOWN, buff=0.25)
        self.dos_columnas(izq, der, ("El hecho", "La explicación (Bowden y Tabor)"), (ROJO, VERDE),
                          narr="Y ahora el hecho que más choca: dentro de amplios límites, la fuerza de rozamiento no "
                               "depende del área aparente de contacto. Un ladrillo roza igual apoyado de canto que de "
                               "plano. La explicación, que es del siglo veinte, es que las superficies reales son "
                               "rugosas y sólo se tocan en pequeñas asperezas. Esas asperezas se aplastan hasta que el "
                               "área real de contacto resulta proporcional a la fuerza normal. Como el rozamiento es "
                               "proporcional al área real, acaba siendo proporcional a la normal, y el área aparente "
                               "desaparece de la fórmula.")
        self.limpiar()
        self.titulo("Rozamiento viscoso: en un fluido no hay estático")
        ax, g = grafica([0, 5, 1], [0, 5, 1], "v", r"F_{\text{roz}}", 5.4, 3.8, centro=LEFT * 3.1 + DOWN * 0.7)
        gr = ax.plot(lambda v: 0.5 * v if v < 2 else 1 + 0.5 * (v - 2) + 0.35 * (v - 2) ** 2, x_range=[0, 4.8], color=ROJO)
        eqs = VGroup(X(r"No hay rozamiento estático: $F_{\text{roz}}\to0$ cuando $v\to0$. Por eso un barco puede "
                       r"moverse empujándolo con la mano.", size=27, ancho=5.0),
                     M(r"v\ \text{pequeña:}\quad \vb F=-k_1\vb v", size=36),
                     M(r"v\ \text{grande:}\quad \vb F=-k_2v^2\,\frac{\vb v}{v}", size=36),
                     X(r"La frontera la marca el número de Reynolds (cap. IX). Los coeficientes dependen de la forma, "
                       r"el tamaño y la viscosidad.", size=26, ancho=5.0, color=TENUE))
        eqs.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.8, -0.3, 0])
        self.decir("En un líquido o un gas la situación cambia por completo: no hay rozamiento estático. La fuerza "
                   "tiende a cero con la velocidad, y por eso un barco de miles de toneladas puede moverse empujándolo "
                   "con la mano.", Create(g), Create(gr), FadeIn(eqs[0]), run_time=2.5)
        self.decir("A velocidades pequeñas la fuerza es proporcional a la velocidad; a velocidades grandes, "
                   "aproximadamente a su cuadrado. Dónde está la frontera lo decide el número de Reynolds, que veremos "
                   "en el capítulo nueve.", FadeIn(eqs[1:]), run_time=2.5)
        self.limpiar()
        self.problema(
            r"Un cuerpo de masa $m$ cae en un medio con rozamiento lineal $F=-k_1v$, partiendo del reposo. "
            r"¿Cómo varía su velocidad con el tiempo?",
            [(r"m\frac{\dd v}{\dd t}=mg-k_1v", "La segunda ley, proyectada sobre la vertical, da una ecuación "
              "diferencial de primer orden en la velocidad."),
             (r"\frac{\dd v}{g-(k_1/m)v}=\dd t", "Separamos variables."),
             (r"-\frac{m}{k_1}\ln\!\left(g-\frac{k_1}{m}v\right)=t+C", "Integramos ambos miembros."),
             (r"v(t)=v_{\text{lím}}\left(1-\ee^{-k_1t/m}\right),\qquad v_{\text{lím}}=\frac{mg}{k_1}",
              "Imponiendo que la velocidad inicial es nula, obtenemos una exponencial que crece hacia un valor límite."),
             (r"\tau=\frac{m}{k_1}:\ \text{tras }3\tau\text{ se alcanza el }95~\%\text{ de }v_{\text{lím}}",
              "El tiempo característico es eme sobre ka uno; al cabo de tres de esos tiempos ya se ha alcanzado el "
              "noventa y cinco por ciento de la velocidad límite.")],
            (r"v_{\text{lím}}=\frac{mg}{k_1}",
             "La velocidad límite es aquella en la que el rozamiento equilibra al peso y la aceleración se anula. "
             "Fíjate en que se podía haber obtenido en una línea, sin resolver la ecuación, imponiendo simplemente "
             "aceleración cero. Así caen las gotas de lluvia y los paracaidistas."),
            narr_enunciado="Resolvamos el caso completo. Un cuerpo de masa eme cae en un medio con rozamiento lineal, "
                           "partiendo del reposo. ¿Cómo varía su velocidad con el tiempo?")
        self.limpiar()

    # ================================================================== § 16
    def s16(self):
        self.seccion(16, "Fuerza de gravedad y peso")
        self.titulo("Dos fuerzas que el lenguaje común confunde")
        izq = VGroup(M(r"\vb P=m\vb g", size=44, color=ROJO),
                     X(r"\textbf{Fuerza de gravedad}. La ejerce la Tierra \emph{sobre el cuerpo}. Existe siempre, "
                       r"incluso en caída libre.", size=27, ancho=4.4))
        izq.arrange(DOWN, buff=0.3)
        der = VGroup(M(r"\vb G=m(\vb g-\vb w)", size=44, color=VERDE),
                     X(r"\textbf{Peso}. Lo ejerce el cuerpo \emph{sobre su apoyo o suspensión}. Es lo que mide una "
                       r"báscula. Puede anularse.", size=27, ancho=4.4))
        der.arrange(DOWN, buff=0.3)
        self.dos_columnas(izq, der, ("Fuerza de gravedad", "Peso"), (ROJO, VERDE),
                          narr="Saveliev distingue con cuidado dos fuerzas que el lenguaje común mezcla. La fuerza de "
                               "gravedad la ejerce la Tierra sobre el cuerpo y existe siempre. El peso lo ejerce el "
                               "cuerpo sobre su apoyo, y es lo que mide una báscula. Actúan sobre cuerpos distintos, "
                               "así que no son la misma fuerza aunque a menudo coincidan en módulo.")
        self.limpiar()
        self.titulo("El ascensor: deducción y casos")
        w = ValueTracker(0)
        C = LEFT * 3.4 + DOWN * 0.3
        cab = Rectangle(width=2.6, height=3.4, color=TEXTO).move_to(C)
        cable = Line(cab.get_top(), cab.get_top() + UP * 1.0, color=TENUE)
        balanza = Rectangle(width=1.3, height=0.2, color=TENUE, fill_opacity=0.6).move_to(C + DOWN * 1.5)
        cuerpo = bloque(0.8, 0.8, AZUL, "m").next_to(balanza, UP, buff=0)
        P = flecha(cuerpo.get_center(), cuerpo.get_center() + DOWN * 0.85, color=ROJO)
        N = flecha(cuerpo.get_center(), cuerpo.get_center() + UP * 0.95, color=VERDE)
        lP = M(r"m\vb g", size=28, color=ROJO).next_to(cuerpo, LEFT, buff=0.15)
        lN = M(r"\vb N", size=28, color=VERDE).next_to(N.get_end(), RIGHT, buff=0.08)
        num = DecimalNumber(1.0, num_decimal_places=2, font_size=34, color=ORO)
        lect = VGroup(X(r"$G/mg=$", size=30, color=ORO), num).arrange(RIGHT, buff=0.15).next_to(cab, DOWN, buff=0.35)
        num.add_updater(lambda m: m.set_value(max(0.0, (9.8 + w.get_value()) / 9.8)))
        wf = always_redraw(lambda: flecha(cab.get_right() + RIGHT * 0.5,
                                          cab.get_right() + RIGHT * 0.5 + UP * 0.13 * w.get_value(), color=CIAN)
                           if abs(w.get_value()) > 0.1 else VGroup())
        lw = always_redraw(lambda: M(r"\vb w", size=30, color=CIAN).next_to(wf, RIGHT, buff=0.1)
                           if abs(w.get_value()) > 0.1 else VGroup())
        pasos = VGroup(M(r"m\vb w=\vb N+m\vb g", size=36),
                       M(r"\vb N=m(\vb w-\vb g)", size=36),
                       M(r"\vb G=-\vb N=m(\vb g-\vb w)", size=40, color=ORO))
        pasos.arrange(DOWN, buff=0.3).move_to([3.6, 1.3, 0])
        self.decir("Pongamos el cuerpo sobre una báscula dentro de un ascensor. La segunda ley para el cuerpo dice que "
                   "eme doble ve es igual a la normal más la gravedad. Despejando la normal, y por la tercera ley el "
                   "peso es su opuesta: ge igual a eme por ge menos doble ve.",
                   Create(cab), Create(cable), FadeIn(balanza), FadeIn(cuerpo), GrowArrow(P), GrowArrow(N),
                   FadeIn(lP), FadeIn(lN), FadeIn(lect), FadeIn(pasos), run_time=3.5)
        self.add(wf, lw)
        self.decir("Si el ascensor acelera hacia arriba, la normal debe ser mayor que eme ge para acelerar el cuerpo, "
                   "y la báscula marca más: es la sensación de pesadez al arrancar hacia arriba.",
                   w.animate.set_value(4.9), run_time=2.5)
        self.decir("Si acelera hacia abajo, marca menos.", w.animate.set_value(-4.9), run_time=2.5)
        ing = marco(X(r"\textbf{Caída libre}: $\vb w=\vb g$ $\Rightarrow$ $\vb G=0$. \emph{Ingravidez}. Pero la fuerza "
                      r"de gravedad $\vb P=m\vb g$ \textbf{sigue actuando}: es justamente la que produce la caída.",
                      size=28, ancho=5.0), color=CIAN)
        ing.move_to([3.6, -2.0, 0])
        self.decir("Y si el cable se rompe, el ascensor cae libremente: doble ve es igual a ge y el peso se anula. Es "
                   "el estado de ingravidez. Pero atención: la fuerza de gravedad sigue actuando con todo su valor. "
                   "Es justamente la que produce la caída. Los astronautas de la estación espacial no están fuera del "
                   "campo gravitatorio terrestre: están cayendo permanentemente alrededor de la Tierra.",
                   w.animate.set_value(-9.8), FadeIn(ing), run_time=4)
        for m in (num, wf, lw):
            m.clear_updaters()
        self.limpiar()

    # ================================================================== § 17
    def s17(self):
        self.seccion(17, "Aplicación práctica de las leyes de Newton")
        self.titulo("Un método que no falla")
        pts = [(r"\textbf{1. Aislar} cada cuerpo y dibujar \emph{sólo las fuerzas reales}: cada una debe tener un "
                r"cuerpo identificable que la ejerce. (La «fuerza centrípeta» no es una fuerza aparte: es la "
                r"resultante.)",
                "El método tiene cuatro pasos. Primero, aislar cada cuerpo y dibujar sólo las fuerzas reales: cada una "
                "debe tener un cuerpo identificable que la ejerza. Cuidado con la llamada fuerza centrípeta: no es una "
                "fuerza adicional, es el nombre de la resultante cuando apunta al centro."),
               (r"\textbf{2. Elegir} un sistema inercial y unos ejes cómodos, normalmente uno en la dirección de la "
                r"aceleración.",
                "Segundo, elegir un sistema inercial y unos ejes cómodos: casi siempre, uno de ellos en la dirección "
                "de la aceleración."),
               (r"\textbf{3. Escribir} $m\vb w=\sum\vb F$ para cada cuerpo y \textbf{proyectar} sobre los ejes.",
                "Tercero, escribir la segunda ley para cada cuerpo y proyectarla sobre los ejes."),
               (r"\textbf{4. Añadir} las ligaduras (hilos inextensibles, rodadura, contacto) y resolver el sistema.",
                "Y cuarto, añadir las ligaduras —hilos inextensibles, rodadura, condiciones de contacto— y resolver el "
                "sistema de ecuaciones. Las ligaduras son las que relacionan las aceleraciones de cuerpos distintos.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.38)
        self.limpiar()
        self.problema(
            r"Un bloque desliza por un plano inclinado un ángulo $\alpha$, con coeficiente de rozamiento $k$. "
            r"Halla su aceleración y la condición para que empiece a deslizar.",
            [(r"x:\quad mw=mg\sin\alpha-F_{\text{roz}}",
              "Tomamos el eje equis a lo largo del plano, hacia abajo, y el eje i griega perpendicular. Proyectando "
              "sobre equis: eme doble ve igual a eme ge seno de alfa menos el rozamiento."),
             (r"y:\quad 0=N-mg\cos\alpha\ \Rightarrow\ N=mg\cos\alpha",
              "Sobre i griega no hay aceleración, porque el bloque no despega ni se hunde. De ahí sale la normal."),
             (r"F_{\text{roz}}=kN=kmg\cos\alpha",
              "Y el rozamiento cinético es ka por la normal."),
             (r"w=g\left(\sin\alpha-k\cos\alpha\right)",
              "Sustituyendo y simplificando la masa, que desaparece, queda la aceleración.")],
            (r"\text{Desliza si }\ \tan\alpha>k_0",
             "Y la condición de deslizamiento sale de exigir que la componente del peso supere al rozamiento estático "
             "máximo: la tangente de alfa debe superar al coeficiente estático. Fíjate en que la masa no aparece: dos "
             "bloques de masas muy distintas deslizan igual. Y el ángulo en que empieza el deslizamiento permite medir "
             "el coeficiente de rozamiento con una regla y un transportador."),
            narr_enunciado="Primer problema, el más clásico de todos. Un bloque desliza por un plano inclinado un "
                           "ángulo alfa, con coeficiente de rozamiento ka. Halla su aceleración y la condición para "
                           "que empiece a deslizar.")
        self.limpiar()
        self.problema(
            r"Máquina de Atwood: dos masas $m_1>m_2$ unidas por un hilo inextensible y sin masa que pasa por una polea "
            r"ligera. Halla la aceleración y la tensión.",
            [(r"m_1w=m_1g-T", "Para la masa uno, que baja, tomamos positivo hacia abajo."),
             (r"m_2w=T-m_2g", "Para la masa dos, que sube, positivo hacia arriba. La ligadura del hilo inextensible "
              "impone que las dos aceleraciones tengan el mismo módulo, y la polea sin masa que la tensión sea la "
              "misma a ambos lados."),
             (r"w=\frac{m_1-m_2}{m_1+m_2}\,g", "Sumando las dos ecuaciones se elimina la tensión."),
             (r"T=\frac{2m_1m_2}{m_1+m_2}\,g", "Y sustituyendo se obtiene la tensión, que es la media armónica de las "
              "masas por ge.")],
            (r"m_1\!\approx\! m_2\ \Rightarrow\ w\ll g",
             "Lo interesante es el caso de masas casi iguales: la aceleración se hace tan pequeña como queramos. Ése "
             "era el truco de Atwood en mil setecientos ochenta y cuatro para medir ge con relojes de la época, "
             "ralentizando la caída sin cambiar la física. Y comprueba los límites: si eme dos es cero, sale doble ve "
             "igual a ge, como debe ser."),
            narr_enunciado="Segundo problema: la máquina de Atwood. Dos masas unidas por un hilo inextensible y sin "
                           "masa que pasa por una polea ligera. Halla la aceleración y la tensión.")
        self.limpiar()
        self.titulo("Tercer problema: el rizo")
        C = LEFT * 3.4 + DOWN * 0.3
        R = 1.7
        rizo = Circle(radius=R, color=TENUE, stroke_width=3).move_to(C)
        th = ValueTracker(-PI / 2)
        bola = always_redraw(lambda: Dot(C + R * np.array([np.cos(th.get_value()), np.sin(th.get_value()), 0]),
                                         radius=0.15, color=ORO))

        def fuerzas():
            a = th.get_value()
            u = np.array([np.cos(a), np.sin(a), 0])
            P = C + R * u
            return VGroup(flecha(P, P + DOWN * 0.95, color=ROJO, grosor=4),
                          flecha(P, P - 0.85 * u, color=VERDE, grosor=4))
        fz = always_redraw(fuerzas)
        arriba = VGroup(M(r"\text{Arriba: }\ \vb N\ \text{y}\ m\vb g\ \text{apuntan los dos al centro}", size=30),
                        M(r"N+mg=\frac{mv_{\text{arr}}^2}{R}", size=38),
                        M(r"N\ge0\ \Rightarrow\ v_{\text{arr}}\ge\sqrt{gR}", size=38, color=ORO))
        arriba.arrange(DOWN, buff=0.28).move_to([3.7, 1.5, 0])
        self.decir("Tercer problema, y el más instructivo. Una bolita recorre por dentro un rizo vertical de radio "
                   "erre. ¿Con qué velocidad mínima hay que lanzarla para que no se despegue en lo alto?",
                   Create(rizo), FadeIn(bola), FadeIn(fz))
        self.play(th.animate.set_value(PI / 2), run_time=2.5)
        self.decir("En el punto más alto, la normal y el peso apuntan los dos hacia el centro, y su suma es la masa "
                   "por la aceleración normal. La condición de no despegarse es que la normal no sea negativa, porque "
                   "la pista sólo puede empujar, no tirar. De ahí sale que la velocidad arriba debe ser al menos la "
                   "raíz de ge erre.", FadeIn(arriba), run_time=3.5)
        abajo = VGroup(M(r"\tfrac12mv_{\text{ab}}^2=\tfrac12mv_{\text{arr}}^2+mg(2R)", size=34),
                       M(r"v_{\text{ab}}\ge\sqrt{5gR}", size=42, color=VERDE))
        abajo.arrange(DOWN, buff=0.3).move_to([3.7, -1.6, 0])
        self.decir("Y con la conservación de la energía, que demostraremos en el capítulo tres, se traslada la "
                   "condición al punto de partida: la velocidad abajo debe ser al menos la raíz de cinco ge erre.",
                   th.animate.set_value(-PI / 2 + 2 * PI), FadeIn(abajo), run_time=3)
        bola.clear_updaters()
        fz.clear_updaters()
        err = error_frecuente(r"El error típico es poner $N=0$ \emph{y} $v=0$ en lo alto. Si $v=0$ la bola ya se habría "
                              r"despegado antes: la condición es sobre la \textbf{aceleración normal}, no sobre la "
                              r"velocidad.", ancho=10.0)
        err.move_to([0, -2.9, 0])
        self.decir("El error típico aquí es imponer que la velocidad en lo alto sea cero. Si lo fuera, la bola se "
                   "habría despegado mucho antes: la condición es sobre la aceleración normal necesaria, no sobre la "
                   "velocidad.", FadeIn(err))
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo II", [
            ("Dominio", [r"Clásica si $v\ll c$ y $\lambda=h/p\ll\ell$",
                         r"Principio de correspondencia"]),
            ("Leyes", [r"1.ª: \emph{existen} sistemas inerciales",
                       r"2.ª: $\dd\vb p/\dd t=\vb F$; \ $m\vb w=\sum\vb F_i$",
                       r"3.ª: $\vb F_{12}=-\vb F_{21}$ (sobre cuerpos distintos)"]),
            ("Masa y $\\vb p$", [r"$m_1/m_2=|\Delta\vb v_2|/|\Delta\vb v_1|$",
                                 r"$\vb p=m\vb v$; \ impulso $=\int\vb F\,\dd t$",
                                 r"Masa variable: usar el sistema cerrado"]),
            ("Galileo", [r"$\vb r=\vb r'+\vb Vt$, \ $t=t'$",
                         r"$\vb v=\vb v'+\vb V$, \ $\vb w=\vb w'$",
                         r"La velocidad es relativa; la aceleración, absoluta"]),
            ("Fuerzas", [r"$\sigma=E\varepsilon$, \ $\tau=G\gamma$, \ $G=E/2(1+\mu)$",
                         r"Seco: $k_0F_n$ (estático) y $kF_n$ (cinético)",
                         r"Viscoso: $-k_1\vb v$ o $-k_2v^2\vb e_v$"]),
            ("Gravedad", [r"$\vb P=m\vb g$ sobre el cuerpo",
                          r"$\vb G=m(\vb g-\vb w)$ sobre el apoyo",
                          r"Caída libre: $\vb G=0$ pero $\vb P\ne0$"]),
        ], ["Recojamos el capítulo.",
            "Primero el dominio: la mecánica clásica vale para cuerpos macroscópicos y lentos, y queda contenida en "
            "las teorías más generales. Luego las tres leyes, con el matiz de que la primera afirma la existencia de "
            "los sistemas inerciales.",
            "La masa se define por los cambios de velocidad en una interacción, y la cantidad de movimiento es el "
            "objeto que la segunda ley hace variar. Con masa variable hay que volver al sistema cerrado.",
            "Las transformaciones de Galileo dejan invariante la aceleración, y por eso las leyes son las mismas en "
            "todos los sistemas inerciales.",
            "Y las fuerzas concretas, con sus leyes empíricas: elásticas, de rozamiento y de gravedad, distinguiendo "
            "siempre el peso de la fuerza de gravedad."])
        self.cierre("Tenemos las ecuaciones del movimiento, pero resolverlas es difícil. En el capítulo tres "
                    "descubriremos que, sin resolverlas, se pueden extraer tres cantidades que no cambian nunca. Esas "
                    "tres cantidades, y no las fuerzas, son lo que la física moderna considera fundamental.")
