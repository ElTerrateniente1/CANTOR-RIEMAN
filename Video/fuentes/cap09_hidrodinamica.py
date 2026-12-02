"""Capítulo IX. Hidrodinámica (§ 72 – § 77) y complemento sobre cuerpos en fluidos."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def vel_cilindro(p, U=1.0, R=1.0, G=0.0):
    """Velocidad del flujo potencial alrededor de un cilindro, con circulación G."""
    x, y = p[0], p[1]
    r2 = x * x + y * y
    if r2 < R * R * 1.001:
        return np.array([0.0, 0.0, 0.0])
    r = np.sqrt(r2)
    th = np.arctan2(y, x)
    ur = U * np.cos(th) * (1 - R * R / r2)
    ut = -U * np.sin(th) * (1 + R * R / r2) + G / (2 * PI * r)
    return np.array([ur * np.cos(th) - ut * np.sin(th), ur * np.sin(th) + ut * np.cos(th), 0.0])


def linea_corriente(y0, U=1.0, R=1.0, G=0.0, x0=-6.0, x1=6.0, dt=0.03, nmax=4000):
    """Integra una línea de corriente desde (x0, y0)."""
    p = np.array([x0, y0, 0.0])
    pts = [p.copy()]
    for _ in range(nmax):
        v = vel_cilindro(p, U, R, G)
        n = np.linalg.norm(v)
        if n < 1e-6:
            break
        k1 = v / n
        k2 = vel_cilindro(p + dt / 2 * k1, U, R, G)
        n2 = np.linalg.norm(k2)
        if n2 < 1e-6:
            break
        p = p + dt * k2 / n2
        if abs(p[1]) > 4.2 or p[0] > x1:
            break
        if np.hypot(p[0], p[1]) < R * 1.02:
            break
        pts.append(p.copy())
    return np.array(pts)


class Cap09Hidrodinamica(LeccionPro):
    CAP = "IX"
    TITULO_CAP = "Hidrodinámica"

    def construct(self):
        self.portada(
            "IX", "Hidrodinámica",
            ["Repaso: fluidos, presión e hidrostática",
             "§ 72. Líneas y tubos de corriente. Continuidad del flujo", "§ 73. Ecuación de Bernoulli",
             "§ 74. Salida de un líquido por un orificio", "§ 75. Fuerzas de rozamiento interno",
             "§ 76. Corrientes laminar y turbulenta", "§ 77. Corriente de un líquido por un tubo redondo",
             "Complemento: cuerpos que se mueven en un fluido"],
            ["Capítulo nueve: la hidrodinámica.",
             "Hasta ahora hemos tratado puntos materiales y sólidos rígidos, con unos pocos grados de libertad. Un "
             "fluido tiene infinitos: cada porción puede moverse por su cuenta. Por eso cambiamos de estrategia y "
             "describimos campos en lugar de trayectorias.",
             "Veremos la ecuación de continuidad, la de Bernoulli, la viscosidad y los dos regímenes de corriente. Y "
             "al final, por qué vuela un avión, que no es por la razón que suele contarse."])
        self.mapa(
            [("Líquido ideal", ["continuidad", "Bernoulli", "Torricelli"], AZUL),
             ("Líquido real", ["viscosidad", "Reynolds", "Poiseuille"], VERDE),
             ("Cuerpos", ["d'Alembert", "capa límite", "sustentación"], ROJO)],
            ["El capítulo tiene dos mitades y un apéndice.",
             "Primero el líquido ideal, sin viscosidad, donde todo se resuelve con conservación de la masa y de la "
             "energía. Después el líquido real, donde aparece la viscosidad y con ella el número de Reynolds.",
             "Y como complemento, el movimiento de cuerpos dentro de un fluido: la resistencia y la sustentación."])
        self.intro()
        self.s72()
        self.s73()
        self.s74()
        self.s75()
        self.s76()
        self.s77()
        self.cuerpos()
        self.final()

    # ================================================================== intro
    def intro(self):
        self.seccion(None, "Repaso: fluidos, presión e hidrostática",
                     "Antes de empezar, un repaso breve de lo que hace falta.")
        self.complemento("Repaso previo")
        pts = [(r"\textbf{Fluido}: líquido o gas. Lo tratamos como un \emph{medio continuo}: en cada punto hay una "
                r"densidad $\rho$ y una presión $p$, aunque sepamos que por debajo hay moléculas.",
                "Llamamos fluidos a los líquidos y los gases. Los tratamos como medios continuos: en cada punto "
                "definimos una densidad y una presión, aunque sepamos que por debajo hay moléculas. La escala a la "
                "que esto vale es mucho mayor que el recorrido libre medio."),
               (r"\textbf{Presión}: $p=\dd F_n/\dd S$. En un fluido en reposo no hay fuerzas tangenciales, y la "
                r"presión en un punto es \emph{la misma en todas las direcciones} (Pascal). Unidad: pascal.",
                "La presión es la fuerza normal por unidad de área. En un fluido en reposo no hay fuerzas "
                "tangenciales, y por eso la presión en un punto es la misma en todas las direcciones: es el "
                "principio de Pascal."),
               (r"\textbf{Hidrostática}: $p=p_0+\rho g h$. De ahí el \textbf{empuje de Arquímedes}, "
                r"$F=\rho g V$, igual al peso del fluido desalojado.",
                "En un líquido en reposo la presión crece linealmente con la profundidad. Integrando esa presión "
                "sobre la superficie de un cuerpo sumergido sale el empuje de Arquímedes, igual al peso del fluido "
                "desalojado."),
               (r"\textbf{Líquido ideal}: incompresible ($\rho=$ const) y \emph{sin viscosidad}. Buena aproximación "
                r"para líquidos, y para gases si $v\ll v_{\text{sonido}}$.",
                "Y el modelo con el que empezaremos: el líquido ideal, incompresible y sin rozamiento interno. Es "
                "buena aproximación para los líquidos, y también para los gases mientras la velocidad sea mucho menor "
                "que la del sonido.")]
        self.puntos(pts, size=27, ancho=11.5, buff=0.32)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 72
    def s72(self):
        self.seccion(72, "Líneas y tubos de corriente. Continuidad del flujo")
        self.titulo("Cambio de estrategia: describir campos")
        izq = VGroup(T("Seguir cada partícula", size=26, color=ROJO, bold=True),
                     X(r"Habría que resolver $\sim10^{23}$ ecuaciones acopladas. \textbf{Inviable} y, además, "
                       r"\emph{inútil}: no nos interesa qué hace cada gota.", size=26, ancho=4.4))
        izq.arrange(DOWN, buff=0.22)
        der = VGroup(T("Describir el campo", size=26, color=VERDE, bold=True),
                     X(r"Damos la velocidad $\vb v(\vb r,t)$ \emph{en cada punto del espacio}, sin preguntar qué "
                       r"partícula la lleva. Unas pocas funciones lo describen todo.", size=26, ancho=4.4))
        der.arrange(DOWN, buff=0.22)
        self.dos_columnas(izq, der, ("", ""), (ROJO, VERDE),
                          narr="Lo primero es renunciar a seguir cada partícula: serían diez elevado a veintitrés "
                               "ecuaciones acopladas, inviable e inútil. En su lugar describimos el campo de "
                               "velocidades: la velocidad en cada punto del espacio, sin preguntar qué partícula la "
                               "lleva. Unas pocas funciones describen todo el fluido.")
        self.limpiar()
        pts = [(r"\textbf{Líneas de corriente}: curvas tangentes en cada punto a $\vb v$. Se dibujan más juntas donde "
                r"$v$ es mayor.",
                "Las líneas de corriente son tangentes en cada punto al vector velocidad, y por convenio se trazan "
                "más juntas donde la velocidad es mayor, de modo que su densidad representa el módulo."),
               (r"\textbf{Corriente estacionaria}: $\vb v$ no cambia con el tiempo \emph{en cada punto}. Entonces las "
                r"líneas de corriente coinciden con las \emph{trayectorias} de las partículas.",
                "Si el campo no cambia con el tiempo en cada punto, la corriente es estacionaria, y sólo entonces las "
                "líneas de corriente coinciden con las trayectorias. Ojo: estacionario no significa que las "
                "partículas no aceleren; significa que, al pasar por un punto dado, todas llevan la misma velocidad."),
               (r"\textbf{Tubo de corriente}: superficie formada por líneas de corriente. El fluido \emph{no atraviesa} "
                r"sus paredes laterales: se comporta como una tubería invisible.",
                "Un haz de líneas de corriente forma un tubo de corriente. Como las líneas son tangentes a la "
                "velocidad, el fluido no atraviesa sus paredes: funciona como una tubería invisible. Ésa es la idea "
                "que usaremos a continuación.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.38)
        self.limpiar()
        self.titulo("La ecuación de continuidad")

        def h(x):
            return 1.35 - 0.72 * np.exp(-((x - 0.5) / 1.3) ** 2)
        xs = np.linspace(-6.8, 6.8, 200)
        yc = -1.5
        sup = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc + h(x), 0]) for x in xs])
        inf = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc - h(x), 0]) for x in xs])
        lineas = VGroup(*[VMobject(color=AZUL, stroke_width=1.5).set_points_smoothly(
            [np.array([x, yc + s_ * h(x), 0]) for x in xs]) for s_ in (-0.66, -0.33, 0, 0.33, 0.66)])
        Q = 1.5
        particulas = VGroup()
        rng = np.random.default_rng(3)
        for i in range(70):
            d = Dot(radius=0.05, color=ORO)
            d.s_rel = rng.uniform(-0.9, 0.9)
            d.pos_x = rng.uniform(-6.8, 6.8)
            d.move_to([d.pos_x, yc + d.s_rel * h(d.pos_x), 0])

            def upd(m, dt):
                m.pos_x += Q / h(m.pos_x) * dt * 0.62
                if m.pos_x > 6.8:
                    m.pos_x -= 13.6
                m.move_to([m.pos_x, yc + m.s_rel * h(m.pos_x), 0])
            d.add_updater(upd)
            particulas.add(d)
        S1 = Line([-5, yc - h(-5), 0], [-5, yc + h(-5), 0], color=VERDE, stroke_width=5)
        S2 = Line([0.5, yc - h(0.5), 0], [0.5, yc + h(0.5), 0], color=ROJO, stroke_width=5)
        lS1 = M("S_1,\\ v_1", size=28, color=VERDE).next_to(S1, UP, buff=0.12)
        lS2 = M("S_2,\\ v_2", size=28, color=ROJO).next_to(S2, UP, buff=0.12)
        pasos = VGroup(
            X(r"En régimen estacionario, la masa que entra por $S_1$ en un tiempo $\dd t$ debe salir por $S_2$: si no, "
              r"se acumularía fluido entre ambas.", size=27, ancho=11.0),
            M(r"\rho_1S_1v_1\,\dd t=\rho_2S_2v_2\,\dd t\ \Longrightarrow\ \rho Sv=\text{const}", size=34),
            M(r"\rho=\text{const}\ \Longrightarrow\ S_1v_1=S_2v_2", size=38, color=ORO),
        ).arrange(DOWN, buff=0.25)
        ajustar(pasos, ancho=ANCHO, alto=1.95, centro=np.array([0, 1.45, 0]))
        self.decir("Tomemos un tubo de corriente que se estrecha. En régimen estacionario, la masa que entra por una "
                   "sección en un tiempo d te tiene que salir por la otra: si no, se iría acumulando fluido entre "
                   "ambas, y la densidad cambiaría.",
                   Create(sup), Create(inf), Create(lineas), FadeIn(particulas), FadeIn(pasos[0]), run_time=2.5)
        self.decir("Igualando los dos caudales másicos obtenemos la ecuación de continuidad. Y para un líquido "
                   "incompresible, la densidad se cancela: el producto de la sección por la velocidad es constante. "
                   "Donde el tubo se estrecha, el líquido va más deprisa.",
                   FadeIn(S1), FadeIn(S2), FadeIn(lS1), FadeIn(lS2), FadeIn(pasos[1:]), run_time=3)
        self.wait(1.5)
        for p in particulas:
            p.clear_updaters()
        self.limpiar()
        self.complemento()
        comp = marco(VGroup(
            X(r"La ecuación de continuidad no es más que la \textbf{conservación de la masa}. En forma diferencial, "
              r"para un volumen infinitesimal:", size=28, ancho=10.5),
            M(r"\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\vb v)=0", size=40, color=CIAN),
            X(r"Si $\rho$ es constante se reduce a $\nabla\cdot\vb v=0$: el campo de velocidades de un líquido "
              r"incompresible \emph{no tiene fuentes ni sumideros}.", size=28, ancho=10.5),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        comp.move_to([0, 0.3, 0])
        self.decir("Como complemento, conviene saber que esto no es más que la conservación de la masa, y que en "
                   "forma diferencial se escribe así. Si la densidad es constante, se reduce a que la divergencia de "
                   "la velocidad es nula: el campo de un líquido incompresible no tiene fuentes ni sumideros. La "
                   "misma ecuación aparece en electromagnetismo para la carga.", FadeIn(comp), run_time=3.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 73
    def s73(self):
        self.seccion(73, "Ecuación de Bernoulli")
        self.titulo("Energía por unidad de volumen")
        tubo_inf = VMobject(color=TEXTO, stroke_width=3).set_points_smoothly(
            [[-6.2, -2.7, 0], [-3.2, -2.5, 0], [0, -1.3, 0], [2.5, -0.6, 0], [5.6, -0.4, 0]])
        tubo_sup = VMobject(color=TEXTO, stroke_width=3).set_points_smoothly(
            [[-6.2, -0.7, 0], [-3.2, -0.5, 0], [0, -0.4, 0], [2.5, 0.1, 0], [5.6, 0.3, 0]])
        s1 = Line([-4.7, -2.6, 0], [-4.7, -0.6, 0], color=VERDE, stroke_width=4)
        s1b = Line([-4.0, -2.55, 0], [-4.0, -0.55, 0], color=VERDE, stroke_width=2).set_opacity(0.55)
        s2 = Line([3.7, -0.5, 0], [3.7, 0.2, 0], color=ROJO, stroke_width=4)
        s2b = Line([4.7, -0.45, 0], [4.7, 0.25, 0], color=ROJO, stroke_width=2).set_opacity(0.55)
        f1 = flecha([-5.6, -1.6, 0], [-4.8, -1.6, 0], color=VERDE)
        f2 = flecha([5.5, -0.1, 0], [4.8, -0.1, 0], color=ROJO)
        l1 = M(r"p_1,\,v_1,\,h_1", size=28, color=VERDE).next_to(s1, DOWN, buff=0.22)
        l2 = M(r"p_2,\,v_2,\,h_2", size=28, color=ROJO).next_to(s2, UP, buff=0.22)
        hip = hipotesis([r"líquido \textbf{ideal} (sin viscosidad)", r"régimen \textbf{estacionario}",
                         r"líquido \textbf{incompresible}", r"a lo largo de \emph{una misma} línea de corriente"],
                        ancho=4.3)
        ajustar(hip, ancho=4.8, alto=1.9, centro=np.array([3.9, 1.45, 0]))
        self.decir("Ahora apliquemos la conservación de la energía a una porción de líquido entre dos secciones. En "
                   "un intervalo pequeño, la porción avanza: por la izquierda entra un volumen delta uve, y por la "
                   "derecha sale el mismo volumen, porque el líquido es incompresible.",
                   Create(tubo_inf), Create(tubo_sup), Create(s1), Create(s2), FadeIn(s1b), FadeIn(s2b),
                   FadeIn(l1), FadeIn(l2), run_time=3)
        self.decir("Las fuerzas de presión del líquido vecino hacen trabajo: positivo a la izquierda, donde empuja, y "
                   "negativo a la derecha, donde frena. Y antes de empezar conviene fijar las hipótesis, porque "
                   "Bernoulli se aplica mal muy a menudo.", GrowArrow(f1), GrowArrow(f2), FadeIn(hip), run_time=3)
        self.limpiar()
        pasos = [(r"A_{\text{presión}}=p_1S_1\,v_1\dd t-p_2S_2\,v_2\dd t=(p_1-p_2)\,\Delta V",
                  "El trabajo de las fuerzas de presión es la fuerza por el desplazamiento en cada extremo. Usando la "
                  "continuidad, los dos volúmenes son iguales."),
                 (r"\Delta E=\Delta V\left(\frac{\rho v_2^2}{2}+\rho gh_2\right)-\Delta V\left(\frac{\rho v_1^2}{2}+\rho gh_1\right)",
                  "El efecto neto es haber trasladado el volumen delta uve desde la sección uno hasta la dos, de modo "
                  "que la variación de energía es la diferencia de energías cinética y potencial de ese volumen."),
                 (r"(p_1-p_2)\,\Delta V=\Delta E",
                  "Igualamos trabajo y variación de energía: aquí es donde entra la hipótesis de líquido ideal, "
                  "porque si hubiera viscosidad habría que restar lo disipado."),
                 (r"\frac{\rho v^2}{2}+\rho gh+p=\text{const}",
                  "Dividiendo por delta uve y agrupando por secciones, llegamos a la ecuación de Bernoulli. Los tres "
                  "términos tienen dimensiones de presión, y también de energía por unidad de volumen: es la "
                  "conservación de la energía escrita por unidad de volumen.")]
        self.cadena(pasos, size=30, centro_y=0.3, ancho=12.4)
        nombres = X(r"$\dfrac{\rho v^2}{2}$: presión \emph{dinámica} \qquad $\rho gh$: presión \emph{de peso} "
                    r"\qquad $p$: presión \emph{estática}", size=28, ancho=11.5).move_to([0, -2.8, 0])
        self.decir("A los tres términos se les llama presión dinámica, presión de peso y presión estática.", FadeIn(nombres))
        self.limpiar()
        self.titulo("Tubo de Venturi: más velocidad, menos presión")

        def h(x):
            return 0.85 - 0.47 * np.exp(-(x / 1.2) ** 2)
        xs = np.linspace(-6.4, 6.4, 200)
        yc = -1.9
        sup = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc + h(x), 0]) for x in xs])
        inf = VMobject(color=TEXTO, stroke_width=4).set_points_smoothly([np.array([x, yc - h(x), 0]) for x in xs])
        agua = VGroup(*[Line([x, yc - h(x), 0], [x, yc + h(x), 0], color=AZUL, stroke_width=6, stroke_opacity=0.32)
                        for x in xs[::3]])
        p0 = 2.6
        tubos = VGroup()
        for x in (-4.2, 0.0, 4.2):
            v = 0.85 / h(x)
            altura = p0 - 0.33 * v * v
            base = yc + h(x)
            tubos.add(VGroup(Rectangle(width=0.32, height=2.9, color=TENUE).move_to([x, base + 1.45, 0]),
                             Rectangle(width=0.32, height=altura, color=AZUL, fill_opacity=0.7, stroke_width=0)
                             .move_to([x, base + altura / 2, 0])))
        eq = X(r"Tubo horizontal: $p+\dfrac{\rho v^2}{2}=$ const. Donde la sección es menor, $v$ es mayor y por tanto "
               r"$p$ es \textbf{menor}.", size=27, ancho=10.5).move_to([0, 2.2, 0])
        self.decir("Veamos la consecuencia más útil y más contraintuitiva. En un tubo horizontal con un "
                   "estrechamiento, la continuidad obliga al líquido a ir más rápido en la parte estrecha. Y por "
                   "Bernoulli, allí la presión es menor: los tubos manométricos lo muestran con columnas más bajas "
                   "justo donde el tubo es más fino.",
                   Create(sup), Create(inf), FadeIn(agua), LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tubos],
                                                                       lag_ratio=0.3), FadeIn(eq), run_time=4)
        apl = X(r"Aplicaciones: medidor de Venturi, pulverizadores, trompas de vacío, carburadores, y el "
                r"\textbf{tubo de Pitot} que mide la velocidad de un avión comparando la presión total con la "
                r"estática.", size=27, ancho=10.5).move_to([0, 1.0, 0])
        self.decir("En este principio se basan el medidor de Venturi, los pulverizadores, las trompas de vacío y el "
                   "tubo de Pitot, que mide la velocidad de un avión comparando la presión total con la estática.",
                   FadeIn(apl))
        self.limpiar()
        err = error_frecuente(r"«Donde el fluido va más rápido, la presión es menor» es cierto \emph{sólo} bajo las "
                              r"hipótesis de Bernoulli y \textbf{a lo largo de una misma línea de corriente}. No es "
                              r"una ley universal ni una relación causal: comparar puntos de líneas distintas, o con "
                              r"viscosidad, o con aporte de energía (una bomba, un ventilador), lleva a conclusiones "
                              r"falsas.", ancho=11.0)
        err.move_to([0, 0.8, 0])
        self.decir("Y una advertencia importante antes de seguir. La frase «donde el fluido va más rápido la presión "
                   "es menor» sólo vale bajo las hipótesis de Bernoulli y a lo largo de una misma línea de corriente. "
                   "No es una ley universal ni una relación de causa y efecto. Comparar puntos de líneas distintas, o "
                   "con viscosidad, o cuando hay una bomba aportando energía, lleva a conclusiones falsas.",
                   FadeIn(err), run_time=4)
        self.limpiar()

    # ================================================================== § 74
    def s74(self):
        self.seccion(74, "Salida de un líquido por un orificio")
        pasos = [(r"\rho g h+p_0+\tfrac12\rho v_{\text{sup}}^2=p_0+\tfrac12\rho v^2",
                  "Apliquemos Bernoulli entre la superficie libre y el orificio. En ambos puntos la presión es la "
                  "atmosférica: en la superficie porque está abierta, y en el chorro porque, ya fuera, el líquido "
                  "está rodeado de aire."),
                 (r"S_{\text{recipiente}}\gg S_{\text{orificio}}\ \Rightarrow\ v_{\text{sup}}\approx0",
                  "Si el recipiente es mucho más ancho que el orificio, la superficie baja muy despacio y su energía "
                  "cinética es despreciable."),
                 (r"v=\sqrt{2gh}",
                  "Queda la fórmula de Torricelli: el líquido sale con la misma velocidad que adquiriría un cuerpo "
                  "cayendo libremente desde la altura hache. No es casualidad: es la misma conservación de la "
                  "energía.")]
        self.cadena(pasos, size=34, centro_y=1.6)
        base_y = -3.3
        H = 3.6
        x_t = -4.4
        tanque = VGroup(Line([x_t - 1.3, base_y + H + 0.5, 0], [x_t - 1.3, base_y, 0], color=TEXTO, stroke_width=4),
                        Line([x_t - 1.3, base_y, 0], [x_t + 1.3, base_y, 0], color=TEXTO, stroke_width=4),
                        Line([x_t + 1.3, base_y, 0], [x_t + 1.3, base_y + H + 0.5, 0], color=TEXTO, stroke_width=4))
        agua = Rectangle(width=2.6, height=H, color=AZUL, fill_opacity=0.4, stroke_width=0).move_to([x_t, base_y + H / 2, 0])
        suelo = Line([x_t - 1.7, base_y, 0], [6.6, base_y, 0], color=TENUE)
        chorros = VGroup()
        for yh, col in ((2.7, VERDE), (1.8, ORO), (0.9, ROJO)):
            hprof = H - yh
            alcance = 2 * np.sqrt(hprof * yh)
            p0 = np.array([x_t + 1.3, base_y + yh, 0])
            chorros.add(ParametricFunction(lambda s, p0=p0, alc=alcance, yh=yh:
                                           p0 + np.array([s * alc, -yh * s * s, 0]), t_range=[0, 1], color=col,
                                           stroke_width=4))
        nota = X(r"Alcance $=2\sqrt{h(H-h)}$: máximo para el orificio a \textbf{media altura}. Dos orificios "
                 r"simétricos respecto del centro dan el \emph{mismo} alcance.", size=26, ancho=4.3).move_to([4.2, -0.9, 0])
        self.decir("Cuanto más profundo está el orificio, más rápido sale el chorro; pero también está más cerca del "
                   "suelo y tiene menos tiempo de vuelo. Los dos efectos compiten, y el alcance máximo corresponde al "
                   "orificio situado a media altura. Además, dos orificios simétricos respecto del centro dan "
                   "exactamente el mismo alcance.",
                   FadeIn(tanque), FadeIn(agua), Create(suelo), LaggedStart(*[Create(c) for c in chorros], lag_ratio=0.3),
                   FadeIn(nota), run_time=4)
        self.limpiar()
        self.complemento()
        vc = marco(VGroup(
            T("Honestidad: la vena contracta", size=28, color=CIAN, bold=True),
            X(r"Torricelli da la \emph{velocidad}, pero el caudal real \textbf{no} es $S\sqrt{2gh}$: el chorro se "
              r"estrecha justo al salir, porque las líneas de corriente convergen y no pueden doblar en ángulo "
              r"recto.", size=27, ancho=10.5),
            M(r"Q_{\text{real}}=\mu\,S\sqrt{2gh},\qquad \mu\approx0{,}62", size=34, color=CIAN),
            X(r"Para un orificio circular de pared delgada, la sección efectiva es sólo el 62~\% de la geométrica. "
              r"Con una boquilla bien perfilada, $\mu$ se acerca a 1.", size=27, ancho=10.5),
        ).arrange(DOWN, buff=0.2), color=CIAN)
        vc.move_to([0, 0.3, 0])
        self.decir("Y aquí una honestidad que conviene tener. Torricelli da bien la velocidad, pero el caudal real no "
                   "es la sección por esa velocidad: el chorro se estrecha justo al salir, porque las líneas de "
                   "corriente convergen y no pueden doblar en ángulo recto. Es la vena contracta. Para un orificio "
                   "circular en pared delgada, la sección efectiva es sólo el sesenta y dos por ciento de la "
                   "geométrica. Con una boquilla bien perfilada el coeficiente se acerca a uno.", FadeIn(vc), run_time=4.5)
        self.fin_complemento()
        self.limpiar()
        pasos = [(r"\dd p=(\rho S v\,\dd t)\,v\ \Rightarrow\ F=\rho v^2S",
                  "Calculemos ahora la fuerza de reacción sobre el recipiente. En un tiempo d te sale una masa ro ese "
                  "ve d te con velocidad ve, es decir, una cantidad de movimiento ro ese ve cuadrado d te. Por la "
                  "segunda ley, el recipiente recibe una fuerza igual y opuesta."),
                 (r"v^2=2gh\ \Rightarrow\ F=2\rho g h S",
                  "Sustituyendo Torricelli."),
                 (r"F_{\text{hidrostática sobre un tapón}}=\rho g h S\ \Rightarrow\ F=2\,F_{\text{tapón}}",
                  "Y aquí la sorpresa que Saveliev subraya: es exactamente el doble de la fuerza que la presión "
                  "hidrostática ejercería sobre un tapón que cerrara el orificio. La razón es que, al fluir el "
                  "líquido, la presión disminuye en toda la zona de pared próxima al orificio, de modo que la pared "
                  "opuesta queda sin compensar. Éste es el principio de la propulsión a chorro.")]
        self.cadena(pasos, size=32, centro_y=0.2)
        self.limpiar()

    # ================================================================== § 75
    def s75(self):
        self.seccion(75, "Fuerzas de rozamiento interno")
        y0, y1 = -2.4, 1.2
        x0, x1 = -6.2, 0.2
        fija = Line([x0, y0, 0], [x1, y0, 0], color=TEXTO, stroke_width=8)
        movil = Line([x0, y1, 0], [x1, y1, 0], color=ORO, stroke_width=8)
        vm = flecha([x1 - 1.6, y1 + 0.4, 0], [x1 + 0.1, y1 + 0.4, 0], color=ORO)
        lvm = M(r"v_0", size=28, color=ORO).next_to(vm, UP, buff=0.05)
        capas = VGroup()
        for k in range(1, 8):
            y = y0 + (y1 - y0) * k / 8
            capas.add(flecha([-4.6, y, 0], [-4.6 + 3.3 * k / 8, y, 0], color=AZUL, grosor=3))
        perfil = Line([-4.6, y0, 0], [-4.6 + 3.3, y1, 0], color=VERDE, stroke_width=2)
        eqs = VGroup(
            X(r"El fluido \textbf{se adhiere} a las paredes: la capa pegada a cada placa se mueve con ella. Entre "
              r"capas vecinas hay rozamiento.", size=27, ancho=4.9),
            M(r"F=\eta\left|\frac{\dd v}{\dd z}\right|S", size=40, color=ORO),
            X(r"$\eta$: \textbf{viscosidad} (Pa$\cdot$s). La fuerza depende del \emph{gradiente} de velocidad, no de "
              r"la velocidad.", size=27, ancho=4.9),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        ajustar(eqs, ancho=5.0, alto=2.5, centro=np.array([3.9, 1.15, 0]))
        self.decir("Pasemos al líquido real. Entre dos placas, una fija y otra que se mueve, el fluido se adhiere a "
                   "ambas: la capa pegada a cada placa se mueve con ella. Las capas intermedias se deslizan unas "
                   "sobre otras con velocidades que varían linealmente.",
                   Create(fija), Create(movil), GrowArrow(vm), FadeIn(lvm),
                   LaggedStart(*[GrowArrow(c) for c in capas], lag_ratio=0.15), Create(perfil), FadeIn(eqs[0]), run_time=3.5)
        self.decir("Newton propuso que la fuerza entre capas es proporcional al área y al gradiente de velocidad. El "
                   "coeficiente eta es la viscosidad. Fíjate en que lo que importa no es la velocidad sino su "
                   "gradiente: un fluido que se mueve todo a la vez, sin deslizamiento entre capas, no sufre "
                   "rozamiento interno.", FadeIn(eqs[1:]), run_time=3)
        t = tabla([[r"Aire (20 °C)", r"$1{,}8\cdot10^{-5}$"], [r"Agua (20 °C)", r"$1{,}0\cdot10^{-3}$"],
                   [r"Agua (80 °C)", r"$3{,}6\cdot10^{-4}$"], [r"Aceite de oliva", r"$\sim8\cdot10^{-2}$"],
                   [r"Glicerina (20 °C)", r"$\sim1{,}5$"], [r"Miel", r"$\sim10$"]],
                  cabeceras=["Fluido", r"$\eta$ (Pa$\cdot$s)"], colores=[TEXTO, ORO], size=25)
        ajustar(t, ancho=5.0, alto=2.9, centro=np.array([3.9, -1.92, 0]))
        self.decir("Los órdenes de magnitud abarcan seis décadas: del aire a la miel. Y observa el agua a veinte y a "
                   "ochenta grados.", FadeIn(t), run_time=2.5)
        self.limpiar()
        self.complemento()
        comp = VGroup(
            marco(VGroup(T("Líquidos", size=26, color=AZUL, bold=True),
                         X(r"Al calentar, $\eta$ \textbf{disminuye}: las moléculas vencen más fácilmente la atracción "
                           r"de sus vecinas. El aceite caliente fluye mejor.", size=26, ancho=4.5)
                         ).arrange(DOWN, buff=0.2), color=AZUL),
            marco(VGroup(T("Gases", size=26, color=ROJO, bold=True),
                         X(r"Al calentar, $\eta$ \textbf{aumenta}: la viscosidad se debe al transporte de cantidad de "
                           r"movimiento entre capas por moléculas que las cruzan, y éstas van más rápido.",
                           size=26, ancho=4.5)).arrange(DOWN, buff=0.2), color=ROJO),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.2, 0])
        self.decir("Y un detalle que revela el mecanismo microscópico: al calentar, la viscosidad de los líquidos "
                   "disminuye, pero la de los gases aumenta. Son mecanismos distintos. En los líquidos la viscosidad "
                   "procede de la atracción entre moléculas vecinas, que el calor ayuda a vencer. En los gases "
                   "procede del transporte de cantidad de movimiento por moléculas que saltan de una capa a otra, y "
                   "al calentar saltan más deprisa.", FadeIn(comp), run_time=4.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 76
    def s76(self):
        self.seccion(76, "Corrientes laminar y turbulenta")
        C1, C2 = LEFT * 3.5 + DOWN * 0.3, RIGHT * 3.5 + DOWN * 0.3
        lam = VGroup(*[Line(C1 + np.array([-2.8, y, 0]), C1 + np.array([2.8, y, 0]), color=AZUL, stroke_width=2)
                       for y in np.linspace(-1.4, 1.4, 9)])
        rng = np.random.default_rng(7)
        tur = VGroup()
        for y in np.linspace(-1.4, 1.4, 9):
            xs = np.linspace(-2.8, 2.8, 60)
            amp = 0.05 + 0.33 * (xs + 2.8) / 5.6
            ruido = np.cumsum(rng.normal(0, 1, 60))
            ruido = (ruido - ruido.mean()) / (np.abs(ruido).max() + 1e-6)
            ys = y + amp * ruido + 0.14 * np.sin(3 * xs + y * 5) * (xs + 2.8) / 5.6
            tur.add(VMobject(color=ROJO, stroke_width=2).set_points_smoothly(
                [C2 + np.array([x, yy, 0]) for x, yy in zip(xs, ys)]))
        l1 = T("Laminar", size=28, color=AZUL, bold=True).next_to(lam, UP, buff=0.35)
        l2 = T("Turbulenta", size=28, color=ROJO, bold=True).next_to(tur, UP, buff=0.35)
        d1 = X(r"Capas que se deslizan sin mezclarse. Reversible, predecible.", size=26, ancho=4.6).next_to(lam, DOWN, buff=0.35)
        d2 = X(r"Remolinos, fluctuaciones desordenadas, mezcla intensa. Impredecible en detalle.", size=26, ancho=4.6).next_to(tur, DOWN, buff=0.35)
        self.decir("Hay dos regímenes de corriente, y la diferencia es cualitativa. En la laminar, el fluido se mueve "
                   "en capas que se deslizan sin mezclarse.", Create(lam), FadeIn(l1), FadeIn(d1), run_time=2)
        self.decir("En la turbulenta aparecen remolinos y fluctuaciones desordenadas, la velocidad en cada punto "
                   "varía erráticamente, y hay mezcla intensa. El detalle es impredecible, aunque las medias sean "
                   "estables.", Create(tur), FadeIn(l2), FadeIn(d2), run_time=2.5)
        self.limpiar()
        pasos = [(r"\text{Fuerzas de inercia}\sim\rho v^2 l^2,\qquad \text{fuerzas viscosas}\sim\eta v\,l",
                  "¿Qué decide el régimen? Comparemos los dos tipos de fuerzas que actúan sobre una porción de "
                  "fluido. Las de inercia van como ro ve cuadrado por el área; las viscosas, como eta por la "
                  "velocidad por la longitud."),
                 (r"\mathrm{Re}=\frac{\rho v^2l^2}{\eta vl}=\frac{\rho\,v\,l}{\eta}",
                  "Su cociente es un número sin dimensiones: el número de Reynolds. Es el único parámetro que "
                  "gobierna el problema, y eso se demuestra escribiendo las ecuaciones del movimiento en forma "
                  "adimensional."),
                 (r"\mathrm{Re}\ \text{pequeño}\Rightarrow\text{laminar};\qquad \mathrm{Re}\ \text{grande}\Rightarrow\text{turbulenta}",
                  "Con números de Reynolds pequeños domina la viscosidad y amortigua cualquier perturbación: la "
                  "corriente es laminar. Con números grandes domina la inercia y las perturbaciones crecen.")]
        self.cadena(pasos, size=32, centro_y=1.2)
        notas = VGroup(
            vineta(X(r"En un tubo, con $l=$ \emph{diámetro}, la transición ocurre hacia $\mathrm{Re}\approx2300$. "
                     r"\textbf{Cuidado}: el valor depende de si se usa el radio o el diámetro, y de las "
                     r"perturbaciones a la entrada.", size=26, ancho=10.5), color=ORO),
            vineta(X(r"\textbf{Principio de semejanza}: dos flujos alrededor de cuerpos geométricamente semejantes y "
                     r"con el \emph{mismo} $\mathrm{Re}$ son semejantes. Por eso se ensayan maquetas en túneles "
                     r"aerodinámicos.", size=26, ancho=10.5), color=VERDE),
            vineta(X(r"Órdenes de magnitud: bacteria nadando $\mathrm{Re}\sim10^{-4}$; \ persona nadando "
                     r"$\sim10^{6}$; \ avión $\sim10^{7}$.", size=26, ancho=10.5), color=CIAN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0, -1.9, 0])
        self.decir("En un tubo, usando el diámetro como longitud característica, la transición ocurre hacia dos mil "
                   "trescientos; pero cuidado, porque el valor depende de si se toma el radio o el diámetro y de lo "
                   "limpia que sea la entrada.", FadeIn(notas[0]))
        self.decir("Y de aquí sale el principio de semejanza: dos flujos alrededor de cuerpos geométricamente "
                   "semejantes, con el mismo número de Reynolds, son semejantes. Por eso se ensayan maquetas en "
                   "túneles aerodinámicos. Para hacerte una idea: una bacteria nadando tiene Reynolds de diez a la "
                   "menos cuatro, y vive en un mundo donde la inercia no existe; un avión, diez a la siete.",
                   FadeIn(notas[1:]), run_time=4)
        self.limpiar()

    # ================================================================== § 77
    def s77(self):
        self.seccion(77, "Corriente de un líquido por un tubo redondo")
        R = 1.5
        x0, x1 = -6.3, -0.9
        yc = -0.4
        tubo = VGroup(Line([x0, yc + R, 0], [x1, yc + R, 0], color=TEXTO, stroke_width=5),
                      Line([x0, yc - R, 0], [x1, yc - R, 0], color=TEXTO, stroke_width=5))
        xa = -5.2
        vmax = 3.3
        flechas = VGroup(*[flecha([xa, yc + r, 0], [xa + vmax * (1 - (r / R) ** 2) + 0.01, yc + r, 0], color=AZUL, grosor=3)
                           for r in np.linspace(-R * 0.95, R * 0.95, 11)])
        parab = ParametricFunction(lambda r: np.array([xa + vmax * (1 - (r / R) ** 2), yc + r, 0]),
                                   t_range=[-R, R], color=ORO, stroke_width=3)
        cil = VGroup(DashedLine([xa - 0.8, yc + 0.75, 0], [x1 - 0.2, yc + 0.75, 0], color=VERDE),
                     DashedLine([xa - 0.8, yc - 0.75, 0], [x1 - 0.2, yc - 0.75, 0], color=VERDE))
        lr = M("r", size=26, color=VERDE).next_to(cil[0], LEFT, buff=0.1)
        pasos = [(r"\Delta p\,\pi r^2=-\eta\,\frac{\dd v}{\dd r}\,2\pi r\,l",
                  "Aislemos un cilindro de líquido de radio erre, coaxial con el tubo. En régimen estacionario no "
                  "acelera, de modo que la fuerza de presión sobre sus bases se equilibra exactamente con la fuerza "
                  "viscosa sobre su superficie lateral."),
                 (r"\dd v=-\frac{\Delta p}{2\eta l}\,r\,\dd r",
                  "Despejamos el gradiente de velocidad y separamos variables."),
                 (r"v(r)=\frac{\Delta p}{4\eta l}\left(R^2-r^2\right)",
                  "Integrando con la condición de que la velocidad es nula junto a la pared, porque el fluido se "
                  "adhiere, sale un perfil parabólico: máximo en el eje y nulo en las paredes."),
                 (r"Q=\int_0^R v(r)\,2\pi r\,\dd r=\frac{\pi R^4\,\Delta p}{8\eta l}",
                  "Y el caudal se obtiene sumando sobre anillos: es la fórmula de Poiseuille.")]
        self.play(Create(tubo), Create(cil), FadeIn(lr), run_time=1.2)
        self.cadena(pasos, size=30, x=3.4, ancho=7.0, centro_y=0.1)
        self.play(LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.08), Create(parab), run_time=2)
        self.limpiar()
        self.titulo("La cuarta potencia del radio")
        notas = VGroup(
            vineta(X(r"$Q\propto R^4$: si el radio se reduce a la mitad, el caudal cae \textbf{16 veces} con la misma "
                     r"diferencia de presión.", size=28, ancho=10.5), color=ORO),
            vineta(X(r"Por eso una arteria que se estrecha un 20~\% ya reduce el flujo un 60~\%, y el corazón debe "
                     r"subir la presión para compensar.", size=28, ancho=10.5), color=ROJO),
            vineta(X(r"Y por eso conviene una tubería de desagüe gruesa: duplicar el diámetro multiplica el caudal "
                     r"por 16.", size=28, ancho=10.5), color=VERDE),
            vineta(X(r"Midiendo $Q$, $\Delta p$, $R$ y $l$ se obtiene $\eta$: es la base del \emph{viscosímetro "
                     r"capilar}.", size=28, ancho=10.5), color=CIAN),
            vineta(X(r"\emph{Validez}: sólo en régimen \textbf{laminar} ($\mathrm{Re}\lesssim2300$) y lejos de la "
                     r"entrada del tubo.", size=28, ancho=10.5), color=TENUE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([0, 0.1, 0])
        self.decir("Lo notable de la fórmula de Poiseuille es la cuarta potencia del radio. Si el radio se reduce a "
                   "la mitad, el caudal cae dieciséis veces con la misma diferencia de presión.", FadeIn(notas[0]))
        self.decir("Por eso una arteria que se estrecha un veinte por ciento reduce el flujo un sesenta por ciento, y "
                   "el corazón tiene que subir la presión para compensar. Y por eso conviene una tubería de desagüe "
                   "gruesa. Midiendo el caudal y la caída de presión se obtiene la viscosidad: es el viscosímetro "
                   "capilar.", FadeIn(notas[1:4]), run_time=3.5)
        self.decir("Y la validez, que conviene no olvidar: sólo en régimen laminar y lejos de la entrada del tubo, "
                   "donde el perfil aún se está formando.", FadeIn(notas[4]))
        self.limpiar()

    # ================================================================== complemento
    def cuerpos(self):
        self.seccion(None, "Complemento: cuerpos que se mueven en un fluido",
                     "Y terminamos con un complemento: el movimiento de cuerpos dentro de un fluido.")
        self.complemento()
        self.titulo("La paradoja de d'Alembert")
        C = LEFT * 2.6 + DOWN * 0.5
        esc = 0.95
        cil = Circle(radius=1.0 * esc, color=TEXTO, fill_color=TENUE, fill_opacity=0.55).move_to(C)
        lineas = VGroup()
        for y0 in np.concatenate([np.arange(-3.0, -0.08, 0.42), np.arange(0.12, 3.1, 0.42)]):
            pts = linea_corriente(y0, G=0.0)
            qs = [C + esc * np.array([p[0], p[1], 0]) for p in pts[::4]]
            qs = [q for q in qs if q[0] <= 1.05]
            if len(qs) > 3:
                lineas.add(VMobject(color=AZUL, stroke_width=2).set_points_smoothly(qs))
        txt = VGroup(
            X(r"Flujo de un líquido \emph{ideal} alrededor de un cilindro: las líneas de corriente son "
              r"\textbf{simétricas} delante y detrás.", size=27, ancho=4.9),
            X(r"Por simetría, la distribución de presiones también lo es: la resultante es \textbf{cero}.",
              size=27, ancho=4.9, color=ROJO),
            X(r"\textbf{Paradoja de d'Alembert}: en un fluido ideal no hay resistencia. Un avión no gastaría "
              r"combustible y un barco navegaría solo.", size=27, ancho=4.9, color=ROJO),
            X(r"Conclusión: la viscosidad, por pequeña que sea, \emph{nunca} es despreciable cerca de la superficie "
              r"del cuerpo.", size=27, ancho=4.9, color=VERDE),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([4.0, 0.2, 0])
        self.decir("Empecemos con el líquido ideal. Al rodear un cilindro, las líneas de corriente salen simétricas "
                   "delante y detrás.", FadeIn(cil), LaggedStart(*[Create(l) for l in lineas], lag_ratio=0.06), run_time=3)
        self.decir("Y si las velocidades son simétricas, por Bernoulli las presiones también lo son, de modo que su "
                   "resultante es exactamente cero. Es la paradoja de d'Alembert: en un fluido ideal no hay "
                   "resistencia alguna. Un avión no gastaría combustible. La conclusión es que la viscosidad, por "
                   "pequeña que sea, nunca es despreciable cerca de la superficie del cuerpo.", FadeIn(txt), run_time=4.5)
        self.limpiar()
        self.titulo("Capa límite, desprendimiento y estela")
        pts = [(r"\textbf{Capa límite}: una película delgada pegada al cuerpo donde la velocidad pasa de $0$ (en la "
                r"pared) al valor exterior. Ahí la viscosidad \emph{siempre} domina, por grande que sea $\mathrm{Re}$.",
                "La clave, que descubrió Prandtl en mil novecientos cuatro, es que la viscosidad no actúa en todo el "
                "fluido sino en una película delgada pegada al cuerpo, la capa límite, donde la velocidad pasa de "
                "cero en la pared al valor exterior."),
               (r"Detrás del cuerpo la presión \emph{aumenta}; el fluido de la capa límite, ya frenado, no puede "
                r"avanzar contra ella y la capa se \textbf{desprende}, formando una \emph{estela} de remolinos.",
                "Detrás del cuerpo la presión vuelve a subir, y el fluido de la capa límite, que ya viene frenado, no "
                "tiene energía para avanzar contra ese gradiente adverso. La capa se desprende y deja una estela de "
                "remolinos."),
               (r"En la estela la presión es \emph{baja}: aparece una resistencia de presión mucho mayor que la "
                r"viscosa pura. $\ F=C_x\,\dfrac{\rho v^2}{2}\,S$.",
                "En la estela la presión es baja, de modo que el cuerpo es succionado hacia atrás. Así nace la "
                "resistencia de presión, que suele ser mucho mayor que la viscosa, y se escribe con un coeficiente "
                "adimensional que se mide en el túnel."),
               (r"\textbf{Formas aerodinámicas}: su función no es «cortar el aire», sino \emph{retrasar el "
                r"desprendimiento} alargando la parte trasera.",
                "Y ahora se entiende para qué sirve una forma aerodinámica: no para cortar el aire, sino para "
                "retrasar el desprendimiento alargando suavemente la parte trasera. Por eso las gotas de agua y los "
                "peces son romos por delante y afilados por detrás, y no al revés.")]
        self.puntos(pts, size=27, ancho=11.5, buff=0.3)
        self.limpiar()
        self.titulo("Dos regímenes extremos")
        izq = VGroup(T("Re ≪ 1: ley de Stokes", size=26, color=VERDE, bold=True),
                     M(r"F=6\pi\eta r v", size=36, color=VERDE),
                     X(r"Resistencia \emph{viscosa}, proporcional a $v$. Vale para gotas de niebla, bacterias, "
                       r"sedimentación.", size=26, ancho=4.4),
                     X(r"Midiendo la \emph{velocidad límite} de una bolita que cae se obtiene $\eta$; con ello midió "
                       r"Millikan la carga del electrón.", size=26, ancho=4.4, color=CIAN))
        izq.arrange(DOWN, buff=0.2)
        der = VGroup(T("Re grande: resistencia de presión", size=24, color=ROJO, bold=True),
                     M(r"F=C_x\,\frac{\rho v^2}{2}\,S", size=36, color=ROJO),
                     X(r"Proporcional a $v^2$. $C_x\approx0{,}5$ para una esfera, $\approx1{,}2$ para un disco plano, "
                       r"$\approx0{,}04$ para un perfil de ala.", size=26, ancho=4.4),
                     X(r"\emph{Crisis de la resistencia}: hacia $\mathrm{Re}\sim3\cdot10^5$ la capa límite se vuelve "
                       r"turbulenta, se desprende \emph{más tarde}, y $C_x$ \textbf{cae} bruscamente. Por eso las "
                       r"pelotas de golf tienen hoyuelos.", size=26, ancho=4.4, color=CIAN))
        der.arrange(DOWN, buff=0.2)
        self.dos_columnas(izq, der, ("", ""), (VERDE, ROJO),
                          narr="A números de Reynolds muy pequeños la resistencia es puramente viscosa y proporcional "
                               "a la velocidad: es la ley de Stokes, con la que se mide la viscosidad y con la que "
                               "Millikan midió la carga del electrón. A números grandes domina la resistencia de "
                               "presión, proporcional al cuadrado de la velocidad. Y hay un fenómeno sorprendente: "
                               "hacia Reynolds de trescientos mil, la capa límite se vuelve turbulenta, se desprende "
                               "más tarde, la estela se estrecha y la resistencia cae bruscamente. Es la crisis de la "
                               "resistencia, y es la razón de que las pelotas de golf tengan hoyuelos: una pelota "
                               "rugosa llega más lejos que una lisa.")
        self.limpiar()
        self.titulo("Sustentación: por qué vuela un avión")
        C = LEFT * 2.6 + DOWN * 0.3
        esc = 0.95
        cil = Circle(radius=1.0 * esc, color=TEXTO, fill_color=TENUE, fill_opacity=0.55).move_to(C)
        G = 4.5
        lineas = VGroup()
        for y0 in np.concatenate([np.arange(-3.0, -0.3, 0.45), np.arange(0.25, 3.1, 0.38)]):
            pts = linea_corriente(y0, G=G)
            qs = [C + esc * np.array([p[0], p[1], 0]) for p in pts[::4]]
            qs = [q for q in qs if q[0] <= 1.05]
            if len(qs) > 3:
                lineas.add(VMobject(color=AZUL, stroke_width=2).set_points_smoothly(qs))
        giro = CurvedArrow(C + 1.35 * esc * np.array([0.7, 0.7, 0]), C + 1.35 * esc * np.array([-0.7, 0.7, 0]),
                           color=ORO, angle=PI / 2.2)
        lift = flecha(C, C + UP * 1.9, color=VERDE, grosor=6)
        llift = M(r"\vb F_{\text{sust}}", size=28, color=VERDE).next_to(lift.get_end(), RIGHT, buff=0.1)
        txt = VGroup(
            X(r"Si al flujo se le superpone una \textbf{circulación} $\Gamma$ (por el giro del cuerpo o por la forma "
              r"asimétrica del ala), la simetría se rompe: arriba más rápido, abajo más lento.", size=26, ancho=4.9),
            M(r"F_{\text{sust}}=\rho\,v\,\Gamma\ \ \text{(Zhukovski--Kutta)}", size=30, color=VERDE),
            X(r"Perpendicular a la corriente, proporcional a la circulación. La genera la viscosidad, al fijar el "
              r"punto de salida del flujo en el borde de fuga (condición de Kutta).", size=26, ancho=4.9),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([4.0, 0.3, 0])
        self.decir("Y llegamos a la sustentación. Si al flujo le superponemos una circulación, ya sea porque el "
                   "cuerpo gira o porque el ala tiene forma asimétrica y un borde de fuga afilado, la simetría se "
                   "rompe: el fluido pasa más rápido por arriba y más despacio por abajo.",
                   FadeIn(cil), LaggedStart(*[Create(l) for l in lineas], lag_ratio=0.05), Create(giro), run_time=4)
        self.decir("El resultado es una fuerza perpendicular a la corriente, proporcional a la densidad, la velocidad "
                   "y la circulación: es el teorema de Zhukovski y Kutta. Y quien genera esa circulación es, otra "
                   "vez, la viscosidad, que obliga al flujo a salir limpiamente por el borde de fuga.",
                   GrowArrow(lift), FadeIn(llift), FadeIn(txt), run_time=4)
        self.limpiar()
        err = error_frecuente(r"La explicación habitual —«las dos porciones de aire que se separan en el borde de "
                              r"ataque deben \emph{reencontrarse} en el de salida, y como el camino de arriba es más "
                              r"largo, el aire va más rápido»— es \textbf{falsa}. No hay ninguna ley que obligue a "
                              r"reencontrarse, y de hecho el aire de arriba llega \emph{antes}. Además, un ala "
                              r"simétrica con ángulo de ataque, o una placa plana, también sustentan.", ancho=11.0)
        err.move_to([0, 1.3, 0])
        bien = marco(X(r"Explicación correcta: el ala \textbf{desvía hacia abajo} una gran masa de aire por unidad de "
                       r"tiempo; por la \emph{tercera ley de Newton}, el aire empuja el ala hacia arriba. Bernoulli y "
                       r"la circulación describen el \emph{cómo}; la conservación de la cantidad de movimiento "
                       r"explica el \emph{porqué}.", size=27, ancho=11.0), color=VERDE)
        bien.move_to([0, -1.4, 0])
        self.decir("Y aquí hay que desmontar la explicación que aparece en casi todos los libros divulgativos: que "
                   "las dos porciones de aire separadas en el borde de ataque deben reencontrarse en el de salida, y "
                   "que como el camino de arriba es más largo el aire va más rápido. Es falsa. No hay ninguna ley "
                   "que obligue a reencontrarse, y de hecho el aire de arriba llega antes. Además, un ala simétrica "
                   "con ángulo de ataque, o una simple placa plana inclinada, también sustentan.", FadeIn(err), run_time=5)
        self.decir("La explicación correcta cabe en una línea del capítulo tres: el ala desvía hacia abajo una gran "
                   "masa de aire por segundo, y por la tercera ley de Newton el aire empuja el ala hacia arriba. "
                   "Bernoulli y la circulación describen cómo ocurre; la conservación de la cantidad de movimiento "
                   "explica por qué.", FadeIn(bien), run_time=4)
        self.limpiar()
        mag = X(r"El mismo mecanismo, con el cuerpo girando, es el \textbf{efecto Magnus}: curva la trayectoria de "
                r"una pelota con efecto, de un balón en un saque de esquina y de una bala de cañón. Lo describió "
                r"Zhukovski, que dio su nombre a la teoría del ala.", size=28, ancho=11.0).move_to([0, 0.3, 0])
        self.decir("Y el mismo mecanismo, con el cuerpo girando, es el efecto Magnus: lo que curva la trayectoria de "
                   "una pelota con efecto, de un balón en un saque de esquina o de una bala de cañón.", FadeIn(mag))
        self.fin_complemento()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo IX", [
            ("Hidrostática", [r"$p=p_0+\rho gh$; Pascal", r"Arquímedes: $F=\rho gV$",
                              r"Líquido ideal: incompresible y sin viscosidad"]),
            ("Continuidad", [r"$\rho Sv=$ const", r"Incompresible: $S_1v_1=S_2v_2$",
                             r"Diferencial: $\partial\rho/\partial t+\nabla\cdot(\rho\vb v)=0$"]),
            ("Bernoulli", [r"$\dfrac{\rho v^2}{2}+\rho gh+p=$ const",
                           r"Ideal, estacionario, incompresible, \emph{misma} línea de corriente",
                           r"Venturi, Pitot, pulverizador"]),
            ("Orificio", [r"Torricelli: $v=\sqrt{2gh}$", r"Alcance $2\sqrt{h(H-h)}$",
                          r"Reacción $F=2\rho ghS$; vena contracta $\mu\approx0{,}62$"]),
            ("Fluido real", [r"$F=\eta|\dd v/\dd z|\,S$", r"$\mathrm{Re}=\rho vl/\eta$; transición $\sim2300$",
                             r"Poiseuille: $v(r)=\dfrac{\Delta p}{4\eta l}(R^2-r^2)$, \ $Q=\dfrac{\pi R^4\Delta p}{8\eta l}$"]),
            ("Cuerpos", [r"d'Alembert: sin viscosidad no hay resistencia",
                         r"Stokes $F=6\pi\eta rv$; \ presión $F=C_x\rho v^2S/2$",
                         r"Sustentación $F=\rho v\Gamma$ (Zhukovski)"]),
        ], ["Recojamos el capítulo.",
            "Un fluido se describe por campos, no por trayectorias. La conservación de la masa da la continuidad, y "
            "la de la energía da Bernoulli, con sus cuatro hipótesis que conviene recordar siempre.",
            "De Bernoulli salen el efecto Venturi y la fórmula de Torricelli, con el matiz de la vena contracta.",
            "En el fluido real aparece la viscosidad, y con ella el número de Reynolds, que decide si la corriente es "
            "laminar o turbulenta y permite ensayar maquetas. En régimen laminar, el caudal por un tubo va con la "
            "cuarta potencia del radio.",
            "Y para los cuerpos: sin viscosidad no habría resistencia; la capa límite y su desprendimiento explican "
            "la resistencia real, y la circulación explica la sustentación."])
        self.cierre("Con esto cerramos el recorrido por la mecánica del primer tomo de Saveliev: desde la descripción "
                    "del movimiento de un punto hasta el vuelo de un ala. Si algo conviene llevarse de estos nueve "
                    "capítulos, es que las leyes de conservación son más robustas que las leyes de fuerzas, y que "
                    "toda ley física viene con un dominio de validez que hay que conocer. ¡Buen estudio!")
