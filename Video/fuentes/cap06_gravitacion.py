"""Capítulo VI. Gravitación universal (§ 45 – § 48). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def kepler(t, a=3.0, e=0.6):
    Mn = 2 * PI * t
    E = Mn
    for _ in range(40):
        E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
    b = a * np.sqrt(1 - e * e)
    return np.array([a * (np.cos(E) - e), b * np.sin(E), 0])


def orbita(v0, r0=1.2, dt=0.002, tmax=40.0, rmax=7.0):
    """Órbita con GM = 1 lanzada horizontalmente desde (0, r0). Radio terrestre = 1."""
    p = np.array([0.0, r0])
    v = np.array([v0, 0.0])
    pts = [p.copy()]
    t = 0.0

    def acc(q):
        return -q / np.linalg.norm(q) ** 3
    while t < tmax:
        k1v, k1p = acc(p), v
        k2v, k2p = acc(p + 0.5 * dt * k1p), v + 0.5 * dt * k1v
        k3v, k3p = acc(p + 0.5 * dt * k2p), v + 0.5 * dt * k2v
        k4v, k4p = acc(p + dt * k3p), v + dt * k3v
        p = p + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += dt
        pts.append(p.copy())
        r = np.linalg.norm(p)
        if r < 1.0 or r > rmax:
            break
        if len(pts) > 80 and np.linalg.norm(p - pts[0]) < 0.012:
            break
    return np.array(pts)


class Cap06Gravitacion(LeccionPro):
    CAP = "VI"
    TITULO_CAP = "Gravitación universal"

    def construct(self):
        self.portada(
            "VI", "Gravitación universal",
            ["§ 45. Ley de la gravitación universal", "§ 46. Campo gravitatorio",
             "§ 47. Principio de equivalencia", "§ 48. Velocidades cósmicas"],
            ["Capítulo seis: la gravitación universal.",
             "Es la más débil de las cuatro interacciones, treinta y seis órdenes de magnitud por debajo de la "
             "electromagnética, y sin embargo es la que gobierna el universo a gran escala. La razón es doble: es "
             "siempre atractiva y su alcance es infinito.",
             "Veremos cómo Newton la dedujo de las leyes de Kepler, qué es un campo gravitatorio, por qué la igualdad "
             "entre masa inercial y masa gravitatoria es el hecho experimental más profundo de la mecánica, y cuánta "
             "velocidad hace falta para escapar de la Tierra."])
        self.mapa(
            [("Kepler", ["elipses", "áreas", r"$T^2\propto a^3$"], AZUL),
             ("Newton", [r"$F=\gamma\frac{m_1m_2}{r^2}$", "prueba de la Luna", "Cavendish"], ORO),
             ("Campo", [r"$\vb g$, $\varphi$", "capa esférica", "Gauss"], VERDE),
             ("Equivalencia", [r"$m_{\text{in}}=m_{\text{grav}}$", "ascensor", "mareas"], LILA),
             ("Cósmicas", [r"$7{,}9$, $11{,}2$, $16{,}7$ km/s"], ROJO)],
            ["El recorrido es casi histórico.",
             "De las tres leyes empíricas de Kepler a la ley de Newton, pasando por la prueba de la Luna y la medida "
             "de la constante por Cavendish.",
             "Después el concepto de campo, el principio de equivalencia y, como aplicación, las velocidades "
             "cósmicas."])
        self.s45()
        self.s46()
        self.s47()
        self.s48()
        self.final()

    # ================================================================== § 45
    def s45(self):
        self.seccion(45, "Ley de la gravitación universal")
        self.titulo("Las tres leyes de Kepler")
        F = LEFT * 2.6 + DOWN * 0.7
        a, e = 2.5, 0.5
        orb = ParametricFunction(lambda s: F + kepler(s, a, e), t_range=[0, 1, 0.002], color=TENUE, stroke_width=2)
        sol = Dot(F, radius=0.16, color=ORO)
        F2 = F + LEFT * 2 * a * e
        foco2 = Dot(F2, radius=0.06, color=TENUE)
        lf2 = T("otro foco (vacío)", size=18, color=TENUE).next_to(foco2, DOWN, buff=0.12)
        tt = ValueTracker(0)
        pl = always_redraw(lambda: Dot(F + kepler(tt.get_value(), a, e), radius=0.11, color=AZUL))
        rv = always_redraw(lambda: Line(F, F + kepler(tt.get_value(), a, e), color=AZUL, stroke_width=2))
        leyes = VGroup(
            X(r"\textbf{1.ª} Los planetas describen \emph{elipses} con el Sol en uno de los focos.", size=27, ancho=5.1),
            X(r"\textbf{2.ª} El radio vector barre \emph{áreas iguales en tiempos iguales}.", size=27, ancho=5.1),
            X(r"\textbf{3.ª} $T^2/a^3$ es \emph{la misma constante} para todos los planetas del sistema.", size=27, ancho=5.1),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([4.0, 0.9, 0])
        self.decir("Kepler, trabajando sobre las observaciones de Tycho Brahe, destiló tres leyes puramente empíricas. "
                   "Primera: los planetas describen elipses, con el Sol en uno de los focos. El otro foco está vacío, "
                   "lo cual molestó mucho a sus contemporáneos.",
                   Create(orb), FadeIn(sol), FadeIn(foco2), FadeIn(lf2), FadeIn(pl), FadeIn(rv), FadeIn(leyes[0]), run_time=3)
        self.decir("Segunda: el radio vector barre áreas iguales en tiempos iguales. Ya sabemos de dónde sale: es la "
                   "conservación del momento angular, y vale para cualquier fuerza central.",
                   FadeIn(leyes[1]), tt.animate.set_value(1), run_time=4, rate_func=linear)
        self.decir("Y tercera, la que contiene la física nueva: el cuadrado del período dividido por el cubo del "
                   "semieje mayor es la misma constante para todos los planetas. Ésta es la que Newton va a convertir "
                   "en una ley de fuerzas.", FadeIn(leyes[2]), run_time=2.5)
        pl.clear_updaters()
        rv.clear_updaters()
        self.limpiar()
        self.titulo("De Kepler a Newton, en cuatro líneas")
        pasos = [(r"\text{Órbita casi circular:}\quad F=\frac{mv^2}{r}=\frac{4\pi^2mr}{T^2}",
                  "Tomemos una órbita circular, que es una buena aproximación para casi todos los planetas. La fuerza "
                  "es la centrípeta, y sustituyendo la velocidad por dos pi erre sobre te queda esto."),
                 (r"T^2=C\,r^3\ \ (\text{3.ª de Kepler})\ \Rightarrow\ F=\frac{4\pi^2}{C}\cdot\frac{m}{r^2}",
                  "Ahora metemos la tercera ley de Kepler. La dependencia con el cubo del radio cancela una erre y "
                  "deja el inverso del cuadrado. Éste es el momento decisivo: la ley del inverso del cuadrado no se "
                  "postula, se deduce."),
                 (r"\text{3.ª ley de Newton}\ \Rightarrow\ F\ \text{también}\ \propto M",
                  "La fuerza es proporcional a la masa del planeta. Pero por la tercera ley de Newton, la fuerza sobre "
                  "el Sol es igual y opuesta, y por el mismo argumento debe ser proporcional a la masa del Sol. "
                  "Entonces tiene que ser proporcional al producto."),
                 (r"\boxed{\ F=\gamma\,\frac{m_1m_2}{r^2}\ }",
                  "Y queda la ley de la gravitación universal. La palabra universal es la parte audaz: Newton afirmó "
                  "que la misma ley que rige la caída de una manzana rige el movimiento de los planetas. Nadie lo "
                  "había sugerido antes.")]
        self.cadena(pasos, size=34, centro_y=0.1)
        self.limpiar()
        self.complemento()
        self.titulo("Dos precisiones importantes")
        pts = [(r"Newton demostró también el \textbf{recíproco}: una fuerza $\propto1/r^2$ produce \emph{necesariamente} "
                r"cónicas (elipses, parábolas o hipérbolas). La 1.ª ley de Kepler queda así explicada, no sólo "
                r"compatible.",
                "Primera: nosotros hemos ido de Kepler a Newton usando órbitas circulares. Newton demostró también el "
                "recíproco y para órbitas cualesquiera: una fuerza que varía como el inverso del cuadrado produce "
                "necesariamente cónicas. Así, la primera ley de Kepler queda explicada, no sólo acomodada."),
               (r"La 3.ª ley de Kepler no es exacta. Tratando el problema de dos cuerpos (§ 31) sale",
                "Segunda: la tercera ley de Kepler, tal como él la enunció, no es exacta."),
               (r"$T^2=\dfrac{4\pi^2a^3}{\gamma\,(M+m)}$",
                "Al tratar el problema de dos cuerpos con la masa reducida, en el denominador aparece la suma de las "
                "masas. Como la del Sol domina, la constante es casi la misma para todos los planetas, pero no "
                "exactamente. La desviación es medible, y permite pesar los planetas."),
               (r"Y la ley vale para \emph{puntos materiales}. Que valga también para esferas homogéneas, midiendo la "
                r"distancia entre centros, es un \textbf{teorema} que Newton tuvo que demostrar (§ 46).",
                "Y una tercera precisión: la ley se enuncia para puntos materiales. Que valga también para esferas "
                "homogéneas, midiendo entre centros, no es evidente: es un teorema que Newton tardó años en demostrar, "
                "y es parte de la razón por la que retrasó la publicación de los Principia.")]
        self.puntos(pts, size=27, ancho=11.5, buff=0.32)
        self.fin_complemento()
        self.limpiar()
        self.titulo("La prueba de la Luna")
        izq = VGroup(X(r"Aceleración de la Luna, medida:", size=27, ancho=4.4),
                     M(r"w=\frac{4\pi^2r}{T^2}", size=32),
                     M(r"r=3{,}84\cdot10^8\ \text{m}", size=26),
                     M(r"T=27{,}3\ \text{d}=2{,}36\cdot10^6\ \text{s}", size=26),
                     M(r"w\approx2{,}72\cdot10^{-3}\ \text{m/s}^2", size=30, color=ORO))
        izq.arrange(DOWN, buff=0.2)
        der = VGroup(X(r"Aceleración predicha por la ley $1/r^2$:", size=27, ancho=4.4),
                     M(r"\frac{r}{R_\oplus}=\frac{3{,}84\cdot10^8}{6{,}37\cdot10^6}\approx60{,}3", size=28),
                     M(r"w=\frac{g}{60{,}3^2}=\frac{9{,}81}{3636}", size=30),
                     M(r"w\approx2{,}70\cdot10^{-3}\ \text{m/s}^2", size=30, color=VERDE))
        der.arrange(DOWN, buff=0.2)
        cols = self.dos_columnas(izq, der, ("Lo que se observa", "Lo que predice la ley"), (ORO, VERDE),
                          narr="Newton hizo la comprobación con la Luna, y merece la pena rehacerla. Por un lado, su "
                               "aceleración centrípeta medida: con la distancia y el período conocidos, sale dos coma "
                               "siete milímetros por segundo cuadrado. Por otro, la predicción: la Luna está a unos "
                               "sesenta radios terrestres, así que su aceleración debe ser ge dividida por sesenta al "
                               "cuadrado. El acuerdo es excelente.")
        concl = marco(X(r"La fuerza que hace caer una manzana y la que mantiene a la Luna en su órbita son "
                        r"\textbf{la misma}. Por primera vez, el cielo y la Tierra obedecen a una sola ley.",
                        size=29, ancho=10.5), color=ORO)
        concl.move_to([0, -2.80, 0])
        tope = concl.get_top()[1] + 0.3
        destino = cols.copy()
        ajustar(destino, ancho=ANCHO, alto=Y_TOP - tope, centro=np.array([0, (Y_TOP + tope) / 2, 0]))
        self.decir("La conclusión es de las que cambian la historia: la fuerza que hace caer una manzana y la que "
                   "mantiene a la Luna en su órbita son la misma. Por primera vez el cielo y la Tierra obedecían a una "
                   "sola ley.", Transform(cols, destino), FadeIn(concl))
        self.limpiar()
        self.titulo("Cavendish pesa la Tierra (1798)")
        C = LEFT * 3.2 + DOWN * 0.8
        ang = ValueTracker(0)

        def balanza():
            a = ang.get_value()
            u = np.array([np.cos(a), np.sin(a), 0])
            return VGroup(Line(C - 2.0 * u, C + 2.0 * u, color=TEXTO, stroke_width=4),
                          Dot(C + 2.0 * u, radius=0.16, color=AZUL), Dot(C - 2.0 * u, radius=0.16, color=AZUL))
        b = always_redraw(balanza)
        grandes = VGroup(Circle(radius=0.55, color=ROJO, fill_opacity=0.5).move_to(C + np.array([2.0, 0.8, 0])),
                         Circle(radius=0.55, color=ROJO, fill_opacity=0.5).move_to(C + np.array([-2.0, -0.8, 0])))
        hilo = VGroup(Dot(C, radius=0.07, color=TEXTO), Line(C, C + UP * 2.2, color=TENUE, stroke_width=1.5))
        espejo = Line(C + LEFT * 0.3, C + RIGHT * 0.3, color=CIAN, stroke_width=5).rotate(PI / 6).shift(UP * 0.0)
        rayo = VGroup(Line(C + LEFT * 2.8 + UP * 1.8, C, color=ORO, stroke_width=1.5),
                      Line(C, C + RIGHT * 2.9 + UP * 1.5, color=ORO, stroke_width=1.5))
        txt = VGroup(
            X(r"Vista desde arriba: una varilla con dos esferas pequeñas cuelga de un hilo finísimo.", size=27, ancho=5.0),
            X(r"Al acercar dos esferas grandes, la atracción \emph{gravitatoria} tuerce el hilo un ángulo minúsculo, "
              r"amplificado por un rayo de luz reflejado en un espejo.", size=27, ancho=5.0),
            M(r"\gamma=6{,}67\cdot10^{-11}\ \frac{\text{N}\cdot\text{m}^2}{\text{kg}^2}", size=32, color=ORO),
            M(r"g=\frac{\gamma M_\oplus}{R_\oplus^2}\ \Rightarrow\ M_\oplus=\frac{gR_\oplus^2}{\gamma}\approx6\cdot10^{24}\ \text{kg}",
              size=28, color=VERDE),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.9, 0.3, 0])
        self.decir("Faltaba medir la constante. Cavendish lo hizo con una balanza de torsión: una varilla con dos "
                   "esferas pequeñas colgada de un hilo finísimo, vista aquí desde arriba.",
                   FadeIn(b), FadeIn(hilo), FadeIn(txt[0]))
        self.decir("Al acercar dos esferas grandes, la atracción gravitatoria tuerce el hilo un ángulo minúsculo, que "
                   "se amplifica con un rayo de luz reflejado en un espejo. Conociendo la rigidez del hilo se obtiene "
                   "la fuerza, y de ella gamma.",
                   FadeIn(grandes), Create(rayo), FadeIn(txt[1]), ang.animate.set_value(0.13), run_time=3)
        self.decir("El valor es seis coma seis siete por diez a la menos once, en unidades del sistema internacional. "
                   "Es tan pequeño que la atracción entre dos personas de setenta kilos separadas un metro vale unas "
                   "tres diezmillonésimas de newton: el peso de una mota de polvo. Y con gamma conocida, la fórmula "
                   "de ge permite despejar la masa de la "
                   "Tierra: seis por diez a la veinticuatro kilogramos. Por eso el experimento se conoce como pesar la "
                   "Tierra.", FadeIn(txt[2:]), run_time=4)
        b.clear_updaters()
        self.limpiar()

    # ================================================================== § 46
    def s46(self):
        self.seccion(46, "Campo gravitatorio")
        self.titulo("Del «a distancia» al campo")
        C = LEFT * 3.4 + DOWN * 0.6
        masa = Circle(radius=0.5, color=ORO, fill_opacity=0.85).move_to(C)
        campo = VGroup()
        for r in (1.25, 2.0, 2.8):
            for k in range(12):
                a = k * PI / 6 + (0.26 if r == 2.0 else 0)
                p = C + r * np.array([np.cos(a), np.sin(a), 0])
                largo = 1.45 / r ** 2 * 1.6
                campo.add(flecha(p, p - largo * np.array([np.cos(a), np.sin(a), 0]), color=AZUL, grosor=3))
        eqs = VGroup(
            X(r"Una masa modifica el espacio que la rodea creando un \textbf{campo}; es el campo el que actúa sobre "
              r"las demás masas. Esto resuelve el problema de la «acción a distancia».", size=27, ancho=5.1),
            M(r"\vb g=\frac{\vb F}{m}=-\gamma\frac{M}{r^2}\,\vb e_r", size=34),
            M(r"\varphi=\frac{U}{m}=-\gamma\frac{M}{r},\qquad \vb g=-\nabla\varphi", size=32),
            X(r"$\vb g$ coincide con la \emph{aceleración de caída libre}: ahí está, otra vez, la igualdad de las dos "
              r"masas.", size=27, ancho=5.1, color=CIAN),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT).move_to([3.9, 0.4, 0])
        self.decir("La idea de campo resuelve una incomodidad que el propio Newton reconocía: cómo puede un cuerpo "
                   "actuar sobre otro a través del vacío. La respuesta es que la masa modifica el espacio a su "
                   "alrededor creando un campo, y es el campo, localmente, el que actúa.",
                   FadeIn(masa), LaggedStart(*[GrowArrow(f) for f in campo], lag_ratio=0.02), FadeIn(eqs[0]), run_time=3)
        self.decir("El campo se caracteriza por su intensidad, la fuerza por unidad de masa, y por su potencial, la "
                   "energía potencial por unidad de masa. La intensidad es menos el gradiente del potencial, como "
                   "siempre. Y fíjate en un detalle: la intensidad del campo gravitatorio coincide numéricamente con "
                   "la aceleración de caída libre. Ahí está otra vez, escondida, la igualdad de las dos masas.",
                   FadeIn(eqs[1:]), run_time=4)
        self.limpiar()
        self.titulo("El teorema de la capa esférica")
        C1, C2 = LEFT * 3.5 + UP * 0.3, RIGHT * 3.5 + UP * 0.3
        capa1 = Circle(radius=1.5, color=AZUL, stroke_width=6).move_to(C1)
        p1 = Dot(C1 + RIGHT * 2.5, radius=0.1, color=ORO)
        f1 = flecha(C1 + RIGHT * 2.5, C1 + RIGHT * 1.7, color=VERDE, grosor=4)
        eq1 = M(r"g=\frac{\gamma M}{r^2}", size=32, color=VERDE).next_to(capa1, DOWN, buff=1.6)
        capa2 = Circle(radius=1.5, color=AZUL, stroke_width=6).move_to(C2)
        p2 = Dot(C2 + RIGHT * 0.7 + UP * 0.3, radius=0.1, color=ORO)
        conos = VGroup()
        for s_ in (1, -1):
            for ang in (0.0,):
                a1 = ang + s_ * 0.33
                conos.add(Line(p2.get_center(), C2 + 1.5 * np.array([np.cos(a1 + (0 if s_ > 0 else PI)),
                                                                     np.sin(a1 + (0 if s_ > 0 else PI)), 0]),
                               color=TENUE, stroke_width=1.5))
                a2 = ang - s_ * 0.33
                conos.add(Line(p2.get_center(), C2 + 1.5 * np.array([np.cos(a2 + (0 if s_ > 0 else PI)),
                                                                     np.sin(a2 + (0 if s_ > 0 else PI)), 0]),
                               color=TENUE, stroke_width=1.5))
        eq2 = M(r"g=0", size=38, color=ROJO).next_to(capa2, DOWN, buff=1.6)
        l1 = T("fuera", size=24, color=TENUE).next_to(capa1, UP, buff=0.3)
        l2 = T("dentro", size=24, color=TENUE).next_to(capa2, UP, buff=0.3)
        self.decir("Newton demostró dos resultados sobre una capa esférica homogénea. Fuera de ella, el campo es "
                   "exactamente el mismo que si toda la masa estuviera concentrada en el centro. Eso es lo que "
                   "autoriza a tratar al Sol, a la Tierra o a una bola de plomo como puntos materiales.",
                   FadeIn(capa1), FadeIn(p1), GrowArrow(f1), FadeIn(eq1), FadeIn(l1), run_time=3)
        self.decir("Y dentro de ella, el campo es exactamente cero, en todos los puntos, no sólo en el centro. La "
                   "razón geométrica es elegante: dos conos opuestos desde el punto recortan en la capa dos trozos "
                   "cuyas masas crecen con el cuadrado de la distancia, exactamente igual que disminuye la atracción. "
                   "Los dos efectos se cancelan de forma exacta, y eso ocurre sólo porque la ley es del inverso del "
                   "cuadrado.", FadeIn(capa2), FadeIn(p2), Create(conos), FadeIn(eq2), FadeIn(l2), run_time=4.5)
        self.limpiar()
        self.titulo("El campo de una esfera maciza")
        ax, g = grafica([0, 4.5, 1], [0, 1.25, 0.5], "r", "g", 6.4, 3.6, centro=LEFT * 2.9 + DOWN * 0.7)
        g_in = ax.plot(lambda r: r, x_range=[0, 1], color=VERDE, stroke_width=4)
        g_out = ax.plot(lambda r: 1 / r ** 2, x_range=[1, 4.5], color=AZUL, stroke_width=4)
        Rl = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1), color=TENUE)
        lR = M("R", size=28).next_to(ax.c2p(1, 0), DOWN, buff=0.1)
        txt = VGroup(
            X(r"\textbf{Fuera}: $g=\dfrac{\gamma M}{r^2}$, como un punto en el centro.", size=27, ancho=4.9, color=AZUL),
            X(r"\textbf{Dentro}: sólo atrae la masa \emph{interior} (las capas exteriores no contribuyen):",
              size=27, ancho=4.9, color=VERDE),
            M(r"g=\frac{\gamma M(r)}{r^2}=\frac{\gamma M r}{R^3}\ \propto r", size=30, color=VERDE),
            X(r"El máximo está \emph{en la superficie}. En el centro, $g=0$.", size=27, ancho=4.9, color=CIAN),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.0, 0.4, 0])
        self.decir("Combinando los dos resultados para una esfera maciza, dividida en capas: fuera, el campo decrece "
                   "como el inverso del cuadrado. Dentro, sólo atraen las capas interiores al punto, y el campo "
                   "resulta proporcional a la distancia al centro.",
                   Create(g), Create(Rl), FadeIn(lR), Create(g_out), Create(g_in), FadeIn(txt[:3]), run_time=3.5)
        self.decir("De modo que el campo es máximo justo en la superficie, y en el centro de la Tierra la gravedad "
                   "es cero. Si cavaras un pozo hasta el centro, flotarías.", FadeIn(txt[3]))
        self.limpiar()
        self.complemento()
        self.titulo("Dos regalos")
        izq = VGroup(T("Ley de Gauss para la gravedad", size=27, color=CIAN, bold=True),
                     M(r"\oint\vb g\,\dd\vb S=-4\pi\gamma\,M_{\text{int}}", size=30),
                     X(r"Con ella, los teoremas de la capa esférica salen en \emph{dos líneas}, sin integrar: basta "
                       r"tomar una superficie esférica y usar la simetría.", size=26, ancho=4.5))
        izq.arrange(DOWN, buff=0.22)
        der = VGroup(T("Un túnel a través de la Tierra", size=27, color=ORO, bold=True),
                     M(r"F=-\frac{\gamma M m}{R^3}\,r=-k\,r", size=30),
                     X(r"¡Fuerza proporcional al desplazamiento! El movimiento sería \textbf{armónico} (cap. VII), con "
                       r"período $T=2\pi\sqrt{R^3/\gamma M}\approx84$ min, \emph{independiente} de por dónde se "
                       r"perfore.", size=26, ancho=4.5))
        der.arrange(DOWN, buff=0.22)
        self.dos_columnas(izq, der, ("", ""), (CIAN, ORO),
                          narr="Dos complementos que merecen la pena. El primero: existe una ley de Gauss para la "
                               "gravedad, análoga a la de la electrostática, con la que los teoremas de la capa "
                               "esférica se demuestran en dos líneas usando sólo la simetría. El segundo: como dentro "
                               "de la Tierra la fuerza es proporcional a la distancia al centro, un cuerpo que cayera "
                               "por un túnel haría un movimiento armónico, con un período de unos ochenta y cuatro "
                               "minutos, y lo curioso es que ese período es el mismo sea cual sea la dirección del "
                               "túnel. Es también el período de un satélite rasante.")
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 47
    def s47(self):
        self.seccion(47, "Principio de equivalencia")
        self.titulo("Dos masas con el mismo nombre")
        pasos = [(r"m_{\text{in}}\,\vb w=\vb F\qquad\text{(inercia: 2.ª ley)}",
                  "La masa aparece en la física con dos papeles lógicamente independientes. En la segunda ley mide la "
                  "resistencia a cambiar de velocidad: es la masa inercial."),
                 (r"\vb F=m_{\text{grav}}\,\vb g_{\text{campo}}\qquad\text{(carga gravitatoria)}",
                  "En la ley de gravitación mide la intensidad con que el cuerpo responde al campo gravitatorio y lo "
                  "crea: es una especie de carga, la masa gravitatoria. Nada obliga, a priori, a que sean la misma."),
                 (r"\vb w=\frac{m_{\text{grav}}}{m_{\text{in}}}\,\vb g_{\text{campo}}",
                  "Al combinar ambas, la aceleración de un cuerpo en un campo gravitatorio depende del cociente de "
                  "sus dos masas."),
                 (r"\text{Experimento (Galileo): todos los cuerpos caen igual}\ \Rightarrow\ \frac{m_{\text{grav}}}{m_{\text{in}}}=\text{const}",
                  "Pero el experimento dice que todos los cuerpos caen con la misma aceleración, sea cual sea su "
                  "masa, su forma o su composición. Luego ese cociente es universal."),
                 (r"\Rightarrow\ m_{\text{in}}=m_{\text{grav}}\ \ \text{(eligiendo las unidades)}",
                  "Y eligiendo adecuadamente las unidades, las dos masas son iguales. Esto no es una definición ni una "
                  "tautología: es el resultado de un experimento, y podría haber salido de otro modo.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()
        self.titulo("Con qué precisión se ha comprobado")
        t = tabla([[r"Galileo, Newton", r"$\sim10^{-3}$", r"planos inclinados, péndulos"],
                   [r"Eötvös (1890--1922)", r"$\sim10^{-9}$", r"balanza de torsión"],
                   [r"Dicke, Braginsky (1960--70)", r"$\sim10^{-11}$--$10^{-12}$", r"torsión con el Sol"],
                   [r"\emph{Lunar Laser Ranging}", r"$\sim10^{-13}$", r"Tierra y Luna cayendo al Sol"],
                   [r"MICROSCOPE (2022)", r"$\sim10^{-15}$", r"satélite en caída libre"]],
                  cabeceras=["Experimento", "Cota en $\\Delta m/m$", "Método"],
                  colores=[TEXTO, ORO, TENUE], size=26)
        ajustar(t, ancho=12.4, alto=3.6, centro=np.array([0, 0.9, 0]))
        self.decir("Y se ha comprobado con una precisión que impresiona. Eötvös llegó a una parte en mil millones; los "
                   "experimentos de torsión modernos, a una parte en cien mil millones; y el satélite Microscope, en "
                   "dos mil veintidós, a una parte en mil billones. Las tres últimas filas son posteriores al libro, "
                   "así que las marco como complemento.", FadeIn(t), run_time=4)
        s = sutileza(r"Es el hecho experimental mejor comprobado de toda la mecánica, y el único que no tiene "
                     r"explicación \emph{dentro} de la teoría de Newton: en ella es una coincidencia asombrosa. "
                     r"Einstein decidió que una coincidencia tan perfecta debía ser un \textbf{principio}.", ancho=10.5)
        s.move_to([0, -2.3, 0])
        self.decir("Lo notable es que, dentro de la teoría de Newton, esta igualdad es una coincidencia sin "
                   "explicación. Einstein decidió que una coincidencia tan perfecta no podía ser casual, y la elevó a "
                   "principio.", FadeIn(s))
        self.limpiar()
        self.titulo("El ascensor de Einstein")
        C1, C2 = LEFT * 3.4 + DOWN * 0.5, RIGHT * 3.4 + DOWN * 0.5
        cab1 = Rectangle(width=2.8, height=3.6, color=TEXTO).move_to(C1)
        cab2 = Rectangle(width=2.8, height=3.6, color=TEXTO).move_to(C2)
        tierra = Arc(radius=5.0, start_angle=PI / 2 - 0.35, angle=0.7, color=VERDE, stroke_width=6).move_to(C1 + DOWN * 6.9)
        g1 = flecha(C1 + LEFT * 1.9 + UP * 0.6, C1 + LEFT * 1.9 + DOWN * 0.6, color=ROJO)
        lg1 = M(r"\vb g", size=28, color=ROJO).next_to(g1, LEFT, buff=0.08)
        w2 = flecha(C2 + RIGHT * 1.9 + DOWN * 0.6, C2 + RIGHT * 1.9 + UP * 0.6, color=VERDE)
        lw2 = M(r"\vb w_0=-\vb g", size=26, color=VERDE).next_to(w2, RIGHT, buff=0.08)
        cohete = VGroup(*[Line(C2 + DOWN * 1.8 + LEFT * 0.6 + RIGHT * 0.6 * i,
                               C2 + DOWN * 2.6 + LEFT * 0.6 + RIGHT * 0.6 * i, color=ORO) for i in range(3)])
        t = ValueTracker(0)
        b1 = always_redraw(lambda: Dot(C1 + UP * (1.3 - 0.5 * 1.55 * min(t.get_value(), 1.65) ** 2),
                                       radius=0.13, color=AZUL))
        b2 = always_redraw(lambda: Dot(C2 + UP * (1.3 - 0.5 * 1.55 * min(t.get_value(), 1.65) ** 2),
                                       radius=0.13, color=AZUL))
        l1 = T("En reposo sobre la Tierra", size=23).next_to(cab1, UP, buff=0.2)
        l2 = T("En el espacio, acelerando con g", size=23).next_to(cab2, UP, buff=0.2)
        self.decir("Imaginemos dos cabinas cerradas. Una está en reposo sobre la Tierra; la otra, muy lejos de toda "
                   "masa, es arrastrada por un cohete con aceleración exactamente igual a ge.",
                   Create(cab1), Create(cab2), Create(tierra), GrowArrow(g1), FadeIn(lg1), GrowArrow(w2), FadeIn(lw2),
                   FadeIn(cohete), FadeIn(l1), FadeIn(l2), FadeIn(b1), FadeIn(b2), run_time=3.5)
        with self.voz("Si en ambas soltamos una pelota, cae exactamente igual: con la misma aceleración y el mismo "
                      "tiempo. En la segunda cabina, la fuerza de inercia, que es proporcional a la masa, imita a la "
                      "gravedad de forma perfecta. Y la imita precisamente porque las dos masas son iguales.") as d:
            self.play(t.animate.set_value(1.65), run_time=min(2.6, d), rate_func=linear)
        b1.clear_updaters()
        b2.clear_updaters()
        prin = marco(X(r"\textbf{Principio de equivalencia}: dentro de una región \emph{pequeña}, ningún experimento "
                       r"permite distinguir un campo gravitatorio uniforme de un sistema acelerado. Y al revés: una "
                       r"cabina en \textbf{caída libre} es, localmente, un sistema inercial.", size=28, ancho=11.0),
                     color=ORO)
        prin.move_to([0, 2.05, 0])
        cabinas = VGroup(cab1, cab2, tierra, g1, lg1, w2, lw2, cohete, b1, b2)
        self.decir("Éste es el principio de equivalencia. Y su formulación más útil es la inversa: una cabina en caída "
                   "libre es, localmente, un sistema inercial. Por eso los astronautas flotan: no están lejos de la "
                   "gravedad terrestre, que allí vale casi el noventa por ciento de la de la superficie. Están "
                   "cayendo.", FadeOut(l1), FadeOut(l2), cabinas.animate.shift(DOWN * 0.22),
                   FadeIn(prin), run_time=3.5)
        self.limpiar()
        self.titulo("Por qué «localmente»: las fuerzas de marea")
        C = LEFT * 3.3 + DOWN * 0.4
        M0 = C + DOWN * 4.2
        s_ = ValueTracker(0)
        N = 12

        def nube():
            k = s_.get_value()
            g = VGroup()
            for i in range(N):
                a = 2 * PI * i / N
                u = np.array([np.cos(a), np.sin(a), 0])
                # deformación de marea: estiramiento radial (hacia la masa) y compresión transversal
                d = u + k * np.array([-0.5 * u[0], 1.0 * u[1], 0])
                g.add(Dot(C + 1.55 * d, radius=0.085, color=AZUL))
            return g
        nb = always_redraw(nube)
        centro = Dot(C, radius=0.06, color=ORO)
        masa = VGroup(Circle(radius=0.55, color=VERDE, fill_opacity=0.7).move_to(M0),
                      T("M", size=26).move_to(M0))
        flechas_m = VGroup(*[flecha(C + 1.55 * np.array([np.cos(2 * PI * i / N), np.sin(2 * PI * i / N), 0]),
                                    C + 1.55 * np.array([np.cos(2 * PI * i / N), np.sin(2 * PI * i / N), 0])
                                    + 0.55 * np.array([-0.5 * np.cos(2 * PI * i / N), 1.0 * np.sin(2 * PI * i / N), 0]),
                                    color=ROJO, grosor=3) for i in range(N)])
        txt = VGroup(
            X(r"El campo real \textbf{no es uniforme}: converge hacia la masa y es más intenso cerca de ella.",
              size=27, ancho=5.0),
            M(r"\delta\vb g=\frac{\gamma M}{r^3}\left(3(\vb n\,\delta\vb r)\vb n-\delta\vb r\right)", size=30),
            X(r"Una nube esférica en caída libre se \emph{alarga} en la dirección de la masa y se \emph{estrecha} en "
              r"las perpendiculares: son las \textbf{fuerzas de marea}.", size=27, ancho=5.0, color=ROJO),
            X(r"Un sistema acelerado uniforme \emph{no} produce mareas. Por eso la equivalencia sólo vale en una "
              r"región pequeña: es \textbf{local}.", size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([3.9, 0.3, 0])
        self.decir("Pero la equivalencia tiene un límite, y es importante entenderlo. El campo gravitatorio real no es "
                   "uniforme: converge hacia la masa y es más intenso cerca de ella.",
                   FadeIn(nb), FadeIn(centro), FadeIn(masa), FadeIn(txt[0]))
        with self.voz("Si soltamos una nube esférica de partículas, todas caen, pero las de abajo caen un poco más "
                      "deprisa y las de los lados convergen. Respecto del centro, la nube se alarga en la dirección de "
                      "la masa y se estrecha en las perpendiculares. Son las fuerzas de marea, y son las que elevan "
                      "dos mareas al día en los océanos.") as d:
            self.play(FadeIn(txt[1]), FadeIn(flechas_m), run_time=1.2)
            self.play(s_.animate.set_value(0.55), FadeIn(txt[2]), run_time=min(3, d - 1.5))
        nb.clear_updaters()
        self.decir("Un sistema acelerado uniformemente no produce nada de esto. Por eso la equivalencia sólo vale en "
                   "una región pequeña, donde las mareas sean despreciables: es estrictamente local. Y ahí está la "
                   "semilla de la relatividad general: la gravedad real no es una fuerza que se pueda hacer "
                   "desaparecer en todas partes a la vez, sino una curvatura.", FadeIn(txt[3]), run_time=3.5)
        self.limpiar()
        self.complemento()
        pts = [(r"La luz se \textbf{curva} al pasar cerca del Sol (confirmado en el eclipse de 1919).",
                "El principio de equivalencia predice consecuencias que Newton no podía imaginar. La primera: la luz "
                "se curva al pasar cerca de una masa, confirmado en el eclipse de mil novecientos diecinueve."),
               (r"\textbf{Corrimiento gravitatorio}: un reloj marcha más despacio cuanto más abajo está en un campo "
                r"gravitatorio ($\Delta\nu/\nu=gh/c^2$). Medido por Pound y Rebka en 1960, en 22 m de torre.",
                "La segunda: un reloj marcha más despacio cuanto más abajo está en un campo gravitatorio. El efecto "
                "fue medido por Pound y Rebka en mil novecientos sesenta usando sólo veintidós metros de altura."),
               (r"Los relojes de los satélites \textbf{GPS} adelantan $\sim38\ \mu$s al día por efectos relativistas; "
                r"sin corregirlos, el error de posición crecería $\sim10$ km cada día.",
                "Y la tercera, que usas a diario: los relojes de los satélites de navegación adelantan unos treinta y "
                "ocho microsegundos al día por efectos relativistas. Si no se corrigieran, el error de posición "
                "crecería unos diez kilómetros cada día. La relatividad general está dentro de tu teléfono.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.38)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 48
    def s48(self):
        self.seccion(48, "Velocidades cósmicas")
        pasos = [(r"\frac{mv_1^2}{R}=mg\ \Rightarrow\ v_1=\sqrt{gR}\approx7{,}9\ \text{km/s}",
                  "La primera velocidad cósmica es la de una órbita circular rasante. La gravedad hace de fuerza "
                  "centrípeta, y la masa se cancela. Salen siete coma nueve kilómetros por segundo; una vuelta dura "
                  "unos ochenta y cuatro minutos, el mismo número que salió en el túnel."),
                 (r"E=\frac{mv_2^2}{2}-\frac{\gamma Mm}{R}=0\ \Rightarrow\ v_2=\sqrt{\frac{2\gamma M}{R}}=\sqrt{2gR}",
                  "La segunda es la de escape. La condición es que la energía total sea al menos cero: con energía "
                  "negativa el cuerpo está ligado, y vuelve."),
                 (r"v_2=\sqrt2\,v_1\approx11{,}2\ \text{km/s}",
                  "Resulta raíz de dos veces la primera: once coma dos kilómetros por segundo. Y observa que no "
                  "depende de la dirección del lanzamiento, porque la energía es un escalar."),
                 (r"v_3\approx16{,}7\ \text{km/s}",
                  "Y la tercera, la necesaria para escapar del sistema solar, es de unos dieciséis coma siete "
                  "kilómetros por segundo, aprovechando que la Tierra ya nos lleva a casi treinta kilómetros por "
                  "segundo alrededor del Sol.")]
        self.cadena(pasos, size=34, centro_y=0.0)
        self.limpiar()
        self.titulo("El cañón de Newton")
        C = LEFT * 2.6 + UP * 0.8
        esc = 1.35
        r0 = 1.2
        tierra = Circle(radius=esc, color=AZUL, fill_opacity=0.35).move_to(C)
        monte = Polygon(C + UP * esc * 0.97 + LEFT * 0.45, C + UP * esc * r0, C + UP * esc * 0.97 + RIGHT * 0.45,
                        color=VERDE, fill_opacity=1, stroke_width=0)
        vc = 1 / np.sqrt(r0)
        casos = [(0.8, ROJO, r"$v<v_1$: cae"), (vc, VERDE, r"$v=v_1$: circunferencia"),
                 (1.03, ORO, r"$v_1<v<v_2$: elipse"), (np.sqrt(2 / r0), LILA, r"$v=v_2$: parábola"),
                 (1.45, CIAN, r"$v>v_2$: hipérbola")]
        leyenda = VGroup()
        curvas = VGroup()
        for v, col, txt in casos:
            pts = orbita(v, r0=r0, rmax=7.0)
            pts3 = [C + esc * np.array([p[0], p[1], 0]) for p in pts[::5]]
            pts3 = [p for p in pts3 if abs(p[0]) < 7.2 and -4.0 < p[1] < 3.5] or pts3[:2]
            curvas.add(VMobject(color=col, stroke_width=3).set_points_smoothly(pts3))
            leyenda.add(X(txt, size=27, color=col))
        leyenda.arrange(DOWN, buff=0.22, aligned_edge=LEFT).to_corner(DL, buff=0.5)
        self.decir("Newton imaginó un cañón en lo alto de una montaña disparando horizontalmente con velocidades cada "
                   "vez mayores. Es, probablemente, el experimento mental más fértil de la historia de la física.",
                   FadeIn(tierra), FadeIn(monte))
        frases = ["Con poca velocidad el proyectil cae a tierra, describiendo un arco.",
                  "Con la primera velocidad cósmica da la vuelta completa en una circunferencia. No ha dejado de "
                  "caer: cae exactamente a la misma velocidad a la que la Tierra se curva bajo él.",
                  "Con más velocidad, la órbita se abre en una elipse cada vez más alargada.",
                  "Con la segunda velocidad cósmica la trayectoria es una parábola y el cuerpo ya no vuelve.",
                  "Y con más velocidad todavía, una hipérbola."]
        for cur, ley, fr in zip(curvas, leyenda, frases):
            with self.voz(fr) as d:
                self.play(Create(cur), FadeIn(ley), run_time=min(max(d * 0.75, 1.5), 4), rate_func=linear)
        nota = marco(X(r"La clasificación depende sólo del \textbf{signo de la energía}: \ $E<0$ elipse (ligado), "
                       r"\ $E=0$ parábola, \ $E>0$ hipérbola (libre).", size=27, ancho=4.3), color=ORO)
        nota.move_to([4.9, 1.8, 0])
        self.decir("Y todo se resume en el signo de la energía total: negativa, órbita cerrada; nula, parábola; "
                   "positiva, hipérbola.", FadeIn(nota))
        self.limpiar()
        self.complemento()
        bh = marco(VGroup(
            T("Una extrapolación sugerente", size=28, color=CIAN, bold=True),
            X(r"¿Qué pasa si la velocidad de escape de un cuerpo alcanza la de la luz?", size=28, ancho=10.0),
            M(r"\sqrt{\frac{2\gamma M}{R}}=c\quad\Longrightarrow\quad R_g=\frac{2\gamma M}{c^2}", size=36, color=CIAN),
            X(r"Para la masa del Sol da unos 3 km; para la de la Tierra, 9 mm. Es el \textbf{radio de "
              r"Schwarzschild}, y coincide \emph{numéricamente} con el que da la relatividad general.", size=27, ancho=10.0),
            X(r"\emph{Honestidad}: el cálculo newtoniano no es correcto (la luz no es un proyectil que frena), pero el "
              r"número acierta. Michell y Laplace ya lo hicieron en el siglo XVIII.", size=26, ancho=10.0, color=TENUE),
        ).arrange(DOWN, buff=0.2), color=CIAN)
        bh.move_to([0, 0.2, 0])
        self.decir("Y una extrapolación que conviene conocer, con una advertencia. Si imponemos que la velocidad de "
                   "escape iguale a la de la luz, sale un radio característico: dos gamma eme sobre ce cuadrado. Para "
                   "la masa del Sol son unos tres kilómetros; para la de la Tierra, nueve milímetros. Es el radio de "
                   "Schwarzschild de un agujero negro, y coincide numéricamente con el que da la relatividad general. "
                   "Pero seamos honestos: el razonamiento newtoniano no es correcto, porque la luz no es un proyectil "
                   "que se va frenando. Que el número acierte es una feliz casualidad que ya advirtieron Michell y "
                   "Laplace en el siglo dieciocho.", FadeIn(bh), run_time=5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo VI", [
            ("Kepler", [r"Elipses con el Sol en un foco", r"$\dd S/\dd t=$ const",
                        r"$T^2=\dfrac{4\pi^2a^3}{\gamma(M+m)}$"]),
            ("Newton", [r"$F=\gamma\dfrac{m_1m_2}{r^2}$",
                        r"$\gamma=6{,}67\cdot10^{-11}$ N$\cdot$m$^2$/kg$^2$ (Cavendish)",
                        r"$M_\oplus=gR_\oplus^2/\gamma\approx6\cdot10^{24}$ kg"]),
            ("Campo", [r"$\vb g=-\gamma M\vb e_r/r^2$; \ $\varphi=-\gamma M/r$",
                       r"Capa esférica: fuera como un punto, dentro $g=0$",
                       r"Esfera maciza: $g\propto r$ dentro"]),
            ("Equivalencia", [r"$m_{\text{in}}=m_{\text{grav}}$ hasta $\sim10^{-15}$",
                              r"Campo uniforme $\equiv$ sistema acelerado (\emph{local})",
                              r"Mareas: $\delta g\propto\gamma M/r^3$"]),
            ("Cósmicas", [r"$v_1=\sqrt{gR}\approx7{,}9$ km/s",
                          r"$v_2=\sqrt{2gR}\approx11{,}2$ km/s", r"$v_3\approx16{,}7$ km/s"]),
            ("Órbitas", [r"$E<0$ elipse; \ $E=0$ parábola; \ $E>0$ hipérbola",
                         r"$R_g=2\gamma M/c^2$ (extrapolación)"]),
        ], ["Recojamos el capítulo.",
            "De las leyes empíricas de Kepler salió la ley del inverso del cuadrado, y de ella, con la tercera ley de "
            "Newton, la gravitación universal. Cavendish midió la constante y pesó la Tierra.",
            "El concepto de campo resuelve la acción a distancia, y los teoremas de la capa esférica justifican tratar "
            "los planetas como puntos.",
            "La igualdad entre masa inercial y gravitatoria, comprobada hasta una parte en mil billones, lleva al "
            "principio de equivalencia, válido localmente: lo que delata a la gravedad verdadera son las mareas.",
            "Y las velocidades cósmicas, con la clasificación de las órbitas según el signo de la energía."])
        self.cierre("Hemos visto un movimiento que se repite: la órbita cerrada. En el capítulo siete estudiaremos la "
                    "repetición en su forma más pura y más universal: el movimiento vibratorio.")
