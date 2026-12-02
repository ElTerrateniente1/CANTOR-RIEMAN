"""Capítulo VII. Movimiento vibratorio (§ 49 – § 61)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


def columpio(n_ciclos=7, l0=1.0, eps=0.035, g=1.0, phi0=0.1, dt=0.002):
    """Péndulo de longitud variable: se acorta al pasar por la vertical y se alarga en los extremos."""
    phi, w, l = phi0, 0.0, l0 * (1 + eps)
    t = 0.0
    datos = [(t, phi, l)]
    signo_prev = np.sign(phi)
    while t < n_ciclos * 2 * PI * np.sqrt(l0 / g):
        # integración (l constante entre eventos)
        a = -g / l * np.sin(phi)
        w_new = w + a * dt
        phi_new = phi + w_new * dt
        t += dt
        # evento: paso por la vertical -> acortar (se conserva l^2 * w)
        if np.sign(phi_new) != signo_prev and signo_prev != 0:
            l_new = l0 * (1 - eps)
            w_new = w_new * (l / l_new) ** 2
            l = l_new
        # evento: extremo (w cambia de signo) -> alargar
        if np.sign(w_new) != np.sign(w) and w != 0:
            l = l0 * (1 + eps)
        signo_prev = np.sign(phi_new) if phi_new != 0 else signo_prev
        phi, w = phi_new, w_new
        datos.append((t, phi, l))
    return np.array(datos)


class Cap07Vibraciones(Leccion):
    CAP = "VII"
    TITULO_CAP = "Movimiento vibratorio"

    def construct(self):
        self.portada(
            "VII", "Movimiento vibratorio",
            ["§ 49. Generalidades sobre las vibraciones", "§ 50. Vibraciones pequeñas", "§ 51. Números complejos",
             "§ 52. Ecuaciones diferenciales lineales", "§ 53. Vibraciones armónicas", "§ 54. El péndulo",
             "§ 55. Diagrama vectorial", "§ 56. Pulsaciones", "§ 57. Composición de vibraciones perpendiculares",
             "§ 58. Vibraciones amortiguadas", "§ 59. Autovibraciones", "§ 60. Vibraciones forzadas",
             "§ 61. Resonancia paramétrica"],
            ["Capítulo siete: el movimiento vibratorio.",
             "Las oscilaciones aparecen en toda la física: péndulos, resortes, circuitos eléctricos, moléculas, ondas. "
             "Son trece parágrafos: las vibraciones libres, las herramientas matemáticas para describirlas, su "
             "composición, el amortiguamiento, las autovibraciones, las vibraciones forzadas con la resonancia, y la "
             "resonancia paramétrica.",
             "Las ecuaciones que veremos aquí reaparecen idénticas en electricidad y en óptica."])
        self.s49()
        self.s50()
        self.s51()
        self.s52()
        self.s53()
        self.s54()
        self.s55()
        self.s56()
        self.s57()
        self.s58()
        self.s59()
        self.s60()
        self.s61()
        self.final()

    # ------------------------------------------------------------------ § 49
    def s49(self):
        self.seccion(49, "Generalidades sobre las vibraciones")
        tarjetas = VGroup(
            tarjeta("Libres", r"el sistema, apartado del equilibrio, oscila por sí solo", AZUL, 3.0, 2.0, 24),
            tarjeta("Forzadas", r"una fuerza exterior periódica actúa sobre el sistema", ROJO, 3.0, 2.0, 24),
            tarjeta("Autovibraciones", r"el propio sistema regula el aporte de energía", VERDE, 3.0, 2.0, 24),
            tarjeta("Paramétricas", r"se varía periódicamente un parámetro del sistema", LILA, 3.0, 2.0, 24),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.0)
        self.decir("Las vibraciones son movimientos que se repiten, exacta o aproximadamente, a intervalos regulares. Según "
                   "cómo se excitan, se clasifican en libres, forzadas, autovibraciones y paramétricas.",
                   LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tarjetas], lag_ratio=0.3), run_time=3)
        ax = Axes(x_range=[0, 10, 1], y_range=[-1.3, 1.3, 1], x_length=9, y_length=3.2,
                  axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 1.6 + LEFT * 1.0)
        f = lambda t: np.cos(1.4 * t + 0.6)
        g = ax.plot(f, x_range=[0, 10], color=ORO)
        lx = M("t", size=30).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("x", size=30).next_to(ax.y_axis.get_end(), LEFT)
        amp = DoubleArrow(ax.c2p(0.3, 0), ax.c2p(0.3, 1), buff=0, color=VERDE, stroke_width=3, tip_length=0.15)
        la = M("a", size=30, color=VERDE).next_to(amp, LEFT, buff=0.05)
        t1 = (2 * PI - 0.6) / 1.4
        per = DoubleArrow(ax.c2p(t1, 1.15), ax.c2p(t1 + 2 * PI / 1.4, 1.15), buff=0, color=AZUL, stroke_width=3, tip_length=0.15)
        lp = M("T", size=30, color=AZUL).next_to(per, UP, buff=0.05)
        eq = M(r"x=a\cos(\omega t+\alpha)", size=44, color=ORO).move_to(RIGHT * 5.0 + DOWN * 0.1)
        nombres = X(r"$a$: amplitud\\ $\omega t+\alpha$: fase\\ $\alpha$: fase inicial\\ $T=2\pi/\omega$: período\\ "
                    r"$\nu=1/T$: frecuencia", size=28).next_to(eq, DOWN, buff=0.3)
        self.decir("Las más simples son las vibraciones armónicas, en las que la magnitud que oscila varía según un coseno: "
                   "equis igual a a coseno de omega te más alfa.", Create(ax), FadeIn(lx), FadeIn(ly), Create(g), Write(eq), run_time=3)
        self.decir("A se llama amplitud; el argumento del coseno es la fase, y alfa la fase inicial. El período te es dos "
                   "pi sobre omega, y la frecuencia ni es su inversa. Omega es la frecuencia cíclica, o angular.",
                   GrowFromCenter(amp), FadeIn(la), GrowFromCenter(per), FadeIn(lp), FadeIn(nombres))
        self.limpiar()

    # ------------------------------------------------------------------ § 50
    def s50(self):
        self.seccion(50, "Vibraciones pequeñas")
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 4, 1], x_length=6.2, y_length=4,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(LEFT * 3.2 + DOWN * 0.6)
        U = lambda x: 0.5 + 0.9 * (1 - np.cos(1.1 * x)) * 1.6 + 0.05 * x ** 3
        g = ax.plot(U, x_range=[-2.6, 2.4], color=AZUL)
        par = ax.plot(lambda x: 0.5 + 0.5 * 1.6 * 0.9 * 1.21 * x * x, x_range=[-1.6, 1.6], color=ORO)
        par.set_stroke(width=3)
        lx = M("x", size=30).next_to(ax.x_axis.get_end(), DOWN)
        lu = M("U", size=30).next_to(ax.y_axis.get_end(), LEFT)
        pasos = VGroup(
            M(r"U(x)\approx U(0)+\tfrac12 k x^2,\quad k=U''(0)", size=36),
            M(r"F_x=-\frac{\dd U}{\dd x}=-kx", size=40),
            M(r"m\ddot x+kx=0", size=44),
            M(r"\ddot x+\omega_0^2x=0,\qquad \omega_0=\sqrt{k/m}", size=44, color=ORO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.decir("Consideremos un sistema con un grado de libertad, cerca de una posición de equilibrio estable, en el "
                   "mínimo de la energía potencial. Para desplazamientos pequeños, la curva se confunde con una parábola, "
                   "como vimos en el capítulo tres.", Create(ax), FadeIn(lx), FadeIn(lu), Create(g), run_time=2.5)
        self.decir("Entonces la fuerza es cuasielástica, proporcional al desplazamiento y opuesta a él, aunque no venga de un "
                   "resorte.", Create(par), Write(pasos[0]), Write(pasos[1]))
        self.decir("La segunda ley da eme equis dos puntos más ka equis igual a cero. Dividiendo por eme, obtenemos la "
                   "ecuación de las vibraciones armónicas, con omega cero igual a raíz de ka sobre eme, la frecuencia propia "
                   "del sistema. Así, toda vibración pequeña alrededor de un equilibrio estable es armónica.",
                   Write(pasos[2]), Write(pasos[3]))
        self.limpiar()

    # ------------------------------------------------------------------ § 51
    def s51(self):
        self.seccion(51, "Números complejos")
        O = LEFT * 3.6 + DOWN * 0.6
        R = 2.0
        plano = VGroup(flecha(O + LEFT * 2.6, O + RIGHT * 2.8, color=TENUE, grosor=2),
                       flecha(O + DOWN * 2.6, O + UP * 2.8, color=TENUE, grosor=2),
                       M(r"\mathrm{Re}", size=28, color=TENUE).next_to(O + RIGHT * 2.8, DOWN, buff=0.1),
                       M(r"\mathrm{Im}", size=28, color=TENUE).next_to(O + UP * 2.8, LEFT, buff=0.1))
        phi = 0.75
        z = O + R * np.array([np.cos(phi), np.sin(phi), 0])
        vz = flecha(O, z, color=ORO)
        proy = VGroup(DashedLine(z, [z[0], O[1], 0], color=TENUE), DashedLine(z, [O[0], z[1], 0], color=TENUE))
        lz = M("z", size=34, color=ORO).next_to(z, UR, buff=0.05)
        arco = Arc(radius=0.6, start_angle=0, angle=phi, arc_center=O, color=TEXTO)
        lphi = M(r"\varphi", size=30).move_to(O + 0.85 * np.array([np.cos(phi / 2), np.sin(phi / 2), 0]))
        eqs = VGroup(
            M(r"z=x+iy,\qquad i^2=-1", size=40),
            M(r"\rho=|z|=\sqrt{x^2+y^2},\quad \tan\varphi=\frac yx", size=38),
            M(r"\ee^{i\varphi}=\cos\varphi+i\sin\varphi", size=44, color=ORO),
            M(r"z=\rho\,\ee^{i\varphi}", size=42),
            M(r"z_1z_2=\rho_1\rho_2\,\ee^{i(\varphi_1+\varphi_2)}", size=38),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.3 + UP * 0.2)
        self.decir("Para manejar las vibraciones conviene usar números complejos. Un número complejo zeta es equis más i i "
                   "griega, con i cuadrado igual a menos uno, y se representa como un punto del plano.",
                   FadeIn(plano), GrowArrow(vz), FadeIn(lz), Create(proy), Write(eqs[0]))
        self.decir("Su módulo, ro, es la distancia al origen, y su argumento, fi, el ángulo con el eje real.",
                   Create(arco), FadeIn(lphi), Write(eqs[1]))
        self.decir("La fórmula de Euler une la exponencial con la trigonometría: e a la i fi es coseno de fi más i seno de "
                   "fi. Por eso todo complejo puede escribirse como ro por e a la i fi, y al multiplicar complejos, los "
                   "módulos se multiplican y los argumentos se suman.", Write(eqs[2]), Write(eqs[3]), Write(eqs[4]))
        self.limpiar()

        tit = T("Una vibración como proyección de un vector que gira", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        O = LEFT * 4.6 + DOWN * 0.6
        R = 1.7
        t = ValueTracker(0)
        w = 1.4
        circ = Circle(radius=R, color=TENUE).move_to(O)
        ax = Axes(x_range=[0, 7, 1], y_range=[-1.2, 1.2, 1], x_length=7.5, y_length=R * 2.4,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(RIGHT * 2.3 + DOWN * 0.6)
        x0 = ax.c2p(0, 0)

        def dib():
            tt = t.get_value()
            p = O + R * np.array([np.cos(w * tt + 0.4), np.sin(w * tt + 0.4), 0])
            proy_y = p[1]
            g = VGroup(flecha(O, p, color=ORO, grosor=4), DashedLine(p, [ax.c2p(tt, 0)[0], proy_y, 0], color=TENUE, stroke_width=1.5),
                       Dot([ax.c2p(tt, 0)[0], proy_y, 0], color=ROJO))
            if tt > 0.02:
                g.add(ax.plot(lambda s: np.sin(w * s + 0.4) * 1.0 * (R / (R * 1.2)) * 1.2, x_range=[0, tt], color=ROJO))
            return g
        d = always_redraw(dib)
        eq = M(r"x=\mathrm{Re}\left[a\,\ee^{i(\omega t+\alpha)}\right]=a\cos(\omega t+\alpha)", size=40, color=ORO).next_to(tit, DOWN, buff=0.35)
        self.decir("La idea clave: una vibración armónica es la proyección de un vector que gira uniformemente con velocidad "
                   "angular omega. En el lenguaje complejo, equis es la parte real de a por e a la i omega te más alfa.",
                   FadeIn(tit), Create(circ), Create(ax), FadeIn(d), Write(eq))
        with self.voz("Aquí proyectamos sobre el eje vertical para dibujar la gráfica: el resultado es el mismo tipo de función "
                      "sinusoidal. Operar con exponenciales es mucho más cómodo que con senos y cosenos: derivar equivale a "
                      "multiplicar por i omega.") as dd:
            self.play(t.animate.set_value(6.9), run_time=dd, rate_func=linear)
        d.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 52
    def s52(self):
        self.seccion(52, "Ecuaciones diferenciales lineales")
        pasos = [
            (r"\ddot x+2\beta\dot x+\omega_0^2x=f(t)", "Las ecuaciones del movimiento vibratorio son ecuaciones diferenciales "
             "lineales de segundo orden con coeficientes constantes: la incógnita y sus derivadas aparecen a la primera "
             "potencia."),
            (r"\ddot x+2\beta\dot x+\omega_0^2x=0", "Si el segundo miembro es nulo, la ecuación es homogénea. Su propiedad "
             "clave es el principio de superposición: si equis uno y equis dos son soluciones, cualquier combinación lineal "
             "también lo es."),
            (r"x=\ee^{\lambda t}\ \Rightarrow\ \lambda^2+2\beta\lambda+\omega_0^2=0", "Buscamos soluciones de la forma e a la "
             "lambda te. Al sustituir, la ecuación diferencial se convierte en una ecuación algebraica: la ecuación "
             "característica."),
            (r"\lambda_{1,2}=-\beta\pm\sqrt{\beta^2-\omega_0^2},\qquad x=C_1\ee^{\lambda_1t}+C_2\ee^{\lambda_2t}",
             "Sus dos raíces dan la solución general, con dos constantes que se fijan con las condiciones iniciales. Si las "
             "raíces son complejas, la solución oscila."),
        ]
        self.pasos(pasos, posicion=UP * 1.2, size=44)
        nota = X(r"Ecuación \textbf{no homogénea}: solución general $=$ solución general de la homogénea $+$ una solución "
                 r"particular de la no homogénea.", size=30, ancho=12).shift(DOWN * 1.6)
        self.decir("Y si la ecuación no es homogénea, su solución general es la de la homogénea más una solución particular "
                   "cualquiera de la completa. Lo usaremos en las vibraciones forzadas.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 53
    def s53(self):
        self.seccion(53, "Vibraciones armónicas")
        pasos = [
            (r"\ddot x+\omega_0^2x=0\ \Rightarrow\ \lambda=\pm i\omega_0", "Para la ecuación sin amortiguamiento, las raíces "
             "características son más y menos i omega cero."),
            (r"x=a\cos(\omega_0t+\alpha)", "Tomando la parte real de la solución general obtenemos equis igual a a coseno de "
             "omega cero te más alfa. La amplitud y la fase inicial dependen de cómo se inicia el movimiento."),
            (r"a=\sqrt{x_0^2+\frac{v_0^2}{\omega_0^2}},\qquad \tan\alpha=-\frac{v_0}{\omega_0x_0}", "Concretamente, de la "
             "posición y la velocidad iniciales. En cambio, la frecuencia depende sólo del sistema."),
        ]
        self.pasos(pasos, posicion=UP * 2.2, size=46, transformar=False)
        # masa-resorte con gráfica
        pared = Rectangle(width=0.25, height=1.6, color=TENUE, fill_opacity=0.6).move_to(LEFT * 6.3 + DOWN * 0.4)
        t = ValueTracker(0)
        w0 = 2.0
        A = 1.1
        xeq = -3.6

        def sist():
            x = A * np.cos(w0 * t.get_value())
            c = np.array([xeq + x, -0.4, 0])
            return VGroup(resorte(pared.get_right(), c + LEFT * 0.45, vueltas=8),
                          Square(side_length=0.9, color=AZUL, fill_opacity=0.4).move_to(c))
        s = always_redraw(sist)
        ax = Axes(x_range=[0, 6, 1], y_range=[-1.3, 1.3, 1], x_length=6.0, y_length=2.6,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(RIGHT * 3.4 + DOWN * 0.4)
        gx = always_redraw(lambda: ax.plot(lambda s_: np.cos(w0 * s_), x_range=[0, max(t.get_value(), 0.01)], color=ORO))
        lx = M("x", size=28, color=ORO).next_to(ax.y_axis.get_end(), LEFT)
        vv = M(r"\dot x=-a\omega_0\sin(\omega_0t+\alpha)=a\omega_0\cos\!\left(\omega_0t+\alpha+\tfrac\pi2\right)", size=34).to_edge(DOWN, buff=1.1)
        ww = M(r"\ddot x=-\omega_0^2x", size=34).next_to(vv, DOWN, buff=0.25)
        self.decir("Veámoslo en un bloque con resorte. Mientras oscila, la gráfica de la posición es un coseno.",
                   FadeIn(pared), FadeIn(s), Create(ax), FadeIn(lx), FadeIn(gx))
        with self.voz("La velocidad va adelantada un cuarto de período respecto del desplazamiento: es máxima al pasar por el "
                      "equilibrio y nula en los extremos. La aceleración está en oposición de fase con el desplazamiento.") as d:
            self.play(t.animate.set_value(6), FadeIn(vv), FadeIn(ww), run_time=d, rate_func=linear)
        s.clear_updaters()
        gx.clear_updaters()
        self.limpiar()

        tit = T("Energía de las vibraciones armónicas", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        eqs = VGroup(
            M(r"U=\frac{kx^2}{2}=\frac{ka^2}{2}\cos^2(\omega_0t+\alpha)", size=36),
            M(r"T=\frac{m\dot x^2}{2}=\frac{ka^2}{2}\sin^2(\omega_0t+\alpha)", size=36),
            M(r"E=T+U=\frac{ka^2}{2}=\text{const}", size=40, color=ORO),
        ).arrange(DOWN, buff=0.25).next_to(tit, DOWN, buff=0.3)
        ax = Axes(x_range=[0, 6.3, 1], y_range=[0, 1.1, 0.5], x_length=8, y_length=2.0,
                  axis_config={"color": TENUE, "include_ticks": False}).to_edge(DOWN, buff=0.5)
        gu = ax.plot(lambda s: np.cos(s) ** 2, x_range=[0, 6.3], color=AZUL)
        gt = ax.plot(lambda s: np.sin(s) ** 2, x_range=[0, 6.3], color=VERDE)
        ge = ax.plot(lambda s: 1.0, x_range=[0, 6.3], color=ORO)
        leyenda = X(r"{\color[HTML]{4FC3F7}$U$} \ {\color[HTML]{81C784}$T$} \ {\color[HTML]{F2C14E}$E$}", size=30).next_to(ax, RIGHT, buff=0.3)
        self.decir("La energía potencial es proporcional al cuadrado del coseno, y la cinética al cuadrado del seno, con el "
                   "mismo coeficiente, porque ka es eme omega cero cuadrado. Su suma es constante: ka a cuadrado medios.",
                   FadeIn(tit), Write(eqs), run_time=3)
        self.decir("Ambas oscilan con frecuencia doble, dos omega cero, y sus valores medios son iguales: cada una vale, en "
                   "promedio, la mitad de la energía total.", Create(ax), Create(gu), Create(gt), Create(ge), FadeIn(leyenda))
        self.limpiar()

    # ------------------------------------------------------------------ § 54
    def s54(self):
        self.seccion(54, "El péndulo")
        piv = LEFT * 3.6 + UP * 2.2
        L = 3.5
        t = ValueTracker(0)
        phi0 = 0.42
        w0 = 1.7

        def pend():
            ph = phi0 * np.cos(w0 * t.get_value())
            p = piv + L * np.array([np.sin(ph), -np.cos(ph), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.17, color=AZUL))
        pd = always_redraw(pend)
        techo = Line(piv + LEFT * 0.8, piv + RIGHT * 0.8, color=TENUE, stroke_width=6)
        vert = DashedLine(piv, piv + DOWN * L, color=TENUE, stroke_width=1.5)
        pasos = VGroup(
            M(r"ml^2\ddot\varphi=-mgl\sin\varphi", size=38),
            M(r"\sin\varphi\approx\varphi\ \Rightarrow\ \ddot\varphi+\frac gl\varphi=0", size=38),
            M(r"T=2\pi\sqrt{\frac lg}", size=50, color=ORO),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 1.5)
        self.decir("El péndulo matemático es una masa puntual colgada de un hilo inextensible y sin masa. La ecuación de "
                   "rotación alrededor del punto de suspensión es eme ele cuadrado fi dos puntos igual a menos eme ge ele "
                   "seno de fi.", FadeIn(techo), Create(vert), FadeIn(pd), Write(pasos[0]))
        with self.voz("Para ángulos pequeños, el seno es aproximadamente el ángulo, y la ecuación es la de un oscilador "
                      "armónico con omega cero cuadrado igual a ge sobre ele. El período, dos pi raíz de ele sobre ge, no "
                      "depende de la masa ni, para amplitudes pequeñas, de la amplitud: es el isocronismo.") as d:
            self.play(Write(pasos[1]), Write(pasos[2]), run_time=2)
            self.play(t.animate.set_value(d - 2.1), run_time=d - 2.1, rate_func=linear)
        pd.clear_updaters()
        fis = VGroup(
            X(r"\textbf{Péndulo físico}: sólido que oscila alrededor de un eje horizontal, a distancia $l$ del centro de masas.", size=28, ancho=6.2),
            M(r"T=2\pi\sqrt{\frac{I}{mgl}}=2\pi\sqrt{\frac{l_{\text{red}}}{g}},\quad l_{\text{red}}=\frac{I}{ml}", size=36, color=ORO),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.4 + DOWN * 2.1)
        self.decir("Para un péndulo físico, un sólido que oscila alrededor de un eje, el momento de inercia sustituye a eme "
                   "ele cuadrado. El período es el de un péndulo matemático con la longitud reducida, i sobre eme ele.",
                   FadeIn(fis))
        self.limpiar()
        self.complemento()
        txt = VGroup(
            M(r"T\approx2\pi\sqrt{\frac lg}\left(1+\frac{\varphi_0^2}{16}\right)", size=46, color=ORO),
            X(r"Para $\varphi_0=20^\circ$ la corrección es $\approx0{,}8$~\%; el isocronismo es sólo aproximado.", size=30),
        ).arrange(DOWN, buff=0.4)
        self.decir("Como complemento: si la amplitud no es pequeña, el período crece ligeramente. A primer orden, se "
                   "multiplica por uno más fi cero cuadrado sobre dieciséis: para veinte grados, la corrección es menor "
                   "del uno por ciento.", Write(txt[0]), FadeIn(txt[1]))
        self.fin_complemento()
        self.limpiar()

    # ------------------------------------------------------------------ § 55
    def s55(self):
        self.seccion(55, "Diagrama vectorial")
        O = LEFT * 3.4 + DOWN * 0.8
        t = ValueTracker(0)
        a1, al1 = 1.5, 0.2
        a2, al2 = 1.1, 1.5
        w = 0.6
        eje = flecha(O + LEFT * 3.0, O + RIGHT * 3.2, color=TENUE, grosor=2)
        lx = M("x", size=28, color=TENUE).next_to(eje.get_end(), DOWN)

        def dib():
            tt = t.get_value()
            p1 = O + a1 * np.array([np.cos(w * tt + al1), np.sin(w * tt + al1), 0])
            v2 = a2 * np.array([np.cos(w * tt + al2), np.sin(w * tt + al2), 0])
            p = p1 + v2
            return VGroup(flecha(O, p1, color=AZUL, grosor=4), flecha(p1, p, color=VERDE, grosor=4),
                          flecha(O, p, color=ORO, grosor=5), DashedLine(p, [p[0], O[1], 0], color=TENUE, stroke_width=1.5),
                          Dot([p[0], O[1], 0], color=ROJO))
        d = always_redraw(dib)
        eqs = VGroup(
            X(r"Vibración $a\cos(\omega t+\alpha)$ $\leftrightarrow$ vector de longitud $a$ que gira con $\omega$ desde el ángulo $\alpha$; "
              r"$x$ es su proyección.", size=28, ancho=6.0),
            X(r"Suma de dos vibraciones de igual dirección y frecuencia $\leftrightarrow$ suma de vectores:", size=28, ancho=6.0),
            M(r"a^2=a_1^2+a_2^2+2a_1a_2\cos(\alpha_2-\alpha_1)", size=36, color=ORO),
            M(r"\tan\alpha=\frac{a_1\sin\alpha_1+a_2\sin\alpha_2}{a_1\cos\alpha_1+a_2\cos\alpha_2}", size=34),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 0.2)
        self.decir("El diagrama vectorial traduce la idea a geometría: cada vibración armónica es un vector de longitud igual "
                   "a la amplitud, que gira con velocidad angular omega; la vibración es su proyección sobre un eje.",
                   Create(eje), FadeIn(lx), FadeIn(d), FadeIn(eqs[0]))
        with self.voz("Para sumar dos vibraciones de la misma dirección y frecuencia, sumamos los vectores. Como giran juntos, "
                      "el paralelogramo no se deforma: la suma es otra vibración armónica de la misma frecuencia, con "
                      "amplitud dada por el teorema del coseno.") as dd:
            self.play(FadeIn(eqs[1]), Write(eqs[2]), Write(eqs[3]), t.animate.set_value(dd), run_time=dd, rate_func=linear)
        d.clear_updaters()
        nota = X(r"En fase ($\alpha_2=\alpha_1$): $a=a_1+a_2$. \ En oposición ($\alpha_2-\alpha_1=\pi$): $a=|a_1-a_2|$.", size=30, color=CIAN).to_edge(DOWN, buff=0.4)
        self.decir("Si las vibraciones están en fase, las amplitudes se suman; si están en oposición, se restan.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 56
    def s56(self):
        self.seccion(56, "Pulsaciones")
        pasos = [
            (r"x=a\cos\omega t+a\cos(\omega+\Delta\omega)t", "Sumemos ahora dos vibraciones de la misma dirección y "
             "frecuencias ligeramente distintas, omega y omega más delta omega, con delta omega mucho menor que omega."),
            (r"x=\underbrace{2a\cos\frac{\Delta\omega}{2}t}_{\text{amplitud lenta}}\,\cos\omega t", "Usando la fórmula de la "
             "suma de cosenos: el resultado es una vibración rápida, de frecuencia omega, cuya amplitud varía lentamente."),
        ]
        self.pasos(pasos, posicion=UP * 2.0, size=44)
        ax = Axes(x_range=[0, 40, 5], y_range=[-2.2, 2.2, 1], x_length=12, y_length=3.4,
                  axis_config={"color": TENUE, "include_ticks": False}).shift(DOWN * 1.6)
        w, dw = 3.0, 0.32
        g = ax.plot(lambda t: np.cos(w * t) + np.cos((w + dw) * t), x_range=[0, 40, 0.01], color=ORO, stroke_width=2)
        env1 = ax.plot(lambda t: 2 * abs(np.cos(dw * t / 2)), x_range=[0, 40, 0.05], color=ROJO, stroke_width=2.5)
        env2 = ax.plot(lambda t: -2 * abs(np.cos(dw * t / 2)), x_range=[0, 40, 0.05], color=ROJO, stroke_width=2.5)
        self.decir("Estas variaciones periódicas de la amplitud son las pulsaciones o batidos. La amplitud pasa de dos a a "
                   "cero con una frecuencia igual a la diferencia de frecuencias, delta omega.",
                   Create(ax), Create(g), run_time=3)
        nota = X(r"Período de las pulsaciones: $T_{\text{p}}=2\pi/\Delta\omega$. Se usan para afinar instrumentos.", size=30).to_edge(DOWN, buff=0.25)
        self.decir("Así se afinan los instrumentos musicales: al acercar dos notas casi iguales se oyen batidos cada vez más "
                   "lentos, que desaparecen cuando las frecuencias coinciden.", Create(env1), Create(env2), FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 57
    def s57(self):
        self.seccion(57, "Composición de vibraciones perpendiculares entre sí")
        eqs = VGroup(
            M(r"x=a\cos\omega t,\qquad y=b\cos(\omega t+\alpha)", size=40),
            M(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{2xy}{ab}\cos\alpha=\sin^2\alpha", size=40, color=ORO),
        ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.decir("Un punto puede vibrar a la vez a lo largo de dos direcciones perpendiculares. Con la misma frecuencia, "
                   "eliminando el tiempo se obtiene la ecuación de una elipse.", Write(eqs[0]), Write(eqs[1]))
        casos = [(0, r"$\alpha=0$"), (PI / 4, r"$\alpha=\pi/4$"), (PI / 2, r"$\alpha=\pi/2$"), (3 * PI / 4, r"$\alpha=3\pi/4$"), (PI, r"$\alpha=\pi$")]
        figs = VGroup()
        for al, lab in casos:
            c = ParametricFunction(lambda s, al=al: np.array([0.9 * np.cos(s), 0.65 * np.cos(s + al), 0]),
                                   t_range=[0, 2 * PI, 0.02], color=AZUL)
            figs.add(VGroup(c, X(lab, size=28).next_to(c, DOWN, buff=0.2)))
        figs.arrange(RIGHT, buff=0.55).shift(DOWN * 0.3)
        self.decir("Según la diferencia de fase, la elipse degenera en una recta si las vibraciones están en fase o en "
                   "oposición, y tiene sus ejes sobre los ejes de coordenadas si el desfase es pi medios.",
                   LaggedStart(*[Create(f[0]) for f in figs], lag_ratio=0.3), LaggedStart(*[FadeIn(f[1]) for f in figs], lag_ratio=0.3), run_time=3)
        self.limpiar()
        tit = T("Figuras de Lissajous", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        relaciones = [(1, 2, PI / 2), (2, 3, PI / 4), (3, 4, PI / 3)]
        grupos = VGroup()
        for i, (p, q, d) in enumerate(relaciones):
            centro = np.array([-4.4 + 4.4 * i, -0.6, 0])
            marco = Square(side_length=3.2, color=TENUE, stroke_width=1).move_to(centro)
            grupos.add(VGroup(marco, X(r"$\omega_x:\omega_y=%d:%d$" % (p, q), size=28).next_to(marco, DOWN, buff=0.2)))
        t = ValueTracker(0)
        trazos = VGroup()
        for i, (p, q, d) in enumerate(relaciones):
            centro = np.array([-4.4 + 4.4 * i, -0.6, 0])
            f = (lambda tt, p=p, q=q, d=d, centro=centro: centro + 1.4 * np.array([np.sin(p * tt + d), np.sin(q * tt), 0]))
            trazos.add(always_redraw(lambda f=f: ParametricFunction(f, t_range=[0, max(t.get_value(), 0.01), 0.01], color=ORO, stroke_width=3)))
        with self.voz("Si las frecuencias son distintas pero su cociente es un número racional, el punto describe curvas "
                      "cerradas más complejas: las figuras de Lissajous. Su forma permite comparar frecuencias, por ejemplo "
                      "con un osciloscopio.") as d:
            self.play(FadeIn(tit), FadeIn(grupos), FadeIn(trazos), run_time=0.8)
            self.play(t.animate.set_value(2 * PI), run_time=max(d - 1, 5), rate_func=linear)
        for tr in trazos:
            tr.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 58
    def s58(self):
        self.seccion(58, "Vibraciones amortiguadas")
        pasos = [
            (r"m\ddot x=-kx-r\dot x", "En un sistema real hay rozamiento. Si la fuerza de resistencia es proporcional a la "
             "velocidad, menos erre equis punto, la ecuación del movimiento es"),
            (r"\ddot x+2\beta\dot x+\omega_0^2x=0,\qquad \beta=\frac{r}{2m}", "equis dos puntos más dos beta equis punto más "
             "omega cero cuadrado equis igual a cero, con beta, el coeficiente de amortiguamiento, igual a erre sobre dos eme."),
            (r"x=a_0\ee^{-\beta t}\cos(\omega t+\alpha),\qquad \omega=\sqrt{\omega_0^2-\beta^2}", "Si beta es menor que omega "
             "cero, la solución es una oscilación cuya amplitud decrece exponencialmente, con una frecuencia algo menor que la "
             "propia."),
        ]
        self.pasos(pasos, posicion=UP * 2.1, size=42)
        ax = Axes(x_range=[0, 12, 1], y_range=[-1.1, 1.1, 1], x_length=8, y_length=3.4,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(LEFT * 2.2 + DOWN * 1.4)
        b, w = 0.22, 2.6
        g = ax.plot(lambda t: np.exp(-b * t) * np.cos(w * t), x_range=[0, 12, 0.01], color=ORO)
        e1 = ax.plot(lambda t: np.exp(-b * t), x_range=[0, 12], color=ROJO)
        e2 = ax.plot(lambda t: -np.exp(-b * t), x_range=[0, 12], color=ROJO)
        defs = VGroup(
            X(r"Decremento logarítmico:\\ $\lambda=\ln\dfrac{a(t)}{a(t+T)}=\beta T$", size=28),
            X(r"Factor de calidad:\\ $Q=\dfrac{\pi}{\lambda}$", size=28),
            X(r"$\beta\ge\omega_0$: movimiento \textbf{aperiódico}", size=28),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 4.6 + DOWN * 1.4)
        self.decir("La amplitud es a cero por e a la menos beta te, la envolvente roja.", Create(ax), Create(g), Create(e1), Create(e2), run_time=3)
        self.decir("El amortiguamiento se caracteriza por el decremento logarítmico, el logaritmo del cociente de dos "
                   "amplitudes separadas un período, que vale beta te; y por el factor de calidad, cu igual a pi sobre "
                   "lambda. Cuanto mayor es cu, más oscilaciones hace el sistema antes de detenerse.", FadeIn(defs[0]), FadeIn(defs[1]))
        g2 = ax.plot(lambda t: (1 + 2.6 * t) * np.exp(-2.6 * t), x_range=[0, 12, 0.01], color=VERDE)
        self.decir("Y si el amortiguamiento es grande, con beta mayor o igual que omega cero, ya no hay oscilación: el sistema "
                   "vuelve al equilibrio sin pasar de largo. Es el movimiento aperiódico, en verde el caso crítico. Así se "
                   "diseñan los amortiguadores de los coches.", Create(g2), FadeIn(defs[2]))
        self.limpiar()

    # ------------------------------------------------------------------ § 59
    def s59(self):
        self.seccion(59, "Autovibraciones")
        caja1 = tarjeta("Fuente de energía", r"pesa, resorte, batería", ORO, 3.4, 1.6, 26).move_to(LEFT * 4.4 + UP * 0.6)
        caja2 = tarjeta("Válvula", r"regula la entrada de energía", ROJO, 3.4, 1.6, 26).move_to(UP * 0.6)
        caja3 = tarjeta("Sistema oscilante", r"péndulo, volante", AZUL, 3.4, 1.6, 26).move_to(RIGHT * 4.4 + UP * 0.6)
        f1 = flecha(caja1.get_right(), caja2.get_left(), color=TEXTO, grosor=3)
        f2 = flecha(caja2.get_right(), caja3.get_left(), color=TEXTO, grosor=3)
        f3 = CurvedArrow(caja3.get_bottom() + DOWN * 0.1, caja2.get_bottom() + DOWN * 0.1, angle=-PI / 3, color=VERDE)
        lf3 = T("realimentación", size=22, color=VERDE).next_to(f3, DOWN, buff=0.1)
        self.decir("En las vibraciones amortiguadas la energía se pierde. Pero hay sistemas que mantienen sus oscilaciones "
                   "tomando energía de una fuente constante: son las autovibraciones.", FadeIn(caja1), FadeIn(caja3))
        self.decir("La clave es una válvula controlada por el propio sistema oscilante, que deja entrar energía en el momento "
                   "oportuno de cada ciclo. En un reloj de péndulo, la fuente es una pesa o un resorte, y el escape entrega "
                   "un pequeño impulso al péndulo en cada oscilación.", FadeIn(caja2), GrowArrow(f1), GrowArrow(f2), Create(f3), FadeIn(lf3))
        nota = X(r"La amplitud y la frecuencia las determina el propio sistema, no las condiciones iniciales. "
                 r"Ejemplos: reloj, cuerda de violín frotada por el arco, generador de válvula electrónica.", size=30, ancho=12).to_edge(DOWN, buff=0.7)
        self.decir("A diferencia de las vibraciones libres, la amplitud de régimen no depende de las condiciones iniciales, "
                   "sino del propio sistema. Otros ejemplos: la cuerda de un violín frotada por el arco o los generadores "
                   "electrónicos.", FadeIn(nota))
        self.limpiar()

    # ------------------------------------------------------------------ § 60
    def s60(self):
        self.seccion(60, "Vibraciones forzadas")
        pasos = [
            (r"\ddot x+2\beta\dot x+\omega_0^2x=f_0\cos\omega t", "Ahora actúa una fuerza exterior periódica, efe cero por eme "
             "coseno de omega te. La ecuación es no homogénea."),
            (r"x=a\cos(\omega t-\varphi)", "Pasado el transitorio, que se amortigua, el sistema oscila con la frecuencia de la "
             "fuerza, no con la suya propia, y con cierto retraso de fase fi."),
            (r"a=\frac{f_0}{\sqrt{(\omega_0^2-\omega^2)^2+4\beta^2\omega^2}},\qquad \tan\varphi=\frac{2\beta\omega}{\omega_0^2-\omega^2}",
             "Sustituyendo en forma compleja se obtienen la amplitud y la fase. La amplitud depende fuertemente de la "
             "frecuencia de la fuerza."),
        ]
        self.pasos(pasos, posicion=UP * 2.1, size=40)
        ax = Axes(x_range=[0, 2.2, 0.5], y_range=[0, 6.6, 1], x_length=6.5, y_length=3.6,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(LEFT * 2.6 + DOWN * 1.5)
        lx = M(r"\omega/\omega_0", size=28).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("a", size=28).next_to(ax.y_axis.get_end(), LEFT)
        curvas = VGroup()
        for b, col in [(0.08, ROJO), (0.15, ORO), (0.3, VERDE), (0.6, AZUL)]:
            curvas.add(ax.plot(lambda w, b=b: 1 / np.sqrt((1 - w * w) ** 2 + 4 * b * b * w * w), x_range=[0, 2.2, 0.005], color=col).set_stroke(width=3))
        txt = VGroup(
            X(r"\textbf{Resonancia}: máximo de amplitud en $\omega_{\text{res}}=\sqrt{\omega_0^2-2\beta^2}$", size=28, ancho=5.6),
            X(r"Cuanto menor $\beta$, más alto y estrecho el pico. Para $\beta\ll\omega_0$: $a_{\text{res}}/a_{\text{est}}\approx Q$.", size=28, ancho=5.6),
            X(r"Fase: $\varphi=\pi/2$ en $\omega=\omega_0$; $\varphi\to\pi$ si $\omega\gg\omega_0$.", size=28, ancho=5.6),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.9 + DOWN * 1.5)
        self.decir("Estas son las curvas de resonancia para varios valores del amortiguamiento. Cuando la frecuencia de la "
                   "fuerza se acerca a la propia, la amplitud crece mucho: es la resonancia.",
                   Create(ax), FadeIn(lx), FadeIn(ly), LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.3), run_time=3)
        self.decir("El máximo está en raíz de omega cero cuadrado menos dos beta cuadrado, y es tanto más alto y estrecho "
                   "cuanto menor es el amortiguamiento. Para amortiguamiento débil, la amplitud de resonancia es cu veces "
                   "la estática.", FadeIn(txt[0]), FadeIn(txt[1]))
        self.decir("En cuanto a la fase, el desplazamiento se retrasa respecto de la fuerza: un cuarto de período en "
                   "resonancia y casi medio período a frecuencias muy altas.", FadeIn(txt[2]))
        self.limpiar()
        self.lista([
            (r"La resonancia es útil (instrumentos musicales, radio, resonancia magnética) y peligrosa (máquinas, puentes, "
             r"edificios): hay que alejar las frecuencias de excitación de las propias o aumentar el amortiguamiento.",
             "La resonancia se aprovecha en los instrumentos musicales, en la sintonía de la radio o en la resonancia "
             "magnética, pero también es peligrosa en máquinas y estructuras: hay que alejar las frecuencias de excitación "
             "de las propias, o aumentar el amortiguamiento."),
            (r"\emph{Matiz}: el colapso del puente de Tacoma (1940) suele citarse como resonancia, pero se debió sobre todo a "
             r"una inestabilidad aeroelástica (\emph{flameo}), más próxima a una autovibración.",
             "Un matiz honesto: el famoso colapso del puente de Tacoma, en mil novecientos cuarenta, suele citarse como "
             "ejemplo de resonancia, pero los estudios lo atribuyen sobre todo a una inestabilidad aeroelástica, el "
             "flameo, más parecida a una autovibración que a una resonancia forzada."),
        ], titulo="Resonancia: útil y peligrosa", inicio="La resonancia, útil y peligrosa.", size=30)
        self.limpiar()

    # ------------------------------------------------------------------ § 61
    def s61(self):
        self.seccion(61, "Resonancia paramétrica")
        datos = columpio(n_ciclos=8)
        tmax = datos[-1, 0]
        piv = LEFT * 3.4 + UP * 2.4
        esc = 3.6
        t = ValueTracker(0)

        def estado():
            i = min(int(np.searchsorted(datos[:, 0], t.get_value())), len(datos) - 1)
            return datos[i]

        def pend():
            _, ph, l = estado()
            p = piv + esc * l * np.array([np.sin(ph), -np.cos(ph), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.16, color=ORO))
        pd = always_redraw(pend)
        techo = Line(piv + LEFT * 0.8, piv + RIGHT * 0.8, color=TENUE, stroke_width=6)
        ax = Axes(x_range=[0, tmax, 5], y_range=[-0.6, 0.6, 0.3], x_length=6, y_length=3,
                  axis_config={"color": TENUE, "include_ticks": False}).move_to(RIGHT * 3.4 + DOWN * 1.2)
        traza = always_redraw(lambda: ax.plot_line_graph(datos[::40, 0][datos[::40, 0] <= max(t.get_value(), 0.1)],
                                                         datos[::40, 1][datos[::40, 0] <= max(t.get_value(), 0.1)],
                                                         line_color=ORO, add_vertex_dots=False, stroke_width=2)
                              if t.get_value() > 0.5 else VGroup())
        lphi = M(r"\varphi(t)", size=28, color=ORO).next_to(ax.y_axis.get_end(), LEFT)
        txt = X(r"Se acorta el hilo al pasar por la vertical y se alarga en los extremos: el parámetro $l$ varía con el "
                r"\textbf{doble} de la frecuencia propia.", size=28, ancho=6.0).move_to(RIGHT * 3.4 + UP * 1.6)
        self.decir("Por último, la resonancia paramétrica. Las oscilaciones también pueden excitarse variando periódicamente "
                   "un parámetro del sistema, por ejemplo la longitud de un péndulo.", FadeIn(techo), FadeIn(pd), Create(ax), FadeIn(lphi))
        self.add(traza)
        with self.voz("Si acortamos el hilo cada vez que el péndulo pasa por la vertical, y lo alargamos en los extremos, "
                      "hacemos trabajo positivo en cada medio ciclo, y la amplitud crece. El parámetro varía con el doble de "
                      "la frecuencia propia. Así se impulsa un niño en un columpio, agachándose y levantándose.") as d:
            self.play(FadeIn(txt), run_time=0.8)
            self.play(t.animate.set_value(tmax), run_time=max(d - 1, 6), rate_func=linear)
        pd.clear_updaters()
        traza.clear_updaters()

    def final(self):
        self.resumen("Resumen del capítulo VII", [
            r"Vibración armónica: $x=a\cos(\omega t+\alpha)$; toda vibración pequeña es armónica: $\ddot x+\omega_0^2x=0$.",
            r"Complejos: $\ee^{i\varphi}=\cos\varphi+i\sin\varphi$; ecuación característica $\lambda^2+2\beta\lambda+\omega_0^2=0$.",
            r"Energía: $E=ka^2/2$; péndulo $T=2\pi\sqrt{l/g}$; físico $T=2\pi\sqrt{I/mgl}$.",
            r"Suma (diagrama vectorial): $a^2=a_1^2+a_2^2+2a_1a_2\cos(\alpha_2-\alpha_1)$; pulsaciones con $\Delta\omega$; Lissajous.",
            r"Amortiguadas: $a_0\ee^{-\beta t}$, $\omega=\sqrt{\omega_0^2-\beta^2}$, $\lambda=\beta T$, $Q=\pi/\lambda$.",
            r"Forzadas: $a=f_0/\sqrt{(\omega_0^2-\omega^2)^2+4\beta^2\omega^2}$; resonancia en $\sqrt{\omega_0^2-2\beta^2}$.",
            r"Autovibraciones (fuente + válvula + realimentación) y resonancia paramétrica (parámetro a $2\omega_0$).",
        ], ["Resumamos el capítulo siete.",
            "Toda vibración pequeña alrededor de un equilibrio estable es armónica, y los números complejos simplifican su "
            "tratamiento.",
            "La energía de una vibración armónica es proporcional al cuadrado de la amplitud; el péndulo es el ejemplo "
            "clásico.",
            "Las vibraciones se suman como vectores giratorios; con frecuencias próximas aparecen pulsaciones, y en "
            "direcciones perpendiculares, elipses y figuras de Lissajous.",
            "El amortiguamiento reduce la amplitud exponencialmente; una fuerza periódica produce vibraciones forzadas y "
            "resonancia; y la energía también puede entrar mediante autovibraciones o variando un parámetro."])
        self.cierre("En el próximo capítulo veremos qué ocurre cuando las velocidades se acercan a la de la luz: la mecánica "
                    "relativista.")
