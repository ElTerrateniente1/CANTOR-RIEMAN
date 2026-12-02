"""Capítulo V. Mecánica del sólido (§ 36 – § 44). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


_COLS_CAJA = ["#ff7043", "#f2c14e", "#81c784", "#4fc3f7", "#ce93d8", "#eceff1"]


def caja3d(R, dims=(2.4, 1.6, 0.6), centro=ORIGIN, escala=1.0, colores=_COLS_CAJA):
    """Paralelepípedo orientado por la matriz R, con caras ordenadas en profundidad."""
    datos = []
    h = np.array(dims, float) / 2
    for i in range(3):
        for k, sgn in enumerate((1, -1)):
            j, l = [a for a in range(3) if a != i]
            pts = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                v = np.zeros(3)
                v[i] = sgn * h[i]
                v[j] = a * h[j]
                v[l] = b * h[l]
                pts.append(R @ v)
            n = np.zeros(3)
            n[i] = sgn
            n = R @ n
            if a_camara(n)[2] > 1e-6:
                poly = Polygon(*[P3(q, escala, centro) for q in pts], fill_color=colores[2 * i + k],
                               fill_opacity=0.95, stroke_color=FONDO, stroke_width=3)
                datos.append((a_camara(R @ (n * h[i]))[2], poly))
    g = VGroup()
    for _, poly in sorted(datos, key=lambda d: d[0]):
        g.add(poly)
    return g


def _skew(w):
    return np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])


def simular_euler(dims=(2.4, 1.6, 0.6), w0=(0.25, 3.0, 0.25), tmax=13.0, dt=0.004):
    """Integra las ecuaciones de Euler del sólido libre y devuelve (tiempos, matrices R)."""
    Lx, Ly, Lz = dims
    I = np.array([Ly ** 2 + Lz ** 2, Lx ** 2 + Lz ** 2, Lx ** 2 + Ly ** 2]) / 12.0

    def deriv(state):
        w = state[:3]
        R = state[3:].reshape(3, 3)
        dw = np.array([(I[1] - I[2]) * w[1] * w[2] / I[0],
                       (I[2] - I[0]) * w[2] * w[0] / I[1],
                       (I[0] - I[1]) * w[0] * w[1] / I[2]])
        return np.concatenate([dw, (_skew(R @ w) @ R).ravel()])
    s = np.concatenate([np.array(w0, float), np.eye(3).ravel()])
    ts, Rs = [0.0], [np.eye(3)]
    t = 0.0
    while t < tmax:
        k1 = deriv(s)
        k2 = deriv(s + dt / 2 * k1)
        k3 = deriv(s + dt / 2 * k2)
        k4 = deriv(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        R = s[3:].reshape(3, 3)
        u, _, vt = np.linalg.svd(R)
        R = u @ vt
        s[3:] = R.ravel()
        t += dt
        ts.append(t)
        Rs.append(R.copy())
    return np.array(ts), Rs


class Cap05Solido(LeccionPro):
    CAP = "V"
    TITULO_CAP = "Mecánica del sólido"

    def construct(self):
        self.portada(
            "V", "Mecánica del sólido",
            ["§ 36. Movimiento de un sólido", "§ 37. Movimiento del centro de masas",
             "§ 38. Rotación alrededor de un eje inmóvil", "§ 39. Momento de inercia",
             "§ 40. Concepto de tensor de inercia", "§ 41. Energía cinética de un sólido en rotación",
             "§ 42. Energía cinética durante el movimiento plano",
             "§ 43. Aplicación de las leyes de dinámica del sólido", "§ 44. Giroscopios"],
            ["Capítulo cinco: la mecánica del sólido rígido.",
             "Aquí aplicamos todo lo anterior a cuerpos extensos. Y van a pasar dos cosas interesantes. La primera es "
             "que todo el capítulo se reduce a dos ecuaciones vectoriales, que ya conocemos.",
             "La segunda es que la masa, que en el punto material era un simple número, se convierte aquí en un objeto "
             "mucho más rico: el tensor de inercia. Y con él aparecen fenómenos que no tienen análogo en el punto "
             "material, como la precesión del giroscopio o el vuelco de un cuerpo que gira."])
        self.mapa(
            [("Cinemática", ["traslación + rotación", "eje instantáneo"], AZUL),
             ("Dos ecuaciones", [r"$m\vb w_C=\sum\vb F$", r"$\dd\vb M/\dd t=\sum\vb N$"], ORO),
             ("Inercia", [r"$I=\int R^2\dd m$", "Steiner", "tensor y ejes principales"], VERDE),
             ("Energía", [r"$T=\frac{mv_C^2}{2}+\frac{I_C\omega^2}{2}$"], ROSA),
             ("Giroscopios", ["precesión", "nutación"], LILA)],
            ["El recorrido es éste.",
             "Primero la cinemática del sólido, después las dos ecuaciones que lo gobiernan todo, y a continuación el "
             "momento de inercia, que es la novedad conceptual del capítulo.",
             "Luego la energía cinética y, para terminar, los giroscopios, donde la intuición falla espectacularmente."])
        self.s36()
        self.s37()
        self.s38()
        self.s39()
        self.s40()
        self.s41_42()
        self.s43()
        self.s44()
        self.final()

    # ================================================================== § 36
    def s36(self):
        self.seccion(36, "Movimiento de un sólido")
        self.titulo("Teorema de Chasles")
        pasos = [(r"\vb r_A=\vb r_O+\vb r'_{A}",
                  "Elijamos un punto cualquiera del cuerpo, el polo O. La posición de otro punto A es la del polo más "
                  "el vector que los une."),
                 (r"\vb v_A=\vb v_O+[\vg\omega\,\vb r'_A]",
                  "Como el cuerpo es rígido, el vector que une los dos puntos sólo puede girar, nunca cambiar de "
                  "longitud. Su derivada es, por tanto, omega vectorial ese vector, como vimos en el capítulo uno."),
                 (r"\text{Todo movimiento}=\text{traslación del polo}+\text{rotación alrededor de él}",
                  "Es el teorema de Chasles: cualquier movimiento de un sólido se descompone en una traslación, la del "
                  "polo, y una rotación alrededor de un eje que pasa por el polo.")]
        self.cadena(pasos, size=36, centro_y=1.2)
        clave = marco(VGroup(
            T("Un detalle que no es un detalle", size=28, color=CIAN, bold=True),
            X(r"La velocidad de traslación $\vb v_O$ \emph{depende} del polo que se elija. Pero la velocidad angular "
              r"$\vg\omega$ \textbf{no}: es la misma para todos los polos.", size=28, ancho=10.5),
            M(r"\vb v_A=\vb v_O+[\vg\omega\vb r'_A]=\vb v_{O'}+[\vg\omega'\vb r''_A]\ \Rightarrow\ \vg\omega=\vg\omega'",
              size=30, color=CIAN),
            X(r"Por eso $\vg\omega$ es una propiedad del \emph{movimiento del cuerpo entero}, no de un punto. Hablar de "
              r"«la» velocidad angular tiene sentido; hablar de «la» velocidad, no.", size=27, ancho=10.5),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        clave.move_to([0, -1.6, 0])
        self.decir("Y aquí un detalle que no es un detalle. La velocidad del polo depende de qué polo elijamos. Pero "
                   "la velocidad angular no: escribiendo la velocidad de un mismo punto con dos polos distintos y "
                   "restando, se obtiene que las dos velocidades angulares coinciden. Omega es una propiedad del "
                   "cuerpo entero, no de un punto. Por eso tiene sentido hablar de la velocidad angular de una rueda, "
                   "pero no de su velocidad a secas.", FadeIn(clave), run_time=4)
        self.limpiar()
        self.titulo("Movimiento plano y eje instantáneo")
        R = 1.3
        y0 = -1.4
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(UP * (y0 - R))
        xr = ValueTracker(-4.8)

        def rueda():
            xc = xr.get_value()
            c = np.array([xc, y0, 0])
            phi = -(xc + 4.8) / R
            g = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.08, stroke_width=3).move_to(c))
            for k in range(4):
                g.add(Line(c, c + R * rot2([1, 0, 0], phi + k * PI / 2), color=AZUL, stroke_width=1.5))
            g.add(Dot(c + R * rot2([0, -1, 0], phi), radius=0.1, color=ORO))
            return g
        rd = always_redraw(rueda)

        def punto():
            return np.array([xr.get_value(), y0, 0]) + R * rot2([0, -1, 0], -(xr.get_value() + 4.8) / R)
        traza = TracedPath(punto, stroke_color=ORO, stroke_width=3)
        self.decir("En el movimiento plano todos los puntos se mueven en planos paralelos. Entonces, en cada instante, "
                   "el movimiento equivale a una rotación pura alrededor de un eje: el eje instantáneo de rotación, "
                   "cuyos puntos están momentáneamente en reposo.", Create(suelo), FadeIn(rd))
        self.add(traza)
        with self.voz("En una rueda que rueda sin deslizar, ese eje pasa por el punto de contacto. Por eso la "
                      "velocidad de cualquier punto es simplemente omega por su distancia al contacto.") as d:
            self.play(xr.animate.set_value(-4.8 + 2 * PI * R), run_time=max(d, 4), rate_func=linear)
        rd.clear_updaters()
        traza.clear_updaters()
        c = np.array([xr.get_value(), y0, 0])
        P0 = c + DOWN * R
        vel = VGroup()
        for a in (PI / 2, PI / 4, 0, -PI / 4, 3 * PI / 4, PI):
            p = c + R * np.array([np.cos(a), np.sin(a), 0])
            vel.add(flecha(p, p + rot2(p - P0, -PI / 2) * 0.58, color=VERDE, grosor=4))
        eje = Dot(P0, radius=0.11, color=ROJO)
        txt = VGroup(X(r"$\vb v=[\vg\omega\,\vb r_P]$ con $\vb r_P$ medido desde el {\color[HTML]{FF7043}eje "
                       r"instantáneo}", size=27, ancho=4.9),
                     M(r"v_{\text{contacto}}=0,\quad v_C=\omega R,\quad v_{\text{cima}}=2\omega R", size=27, color=ORO),
                     X(r"El eje instantáneo \emph{cambia} de punto a cada instante: no es un eje material.",
                       size=27, ancho=4.9, color=CIAN))
        txt.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.0, 1.9, 0])
        self.decir("Las velocidades crecen linealmente con la distancia al punto de contacto: cero abajo, omega erre "
                   "en el centro, el doble en lo alto. Y conviene recordar que el eje instantáneo va cambiando de "
                   "punto material a cada instante: no es un eje físico, es una construcción geométrica.",
                   FadeIn(eje), LaggedStart(*[GrowArrow(v) for v in vel], lag_ratio=0.12), FadeIn(txt), run_time=3.5)
        self.limpiar()

    # ================================================================== § 37
    def s37(self):
        self.seccion(37, "Movimiento del centro de masas de un sólido")
        eq = resultado(r"m\,\vb w_C=\sum\vb F^{\text{ext}}", size=56)
        eq.move_to([0, 2.5, 0])
        self.decir("La primera de las dos ecuaciones ya la demostramos en el capítulo tres, y vale para cualquier "
                   "sistema de partículas, rígido o no: el centro de masas se mueve como un punto material con toda "
                   "la masa, sometido a la resultante de las fuerzas exteriores. No importa dónde estén aplicadas.",
                   FadeIn(eq), run_time=3)
        g = 1.65
        vx, vy = 1.95, 3.3
        Tv = 2 * vy / g
        O = LEFT * 6.1 + DOWN * 2.9

        def cm(t):
            return O + np.array([vx * t, vy * t - g * t * t / 2, 0])
        tt = ValueTracker(0)

        def llave():
            t = tt.get_value()
            c = cm(t)
            a = 2.6 * t
            mango = Line(c + rot2([-0.45, 0, 0], a), c + rot2([1.2, 0, 0], a), color=TENUE, stroke_width=10)
            cabeza = Circle(radius=0.3, color=TENUE, stroke_width=8).move_to(c + rot2([-0.68, 0, 0], a))
            return VGroup(mango, cabeza, Cross(scale_factor=0.11, stroke_color=ORO, stroke_width=4).move_to(c))
        ll = always_redraw(llave)
        par = ParametricFunction(cm, t_range=[0, Tv, 0.02], color=ORO, stroke_width=2).set_stroke(opacity=0.6)
        suelo = Line(O + LEFT * 0.3, O + RIGHT * 13, color=TENUE)
        self.decir("Lancemos una llave inglesa girando. Su movimiento parece complicadísimo: ningún punto describe "
                   "una parábola.", Create(suelo), FadeIn(ll))
        with self.voz("Pero la cruz dorada, el centro de masas, describe una parábola perfecta. La rotación no afecta "
                      "en absoluto a su movimiento. Ésta es la razón de que podamos tratar la Tierra o una pelota como "
                      "puntos materiales en muchos problemas.") as d:
            self.play(tt.animate.set_value(Tv * 0.98), Create(par), run_time=max(d, 4.5), rate_func=linear)
        ll.clear_updaters()
        self.limpiar()

    # ================================================================== § 38
    def s38(self):
        self.seccion(38, "Rotación de un sólido alrededor de un eje inmóvil")
        pasos = [(r"M_{z,i}=m_i v_i R_i=m_i R_i^2\,\omega",
                  "Si el cuerpo gira alrededor de un eje fijo, cada partícula describe una circunferencia de radio "
                  "erre i con velocidad omega erre i. Su momento angular respecto del eje es el producto de la "
                  "cantidad de movimiento por el brazo."),
                 (r"M_z=\Big(\sum_i m_iR_i^2\Big)\,\omega\equiv I\,\omega",
                  "Al sumar, omega sale factor común porque es la misma para todas las partículas. Lo que queda entre "
                  "paréntesis depende sólo de la geometría del cuerpo y del eje: es el momento de inercia."),
                 (r"\frac{\dd M_z}{\dd t}=N_z\quad\Longrightarrow\quad I\,\beta=N_z",
                  "Y sustituyendo en la ecuación de los momentos, obtenemos la ecuación fundamental de la dinámica de "
                  "rotación con eje fijo.")]
        self.cadena(pasos, size=38, centro_y=1.1)
        t = tabla([[r"$m$", r"$I$"], [r"$\vb v$", r"$\omega$"], [r"$\vb F$", r"$N_z$"],
                   [r"$m\vb w=\vb F$", r"$I\beta=N_z$"], [r"$\vb p=m\vb v$", r"$M_z=I\omega$"],
                   [r"$T=\frac{mv^2}{2}$", r"$T=\frac{I\omega^2}{2}$"]],
                  cabeceras=["Traslación", "Rotación"], colores=[AZUL, VERDE], size=28)
        ajustar(t, ancho=7.0, alto=3.6, centro=np.array([0, -1.8, 0]))
        self.decir("La analogía con la traslación es completa, y conviene memorizar esta tabla: el momento de inercia "
                   "hace el papel de la masa, la velocidad angular el de la velocidad, el momento de la fuerza el de "
                   "la fuerza. El momento de inercia es, literalmente, la medida de la inercia frente a la rotación.",
                   FadeIn(t), run_time=3.5)
        self.limpiar()
        self.complemento()
        self.titulo("La patinadora, y de dónde sale la energía")
        C = LEFT * 3.2 + DOWN * 0.5
        ang = ValueTracker(0)
        rr = ValueTracker(2.3)

        def figura():
            a = ang.get_value()
            r = rr.get_value()
            g = VGroup(Dot(C, radius=0.24, color=AZUL))
            for s_ in (1, -1):
                p = C + s_ * r * np.array([np.cos(a), 0.35 * np.sin(a), 0])
                g.add(Line(C, p, color=TENUE, stroke_width=4), Dot(p, radius=0.19, color=ORO))
            return g
        fig = always_redraw(figura)
        eje = DashedLine(C + DOWN * 1.6, C + UP * 1.6, color=TENUE)
        eqs = VGroup(M(r"N_z=0\ \Rightarrow\ I\omega=\text{const}", size=36),
                     M(r"I_1\omega_1=I_2\omega_2", size=40, color=ORO),
                     X(r"Al recoger los brazos, $I$ disminuye y $\omega$ aumenta en la misma proporción.",
                       size=27, ancho=5.0))
        eqs.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.9, 1.6, 0])
        self.decir("El ejemplo clásico: si el momento externo respecto del eje es nulo, i por omega se conserva. La "
                   "patinadora que recoge los brazos disminuye su momento de inercia y gira mucho más deprisa.",
                   Create(eje), FadeIn(fig), FadeIn(eqs[:2]))
        self.play(ang.animate.set_value(2 * PI), run_time=2.8, rate_func=linear)
        a0 = ang.get_value()
        w1 = 2 * PI / 3
        with self.voz("Observa el cambio.") as d:
            self.play(rr.animate.set_value(0.95), ang.animate.set_value(a0 + 2.0), FadeIn(eqs[2]), run_time=1.4)
            self.play(ang.animate.set_value(a0 + 2.0 + w1 * (2.3 / 0.95) ** 2 * max(d - 1.6, 1.6)),
                      run_time=max(d - 1.6, 1.6), rate_func=linear)
        fig.clear_updaters()
        ener = marco(VGroup(
            X(r"Pero la energía cinética \textbf{no} se conserva: $T=\dfrac{M_z^2}{2I}$ \emph{aumenta} al disminuir $I$.",
              size=28, ancho=5.0),
            X(r"¿De dónde sale? Del \textbf{trabajo de sus músculos}: para acercar los brazos al eje hay que vencer la "
              r"fuerza centrífuga, y eso cuesta trabajo. No hay ninguna violación: hay un aporte externo de energía "
              r"con momento \emph{nulo} respecto del eje.", size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        ener.move_to([3.9, -1.7, 0])
        self.decir("Y ahora la pregunta que casi nunca se hace: ¿se conserva también la energía? No. Escribiendo la "
                   "energía cinética como eme zeta cuadrado sobre dos i, se ve que aumenta cuando i disminuye. La "
                   "energía extra sale del trabajo de los músculos de la patinadora, que tiene que vencer la fuerza "
                   "centrífuga para acercar los brazos al eje. No hay ninguna violación: hay un aporte externo de "
                   "energía cuyo momento respecto del eje es nulo.", FadeIn(ener), run_time=4)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 39
    def s39(self):
        self.seccion(39, "Momento de inercia")
        self.titulo("Definición y cálculo")
        defi = M(r"I=\sum_i m_iR_i^2\ \longrightarrow\ I=\int R^2\,\dd m=\int\rho\,R^2\,\dd V", size=44)
        defi.move_to([0, 2.3, 0])
        self.decir("Para un cuerpo continuo, la suma se convierte en integral: erre cuadrado d eme, donde erre es "
                   "siempre la distancia al eje, no al origen. Es el error de cálculo más común del capítulo.",
                   Write(defi))
        C = LEFT * 3.6 + DOWN * 1.2
        Rd = 1.9
        anillos = VGroup(*[Annulus(inner_radius=r, outer_radius=r + 0.19,
                                   color=interpolate_color(ManimColor(AZUL), ManimColor(VERDE), r / Rd),
                                   fill_opacity=0.65, stroke_width=0).move_to(C) for r in np.arange(0, Rd, 0.19)])
        pasos = [(r"\dd m=\sigma\,\dd S=\frac{m}{\pi R^2}\,2\pi r\,\dd r",
                  "Calculemos el de un disco respecto de su eje. Lo dividimos en anillos delgados, porque todos los "
                  "puntos de un anillo están a la misma distancia del eje. La masa de un anillo es la densidad "
                  "superficial por su área."),
                 (r"I=\int_0^R r^2\,\frac{2m}{R^2}\,r\,\dd r=\frac{2m}{R^2}\cdot\frac{R^4}{4}",
                  "Sustituimos en la integral y operamos."),
                 (r"I_{\text{disco}}=\frac{mR^2}{2}",
                  "Resultado: eme erre cuadrado medios. Fíjate en que es menor que eme erre cuadrado, porque buena "
                  "parte de la masa está más cerca del eje que el borde.")]
        self.play(LaggedStart(*[FadeIn(a) for a in anillos], lag_ratio=0.06), run_time=2)
        self.cadena(pasos, size=32, x=3.6, ancho=6.8, centro_y=-0.6)
        self.limpiar()
        self.titulo("Los que hay que saberse")
        cuerpos = VGroup(
            VGroup(Circle(radius=0.6, color=AZUL, stroke_width=7), X(r"Aro\\ $mR^2$", size=26)),
            VGroup(Circle(radius=0.6, color=VERDE, fill_opacity=0.5), X(r"Disco, cilindro\\ $\tfrac12mR^2$", size=26)),
            VGroup(VGroup(Circle(radius=0.6, color=LILA, fill_opacity=0.45),
                          Arc(radius=0.6, start_angle=PI * 0.2, angle=PI * 0.6, color=LILA, stroke_width=1.5)),
                   X(r"Esfera maciza\\ $\tfrac25mR^2$", size=26)),
            VGroup(Line(LEFT * 0.75, RIGHT * 0.75, color=ORO, stroke_width=10), X(r"Varilla, centro\\ $\tfrac1{12}ml^2$", size=26)),
            VGroup(Line(LEFT * 0.75, RIGHT * 0.75, color=ROJO, stroke_width=10), X(r"Varilla, extremo\\ $\tfrac13ml^2$", size=26)),
        )
        for c in cuerpos:
            c.arrange(DOWN, buff=0.3)
        cuerpos.arrange(RIGHT, buff=0.5).move_to([0, 1.4, 0])
        ajustar(cuerpos, ancho=13.0, alto=3.0, centro=np.array([0, 1.4, 0]))
        self.decir("Éstos son los que conviene tener memorizados. A igual masa y radio, el aro tiene el mayor momento "
                   "de inercia, porque toda su masa está a la distancia máxima; la esfera, el menor, porque gran parte "
                   "de su masa está cerca del eje. El momento de inercia no mide cuánta masa hay, sino dónde está.",
                   LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cuerpos], lag_ratio=0.22), run_time=3.5)
        pasos = [(r"I=\int R^2\dd m=\int\left|\vb R_C+\vb a\right|^2\dd m",
                  "Y un teorema que ahorra muchísimas integrales. Tomemos un eje paralelo a otro que pasa por el "
                  "centro de masas, separados una distancia a. La distancia de cada punto al nuevo eje es la suma "
                  "vectorial de dos vectores."),
                 (r"=\int R_C^2\,\dd m+2\vb a\!\int\!\vb R_C\,\dd m+a^2\!\int\!\dd m",
                  "Desarrollamos el cuadrado y separamos en tres integrales."),
                 (r"\int\vb R_C\,\dd m=0\ \ \text{(definición de centro de masas)}",
                  "La integral del medio es nula, precisamente por la definición de centro de masas. Ésta es la razón "
                  "de que el teorema exija que el eje de referencia pase por él."),
                 (r"\boxed{\,I=I_C+ma^2\,}",
                  "Queda el teorema de Steiner. Y de paso demuestra que, entre todos los ejes paralelos, el que pasa "
                  "por el centro de masas es el de momento de inercia mínimo.")]
        self.cadena(pasos, size=32, centro_y=-1.6, ancho=12.0)
        self.limpiar()
        self.complemento()
        ej = VGroup(X(r"Comprobación con la varilla:", size=30),
                    M(r"I_{\text{extremo}}=I_C+m\left(\frac l2\right)^2=\frac{ml^2}{12}+\frac{ml^2}{4}=\frac{ml^2}{3}\ \checkmark",
                      size=40, color=VERDE),
                    X(r"\textbf{Teorema de los ejes perpendiculares} (sólo para cuerpos \emph{planos}):", size=30),
                    M(r"I_z=I_x+I_y", size=40, color=CIAN),
                    X(r"Ejemplo: para un disco, $I_z=\tfrac12mR^2$ y por simetría $I_x=I_y$, luego un diámetro da "
                      r"$I_x=\tfrac14mR^2$, sin integrar nada.", size=28, ancho=10.5))
        ej.arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
        self.decir("Comprobémoslo con la varilla: un doceavo más un cuarto da un tercio, exactamente el valor "
                   "tabulado. Y como complemento, para cuerpos planos existe otro teorema: el momento respecto del eje "
                   "perpendicular al plano es la suma de los momentos respecto de dos ejes del plano. Con él, el "
                   "momento de un disco respecto de un diámetro sale en una línea, sin integrar.", FadeIn(ej), run_time=4)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 40
    def s40(self):
        self.seccion(40, "Concepto de tensor de inercia")
        self.titulo("Cuando M no es paralelo a ω")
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
            Mv = Mv / np.linalg.norm(Mv) * 1.7
            p1, p2 = L * a, -L * a
            return VGroup(Line(P3(p1, e, c0), P3(p2, e, c0), color=TENUE, stroke_width=5),
                          Dot(P3(p1, e, c0), radius=0.2, color=AZUL), Dot(P3(p2, e, c0), radius=0.2, color=AZUL),
                          flecha(P3(np.zeros(3), e, c0), P3(Mv, e, c0), color=ORO, grosor=5))
        d = always_redraw(dib)
        eje = Line(P3([0, 0, -2.3], e, c0), P3([0, 0, 2.3], e, c0), color=TENUE, stroke_width=2)
        w = flecha(P3(np.zeros(3), e, c0), P3([0, 0, 2.0], e, c0), color=ROJO, grosor=5)
        lw = M(r"\vg\omega", size=30, color=ROJO).next_to(w.get_end(), LEFT, buff=0.1)
        txt = VGroup(
            X(r"Dos masas unidas por una varilla \emph{inclinada} respecto del eje de giro.", size=27, ancho=5.0),
            X(r"{\color[HTML]{F2C14E}$\vb M$} resulta perpendicular a la varilla, \textbf{no} paralelo a "
              r"{\color[HTML]{FF7043}$\vg\omega$}.", size=27, ancho=5.0),
            X(r"Al girar, $\vb M$ cambia de dirección $\Rightarrow$ hace falta un momento de fuerzas para mantener la "
              r"rotación. Lo ejercen los cojinetes, con esfuerzos \emph{alternos}.", size=27, ancho=5.0, color=CIAN),
            X(r"Por eso se equilibran las ruedas de los coches: para que $\vb M$ sea paralelo a $\vg\omega$ y los "
              r"cojinetes no sufran.", size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.9, 0.3, 0])
        self.decir("Hasta ahora hemos supuesto que el momento angular es paralelo a la velocidad angular. En general, "
                   "es falso. Mira este halterio con la varilla inclinada respecto del eje de giro.",
                   Create(eje), GrowArrow(w), FadeIn(lw), FadeIn(d), FadeIn(txt[:2]))
        with self.voz("El momento angular, en dorado, resulta perpendicular a la varilla, no paralelo al eje. Y al "
                      "girar el conjunto, ese vector cambia de dirección constantemente. Como su derivada no es nula, "
                      "hace falta un momento de fuerzas para mantener la rotación, y lo ejercen los cojinetes, que "
                      "sufren esfuerzos alternos. Por eso hay que equilibrar las ruedas de un coche: para que el "
                      "momento angular sea paralelo al eje y los cojinetes no vibren.") as dd:
            self.play(FadeIn(txt[2:]), run_time=1.5)
            self.play(phi.animate.set_value(3 * 2 * PI), run_time=max(dd - 1.8, 6), rate_func=linear)
        d.clear_updaters()
        self.limpiar()
        pasos = [(r"\vb M=\sum m_i[\vb r_i[\vg\omega\,\vb r_i]]",
                  "Calculémoslo en general. El momento angular de cada partícula es erre vectorial eme ve, con ve "
                  "igual a omega vectorial erre."),
                 (r"=\sum m_i\left(r_i^2\,\vg\omega-\vb r_i(\vb r_i\vg\omega)\right)",
                  "Usando la identidad del doble producto vectorial. El primer término es paralelo a omega; el "
                  "segundo, no."),
                 (r"M_x=I_{xx}\omega_x+I_{xy}\omega_y+I_{xz}\omega_z\quad(\text{y análogas})",
                  "Escribiéndolo en componentes, cada componente del momento angular depende de las tres componentes "
                  "de la velocidad angular. Hacen falta nueve coeficientes."),
                 (r"I_{xx}=\sum m(y^2+z^2),\qquad I_{xy}=-\sum m\,xy=I_{yx}",
                  "Los elementos diagonales son los momentos de inercia respecto de los ejes; los de fuera, cambiados "
                  "de signo, se llaman productos de inercia. El conjunto es el tensor de inercia, y es simétrico."),
                 (r"\vb M=\hat I\,\vg\omega",
                  "Así que la relación entre momento angular y velocidad angular no es una multiplicación por un "
                  "número, sino la acción de un tensor. La masa escalar del punto material se ha convertido aquí en "
                  "un objeto con seis componentes independientes.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()
        self.titulo("Ejes principales y elipsoide de inercia")
        c0 = LEFT * 3.4 + DOWN * 0.5
        ang = ValueTracker(0)

        def elip():
            R = rot([0.3, 1.0, 0.25], ang.get_value())
            g = elipsoide((1.9, 1.3, 0.95), R=R, escala=1.0, centro=c0, color=LILA, nu=11, nv=20, grosor=1.6)
            for i, (col, lon) in enumerate(zip([ROJO, VERDE, AZUL], [1.9, 1.3, 0.95])):
                v = np.zeros(3)
                v[i] = lon * 1.25
                g.add(flecha3d(-R @ v, R @ v, 1.0, c0, color=col, grosor=4))
            return g
        el = always_redraw(elip)
        txt = VGroup(
            X(r"Todo tensor simétrico se puede \textbf{diagonalizar}: en cada cuerpo existen tres direcciones "
              r"mutuamente perpendiculares, los \textbf{ejes principales de inercia}, en las que los productos de "
              r"inercia se anulan.", size=27, ancho=5.1),
            M(r"\vb M=I_1\omega_1\vb e_1+I_2\omega_2\vb e_2+I_3\omega_3\vb e_3", size=30),
            X(r"Si $\vg\omega$ va a lo largo de un eje principal, entonces $\vb M=I\vg\omega$ \emph{sí} es paralelo a "
              r"$\vg\omega$: son los \textbf{ejes libres}, el cuerpo gira sin necesidad de momento exterior.",
              size=27, ancho=5.1, color=VERDE),
            X(r"En cuerpos con simetría coinciden con los ejes de simetría.", size=27, ancho=5.1, color=TENUE),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.9, 0.2, 0])
        self.decir("Pero el tensor de inercia es simétrico, y todo tensor simétrico se puede diagonalizar. Es decir: "
                   "en cada cuerpo existen tres direcciones perpendiculares entre sí, los ejes principales de inercia, "
                   "en las que los productos de inercia se anulan.", FadeIn(el), FadeIn(txt[:2]), run_time=2.5)
        with self.voz("Si el cuerpo gira alrededor de uno de esos ejes, el momento angular sí es paralelo a la "
                      "velocidad angular, y la rotación se mantiene sola, sin momento exterior. Por eso se llaman ejes "
                      "libres. El elipsoide que ves representa el tensor: sus tres semiejes son las tres direcciones "
                      "principales.") as d:
            self.play(FadeIn(txt[2:]), run_time=1.2)
            self.play(ang.animate.set_value(2 * PI), run_time=max(d - 1.4, 5), rate_func=linear)
        el.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("Ecuaciones de Euler y el teorema de la raqueta")
        eqs = VGroup(M(r"I_1\dot\omega_1=(I_2-I_3)\,\omega_2\omega_3", size=34),
                     M(r"I_2\dot\omega_2=(I_3-I_1)\,\omega_3\omega_1", size=34),
                     M(r"I_3\dot\omega_3=(I_1-I_2)\,\omega_1\omega_2", size=34))
        eqs.arrange(DOWN, buff=0.22).move_to([3.9, 1.5, 0])
        anal = VGroup(
            X(r"Sólido \emph{libre}, en los ejes principales. Analizando la estabilidad de una rotación casi pura "
              r"alrededor de cada eje, con $I_1<I_2<I_3$:", size=26, ancho=5.1),
            X(r"Ejes de $I$ \textbf{máximo} y \textbf{mínimo}: perturbación \emph{oscilante} $\Rightarrow$ "
              r"\textbf{estables}.", size=26, ancho=5.1, color=VERDE),
            X(r"Eje \textbf{intermedio}: perturbación con crecimiento \emph{exponencial} $\Rightarrow$ "
              r"\textbf{inestable}.", size=26, ancho=5.1, color=ROJO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.9, -1.6, 0])
        ts, Rs = simular_euler(tmax=13.0)
        c0 = LEFT * 3.4 + DOWN * 0.4
        tt = ValueTracker(0)

        def caja_anim():
            i = int(np.clip(np.searchsorted(ts, tt.get_value()), 0, len(Rs) - 1))
            return caja3d(Rs[i], (2.4, 1.6, 0.6), centro=c0, escala=1.15)
        cj = always_redraw(caja_anim)
        self.decir("Y como complemento, uno de los resultados más bonitos de la mecánica. Para un sólido libre, "
                   "escritas en los ejes principales, las ecuaciones del movimiento son las ecuaciones de Euler.",
                   FadeIn(eqs), FadeIn(cj), run_time=2.5)
        self.decir("Si estudiamos la estabilidad de una rotación casi pura alrededor de cada eje, sale un resultado "
                   "sorprendente: alrededor de los ejes de momento máximo y mínimo la rotación es estable, pero "
                   "alrededor del eje intermedio la perturbación crece exponencialmente.", FadeIn(anal), run_time=3.5)
        with self.voz("Aquí tienes la integración numérica de esas ecuaciones para un cuerpo con forma de libro, "
                      "lanzado girando casi exactamente alrededor de su eje intermedio. Observa lo que ocurre: cada "
                      "cierto tiempo da un vuelco completo, de forma perfectamente periódica y sin que actúe fuerza "
                      "alguna. Es el efecto Dzhanibékov, descubierto por un cosmonauta en mil novecientos ochenta y "
                      "cinco al soltar una tuerca de mariposa en órbita, y es también la razón por la que una raqueta "
                      "de tenis lanzada al aire se gira sola.") as d:
            self.play(tt.animate.set_value(13.0), run_time=max(d, 11), rate_func=linear)
        cj.clear_updaters()
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 41-42
    def s41_42(self):
        self.seccion(41, "Energía cinética de un sólido en rotación")
        pasos = [(r"T=\sum_i\frac{m_iv_i^2}{2}=\sum_i\frac{m_i\omega^2R_i^2}{2}",
                  "La energía cinética es la suma de las de todas las partículas, y cada velocidad es omega por la "
                  "distancia al eje."),
                 (r"T=\frac{\omega^2}{2}\sum_i m_iR_i^2=\frac{I\omega^2}{2}",
                  "Omega sale factor común y aparece de nuevo el momento de inercia. Otra vez la misma analogía: "
                  "donde había eme y ve, ahora hay i y omega."),
                 (r"T=\tfrac12\left(I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2\right)",
                  "En general, usando los ejes principales, la energía es la suma de tres términos de este tipo."),
                 (r"\dd A=N_z\,\dd\varphi,\qquad P=N_z\,\omega",
                  "Y el trabajo de las fuerzas exteriores al girar un ángulo elemental es el momento por el ángulo, "
                  "con la potencia igual al momento por la velocidad angular. Compáralo con efe d ese y efe ve.")]
        self.cadena(pasos, size=38, centro_y=-0.1)
        self.limpiar()

        self.seccion(42, "Energía cinética durante el movimiento plano")
        self.complemento()
        pasos = [(r"\vb v_i=\vb v_C+\vb v'_i",
                  "Demostremos el teorema de König. La velocidad de cada partícula es la del centro de masas más su "
                  "velocidad relativa al centro de masas."),
                 (r"T=\sum\frac{m_i}{2}\left(v_C^2+2\vb v_C\vb v'_i+v_i'^2\right)",
                  "Elevamos al cuadrado y sumamos."),
                 (r"\sum m_i\vb v'_i=0\ \ \text{(por definición de centro de masas)}",
                  "El término cruzado contiene la suma de las cantidades de movimiento relativas al centro de masas, "
                  "que es nula por definición. Éste es el paso clave, y es el mismo truco que en el teorema de "
                  "Steiner."),
                 (r"T=\frac{mv_C^2}{2}+\frac{I_C\omega^2}{2}",
                  "Queda la energía cinética separada en dos piezas limpias: la de traslación del centro de masas y "
                  "la de rotación alrededor de él. No hay término cruzado.")]
        self.cadena(pasos, size=36, centro_y=0.2)
        self.fin_complemento()
        self.limpiar()
        self.titulo("La carrera: esfera, disco y aro")
        pasos = VGroup(M(r"mgh=\frac{mv^2}{2}+\frac{I_C}{2}\frac{v^2}{R^2}", size=36),
                       M(r"v=\sqrt{\frac{2gh}{1+I_C/mR^2}}", size=42, color=ORO),
                       X(r"Ni la masa ni el radio aparecen: sólo el \textbf{factor de forma} $I_C/mR^2$. "
                         r"Aro: 1. \ Disco: 0,5. \ Esfera: 0,4.", size=27, ancho=4.9))
        pasos.arrange(DOWN, buff=0.28).move_to([4.3, 1.55, 0])
        self.decir("Si un cuerpo rueda sin deslizar bajando una altura hache, su energía potencial se reparte entre "
                   "traslación y rotación, con omega igual a ve sobre erre. Despejando, la velocidad final no depende "
                   "ni de la masa ni del radio: sólo del factor de forma, el cociente entre el momento de inercia y "
                   "eme erre cuadrado.", FadeIn(pasos), run_time=3.5)
        a = np.radians(14)
        base_y = [1.0, -0.5, -2.0]
        nombres = [("Esfera", 2 / 5, LILA), ("Disco", 1 / 2, VERDE), ("Aro", 1.0, AZUL)]
        tt = ValueTracker(0)
        L = 7.0
        x0 = -6.4
        objs = VGroup()
        for (n, k, col), yb in zip(nombres, base_y):
            u = np.array([np.cos(a), -np.sin(a), 0])
            start = np.array([x0, yb + 0.6, 0])
            plano = Line(start + DOWN * 0.25 / np.cos(a), start + u * L + DOWN * 0.25 / np.cos(a), color=TENUE)
            acc = 1.0 / (1 + k)

            def f(n=n, k=k, col=col, start=start, u=u, acc=acc):
                s_ = min(0.5 * acc * tt.get_value() ** 2, L - 0.3)
                c = start + u * s_
                return VGroup(Circle(radius=0.25, color=col, fill_opacity=0.5 if k < 1 else 0,
                                     stroke_width=5 if k == 1 else 3).move_to(c),
                              Line(c, c + 0.25 * rot2([1, 0, 0], -s_ / 0.25), color=TEXTO, stroke_width=2))
            objs.add(VGroup(plano, always_redraw(f)))
        tmax = np.sqrt(2 * (L - 0.3) / (1 / 1.4))
        with self.voz("Hagamos la carrera. Gana la esfera, después el disco, y el aro llega último, porque es el que "
                      "más energía tiene que invertir en girar. Y recuerda: el resultado es independiente de la masa y "
                      "del radio. Una canica pequeña y una bola de bolos llegan a la vez.") as d:
            self.play(FadeIn(objs), run_time=0.8)
            self.play(tt.animate.set_value(tmax * 1.15), run_time=min(d - 1, 7), rate_func=linear)
        for o in objs:
            o[1].clear_updaters()
        self.limpiar()

    # ================================================================== § 43
    def s43(self):
        self.seccion(43, "Aplicación de las leyes de dinámica del sólido")
        self.titulo("Las dos ecuaciones, y nada más")
        pts = [(r"$m\vb w_C=\displaystyle\sum\vb F^{\text{ext}}$ \quad (movimiento del centro de masas)",
                "Todo problema de sólidos se resuelve con dos ecuaciones vectoriales. La primera es la del centro de "
                "masas."),
               (r"$\dfrac{\dd\vb M}{\dd t}=\displaystyle\sum\vb N^{\text{ext}}$ \quad tomando momentos respecto de un "
                r"\textbf{punto fijo} o respecto del \textbf{centro de masas}.",
                "La segunda es la de los momentos. Y aquí un detalle que cuesta caro olvidar: los momentos hay que "
                "tomarlos respecto de un punto fijo en un sistema inercial, o respecto del centro de masas. Respecto "
                "del centro de masas vale aunque éste acelere, lo cual es un pequeño milagro que conviene recordar."),
               (r"En el movimiento plano se reducen a $\ \ I_C\beta=\displaystyle\sum N_C$.",
                "En el movimiento plano, la segunda se reduce a i ce por beta igual al momento total respecto del "
                "centro de masas."),
               (r"\textbf{Equilibrio}: $\displaystyle\sum\vb F^{\text{ext}}=0$ \ \emph{y} \ "
                r"$\displaystyle\sum\vb N^{\text{ext}}=0$. Las dos condiciones son necesarias.",
                "Y un cuerpo está en equilibrio si se anulan a la vez la suma de las fuerzas y la suma de los "
                "momentos. Las dos condiciones son necesarias: un par de fuerzas tiene resultante nula y sin embargo "
                "hace girar el cuerpo.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.4)
        self.limpiar()
        self.problema(
            r"Máquina de Atwood con polea de momento de inercia $I$ y radio $R$. Halla la aceleración.",
            [(r"m_1w=m_1g-T_1,\qquad m_2w=T_2-m_2g",
              "Escribimos la segunda ley para cada masa. Y atención: ahora las dos tensiones son distintas. Si fueran "
              "iguales, el momento neto sobre la polea sería nulo y no podría acelerar su giro."),
             (r"I\beta=(T_1-T_2)R",
              "Para la polea, la ecuación de los momentos respecto de su eje: la diferencia de tensiones por el radio."),
             (r"w=\beta R\quad\text{(el hilo no desliza)}",
              "Y la ligadura: si el hilo no desliza sobre la polea, la aceleración lineal es beta por erre."),
             (r"w=\frac{(m_1-m_2)\,g}{m_1+m_2+I/R^2}",
              "Resolviendo el sistema de cuatro ecuaciones.")],
            (r"I/R^2\ \text{actúa como una \textbf{masa adicional}}",
             "Fíjate en la estructura del resultado: la polea aporta al denominador el término i sobre erre cuadrado, "
             "como si fuera una masa más que hay que acelerar. Si la polea es ligera, recuperamos el resultado del "
             "capítulo dos. Y comprueba las dimensiones: i sobre erre cuadrado tiene, en efecto, dimensiones de masa."),
            narr_enunciado="Primer problema. La máquina de Atwood, ahora con una polea que tiene momento de inercia. "
                           "Halla la aceleración del sistema.")
        self.limpiar()
        self.problema(
            r"Un cilindro de masa $m$ y radio $R$ rueda sin deslizar por un plano de inclinación $\alpha$. "
            r"Halla su aceleración y el rozamiento necesario.",
            [(r"mw=mg\sin\alpha-F_{\text{roz}}",
              "Ecuación del centro de masas, proyectada a lo largo del plano."),
             (r"I_C\beta=F_{\text{roz}}R\quad\text{(momentos respecto del centro de masas)}",
              "Ecuación de los momentos respecto del centro de masas. Observa que el peso y la normal no dan momento "
              "respecto de él: el único que lo da es el rozamiento. Sin rozamiento el cilindro no giraría, sólo "
              "deslizaría."),
             (r"w=\beta R,\qquad I_C=\tfrac12mR^2",
              "Con la condición de rodadura y el momento de inercia del cilindro."),
             (r"w=\frac{2}{3}g\sin\alpha,\qquad F_{\text{roz}}=\frac{1}{3}mg\sin\alpha",
              "Resolviendo: la aceleración es dos tercios de la que tendría deslizando sin rozamiento, y el "
              "rozamiento necesario es un tercio de la componente del peso.")],
            (r"\text{Rueda sin deslizar si }\ \tan\alpha\le3k_0",
             "Y la condición para que efectivamente ruede sin deslizar es que ese rozamiento necesario no supere al "
             "máximo estático. Si el plano es demasiado inclinado, el cilindro empieza a patinar. Detalle importante: "
             "aunque hay fuerza de rozamiento, no disipa energía, porque el punto de contacto está en reposo y por "
             "tanto el rozamiento estático no realiza trabajo."),
            narr_enunciado="Segundo problema, más fino. Un cilindro rueda sin deslizar por un plano inclinado. Halla "
                           "su aceleración y la fuerza de rozamiento necesaria.")
        self.limpiar()

    # ================================================================== § 44
    def s44(self):
        self.seccion(44, "Giroscopios")
        self.titulo("Por qué no cae")
        c0 = LEFT * 3.0 + DOWN * 1.4
        e = 1.2
        th = np.radians(52)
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
            pts = [P3(c + 0.78 * (np.cos(s) * u1 + np.sin(s) * u2), e, c0) for s in np.linspace(0, 2 * PI, 50)]
            N = -u1 * 1.15
            return VGroup(
                Line(P3(np.zeros(3), e, c0), P3(1.3 * l * a, e, c0), color=TEXTO, stroke_width=4),
                Polygon(*pts, color=AZUL, fill_opacity=0.35, stroke_width=3),
                flecha3d(1.3 * l * a, 1.3 * l * a + 1.25 * a, e, c0, color=ORO, grosor=5),
                flecha3d(c, c + N, e, c0, color=VERDE, grosor=4),
                flecha3d(c, c + np.array([0, 0, -1.25]), e, c0, color=ROJO, grosor=4))
        d = always_redraw(dib)
        soporte = VGroup(Line(P3(np.zeros(3), e, c0), P3([0, 0, -1.1], e, c0), color=TENUE, stroke_width=6),
                         Dot(P3(np.zeros(3), e, c0), color=TEXTO))
        cono = ParametricFunction(lambda s: P3(1.3 * l * eje_dir(s), e, c0), t_range=[0, 2 * PI, 0.05],
                                  color=TENUE, stroke_width=1.5).set_stroke(opacity=0.55)
        pasos = [(r"\vb M\approx I\vg\omega\ \ \text{(a lo largo del eje)}",
                  "Un giroscopio es un sólido simétrico que gira muy deprisa alrededor de su eje de simetría. Si la "
                  "rotación propia es mucho más rápida que cualquier otro movimiento, su momento angular es "
                  "prácticamente i omega a lo largo del eje."),
                 (r"\vb N=[\vb l\,m\vb g]\ \perp\ \text{eje},\ \text{horizontal}",
                  "Al apoyarlo por un extremo con el eje inclinado, el peso produce un momento respecto del punto de "
                  "apoyo. Y ese momento es horizontal y perpendicular al eje."),
                 (r"\dd\vb M=\vb N\,\dd t\ \perp\ \vb M",
                  "Aquí está la clave de todo. El incremento del momento angular es paralelo al momento de la fuerza, "
                  "y por tanto perpendicular al propio momento angular."),
                 (r"\Rightarrow\ |\vb M|\ \text{no cambia; sólo cambia su \emph{dirección}}",
                  "Un vector al que se le suma algo perpendicular no cambia de módulo: sólo gira. Por eso el eje no "
                  "cae: gira horizontalmente."),
                 (r"\Omega=\frac{N}{M}=\frac{mgl}{I\omega}",
                  "La velocidad angular de ese giro, la precesión, es el momento dividido por el momento angular. "
                  "Fíjate en que es inversamente proporcional a omega: cuanto más rápido gira el giroscopio, más lenta "
                  "es su precesión y más «rígido» parece su eje.")]
        self.play(FadeIn(soporte), FadeIn(d), Create(cono), run_time=1.5)
        self.cadena(pasos, size=30, x=3.8, ancho=6.6, centro_y=0.1)
        with self.voz("Mira la precesión: el eje describe un cono alrededor de la vertical, sin caer.") as d2:
            self.play(f.animate.set_value(2 * PI * 1.1), run_time=max(d2, 4), rate_func=linear)
        d.clear_updaters()
        self.limpiar()
        self.titulo("Lo que se ve, lo que no, y un mito")
        pts = [(r"\textbf{Nutación}: si el giroscopio se suelta bruscamente, a la precesión se le superpone una "
                r"oscilación rápida del eje. Con rozamiento se amortigua y queda la precesión pura.",
                "Si el giroscopio se suelta bruscamente, a la precesión se le superpone una oscilación rápida del eje "
                "llamada nutación. El rozamiento la amortigua y al cabo de un rato queda sólo la precesión limpia."),
               (r"\textbf{Fuerzas giroscópicas}: si se obliga al eje a cambiar de dirección, el giroscopio responde "
                r"con un momento sobre los cojinetes. Importa en turbinas, hélices y rotores de helicóptero.",
                "Si se obliga al eje a cambiar de dirección, el giroscopio responde con un momento sobre sus apoyos: "
                "son las fuerzas giroscópicas, que hay que tener en cuenta en turbinas, hélices y rotores de "
                "helicóptero."),
               (r"\textbf{Aplicaciones}: girocompás, estabilización de proyectiles y satélites, navegación inercial, "
                r"y los giróscopos MEMS de cualquier teléfono móvil.",
                "Las aplicaciones van del girocompás a la navegación inercial, pasando por la estabilización de "
                "proyectiles y satélites. Hoy llevas varios giróscopos miniaturizados en el bolsillo, dentro del "
                "teléfono."),
               (r"\emph{Mito frecuente}: «la bicicleta se mantiene en pie por el efecto giroscópico». Kooijman y "
                r"colaboradores (\emph{Science}, 2011) construyeron una bicicleta con ruedas \textbf{contragiratorias} "
                r"y avance \textbf{negativo} que es autoestable: ni el efecto giroscópico ni el avance son "
                r"\emph{necesarios}. La autoestabilidad surge de la combinación de geometría y distribución de masas, "
                r"y ningún factor aislado la explica.",
                "Y un mito que conviene desmontar con cuidado: se repite mucho que una bicicleta se mantiene en pie "
                "por el efecto giroscópico de las ruedas. En dos mil once, Kooijman y sus colaboradores publicaron en "
                "Science una bicicleta con ruedas contragiratorias, que cancelan el efecto giroscópico, y con avance "
                "negativo, y resultó ser autoestable. La conclusión correcta no es que el efecto giroscópico sea "
                "irrelevante, sino que no es necesario: la autoestabilidad surge de la combinación de la geometría y "
                "la distribución de masas, y ningún factor por separado la explica.")]
        self.puntos(pts, size=27, ancho=11.5, buff=0.35)
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo V", [
            ("Cinemática", [r"6 grados de libertad; Chasles", r"$\vb v=\vb v_O+[\vg\omega\vb r']$, $\vg\omega$ no depende del polo",
                            r"Movimiento plano: eje instantáneo"]),
            ("Dos ecuaciones", [r"$m\vb w_C=\sum\vb F^{\text{ext}}$",
                                r"$\dd\vb M/\dd t=\sum\vb N^{\text{ext}}$ (punto fijo o c.d.m.)",
                                r"Eje fijo: $M_z=I\omega$, \ $I\beta=N_z$"]),
            ("Momento de inercia", [r"$I=\int R^2\dd m$ ($R$ al \emph{eje})",
                                    r"Aro $mR^2$; disco $\frac12mR^2$; esfera $\frac25mR^2$; varilla $\frac1{12}ml^2$",
                                    r"Steiner $I=I_C+ma^2$; planos $I_z=I_x+I_y$"]),
            ("Tensor", [r"$\vb M=\hat I\vg\omega$: en general $\vb M\nparallel\vg\omega$",
                        r"Ejes principales $=$ ejes libres",
                        r"Euler: inestable alrededor del eje \emph{intermedio}"]),
            ("Energía", [r"$T=\frac{I\omega^2}{2}$; \ $\dd A=N_z\dd\varphi$",
                         r"König: $T=\frac{mv_C^2}{2}+\frac{I_C\omega^2}{2}$",
                         r"Rodando: $v=\sqrt{2gh/(1+I_C/mR^2)}$"]),
            ("Giroscopio", [r"$\dd\vb M=\vb N\dd t\perp\vb M$: no cae, precede",
                            r"$\Omega=mgl/(I\omega)$", r"Nutación; fuerzas giroscópicas"]),
        ], ["Recojamos el capítulo.",
            "La cinemática del sólido se reduce a traslación más rotación, con una velocidad angular que no depende "
            "del polo. Y toda su dinámica cabe en dos ecuaciones vectoriales.",
            "El momento de inercia mide dónde está la masa respecto del eje, y el teorema de Steiner permite cambiar "
            "de eje sin integrar. En general es un tensor, y sólo en los ejes principales el momento angular es "
            "paralelo a la velocidad angular.",
            "La energía cinética se separa limpiamente en traslación del centro de masas y rotación alrededor de él.",
            "Y en el giroscopio, el momento de las fuerzas no derriba el eje: lo hace precesar, porque cambia la "
            "dirección del momento angular y no su módulo."])
        self.cierre("Hemos tratado los cuerpos extensos. En el capítulo seis volvemos a los puntos materiales, pero "
                    "para estudiar la más débil y la más universal de las interacciones: la gravitación.")
