"""Capítulo IX. Hidrodinámica (§ 72 – § 77) y complemento sobre cuerpos en fluidos."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def linea_corriente_cilindro(c, R=1.0, x0=-6.5, x1=6.5, n=240):
    """Línea de corriente psi = U*y*(1 - R^2/r^2) = c (flujo potencial alrededor de un cilindro)."""
    pts = []
    for x in np.linspace(x0, x1, n):
        lo = np.sqrt(max(R * R - x * x, 0)) + 1e-6
        hi = abs(c) + R + 2
        f = lambda y: y * (1 - R * R / (x * x + y * y)) - abs(c)
        for _ in range(60):
            m = 0.5 * (lo + hi)
            if f(m) > 0:
                hi = m
            else:
                lo = m
        pts.append([x, np.sign(c) * 0.5 * (lo + hi), 0])
    return np.array(pts)


class Cap09Hidrodinamica(Leccion):
    CAP = "IX"
    TITULO_CAP = "Hidrodinámica"

    def construct(self):
        self.portada(
            "IX", "Hidrodinámica",
            ["Introducción: fluidos, presión e hidrostática",
             "§ 72. Líneas y tubos de corriente. Continuidad del flujo", "§ 73. Ecuación de Bernoulli",
             "§ 74. Salida de un líquido por un orificio", "§ 75. Fuerzas de rozamiento interno",
             "§ 76. Corrientes laminar y turbulenta", "§ 77. Corriente de un líquido por un tubo redondo",
             "Complemento: cuerpos que se mueven en un fluido"],
            ["Capítulo nueve: la hidrodinámica, el movimiento de los líquidos.",
             "Empezaremos repasando la presión y la hidrostática, que hacen falta para entender el resto. Luego, la "
             "continuidad del flujo, la ecuación de Bernoulli, la salida por un orificio, la viscosidad, los regímenes "
             "laminar y turbulento, y la corriente por un tubo.",
             "El índice que compartiste termina en el parágrafo setenta y siete; al final añadimos, como complemento, el "
             "movimiento de cuerpos dentro de un fluido."])
        self.intro()
        self.s72()
        self.s73()
        self.s74()
        self.s75()
        self.s76()
        self.s77()
        self.cuerpos()
        self.final()

    # ------------------------------------------------------------------ intro
    def intro(self):
        self.seccion(None, "Repaso: fluidos, presión e hidrostática",
                     "Antes de empezar: fluidos, presión e hidrostática.")
        self.complemento("Repaso previo")
        self.lista([
            (r"\textbf{Fluido}: líquido o gas. Se trata como un medio continuo, caracterizado por su densidad $\rho$ y su "
             r"presión $p$ en cada punto.",
             "Llamamos fluidos a los líquidos y los gases. Los tratamos como medios continuos, descritos en cada punto por su "
             "densidad ro y su presión pe."),
            (r"\textbf{Presión}: $p=\dfrac{\dd F_n}{\dd S}$ (fuerza normal por unidad de área); en un fluido en reposo no depende "
             r"de la orientación de la superficie (Pascal). Unidad: pascal, 1 Pa $=$ 1 N/m$^2$.",
             "La presión es la fuerza normal por unidad de área. En un fluido en reposo no hay fuerzas tangenciales, y la "
             "presión en un punto es la misma en todas las direcciones. Se mide en pascales."),
            (r"\textbf{Hidrostática}: $p=p_0+\rho gh$ a la profundidad $h$; empuje de \textbf{Arquímedes}: $F=\rho gV$.",
             "En un líquido en reposo, la presión crece linealmente con la profundidad: pe cero más ro ge hache. De ahí sale "
             "el principio de Arquímedes: el empuje es igual al peso del fluido desalojado."),
            (r"\textbf{Líquido ideal}: incompresible ($\rho=$ const) y sin rozamiento interno (viscosidad nula).",
             "Y un modelo básico: el líquido ideal, incompresible y sin rozamiento interno. Para los líquidos y para gases a "
             "velocidades mucho menores que la del sonido, la incompresibilidad es una buena aproximación."),
        ], titulo="Repaso", inicio="Un repaso breve.", size=29, buff=0.28)
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 72
    def s72(self):
        self.seccion(72, "Líneas y tubos de corriente. Continuidad del flujo")
        self.lista([
            (r"Se describe el \textbf{campo de velocidades} $\vb v(\vb r,t)$: la velocidad del fluido en cada punto.",
             "Para describir un fluido en movimiento no seguimos a cada partícula: damos la velocidad en cada punto del "
             "espacio, el campo de velocidades."),
            (r"\textbf{Líneas de corriente}: tangentes en cada punto a $\vb v$; su densidad indica el módulo de $\vb v$.",
             "Las líneas de corriente son tangentes en cada punto a la velocidad, y se trazan más juntas donde la velocidad es "
             "mayor."),
            (r"\textbf{Corriente estacionaria}: $\vb v$ no cambia con el tiempo en cada punto; las líneas de corriente coinciden "
             r"con las trayectorias de las partículas.",
             "Si el campo de velocidades no cambia con el tiempo, la corriente es estacionaria, y las líneas de corriente son "
             "las trayectorias de las partículas."),
            (r"\textbf{Tubo de corriente}: limitado por líneas de corriente; el fluido no atraviesa sus paredes.",
             "Un haz de líneas de corriente forma un tubo de corriente: el fluido no atraviesa sus paredes laterales."),
        ], titulo="Descripción de un fluido en movimiento", inicio="Descripción de un fluido en movimiento.", size=30)
        self.limpiar()

        tit = T("Continuidad del flujo", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)

        def h(x):
            return 1.4 - 0.75 * np.exp(-((x - 0.5) / 1.3) ** 2)
        xs = np.linspace(-6.8, 6.8, 200)
        yc = -0.6
        sup = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc + h(x), 0]) for x in xs])
        inf = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc - h(x), 0]) for x in xs])
        lineas = VGroup(*[VMobject(color=AZUL, stroke_width=1.5).set_points_smoothly([np.array([x, yc + s * h(x), 0]) for x in xs])
                          for s in (-0.66, -0.33, 0, 0.33, 0.66)])
        Q = 1.6
        particulas = VGroup()
        rng = np.random.default_rng(3)
        for i in range(70):
            d = Dot(radius=0.05, color=ORO)
            d.s_rel = rng.uniform(-0.9, 0.9)
            d.pos_x = rng.uniform(-6.8, 6.8)
            d.move_to([d.pos_x, yc + d.s_rel * h(d.pos_x), 0])

            def upd(m, dt):
                m.pos_x += Q / h(m.pos_x) * dt * 0.6
                if m.pos_x > 6.8:
                    m.pos_x -= 13.6
                m.move_to([m.pos_x, yc + m.s_rel * h(m.pos_x), 0])
            d.add_updater(upd)
            particulas.add(d)
        S1 = Line([-5, yc - h(-5), 0], [-5, yc + h(-5), 0], color=VERDE, stroke_width=5)
        S2 = Line([0.5, yc - h(0.5), 0], [0.5, yc + h(0.5), 0], color=ROJO, stroke_width=5)
        lS1 = M("S_1,\\ v_1", size=30, color=VERDE).next_to(S1, UP, buff=0.1)
        lS2 = M("S_2,\\ v_2", size=30, color=ROJO).next_to(S2, UP, buff=0.1)
        eq = M(r"\rho\,S\,v=\text{const}\ \ \xrightarrow{\ \rho=\text{const}\ }\ \ S_1v_1=S_2v_2", size=40, color=ORO).to_edge(DOWN, buff=0.5).shift(LEFT * 1.5)
        self.decir("Consideremos un tubo de corriente que se estrecha. En una corriente estacionaria, la masa de fluido que "
                   "atraviesa cualquier sección por unidad de tiempo debe ser la misma: si no, se acumularía fluido entre dos "
                   "secciones.", FadeIn(tit), Create(sup), Create(inf), Create(lineas), FadeIn(particulas), run_time=2)
        self.decir("Para un líquido incompresible, la densidad es constante y el producto de la sección por la velocidad se "
                   "conserva: es la ecuación de continuidad. Donde el tubo se estrecha, el líquido va más deprisa, como al "
                   "apretar la boca de una manguera.", FadeIn(S1), FadeIn(S2), FadeIn(lS1), FadeIn(lS2), Write(eq))
        self.wait(2)
        for p in particulas:
            p.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 73
    def s73(self):
        self.seccion(73, "Ecuación de Bernoulli")
        tit = T("Deducción con la ley de la energía", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        tubo_inf = VMobject(color=TEXTO, stroke_width=3).set_points_smoothly([[-6, -2.6, 0], [-3, -2.4, 0], [0, -1.2, 0], [2.5, -0.5, 0], [5.5, -0.3, 0]])
        tubo_sup = VMobject(color=TEXTO, stroke_width=3).set_points_smoothly([[-6, -0.6, 0], [-3, -0.4, 0], [0, -0.3, 0], [2.5, 0.2, 0], [5.5, 0.4, 0]])
        s1 = Line([-4.5, -2.5, 0], [-4.5, -0.5, 0], color=VERDE, stroke_width=4)
        s1b = Line([-3.8, -2.45, 0], [-3.8, -0.45, 0], color=VERDE, stroke_width=2).set_opacity(0.6)
        s2 = Line([3.6, -0.4, 0], [3.6, 0.3, 0], color=ROJO, stroke_width=4)
        s2b = Line([4.6, -0.35, 0], [4.6, 0.35, 0], color=ROJO, stroke_width=2).set_opacity(0.6)
        f1 = flecha([-5.4, -1.5, 0], [-4.6, -1.5, 0], color=VERDE)
        f2 = flecha([5.4, 0.0, 0], [4.7, 0.0, 0], color=ROJO)
        l1 = M(r"p_1,\,v_1,\,h_1", size=30, color=VERDE).next_to(s1, DOWN, buff=0.2)
        l2 = M(r"p_2,\,v_2,\,h_2", size=30, color=ROJO).next_to(s2, UP, buff=0.2)
        self.decir("Tomemos una porción de líquido ideal en un tubo de corriente estrecho, entre las secciones uno y dos. En un "
                   "pequeño intervalo, la porción avanza: por la izquierda entra un volumen delta uve, y por la derecha sale el "
                   "mismo volumen.", FadeIn(tit), Create(tubo_inf), Create(tubo_sup), Create(s1), Create(s2), FadeIn(s1b),
                   FadeIn(s2b), FadeIn(l1), FadeIn(l2), run_time=2.5)
        self.decir("Las fuerzas de presión de las porciones vecinas realizan trabajo: positivo a la izquierda, negativo a la "
                   "derecha. En total, pe uno menos pe dos, por delta uve.", GrowArrow(f1), GrowArrow(f2))
        self.limpiar()
        pasos = [
            (r"(p_1-p_2)\Delta V=\Delta V\left(\frac{\rho v_2^2}{2}+\rho gh_2\right)-\Delta V\left(\frac{\rho v_1^2}{2}+\rho gh_1\right)",
             "Ese trabajo es igual al incremento de la energía cinética y potencial del volumen trasladado, ya que el líquido "
             "es incompresible y no hay rozamiento."),
            (r"\frac{\rho v^2}{2}+\rho gh+p=\text{const}", "Dividiendo por delta uve y separando los términos de cada sección, "
             "llegamos a la ecuación de Bernoulli: a lo largo de una línea de corriente, ro ve cuadrado medios más ro ge "
             "hache más pe es constante."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=40, transformar=False)
        nombres = X(r"$\rho v^2/2$: presión dinámica \quad $\rho gh$: presión de peso \quad $p$: presión estática", size=30).shift(DOWN * 0.2)
        self.decir("Los tres términos tienen dimensiones de presión: la presión dinámica, la de peso, y la estática. Es la ley "
                   "de conservación de la energía por unidad de volumen.", FadeIn(nombres))
        self.limpiar()

        tit = T("Tubo de Venturi: más velocidad, menos presión", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)

        def h(x):
            return 0.9 - 0.5 * np.exp(-(x / 1.2) ** 2)
        xs = np.linspace(-6.5, 6.5, 200)
        yc = -1.8
        sup = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc + h(x), 0]) for x in xs])
        inf = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc - h(x), 0]) for x in xs])
        agua = VGroup(*[Line([x, yc - h(x), 0], [x, yc + h(x), 0], color=AZUL, stroke_width=6, stroke_opacity=0.35) for x in xs[::3]])
        p0 = 2.8
        tubos = VGroup()
        for x in (-4.2, 0.0, 4.2):
            v = 0.9 / h(x)
            altura = p0 - 0.35 * v * v
            base = yc + h(x)
            tubos.add(VGroup(Rectangle(width=0.35, height=3.0, color=TENUE).move_to([x, base + 1.5, 0]),
                             Rectangle(width=0.35, height=altura, color=AZUL, fill_opacity=0.7, stroke_width=0).move_to([x, base + altura / 2, 0])))
        eq = X(r"Tubo horizontal: $p+\dfrac{\rho v^2}{2}=$ const: donde la sección es menor, $v$ es mayor y $p$ es menor.",
               size=26, ancho=10.5).to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        self.decir("Una consecuencia sorprendente. En un tubo horizontal con un estrechamiento, el líquido va más rápido en la "
                   "parte estrecha, por la ecuación de continuidad. Por Bernoulli, allí la presión es menor: los tubos "
                   "manométricos lo muestran con columnas más bajas.", FadeIn(tit), Create(sup), Create(inf), FadeIn(agua),
                   LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tubos], lag_ratio=0.3), FadeIn(eq), run_time=3)
        self.decir("En este principio se basan el medidor de Venturi, los pulverizadores y el tubo de Pitot, que mide la "
                   "velocidad de un avión comparando la presión total con la estática.")
        self.limpiar()

    # ------------------------------------------------------------------ § 74
    def s74(self):
        self.seccion(74, "Salida de un líquido por un orificio")
        pasos = [
            (r"\rho gh+p_0=\frac{\rho v^2}{2}+p_0", "Un recipiente ancho tiene un orificio pequeño a una profundidad hache bajo la "
             "superficie libre. Aplicamos Bernoulli entre la superficie, donde la velocidad es casi nula, y el orificio. En "
             "ambos puntos la presión es la atmosférica."),
            (r"v=\sqrt{2gh}", "Resultado: la fórmula de Torricelli. El líquido sale con la misma velocidad que adquiriría un "
             "cuerpo cayendo libremente desde la altura hache."),
        ]
        self.pasos(pasos, posicion=UP * 2.2, size=48)
        base = DOWN * 3.3
        H = 4.0
        x_t = -4.2
        tanque = VGroup(Line([x_t - 1.2, base[1] + H + 0.6, 0], [x_t - 1.2, base[1], 0], color=TEXTO, stroke_width=4),
                        Line([x_t - 1.2, base[1], 0], [x_t + 1.2, base[1], 0], color=TEXTO, stroke_width=4),
                        Line([x_t + 1.2, base[1], 0], [x_t + 1.2, base[1] + H + 0.6, 0], color=TEXTO, stroke_width=4))
        agua = Rectangle(width=2.4, height=H, color=AZUL, fill_opacity=0.4, stroke_width=0).move_to([x_t, base[1] + H / 2, 0])
        suelo = Line([x_t - 1.6, base[1], 0], [6.8, base[1], 0], color=TENUE)
        chorros = VGroup()
        etiquetas = VGroup()
        for yh, col in ((3.0, VERDE), (2.0, ORO), (1.0, ROJO)):
            hprof = H - yh
            alcance = 2 * np.sqrt(hprof * yh)
            p0 = np.array([x_t + 1.2, base[1] + yh, 0])
            ch = ParametricFunction(lambda s, p0=p0, alc=alcance, yh=yh: p0 + np.array([s * alc, -yh * s * s, 0]), t_range=[0, 1], color=col, stroke_width=4)
            chorros.add(ch)
            etiquetas.add(X(r"alcance $=%.2f$" % alcance, size=24, color=col).next_to(p0 + np.array([alcance, -yh, 0]), UP, buff=0.12 + 0.35 * (3 - yh)))
        nota = X(r"Alcance: $2\sqrt{h(H-h)}$, máximo para el orificio a media altura.", size=28, ancho=4.6).move_to(RIGHT * 4.4 + UP * 0.4)
        self.decir("Cuanto más profundo el orificio, más rápido sale el chorro; pero también está más cerca del suelo. Por eso "
                   "el chorro que llega más lejos es el del medio, con alcance dos raíz de hache por hache mayúscula menos "
                   "hache. Esta última fórmula es un complemento.", FadeIn(tanque), FadeIn(agua), Create(suelo),
                   LaggedStart(*[Create(c) for c in chorros], lag_ratio=0.3), FadeIn(nota), run_time=3)
        self.limpiar()
        pasos = [
            (r"F=\rho v^2S=2\rho ghS", "El chorro también ejerce una fuerza de reacción sobre el recipiente. En un tiempo d te "
             "sale una masa ro ese ve d te con cantidad de movimiento ro ese ve cuadrado d te: la fuerza de reacción es ro ve "
             "cuadrado ese, es decir, dos ro ge hache ese."),
        ]
        self.pasos(pasos, posicion=UP * 1.2, size=52)
        nota = X(r"Es el \textbf{doble} de la fuerza hidrostática $\rho ghS$ que actuaría sobre un tapón en el orificio: al "
                 r"fluir, la presión disminuye en la pared cercana al orificio, y la pared opuesta queda sin compensar.",
                 size=30, ancho=12).shift(DOWN * 1.3)
        self.decir("Saveliev destaca un detalle: es el doble de la fuerza hidrostática sobre un tapón en el orificio. La razón es "
                   "que, al fluir el líquido, la presión baja en la zona de la pared cercana al orificio. Este empuje es el "
                   "principio de la propulsión a chorro.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 75
    def s75(self):
        self.seccion(75, "Fuerzas de rozamiento interno")
        y0, y1 = -2.6, 1.0
        x0, x1 = -6.0, 0.6
        fija = Line([x0, y0, 0], [x1, y0, 0], color=TEXTO, stroke_width=8)
        movil = Line([x0, y1, 0], [x1, y1, 0], color=ORO, stroke_width=8)
        vm = flecha([x1 - 1.5, y1 + 0.35, 0], [x1 + 0.2, y1 + 0.35, 0], color=ORO)
        capas = VGroup()
        for k in range(1, 8):
            y = y0 + (y1 - y0) * k / 8
            capas.add(flecha([-4.5, y, 0], [-4.5 + 3.4 * k / 8, y, 0], color=AZUL, grosor=3))
        perfil = Line([-4.5, y0, 0], [-4.5 + 3.4, y1, 0], color=VERDE, stroke_width=2)
        eqs = VGroup(
            M(r"F=\eta\left|\frac{\dd v}{\dd z}\right|S", size=50, color=ORO),
            X(r"$\eta$: viscosidad (Pa$\cdot$s)", size=30),
            X(r"Agua (20\,°C): $\approx1{,}0\cdot10^{-3}$ Pa$\cdot$s\\ Aire: $\approx1{,}8\cdot10^{-5}$ Pa$\cdot$s\\ "
              r"Glicerina: $\approx1{,}5$ Pa$\cdot$s", size=28),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 4.0 + DOWN * 0.4)
        self.decir("Un líquido real tiene rozamiento interno, o viscosidad. Pongamos una capa de líquido entre una placa fija y "
                   "otra que se mueve. El líquido se adhiere a las placas, y las capas intermedias se mueven con velocidades que "
                   "varían linealmente de cero a ve cero.", Create(fija), Create(movil), GrowArrow(vm),
                   LaggedStart(*[GrowArrow(c) for c in capas], lag_ratio=0.15), Create(perfil), run_time=3)
        self.decir("Cada capa frena a la más rápida y arrastra a la más lenta. Newton propuso que la fuerza entre capas es "
                   "proporcional al área y al gradiente de velocidad, de ve d zeta. El coeficiente eta es la viscosidad.",
                   Write(eqs[0]), FadeIn(eqs[1]))
        self.decir("Algunos valores: el agua, una milésima de pascal segundo; el aire, unas cincuenta veces menos; la glicerina, "
                   "mil quinientas veces más que el agua. Como complemento: la viscosidad de los líquidos disminuye al "
                   "calentarlos, y la de los gases aumenta.", FadeIn(eqs[2]))
        self.limpiar()

    # ------------------------------------------------------------------ § 76
    def s76(self):
        self.seccion(76, "Corrientes laminar y turbulenta")
        C1, C2 = LEFT * 3.5 + DOWN * 0.4, RIGHT * 3.5 + DOWN * 0.4
        lam = VGroup(*[Line(C1 + np.array([-2.8, y, 0]), C1 + np.array([2.8, y, 0]), color=AZUL, stroke_width=2) for y in np.linspace(-1.5, 1.5, 9)])
        rng = np.random.default_rng(7)
        tur = VGroup()
        for y in np.linspace(-1.5, 1.5, 9):
            xs = np.linspace(-2.8, 2.8, 60)
            amp = 0.05 + 0.35 * (xs + 2.8) / 5.6
            ruido = np.cumsum(rng.normal(0, 1, 60))
            ruido = (ruido - ruido.mean()) / (np.abs(ruido).max() + 1e-6)
            ys = y + amp * ruido + 0.15 * np.sin(3 * xs + y * 5) * (xs + 2.8) / 5.6
            tur.add(VMobject(color=ROJO, stroke_width=2).set_points_smoothly([C2 + np.array([x, yy, 0]) for x, yy in zip(xs, ys)]))
        l1 = T("Laminar", size=28, color=AZUL, bold=True).next_to(lam, UP, buff=0.3)
        l2 = T("Turbulenta", size=28, color=ROJO, bold=True).next_to(tur, UP, buff=0.3)
        self.decir("Hay dos regímenes de corriente. En la corriente laminar, el líquido se mueve en capas que se deslizan unas "
                   "sobre otras sin mezclarse.", Create(lam), FadeIn(l1), run_time=2)
        self.decir("En la turbulenta, la velocidad fluctúa de forma desordenada, aparecen remolinos y el líquido se mezcla "
                   "intensamente.", Create(tur), FadeIn(l2), run_time=2)
        self.limpiar()
        pasos = [
            (r"\mathrm{Re}=\frac{\rho vl}{\eta}", "El régimen depende de un número adimensional, el número de Reynolds: ro ve ele "
             "sobre eta, donde ele es una longitud característica, por ejemplo el diámetro del tubo. Compara las fuerzas de "
             "inercia con las de viscosidad."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=60)
        self.limpiar()
        self.lista([
            (r"$\mathrm{Re}$ pequeño: domina la viscosidad, corriente \textbf{laminar}. $\mathrm{Re}$ grande: \textbf{turbulenta}.",
             "Con números de Reynolds pequeños domina la viscosidad y la corriente es laminar; con números grandes, se vuelve "
             "turbulenta."),
            (r"En un tubo, usando el diámetro, la transición ocurre hacia $\mathrm{Re}\approx2000$--$2300$ (depende de las "
             r"perturbaciones y de la definición de $l$).",
             "En un tubo, usando el diámetro, la transición suele ocurrir hacia un número de Reynolds de dos mil a dos mil "
             "trescientos. Ojo: el valor depende de la longitud elegida, radio o diámetro, y de las perturbaciones a la entrada."),
            (r"\textbf{Semejanza}: flujos en cuerpos geométricamente semejantes con igual $\mathrm{Re}$ son semejantes: "
             r"permite ensayar modelos a escala (túneles aerodinámicos).",
             "Y el principio de semejanza: dos corrientes alrededor de cuerpos geométricamente semejantes, con el mismo número "
             "de Reynolds, son semejantes. Por eso se ensayan maquetas en túneles aerodinámicos."),
        ], size=30, buff=0.3)
        self.limpiar()

    # ------------------------------------------------------------------ § 77
    def s77(self):
        self.seccion(77, "Corriente de un líquido por un tubo redondo")
        R = 1.6
        x0, x1 = -6.2, -0.6
        yc = -0.6
        tubo = VGroup(Line([x0, yc + R, 0], [x1, yc + R, 0], color=TEXTO, stroke_width=5),
                      Line([x0, yc - R, 0], [x1, yc - R, 0], color=TEXTO, stroke_width=5))
        xa = -5.0
        vmax = 3.4
        flechas = VGroup(*[flecha([xa, yc + r, 0], [xa + vmax * (1 - (r / R) ** 2) + 0.01, yc + r, 0], color=AZUL, grosor=3)
                           for r in np.linspace(-R * 0.95, R * 0.95, 11)])
        parab = ParametricFunction(lambda r: np.array([xa + vmax * (1 - (r / R) ** 2), yc + r, 0]), t_range=[-R, R], color=ORO)
        cil = DashedLine([xa - 0.6, yc + 0.8, 0], [x1 - 0.2, yc + 0.8, 0], color=VERDE)
        cil2 = DashedLine([xa - 0.6, yc - 0.8, 0], [x1 - 0.2, yc - 0.8, 0], color=VERDE)
        lr = M("r", size=28, color=VERDE).next_to(cil, LEFT, buff=0.1)
        pasos = VGroup(
            M(r"\Delta p\,\pi r^2=-\eta\frac{\dd v}{\dd r}\,2\pi rl", size=36),
            M(r"v(r)=\frac{\Delta p}{4\eta l}\left(R^2-r^2\right)", size=40, color=ORO),
            M(r"Q=\int_0^R v\,2\pi r\,\dd r=\frac{\pi R^4\Delta p}{8\eta l}", size=40, color=ORO),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 0.3)
        self.decir("Un líquido viscoso fluye en régimen laminar por un tubo de radio erre y longitud ele, impulsado por una "
                   "diferencia de presiones delta pe. Consideremos un cilindro de líquido de radio erre minúscula, coaxial con "
                   "el tubo.", Create(tubo), Create(cil), Create(cil2), FadeIn(lr))
        self.decir("En régimen estacionario, la fuerza de presión sobre sus bases se equilibra con la fuerza de viscosidad sobre su "
                   "superficie lateral.", Write(pasos[0]))
        self.decir("Integrando, y con velocidad nula junto a la pared, el perfil de velocidades es una parábola: máxima en el eje "
                   "y nula en las paredes.", Write(pasos[1]), LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.08),
                   Create(parab), run_time=3)
        self.decir("El caudal, el volumen que pasa por segundo, se obtiene sumando sobre anillos: es la fórmula de Poiseuille, pi "
                   "erre a la cuarta delta pe sobre ocho eta ele.", Write(pasos[2]))
        nota = X(r"$Q\propto R^4$: si el radio se reduce a la mitad, el caudal cae 16 veces (con igual $\Delta p$). "
                 r"La fórmula permite medir $\eta$.", size=28, ancho=12, color=CIAN).to_edge(DOWN, buff=0.45)
        self.decir("Lo notable es la cuarta potencia del radio: si el radio se reduce a la mitad, el caudal se divide por "
                   "dieciséis. Por eso un pequeño estrechamiento de una arteria tiene efectos grandes. La fórmula sirve también "
                   "para medir la viscosidad.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ complemento
    def cuerpos(self):
        self.seccion(None, "Complemento: cuerpos que se mueven en un fluido",
                     "Complemento: cuerpos que se mueven en un fluido.")
        self.complemento()
        R = 1.0
        esc = 1.0
        C = DOWN * 0.6
        cil = Circle(radius=R * esc, color=TEXTO, fill_color=TENUE, fill_opacity=0.5).move_to(C)
        lineas = VGroup()
        for c in (-2.4, -1.6, -1.0, -0.55, -0.2, 0.2, 0.55, 1.0, 1.6, 2.4):
            pts = linea_corriente_cilindro(c, R)
            lineas.add(VMobject(color=AZUL, stroke_width=2).set_points_smoothly([C + p * esc for p in pts]))
        self.decir("Como complemento, el movimiento de un cuerpo dentro de un fluido. Para un líquido ideal, las líneas de "
                   "corriente alrededor de un cilindro son simétricas por delante y por detrás.",
                   FadeIn(cil), LaggedStart(*[Create(l) for l in lineas], lag_ratio=0.1), run_time=3)
        nota = X(r"\textbf{Paradoja de d'Alembert}: en un fluido ideal la resultante de las presiones es nula: no hay resistencia.",
                 size=28, ancho=12).to_edge(DOWN, buff=0.4)
        self.decir("Por la simetría, las presiones por delante y por detrás se compensan, y la resistencia sale cero: es la "
                   "paradoja de d'Alembert. La resistencia real se debe a la viscosidad.", FadeIn(nota))
        self.limpiar(cabecera=False)
        self.lista([
            (r"$\mathrm{Re}\ll1$: resistencia viscosa; para una esfera, \textbf{ley de Stokes}: $F=6\pi\eta rv$.",
             "A números de Reynolds pequeños, la resistencia es viscosa. Para una esfera vale la ley de Stokes: seis pi eta erre "
             "ve. Midiendo la velocidad límite de una bolita que cae en un líquido se determina la viscosidad."),
            (r"$\mathrm{Re}$ grande: la capa límite se desprende, se forma una estela de remolinos y domina la "
             r"\textbf{resistencia de presión}: $F=C_x\dfrac{\rho v^2}{2}S$.",
             "A números de Reynolds grandes, la capa de fluido pegada al cuerpo se desprende y deja detrás una estela de "
             "remolinos; la presión detrás es menor que delante y aparece la resistencia de presión, proporcional a ve "
             "cuadrado. Las formas aerodinámicas retrasan el desprendimiento."),
            (r"\textbf{Sustentación}: un ala asimétrica (o un cilindro que gira: efecto Magnus) produce velocidades distintas "
             r"por encima y por debajo; por Bernoulli, una fuerza perpendicular a la corriente (Zhukovski).",
             "Y la sustentación: en un ala, el flujo es más rápido por encima que por debajo, y por Bernoulli la presión es "
             "menor arriba: aparece una fuerza perpendicular a la corriente. La teoría de Zhukovski la relaciona con la "
             "circulación del flujo alrededor del ala. El mismo efecto curva la trayectoria de una pelota que gira: el efecto "
             "Magnus."),
        ], titulo="Resistencia y sustentación", inicio="Resistencia y sustentación.", size=29, buff=0.3)
        self.fin_complemento()

    def final(self):
        self.resumen("Resumen del capítulo IX", [
            r"Hidrostática (repaso): $p=p_0+\rho gh$; Arquímedes $F=\rho gV$.",
            r"Continuidad: $\rho Sv=$ const; incompresible: $S_1v_1=S_2v_2$.",
            r"Bernoulli (ideal, estacionario): $\rho v^2/2+\rho gh+p=$ const; Venturi, Pitot.",
            r"Torricelli: $v=\sqrt{2gh}$; reacción del chorro $F=2\rho ghS$.",
            r"Viscosidad: $F=\eta|\dd v/\dd z|S$; $\mathrm{Re}=\rho vl/\eta$: laminar o turbulenta; semejanza.",
            r"Poiseuille: $v(r)=\dfrac{\Delta p}{4\eta l}(R^2-r^2)$, $Q=\dfrac{\pi R^4\Delta p}{8\eta l}$; Stokes $F=6\pi\eta rv$.",
        ], ["Resumamos el capítulo nueve.",
            "La presión en un fluido en reposo crece con la profundidad, y en un fluido en movimiento se conserva el caudal.",
            "La ecuación de Bernoulli es la conservación de la energía para un líquido ideal: donde la velocidad aumenta, la "
            "presión disminuye.",
            "De ella sale la fórmula de Torricelli. Los líquidos reales tienen viscosidad, y el número de Reynolds decide si la "
            "corriente es laminar o turbulenta.",
            "En un tubo, el perfil es parabólico y el caudal crece con la cuarta potencia del radio."])
        self.cierre("Con este capítulo terminamos el recorrido por la mecánica del primer tomo de Saveliev. ¡Buen estudio!")
