"""Capítulo V. Mecánica del sólido (§ 36 – § 44)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


class Cap05Solido(Leccion):
    CAP = "V"
    TITULO_CAP = "Mecánica del sólido"

    def construct(self):
        self.portada(
            "V", "Mecánica del sólido",
            ["§ 36. Movimiento de un sólido", "§ 37. Movimiento del centro de masas de un sólido",
             "§ 38. Rotación de un sólido alrededor de un eje inmóvil", "§ 39. Momento de inercia",
             "§ 40. Concepto de tensor de inercia", "§ 41. Energía cinética de un sólido en rotación",
             "§ 42. Energía cinética de un sólido durante el movimiento plano",
             "§ 43. Aplicación de las leyes de dinámica del sólido", "§ 44. Giroscopios"],
            ["Capítulo cinco: la mecánica del sólido rígido.",
             "Aplicaremos las leyes generales de un sistema de partículas a un cuerpo cuyas distancias internas no "
             "cambian. Veremos su cinemática, el momento de inercia, el tensor de inercia, la energía cinética de "
             "rotación, y terminaremos con los giroscopios.",
             "La clave de todo el capítulo son dos ecuaciones: la del centro de masas y la de los momentos."])
        self.s36()
        self.s37()
        self.s38()
        self.s39()
        self.s40()
        self.s41_42()
        self.s43()
        self.s44()
        self.final()

    # ------------------------------------------------------------------ § 36
    def s36(self):
        self.seccion(36, "Movimiento de un sólido")
        self.lista([
            (r"Sólido libre: \textbf{6 grados de libertad} (3 coordenadas del centro de masas y 3 ángulos).",
             "Un sólido libre tiene seis grados de libertad: tres para fijar un punto, por ejemplo el centro de masas, y "
             "tres ángulos para su orientación."),
            (r"Todo movimiento se descompone en una \textbf{traslación} con la velocidad $\vb v_0$ de un punto $O$ "
             r"y una \textbf{rotación} alrededor de un eje que pasa por $O$: \ $\vb v=\vb v_0+[\vg\omega\vb r']$.",
             "Cualquier movimiento puede descomponerse en una traslación, con la velocidad de un punto elegido, el polo, "
             "y una rotación alrededor de un eje que pasa por ese punto. La velocidad de cualquier punto es ve cero más "
             "omega vectorial erre prima."),
            (r"La velocidad de traslación depende del polo elegido; la \textbf{velocidad angular $\vg\omega$ no}: "
             r"es la misma para todos los polos.",
             "Un resultado importante: la velocidad de traslación depende del polo, pero la velocidad angular no. Es "
             "una característica del movimiento del cuerpo entero."),
            (r"\textbf{Movimiento plano}: todos los puntos se mueven en planos paralelos. En cada instante equivale a "
             r"una rotación pura alrededor del \textbf{eje instantáneo de rotación}.",
             "En el movimiento plano, todos los puntos se mueven paralelos a un plano. Entonces, en cada instante, el "
             "movimiento equivale a una rotación pura alrededor de un eje instantáneo, cuyos puntos están en reposo."),
        ], titulo="Cinemática del sólido", inicio="Cinemática del sólido.", size=30)
        self.limpiar()

        tit = T("Rueda que rueda sin deslizar", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        R = 1.2
        y0 = -2.2
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(UP * (y0 - R))
        x = ValueTracker(-5.0)

        def rueda():
            xc = x.get_value()
            c = np.array([xc, y0, 0])
            phi = -(xc + 5.0) / R
            g = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.1).move_to(c))
            for k in range(4):
                g.add(Line(c, c + R * rot2([1, 0, 0], phi + k * PI / 2), color=AZUL, stroke_width=2))
            g.add(Dot(c + R * rot2([0, -1, 0], phi), color=ORO, radius=0.08))
            return g
        rd = always_redraw(rueda)
        punto = lambda: np.array([x.get_value(), y0, 0]) + R * rot2([0, -1, 0], -(x.get_value() + 5.0) / R)
        traza = TracedPath(punto, stroke_color=ORO, stroke_width=3)
        self.decir("El ejemplo típico de movimiento plano es una rueda que rueda sin deslizar. El punto de contacto con "
                   "el suelo está, en cada instante, en reposo: por él pasa el eje instantáneo de rotación.",
                   FadeIn(tit), Create(suelo), FadeIn(rd))
        self.add(traza)
        with self.voz("Un punto del borde describe una cicloide: se detiene al tocar el suelo y es más rápido arriba.") as d:
            self.play(x.animate.set_value(-5.0 + 2 * PI * R), run_time=d, rate_func=linear)
        rd.clear_updaters()
        traza.clear_updaters()
        xc = -5.0 + 2 * PI * R
        c = np.array([xc, y0, 0])
        P0 = c + DOWN * R
        vel = VGroup()
        for ang in [PI / 2, PI / 4, 0, -PI / 4, 3 * PI / 4, PI]:
            p = c + R * np.array([np.cos(ang), np.sin(ang), 0])
            rr = p - P0
            v = rot2(rr, -PI / 2) * 0.55
            vel.add(flecha(p, p + v, color=VERDE, grosor=4))
        vel.add(flecha(c, c + RIGHT * R * 0.55, color=ROJO, grosor=5))
        txt = VGroup(
            X(r"$\vb v=[\vg\omega\,\vb r_P]$, con $\vb r_P$ desde el punto de contacto", size=30),
            X(r"Centro: $v_C=\omega R$; \ punto superior: $2v_C$; \ contacto: $0$", size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 2.2 + UP * 1.4)
        self.decir("Si tomamos el punto de contacto como polo, todas las velocidades son perpendiculares a la recta que "
                   "une cada punto con él, y proporcionales a esa distancia. El centro avanza con omega erre, y el punto "
                   "más alto con el doble.", LaggedStart(*[GrowArrow(v) for v in vel], lag_ratio=0.15), FadeIn(txt), run_time=3)
        self.limpiar()

    # ------------------------------------------------------------------ § 37
    def s37(self):
        self.seccion(37, "Movimiento del centro de masas de un sólido")
        eq = M(r"m\vb w_C=\sum\vb F^{\text{ext}}", size=56, color=ORO).to_edge(UP, buff=0.9)
        self.decir("Para el sólido vale lo deducido en el capítulo tres: su centro de masas se mueve como un punto material "
                   "con toda la masa del cuerpo, sometido a la suma de las fuerzas exteriores, aplicadas donde sea.", Write(eq))
        O = LEFT * 6 + DOWN * 3.2
        g = 1.6
        vx, vy = 1.9, 3.4
        Tv = 2 * vy / g

        def cm(t):
            return O + np.array([vx * t, vy * t - g * t * t / 2, 0])
        tt = ValueTracker(0)

        def llave():
            t = tt.get_value()
            c = cm(t)
            a = 2.4 * t
            mango = Line(c + rot2([-0.4, 0, 0], a), c + rot2([1.1, 0, 0], a), color=TENUE, stroke_width=10)
            cabeza = Circle(radius=0.32, color=TENUE, stroke_width=8).move_to(c + rot2([-0.6, 0, 0], a))
            return VGroup(mango, cabeza, Cross(scale_factor=0.1, stroke_color=ORO, stroke_width=4).move_to(c))
        ll = always_redraw(llave)
        par = ParametricFunction(cm, t_range=[0, Tv, 0.02], color=ORO, stroke_width=2).set_stroke(opacity=0.6)
        suelo = Line(O + LEFT * 0.3, O + RIGHT * 13, color=TENUE)
        self.decir("Lancemos una llave inglesa girando. Su movimiento parece complicado, pero el centro de masas, la cruz "
                   "amarilla, describe exactamente una parábola, como una piedra.", Create(suelo), FadeIn(ll))
        with self.voz("La rotación no afecta al movimiento del centro de masas: sólo importan la masa total y las fuerzas "
                      "exteriores.") as d:
            self.play(tt.animate.set_value(Tv * 0.98), Create(par), run_time=max(d, 4), rate_func=linear)
        ll.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 38
    def s38(self):
        self.seccion(38, "Rotación de un sólido alrededor de un eje inmóvil")
        pasos = [
            (r"M_{z,i}=m_iv_iR_i=m_iR_i^2\,\omega", "Si el sólido gira alrededor de un eje fijo zeta, cada partícula describe "
             "una circunferencia de radio erre i con velocidad omega erre i. Su momento angular respecto del eje es eme i "
             "erre i cuadrado omega."),
            (r"M_z=\Big(\sum m_iR_i^2\Big)\,\omega=I\omega", "Sumando, el momento angular del cuerpo respecto del eje es i "
             "omega, donde i es el momento de inercia respecto del eje."),
            (r"\frac{\dd M_z}{\dd t}=N_z\ \Rightarrow\ I\beta=N_z", "Y como la derivada del momento angular es el momento de "
             "las fuerzas exteriores: i por beta igual a ene zeta. Es la ecuación fundamental de la dinámica de rotación."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=50)
        tabla = VGroup(
            X(r"\textbf{Traslación}", size=30, color=AZUL), X(r"\textbf{Rotación}", size=30, color=VERDE),
            M(r"m", size=36), M(r"I", size=36),
            M(r"\vb v", size=36), M(r"\omega", size=36),
            M(r"\vb F", size=36), M(r"N_z", size=36),
            M(r"m\vb w=\vb F", size=36), M(r"I\beta=N_z", size=36),
            M(r"\vb p=m\vb v", size=36), M(r"M_z=I\omega", size=36),
        ).arrange_in_grid(rows=6, cols=2, buff=(1.6, 0.25)).shift(DOWN * 1.4)
        self.decir("La analogía con la traslación es completa: el momento de inercia hace el papel de la masa, la "
                   "velocidad angular el de la velocidad, y el momento de la fuerza el de la fuerza. El momento de "
                   "inercia mide la inercia en la rotación.", FadeIn(tabla), run_time=2.5)
        self.limpiar()

        self.complemento()
        tit = T("Conservación del momento angular: la patinadora", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3 + DOWN * 0.6
        ang = ValueTracker(0)
        rr = ValueTracker(2.4)

        def figura():
            a = ang.get_value()
            r = rr.get_value()
            g = VGroup(Dot(C, radius=0.25, color=AZUL))
            for s in (1, -1):
                p = C + s * r * np.array([np.cos(a), 0.35 * np.sin(a), 0])
                g.add(Line(C, p, color=TENUE, stroke_width=4), Dot(p, radius=0.2, color=ORO))
            return g
        fig = always_redraw(figura)
        eje = DashedLine(C + DOWN * 1.6, C + UP * 1.6, color=TENUE)
        eqs = VGroup(M(r"N_z=0\ \Rightarrow\ I\omega=\text{const}", size=42),
                     M(r"I_1\omega_1=I_2\omega_2", size=46, color=ORO),
                     X(r"Al acercar las masas al eje, $I$ disminuye y $\omega$ aumenta.", size=30, ancho=6)
                     ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.4)
        self.decir("Como complemento, una consecuencia famosa. Si el momento exterior respecto del eje es nulo, i omega se "
                   "conserva. Una patinadora que gira con los brazos extendidos...", FadeIn(tit), Create(eje), FadeIn(fig),
                   Write(eqs[0]))
        self.play(ang.animate.set_value(2 * PI), run_time=3, rate_func=linear)
        with self.voz("...al recogerlos disminuye su momento de inercia y gira mucho más deprisa. La energía extra la "
                      "aporta el trabajo de sus músculos.") as d:
            a0 = ang.get_value()
            w1 = 2 * PI / 3
            # I ~ r^2 (masas en los extremos): omega ~ 1/r^2
            self.play(rr.animate.set_value(1.0), ang.animate.set_value(a0 + 2.0), Write(eqs[1]), FadeIn(eqs[2]), run_time=1.5)
            self.play(ang.animate.set_value(a0 + 2.0 + w1 * (2.4 / 1.0) ** 2 * max(d - 1.6, 1.5)),
                      run_time=max(d - 1.6, 1.5), rate_func=linear)
        fig.clear_updaters()
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 39
    def s39(self):
        self.seccion(39, "Momento de inercia")
        defi = M(r"I=\sum m_iR_i^2\ \longrightarrow\ I=\int R^2\,\dd m=\int\rho R^2\,\dd V", size=48).to_edge(UP, buff=0.9)
        self.decir("Para un cuerpo continuo, la suma se convierte en una integral: el momento de inercia es la integral de "
                   "erre cuadrado d eme, donde erre es la distancia al eje.", Write(defi))
        C = LEFT * 3.5 + DOWN * 1.0
        Rd = 2.0
        anillos = VGroup(*[Annulus(inner_radius=r, outer_radius=r + 0.2, color=interpolate_color(ManimColor(AZUL), ManimColor(VERDE), r / Rd),
                                   fill_opacity=0.6, stroke_width=0).move_to(C) for r in np.arange(0, Rd, 0.2)])
        pasos = VGroup(
            X(r"Anillo de radio $r$ y espesor $\dd r$: \ $\dd m=\dfrac{m}{\pi R^2}\,2\pi r\,\dd r$", size=30),
            M(r"I=\int_0^R r^2\,\frac{2m}{R^2}\,r\,\dd r=\frac{mR^2}{2}", size=42, color=ORO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.2 + UP * 0.4)
        self.decir("Ejemplo: un disco homogéneo respecto de su eje. Lo dividimos en anillos delgados. Cada anillo tiene "
                   "todos sus puntos a la misma distancia erre del eje.",
                   LaggedStart(*[FadeIn(a) for a in anillos], lag_ratio=0.08), FadeIn(pasos[0]), run_time=2.5)
        self.decir("Integrando desde cero hasta erre mayúscula obtenemos eme erre cuadrado medios.", Write(pasos[1]))
        self.limpiar()

        cuerpos = VGroup(
            VGroup(Circle(radius=0.7, color=AZUL, stroke_width=6), X(r"Aro: $mR^2$", size=28)),
            VGroup(Circle(radius=0.7, color=VERDE, fill_opacity=0.5), X(r"Disco/cilindro: $\tfrac12mR^2$", size=28)),
            VGroup(Circle(radius=0.7, color=LILA, fill_opacity=0.5).set_sheen(-0.4, DR), X(r"Esfera: $\tfrac25mR^2$", size=28)),
            VGroup(Line(LEFT * 0.9, RIGHT * 0.9, color=ORO, stroke_width=10), X(r"Varilla (centro): $\tfrac1{12}ml^2$", size=28)),
            VGroup(Line(LEFT * 0.9, RIGHT * 0.9, color=ROJO, stroke_width=10), X(r"Varilla (extremo): $\tfrac13ml^2$", size=28)),
        )
        for c in cuerpos:
            c.arrange(DOWN, buff=0.3)
        cuerpos.arrange(RIGHT, buff=0.45).shift(UP * 0.8)
        if cuerpos.width > 13.4:
            cuerpos.scale_to_fit_width(13.4)
        self.decir("Con integrales parecidas se obtienen los momentos de inercia de los cuerpos más comunes respecto de sus "
                   "ejes de simetría. Observen: a igual masa y radio, el aro tiene el mayor momento, porque toda su masa "
                   "está lejos del eje.", LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cuerpos], lag_ratio=0.25), run_time=3)
        st = VGroup(
            X(r"\textbf{Teorema de Steiner}: eje paralelo a uno que pasa por el centro de masas, a distancia $a$:", size=30, ancho=12),
            M(r"I=I_C+ma^2", size=52, color=ORO),
            X(r"Ejemplo: $\tfrac1{12}ml^2+m\left(\tfrac l2\right)^2=\tfrac13ml^2$.", size=30),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 2.2)
        self.decir("Y el teorema de Steiner: el momento respecto de cualquier eje es el momento respecto de un eje paralelo "
                   "por el centro de masas, más eme a cuadrado. Por ejemplo, la varilla respecto de su extremo: un doceavo "
                   "más un cuarto da un tercio de eme ele cuadrado.", FadeIn(st[0]), Write(st[1]), FadeIn(st[2]))
        self.limpiar()

    # ------------------------------------------------------------------ § 40
    def s40(self):
        self.seccion(40, "Concepto de tensor de inercia")
        tit = T("Una halterio inclinado que gira", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        c0 = LEFT * 3.3 + DOWN * 0.6
        e = 1.3
        th = np.radians(55)
        L = 1.8
        phi = ValueTracker(0)

        def dib():
            f = phi.get_value()
            a = np.array([np.sin(th) * np.cos(f), np.sin(th) * np.sin(f), np.cos(th)])
            z = np.array([0, 0, 1.0])
            Mv = z - a * np.dot(a, z)
            Mv = Mv / np.linalg.norm(Mv) * 1.6
            p1, p2 = L * a, -L * a
            g = VGroup(Line(P3(p1, e, c0), P3(p2, e, c0), color=TENUE, stroke_width=5),
                       Dot(P3(p1, e, c0), radius=0.2, color=AZUL), Dot(P3(p2, e, c0), radius=0.2, color=AZUL),
                       flecha(P3([0, 0, 0], e, c0), P3(Mv, e, c0), color=ORO, grosor=5))
            return g
        d = always_redraw(dib)
        eje = Line(P3([0, 0, -2.3], e, c0), P3([0, 0, 2.3], e, c0), color=TENUE, stroke_width=2)
        w = flecha(P3([0, 0, 0], e, c0), P3([0, 0, 2.0], e, c0), color=ROJO, grosor=5)
        lw = M(r"\vg\omega", color=ROJO).next_to(w.get_end(), LEFT, buff=0.1)
        ley = X(r"{\color[HTML]{F2C14E}$\vb M$} no es paralelo a {\color[HTML]{FF7043}$\vg\omega$}", size=32).move_to(RIGHT * 3.4 + UP * 2.0)
        self.decir("En general, el momento angular de un sólido no es paralelo a su velocidad angular. Un ejemplo: dos "
                   "masas unidas por una varilla inclinada respecto del eje de giro.",
                   FadeIn(tit), Create(eje), GrowArrow(w), FadeIn(lw), FadeIn(d), FadeIn(ley))
        with self.voz("El momento angular, en amarillo, es perpendicular a la varilla, y gira junto con ella alrededor del "
                      "eje. Como cambia de dirección, hace falta un momento de fuerzas para mantener la rotación: lo "
                      "ejercen los cojinetes, que soportan esfuerzos alternos. Por eso se equilibran las ruedas de los "
                      "coches.") as dd:
            self.play(phi.animate.set_value(3 * 2 * PI), run_time=dd, rate_func=linear)
        d.clear_updaters()
        self.limpiar()
        pasos = [
            (r"\vb M=\sum m_i[\vb r_i[\vg\omega\vb r_i]]=\sum m_i\big(r_i^2\vg\omega-\vb r_i(\vb r_i\vg\omega)\big)",
             "Calculemos en general. Con el doble producto vectorial, el momento angular resulta una expresión lineal en "
             "omega, pero que mezcla sus componentes."),
            (r"M_x=I_{xx}\omega_x+I_{xy}\omega_y+I_{xz}\omega_z\quad(\text{y análogas})",
             "Cada componente del momento depende de las tres componentes de omega. Los nueve coeficientes forman el tensor "
             "de inercia."),
            (r"I_{xx}=\sum m(y^2+z^2),\qquad I_{xy}=-\sum m\,xy=I_{yx}",
             "Los elementos diagonales son los momentos de inercia respecto de los ejes; los otros, cambiados de signo, "
             "los productos de inercia. El tensor es simétrico."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=40)
        self.limpiar()
        self.lista([
            (r"Todo tensor simétrico se diagonaliza: existen tres \textbf{ejes principales de inercia}, mutuamente "
             r"perpendiculares, con \textbf{momentos principales} $I_1,I_2,I_3$.",
             "Todo tensor simétrico puede diagonalizarse: en cada cuerpo hay tres ejes perpendiculares, los ejes "
             "principales de inercia, respecto de los cuales los productos de inercia se anulan."),
            (r"Si $\vg\omega$ va a lo largo de un eje principal, $\vb M=I\vg\omega$ es paralelo a $\vg\omega$ "
             r"(\textbf{ejes libres}: la rotación no exige momento exterior).",
             "Si el cuerpo gira alrededor de un eje principal, eme es paralelo a omega, y el giro se mantiene sin momento "
             "exterior. Por eso se llaman ejes libres. En los cuerpos con simetría, coinciden con los ejes de simetría."),
            (r"\emph{Complemento}: la rotación libre es estable alrededor de los ejes de $I$ máximo y mínimo, e inestable "
             r"alrededor del intermedio (efecto Dzhanibékov).",
             "Como complemento: la rotación libre es estable alrededor de los ejes de momento máximo y mínimo, pero "
             "inestable alrededor del intermedio. Es el efecto Dzhanibékov, que se observa lanzando una raqueta o un libro."),
        ], size=29, buff=0.3)
        self.limpiar()

    # ------------------------------------------------------------------ § 41-42
    def s41_42(self):
        self.seccion(41, "Energía cinética de un sólido en rotación")
        pasos = [
            (r"T=\sum\frac{m_iv_i^2}{2}=\sum\frac{m_iR_i^2\omega^2}{2}", "La energía cinética de un sólido que gira alrededor "
             "de un eje fijo es la suma de las de sus partículas, con ve i igual a omega erre i."),
            (r"T=\frac{I\omega^2}{2}", "Resulta i omega cuadrado medios: otra vez, el momento de inercia sustituye a la masa."),
            (r"T=\tfrac12\left(I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2\right)", "En general, usando los ejes principales, "
             "la energía es la suma de tres términos de este tipo."),
            (r"\dd A=N_z\,\dd\varphi", "Y el trabajo de las fuerzas exteriores al girar un ángulo d fi es el momento por d fi."),
        ]
        self.pasos(pasos, posicion=UP * 0.5, size=54)
        self.seccion(42, "Energía cinética de un sólido durante el movimiento plano")
        pasos = [
            (r"T=\frac{mv_C^2}{2}+\frac{I_C\omega^2}{2}", "En el movimiento plano, la energía cinética es la de traslación con "
             "la velocidad del centro de masas, más la de rotación alrededor de un eje por el centro de masas."),
        ]
        self.pasos(pasos, posicion=UP * 2.2, size=54)
        eqs = VGroup(
            M(r"mgh=\frac{mv^2}{2}+\frac{I_C}{2}\frac{v^2}{R^2}\ \Rightarrow\ v=\sqrt{\frac{2gh}{1+I_C/mR^2}}", size=40),
        ).next_to(ORIGIN, UP, buff=0.3)
        self.decir("Una aplicación: un cuerpo que rueda sin deslizar por un plano inclinado, partiendo del reposo. Al bajar "
                   "una altura hache, su energía potencial se reparte entre traslación y rotación, con omega igual a ve "
                   "sobre erre. Cuanto mayor es el momento de inercia, más energía se lleva la rotación y más lento baja.",
                   Write(eqs[0]))
        self.limpiar()
        self.add(T("Carrera: esfera, disco y aro", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9))
        # carrera
        a = np.radians(14)
        base_y = [1.0, -0.5, -2.0]
        nombres = [("Esfera", 2 / 5, LILA), ("Disco", 1 / 2, VERDE), ("Aro", 1.0, AZUL)]
        tt = ValueTracker(0)
        L = 7.5
        x0 = -6.4
        objs = VGroup()
        for (n, k, col), yb in zip(nombres, base_y):
            u = np.array([np.cos(a), -np.sin(a), 0])
            start = np.array([x0, yb + 0.6, 0])
            plano = Line(start + DOWN * 0.25 / np.cos(a), start + u * L + DOWN * 0.25 / np.cos(a), color=TENUE)
            acc = 1.0 / (1 + k)

            def f(n=n, k=k, col=col, start=start, u=u, acc=acc):
                s = min(0.5 * acc * tt.get_value() ** 2, L - 0.3)
                c = start + u * s + np.array([np.sin(a), np.cos(a), 0]) * 0.0
                ang = -s / 0.25
                g = VGroup(Circle(radius=0.25, color=col, fill_opacity=0.5 if k < 1 else 0, stroke_width=5 if k == 1 else 3).move_to(c),
                           Line(c, c + 0.25 * rot2([1, 0, 0], ang), color=TEXTO, stroke_width=2))
                return g
            cuerpo = always_redraw(f)
            lab = T(f"{n}: I = {'2/5' if k < 0.45 else '1/2' if k < 0.9 else '1'}·mR²", size=20, color=col).next_to(plano.get_end(), RIGHT, buff=0.3)
            objs.add(VGroup(plano, cuerpo, lab))
        tmax = np.sqrt(2 * (L - 0.3) / (1 / 1.4))
        with self.voz("Hagamos una carrera entre una esfera, un disco y un aro de la misma masa y radio. Gana la esfera, "
                      "después el disco, y el aro llega último. No importan ni la masa ni el radio: sólo cómo está "
                      "distribuida la masa.") as d:
            self.play(FadeIn(objs), run_time=0.8)
            self.play(tt.animate.set_value(tmax * 1.2), run_time=min(d - 1, 6), rate_func=linear)
        for o in objs:
            o[1].clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 43
    def s43(self):
        self.seccion(43, "Aplicación de las leyes de dinámica del sólido")
        self.lista([
            (r"$m\vb w_C=\sum\vb F^{\text{ext}}$ \quad (movimiento del centro de masas)",
             "Para resolver problemas de sólidos usamos dos ecuaciones vectoriales. La del centro de masas,"),
            (r"$\dfrac{\dd\vb M}{\dd t}=\sum\vb N^{\text{ext}}$ \quad (respecto de un punto fijo o del centro de masas); "
             r"en el movimiento plano: $I_C\beta=\sum N_C$",
             "y la de los momentos, tomados respecto de un punto fijo o respecto del centro de masas, aunque éste se "
             "acelere. En el movimiento plano se reduce a i ce beta igual al momento total respecto del centro de masas."),
            (r"\textbf{Equilibrio}: $\sum\vb F^{\text{ext}}=0$ \ y \ $\sum\vb N^{\text{ext}}=0$.",
             "En particular, un sólido está en equilibrio si la suma de las fuerzas y la suma de los momentos son nulas."),
        ], titulo="Las ecuaciones del sólido", inicio="Las ecuaciones del sólido.", size=31)
        self.limpiar()
        tit = T("Ejemplo: máquina de Atwood con polea masiva", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        pc = LEFT * 3.2 + UP * 1.3
        Rp = 0.7
        y = ValueTracker(0)

        def sist():
            yy = y.get_value()
            ang = -yy / Rp
            m1 = bloque(0.9, 1.0, ROJO, "m_1").move_to(pc + LEFT * Rp + DOWN * (2.4 + yy))
            m2 = bloque(0.8, 0.7, AZUL, "m_2").move_to(pc + RIGHT * Rp + DOWN * (2.4 - yy))
            pol = VGroup(Circle(radius=Rp, color=TEXTO, fill_opacity=0.15).move_to(pc),
                         Line(pc, pc + Rp * rot2([1, 0, 0], ang), color=TEXTO), Line(pc, pc + Rp * rot2([0, 1, 0], ang), color=TEXTO))
            return VGroup(pol, Line(pc + LEFT * Rp, m1.get_top(), color=TEXTO), Line(pc + RIGHT * Rp, m2.get_top(), color=TEXTO), m1, m2)
        s_ = always_redraw(sist)
        eqs = VGroup(
            M(r"m_1w=m_1g-T_1", size=38),
            M(r"m_2w=T_2-m_2g", size=38),
            M(r"I\beta=(T_1-T_2)R,\qquad w=\beta R", size=38),
            M(r"w=\frac{(m_1-m_2)\,g}{m_1+m_2+I/R^2}", size=46, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.2 + DOWN * 0.2)
        self.decir("Retomemos la máquina de Atwood, ahora con una polea de momento de inercia i. Para que la polea acelere su "
                   "giro, las tensiones a cada lado deben ser distintas.", FadeIn(tit), FadeIn(s_), Write(eqs[0]), Write(eqs[1]))
        self.decir("La ecuación de rotación de la polea es i beta igual a la diferencia de tensiones por el radio; y si el "
                   "hilo no desliza, doble ve es beta erre.", Write(eqs[2]))
        with self.voz("Resolviendo: la polea añade al denominador un término i sobre erre cuadrado, como si fuera una masa "
                      "adicional. Si i es despreciable, recuperamos el resultado del capítulo dos.") as d:
            self.play(Write(eqs[3]), run_time=1.2)
            self.play(y.animate.set_value(1.1), run_time=max(1, d - 1.4), rate_func=rate_functions.ease_in_quad)
        s_.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 44
    def s44(self):
        self.seccion(44, "Giroscopios")
        tit = T("Precesión de un giroscopio", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        c0 = LEFT * 3.0 + DOWN * 1.6
        e = 1.25
        th = np.radians(50)
        l = 2.2
        f = ValueTracker(0)

        def eje_dir(fi):
            return np.array([np.sin(th) * np.cos(fi), np.sin(th) * np.sin(fi), np.cos(th)])

        def dib():
            fi = f.get_value()
            a = eje_dir(fi)
            u1 = np.cross(a, [0, 0, 1])
            u1 /= np.linalg.norm(u1)
            u2 = np.cross(a, u1)
            c = l * a
            pts = [P3(c + 0.75 * (np.cos(s) * u1 + np.sin(s) * u2), e, c0) for s in np.linspace(0, 2 * PI, 50)]
            N = -u1 * 1.1
            return VGroup(
                Line(P3([0, 0, 0], e, c0), P3(1.25 * l * a, e, c0), color=TEXTO, stroke_width=4),
                Polygon(*pts, color=AZUL, fill_opacity=0.35, stroke_width=3),
                flecha(P3(1.25 * l * a, e, c0), P3(1.25 * l * a + 1.2 * a, e, c0), color=ORO, grosor=5),
                flecha(P3(c, e, c0), P3(c + N, e, c0), color=VERDE, grosor=4),
                flecha(P3(c, e, c0), P3(c + np.array([0, 0, -1.2]), e, c0), color=ROJO, grosor=4),
            )
        d = always_redraw(dib)
        soporte = VGroup(Line(P3([0, 0, 0], e, c0), P3([0, 0, -1.0], e, c0), color=TENUE, stroke_width=6),
                         Dot(P3([0, 0, 0], e, c0), color=TEXTO))
        cono = ParametricFunction(lambda s: P3(1.25 * l * eje_dir(s), e, c0), t_range=[0, 2 * PI, 0.05], color=TENUE, stroke_width=1.5).set_stroke(opacity=0.5)
        ley = VGroup(X(r"{\color[HTML]{F2C14E}$\vb M\approx I\vg\omega$} (a lo largo del eje)", size=28),
                     X(r"{\color[HTML]{FF7043}$m\vb g$} \quad {\color[HTML]{81C784}$\vb N=[\vb l\,m\vb g]$} (horizontal)", size=28),
                     M(r"\dd\vb M=\vb N\,\dd t", size=40),
                     M(r"\Omega=\frac{mgl}{I\omega}", size=48, color=ORO)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.3)
        self.decir("Un giroscopio es un sólido simétrico que gira muy deprisa alrededor de su eje de simetría. Su momento "
                   "angular es, prácticamente, i omega a lo largo del eje.",
                   FadeIn(tit), FadeIn(soporte), FadeIn(d), FadeIn(ley[0]))
        self.decir("Apoyémoslo en un extremo con el eje inclinado. La gravedad produce un momento horizontal, ene, "
                   "perpendicular al eje. Uno esperaría que el giroscopio cayera.", FadeIn(ley[1]))
        with self.voz("Pero el momento no cambia el módulo del momento angular, sino su dirección: en un tiempo d te, eme "
                      "cambia en ene d te, en dirección horizontal. El eje no cae: gira lentamente describiendo un cono. "
                      "Es la precesión, con velocidad angular omega mayúscula igual a eme ge ele sobre i omega.") as dd:
            self.play(Write(ley[2]), Create(cono), run_time=1.5)
            self.play(f.animate.set_value(2 * PI * 1.2), Write(ley[3]), run_time=max(dd - 1.6, 3), rate_func=linear)
        d.clear_updaters()
        self.limpiar()
        self.lista([
            (r"Cuanto mayor es $\omega$, más lenta es la precesión y más «rígida» la orientación del eje.",
             "Cuanto más rápido gira el giroscopio, más lenta es la precesión: el eje mantiene su orientación con gran "
             "firmeza."),
            (r"Si se fuerza un cambio de dirección del eje, aparecen \textbf{fuerzas giroscópicas} sobre los cojinetes.",
             "Si obligamos al eje a cambiar de dirección, el giroscopio reacciona con un momento sobre los cojinetes: son "
             "las fuerzas giroscópicas, importantes en turbinas, hélices y ruedas."),
            (r"Aplicaciones: giróscopo direccional, girocompás, estabilización de proyectiles que giran, navegación inercial.",
             "Aplicaciones: los instrumentos de navegación, el girocompás, y la estabilización de proyectiles que giran."),
            (r"\emph{Complemento}: superpuesta a la precesión hay una pequeña oscilación del eje, la \textbf{nutación}; "
             r"la estabilidad de una bicicleta se debe sobre todo a su geometría de dirección, no sólo al efecto giroscópico.",
             "Como complemento: sobre la precesión se superpone una oscilación pequeña del eje, la nutación. Y un mito "
             "frecuente: la estabilidad de una bicicleta en marcha no se debe sólo al efecto giroscópico de las ruedas; "
             "la geometría de la dirección es determinante."),
        ], titulo="Propiedades y aplicaciones", inicio="Propiedades y aplicaciones.", size=30)

    def final(self):
        self.resumen("Resumen del capítulo V", [
            r"6 grados de libertad; $\vb v=\vb v_0+[\vg\omega\vb r']$ con $\vg\omega$ independiente del polo; eje instantáneo.",
            r"$m\vb w_C=\sum\vb F^{\text{ext}}$; eje fijo: $M_z=I\omega$, $I\beta=N_z$.",
            r"$I=\int R^2\dd m$: aro $mR^2$, disco $\tfrac12mR^2$, esfera $\tfrac25mR^2$, varilla $\tfrac1{12}ml^2$; Steiner $I=I_C+ma^2$.",
            r"Tensor de inercia: $\vb M$ no siempre $\parallel\vg\omega$; ejes principales (libres).",
            r"$T=I\omega^2/2$; movimiento plano $T=mv_C^2/2+I_C\omega^2/2$; $\dd A=N_z\dd\varphi$.",
            r"Giroscopio: $\dd\vb M=\vb N\dd t$; precesión $\Omega=mgl/(I\omega)$.",
        ], ["Resumamos el capítulo cinco.",
            "El movimiento del sólido se descompone en traslación y rotación, y la velocidad angular es la misma para "
            "cualquier polo.",
            "El centro de masas obedece a las fuerzas exteriores, y la rotación alrededor de un eje fijo obedece a i "
            "beta igual al momento.",
            "El momento de inercia mide la distribución de la masa; en general es un tensor, y sólo en los ejes "
            "principales eme es paralelo a omega.",
            "La energía cinética se separa en traslación del centro de masas y rotación, y en el giroscopio el momento de "
            "las fuerzas produce precesión en lugar de caída."])
        self.cierre("En el próximo capítulo estudiaremos la interacción que gobierna los planetas: la gravitación universal.")
