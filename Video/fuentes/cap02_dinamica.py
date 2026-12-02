"""Capítulo II. Dinámica de un punto material (§ 6 – § 17)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


class Cap02Dinamica(Leccion):
    CAP = "II"
    TITULO_CAP = "Dinámica de un punto material"

    def construct(self):
        self.portada(
            "II", "Dinámica de un punto material",
            ["§ 6. Mecánica clásica. Límites de su aplicación",
             "§ 7. Primera ley de Newton. Sistemas inerciales",
             "§ 8. Masa y cantidad de movimiento",
             "§ 9. Segunda ley de Newton",
             "§ 10. Unidades y dimensiones",
             "§ 11. Tercera ley de Newton",
             "§ 12. Principio de relatividad de Galileo",
             "§ 13. Fuerzas",
             "§ 14. Fuerzas elásticas",
             "§ 15. Fuerzas de rozamiento",
             "§ 16. Fuerza de gravedad y peso",
             "§ 17. Aplicación práctica de las leyes de Newton"],
            ["Capítulo dos: dinámica de un punto material. Ahora preguntamos por las causas del movimiento: "
             "las interacciones entre los cuerpos.",
             "Son doce parágrafos: los límites de la mecánica clásica, las tres leyes de Newton, la masa y la "
             "cantidad de movimiento, las unidades, el principio de relatividad de Galileo, y las fuerzas "
             "concretas: elásticas, de rozamiento y de gravedad.",
             "Terminaremos con un método práctico para resolver problemas."])
        self.s6()
        self.s7()
        self.s8()
        self.s9()
        self.s10()
        self.s11()
        self.s12()
        self.s13()
        self.s14()
        self.s15()
        self.s16()
        self.s17()
        self.final()

    # ------------------------------------------------------------------ § 6
    def s6(self):
        self.seccion(6, "Mecánica clásica. Límites de su aplicación")
        ax_o = LEFT * 5.2 + DOWN * 2.75
        ejx = flecha(ax_o, ax_o + RIGHT * 10.6, color=TENUE, grosor=3)
        ejy = flecha(ax_o, ax_o + UP * 5.6, color=TENUE, grosor=3)
        lx = VGroup(X(r"$v\ll c$", size=28, color=TENUE).move_to(ax_o + RIGHT * 2.8 + DOWN * 0.3),
                    X(r"$v\sim c$", size=28, color=TENUE).move_to(ax_o + RIGHT * 8.0 + DOWN * 0.3))
        ly = X(r"tamaño", size=28, color=TENUE).rotate(PI / 2).next_to(ejy, LEFT, buff=0.15)
        w, h = 5.0, 2.6
        c1 = ax_o + np.array([0.3 + w / 2, 0.3 + h + 0.1 + h / 2, 0])
        c2 = c1 + RIGHT * (w + 0.2)
        c3 = c1 + DOWN * (h + 0.1)
        c4 = c3 + RIGHT * (w + 0.2)

        def zona(c, titulo, sub, col):
            r = RoundedRectangle(width=w, height=h, corner_radius=0.12, color=col, fill_color=col,
                                 fill_opacity=0.15).move_to(c)
            t = VGroup(T(titulo, size=28, color=col, bold=True), X(sub, size=26)).arrange(DOWN, buff=0.15).move_to(c)
            return VGroup(r, t)
        z1 = zona(c1, "Mecánica clásica", r"Newton: cuerpos macroscópicos, $v\ll c$", ORO)
        z2 = zona(c2, "Mecánica relativista", r"Einstein (1905): $v\sim c$", AZUL)
        z3 = zona(c3, "Mecánica cuántica", r"micropartículas", VERDE)
        z4 = zona(c4, "Cuántica relativista", r"micropartículas con $v\sim c$", LILA)
        ly2 = VGroup(T("macro", size=20, color=TENUE).next_to(z1, LEFT, buff=0.15),
                     T("micro", size=20, color=TENUE).next_to(z3, LEFT, buff=0.15))
        self.decir("La mecánica creada por Newton, la mecánica clásica, describe con enorme precisión el "
                   "movimiento de cuerpos macroscópicos que se mueven mucho más despacio que la luz.",
                   Create(ejx), Create(ejy), FadeIn(lx), FadeIn(z1), run_time=2)
        self.decir("A comienzos del siglo veinte se vio que falla en dos direcciones. Para velocidades "
                   "comparables con la de la luz hace falta la teoría de la relatividad de Einstein, que "
                   "estudiaremos en el capítulo ocho.", FadeIn(z2, shift=LEFT * 0.3))
        self.decir("Y para las micropartículas, como los electrones en el átomo, hace falta la mecánica "
                   "cuántica. Si además son muy rápidas, la mecánica cuántica relativista.",
                   FadeIn(z3, shift=UP * 0.3), FadeIn(z4, shift=UP * 0.3), FadeIn(ly2))
        nota = X(r"La mecánica clásica no queda «refutada»: es el caso límite de ambas teorías cuando "
                 r"$v/c\to0$ y cuando la longitud de onda de De Broglie $\lambda=h/p$ es despreciable frente "
                 r"a las dimensiones del sistema.", size=28, ancho=12.5, color=TEXTO)
        fondo = BackgroundRectangle(nota, color=FONDO, fill_opacity=0.92, buff=0.2)
        g = VGroup(fondo, nota).move_to(DOWN * 0.3)
        self.decir("Lo importante es que la mecánica clásica no queda refutada: es el caso límite de las dos "
                   "teorías más generales. La relatividad se reduce a ella cuando ve sobre ce tiende a cero, y "
                   "la cuántica cuando la longitud de onda de De Broglie es despreciable frente al tamaño del "
                   "sistema.", FadeIn(g))
        self.limpiar()

    # ------------------------------------------------------------------ § 7
    def s7(self):
        self.seccion(7, "Primera ley de Newton. Sistemas inerciales")
        ley = X(r"\textbf{Primera ley}: todo cuerpo mantiene su estado de reposo o de movimiento rectilíneo "
                r"uniforme mientras la acción de otros cuerpos no lo obligue a cambiarlo.", size=32, ancho=12.5)
        ley.to_edge(UP, buff=0.9)
        self.decir("La primera ley de Newton afirma que todo cuerpo conserva su estado de reposo o de "
                   "movimiento rectilíneo uniforme mientras otros cuerpos no lo obliguen a cambiarlo.", FadeIn(ley))
        hielo = Line(LEFT * 6.5, RIGHT * 6.5, color=CIAN).shift(DOWN * 1.6)
        disco = Ellipse(width=0.8, height=0.3, color=ORO, fill_opacity=0.8).next_to(hielo, UP, buff=0).shift(LEFT * 5.8)
        marcas = VGroup()
        self.add(hielo)
        with self.voz("Imaginemos un disco sobre hielo casi sin rozamiento: si lo fotografiamos a intervalos "
                      "iguales, recorre distancias iguales en tiempos iguales. Sin interacción, la aceleración "
                      "es cero.") as d:
            self.play(Create(hielo), FadeIn(disco), run_time=0.8)
            for i in range(8):
                marcas.add(disco.copy().set_opacity(0.25))
                self.add(marcas[-1])
                self.play(disco.animate.shift(RIGHT * 1.5), run_time=min(0.55, (d - 1) / 8), rate_func=linear)
        w0 = M(r"\vb F=0\ \Rightarrow\ \vb w=0", size=44, color=ORO).next_to(hielo, DOWN, buff=0.6)
        self.play(Write(w0))
        self.limpiar()

        self.lista([
            (r"La primera ley no se cumple en todos los sistemas de referencia: en un autobús que frena, "
             r"los objetos «se aceleran» sin que nada actúe sobre ellos.",
             "Pero cuidado: la primera ley no es válida en cualquier sistema de referencia. En un autobús que "
             "frena, una pelota en el piso empieza a rodar hacia adelante sin que nada la empuje."),
            (r"\textbf{Sistema inercial}: aquel en el que se cumple la primera ley. Su existencia es el "
             r"verdadero contenido físico de la ley.",
             "Los sistemas en que se cumple la primera ley se llaman inerciales. Por eso el contenido de la "
             "primera ley es, en realidad, afirmar que los sistemas inerciales existen."),
            (r"El sistema \textbf{heliocéntrico} (origen en el Sol, ejes hacia estrellas fijas) es inercial "
             r"con gran precisión.",
             "Con gran precisión es inercial el sistema heliocéntrico, o de Copérnico, con origen en el Sol y "
             "ejes dirigidos a estrellas lejanas."),
            (r"Todo sistema que se mueve con MRU respecto de uno inercial también es inercial: hay infinitos.",
             "Y cualquier sistema que se mueva en línea recta y con velocidad constante respecto de un sistema "
             "inercial es también inercial. Hay, por tanto, infinitos sistemas inerciales."),
        ], titulo="Sistemas inerciales de referencia", inicio="Sistemas inerciales de referencia.", size=30)
        self.complemento()
        cifras = X(r"Sistema ligado a la Tierra: aceleración de un punto del ecuador por la rotación "
                   r"$\omega^2R\approx0{,}034$ m/s$^2$; por el movimiento orbital $\approx0{,}006$ m/s$^2$ "
                   r"(frente a $g\approx9{,}8$ m/s$^2$). Por eso suele tratarse como inercial.",
                   size=28, ancho=12.5, color=CIAN).to_edge(DOWN, buff=0.6)
        self.decir("¿Y la Tierra? Un punto del ecuador tiene, por la rotación diaria, una aceleración de unos "
                   "tres centésimos de metro por segundo cuadrado, y por la órbita, unas seis milésimas. Frente a "
                   "ge, son pequeñas: por eso el sistema terrestre suele tratarse como inercial, aunque en el "
                   "capítulo cuatro veremos sus efectos.", FadeIn(cifras))
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 8
    def s8(self):
        self.seccion(8, "Masa y cantidad de movimiento de un cuerpo")
        tit = T("Inercia y masa", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        self.decir("La propiedad de los cuerpos de resistirse a cambiar su velocidad se llama inercia. Su "
                   "medida es la masa. Saveliev la define con un experimento.", FadeIn(tit))
        suelo = Line(LEFT * 6.5, RIGHT * 6.5, color=TENUE).shift(DOWN * 1.2)
        b1 = bloque(1.0, 0.8, AZUL, "m_1").next_to(suelo, UP, buff=0.05).shift(LEFT * 0.9)
        b2 = bloque(1.8, 1.0, ROJO, "m_2").next_to(suelo, UP, buff=0.05).shift(RIGHT * 1.2)
        hilo = Line(b1[0].get_right() + DOWN * 0.3, b2[0].get_left() + DOWN * 0.3, color=TEXTO, stroke_width=1.5)
        res = always_redraw(lambda: resorte(b1[0].get_right() + UP * 0.1, b2[0].get_left() + UP * 0.1, vueltas=6, amp=0.12))
        self.decir("Dos cuerpos en reposo, sobre una superficie sin rozamiento, se mantienen juntos con un "
                   "resorte comprimido y un hilo. Forman un sistema cerrado: sólo interactúan entre sí.",
                   Create(suelo), FadeIn(b1), FadeIn(b2), FadeIn(res), Create(hilo))
        m1, m2 = 1.0, 2.0
        v1, v2 = -2.4, 1.2
        v1f = flecha(b1.get_center() + UP * 0.9, b1.get_center() + UP * 0.9 + RIGHT * v1 * 0.8, color=AZUL)
        v2f = flecha(b2.get_center() + UP * 0.9, b2.get_center() + UP * 0.9 + RIGHT * v2 * 0.8, color=ROJO)
        with self.voz("Quemamos el hilo. Los cuerpos salen despedidos en sentidos opuestos, y el más masivo "
                      "adquiere menos velocidad.") as d:
            self.play(FadeOut(hilo), run_time=0.3)
            res.clear_updaters()
            self.play(b1.animate.shift(RIGHT * v1 * 1.2), b2.animate.shift(RIGHT * v2 * 1.2), FadeOut(res),
                      run_time=1.6, rate_func=rush_from)
            v1f.next_to(b1, UP, buff=0.25)
            v2f.next_to(b2, UP, buff=0.25)
            self.play(GrowArrow(v1f), GrowArrow(v2f))
        res.clear_updaters()
        eqs = VGroup(
            M(r"\frac{m_1}{m_2}=\frac{|\Delta\vb v_2|}{|\Delta\vb v_1|}", size=46),
            M(r"m_1\Delta\vb v_1=-m_2\Delta\vb v_2", size=46),
        ).arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.6)
        self.decir("Con cualquier tipo de interacción, el cociente de los cambios de velocidad es siempre el "
                   "mismo para el mismo par de cuerpos: los cambios son opuestos y su razón inversa define el "
                   "cociente de las masas.", Write(eqs[0]))
        self.decir("Escrito de otro modo: eme uno delta ve uno es igual a menos eme dos delta ve dos.", Write(eqs[1]))
        self.limpiar()
        pasos = [
            (r"\vb p=m\vb v", "Esto sugiere definir la cantidad de movimiento, o momento lineal, pe igual a eme ve."),
            (r"\Delta\vb p_1+\Delta\vb p_2=0", "Entonces el experimento dice que los cambios de cantidad de movimiento "
             "de los dos cuerpos suman cero,"),
            (r"\vb p_1+\vb p_2=\text{const}", "es decir, la cantidad de movimiento total de un sistema cerrado de dos "
             "cuerpos se conserva. Lo generalizaremos a ene cuerpos en el capítulo tres."),
        ]
        self.pasos(pasos, posicion=UP * 0.5, size=56)
        nota = X(r"La masa es aditiva: la de un cuerpo compuesto es la suma de las de sus partes "
                 r"(en mecánica clásica).", size=30, ancho=12).to_edge(DOWN, buff=1.0)
        self.decir("Además, en mecánica clásica la masa es aditiva: la masa de un cuerpo es la suma de las "
                   "masas de sus partes.", FadeIn(nota))

    # ------------------------------------------------------------------ § 9
    def s9(self):
        self.seccion(9, "Segunda ley de Newton")
        ley = M(r"\frac{\dd\vb p}{\dd t}=\vb F", size=72, color=ORO).shift(UP * 1.3)
        self.decir("La segunda ley de Newton dice que la rapidez de variación de la cantidad de movimiento es "
                   "igual a la fuerza que actúa sobre el cuerpo. La fuerza es la medida de la acción de los "
                   "otros cuerpos.", Write(ley))
        m2 = M(r"m=\text{const}\ \Rightarrow\ m\vb w=\vb F", size=50).next_to(ley, DOWN, buff=0.6)
        self.decir("Si la masa es constante, la derivada de eme ve es eme por la aceleración: eme doble ve igual "
                   "a efe. La aceleración tiene la dirección de la fuerza y es inversamente proporcional a la masa.",
                   Write(m2))
        self.play(ley.animate.shift(UP * 0.6).scale(0.8), m2.animate.shift(UP * 0.9).scale(0.8))
        # superposición
        O = LEFT * 4.6 + DOWN * 2.4
        f1 = flecha(O, O + np.array([2.4, 0.4, 0]), color=AZUL)
        f2 = flecha(O, O + np.array([0.5, 1.6, 0]), color=VERDE)
        fr = flecha(O, O + np.array([2.9, 2.0, 0]), color=ROJO)
        cuerpo = Dot(O, radius=0.12, color=TEXTO)
        l1 = M(r"\vb F_1", color=AZUL, size=34).next_to(f1.get_end(), DOWN, buff=0.1)
        l2 = M(r"\vb F_2", color=VERDE, size=34).next_to(f2.get_end(), LEFT, buff=0.1)
        lr = M(r"\vb F=\sum\vb F_i", color=ROJO, size=34).next_to(fr.get_end(), RIGHT, buff=0.1)
        self.decir("Si actúan varias fuerzas, el cuerpo se mueve como si actuara una sola, su resultante: la suma "
                   "vectorial. Es el principio de superposición, o de independencia de la acción de las fuerzas.",
                   FadeIn(cuerpo), GrowArrow(f1), GrowArrow(f2), FadeIn(l1), FadeIn(l2))
        self.play(GrowArrow(fr), FadeIn(lr))
        imp = VGroup(
            M(r"\dd\vb p=\vb F\,\dd t", size=42),
            M(r"\vb p_2-\vb p_1=\int_{t_1}^{t_2}\vb F\,\dd t", size=42),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 1.6)
        self.decir("La segunda ley también puede escribirse así: el cambio de cantidad de movimiento es igual "
                   "al impulso de la fuerza, la integral de efe d te.", Write(imp))
        self.limpiar()
        self.complemento()
        self.lista([
            (r"$m\ddot{\vb r}=\vb F(\vb r,\dot{\vb r},t)$ es una ecuación diferencial de segundo orden.",
             "Observemos qué significa la segunda ley en la práctica. Si conocemos la fuerza en función de la "
             "posición, la velocidad y el tiempo, tenemos una ecuación diferencial de segundo orden."),
            (r"Con las \textbf{condiciones iniciales} $\vb r(0)$ y $\vb v(0)$ la solución es única: "
             r"el estado mecánico en $t=0$ determina todo el movimiento.",
             "Para resolverla hacen falta las condiciones iniciales: la posición y la velocidad en el instante "
             "inicial. Por eso el estado mecánico se define con posición y velocidad: conocido en un instante, "
             "determina todo el movimiento."),
        ], titulo="Ecuación del movimiento", inicio="Ecuación del movimiento.")
        self.fin_complemento()

    # ------------------------------------------------------------------ § 10
    def s10(self):
        self.seccion(10, "Unidades y dimensiones de las magnitudes físicas")
        self.lista([
            (r"Magnitudes \textbf{básicas} en mecánica (SI): longitud (metro, m), masa (kilogramo, kg), tiempo (segundo, s).",
             "Para medir hay que elegir unidades. En el Sistema Internacional, la mecánica usa tres unidades "
             "básicas: el metro, el kilogramo y el segundo."),
            (r"Las demás son \textbf{derivadas}: la fuerza, por la segunda ley: 1 N $=$ 1 kg$\cdot$m/s$^2$. "
             r"En el sistema CGS: 1 dina $=$ 1 g$\cdot$cm/s$^2=10^{-5}$ N.",
             "Las demás se derivan de las fórmulas. El newton es la fuerza que da a un kilogramo una aceleración "
             "de un metro por segundo cuadrado. En el sistema cegesimal, la dina vale diez a la menos cinco newtons."),
            (r"\textbf{Fórmula dimensional}: $[F]=\mathsf{L\,M\,T^{-2}}$, \ $[v]=\mathsf{L\,T^{-1}}$, \ $[p]=\mathsf{L\,M\,T^{-1}}$.",
             "La fórmula dimensional de una magnitud indica cómo depende de las unidades básicas. La fuerza tiene "
             "dimensión longitud por masa por tiempo a la menos dos."),
            (r"Los dos miembros de toda ecuación física deben tener la misma dimensión: es una prueba rápida "
             r"de coherencia.",
             "Y una regla de oro: los dos miembros de una ecuación física deben tener la misma dimensión. Es una "
             "comprobación rápida de cualquier resultado."),
        ], titulo="Unidades y dimensiones", inicio="Unidades y dimensiones.", size=30)
        self.limpiar()
        self.complemento()
        tit = T("Ejemplo: período del péndulo por análisis dimensional", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        self.decir("Un ejemplo de su poder: ¿de qué depende el período de un péndulo? Supongamos que puede "
                   "depender de la longitud, de ge y de la masa.", FadeIn(tit))
        pasos = [
            (r"\tau=C\,l^{\alpha}\,g^{\beta}\,m^{\gamma}", "Escribimos el período como una constante por potencias "
             "desconocidas de ele, ge y eme."),
            (r"\mathsf{T}=\mathsf{L}^{\alpha}\,(\mathsf{L\,T^{-2}})^{\beta}\,\mathsf{M}^{\gamma}", "Igualamos dimensiones."),
            (r"\alpha+\beta=0,\quad -2\beta=1,\quad \gamma=0", "Comparando exponentes de longitud, tiempo y masa obtenemos "
             "un sistema de ecuaciones."),
            (r"\tau=C\sqrt{l/g}", "Resultado: el período es proporcional a la raíz de ele sobre ge y no depende de la "
             "masa. El análisis no da la constante: en el capítulo siete veremos que vale dos pi."),
        ]
        self.pasos(pasos, posicion=ORIGIN, size=50, transformar=False)
        self.fin_complemento()

    # ------------------------------------------------------------------ § 11
    def s11(self):
        self.seccion(11, "Tercera ley de Newton")
        ley = M(r"\vb F_{12}=-\vb F_{21}", size=64, color=ORO).to_edge(UP, buff=1.0)
        self.decir("La tercera ley: las fuerzas con que interactúan dos cuerpos son iguales en módulo, opuestas en "
                   "sentido, y actúan a lo largo de la recta que une los cuerpos.", Write(ley))
        c1 = Circle(radius=0.55, color=AZUL, fill_opacity=0.4).move_to(LEFT * 3 + DOWN * 0.8)
        c2 = Circle(radius=0.8, color=ROJO, fill_opacity=0.4).move_to(RIGHT * 3 + DOWN * 0.8)
        l1 = M("1", size=36).move_to(c1)
        l2 = M("2", size=36).move_to(c2)
        recta = DashedLine(LEFT * 6, RIGHT * 6, color=TENUE).shift(DOWN * 0.8)
        f12 = flecha(c1.get_right(), c1.get_right() + RIGHT * 1.8, color=AZUL)
        f21 = flecha(c2.get_left(), c2.get_left() + LEFT * 1.8, color=ROJO)
        lf12 = M(r"\vb F_{12}", color=AZUL, size=34).next_to(f12, UP)
        lf21 = M(r"\vb F_{21}", color=ROJO, size=34).next_to(f21, UP)
        self.decir("Por ejemplo, dos cuerpos que se atraen: efe uno dos es la fuerza que el cuerpo dos ejerce "
                   "sobre el uno, y efe dos uno la que el uno ejerce sobre el dos.",
                   FadeIn(c1), FadeIn(c2), FadeIn(l1), FadeIn(l2), Create(recta),
                   GrowArrow(f12), GrowArrow(f21), FadeIn(lf12), FadeIn(lf21))
        nota = X(r"Actúan sobre cuerpos \emph{distintos}: no se anulan entre sí.", size=32, color=TEXTO).shift(DOWN * 2.4)
        self.decir("Atención: actúan sobre cuerpos distintos, por eso no se anulan. Se anulan sólo al sumar las "
                   "fuerzas de todo el sistema, lo que usaremos para demostrar la conservación de la cantidad de "
                   "movimiento.", FadeIn(nota))
        self.limpiar()
        self.lista([
            (r"Las interacciones se transmiten mediante \textbf{campos} con velocidad finita (como máximo $c$).",
             "Hay un matiz importante. Las interacciones a distancia se transmiten mediante campos, y lo hacen "
             "con velocidad finita, como máximo la de la luz."),
            (r"Si los cuerpos se mueven con $v\ll c$, el retraso es despreciable y podemos tratar la interacción "
             r"como instantánea: la tercera ley se cumple.",
             "Si los cuerpos se mueven mucho más despacio que la luz, el retraso es despreciable, la interacción "
             "puede tratarse como instantánea, y la tercera ley se cumple. Este es su dominio: la mecánica clásica."),
            (r"\emph{Complemento}: entre cargas que se mueven rápido, las fuerzas magnéticas pueden no ser opuestas; "
             r"la cantidad de movimiento se conserva igualmente si se incluye la del propio campo.",
             "Como complemento: entre cargas eléctricas rápidas, las fuerzas magnéticas pueden no ser opuestas. "
             "La conservación de la cantidad de movimiento se salva incluyendo la que transporta el propio "
             "campo electromagnético."),
        ], titulo="Límites de la tercera ley", inicio="¿Se cumple siempre la tercera ley?", size=30)

    # ------------------------------------------------------------------ § 12
    def s12(self):
        self.seccion(12, "Principio de relatividad de Galileo")
        tit = T("Transformaciones de Galileo", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        O = LEFT * 5.5 + DOWN * 2.6
        V = 0.7
        t = ValueTracker(0)
        K = VGroup(flecha(O, O + RIGHT * 6.5, color=TENUE, grosor=3), flecha(O, O + UP * 4, color=TENUE, grosor=3))
        lK = VGroup(M("x", size=30, color=TENUE).next_to(K[0].get_end(), DOWN), M("y", size=30, color=TENUE).next_to(K[1].get_end(), LEFT),
                    M("K", size=36, color=TENUE).next_to(O, DL, buff=0.1))

        def kp():
            o = O + RIGHT * (0.6 + V * t.get_value()) + UP * 0.2
            return VGroup(flecha(o, o + RIGHT * 4, color=AZUL, grosor=3), flecha(o, o + UP * 3.4, color=AZUL, grosor=3),
                          M("K'", size=34, color=AZUL).next_to(o, DR, buff=0.05),
                          M("x'", size=30, color=AZUL).next_to(o + RIGHT * 4, DOWN, buff=0.1))
        Kp = always_redraw(kp)
        Vf = always_redraw(lambda: flecha(O + RIGHT * (0.6 + V * t.get_value()) + UP * 3.9,
                                           O + RIGHT * (1.8 + V * t.get_value()) + UP * 3.9, color=AZUL, grosor=4))
        lV = always_redraw(lambda: M(r"\vb V", size=32, color=AZUL).next_to(Vf, UP, buff=0.05))
        P = O + RIGHT * 4.5 + UP * 2.4
        pP = Dot(P, color=ORO)
        r = flecha(O, P, color=ORO, grosor=3)
        rp = always_redraw(lambda: flecha(O + RIGHT * (0.6 + V * t.get_value()) + UP * 0.2, P, color=VERDE, grosor=3))
        eqs = VGroup(
            M(r"x=x'+Vt,\quad y=y',\quad z=z'", size=38),
            M(r"t=t'", size=38),
            M(r"\vb r=\vb r'+\vb V t", size=38),
            M(r"\vb v=\vb v'+\vb V", size=42, color=VERDE),
            M(r"\vb w=\vb w'", size=46, color=ORO),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 4.2 + DOWN * 0.3)
        self.decir("Tomemos dos sistemas: ka, inercial, y ka prima, que se mueve respecto de él con velocidad "
                   "constante ve mayúscula a lo largo del eje equis. En el instante cero sus orígenes coinciden.",
                   FadeIn(tit), FadeIn(K), FadeIn(lK), FadeIn(Kp), FadeIn(Vf), FadeIn(lV))
        with self.voz("Las coordenadas de un mismo punto en los dos sistemas se relacionan por las "
                      "transformaciones de Galileo: equis igual a equis prima más ve te, y las otras coordenadas "
                      "iguales. Además, la mecánica clásica supone que el tiempo es absoluto: te igual a te prima.") as d:
            self.play(FadeIn(pP), GrowArrow(r), FadeIn(rp), run_time=1)
            self.play(t.animate.set_value(3), Write(eqs[0]), Write(eqs[1]), run_time=min(4, d - 1.2), rate_func=linear)
        self.decir("En forma vectorial, erre igual a erre prima más ve te. Derivando respecto al tiempo, las "
                   "velocidades se suman: es la ley clásica de composición de velocidades.",
                   Write(eqs[2]), Write(eqs[3]))
        self.decir("Derivando otra vez, como ve mayúscula es constante, las aceleraciones son iguales en ambos "
                   "sistemas: la aceleración es invariante.", Write(eqs[4]))
        self.play(FadeIn(caja(eqs[4])))
        for m in (Kp, Vf, lV, rp):
            m.clear_updaters()
        self.limpiar()

        tit = T("Consecuencia: el principio de relatividad", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 2.8)
        tt = ValueTracker(0)
        Vb = 1.6
        x0 = -5.6

        def vagon():
            x = x0 + Vb * tt.get_value()
            caja_ = Rectangle(width=3.2, height=2.6, color=AZUL, fill_opacity=0.1).move_to([x, -1.45, 0])
            ruedas = VGroup(Circle(radius=0.15, color=AZUL).move_to([x - 1.1, -2.65, 0]),
                            Circle(radius=0.15, color=AZUL).move_to([x + 1.1, -2.65, 0]))
            return VGroup(caja_, ruedas)
        vg = always_redraw(vagon)
        g = 1.6

        def bola_pos():
            tau = tt.get_value()
            return np.array([x0 + Vb * tau, -0.3 - 0.5 * g * min(tau, 1.5) ** 2, 0])
        bola = always_redraw(lambda: Dot(bola_pos(), color=ORO, radius=0.1))
        traza = TracedPath(bola_pos, stroke_color=ORO, stroke_width=3)
        self.decir("Como la fuerza y la masa tampoco dependen del sistema, la segunda ley tiene la misma forma en "
                   "todos los sistemas inerciales. Veámoslo con un vagón que avanza con velocidad constante.",
                   FadeIn(tit), Create(suelo), FadeIn(vg), FadeIn(bola))
        self.add(traza)
        with self.voz("Dentro del vagón soltamos una pelota. Desde el andén, la pelota describe una parábola; "
                      "desde el vagón, cae en línea recta y llega justo debajo del punto de partida. El "
                      "experimento transcurre exactamente igual que si el vagón estuviera en reposo.") as d:
            self.play(tt.animate.set_value(1.5), run_time=min(3, d * 0.4), rate_func=linear)
            self.wait(0.5)
        traza.clear_updaters()
        vg.clear_updaters()
        bola.clear_updaters()
        prin = X(r"\textbf{Principio de relatividad de Galileo}: ningún experimento mecánico realizado dentro "
                 r"de un sistema inercial permite saber si está en reposo o en movimiento rectilíneo uniforme.",
                 size=30, ancho=12.5, color=TEXTO)
        fondo = BackgroundRectangle(prin, color=FONDO, fill_opacity=0.9, buff=0.2)
        VGroup(fondo, prin).next_to(tit, DOWN, buff=0.35)
        self.decir("Este es el principio de relatividad de Galileo: ningún experimento mecánico realizado dentro de "
                   "un sistema inercial permite distinguir el reposo del movimiento rectilíneo uniforme. Galileo lo "
                   "ilustraba con el camarote de un barco que navega suavemente.", FadeIn(fondo), FadeIn(prin))
        self.limpiar()

    # ------------------------------------------------------------------ § 13
    def s13(self):
        self.seccion(13, "Fuerzas")
        tarjetas = VGroup(
            tarjeta("Gravitatoria", r"entre todas las masas; la más débil, de largo alcance.", ORO, 3.1, 2.0, 24),
            tarjeta("Electromagnética", r"entre cargas; responsable de la estructura de la materia.", AZUL, 3.1, 2.0, 24),
            tarjeta("Fuerte", r"mantiene unidos los núcleos; alcance $\sim10^{-15}$ m.", ROJO, 3.1, 2.0, 24),
            tarjeta("Débil", r"interviene en desintegraciones beta; alcance muy corto.", VERDE, 3.1, 2.0, 24),
        ).arrange(RIGHT, buff=0.25).shift(UP * 1.0)
        self.decir("Todas las interacciones conocidas se reducen a cuatro tipos fundamentales: gravitatoria, "
                   "electromagnética, fuerte y débil. Las dos últimas actúan sólo a distancias nucleares.",
                   LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in tarjetas], lag_ratio=0.3), run_time=3)
        meca = X(r"En mecánica nos ocupan: las fuerzas \textbf{gravitatorias}, las \textbf{elásticas} y las de "
                 r"\textbf{rozamiento}. Las dos últimas son, en el fondo, de origen electromagnético: resultan de "
                 r"las interacciones entre las moléculas.", size=30, ancho=12.5).shift(DOWN * 1.9)
        self.decir("En mecánica nos ocupan tres clases de fuerzas: las gravitatorias, las elásticas y las de "
                   "rozamiento. Las elásticas y las de rozamiento son, en el fondo, electromagnéticas: resultan de "
                   "las interacciones entre las moléculas de los cuerpos.", FadeIn(meca))
        self.limpiar()

    # ------------------------------------------------------------------ § 14
    def s14(self):
        self.seccion(14, "Fuerzas elásticas")
        pared = Rectangle(width=0.3, height=2.2, color=TENUE, fill_opacity=0.6).move_to(LEFT * 5.5 + UP * 0.6)
        suelo = Line(LEFT * 5.4 + DOWN * 0.5, RIGHT * 4 + DOWN * 0.5, color=TENUE)
        x = ValueTracker(0)
        x_eq = -1.0

        def masa():
            return bloque(1.1, 0.9, AZUL, "m").move_to([x_eq + x.get_value(), -0.05, 0])
        bl = always_redraw(masa)
        rs = always_redraw(lambda: resorte(pared.get_right() + DOWN * 0.15, [x_eq + x.get_value() - 0.55, -0.05, 0], vueltas=9))
        eq = DashedLine([x_eq, 1.3, 0], [x_eq, -0.9, 0], color=TENUE)
        fz = always_redraw(lambda: flecha([x_eq + x.get_value() + 0.6, 0.75, 0],
                                          [x_eq + x.get_value() + 0.6 - 1.3 * x.get_value(), 0.75, 0], color=ROJO)
                           if abs(x.get_value()) > 0.05 else VGroup())
        ley = M(r"F_x=-k\,x", size=60, color=ORO).move_to(RIGHT * 4 + UP * 2.2)
        self.decir("Un cuerpo deformado ejerce fuerzas que tienden a devolverlo a su forma: las fuerzas elásticas. "
                   "Si la deformación desaparece al cesar la carga, es elástica; si no, plástica.",
                   FadeIn(pared), Create(suelo), FadeIn(rs), FadeIn(bl), Create(eq))
        with self.voz("Para deformaciones pequeñas de un resorte vale la ley de Hooke: la fuerza es proporcional al "
                      "alargamiento y opuesta a él. Ka es la rigidez del resorte.") as d:
            self.play(x.animate.set_value(1.6), run_time=1.2)
            self.add(fz)
            self.play(Write(ley), run_time=1)
            self.play(x.animate.set_value(-1.0), run_time=1.2)
            self.play(x.animate.set_value(1.2), run_time=1.0)
        for m in (bl, rs, fz):
            m.clear_updaters()
        self.limpiar()

        tit = T("Tensión y deformación de una barra", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        barra = Rectangle(width=4.5, height=0.9, color=AZUL, fill_opacity=0.3).move_to(LEFT * 3 + UP * 0.6)
        barra2 = Rectangle(width=5.4, height=0.8, color=AZUL, fill_opacity=0.3).move_to(LEFT * 2.55 + DOWN * 1.2)
        fl = flecha(barra2.get_left(), barra2.get_left() + LEFT * 1.0, color=ROJO)
        fr = flecha(barra2.get_right(), barra2.get_right() + RIGHT * 1.0, color=ROJO)
        ll0 = BraceBetweenPoints(barra.get_corner(UL), barra.get_corner(UR), UP)
        tl0 = M("l_0", size=32).next_to(ll0, UP, buff=0.1)
        dl = BraceBetweenPoints(barra2.get_corner(DR) + LEFT * 0.9, barra2.get_corner(DR), DOWN)
        tdl = M(r"\Delta l", size=32).next_to(dl, DOWN, buff=0.1)
        eqs = VGroup(
            M(r"\sigma=\frac{F}{S}", size=42),
            M(r"\varepsilon=\frac{\Delta l}{l_0}", size=42),
            M(r"\sigma=E\,\varepsilon", size=50, color=ORO),
            M(r"k=\frac{ES}{l_0}", size=40),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 4.3 + DOWN * 0.1)
        self.decir("Para una barra, Saveliev generaliza la ley de Hooke usando magnitudes que no dependen del "
                   "tamaño. La tensión normal sigma es la fuerza por unidad de área de la sección; el "
                   "alargamiento relativo, épsilon, es delta ele sobre ele cero.",
                   FadeIn(tit), FadeIn(barra), FadeIn(ll0), FadeIn(tl0), FadeIn(barra2), GrowArrow(fl), GrowArrow(fr),
                   FadeIn(dl), FadeIn(tdl), Write(eqs[0]), Write(eqs[1]), run_time=3)
        self.decir("La ley de Hooke se escribe entonces sigma igual a e por épsilon, donde e es el módulo de "
                   "Young, una propiedad del material. Comparando con la ley del resorte, la rigidez de la barra "
                   "es e ese sobre ele cero.", Write(eqs[2]), Write(eqs[3]))
        self.limpiar()

        tit = T("Deformación de cizalladura", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        base = Line(LEFT * 5.5 + DOWN * 1.6, LEFT * 0.5 + DOWN * 1.6, color=TENUE, stroke_width=6)
        s = ValueTracker(0)
        cub = always_redraw(lambda: Polygon([-4.8, -1.6, 0], [-1.6, -1.6, 0], [-1.6 + s.get_value(), 1.2, 0],
                                            [-4.8 + s.get_value(), 1.2, 0], color=VERDE, fill_opacity=0.3))
        ft = flecha([-4.0, 1.45, 0], [-2.0, 1.45, 0], color=ROJO)
        eqs = VGroup(
            M(r"\tau=\frac{F_\tau}{S}", size=42),
            M(r"\tau=G\,\gamma", size=50, color=ORO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.4)
        self.decir("Si la fuerza es tangente a la superficie, el cuerpo se cizalla: las capas se desplazan unas "
                   "respecto de otras y el cubo se convierte en un paralelepípedo oblicuo.",
                   FadeIn(tit), Create(base), FadeIn(cub))
        self.play(GrowArrow(ft), s.animate.set_value(0.7), run_time=1.5)
        a0 = np.arctan2(2.8, 0.7)
        ang = Arc(radius=1.3, start_angle=a0, angle=PI / 2 - a0, arc_center=np.array([-4.8, -1.6, 0]), color=ORO)
        lg = M(r"\gamma", size=34, color=ORO).next_to(ang, UP, buff=0.05).shift(RIGHT * 0.15)
        self.decir("La tensión tangencial, tau, es la fuerza tangencial por unidad de área, y el ángulo de "
                   "cizalladura es gamma. Para deformaciones pequeñas, tau es igual a ge por gamma, con ge el "
                   "módulo de cizalladura.", Create(ang), FadeIn(lg), Write(eqs))
        cub.clear_updaters()
        self.limpiar()

        self.complemento()
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=6, y_length=4.2,
                  axis_config={"color": TENUE, "include_numbers": False}).move_to(LEFT * 2.6 + DOWN * 0.5)
        lx = M(r"\varepsilon", size=34).next_to(ax.x_axis.get_end(), DOWN)
        ly = M(r"\sigma", size=34).next_to(ax.y_axis.get_end(), LEFT)

        def curva(e):
            if e <= 2.5:
                return 2.4 * e
            if e <= 3.2:
                return 6 + 1.0 * (e - 2.5)
            if e <= 5:
                return 6.7 + 0.05 * (e - 3.2)
            return 6.8 + 2.2 * np.sin(min((e - 5) / 4.2, 1) * PI * 0.65)
        g = ax.plot(curva, x_range=[0, 9.2, 0.02], color=ORO)
        pts = [(2.5, "A"), (3.2, "B"), (4.2, "C"), (9.2, "D")]
        marcas = VGroup(*[VGroup(Dot(ax.c2p(e, curva(e)), color=ROJO), T(n, size=22, color=ROJO).next_to(ax.c2p(e, curva(e)), UL, buff=0.05)) for e, n in pts])
        ley = VGroup(X(r"A: límite de proporcionalidad", size=26), X(r"B: límite de elasticidad", size=26),
                     X(r"C: fluencia (escalón)", size=26), X(r"D: rotura", size=26),
                     X(r"Coeficiente de Poisson: $\dfrac{\Delta d}{d}=-\mu\,\varepsilon$", size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 4 + DOWN * 0.3)
        self.decir("Como complemento, el diagrama de tensión y deformación típico de un metal dúctil. La ley de "
                   "Hooke vale hasta el límite de proporcionalidad, a. Hasta el límite de elasticidad, be, la "
                   "deformación todavía desaparece al descargar.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(g), FadeIn(marcas[:2]), FadeIn(ley[:2]), run_time=3)
        self.decir("Después el material fluye, ce, se deforma plásticamente, y finalmente se rompe, de. Al estirar "
                   "una barra, además, se adelgaza: la relación entre el estrechamiento relativo y el alargamiento "
                   "relativo es el coeficiente de Poisson, mu.", FadeIn(marcas[2:]), FadeIn(ley[2:]))
        self.fin_complemento()

    # ------------------------------------------------------------------ § 15
    def s15(self):
        self.seccion(15, "Fuerzas de rozamiento")
        self.lista([
            (r"\textbf{Rozamiento externo}: entre superficies de cuerpos en contacto.",
             "El rozamiento aparece cuando un cuerpo se mueve, o intenta moverse, en contacto con otro. Entre "
             "superficies sólidas hablamos de rozamiento externo,"),
            (r"\textbf{Rozamiento interno (viscoso)}: entre capas de un líquido o gas, o entre un sólido y un fluido.",
             "y entre capas de un fluido, o entre un sólido y un fluido, de rozamiento interno o viscoso."),
            (r"\textbf{Rozamiento seco}: entre superficies sólidas sin lubricante; existe rozamiento \emph{estático}.",
             "Entre superficies secas existe el rozamiento estático: una fuerza que impide que el movimiento "
             "empiece."),
        ], titulo="Tipos de rozamiento", inicio="Tipos de rozamiento.")
        self.limpiar()

        tit = T("Rozamiento seco", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        mesa = Line(LEFT * 6.8, LEFT * 0.4, color=TENUE).shift(DOWN * 0.6)
        F = ValueTracker(0)
        k0N, kN = 3.0, 2.3
        pos = ValueTracker(-5.4)
        bl = always_redraw(lambda: bloque(1.3, 0.9, AZUL, "m").next_to(mesa, UP, buff=0).set_x(pos.get_value()))
        fap = always_redraw(lambda: flecha(bl.get_right(), bl.get_right() + RIGHT * 0.45 * F.get_value(), color=VERDE)
                            if F.get_value() > 0.05 else VGroup())

        def froz():
            f = F.get_value()
            fr = f if f < k0N else kN
            return flecha(bl.get_left() + DOWN * 0.3, bl.get_left() + DOWN * 0.3 + LEFT * 0.45 * fr, color=ROJO) if fr > 0.05 else VGroup()
        fro = always_redraw(froz)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 4, 1], x_length=5.2, y_length=3.6, axis_config={"color": TENUE}).move_to(RIGHT * 3.7 + DOWN * 0.6)
        lx = X(r"$F$ aplicada", size=26).next_to(ax.x_axis.get_end(), DOWN)
        ly = X(r"$F_{\text{roz}}$", size=26).next_to(ax.y_axis.get_end(), LEFT)
        g1 = ax.plot(lambda f: f, x_range=[0, k0N], color=ROJO)
        g2 = ax.plot(lambda f: kN, x_range=[k0N, 5], color=ROJO)
        salto = DashedLine(ax.c2p(k0N, k0N), ax.c2p(k0N, kN), color=ROJO)
        punto = always_redraw(lambda: Dot(ax.c2p(F.get_value(), F.get_value() if F.get_value() < k0N else kN), color=ORO))
        e1 = X(r"Reposo: $F_{\text{roz}}=F$, hasta $F_{\max}=k_0F_n$", size=28).to_edge(DOWN, buff=1.0).shift(LEFT * 2.5)
        e2 = X(r"Deslizamiento: $F_{\text{roz}}=k\,F_n$ \ ($k<k_0$)", size=28).next_to(e1, DOWN, buff=0.2).align_to(e1, LEFT)
        self.decir("Empujemos un bloque sobre una mesa con una fuerza creciente. Mientras el bloque no se mueve, "
                   "la fuerza de rozamiento estático iguala exactamente a la aplicada: se ajusta sola.",
                   FadeIn(tit), Create(mesa), FadeIn(bl), FadeIn(fap), FadeIn(fro), Create(ax), FadeIn(lx), FadeIn(ly),
                   FadeIn(punto))
        with self.voz("Pero tiene un máximo: ka cero por la fuerza normal. Al superarlo, el bloque empieza a "
                      "deslizar y el rozamiento cae a un valor algo menor, ka por la fuerza normal, prácticamente "
                      "independiente de la velocidad.") as d:
            self.play(F.animate.set_value(k0N - 0.01), Create(g1), FadeIn(e1), run_time=2.5, rate_func=linear)
            self.play(F.animate.set_value(4.2), pos.animate.set_value(-2.0), Create(salto), Create(g2), FadeIn(e2),
                      run_time=2.5, rate_func=linear)
        for m in (bl, fap, fro, punto):
            m.clear_updaters()
        nota = X(r"En buena aproximación, $F_{\text{roz}}$ \textbf{no depende del área} de contacto aparente.",
                 size=30, color=CIAN).next_to(tit, DOWN, buff=0.4)
        self.decir("Un hecho notable: dentro de amplios límites, la fuerza de rozamiento no depende del área de "
                   "contacto aparente. La razón es que el contacto real se produce sólo en pequeñas asperezas, cuya "
                   "área total es proporcional a la fuerza normal.", FadeIn(nota))
        self.limpiar()

        tit = T("Rozamiento viscoso", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=5.6, y_length=4.0, axis_config={"color": TENUE}).move_to(LEFT * 3 + DOWN * 0.6)
        lx = M("v", size=32).next_to(ax.x_axis.get_end(), DOWN)
        ly = X(r"$F_{\text{roz}}$", size=28).next_to(ax.y_axis.get_end(), LEFT)
        g = ax.plot(lambda v: 0.5 * v if v < 2 else 1 + 0.5 * (v - 2) + 0.35 * (v - 2) ** 2, x_range=[0, 4.8], color=ROJO)
        eqs = VGroup(X(r"No hay rozamiento estático:\\ $F_{\text{roz}}\to0$ si $v\to0$", size=30),
                     M(r"v\ \text{pequeña:}\quad \vb F=-k_1\vb v", size=40),
                     M(r"v\ \text{grande:}\quad \vb F=-k_2v^2\,\frac{\vb v}{v}", size=40)).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.5 + DOWN * 0.3)
        self.decir("En un líquido o un gas no hay rozamiento estático: la fuerza tiende a cero con la velocidad. "
                   "Por eso un barco puede moverse empujándolo con la mano.", FadeIn(tit), Create(ax), FadeIn(lx), FadeIn(ly), FadeIn(eqs[0]))
        self.decir("A velocidades pequeñas la fuerza es proporcional a la velocidad; a velocidades grandes crece "
                   "aproximadamente con su cuadrado. Los coeficientes dependen de la forma, el tamaño y el estado "
                   "de la superficie del cuerpo, y de la viscosidad del medio.", Create(g), FadeIn(eqs[1]), FadeIn(eqs[2]))
        self.limpiar()
        self.complemento()
        pasos = [
            (r"m\frac{\dd v}{\dd t}=mg-k_1v", "Como complemento, un cuerpo que cae en un medio viscoso con rozamiento "
             "lineal. La ecuación del movimiento es eme d ve d te igual a eme ge menos ka uno ve."),
            (r"v(t)=v_{\text{lím}}\left(1-\ee^{-k_1t/m}\right),\qquad v_{\text{lím}}=\frac{mg}{k_1}",
             "Su solución, partiendo del reposo, crece exponencialmente hacia una velocidad límite, eme ge "
             "sobre ka uno, a la cual el rozamiento equilibra al peso. Así caen las gotas de lluvia y los "
             "paracaidistas."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=44, transformar=False)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 1.2, 0.5], x_length=6, y_length=2.6, axis_config={"color": TENUE}).move_to(DOWN * 1.8)
        g = ax.plot(lambda t: 1 - np.exp(-1.2 * t), x_range=[0, 5], color=VERDE)
        lim = DashedLine(ax.c2p(0, 1), ax.c2p(5, 1), color=TENUE)
        ll = X(r"$v_{\text{lím}}$", size=28).next_to(lim, RIGHT, buff=0.1)
        self.play(Create(ax), Create(g), Create(lim), FadeIn(ll), run_time=2)
        self.fin_complemento()

    # ------------------------------------------------------------------ § 16
    def s16(self):
        self.seccion(16, "Fuerza de gravedad y peso")
        defs = VGroup(
            X(r"\textbf{Fuerza de gravedad} $\vb P=m\vb g$: con ella la Tierra atrae al cuerpo; "
              r"\emph{actúa sobre el cuerpo}.", size=30, ancho=6.3),
            X(r"\textbf{Peso} $\vb G$: fuerza con que el cuerpo actúa sobre su apoyo o suspensión; "
              r"\emph{actúa sobre el apoyo}.", size=30, ancho=6.3),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 1.7)
        self.decir("Saveliev distingue con cuidado dos fuerzas que en el lenguaje común se confunden. La fuerza de "
                   "gravedad, pe igual a eme ge, es la fuerza con que la Tierra atrae al cuerpo, y actúa sobre el "
                   "cuerpo.", FadeIn(defs[0]))
        self.decir("El peso, ge mayúscula, es la fuerza con que el cuerpo presiona sobre su apoyo o tira de su "
                   "suspensión: actúa sobre el apoyo. Sólo coinciden en módulo si el apoyo está en reposo o en "
                   "movimiento uniforme.", FadeIn(defs[1]))
        # Ascensor
        w = ValueTracker(0)
        C = LEFT * 3.4 + DOWN * 0.3
        cab = Rectangle(width=2.6, height=3.6, color=TEXTO).move_to(C)
        cable = Line(cab.get_top(), cab.get_top() + UP * 1.0, color=TENUE)
        balanza = Rectangle(width=1.2, height=0.2, color=TENUE, fill_opacity=0.6).move_to(C + DOWN * 1.6)
        cuerpo = bloque(0.8, 0.8, AZUL, "m").next_to(balanza, UP, buff=0)
        P = flecha(cuerpo.get_center(), cuerpo.get_center() + DOWN * 0.9, color=ROJO)
        lP = M(r"m\vb g", size=30, color=ROJO).next_to(cuerpo, LEFT, buff=0.15)
        num = DecimalNumber(1.0, num_decimal_places=1, font_size=34, color=ORO)
        lect = VGroup(X(r"$G/mg=$", size=32, color=ORO), num).arrange(RIGHT, buff=0.15).next_to(cab, DOWN, buff=0.35)
        num.add_updater(lambda m: m.set_value(max(0, (9.8 + w.get_value()) / 9.8)))
        wf = always_redraw(lambda: flecha(cab.get_right() + RIGHT * 0.5, cab.get_right() + RIGHT * 0.5 + UP * 0.12 * w.get_value(), color=VERDE)
                           if abs(w.get_value()) > 0.1 else VGroup())
        lw = always_redraw(lambda: M(r"\vb w", size=32, color=VERDE).next_to(wf, RIGHT, buff=0.1) if abs(w.get_value()) > 0.1 else VGroup())
        form = M(r"\vb G=m(\vb g-\vb w)", size=48, color=ORO).move_to(RIGHT * 3.4 + DOWN * 0.5)
        self.add(wf, lw)
        self.decir("Veámoslo en un ascensor con una balanza. Si el ascensor está en reposo, la balanza marca eme ge.",
                   Create(cab), Create(cable), FadeIn(balanza), FadeIn(cuerpo), GrowArrow(P), FadeIn(lP), FadeIn(lect))
        self.decir("Si acelera hacia arriba con aceleración doble ve, la normal debe ser mayor que eme ge para "
                   "acelerar el cuerpo, y la balanza marca más. En general, el peso es eme por ge menos doble ve.",
                   w.animate.set_value(4.9), Write(form), run_time=2)
        self.decir("Si acelera hacia abajo, marca menos. Y si el cable se rompe y el ascensor cae libremente, "
                   "doble ve es igual a ge, y el peso se anula: es el estado de ingravidez. La fuerza de gravedad, "
                   "en cambio, sigue actuando: es la que produce la caída.",
                   w.animate.set_value(-9.8), run_time=3)
        ing = T("Ingravidez: G = 0, pero P = mg ≠ 0", size=28, color=CIAN).next_to(form, DOWN, buff=0.5)
        self.play(FadeIn(ing))
        for m in (num, wf, lw):
            m.clear_updaters()
        nota = X(r"Precisión de Saveliev: $\vb g$ es la aceleración de caída libre \emph{respecto de la Tierra}; "
                 r"incluye el efecto de su rotación (§\,33).", size=26, ancho=6.3, color=TENUE).next_to(ing, DOWN, buff=0.4)
        self.decir("Un detalle: ge es la aceleración de caída libre medida respecto de la Tierra, que incluye el "
                   "efecto de su rotación. Lo aclararemos en el parágrafo treinta y tres.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 17
    def s17(self):
        self.seccion(17, "Aplicación práctica de las leyes de Newton")
        self.lista([
            (r"Identificar el cuerpo y \textbf{sólo las fuerzas reales}: cada una debe tener un cuerpo que la ejerce.",
             "El método práctico tiene cuatro pasos. Primero, identificar las fuerzas que actúan sobre cada cuerpo, "
             "y sólo las reales: cada fuerza debe tener un cuerpo que la ejerza. La fuerza centrípeta, por ejemplo, "
             "no es una fuerza adicional, sino la resultante."),
            (r"Elegir un sistema inercial y ejes adecuados (a menudo, uno en la dirección de la aceleración).",
             "Segundo, elegir un sistema inercial y ejes cómodos, por ejemplo uno a lo largo de la aceleración."),
            (r"Escribir $m\vb w=\sum\vb F$ y \textbf{proyectar} sobre los ejes.",
             "Tercero, escribir la segunda ley y proyectarla sobre los ejes."),
            (r"Añadir las relaciones cinemáticas (ligaduras) y resolver.",
             "Y cuarto, agregar las ligaduras, como hilos inextensibles, y resolver el sistema."),
        ], titulo="Método", inicio="¿Cómo aplicar las leyes de Newton?")
        self.limpiar()

        tit = T("Ejemplo: plano inclinado con rozamiento", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        a = np.radians(30)
        O = LEFT * 6 + DOWN * 2.8
        L = 7.0
        top = O + L * np.array([np.cos(a), np.sin(a), 0])
        plano = Polygon(O, O + RIGHT * L * np.cos(a), top, color=TENUE, fill_opacity=0.15)
        u = np.array([np.cos(a), np.sin(a), 0])
        n = np.array([-np.sin(a), np.cos(a), 0])
        s = ValueTracker(5.0)

        def blq():
            c = O + u * s.get_value() + n * 0.45
            b = Square(side_length=0.9, color=AZUL, fill_opacity=0.4).rotate(a).move_to(c)
            return b
        b = always_redraw(blq)

        def fuerzas():
            c = O + u * s.get_value() + n * 0.45
            return VGroup(flecha(c, c + DOWN * 1.6, color=ROJO, grosor=4),
                          flecha(c, c + n * 1.39, color=VERDE, grosor=4),
                          flecha(c, c + u * 0.7, color=ORO, grosor=4))
        fz = always_redraw(fuerzas)
        ley = X(r"{\color[HTML]{FF7043}$m\vb g$} \quad {\color[HTML]{81C784}$\vb N$} \quad {\color[HTML]{F2C14E}$\vb F_{\text{roz}}$}", size=32).move_to(RIGHT * 3.6 + UP * 2.2)
        ang = Arc(radius=1.0, start_angle=0, angle=a, arc_center=O, color=TEXTO)
        la = M(r"\alpha", size=32).move_to(O + 1.3 * np.array([np.cos(a / 2), np.sin(a / 2), 0]))
        self.decir("Un bloque baja por un plano inclinado un ángulo alfa, con coeficiente de rozamiento ka. Sobre "
                   "él actúan tres fuerzas reales: la de gravedad, la normal del plano y el rozamiento, que se opone "
                   "al deslizamiento.", FadeIn(tit), FadeIn(plano), Create(ang), FadeIn(la), FadeIn(b), FadeIn(fz), FadeIn(ley))
        eqs = VGroup(
            M(r"x:\ \ mw=mg\sin\alpha-F_{\text{roz}}", size=38),
            M(r"y:\ \ 0=N-mg\cos\alpha", size=38),
            M(r"F_{\text{roz}}=kN", size=38),
            M(r"w=g(\sin\alpha-k\cos\alpha)", size=44, color=ORO),
            X(r"Desliza si $\tan\alpha>k_0$", size=32, color=CIAN),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 0.6)
        self.decir("Tomamos el eje equis a lo largo del plano, hacia abajo, y el eje i griega perpendicular. "
                   "Proyectando: en equis, eme doble ve igual a eme ge seno de alfa menos el rozamiento; en i "
                   "griega no hay aceleración, así que la normal es eme ge coseno de alfa.",
                   Write(eqs[0]), Write(eqs[1]), Write(eqs[2]), run_time=3)
        with self.voz("Resulta doble ve igual a ge por seno de alfa menos ka coseno de alfa. Y el bloque sólo "
                      "empieza a deslizar si la tangente de alfa supera al coeficiente de rozamiento estático.") as d:
            self.play(Write(eqs[3]), FadeIn(eqs[4]), run_time=1.5)
            self.play(s.animate.set_value(1.0), run_time=min(3, d - 1.6), rate_func=rate_functions.ease_in_quad)
        b.clear_updaters()
        fz.clear_updaters()
        self.limpiar()

        tit = T("Ejemplo: máquina de Atwood", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        pc = LEFT * 3 + UP * 1.6
        polea = Circle(radius=0.5, color=TEXTO).move_to(pc)
        y = ValueTracker(0)
        def sist():
            yy = y.get_value()
            m1 = bloque(0.9, 1.0, ROJO, "m_1").move_to(pc + LEFT * 0.5 + DOWN * (2.2 + yy))
            m2 = bloque(0.8, 0.7, AZUL, "m_2").move_to(pc + RIGHT * 0.5 + DOWN * (2.2 - yy))
            return VGroup(Line(pc + LEFT * 0.5, m1.get_top(), color=TEXTO), Line(pc + RIGHT * 0.5, m2.get_top(), color=TEXTO), m1, m2)
        s_ = always_redraw(sist)
        eqs = VGroup(
            M(r"m_1w=m_1g-T", size=40),
            M(r"m_2w=T-m_2g", size=40),
            M(r"w=\frac{m_1-m_2}{m_1+m_2}\,g", size=46, color=ORO),
            M(r"T=\frac{2m_1m_2}{m_1+m_2}\,g", size=42),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.2 + DOWN * 0.2)
        self.decir("Otro clásico: dos masas unidas por un hilo inextensible que pasa por una polea ligera. El hilo "
                   "impone la ligadura: las dos aceleraciones tienen igual módulo. Escribimos la segunda ley para "
                   "cada masa.", FadeIn(tit), Create(polea), FadeIn(s_), Write(eqs[0]), Write(eqs[1]), run_time=2.5)
        with self.voz("Sumando las dos ecuaciones se elimina la tensión, y obtenemos la aceleración, más pequeña que "
                      "ge cuanto más parecidas son las masas. Así Atwood podía medir ge con movimientos lentos.") as d:
            self.play(Write(eqs[2]), Write(eqs[3]), run_time=1.5)
            self.play(y.animate.set_value(1.2), run_time=min(3, d - 1.6), rate_func=rate_functions.ease_in_quad)
        s_.clear_updaters()

    def final(self):
        self.resumen("Resumen del capítulo II", [
            r"Mecánica clásica: cuerpos macroscópicos con $v\ll c$; caso límite de la relativista y de la cuántica.",
            r"1.ª ley: existen sistemas inerciales ($\vb F=0\Rightarrow\vb w=0$). Masa: $m_1/m_2=|\Delta\vb v_2|/|\Delta\vb v_1|$; $\vb p=m\vb v$.",
            r"2.ª ley: $\dd\vb p/\dd t=\vb F$ ($m\vb w=\vb F$); dimensiones: $[F]=\mathsf{LMT^{-2}}$.",
            r"3.ª ley: $\vb F_{12}=-\vb F_{21}$, sobre cuerpos distintos; válida si $v\ll c$.",
            r"Galileo: $\vb r=\vb r'+\vb Vt$, $\vb v=\vb v'+\vb V$, $\vb w=\vb w'$: la mecánica es igual en todo sistema inercial.",
            r"Fuerzas: $\sigma=E\varepsilon$, $\tau=G\gamma$; rozamiento seco $k_0F_n$, $kF_n$; viscoso $-k_1\vb v$ o $-k_2v^2\vb e_v$.",
            r"Gravedad $\vb P=m\vb g$ (sobre el cuerpo); peso $\vb G=m(\vb g-\vb w)$ (sobre el apoyo).",
        ], ["Resumamos el capítulo dos.",
            "La mecánica clásica vale para cuerpos macroscópicos y lentos. La primera ley garantiza los sistemas "
            "inerciales, y la masa se define por los cambios de velocidad en una interacción.",
            "La segunda ley dice que la derivada de la cantidad de movimiento es la fuerza, y la tercera que las "
            "interacciones son recíprocas.",
            "Las transformaciones de Galileo dejan invariante la aceleración, y por eso la mecánica es la misma en "
            "todos los sistemas inerciales.",
            "Y las fuerzas concretas: elásticas, de rozamiento y de gravedad, distinguiendo el peso de la fuerza de "
            "gravedad."])
        self.cierre("En el próximo capítulo deduciremos de las leyes de Newton los grandes principios de "
                    "conservación: de la energía, de la cantidad de movimiento y del momento angular.")
