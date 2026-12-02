"""Capítulo VI. Gravitación universal (§ 45 – § 48)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def kepler(t, a=3.0, e=0.6):
    Mn = 2 * PI * t
    E = Mn
    for _ in range(30):
        E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
    b = a * np.sqrt(1 - e * e)
    return np.array([a * (np.cos(E) - e), b * np.sin(E), 0])


def orbita(v0, r0=1.05, dt=0.002, tmax=40.0, rmax=6.0):
    """Integra una órbita (GM = 1, radio terrestre = 1) lanzada horizontalmente desde (0, r0)."""
    p = np.array([0.0, r0])
    v = np.array([v0, 0.0])
    pts = [p.copy()]
    t = 0.0

    def acc(q):
        r = np.linalg.norm(q)
        return -q / r ** 3
    while t < tmax:
        k1v = acc(p)
        k1p = v
        k2v = acc(p + 0.5 * dt * k1p)
        k2p = v + 0.5 * dt * k1v
        k3v = acc(p + 0.5 * dt * k2p)
        k3p = v + 0.5 * dt * k2v
        k4v = acc(p + dt * k3p)
        k4p = v + dt * k3v
        p = p + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += dt
        pts.append(p.copy())
        r = np.linalg.norm(p)
        if r < 1.0 or r > rmax:
            break
        if len(pts) > 50 and np.linalg.norm(p - pts[0]) < 0.01:
            break
    return np.array(pts)


class Cap06Gravitacion(Leccion):
    CAP = "VI"
    TITULO_CAP = "Gravitación universal"

    def construct(self):
        self.portada(
            "VI", "Gravitación universal",
            ["§ 45. Ley de la gravitación universal", "§ 46. Campo gravitatorio",
             "§ 47. Principio de equivalencia", "§ 48. Velocidades cósmicas"],
            ["Capítulo seis: la gravitación universal.",
             "Veremos cómo Newton dedujo la ley de la gravitación a partir de las leyes de Kepler, el concepto de campo "
             "gravitatorio, el principio de equivalencia entre masa inercial y gravitatoria, y las velocidades cósmicas.",
             "Usaremos mucho lo aprendido en el capítulo tres sobre el movimiento en un campo central."])
        self.s45()
        self.s46()
        self.s47()
        self.s48()
        self.final()

    # ------------------------------------------------------------------ § 45
    def s45(self):
        self.seccion(45, "Ley de la gravitación universal")
        tit = T("Las leyes de Kepler", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        F = LEFT * 2.6 + DOWN * 0.9
        a, e = 2.6, 0.5
        orb = ParametricFunction(lambda s: F + kepler(s, a, e), t_range=[0, 1, 0.002], color=TENUE, stroke_width=2)
        sol = Dot(F, radius=0.16, color=ORO)
        F2 = F + LEFT * 2 * a * e
        foco2 = Dot(F2, radius=0.05, color=TENUE)
        tt = ValueTracker(0)
        pl = always_redraw(lambda: Dot(F + kepler(tt.get_value(), a, e), radius=0.1, color=AZUL))
        leyes = VGroup(
            X(r"\textbf{1.ª}: los planetas describen elipses con el Sol en uno de sus focos.", size=28, ancho=5.8),
            X(r"\textbf{2.ª}: el radio vector barre áreas iguales en tiempos iguales.", size=28, ancho=5.8),
            X(r"\textbf{3.ª}: $T^2/a^3$ es igual para todos los planetas.", size=28, ancho=5.8),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.7 + DOWN * 0.3)
        self.decir("Kepler, a partir de las observaciones de Tycho Brahe, estableció tres leyes. Primera: los planetas "
                   "describen elipses con el Sol en uno de los focos.",
                   FadeIn(tit), Create(orb), FadeIn(sol), FadeIn(foco2), FadeIn(pl), FadeIn(leyes[0]))
        self.decir("Segunda: el radio vector barre áreas iguales en tiempos iguales, lo que ya explicamos con la "
                   "conservación del momento angular.", FadeIn(leyes[1]), tt.animate.set_value(1), run_time=4, rate_func=linear)
        self.decir("Y tercera: el cuadrado del período es proporcional al cubo del semieje mayor, con la misma "
                   "constante para todos los planetas.", FadeIn(leyes[2]))
        pl.clear_updaters()
        self.limpiar()
        pasos = [
            (r"F=\frac{mv^2}{r}=\frac{4\pi^2mr}{T^2}", "Newton razonó así. Para una órbita casi circular, la fuerza sobre el "
             "planeta es la centrípeta: eme ve cuadrado sobre erre, con ve igual a dos pi erre sobre te."),
            (r"T^2=Cr^3\ \Rightarrow\ F=\frac{4\pi^2}{C}\,\frac{m}{r^2}", "Usando la tercera ley de Kepler, la fuerza resulta "
             "proporcional a la masa del planeta e inversamente proporcional al cuadrado de la distancia."),
            (r"F=\gamma\,\frac{m_1m_2}{r^2}", "Por la tercera ley de Newton, la fuerza también debe ser proporcional a la masa "
             "del Sol. Así llegamos a la ley de la gravitación universal. Gamma es la constante de gravitación."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=52)
        notas = VGroup(
            X(r"$\gamma=6{,}67\cdot10^{-11}$ N$\cdot$m$^2$/kg$^2$", size=34, color=ORO),
            X(r"Vale para partículas y también para esferas homogéneas, con $r$ medida entre sus centros (§\,46).", size=30, ancho=12),
        ).arrange(DOWN, buff=0.35).shift(DOWN * 0.6)
        self.decir("Su valor es seis coma sesenta y siete por diez a la menos once newtons metro cuadrado por kilogramo "
                   "cuadrado: muy pequeño, por eso la atracción entre objetos cotidianos es imperceptible. La ley vale "
                   "para partículas, y también para esferas homogéneas midiendo la distancia entre centros.", FadeIn(notas))
        self.limpiar()

        self.complemento()
        tit = T("La prueba de la Luna", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        pasos = VGroup(
            M(r"w_{\text{Luna}}=\frac{4\pi^2r}{T^2}\approx\frac{4\pi^2\,(3{,}84\cdot10^8\ \text{m})}{(27{,}3\ \text{d})^2}\approx2{,}7\cdot10^{-3}\ \text{m/s}^2", size=38),
            M(r"\frac{g}{60^2}=\frac{9{,}8}{3600}\approx2{,}7\cdot10^{-3}\ \text{m/s}^2", size=40, color=ORO),
        ).arrange(DOWN, buff=0.6).shift(UP * 0.5)
        self.decir("Newton comprobó su ley con la Luna. Su aceleración centrípeta, calculada con su distancia y su período, "
                   "es unos dos coma siete milímetros por segundo cuadrado.", FadeIn(tit), Write(pasos[0]))
        self.decir("La Luna está a unos sesenta radios terrestres. Si la fuerza decrece con el cuadrado de la distancia, su "
                   "aceleración debe ser ge dividida por sesenta al cuadrado: el mismo valor. La fuerza que hace caer una "
                   "manzana es la que mantiene a la Luna en su órbita.", Write(pasos[1]))
        self.fin_complemento()
        self.limpiar()

        tit = T("La balanza de torsión de Cavendish (1798)", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 2.5 + DOWN * 0.6
        ang = ValueTracker(0)

        def balanza():
            a = ang.get_value()
            u = np.array([np.cos(a), np.sin(a), 0])
            return VGroup(Line(C - 2.0 * u, C + 2.0 * u, color=TEXTO, stroke_width=4),
                          Dot(C + 2.0 * u, radius=0.15, color=AZUL), Dot(C - 2.0 * u, radius=0.15, color=AZUL),
                          Line(C, C + 1.2 * np.array([np.cos(a + 2 * a + 1.2), np.sin(3 * a + 1.2), 0]), color=ORO, stroke_width=1.5))
        b = always_redraw(balanza)
        grandes = VGroup(Circle(radius=0.55, color=ROJO, fill_opacity=0.5).move_to(C + np.array([2.0, 0.75, 0])),
                         Circle(radius=0.55, color=ROJO, fill_opacity=0.5).move_to(C + np.array([-2.0, -0.75, 0])))
        hilo = Dot(C, radius=0.08, color=TEXTO)
        txt = VGroup(
            X(r"Vista desde arriba: varilla colgada de un hilo fino, con dos esferas pequeñas.", size=28, ancho=5.5),
            X(r"Las esferas grandes las atraen: el hilo se tuerce un ángulo pequeño, medido con un rayo de luz reflejado en un espejo.", size=28, ancho=5.5),
            X(r"Conocido $\gamma$: $\ M_{\oplus}=\dfrac{gR^2}{\gamma}\approx6\cdot10^{24}$ kg", size=30, ancho=5.5, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.8 + DOWN * 0.3)
        self.decir("Cavendish midió gamma con una balanza de torsión. Una varilla con dos esferas pequeñas cuelga de un hilo "
                   "muy fino.", FadeIn(tit), FadeIn(b), FadeIn(hilo), FadeIn(txt[0]))
        self.decir("Al acercar dos esferas grandes, la atracción gira la varilla un ángulo minúsculo, que se amplifica con "
                   "un rayo de luz reflejado en un espejo. Conociendo la rigidez del hilo se obtiene la fuerza, y de ella "
                   "gamma.", FadeIn(grandes), FadeIn(txt[1]), ang.animate.set_value(0.12), run_time=3)
        self.decir("Con gamma conocida se pudo, por primera vez, pesar la Tierra: como ge es gamma eme sobre erre cuadrado, "
                   "la masa terrestre resulta unos seis por diez a la veinticuatro kilogramos.", FadeIn(txt[2]))
        b.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 46
    def s46(self):
        self.seccion(46, "Campo gravitatorio")
        C = LEFT * 3.2 + DOWN * 0.6
        masa = Circle(radius=0.5, color=ORO, fill_opacity=0.8).move_to(C)
        campo = VGroup()
        for r in (1.3, 2.1, 2.9):
            for k in range(12):
                a = k * PI / 6 + (0.25 if r == 2.1 else 0)
                p = C + r * np.array([np.cos(a), np.sin(a), 0])
                largo = 0.9 / r ** 2 * 1.6
                campo.add(flecha(p, p - largo * np.array([np.cos(a), np.sin(a), 0]), color=AZUL, grosor=3))
        eqs = VGroup(
            X(r"Intensidad del campo: \ $\vb g=\dfrac{\vb F}{m}=-\gamma\dfrac{M}{r^2}\,\vb e_r$", size=32),
            X(r"Potencial: \ $\varphi=\dfrac{U}{m}=-\gamma\dfrac{M}{r}$, \quad $\vb g=-\nabla\varphi$", size=32),
            X(r"Superposición: $\vb g=\sum\vb g_i$, \ $\varphi=\sum\varphi_i$", size=32),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 0.4)
        self.decir("Según la concepción de campo, una masa modifica el espacio que la rodea creando un campo gravitatorio, y "
                   "es el campo el que actúa sobre las demás masas.", FadeIn(masa), LaggedStart(*[GrowArrow(f) for f in campo], lag_ratio=0.02), run_time=2.5)
        self.decir("Lo caracterizamos por su intensidad, la fuerza por unidad de masa, que coincide con la aceleración de "
                   "caída libre, y por el potencial, la energía potencial por unidad de masa. La intensidad es menos el "
                   "gradiente del potencial.", Write(eqs[0]), Write(eqs[1]))
        self.decir("Los campos de varias masas se suman vectorialmente: es el principio de superposición.", FadeIn(eqs[2]))
        self.limpiar()

        tit = T("Campo de una esfera homogénea", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 1.2, 0.5], x_length=6.5, y_length=3.8,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(LEFT * 2.6 + DOWN * 0.7)
        g_in = ax.plot(lambda r: r, x_range=[0, 1], color=VERDE)
        g_out = ax.plot(lambda r: 1 / r ** 2, x_range=[1, 5], color=AZUL)
        R = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1), color=TENUE)
        lR = M("R", size=30).next_to(ax.c2p(1, 0), DOWN)
        lx = M("r", size=30).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("g", size=30).next_to(ax.y_axis.get_end(), LEFT)
        txt = VGroup(
            X(r"Capa esférica: fuera actúa como si su masa estuviera en el centro; \textbf{dentro, $\vb g=0$}.", size=28, ancho=5.6),
            X(r"Esfera maciza: fuera $g=\gamma M/r^2$; dentro $g=\gamma Mr/R^3$ (sólo atrae la masa interior).", size=28, ancho=5.6),
            X(r"Cerca de la superficie: $g(h)=g_0\dfrac{R^2}{(R+h)^2}\approx g_0\left(1-\dfrac{2h}{R}\right)$", size=28, ancho=5.6),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.8 + DOWN * 0.4)
        self.decir("Saveliev calcula el campo de una capa esférica homogénea sumando el de todos sus elementos. El resultado: "
                   "fuera de la capa, el campo es como si toda la masa estuviera en el centro; y dentro, el campo es "
                   "exactamente cero.", FadeIn(tit), FadeIn(txt[0]))
        self.decir("Para una esfera maciza, dividida en capas, fuera el campo decrece como uno sobre erre cuadrado; dentro, "
                   "sólo atraen las capas interiores, y el campo crece linealmente con la distancia al centro.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(R), FadeIn(lR), Create(g_in), Create(g_out), FadeIn(txt[1]), run_time=3)
        self.decir("Y a una altura hache pequeña frente al radio, ge disminuye aproximadamente en dos hache sobre erre.", FadeIn(txt[2]))
        self.limpiar()

    # ------------------------------------------------------------------ § 47
    def s47(self):
        self.seccion(47, "Principio de equivalencia")
        pasos = [
            (r"m_{\text{in}}\,\vb w=\vb F,\qquad \vb F=m_{\text{grav}}\,\vb g_{\text{campo}}", "La masa aparece en la física con "
             "dos papeles distintos: como medida de la inercia en la segunda ley, la masa inercial, y como fuente y "
             "receptora de la gravitación, la masa gravitatoria."),
            (r"\vb w=\frac{m_{\text{grav}}}{m_{\text{in}}}\,\vb g_{\text{campo}}", "En un campo gravitatorio, la aceleración de "
             "un cuerpo depende del cociente entre ambas."),
        ]
        self.pasos(pasos, posicion=UP * 1.8, size=46)
        txt = VGroup(
            X(r"Todos los cuerpos caen con la misma aceleración (Galileo) $\Rightarrow$ $m_{\text{grav}}\propto m_{\text{in}}$; "
              r"con unidades adecuadas, \textbf{son iguales}.", size=30, ancho=12),
            X(r"Eötvös (1890--1922): igualdad hasta $\sim10^{-8}$--$10^{-9}$; experimentos posteriores, mucho más; el satélite "
              r"MICROSCOPE (2022), $\sim10^{-15}$.", size=30, ancho=12),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).shift(DOWN * 1.3)
        self.decir("Pero todos los cuerpos caen con la misma aceleración, como ya sabía Galileo. Por tanto, ambas masas son "
                   "proporcionales, y eligiendo bien las unidades, iguales.", FadeIn(txt[0]))
        self.decir("Eötvös lo verificó con balanzas de torsión con una precisión de una parte en cien millones; experimentos "
                   "posteriores la mejoraron mucho, y el satélite Microscope, en dos mil veintidós, llegó a una parte en "
                   "mil billones. Esta última cifra es un complemento posterior al libro.", FadeIn(txt[1]))
        self.limpiar()

        tit = T("El ascensor de Einstein", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C1, C2 = LEFT * 3.4 + DOWN * 0.8, RIGHT * 3.4 + DOWN * 0.8
        cab1 = Rectangle(width=2.6, height=3.4, color=TEXTO).move_to(C1)
        cab2 = Rectangle(width=2.6, height=3.4, color=TEXTO).move_to(C2)
        tierra = Line(C1 + DOWN * 1.8 + LEFT * 2, C1 + DOWN * 1.8 + RIGHT * 2, color=VERDE, stroke_width=6)
        g1 = flecha(C1 + LEFT * 1.7 + UP * 0.6, C1 + LEFT * 1.7 + DOWN * 0.6, color=ROJO)
        lg1 = M(r"\vb g", size=30, color=ROJO).next_to(g1, LEFT, buff=0.1)
        w2 = flecha(C2 + RIGHT * 1.7 + DOWN * 0.6, C2 + RIGHT * 1.7 + UP * 0.6, color=VERDE)
        lw2 = M(r"\vb w_0=-\vb g", size=30, color=VERDE).next_to(w2, RIGHT, buff=0.1)
        t = ValueTracker(0)
        cohete = VGroup(*[Line(C2 + DOWN * 1.7 + LEFT * 0.6 + RIGHT * 0.6 * i, C2 + DOWN * 2.4 + LEFT * 0.6 + RIGHT * 0.6 * i, color=ORO) for i in range(3)])
        b1 = always_redraw(lambda: Dot(C1 + UP * (1.2 - 0.5 * 1.5 * min(t.get_value(), 1.65) ** 2), radius=0.13, color=AZUL))
        b2 = always_redraw(lambda: Dot(C2 + UP * (1.2 - 0.5 * 1.5 * min(t.get_value(), 1.65) ** 2), radius=0.13, color=AZUL))
        l1 = T("En reposo en la Tierra", size=22).next_to(cab1, UP, buff=0.15)
        l2 = T("En el espacio, acelerando con g", size=22).next_to(cab2, UP, buff=0.15)
        self.decir("Einstein elevó esta igualdad a principio. Imaginemos una cabina cerrada en reposo sobre la Tierra, y otra "
                   "idéntica en el espacio, lejos de toda masa, empujada por un cohete con aceleración igual a ge.",
                   FadeIn(tit), Create(cab1), Create(cab2), Create(tierra), GrowArrow(g1), FadeIn(lg1), GrowArrow(w2),
                   FadeIn(lw2), FadeIn(cohete), FadeIn(l1), FadeIn(l2), FadeIn(b1), FadeIn(b2), run_time=3)
        with self.voz("Si en ambas soltamos una pelota, cae exactamente igual. En la segunda, la fuerza de inercia, menos eme "
                      "doble ve cero, imita perfectamente a la gravedad.") as d:
            self.play(t.animate.set_value(1.65), run_time=min(2.5, d), rate_func=linear)
        b1.clear_updaters()
        b2.clear_updaters()
        prin = X(r"\textbf{Principio de equivalencia}: ningún experimento realizado dentro de una región pequeña permite "
                 r"distinguir un campo gravitatorio uniforme de un sistema acelerado equivalente. Una cabina en caída libre "
                 r"es, localmente, un sistema inercial.", size=28, ancho=12.8)
        fondo = BackgroundRectangle(prin, color=FONDO, fill_opacity=0.92, buff=0.2)
        VGroup(fondo, prin).to_edge(DOWN, buff=0.3)
        self.decir("Este es el principio de equivalencia: ningún experimento dentro de una región pequeña permite distinguir "
                   "un campo gravitatorio uniforme de un sistema acelerado. Y al revés: una cabina en caída libre es, "
                   "localmente, un sistema inercial; por eso los astronautas flotan.", FadeIn(fondo), FadeIn(prin))
        self.limpiar()
        self.complemento()
        self.lista([
            (r"La equivalencia es \textbf{local}: en regiones grandes el campo real no es uniforme y aparecen efectos de "
             r"marea que lo delatan.",
             "Un matiz importante: la equivalencia es local. En regiones grandes, el campo real no es uniforme, y las "
             "fuerzas de marea permiten distinguirlo."),
            (r"Es la base de la \textbf{relatividad general}: la gravitación como curvatura del espacio-tiempo.",
             "Este principio es la base de la teoría general de la relatividad de Einstein, que describe la gravitación "
             "como curvatura del espacio tiempo."),
            (r"Consecuencias verificadas: desviación de la luz por el Sol, corrimiento gravitatorio de la frecuencia, "
             r"corrección de los relojes de los satélites GPS.",
             "Y tiene consecuencias comprobadas: la luz se desvía al pasar cerca del Sol, la frecuencia de la luz cambia al "
             "subir en un campo gravitatorio, y los relojes de los satélites de navegación deben corregirse por estos "
             "efectos."),
        ], titulo="Más allá de la mecánica clásica", inicio="Más allá de la mecánica clásica.", size=30)
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 48
    def s48(self):
        self.seccion(48, "Velocidades cósmicas")
        pasos = [
            (r"\frac{mv_1^2}{R}=mg\ \Rightarrow\ v_1=\sqrt{gR}\approx7{,}9\ \text{km/s}", "La primera velocidad cósmica es la "
             "necesaria para describir una órbita circular rasante alrededor de la Tierra. La fuerza de gravedad hace de "
             "fuerza centrípeta: ve uno es la raíz de ge erre, unos siete coma nueve kilómetros por segundo. Una vuelta "
             "dura una hora y media aproximadamente."),
            (r"\frac{mv_2^2}{2}-\gamma\frac{Mm}{R}=0\ \Rightarrow\ v_2=\sqrt{2gR}\approx11{,}2\ \text{km/s}", "La segunda es la "
             "de escape: la mínima para alejarse indefinidamente. La energía total debe ser al menos cero, lo que da "
             "raíz de dos ge erre, unos once coma dos kilómetros por segundo."),
            (r"v_3\approx16{,}7\ \text{km/s}", "Y la tercera, unos dieciséis coma siete kilómetros por segundo, es la necesaria "
             "para escapar del sistema solar lanzando el cuerpo en el sentido del movimiento orbital de la Tierra, que ya "
             "aporta casi treinta kilómetros por segundo."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=42, transformar=False)
        self.limpiar()

        tit = T("El cañón de Newton", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 2.4 + UP * 0.9
        esc = 1.35
        tierra = Circle(radius=esc, color=AZUL, fill_opacity=0.35).move_to(C)
        r0 = 1.2
        monte = Polygon(C + UP * esc * 0.97 + LEFT * 0.45, C + UP * esc * r0, C + UP * esc * 0.97 + RIGHT * 0.45,
                        color=VERDE, fill_opacity=1, stroke_width=0)
        vc = 1 / np.sqrt(r0)
        casos = [(0.8, ROJO, r"$v<v_1$: cae"), (vc, VERDE, r"$v=v_1$: circunferencia"), (1.03, ORO, r"$v_1<v<v_2$: elipse"),
                 (np.sqrt(2 / r0), LILA, r"$v=v_2$: parábola"), (1.45, CIAN, r"$v>v_2$: hipérbola")]
        leyenda = VGroup()
        curvas = VGroup()
        for v, col, txt in casos:
            pts = orbita(v, r0=r0, rmax=7.0)
            pts3 = [C + esc * np.array([p[0], p[1], 0]) for p in pts[::5]]
            pts3 = [p for p in pts3 if abs(p[0]) < 7.3 and -4.1 < p[1] < 3.6] or pts3[:2]
            cur = VMobject(color=col, stroke_width=3).set_points_smoothly(pts3)
            curvas.add(cur)
            leyenda.add(X(txt, size=28, color=col))
        leyenda.arrange(DOWN, buff=0.22, aligned_edge=LEFT).to_corner(DL, buff=0.45)
        self.decir("Newton imaginó un cañón en lo alto de una montaña, disparando horizontalmente con velocidades cada vez "
                   "mayores.", FadeIn(tit), FadeIn(tierra), FadeIn(monte))
        frases = ["Con poca velocidad, el proyectil cae a tierra.",
                  "Con la primera velocidad cósmica, da vueltas en una circunferencia: está en caída libre permanente, "
                  "pero la Tierra se curva tan deprisa como él cae.",
                  "Con más velocidad, la órbita es una elipse cada vez más alargada.",
                  "Con la segunda velocidad cósmica, la trayectoria es una parábola y el cuerpo escapa.",
                  "Y con más velocidad todavía, una hipérbola."]
        for cur, ley, fr in zip(curvas, leyenda, frases):
            with self.voz(fr) as d:
                self.play(Create(cur), FadeIn(ley), run_time=min(max(d * 0.8, 1.5), 4), rate_func=linear)
        nota = X(r"Según la energía total: $E<0$ elipse; $E=0$ parábola; $E>0$ hipérbola.", size=28, ancho=3.8, color=TEXTO).move_to(RIGHT * 4.9 + UP * 1.9)
        self.decir("En resumen, el tipo de órbita depende del signo de la energía total: negativa, elipse; nula, parábola; "
                   "positiva, hipérbola.", FadeIn(nota))
        self.limpiar()

    def final(self):
        self.resumen("Resumen del capítulo VI", [
            r"Kepler: elipses, áreas iguales, $T^2\propto a^3$ $\Rightarrow$ $F=\gamma m_1m_2/r^2$, $\gamma=6{,}67\cdot10^{-11}$ N$\cdot$m$^2$/kg$^2$ (Cavendish).",
            r"Campo: $\vb g=-\gamma M\vb e_r/r^2$, $\varphi=-\gamma M/r$, $\vb g=-\nabla\varphi$; capa esférica: $g=0$ dentro.",
            r"Equivalencia: $m_{\text{in}}=m_{\text{grav}}$; campo uniforme $\equiv$ sistema acelerado (localmente).",
            r"Velocidades cósmicas: $v_1=\sqrt{gR}\approx7{,}9$ km/s, $v_2=\sqrt{2gR}\approx11{,}2$ km/s, $v_3\approx16{,}7$ km/s.",
        ], ["Resumamos el capítulo seis.",
            "De las leyes de Kepler y las de Newton sale la ley de la gravitación universal, cuya constante midió Cavendish.",
            "El campo gravitatorio se describe con su intensidad y su potencial; dentro de una capa esférica, el campo es nulo.",
            "La masa inercial y la gravitatoria son iguales, y eso hace equivalentes un campo uniforme y un sistema acelerado.",
            "Y las velocidades cósmicas fijan si un cuerpo orbita la Tierra, escapa de ella o escapa del sistema solar."])
        self.cierre("En el próximo capítulo estudiaremos uno de los movimientos más importantes de la física: las "
                    "oscilaciones.")
