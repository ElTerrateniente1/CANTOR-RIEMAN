"""Capítulo III. Principios de conservación (§ 18 – § 31)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def kepler(t, a=3.0, e=0.6, periodo=1.0):
    """Posición en una elipse kepleriana (foco en el origen) en el instante t."""
    Mn = 2 * PI * (t / periodo)
    E = Mn
    for _ in range(30):
        E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
    b = a * np.sqrt(1 - e * e)
    return np.array([a * (np.cos(E) - e), b * np.sin(E), 0])


class Cap03Conservacion(Leccion):
    CAP = "III"
    TITULO_CAP = "Principios de conservación"

    def construct(self):
        self.portada(
            "III", "Principios de conservación",
            ["§ 18. Magnitudes que se conservan", "§ 19. Energía cinética", "§ 20. Trabajo",
             "§ 21. Fuerzas conservativas", "§ 22. Energía potencial en un campo exterior",
             "§ 23. Energía potencial de interacción", "§ 24. Principio de conservación de la energía",
             "§ 25. Energía de la deformación elástica", "§ 26. Condiciones de equilibrio",
             "§ 27. Conservación de la cantidad de movimiento", "§ 28. Choque de dos cuerpos",
             "§ 29. Conservación del momento angular", "§ 30. Movimiento en un campo central",
             "§ 31. Problema de los dos cuerpos"],
            ["Capítulo tres: los principios de conservación. Es el corazón de la mecánica.",
             "Son catorce parágrafos que se organizan en tres bloques: la energía, la cantidad de movimiento "
             "con los choques, y el momento angular con el movimiento en un campo central.",
             "Las leyes de conservación permiten resolver problemas sin conocer los detalles de las fuerzas, y "
             "siguen valiendo donde la mecánica de Newton deja de valer."])
        self.s18()
        self.s19_20()
        self.s21()
        self.s22()
        self.s23_24()
        self.s25()
        self.s26()
        self.s27()
        self.s28()
        self.s29()
        self.s30()
        self.s31()
        self.final()

    # ------------------------------------------------------------------ § 18
    def s18(self):
        self.seccion(18, "Magnitudes que se conservan")
        intro = X(r"En un \textbf{sistema cerrado} (sus partículas sólo interactúan entre sí) hay magnitudes "
                  r"que no cambian con el tiempo: las \textbf{integrales del movimiento}. Tres de ellas son "
                  r"\textbf{aditivas}: el valor del sistema es la suma de los de sus partes.", size=30, ancho=12.5)
        intro.to_edge(UP, buff=0.9)
        self.decir("Cuando un sistema es cerrado, es decir, sus partículas sólo interactúan entre sí, hay "
                   "funciones de las posiciones y velocidades que permanecen constantes: las integrales del "
                   "movimiento. Entre ellas destacan tres que son aditivas: el valor para el sistema es la suma de "
                   "los valores de sus partes.", FadeIn(intro))
        cards = VGroup(
            tarjeta("Energía", r"$E$\\[4pt] homogeneidad del \textbf{tiempo}", ORO, 3.9, 2.4, 28),
            tarjeta("Cantidad de movimiento", r"$\vb p$\\[4pt] homogeneidad del \textbf{espacio}", AZUL, 3.9, 2.4, 28),
            tarjeta("Momento angular", r"$\vb M$\\[4pt] isotropía del \textbf{espacio}", VERDE, 3.9, 2.4, 28),
        ).arrange(RIGHT, buff=0.35).shift(DOWN * 0.6)
        self.decir("Son la energía, la cantidad de movimiento y el momento angular.",
                   LaggedStart(*[FadeIn(c[0]) for c in cards], lag_ratio=0.2))
        self.decir("Y cada una está ligada a una simetría. La energía se conserva porque el tiempo es homogéneo: "
                   "las leyes físicas son las mismas hoy que mañana. La cantidad de movimiento, porque el espacio "
                   "es homogéneo: da igual dónde coloquemos el sistema. Y el momento angular, porque el espacio es "
                   "isótropo: da igual cómo lo orientemos.",
                   LaggedStart(*[FadeIn(c[1]) for c in cards], lag_ratio=0.5), run_time=4)
        self.complemento()
        nota = X(r"Esta relación general entre simetrías y leyes de conservación es el \textbf{teorema de Noether} "
                 r"(1918). En el libro se obtienen las tres leyes a partir de las leyes de Newton.",
                 size=28, ancho=12.5, color=CIAN).to_edge(DOWN, buff=0.7)
        self.decir("Esta conexión entre simetría y conservación es un teorema general, el teorema de Noether. En el "
                   "libro, Saveliev deduce las tres leyes directamente de las leyes de Newton, que es lo que haremos.",
                   FadeIn(nota))
        self.fin_complemento()

    # ------------------------------------------------------------------ § 19-20
    def s19_20(self):
        self.seccion(19, "Energía cinética")
        pasos = [
            (r"m\frac{\dd\vb v}{\dd t}=\vb F", "Partimos de la segunda ley para una partícula."),
            (r"m\vb v\,\dd\vb v=\vb F\,\dd\vb s", "Multiplicamos escalarmente ambos miembros por el desplazamiento "
             "elemental, d ese igual a ve d te. A la izquierda queda eme ve d ve."),
            (r"\vb v\,\dd\vb v=\dd\left(\frac{v^2}{2}\right)\ \Rightarrow\ \dd\left(\frac{mv^2}{2}\right)=\vb F\,\dd\vb s",
             "Pero ve d ve es la diferencial de ve cuadrado medios, porque ve cuadrado es ve por ve. Por tanto, la "
             "variación de eme ve cuadrado medios es igual a efe d ese."),
            (r"T=\frac{mv^2}{2}=\frac{p^2}{2m}", "La magnitud eme ve cuadrado medios es la energía cinética, te. También "
             "puede escribirse como pe cuadrado sobre dos eme."),
        ]
        self.pasos(pasos, posicion=UP * 0.5, size=50)
        s = X(r"Para un sistema: $T=\sum_i\dfrac{m_iv_i^2}{2}$ (magnitud aditiva).", size=32).to_edge(DOWN, buff=1.2)
        self.decir("Para un sistema de partículas, la energía cinética es la suma de las de cada una.", FadeIn(s))

        self.seccion(20, "Trabajo")
        def f(t):
            return np.array([-5.5 + 2.2 * t, -2.0 + 1.4 * np.sin(1.0 * t), 0])
        curva = ParametricFunction(f, t_range=[0, 3.0, 0.01], color=TENUE, stroke_width=3)
        t0 = 1.4
        P = f(t0)
        d1 = (f(t0 + 1e-3) - f(t0 - 1e-3)) / 2e-3
        u = d1 / np.linalg.norm(d1)
        ds = flecha(P, P + u * 1.0, color=VERDE, grosor=4)
        Fv = np.array([1.6, -1.2, 0])
        F = flecha(P, P + Fv, color=ROJO)
        Fs = DashedLine(P, P + np.dot(Fv, u) * u, color=ORO, stroke_width=4)
        lF = M(r"\vb F", color=ROJO, size=36).next_to(F.get_end(), RIGHT, buff=0.1)
        lds = M(r"\dd\vb s", color=VERDE, size=36).next_to(ds.get_end(), UP, buff=0.1)
        ang = Angle(Line(P, P + u), Line(P, P + Fv), radius=0.5, color=TEXTO, other_angle=bool(np.cross(u, Fv)[2] < 0))
        la = M(r"\alpha", size=30).next_to(ang, RIGHT, buff=0.05)
        eqs = VGroup(
            M(r"\dd A=\vb F\,\dd\vb s=F\,\dd s\cos\alpha=F_s\,\dd s", size=40),
            M(r"A_{12}=\int_1^2\vb F\,\dd\vb s", size=42),
            M(r"A_{12}=T_2-T_1", size=50, color=ORO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 0.8)
        self.decir("El producto escalar efe d ese es el trabajo elemental de la fuerza: efe por d ese por el coseno "
                   "del ángulo entre ellos, es decir, la proyección de la fuerza sobre el desplazamiento por el "
                   "desplazamiento.",
                   Create(curva), GrowArrow(ds), GrowArrow(F), FadeIn(lF), FadeIn(lds), Create(Fs), Create(ang),
                   FadeIn(la), Write(eqs[0]), run_time=3)
        self.decir("Sumando a lo largo de la trayectoria obtenemos el trabajo entre los puntos uno y dos, una "
                   "integral de línea.", Write(eqs[1]))
        self.decir("Y el resultado anterior se convierte en el teorema de la energía cinética: el trabajo de la "
                   "resultante es igual al incremento de la energía cinética.", Write(eqs[2]))
        self.play(FadeIn(caja(eqs[2])))
        notas = VGroup(
            X(r"Si $\alpha<\pi/2$, $A>0$; si $\alpha>\pi/2$, $A<0$; si $\vb F\perp\dd\vb s$, $A=0$.", size=28),
            X(r"Potencia: $P=\dfrac{\dd A}{\dd t}=\vb F\vb v$. \ Unidades: julio (J), vatio (W).", size=28),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_edge(DOWN, buff=0.6).shift(RIGHT * 1.6)
        self.decir("El trabajo es positivo si la fuerza tiene componente a favor del movimiento, negativo si la "
                   "tiene en contra, y nulo si es perpendicular, como la fuerza centrípeta en un movimiento circular "
                   "uniforme. El trabajo por unidad de tiempo es la potencia, efe escalar ve. Se miden en julios y "
                   "en vatios.", FadeIn(notas))
        self.limpiar()
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 3, 1], x_length=7, y_length=3.6, axis_config={"color": TENUE}).shift(DOWN * 0.6 + LEFT * 1.5)
        g = ax.plot(lambda s: 1 + 0.8 * np.sin(s) + 0.15 * s, x_range=[0, 6], color=ROJO)
        area = ax.get_area(g, x_range=[1, 5], color=ROJO, opacity=0.3)
        lx = M("s", size=32).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("F_s", size=32).next_to(ax.y_axis.get_end(), LEFT)
        txt = X(r"$A_{12}$ = área bajo $F_s(s)$", size=34, color=ROJO).move_to(RIGHT * 4.3 + UP * 1.5)
        self.decir("Gráficamente, si representamos la proyección de la fuerza frente al camino recorrido, el trabajo "
                   "es el área bajo la curva.", Create(ax), FadeIn(lx), FadeIn(ly), Create(g), FadeIn(area), FadeIn(txt), run_time=2.5)
        self.limpiar()

    # ------------------------------------------------------------------ § 21
    def s21(self):
        self.seccion(21, "Fuerzas conservativas")
        tit = X(r"\textbf{Campo de fuerzas}: en cada punto actúa sobre la partícula una fuerza determinada. "
                r"Si no cambia con el tiempo, es \textbf{estacionario}.", size=30, ancho=12.5).to_edge(UP, buff=0.9)
        self.decir("Si en cada punto del espacio una partícula sufre una fuerza determinada, decimos que está en un "
                   "campo de fuerzas. Si el campo no cambia con el tiempo, es estacionario.", FadeIn(tit))
        P1, P2 = LEFT * 4.5 + DOWN * 2.6, RIGHT * 0.5 + UP * 1.0
        caminos = VGroup(
            ArcBetweenPoints(P1, P2, angle=-PI / 2.5, color=AZUL),
            Line(P1, P2, color=VERDE),
            VMobject(color=LILA).set_points_smoothly([P1, LEFT * 5.2 + UP * 0.6, LEFT * 2 + UP * 1.6, P2]),
        )
        d1, d2 = Dot(P1, color=ORO), Dot(P2, color=ORO)
        l1, l2 = M("1", size=34).next_to(P1, DOWN), M("2", size=34).next_to(P2, RIGHT)
        gs = VGroup(*[flecha(np.array([x, 2.2, 0]), np.array([x, 1.5, 0]), color=ROJO, grosor=3) for x in np.linspace(-6, 1.5, 6)])
        lg = M(r"m\vb g", color=ROJO, size=32).next_to(gs, UP, buff=0.05)
        eq = VGroup(
            X(r"Campo uniforme: $A_{12}=mg(h_1-h_2)$ por cualquier camino.", size=30, ancho=5.0),
            X(r"\textbf{Fuerza conservativa}: el trabajo no depende del camino, sólo de los puntos inicial y final.", size=30, ancho=5.0),
            X(r"Equivalente: $\oint\vb F\,\dd\vb s=0$ en todo camino cerrado.", size=30, ancho=5.0, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 4.3 + DOWN * 0.6)
        self.decir("En el campo de gravedad uniforme, el trabajo de la fuerza eme ge para ir del punto uno al dos es "
                   "eme ge por la diferencia de alturas, sea cual sea el camino: sólo cuenta la componente vertical "
                   "del desplazamiento.", FadeIn(gs), FadeIn(lg), FadeIn(d1), FadeIn(d2), FadeIn(l1), FadeIn(l2),
                   Create(caminos), FadeIn(eq[0]), run_time=3)
        self.decir("Las fuerzas cuyo trabajo no depende del camino se llaman conservativas. Equivalentemente, su "
                   "trabajo a lo largo de cualquier camino cerrado es cero: si vamos de uno a dos por un camino y "
                   "volvemos por otro, los trabajos se cancelan.", FadeIn(eq[1]), FadeIn(eq[2]))
        self.limpiar()
        self.lista([
            (r"\textbf{Fuerzas centrales}: $\vb F=f(r)\,\vb e_r$, dirigidas hacia un centro y dependientes sólo de la "
             r"distancia. Como $\vb e_r\dd\vb s=\dd r$: $A_{12}=\int_{r_1}^{r_2}f(r)\,\dd r$. Son conservativas.",
             "Otro caso importante: las fuerzas centrales, dirigidas siempre hacia un mismo centro y cuyo módulo sólo "
             "depende de la distancia. Como la proyección del desplazamiento sobre el versor radial es d erre, el "
             "trabajo sólo depende de las distancias inicial y final. La gravitación y la fuerza de Coulomb son "
             "de este tipo."),
            (r"\textbf{Rozamiento}: siempre opuesto a la velocidad; su trabajo es negativo y crece con la longitud del "
             r"camino: \emph{no} es conservativo (fuerza \textbf{disipativa}).",
             "En cambio, el rozamiento no es conservativo: siempre se opone al movimiento, su trabajo es negativo, y "
             "cuanto más largo es el camino, mayor es en valor absoluto. Es una fuerza disipativa."),
            (r"\emph{Complemento}: las fuerzas perpendiculares a la velocidad (\emph{giroscópicas}, como la de "
             r"Lorentz o la de Coriolis) no realizan trabajo.",
             "Como complemento: hay fuerzas que dependen de la velocidad pero son siempre perpendiculares a ella, "
             "como la fuerza magnética o la de Coriolis. No realizan trabajo y no alteran la energía."),
        ], titulo="Ejemplos", inicio="Veamos ejemplos de fuerzas conservativas y no conservativas.", size=30)
        self.limpiar()

    # ------------------------------------------------------------------ § 22
    def s22(self):
        self.seccion(22, "Energía potencial en un campo exterior de fuerzas")
        pasos = [
            (r"A_{12}=U_1-U_2", "Si la fuerza es conservativa, el trabajo para ir de uno a dos depende sólo de los "
             "extremos, y puede escribirse como la diferencia de valores de una función de la posición: la energía "
             "potencial u. Está definida salvo una constante aditiva."),
            (r"\dd A=\vb F\,\dd\vb s=-\dd U", "En forma diferencial, el trabajo elemental es menos la diferencial de u."),
            (r"\vb F=-\nabla U=-\left(\frac{\partial U}{\partial x}\vb e_x+\frac{\partial U}{\partial y}\vb e_y+\frac{\partial U}{\partial z}\vb e_z\right)",
             "De aquí se deduce que la fuerza es menos el gradiente de la energía potencial. Cada componente de la "
             "fuerza es menos la derivada parcial de u respecto a esa coordenada."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=44)
        self.limpiar()

        tit = T("El gradiente y las superficies equipotenciales", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3.2 + DOWN * 0.7

        def U(p):
            x, y = p[0] - C[0], p[1] - C[1]
            return 0.35 * x * x + 0.8 * y * y
        niveles = VGroup()
        for i, c in enumerate([0.3, 0.8, 1.5, 2.4, 3.5]):
            e = Ellipse(width=2 * np.sqrt(c / 0.35), height=2 * np.sqrt(c / 0.8), color=interpolate_color(ManimColor(AZUL), ManimColor(ROJO), i / 4),
                        stroke_width=2.5).move_to(C)
            niveles.add(e)
        fl = VGroup()
        for ang in np.linspace(0, 2 * PI, 9)[:-1]:
            c = 2.4
            p = C + np.array([np.sqrt(c / 0.35) * np.cos(ang), np.sqrt(c / 0.8) * np.sin(ang), 0])
            g = np.array([0.7 * (p[0] - C[0]), 1.6 * (p[1] - C[1]), 0])
            fl.add(flecha(p, p - g / np.linalg.norm(g) * 0.8, color=VERDE, grosor=3))
        txt = VGroup(
            X(r"Superficies $U=$ const: \textbf{equipotenciales}.", size=30, ancho=5.5),
            X(r"$\nabla U$ apunta hacia donde $U$ crece más deprisa; su módulo es la rapidez de ese crecimiento.", size=30, ancho=5.5),
            X(r"$\vb F=-\nabla U$ es perpendicular a las equipotenciales y apunta hacia $U$ menor.", size=30, ancho=5.5, color=VERDE),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.7 + DOWN * 0.4)
        self.decir("Visualicemos el gradiente. Las curvas donde la energía potencial es constante son las superficies "
                   "equipotenciales; aquí, un pozo cuyo mínimo está en el centro.",
                   FadeIn(tit), LaggedStart(*[Create(n) for n in niveles], lag_ratio=0.2), FadeIn(txt[0]), run_time=2.5)
        self.decir("El gradiente apunta en la dirección en que u crece más deprisa. Por eso la fuerza, menos el "
                   "gradiente, es perpendicular a las equipotenciales y apunta hacia donde la energía potencial "
                   "disminuye.", FadeIn(txt[1]), LaggedStart(*[GrowArrow(f) for f in fl], lag_ratio=0.1), FadeIn(txt[2]), run_time=3)
        self.limpiar()
        self.lista([
            (r"Gravedad uniforme: $U=mgh$ \quad ($\vb F=-mg\,\vb e_z$)",
             "Ejemplos. En el campo de gravedad uniforme, u es eme ge hache."),
            (r"Resorte: $U=\dfrac{kx^2}{2}$ \quad ($F_x=-kx$)", "Para un resorte, ka equis cuadrado medios."),
            (r"Gravitación: $U=-\gamma\dfrac{mM}{r}$ \quad ($U\to0$ si $r\to\infty$)",
             "Y para la atracción gravitatoria de una masa eme mayúscula, menos gamma eme eme sobre erre, eligiendo "
             "cero en el infinito. Saveliev escribe gamma para la constante de gravitación."),
            (r"Partícula en un campo conservativo: $A_{12}=T_2-T_1=U_1-U_2\ \Rightarrow\ T+U=$ const.",
             "Y combinando con el teorema de la energía cinética: si sólo actúan fuerzas conservativas, te más u se "
             "conserva. Es la primera forma de la ley de conservación de la energía."),
        ], titulo="Ejemplos de energía potencial", inicio="Ejemplos.", size=32)
        self.limpiar()

    # ------------------------------------------------------------------ § 23-24
    def s23_24(self):
        self.seccion(23, "Energía potencial de interacción")
        c1 = Dot(LEFT * 3 + DOWN * 0.3, radius=0.2, color=AZUL)
        c2 = Dot(RIGHT * 1 + UP * 0.8, radius=0.25, color=ROJO)
        lin = DashedLine(c1.get_center(), c2.get_center(), color=TENUE)
        f12 = flecha(c1.get_center(), c1.get_center() + (c2.get_center() - c1.get_center()) * 0.35, color=AZUL)
        f21 = flecha(c2.get_center(), c2.get_center() - (c2.get_center() - c1.get_center()) * 0.35, color=ROJO)
        lr = M("r_{12}", size=34).next_to(lin.get_center(), UP + LEFT * 0.3, buff=0.1)
        eqs = VGroup(
            M(r"\dd A_{\text{int}}=\vb F_{12}\dd\vb r_1+\vb F_{21}\dd\vb r_2=\vb F_{12}\,\dd(\vb r_1-\vb r_2)", size=36),
            M(r"\dd A_{\text{int}}=-\dd U(r_{12})", size=40, color=ORO),
            M(r"U=\frac12\sum_{i\ne k}U_{ik}(r_{ik})", size=40),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 2.4 + DOWN * 2.0)
        self.decir("Ahora consideremos dos partículas que interactúan con fuerzas centrales. Por la tercera ley, el "
                   "trabajo de las dos fuerzas internas depende sólo del cambio del vector que las une.",
                   FadeIn(c1), FadeIn(c2), Create(lin), GrowArrow(f12), GrowArrow(f21), FadeIn(lr), Write(eqs[0]), run_time=2.5)
        self.decir("Si la fuerza sólo depende de la distancia, ese trabajo es menos la variación de una función de la "
                   "distancia: la energía potencial de interacción.", Write(eqs[1]))
        self.decir("Para ene partículas, la energía de interacción es la suma sobre todos los pares; el factor un "
                   "medio evita contar cada par dos veces.", Write(eqs[2]))
        self.seccion(24, "Principio de conservación de la energía")
        pasos = [
            (r"\Delta T=A_{\text{int}}+A_{\text{ext}}+A_{\text{nc}}", "Para un sistema, el incremento de energía cinética "
             "es igual al trabajo de todas las fuerzas: internas, externas conservativas y no conservativas."),
            (r"\Delta T=-\Delta U_{\text{int}}-\Delta U_{\text{ext}}+A_{\text{nc}}", "Las dos primeras se escriben como "
             "menos la variación de las energías potenciales."),
            (r"E=T+U_{\text{int}}+U_{\text{ext}},\qquad \Delta E=A_{\text{nc}}", "Definiendo la energía mecánica total, e "
             "igual a te más u interna más u externa, su variación es el trabajo de las fuerzas no conservativas."),
            (r"A_{\text{nc}}=0\ \Rightarrow\ E=\text{const}", "Y si no hay fuerzas no conservativas, la energía mecánica "
             "se conserva."),
        ]
        self.pasos(pasos, posicion=UP * 0.8, size=46)
        self.limpiar()

        # Péndulo con barras de energía
        tit = T("Intercambio entre energía cinética y potencial", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        piv = LEFT * 2.8 + UP * 2.0
        L = 3.4
        th0 = 0.85
        t = ValueTracker(0)
        amort = ValueTracker(0)

        def theta():
            return th0 * np.exp(-amort.get_value() * t.get_value()) * np.cos(1.6 * t.get_value())

        def pend():
            th = theta()
            p = piv + L * np.array([np.sin(th), -np.cos(th), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.18, color=AZUL))
        pd = always_redraw(pend)
        base = RIGHT * 2.6 + DOWN * 2.6
        Emax = 1 - np.cos(th0)

        def barras():
            th = theta()
            tt = t.get_value()
            Eact = 1 - np.cos(th0 * np.exp(-amort.get_value() * tt))
            U = 1 - np.cos(th)
            Tk = max(Eact - U, 0)
            Q = Emax - Eact
            h = 4.0 / Emax
            g = VGroup()
            for i, (val, col) in enumerate([(Tk, VERDE), (U, AZUL), (Q, ROJO)]):
                r = Rectangle(width=0.8, height=max(val * h, 0.001), color=col, fill_color=col, fill_opacity=0.7, stroke_width=1)
                r.move_to(base + RIGHT * 1.2 * i, aligned_edge=DOWN)
                g.add(r)
            return g
        br = always_redraw(barras)
        etq = VGroup(*[M(s, size=34, color=c).move_to(base + RIGHT * 1.2 * i + DOWN * 0.35) for i, (s, c) in
                       enumerate([("T", VERDE), ("U", AZUL), ("Q", ROJO)])])
        piso = Line(piv + DOWN * (L + 0.4) + LEFT * 2.5, piv + DOWN * (L + 0.4) + RIGHT * 2.5, color=TENUE)
        self.decir("Un péndulo lo muestra bien. Sin rozamiento, la energía pasa de potencial a cinética y de vuelta, "
                   "pero la suma no cambia.", FadeIn(tit), FadeIn(pd), FadeIn(br), FadeIn(etq), Create(piso))
        self.play(t.animate.set_value(2 * 2 * PI / 1.6), run_time=6, rate_func=linear)
        t.set_value(0)
        amort.set_value(0.18)
        with self.voz("Con rozamiento, la energía mecánica disminuye. No desaparece: el trabajo de las fuerzas "
                      "disipativas la convierte en calor, la barra roja, es decir, en energía interna del péndulo y "
                      "del aire. Así la ley de conservación de la energía mecánica se amplía a una ley general de "
                      "conservación de la energía.") as d:
            self.play(t.animate.set_value(d), run_time=d, rate_func=linear)
        pd.clear_updaters()
        br.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 25
    def s25(self):
        self.seccion(25, "Energía de la deformación elástica")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=5, y_length=4, axis_config={"color": TENUE}).move_to(LEFT * 3.4 + DOWN * 0.6)
        g = ax.plot(lambda x: 0.9 * x, x_range=[0, 3.8], color=ROJO)
        area = ax.get_area(g, x_range=[0, 3], color=ORO, opacity=0.4)
        lx = M("x", size=32).next_to(ax.x_axis.get_end(), DOWN)
        ly = X(r"$kx$", size=30).next_to(ax.y_axis.get_end(), LEFT)
        eqs = VGroup(
            M(r"A=\int_0^x kx\,\dd x=\frac{kx^2}{2}", size=42),
            M(r"U=\frac{kx^2}{2}=\frac{ES}{2l_0}(\Delta l)^2", size=42),
            M(r"U=\frac{E\varepsilon^2}{2}\,V", size=42),
            M(r"u=\frac{E\varepsilon^2}{2}=\frac{\sigma^2}{2E}", size=46, color=ORO),
            M(r"u=\frac{G\gamma^2}{2}\ \ \text{(cizalladura)}", size=42, color=ORO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        eqs.scale_to_fit_height(min(eqs.height, 6.0)).move_to(RIGHT * 3.4 + DOWN * 0.45)
        self.decir("Para estirar un resorte una longitud equis hay que aplicar una fuerza ka equis que crece "
                   "linealmente. El trabajo es el área del triángulo bajo la recta: ka equis cuadrado medios. Ese "
                   "trabajo queda almacenado como energía potencial elástica.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(g), FadeIn(area), Write(eqs[0]), run_time=3)
        self.decir("Para una barra, usando ka igual a e ese sobre ele cero y épsilon igual a delta ele sobre ele cero, "
                   "la energía resulta proporcional al volumen de la barra, uve.", Write(eqs[1]), Write(eqs[2]))
        self.decir("Por eso conviene hablar de la densidad de energía elástica: u minúscula, energía por unidad de "
                   "volumen, igual a e épsilon cuadrado medios. Y para la cizalladura, ge gamma cuadrado medios.",
                   Write(eqs[3]), Write(eqs[4]))
        self.limpiar()

    # ------------------------------------------------------------------ § 26
    def s26(self):
        self.seccion(26, "Condiciones de equilibrio de un sistema mecánico")
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 5, 1], x_length=11, y_length=4.6,
                  axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 0.9)

        def U(x):
            return 2.6 + 1.4 * np.sin(0.95 * x - 0.6) + 0.12 * (x - 5) ** 2 * 0.3
        g = ax.plot(U, x_range=[0.2, 9.8], color=AZUL, stroke_width=4)
        lx = M("x", size=32).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("U", size=32).next_to(ax.y_axis.get_end(), LEFT)
        xs = np.linspace(0.2, 9.8, 2000)
        dU = np.gradient(U(xs), xs)
        ext = [xs[i] for i in range(1, len(xs)) if np.sign(dU[i]) != np.sign(dU[i - 1])]
        marcas = VGroup()
        for x in ext:
            d2 = (U(x + 0.01) - 2 * U(x) + U(x - 0.01)) / 1e-4
            col = VERDE if d2 > 0 else ROJO
            marcas.add(VGroup(Dot(ax.c2p(x, U(x)), color=col),
                              T("estable" if d2 > 0 else "inestable", size=20, color=col).next_to(ax.c2p(x, U(x)), UP if d2 < 0 else DOWN, buff=0.15)))
        eq = M(r"F_x=-\frac{\dd U}{\dd x}", size=42).to_corner(UR, buff=0.8).shift(DOWN * 0.5)
        self.decir("Para un sistema con un solo grado de libertad, la curva de energía potencial lo dice casi todo. "
                   "La fuerza es menos la pendiente de la curva: empuja siempre cuesta abajo.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(g), Write(eq), run_time=2.5)
        self.decir("Donde la pendiente es cero no hay fuerza: son las posiciones de equilibrio. En un mínimo el "
                   "equilibrio es estable, porque un pequeño desplazamiento genera una fuerza que devuelve al "
                   "cuerpo. En un máximo es inestable: la fuerza lo aleja aún más.", FadeIn(marcas), run_time=2)
        # bola con energía E
        E = 3.6
        lineaE = DashedLine(ax.c2p(0.2, E), ax.c2p(9.8, E), color=ORO)
        lE = M("E", size=34, color=ORO).next_to(lineaE, RIGHT, buff=0.1)
        # puntos de retorno en el pozo central
        pozo = [x for x in ext if (U(x + 0.01) - 2 * U(x) + U(x - 0.01)) > 0]
        x0 = pozo[0]
        izq = max([xx for xx in xs if xx < x0 and U(xx) >= E], default=0.2)
        der = min([xx for xx in xs if xx > x0 and U(xx) >= E], default=9.8)
        ret = VGroup(DashedLine(ax.c2p(izq, 0), ax.c2p(izq, E), color=TENUE),
                     DashedLine(ax.c2p(der, 0), ax.c2p(der, E), color=TENUE))
        lret = X(r"puntos de retorno: $U(x)=E$", size=26, color=TENUE).next_to(ax.c2p((izq + der) / 2, 0), UP, buff=0.2)
        tt = ValueTracker(0)

        def xpos():
            s = (np.sin(tt.get_value()) + 1) / 2
            return izq + 0.02 + (der - izq - 0.04) * (3 * s * s - 2 * s ** 3)
        bola = always_redraw(lambda: Dot(ax.c2p(xpos(), U(xpos())), radius=0.14, color=ORO))
        self.decir("Ahora demos al cuerpo una energía total e, la línea punteada. Como la energía cinética no puede "
                   "ser negativa, el cuerpo sólo puede estar donde u es menor que e.",
                   Create(lineaE), FadeIn(lE), FadeIn(bola))
        with self.voz("Queda atrapado entre dos puntos de retorno, donde u es igual a e y la velocidad se anula: es un "
                      "pozo de potencial, y el movimiento es finito. Si la energía superara las barreras, el movimiento "
                      "sería infinito.") as d:
            self.play(Create(ret), FadeIn(lret), run_time=1)
            self.play(tt.animate.set_value(3 * PI), run_time=d - 1.2, rate_func=linear)
        bola.clear_updaters()
        self.limpiar()
        self.complemento()
        pasos = [
            (r"U(x)\approx U(x_0)+\frac12U''(x_0)\,(x-x_0)^2", "Como complemento: cerca de un mínimo, desarrollando en "
             "serie de Taylor, la primera derivada es nula y la curva es una parábola."),
            (r"F_x\approx-k\,(x-x_0),\qquad k=U''(x_0)>0", "La fuerza resulta proporcional al desplazamiento, como en un "
             "resorte de rigidez u segunda. Por eso las pequeñas oscilaciones en torno a cualquier equilibrio estable "
             "son armónicas: lo veremos en el capítulo siete."),
        ]
        self.pasos(pasos, posicion=UP * 0.5, size=46, transformar=False)
        self.fin_complemento()

    # ------------------------------------------------------------------ § 27
    def s27(self):
        self.seccion(27, "Principio de conservación de la cantidad de movimiento")
        pasos = [
            (r"\frac{\dd\vb p_i}{\dd t}=\sum_{k\ne i}\vb F_{ik}+\vb F_i^{\text{ext}}", "Escribimos la segunda ley para cada "
             "una de las ene partículas: fuerzas internas de las demás más la fuerza externa."),
            (r"\frac{\dd}{\dd t}\sum_i\vb p_i=\sum_{i}\sum_{k\ne i}\vb F_{ik}+\sum_i\vb F_i^{\text{ext}}", "Sumamos todas "
             "las ecuaciones."),
            (r"\frac{\dd\vb p}{\dd t}=\sum\vb F^{\text{ext}}", "Por la tercera ley, las fuerzas internas se cancelan por "
             "pares: efe i ka más efe ka i es cero. Queda que la derivada de la cantidad de movimiento total es la suma "
             "de las fuerzas externas."),
            (r"\text{Sistema cerrado:}\quad \vb p=\sum m_i\vb v_i=\text{const}", "En un sistema cerrado, la cantidad de "
             "movimiento total se conserva."),
        ]
        self.pasos(pasos, posicion=UP * 1.0, size=46)
        nota = X(r"Conservación parcial: si $\sum F^{\text{ext}}_x=0$, se conserva $p_x$ aunque el sistema no sea cerrado.",
                 size=30, ancho=12).to_edge(DOWN, buff=1.0)
        self.decir("Y aunque haya fuerzas externas, si su suma tiene proyección nula sobre un eje, se conserva la "
                   "componente de pe sobre ese eje.", FadeIn(nota))
        self.limpiar()
        eqs = VGroup(
            M(r"\vb r_C=\frac{\sum m_i\vb r_i}{m},\qquad m=\sum m_i", size=44),
            M(r"\vb v_C=\dot{\vb r}_C\ \Rightarrow\ \vb p=m\vb v_C", size=44),
            M(r"m\vb w_C=\sum\vb F^{\text{ext}}", size=48, color=ORO),
        ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.decir("Definimos el centro de masas como el promedio de las posiciones pesado por las masas.", Write(eqs[0]))
        self.decir("Derivando, la cantidad de movimiento del sistema es la masa total por la velocidad del centro "
                   "de masas, y por tanto el centro de masas se mueve como un punto material de masa eme sometido a la "
                   "suma de las fuerzas externas.", Write(eqs[1]), Write(eqs[2]))
        # proyectil que explota
        g = 1.6
        O = LEFT * 6 + DOWN * 3.3
        vx, vy = 2.0, 3.2
        te = 1.8
        tt = ValueTracker(0)

        def cm(t):
            return O + np.array([vx * t, vy * t - g * t * t / 2, 0])
        tray = DashedLine(cm(0), cm(0), color=TENUE)
        parab = ParametricFunction(cm, t_range=[0, 3.7, 0.02], color=TENUE, stroke_width=2).set_stroke(opacity=0.5)
        m1, m2 = 1.0, 2.0
        dv1 = np.array([1.4, 0.8, 0])
        dv2 = -m1 / m2 * dv1

        def frag(dv, m):
            def pos(t):
                if t < te:
                    return cm(t)
                q = cm(t) + dv * (t - te)
                q[1] = max(q[1], O[1])
                return q
            return pos
        p1, p2 = frag(dv1, m1), frag(dv2, m2)
        d1 = always_redraw(lambda: Dot(p1(tt.get_value()), radius=0.09, color=AZUL))
        d2 = always_redraw(lambda: Dot(p2(tt.get_value()), radius=0.13, color=ROJO))
        c = always_redraw(lambda: Cross(scale_factor=0.12, stroke_color=ORO, stroke_width=4).move_to(cm(tt.get_value())))
        tr1 = TracedPath(lambda: p1(tt.get_value()), stroke_color=AZUL, stroke_width=2)
        tr2 = TracedPath(lambda: p2(tt.get_value()), stroke_color=ROJO, stroke_width=2)
        suelo = Line(O + LEFT * 0.5, O + RIGHT * 12.5, color=TENUE)
        self.add(tr1, tr2)
        with self.voz("Un ejemplo espectacular: un proyectil explota en el aire. Las fuerzas de la explosión son "
                      "internas, así que el centro de masas, la cruz amarilla, sigue la misma parábola que habría "
                      "seguido el proyectil intacto, como si nada hubiera pasado.") as d:
            self.play(Create(suelo), Create(parab), FadeIn(d1), FadeIn(d2), FadeIn(c), run_time=1)
            self.play(tt.animate.set_value(3.95), run_time=min(7, d - 1.2), rate_func=linear)
        for m in (d1, d2, c, tr1, tr2):
            m.clear_updaters()
        self.limpiar()
        self.complemento()
        pasos = [
            (r"m\,\dd\vb v=-\vb u\,\dd m", "Como complemento, el movimiento de un cohete. En el espacio libre, la "
             "cantidad de movimiento del cohete más los gases se conserva. Si en un instante expulsa una masa d eme con "
             "velocidad u respecto del cohete, su velocidad aumenta en d ve."),
            (r"v=u\ln\frac{m_0}{m}", "Integrando, se obtiene la fórmula de Tsiolkovski: la velocidad final depende "
             "del logaritmo del cociente entre la masa inicial y la final. Por eso los cohetes son mayoritariamente "
             "combustible."),
        ]
        self.pasos(pasos, posicion=UP * 0.4, size=56, transformar=False)
        self.fin_complemento()

    # ------------------------------------------------------------------ § 28
    def s28(self):
        self.seccion(28, "Choque de dos cuerpos")
        suelo = Line(LEFT * 6.8, RIGHT * 6.8, color=TENUE).shift(UP * 0.3)
        tt = ValueTracker(0)
        m1, m2, v1, v2 = 1.0, 2.0, 2.0, -0.5
        V = (m1 * v1 + m2 * v2) / (m1 + m2)
        tc = 1.4
        x1i, x2i = -4.5, -4.5 + 0.6 + 0.8 + (v1 - v2) * tc

        def xs(t):
            if t < tc:
                return x1i + v1 * t, x2i + v2 * t
            return x1i + v1 * tc + V * (t - tc), x2i + v2 * tc + V * (t - tc)
        b1 = always_redraw(lambda: bloque(1.2, 0.8, AZUL, "m_1").next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[0]))
        b2 = always_redraw(lambda: bloque(1.6, 1.0, ROJO, "m_2").next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[1]))
        tit = T("Choque perfectamente inelástico", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        eqs = VGroup(
            M(r"m_1\vb v_1+m_2\vb v_2=(m_1+m_2)\vb v", size=40),
            M(r"\vb v=\frac{m_1\vb v_1+m_2\vb v_2}{m_1+m_2}", size=44, color=ORO),
            M(r"T_{\text{perd}}=\frac12\,\frac{m_1m_2}{m_1+m_2}\,(\vb v_1-\vb v_2)^2", size=40),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 2.0)
        self.decir("Apliquemos estas leyes a los choques. En un choque perfectamente inelástico los cuerpos quedan "
                   "unidos, como dos bolas de plastilina. Sólo se conserva la cantidad de movimiento.",
                   FadeIn(tit), Create(suelo), FadeIn(b1), FadeIn(b2))
        with self.voz("Igualando la cantidad de movimiento antes y después, obtenemos la velocidad común, que es la "
                      "velocidad del centro de masas.") as d:
            self.play(tt.animate.set_value(3.2), run_time=min(4, d), rate_func=linear)
        self.play(Write(eqs[0]), Write(eqs[1]))
        self.decir("Parte de la energía cinética se pierde: se convierte en energía interna, deformando y calentando "
                   "los cuerpos. Como complemento, esa pérdida puede escribirse con la masa reducida que veremos en el "
                   "parágrafo treinta y uno, por el cuadrado de la velocidad relativa.", Write(eqs[2]))
        b1.clear_updaters()
        b2.clear_updaters()
        self.limpiar()

        tit = T("Choque central perfectamente elástico", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        eqs = VGroup(
            M(r"m_1v_1+m_2v_2=m_1v_1'+m_2v_2'", size=38),
            M(r"\frac{m_1v_1^2}{2}+\frac{m_2v_2^2}{2}=\frac{m_1v_1'^2}{2}+\frac{m_2v_2'^2}{2}", size=38),
            M(r"v_1'=\frac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2},\qquad v_2'=\frac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}", size=38, color=ORO),
        ).arrange(DOWN, buff=0.35).next_to(tit, DOWN, buff=0.4)
        self.decir("En un choque perfectamente elástico no hay pérdida de energía mecánica: se conservan la cantidad "
                   "de movimiento y la energía cinética. Si el choque es central, las velocidades están sobre la "
                   "recta que une los centros.", FadeIn(tit), Write(eqs[0]), Write(eqs[1]))
        self.decir("Resolviendo el sistema se obtienen las velocidades finales.", Write(eqs[2]))
        suelo = Line(LEFT * 6.8, RIGHT * 6.8, color=TENUE).shift(DOWN * 2.6)
        tt = ValueTracker(0)
        tc = 1.5

        def xs(t):
            if t < tc:
                return -4.0 + 2.0 * t, 0.0 + 0.0 * t + 0.0
            return -4.0 + 2.0 * tc, 0.0 + 2.0 * (t - tc)
        b1 = always_redraw(lambda: Circle(radius=0.5, color=AZUL, fill_opacity=0.5).next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[0]))
        b2 = always_redraw(lambda: Circle(radius=0.5, color=ROJO, fill_opacity=0.5).next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[1]))
        lab = X(r"$m_1=m_2$: \textbf{intercambian velocidades}", size=32, color=CIAN).next_to(suelo, DOWN, buff=0.3)
        with self.voz("Un caso notable: si las masas son iguales, los cuerpos intercambian sus velocidades. La bola que "
                      "llega se detiene, y la que estaba quieta sale con la velocidad de la primera.") as d:
            self.play(Create(suelo), FadeIn(b1), FadeIn(b2), FadeIn(lab), run_time=1)
            self.play(tt.animate.set_value(3.2), run_time=min(4, d - 1.2), rate_func=linear)
        b1.clear_updaters()
        b2.clear_updaters()
        nota = X(r"Si $m_2\gg m_1$ y $v_2=0$: $v_1'\approx-v_1$ (rebote en una pared).", size=30).next_to(lab, DOWN, buff=0.2)
        self.decir("Y si el segundo cuerpo es mucho más masivo y está en reposo, como una pared, el primero rebota "
                   "con la misma rapidez y sentido opuesto.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 29
    def s29(self):
        self.seccion(29, "Principio de conservación del momento de la cantidad de movimiento")
        tit = T("Momento angular y momento de una fuerza", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        O = LEFT * 4.5 + DOWN * 2.0
        P = O + np.array([2.6, 1.6, 0])
        r = flecha(O, P, color=ORO)
        p = flecha(P, P + np.array([1.8, -0.4, 0]), color=VERDE)
        lr = M(r"\vb r", color=ORO).next_to(r.get_center(), UL, buff=0.05)
        lp = M(r"\vb p", color=VERDE).next_to(p.get_end(), UP, buff=0.1)
        Od = Dot(O, color=TEXTO)
        lO = M("O", size=30).next_to(Od, DOWN)
        recta = DashedLine(P - np.array([1.8, -0.4, 0]) * 2.5, P + np.array([1.8, -0.4, 0]) * 1.5, color=TENUE)
        u = np.array([1.8, -0.4, 0]) / np.linalg.norm([1.8, -0.4, 0])
        pie = P + np.dot(O - P, u) * u
        brazo = Line(O, pie, color=LILA, stroke_width=4)
        lb = M("l", color=LILA, size=34).next_to(brazo.get_center(), LEFT, buff=0.1)
        sim = X(r"$\vb M$ sale del plano (regla del sacacorchos)", size=26, color=TENUE).next_to(Od, DOWN, buff=0.5).shift(RIGHT * 1.5)
        eqs = VGroup(
            M(r"\vb M=[\vb r\,\vb p]", size=44, color=ORO),
            M(r"\vb N=[\vb r\,\vb F],\qquad N=Fl", size=42),
            M(r"\frac{\dd\vb M}{\dd t}=[\dot{\vb r}\,\vb p]+[\vb r\,\dot{\vb p}]", size=40),
            M(r"[\vb v\,m\vb v]=0\ \Rightarrow\ \frac{\dd\vb M}{\dd t}=\vb N", size=44, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.decir("Para el tercer principio necesitamos dos definiciones. El momento angular de una partícula "
                   "respecto de un punto O es el producto vectorial de su radio vector por su cantidad de movimiento. "
                   "Es un seudovector.", FadeIn(tit), FadeIn(Od), FadeIn(lO), GrowArrow(r), GrowArrow(p), FadeIn(lr),
                   FadeIn(lp), Write(eqs[0]), FadeIn(sim))
        self.decir("Análogamente, el momento de una fuerza respecto de O es erre vectorial efe. Su módulo es la fuerza "
                   "por el brazo, ele: la distancia de O a la recta de acción de la fuerza.",
                   Create(recta), Create(brazo), FadeIn(lb), Write(eqs[1]))
        self.decir("Derivando el momento angular aparecen dos términos. El primero es ve vectorial eme ve, que es "
                   "nulo. El segundo es erre vectorial efe. Resultado: la derivada del momento angular es el momento "
                   "de la fuerza.", Write(eqs[2]), Write(eqs[3]), run_time=2.5)
        self.limpiar()
        c1 = Dot(LEFT * 4.5 + UP * 0.8, radius=0.15, color=AZUL)
        c2 = Dot(LEFT * 1.2 + DOWN * 0.4, radius=0.18, color=ROJO)
        O = LEFT * 5.5 + DOWN * 2.8
        Od = Dot(O, color=TEXTO)
        d = c2.get_center() - c1.get_center()
        f12 = flecha(c1.get_center(), c1.get_center() + d * 0.3, color=AZUL)
        f21 = flecha(c2.get_center(), c2.get_center() - d * 0.3, color=ROJO)
        recta = DashedLine(c1.get_center() - d * 0.8, c2.get_center() + d * 0.8, color=TENUE)
        u = d / np.linalg.norm(d)
        pie = c1.get_center() + np.dot(O - c1.get_center(), u) * u
        brazo = Line(O, pie, color=LILA, stroke_width=4)
        lb = X(r"mismo brazo $l$", size=28, color=LILA).next_to(brazo.get_center(), LEFT, buff=0.15)
        eqs = VGroup(
            X(r"Fuerzas internas: iguales, opuestas y sobre la \emph{misma recta} $\Rightarrow$ sus momentos se anulan por pares.", size=30, ancho=6),
            M(r"\frac{\dd\vb M}{\dd t}=\sum\vb N^{\text{ext}}", size=46, color=ORO),
            X(r"Sistema cerrado: $\vb M=\sum[\vb r_i\vb p_i]=$ const.", size=34, color=ORO),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.8 + UP * 1.0)
        self.decir("Para un sistema, sumamos para todas las partículas. Las fuerzas internas entre dos partículas son "
                   "opuestas y están sobre la misma recta, así que tienen el mismo brazo y sus momentos se anulan por "
                   "pares.", FadeIn(c1), FadeIn(c2), FadeIn(Od), Create(recta), GrowArrow(f12), GrowArrow(f21),
                   Create(brazo), FadeIn(lb), FadeIn(eqs[0]), run_time=3)
        self.decir("Queda que la derivada del momento angular total es la suma de los momentos de las fuerzas "
                   "externas. Y en un sistema cerrado, el momento angular se conserva.", Write(eqs[1]), FadeIn(eqs[2]))
        nota = X(r"Momento respecto de un eje $z$: $M_z$, proyección de $\vb M$ (calculado desde cualquier punto del eje). "
                 r"Si $\sum N_z^{\text{ext}}=0$, se conserva $M_z$.", size=28, ancho=12.5).to_edge(DOWN, buff=0.5)
        self.decir("También se define el momento respecto de un eje como la proyección sobre él; y si el momento "
                   "externo respecto de un eje es nulo, se conserva esa componente. Lo usaremos mucho con el sólido "
                   "rígido.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 30
    def s30(self):
        self.seccion(30, "Movimiento en un campo central de fuerzas")
        eqs = VGroup(
            X(r"$\vb F=f(r)\,\vb e_r\ \Rightarrow\ \vb N=[\vb r\vb F]=0\ \Rightarrow\ \vb M=$ const.", size=32),
            X(r"$\vb r\perp\vb M$ siempre: la trayectoria es \textbf{plana}.", size=32),
            M(r"\frac{\dd S}{\dd t}=\frac12\,|[\vb r\,\vb v]|=\frac{M}{2m}=\text{const}", size=42, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_corner(UR, buff=0.6).shift(DOWN * 0.4)
        self.decir("En un campo central la fuerza está dirigida siempre hacia el centro, así que su momento respecto "
                   "del centro es nulo, y el momento angular es constante.", Write(eqs[0]))
        self.decir("Como el radio vector es siempre perpendicular al vector constante eme mayúscula, el movimiento "
                   "transcurre en un plano fijo.", FadeIn(eqs[1]))
        F = LEFT * 2.2 + DOWN * 1.0
        a, e = 2.4, 0.6
        orb = ParametricFunction(lambda s: F + kepler(s, a, e), t_range=[0, 1, 0.002], color=TENUE, stroke_width=2)
        sol = Dot(F, radius=0.14, color=ORO)
        tt = ValueTracker(0)
        pl = always_redraw(lambda: Dot(F + kepler(tt.get_value(), a, e), radius=0.1, color=AZUL))
        rv = always_redraw(lambda: Line(F, F + kepler(tt.get_value(), a, e), color=AZUL, stroke_width=2))

        def sector(t0, t1, col):
            pts = [F] + [F + kepler(s, a, e) for s in np.linspace(t0, t1, 30)]
            return Polygon(*pts, color=col, fill_color=col, fill_opacity=0.45, stroke_width=1)
        self.decir("Además, el área barrida por el radio vector en un tiempo d te es un medio de erre vectorial ve "
                   "d te. Por tanto, la velocidad areolar es constante: el radio vector barre áreas iguales en tiempos "
                   "iguales. Es la segunda ley de Kepler.", Write(eqs[2]), Create(orb), FadeIn(sol), FadeIn(pl), FadeIn(rv))
        s1 = sector(-0.06, 0.06, VERDE)
        s2 = sector(0.44, 0.56, ROJO)
        with self.voz("Cerca del centro el planeta va deprisa, y lejos, despacio, pero los dos sectores, que "
                      "corresponden a intervalos de tiempo iguales, tienen la misma área.") as d:
            self.play(tt.animate.set_value(1.0), run_time=min(5, d * 0.6), rate_func=linear)
            self.play(FadeIn(s1), FadeIn(s2))
        pl.clear_updaters()
        rv.clear_updaters()
        self.limpiar()
        self.complemento()
        pasos = [
            (r"E=\frac{m\dot r^2}{2}+\frac{mr^2\dot\varphi^2}{2}+U(r)", "Como complemento, combinemos las dos leyes de "
             "conservación. En polares, la energía tiene una parte radial, una transversal y la potencial."),
            (r"E=\frac{m\dot r^2}{2}+\underbrace{\frac{M^2}{2mr^2}+U(r)}_{U_{\text{ef}}(r)}", "Como eme mayúscula es eme "
             "erre cuadrado fi punto, la parte transversal es eme cuadrado sobre dos eme erre cuadrado. El movimiento "
             "radial equivale a un problema unidimensional con una energía potencial efectiva."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=42)
        ax = Axes(x_range=[0, 6, 1], y_range=[-2, 2, 1], x_length=6, y_length=3.2, axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 1.7)
        g = ax.plot(lambda r: 1.0 / r ** 2 - 2.0 / r, x_range=[0.42, 6], color=AZUL)
        lx = M("r", size=30).next_to(ax.x_axis.get_end(), DOWN)
        lu = X(r"$U_{\text{ef}}$", size=28).next_to(ax.y_axis.get_end(), LEFT)
        self.decir("Para la gravitación, la barrera centrífuga impide caer al centro, y la energía efectiva tiene un "
                   "pozo: con energía negativa, la distancia oscila entre dos valores. Son las órbitas elípticas del "
                   "capítulo seis.", Create(ax), Create(g), FadeIn(lx), FadeIn(lu))
        self.fin_complemento()

    # ------------------------------------------------------------------ § 31
    def s31(self):
        self.seccion(31, "Problema de los dos cuerpos")
        pasos = [
            (r"m_1\ddot{\vb r}_1=\vb F_{12},\qquad m_2\ddot{\vb r}_2=-\vb F_{12}", "Dos cuerpos interactúan con una fuerza "
             "central, y nada más actúa sobre ellos. Escribimos la segunda ley para cada uno."),
            (r"\ddot{\vb r}_1-\ddot{\vb r}_2=\left(\frac1{m_1}+\frac1{m_2}\right)\vb F_{12}", "Dividimos por las masas y "
             "restamos. A la izquierda aparece la aceleración relativa, la segunda derivada de erre igual a erre uno "
             "menos erre dos."),
            (r"\mu\,\ddot{\vb r}=\vb F(r),\qquad \mu=\frac{m_1m_2}{m_1+m_2}", "Resulta un problema de un solo cuerpo: una "
             "partícula de masa reducida mu, en un campo central fijo. Si eme dos es mucho mayor que eme uno, mu es "
             "prácticamente eme uno."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=44)
        C = DOWN * 1.4
        m1, m2 = 1.0, 2.5
        tt = ValueTracker(0)

        def rel(t):
            return kepler(t, 2.0, 0.45)

        def p1(t):
            return C + m2 / (m1 + m2) * rel(t) + RIGHT * 0.8 * t

        def p2(t):
            return C - m1 / (m1 + m2) * rel(t) + RIGHT * 0.8 * t
        d1 = always_redraw(lambda: Dot(p1(tt.get_value()), radius=0.1, color=AZUL))
        d2 = always_redraw(lambda: Dot(p2(tt.get_value()), radius=0.16, color=ROJO))
        cm = always_redraw(lambda: Cross(scale_factor=0.1, stroke_color=ORO, stroke_width=4).move_to(C + RIGHT * 0.8 * tt.get_value()))
        tr1 = TracedPath(lambda: p1(tt.get_value()), stroke_color=AZUL, stroke_width=2)
        tr2 = TracedPath(lambda: p2(tt.get_value()), stroke_color=ROJO, stroke_width=2)
        self.add(tr1, tr2)
        self.play(FadeIn(d1), FadeIn(d2), FadeIn(cm), run_time=0.5)
        with self.voz("El centro de masas, la cruz, se mueve con velocidad constante, porque el sistema es cerrado. Y "
                      "respecto de él, los dos cuerpos describen órbitas semejantes, de tamaños inversamente "
                      "proporcionales a sus masas. Así se tratan, por ejemplo, las estrellas dobles o el sistema "
                      "Tierra Luna.") as d:
            self.play(tt.animate.set_value(2.0), run_time=d, rate_func=linear)
        for m in (d1, d2, cm, tr1, tr2):
            m.clear_updaters()

    def final(self):
        self.resumen("Resumen del capítulo III", [
            r"Tres integrales aditivas: $E$ (tiempo homogéneo), $\vb p$ (espacio homogéneo), $\vb M$ (espacio isótropo).",
            r"$T=mv^2/2$; $\dd A=\vb F\dd\vb s$; $A_{12}=T_2-T_1$; potencia $P=\vb F\vb v$.",
            r"Conservativas: $\oint\vb F\dd\vb s=0$; $A_{12}=U_1-U_2$; $\vb F=-\nabla U$.",
            r"$E=T+U_{\text{int}}+U_{\text{ext}}$; $\Delta E=A_{\text{nc}}$. Elástica: $u=E\varepsilon^2/2$, $G\gamma^2/2$.",
            r"Equilibrio: $\dd U/\dd x=0$; mínimo estable, máximo inestable; pozo $\Rightarrow$ movimiento finito.",
            r"$\dd\vb p/\dd t=\sum\vb F^{\text{ext}}$; $\vb p=m\vb v_C$. Choques: inelástico (sólo $\vb p$), elástico ($\vb p$ y $T$).",
            r"$\dd\vb M/\dd t=\sum\vb N^{\text{ext}}$; campo central: órbita plana, $\dd S/\dd t=M/2m$; dos cuerpos: $\mu=m_1m_2/(m_1+m_2)$.",
        ], ["Resumamos el capítulo tres.",
            "Hay tres magnitudes aditivas que se conservan en un sistema cerrado, ligadas a las simetrías del tiempo y "
            "del espacio.",
            "Multiplicando la segunda ley por d ese surgen la energía cinética y el trabajo; para fuerzas "
            "conservativas, la energía potencial, cuyo gradiente cambiado de signo es la fuerza.",
            "La energía mecánica se conserva sin fuerzas no conservativas, y la curva de energía potencial muestra "
            "los equilibrios y los pozos.",
            "Sumando las ecuaciones de las partículas, las fuerzas internas se cancelan: se conserva pe, y con ella "
            "se resuelven los choques.",
            "Multiplicando vectorialmente por erre, se conserva el momento angular: de ahí la ley de las áreas y la "
            "reducción del problema de dos cuerpos con la masa reducida."])
        self.cierre("En el próximo capítulo veremos qué ocurre cuando describimos el movimiento desde sistemas no "
                    "inerciales: las fuerzas de inercia, la centrífuga y la de Coriolis.")
