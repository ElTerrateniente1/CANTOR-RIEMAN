"""Capítulo VII. Movimiento vibratorio (§ 49 – § 61). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


def forzado(w, w0=2.4, beta=0.22, f0=1.0, tmax=40.0, dt=0.004):
    """Integra x'' + 2βx' + ω0²x = f0 cos(ωt) desde el reposo. Devuelve (t, x)."""
    x, v, t = 0.0, 0.0, 0.0
    ts, xs = [0.0], [0.0]
    while t < tmax:
        def a(x_, v_, t_):
            return f0 * np.cos(w * t_) - 2 * beta * v_ - w0 * w0 * x_
        k1v = a(x, v, t)
        k1x = v
        k2v = a(x + dt / 2 * k1x, v + dt / 2 * k1v, t + dt / 2)
        k2x = v + dt / 2 * k1v
        k3v = a(x + dt / 2 * k2x, v + dt / 2 * k2v, t + dt / 2)
        k3x = v + dt / 2 * k2v
        k4v = a(x + dt * k3x, v + dt * k3v, t + dt)
        k4x = v + dt * k3v
        x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += dt
        ts.append(t)
        xs.append(x)
    return np.array(ts), np.array(xs)


def columpio(n_ciclos=8, l0=1.0, eps=0.035, g=1.0, phi0=0.1, dt=0.002):
    """Péndulo de longitud variable: se acorta al pasar por la vertical."""
    phi, w, l = phi0, 0.0, l0 * (1 + eps)
    t = 0.0
    datos = [(t, phi, l)]
    signo_prev = np.sign(phi)
    while t < n_ciclos * 2 * PI * np.sqrt(l0 / g):
        a = -g / l * np.sin(phi)
        w_new = w + a * dt
        phi_new = phi + w_new * dt
        t += dt
        if np.sign(phi_new) != signo_prev and signo_prev != 0:
            l_new = l0 * (1 - eps)
            w_new = w_new * (l / l_new) ** 2
            l = l_new
        if np.sign(w_new) != np.sign(w) and w != 0:
            l = l0 * (1 + eps)
        signo_prev = np.sign(phi_new) if phi_new != 0 else signo_prev
        phi, w = phi_new, w_new
        datos.append((t, phi, l))
    return np.array(datos)


class Cap07Vibraciones(LeccionPro):
    CAP = "VII"
    TITULO_CAP = "Movimiento vibratorio"

    def construct(self):
        self.portada(
            "VII", "Movimiento vibratorio",
            ["§ 49. Generalidades", "§ 50. Vibraciones pequeñas", "§ 51. Números complejos",
             "§ 52. Ecuaciones diferenciales lineales", "§ 53. Vibraciones armónicas", "§ 54. El péndulo",
             "§ 55. Diagrama vectorial", "§ 56. Pulsaciones", "§ 57. Vibraciones perpendiculares",
             "§ 58. Vibraciones amortiguadas", "§ 59. Autovibraciones", "§ 60. Vibraciones forzadas",
             "§ 61. Resonancia paramétrica"],
            ["Capítulo siete: el movimiento vibratorio.",
             "Este capítulo tiene una peculiaridad: su contenido no es sólo mecánica. Las ecuaciones que vamos a "
             "escribir aquí reaparecen, letra por letra, en los circuitos eléctricos, en la óptica, en la acústica, "
             "en las vibraciones de las moléculas y en la mecánica cuántica.",
             "La razón de esa universalidad la veremos en el parágrafo cincuenta, y es casi un teorema: cualquier "
             "sistema cerca de un equilibrio estable oscila armónicamente. Aprender a resolver un oscilador es "
             "aprender a resolver medio centenar de problemas distintos."])
        self.mapa(
            [("Libres", [r"$\ddot x+\omega_0^2x=0$", "armónicas", "péndulo"], ORO),
             ("Herramientas", ["complejos", "diagrama vectorial"], CIAN),
             ("Composición", ["pulsaciones", "Lissajous"], VERDE),
             ("Amortiguadas", [r"$\ee^{-\beta t}$", r"$Q$"], AZUL),
             ("Con aporte", ["forzadas y resonancia", "autovibraciones", "paramétrica"], ROJO)],
            ["El capítulo sigue una progresión natural.",
             "Primero el oscilador ideal y sus herramientas matemáticas. Después qué pasa al sumar vibraciones, y qué "
             "pasa al añadir rozamiento.",
             "Y por último las tres maneras de meter energía en un oscilador: una fuerza periódica, una válvula "
             "gobernada por el propio sistema, o la variación periódica de un parámetro."])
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

    # ================================================================== § 49
    def s49(self):
        self.seccion(49, "Generalidades sobre las vibraciones")
        self.titulo("Cuatro maneras de hacer vibrar algo")
        tarjetas = VGroup(
            marco(VGroup(T("Libres", size=27, color=AZUL, bold=True),
                         X(r"Se aparta el sistema del equilibrio y se suelta. Oscila a su \emph{frecuencia propia}.",
                           size=25, ancho=2.9)).arrange(DOWN, buff=0.15), color=AZUL),
            marco(VGroup(T("Forzadas", size=27, color=ROJO, bold=True),
                         X(r"Una fuerza exterior periódica. Oscila a la frecuencia de \emph{la fuerza}.",
                           size=25, ancho=2.9)).arrange(DOWN, buff=0.15), color=ROJO),
            marco(VGroup(T("Autovibraciones", size=24, color=VERDE, bold=True),
                         X(r"El propio sistema regula el aporte de energía desde una fuente constante.",
                           size=25, ancho=2.9)).arrange(DOWN, buff=0.15), color=VERDE),
            marco(VGroup(T("Paramétricas", size=27, color=LILA, bold=True),
                         X(r"Se varía periódicamente un \emph{parámetro} del sistema.",
                           size=25, ancho=2.9)).arrange(DOWN, buff=0.15), color=LILA),
        ).arrange(RIGHT, buff=0.3).move_to([0, 1.6, 0])
        ajustar(tarjetas, ancho=13.4, alto=2.6, centro=np.array([0, 1.6, 0]))
        self.decir("Hay cuatro maneras de hacer vibrar un sistema, y conviene distinguirlas desde el principio porque "
                   "se comportan de modo muy distinto. Las libres: se aparta el sistema y se suelta. Las forzadas: "
                   "una fuerza periódica exterior. Las autovibraciones: el sistema regula por sí mismo la entrada de "
                   "energía. Y las paramétricas: se varía periódicamente un parámetro.",
                   LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tarjetas], lag_ratio=0.25), run_time=4.5)
        ax, g = grafica([0, 10, 1], [-1.4, 1.4, 1], "t", "x", 8.6, 2.6, centro=DOWN * 1.6 + LEFT * 1.3)
        f = lambda t: np.cos(1.4 * t + 0.6)
        gr = ax.plot(f, x_range=[0, 10], color=ORO, stroke_width=4)
        amp = DoubleArrow(ax.c2p(0.25, 0), ax.c2p(0.25, 1), buff=0, color=VERDE, stroke_width=3, tip_length=0.13)
        la = M("a", size=28, color=VERDE).next_to(amp, LEFT, buff=0.05)
        t1 = (2 * PI - 0.6) / 1.4
        per = DoubleArrow(ax.c2p(t1, 1.2), ax.c2p(t1 + 2 * PI / 1.4, 1.2), buff=0, color=AZUL, stroke_width=3, tip_length=0.13)
        lp = M("T", size=28, color=AZUL).next_to(per, UP, buff=0.03)
        eq = M(r"x=a\cos(\omega t+\alpha)", size=36, color=ORO).move_to([4.6, -0.6, 0])
        nombres = X(r"$a$: amplitud\\ $\omega t+\alpha$: fase\\ $\alpha$: fase inicial\\ $T=2\pi/\omega$: período\\ "
                    r"$\nu=1/T$: frecuencia\\ $\omega=2\pi\nu$: frec. cíclica", size=25).next_to(eq, DOWN, buff=0.3)
        self.decir("Las más simples, y las que lo gobiernan todo, son las armónicas: la magnitud varía como un coseno "
                   "del tiempo. Aquí están los nombres de cada ingrediente: amplitud, fase, fase inicial, período y "
                   "frecuencia.", Create(g), Create(gr), Write(eq), FadeIn(nombres),
                   GrowFromCenter(amp), FadeIn(la), GrowFromCenter(per), FadeIn(lp), run_time=3.5)
        self.decir("Y no confundas la frecuencia ni, en hercios, con la frecuencia cíclica omega, en radianes por "
                   "segundo: se diferencian en un factor dos pi, y es el error de unidades más frecuente del capítulo.")
        self.limpiar()

    # ================================================================== § 50
    def s50(self):
        self.seccion(50, "Vibraciones pequeñas")
        self.titulo("Por qué todo oscila igual cerca del equilibrio")
        ax, g = grafica([-3, 3, 1], [0, 4.2, 1], "x", "U", 6.2, 3.8, centro=LEFT * 3.2 + DOWN * 0.6)
        U = lambda x: 0.6 + 1.45 * (1 - np.cos(1.05 * x)) + 0.055 * x ** 3
        k = (U(0.01) - 2 * U(0) + U(-0.01)) / 1e-4
        gr = ax.plot(U, x_range=[-2.7, 2.5], color=AZUL, stroke_width=4)
        par = ax.plot(lambda x: U(0) + 0.5 * k * x * x, x_range=[-1.7, 1.7], color=ORO, stroke_width=3)
        pto = Dot(ax.c2p(0, U(0)), color=VERDE, radius=0.08)
        pasos = [(r"U(x)=U(0)+U'(0)\,x+\tfrac12U''(0)\,x^2+\dots",
                  "Desarrollemos la energía potencial en serie de Taylor alrededor de un mínimo. Da igual qué sistema "
                  "sea: un péndulo, una molécula, un puente."),
                 (r"U'(0)=0\quad\text{(es un mínimo)}",
                  "El término lineal se anula, porque en un mínimo la derivada es cero. Ésta es toda la magia."),
                 (r"F_x=-\frac{\dd U}{\dd x}\approx-U''(0)\,x\equiv-kx",
                  "Derivando, la fuerza resulta proporcional al desplazamiento y opuesta a él. Se llama cuasielástica, "
                  "porque se comporta como un resorte aunque no haya ningún resorte."),
                 (r"m\ddot x+kx=0\ \Longrightarrow\ \ddot x+\omega_0^2x=0,\quad \omega_0=\sqrt{\frac km}",
                  "Y la segunda ley da la ecuación del oscilador armónico, con una frecuencia propia que depende sólo "
                  "del sistema y no de cómo lo hayamos apartado del equilibrio.")]
        self.play(Create(g), Create(gr), FadeIn(pto), run_time=1.5)
        self.cadena(pasos, size=30, x=3.7, ancho=6.6, centro_y=0.1)
        self.play(Create(par), run_time=1)
        s = sutileza(r"Esto explica por qué el oscilador armónico aparece en \emph{toda} la física: no porque los "
                     r"sistemas sean resortes, sino porque \textbf{cualquier} curva suave se parece a una parábola "
                     r"cerca de su mínimo. El límite de validez es «mientras los términos cúbicos sean "
                     r"despreciables».", ancho=11.0)
        s.move_to([0, -2.78, 0])
        self.decir("Y aquí está la razón de la universalidad del capítulo: no es que los sistemas sean resortes, es "
                   "que cualquier curva suave se parece a una parábola cerca de su mínimo. El límite de validez está "
                   "claro: mientras los términos cúbicos sean despreciables, es decir, mientras las oscilaciones sean "
                   "pequeñas.", FadeIn(s))
        self.limpiar()

    # ================================================================== § 51
    def s51(self):
        self.seccion(51, "Números complejos")
        self.titulo("La herramienta: un vector que gira")
        O = LEFT * 3.8 + DOWN * 0.5
        R = 1.9
        plano = VGroup(flecha(O + LEFT * 2.5, O + RIGHT * 2.7, color=TENUE, grosor=2),
                       flecha(O + DOWN * 2.4, O + UP * 2.6, color=TENUE, grosor=2),
                       M(r"\mathrm{Re}", size=26, color=TENUE).next_to(O + RIGHT * 2.7, DOWN, buff=0.1),
                       M(r"\mathrm{Im}", size=26, color=TENUE).next_to(O + UP * 2.6, LEFT, buff=0.1))
        phi = 0.78
        z = O + R * np.array([np.cos(phi), np.sin(phi), 0])
        vz = flecha(O, z, color=ORO)
        proy = VGroup(DashedLine(z, [z[0], O[1], 0], color=TENUE, stroke_width=1.5),
                      DashedLine(z, [O[0], z[1], 0], color=TENUE, stroke_width=1.5))
        lz = M("z", size=32, color=ORO).next_to(z, UR, buff=0.05)
        arco = Arc(radius=0.55, start_angle=0, angle=phi, arc_center=O, color=TEXTO)
        lphi = M(r"\varphi", size=28).move_to(O + 0.82 * np.array([np.cos(phi / 2), np.sin(phi / 2), 0]))
        eqs = VGroup(
            M(r"z=x+iy,\qquad i^2=-1", size=34),
            M(r"\rho=|z|=\sqrt{x^2+y^2},\quad \tan\varphi=\frac yx", size=30),
            M(r"\ee^{i\varphi}=\cos\varphi+i\sin\varphi", size=38, color=ORO),
            M(r"z=\rho\,\ee^{i\varphi}", size=34),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.9, 1.0, 0])
        self.decir("Para trabajar con vibraciones, el mejor instrumento son los números complejos. Un complejo es un "
                   "punto del plano, con su módulo y su argumento.",
                   FadeIn(plano), GrowArrow(vz), FadeIn(lz), Create(proy), Create(arco), FadeIn(lphi),
                   FadeIn(eqs[:2]), run_time=3)
        self.decir("Y la fórmula de Euler los conecta con la trigonometría: e elevado a i fi es coseno de fi más i "
                   "seno de fi. Así, todo complejo se escribe como su módulo por una exponencial imaginaria.",
                   FadeIn(eqs[2:]), run_time=2.5)
        ventaja = marco(VGroup(
            T("Por qué compensa", size=27, color=CIAN, bold=True),
            M(r"\frac{\dd}{\dd t}\left(a\,\ee^{i\omega t}\right)=i\omega\,a\,\ee^{i\omega t}", size=34, color=CIAN),
            X(r"\textbf{Derivar} se convierte en \textbf{multiplicar por $i\omega$}. Las ecuaciones diferenciales se "
              r"vuelven algebraicas. Y el factor $i$ representa un adelanto de fase de $\pi/2$.", size=26, ancho=4.9),
        ).arrange(DOWN, buff=0.2), color=CIAN)
        ventaja.move_to([3.9, -2.0, 0])
        self.decir("¿Y por qué compensa el rodeo? Porque derivar una exponencial imaginaria equivale a multiplicar "
                   "por i omega. Las ecuaciones diferenciales se vuelven algebraicas, y el factor i representa "
                   "exactamente un adelanto de fase de noventa grados.", FadeIn(ventaja), run_time=3)
        self.limpiar()
        self.titulo("Una vibración es la proyección de un vector que gira")
        O = LEFT * 5.0 + DOWN * 0.5
        R = 1.6
        t = ValueTracker(0)
        w = 1.35
        circ = Circle(radius=R, color=TENUE).move_to(O)
        ax, g = grafica([0, 7.5, 1], [-1.3, 1.3, 1], "t", "x", 7.4, R * 2.2, centro=RIGHT * 2.2 + DOWN * 0.5)

        def dib():
            tt = t.get_value()
            ang = w * tt + 0.4
            p = O + R * np.array([np.cos(ang), np.sin(ang), 0])
            yv = np.sin(ang)
            g2 = VGroup(flecha(O, p, color=ORO, grosor=4),
                        DashedLine(p, ax.c2p(tt, yv), color=TENUE, stroke_width=1.5),
                        Dot(ax.c2p(tt, yv), color=ROJO, radius=0.07))
            if tt > 0.03:
                g2.add(ax.plot(lambda s: np.sin(w * s + 0.4), x_range=[0, tt, 0.01], color=ROJO, stroke_width=3))
            return g2
        d = always_redraw(dib)
        eq = M(r"x=\mathrm{Re}\left[a\,\ee^{i(\omega t+\alpha)}\right]=a\cos(\omega t+\alpha)", size=34, color=ORO)
        eq.move_to([0, 2.5, 0])
        self.decir("Y la imagen que hay que llevarse: una vibración armónica es la proyección de un vector que gira "
                   "uniformemente. El módulo del vector es la amplitud, su velocidad angular es omega y su ángulo "
                   "inicial es la fase inicial.", Create(circ), Create(g), FadeIn(d), Write(eq), run_time=2.5)
        with self.voz("Mira cómo el giro uniforme genera la sinusoide. A partir de aquí, sumar vibraciones será sumar "
                      "vectores, y desfasar será girar.") as dd:
            self.play(t.animate.set_value(7.3), run_time=max(dd, 5.5), rate_func=linear)
        d.clear_updaters()
        self.limpiar()

    # ================================================================== § 52
    def s52(self):
        self.seccion(52, "Ecuaciones diferenciales lineales")
        self.titulo("La estructura que lo organiza todo")
        pts = [(r"$\ddot x+2\beta\dot x+\omega_0^2x=f(t)$: \ \textbf{lineal} (la incógnita y sus derivadas aparecen a "
                r"la primera potencia) y de \textbf{coeficientes constantes}.",
                "Todas las ecuaciones de este capítulo tienen la misma forma: lineal, con coeficientes constantes. La "
                "incógnita y sus derivadas aparecen a la primera potencia, nunca al cuadrado ni dentro de un seno."),
               (r"\textbf{Principio de superposición}: si $x_1$ y $x_2$ resuelven la ecuación homogénea, también la "
                r"resuelve $C_1x_1+C_2x_2$. Ésta es la propiedad que hace tratable todo el capítulo.",
                "De la linealidad sale el principio de superposición: cualquier combinación de soluciones vuelve a "
                "ser solución. Esto es lo que permite descomponer vibraciones complicadas en armónicas simples, y es "
                "la base del análisis de Fourier."),
               (r"Probamos $x=\ee^{\lambda t}$: la ecuación diferencial se convierte en la \textbf{ecuación "
                r"característica} $\lambda^2+2\beta\lambda+\omega_0^2=0$.",
                "El método de resolución es siempre el mismo: probamos una exponencial. Al sustituir, la ecuación "
                "diferencial se convierte en una ecuación algebraica de segundo grado, la característica."),
               (r"Sus raíces $\lambda_{1,2}=-\beta\pm\sqrt{\beta^2-\omega_0^2}$ dan la solución general "
                r"$x=C_1\ee^{\lambda_1t}+C_2\ee^{\lambda_2t}$, con dos constantes fijadas por las condiciones "
                r"iniciales.",
                "Sus dos raíces dan la solución general, con dos constantes que se determinan con la posición y la "
                "velocidad iniciales. Si las raíces son complejas, la solución oscila; si son reales, no."),
               (r"\textbf{No homogénea}: solución general $=$ solución general de la homogénea $+$ \emph{una} solución "
                r"particular. La primera se amortigua (transitorio); la segunda permanece (régimen estacionario).",
                "Y si hay un segundo miembro, la solución general es la de la homogénea más una solución particular "
                "cualquiera. Esa estructura tiene un significado físico muy claro que veremos en las vibraciones "
                "forzadas: la primera parte es el transitorio y se apaga; la segunda es el régimen permanente.")]
        self.puntos(pts, size=27, ancho=11.5, buff=0.32)
        self.limpiar()

    # ================================================================== § 53
    def s53(self):
        self.seccion(53, "Vibraciones armónicas")
        pasos = [(r"\ddot x+\omega_0^2x=0\ \Rightarrow\ \lambda^2=-\omega_0^2\ \Rightarrow\ \lambda=\pm i\omega_0",
                  "Sin amortiguamiento, la ecuación característica da raíces imaginarias puras."),
                 (r"x=C_1\ee^{i\omega_0t}+C_2\ee^{-i\omega_0t}=a\cos(\omega_0t+\alpha)",
                  "Combinando las dos exponenciales y quedándonos con la parte real, obtenemos la vibración armónica."),
                 (r"a=\sqrt{x_0^2+\frac{v_0^2}{\omega_0^2}},\qquad \tan\alpha=-\frac{v_0}{\omega_0x_0}",
                  "La amplitud y la fase inicial se calculan con la posición y la velocidad iniciales."),
                 (r"\omega_0=\sqrt{k/m}\ \text{ no depende de las condiciones iniciales}",
                  "Pero la frecuencia no: depende sólo del sistema. Ésa es la propiedad característica del oscilador "
                  "armónico, y es la que permite usarlo como reloj.")]
        self.cadena(pasos, size=34, centro_y=0.2)
        self.limpiar()
        self.titulo("Posición, velocidad y aceleración")
        pared = Rectangle(width=0.25, height=1.5, color=TENUE, fill_opacity=0.6).move_to(LEFT * 6.4 + UP * 1.7)
        t = ValueTracker(0)
        w0 = 2.0
        A = 1.0
        xeq = -4.0

        def sist():
            x = A * np.cos(w0 * t.get_value())
            c = np.array([xeq + x, 1.7, 0])
            return VGroup(resorte(pared.get_right(), c + LEFT * 0.45, vueltas=8),
                          Square(side_length=0.85, color=AZUL, fill_opacity=0.4).move_to(c))
        s = always_redraw(sist)
        axs = VGroup()
        curvas = VGroup()
        etiquetas = VGroup()
        datos = [("x", lambda s_: np.cos(w0 * s_), ORO, 0.1),
                 (r"\dot x", lambda s_: -np.sin(w0 * s_), VERDE, -1.35),
                 (r"\ddot x", lambda s_: -np.cos(w0 * s_), ROJO, -2.8)]
        for nom, f, col, y in datos:
            ax, g = grafica([0, 6.5, 1], [-1.3, 1.3, 1], None, None, 8.4, 1.15, centro=np.array([-0.6, y, 0]))
            axs.add(g)
            curvas.add(always_redraw(lambda ax=ax, f=f, col=col:
                                     ax.plot(f, x_range=[0, max(t.get_value(), 0.01), 0.01], color=col, stroke_width=3)))
            etiquetas.add(M(nom, size=30, color=col).next_to(g, LEFT, buff=0.15))
        rel = VGroup(M(r"\dot x=-a\omega_0\sin(\omega_0t+\alpha)=a\omega_0\cos\!\left(\omega_0t+\alpha+\tfrac\pi2\right)", size=26),
                     M(r"\ddot x=-\omega_0^2x\quad\text{(oposición de fase)}", size=26))
        rel.arrange(DOWN, buff=0.15).move_to([4.6, 1.9, 0])
        self.decir("Veamos las tres magnitudes a la vez. Arriba el bloque, y debajo la posición, la velocidad y la "
                   "aceleración.", FadeIn(pared), FadeIn(s), FadeIn(axs), FadeIn(etiquetas), FadeIn(curvas))
        with self.voz("Fíjate en los desfases. La velocidad va adelantada un cuarto de período respecto del "
                      "desplazamiento: es máxima justo cuando el bloque pasa por el equilibrio, y nula en los "
                      "extremos. Y la aceleración está en oposición de fase con el desplazamiento: siempre apunta "
                      "hacia el centro.") as d:
            self.play(FadeIn(rel), run_time=1)
            self.play(t.animate.set_value(6.4), run_time=max(d - 1.2, 5), rate_func=linear)
        s.clear_updaters()
        for c in curvas:
            c.clear_updaters()
        self.limpiar()
        self.titulo("La energía de una vibración armónica")
        eqs = VGroup(M(r"U=\frac{kx^2}{2}=\frac{ka^2}{2}\cos^2(\omega_0t+\alpha)", size=32),
                     M(r"T=\frac{m\dot x^2}{2}=\frac{m\omega_0^2a^2}{2}\sin^2(\omega_0t+\alpha)=\frac{ka^2}{2}\sin^2(\dots)", size=30),
                     M(r"E=T+U=\frac{ka^2}{2}=\text{const}", size=40, color=ORO))
        eqs.arrange(DOWN, buff=0.28)
        ajustar(eqs, ancho=ANCHO, alto=2.2, centro=np.array([0, 1.35, 0]))
        self.decir("La energía potencial va con el cuadrado del coseno y la cinética con el cuadrado del seno. Y "
                   "como ka es eme omega cero cuadrado, las dos llevan exactamente el mismo coeficiente, así que su "
                   "suma es constante: ka a cuadrado medios.", FadeIn(eqs), run_time=3)
        ax, g = grafica([0, 6.3, 1], [0, 1.15, 0.5], "t", None, 8.2, 2.2, centro=DOWN * 1.6 + LEFT * 0.8)
        gu = ax.plot(lambda s_: np.cos(s_) ** 2, x_range=[0, 6.3], color=AZUL, stroke_width=3)
        gt = ax.plot(lambda s_: np.sin(s_) ** 2, x_range=[0, 6.3], color=VERDE, stroke_width=3)
        ge = ax.plot(lambda s_: 1.0, x_range=[0, 6.3], color=ORO, stroke_width=4)
        ley = VGroup(X(r"{\color[HTML]{4FC3F7}$U$} \ {\color[HTML]{81C784}$T$} \ {\color[HTML]{F2C14E}$E$}", size=28),
                     X(r"Ambas oscilan con frecuencia \textbf{doble}, $2\omega_0$.", size=25, ancho=3.4),
                     X(r"Valores medios iguales: $\langle T\rangle=\langle U\rangle=\dfrac{E}{2}$", size=25, ancho=3.4))
        ley.arrange(DOWN, buff=0.22).move_to([4.9, -1.6, 0])
        self.decir("Y dos detalles que se preguntan mucho: las dos energías oscilan con frecuencia doble, porque el "
                   "cuadrado de un coseno tiene el doble de frecuencia; y sus valores medios son iguales, cada uno la "
                   "mitad de la energía total. Esto último es el teorema del virial que vimos en el capítulo tres.",
                   Create(g), Create(gu), Create(gt), Create(ge), FadeIn(ley), run_time=3.5)
        self.limpiar()

    # ================================================================== § 54
    def s54(self):
        self.seccion(54, "El péndulo")
        self.titulo("Péndulo matemático y péndulo físico")
        piv = LEFT * 4.6 + UP * 2.4
        L = 3.3
        t = ValueTracker(0)
        phi0 = 0.4
        w0 = 1.7

        def pend():
            ph = phi0 * np.cos(w0 * t.get_value())
            p = piv + L * np.array([np.sin(ph), -np.cos(ph), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.16, color=AZUL))
        pd = always_redraw(pend)
        techo = Line(piv + LEFT * 0.7, piv + RIGHT * 0.7, color=TENUE, stroke_width=6)
        vert = DashedLine(piv, piv + DOWN * L, color=TENUE, stroke_width=1.5)
        pasos = [(r"I\ddot\varphi=-mgl\sin\varphi",
                  "La ecuación de la rotación alrededor del punto de suspensión: el momento del peso es menos eme ge "
                  "ele seno de fi, donde ele es la distancia del eje al centro de masas."),
                 (r"\sin\varphi\approx\varphi\ \ (\varphi\ll1)",
                  "Para ángulos pequeños, el seno es aproximadamente el ángulo. Aquí es donde entra la aproximación, y "
                  "conviene saber dónde está."),
                 (r"\ddot\varphi+\frac{mgl}{I}\,\varphi=0\ \Rightarrow\ \omega_0=\sqrt{\frac{mgl}{I}}",
                  "Queda la ecuación del oscilador armónico."),
                 (r"\text{Matemático }(I=ml^2):\quad T=2\pi\sqrt{\frac lg}",
                  "Para un péndulo matemático, una masa puntual en un hilo sin masa, el momento de inercia es eme ele "
                  "cuadrado y queda la fórmula clásica: no depende de la masa."),
                 (r"\text{Físico:}\quad T=2\pi\sqrt{\frac{I}{mgl}}=2\pi\sqrt{\frac{l_{\text{red}}}{g}},\quad "
                  r"l_{\text{red}}=\frac{I}{ml}",
                  "Y para un sólido cualquiera, el período es el de un péndulo matemático con una longitud llamada "
                  "reducida, igual a i partido por eme ele.")]
        self.play(FadeIn(techo), Create(vert), FadeIn(pd), run_time=1)
        self.cadena(pasos, size=30, x=2.5, ancho=8.4, centro_y=-0.1)
        with self.voz("Observa que, para amplitudes pequeñas, el período no depende ni de la masa ni de la amplitud. "
                      "Es el isocronismo que descubrió Galileo mirando una lámpara de la catedral de Pisa, y es lo que "
                      "hizo posible el reloj de péndulo.") as d:
            self.play(t.animate.set_value(max(d, 4)), run_time=max(d, 4), rate_func=linear)
        pd.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("El isocronismo es sólo aproximado")
        eqs = VGroup(
            X(r"Sin aproximar el seno, el período exacto es una \emph{integral elíptica completa}:", size=28, ancho=11.0),
            M(r"T=4\sqrt{\frac lg}\;K\!\left(\sin\frac{\varphi_0}{2}\right)", size=40),
            X(r"Desarrollando en serie:", size=28, ancho=11.0),
            M(r"T=2\pi\sqrt{\frac lg}\left(1+\frac{\varphi_0^2}{16}+\frac{11\,\varphi_0^4}{3072}+\dots\right)", size=36, color=ORO),
        ).arrange(DOWN, buff=0.28)
        ajustar(eqs, ancho=ANCHO, alto=2.85, centro=np.array([0, 1.0, 0]))
        self.decir("Si no aproximamos el seno, el período exacto se expresa con una integral elíptica completa, que no "
                   "tiene forma elemental. Desarrollada en serie, el primer término es el conocido y el siguiente es "
                   "la primera corrección.", FadeIn(eqs), run_time=3.5)
        t = tabla([[r"$5^\circ$", r"$+0{,}05~\%$"], [r"$20^\circ$", r"$+0{,}76~\%$"],
                   [r"$45^\circ$", r"$+4{,}0~\%$"], [r"$90^\circ$", r"$+18~\%$"]],
                  cabeceras=[r"Amplitud $\varphi_0$", r"Error de $2\pi\sqrt{l/g}$"],
                  colores=[TEXTO, ORO], size=28)
        ajustar(t, ancho=6.5, alto=2.5, centro=np.array([0, -1.9, 0]))
        self.decir("Con números: a cinco grados el error es de medio diezmilésimo; a veinte grados, menos del uno por "
                   "ciento; pero a noventa grados ya es del dieciocho por ciento. Por eso los relojes de péndulo "
                   "trabajan con amplitudes de pocos grados.", FadeIn(t), run_time=3)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 55
    def s55(self):
        self.seccion(55, "Diagrama vectorial")
        self.titulo("Sumar vibraciones es sumar vectores")
        O = LEFT * 3.6 + DOWN * 0.9
        t = ValueTracker(0)
        a1, al1 = 1.5, 0.15
        a2, al2 = 1.1, 1.45
        w = 0.55
        eje = flecha(O + LEFT * 2.8, O + RIGHT * 3.2, color=TENUE, grosor=2)
        lx = M("x", size=26, color=TENUE).next_to(eje.get_end(), DOWN, buff=0.1)

        def dib():
            tt = t.get_value()
            p1 = O + a1 * np.array([np.cos(w * tt + al1), np.sin(w * tt + al1), 0])
            v2 = a2 * np.array([np.cos(w * tt + al2), np.sin(w * tt + al2), 0])
            p = p1 + v2
            return VGroup(flecha(O, p1, color=AZUL, grosor=4), flecha(p1, p, color=VERDE, grosor=4),
                          flecha(O, p, color=ORO, grosor=5),
                          DashedLine(p, [p[0], O[1], 0], color=TENUE, stroke_width=1.5),
                          Dot([p[0], O[1], 0], color=ROJO, radius=0.08))
        d = always_redraw(dib)
        eqs = VGroup(
            X(r"Cada vibración $a\cos(\omega t+\alpha)$ $\leftrightarrow$ un vector de longitud $a$ que gira con "
              r"$\omega$ desde el ángulo $\alpha$; la vibración es su \emph{proyección}.", size=27, ancho=5.0),
            X(r"Si las dos tienen la \textbf{misma} frecuencia, el paralelogramo gira \emph{rígidamente}: la suma es "
              r"otra armónica de la misma frecuencia.", size=27, ancho=5.0, color=ORO),
            M(r"a^2=a_1^2+a_2^2+2a_1a_2\cos(\alpha_2-\alpha_1)", size=30),
            M(r"\tan\alpha=\frac{a_1\sin\alpha_1+a_2\sin\alpha_2}{a_1\cos\alpha_1+a_2\cos\alpha_2}", size=28),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.9, 0.3, 0])
        self.decir("El diagrama vectorial convierte la trigonometría en geometría. Cada vibración es un vector que "
                   "gira, y la vibración misma es su proyección sobre un eje.",
                   Create(eje), FadeIn(lx), FadeIn(d), FadeIn(eqs[0]))
        with self.voz("Si las dos tienen la misma frecuencia, giran juntas y el paralelogramo no se deforma: la suma "
                      "es otra vibración armónica de la misma frecuencia, con amplitud dada por el teorema del coseno. "
                      "Fíjate en que la amplitud resultante depende de la diferencia de fases, no de las fases por "
                      "separado.") as dd:
            self.play(FadeIn(eqs[1:]), t.animate.set_value(dd), run_time=max(dd, 5), rate_func=linear)
        d.clear_updaters()
        casos = VGroup(
            marco(VGroup(X(r"En fase: $\alpha_2=\alpha_1$", size=26, color=VERDE),
                         M(r"a=a_1+a_2", size=30, color=VERDE)).arrange(DOWN, buff=0.15), color=VERDE),
            marco(VGroup(X(r"En oposición: $\alpha_2-\alpha_1=\pi$", size=26, color=ROJO),
                         M(r"a=|a_1-a_2|", size=30, color=ROJO)).arrange(DOWN, buff=0.15), color=ROJO),
        ).arrange(RIGHT, buff=0.6).move_to([-3.6, -2.9, 0])
        ajustar(casos, ancho=6.6, alto=1.5, centro=np.array([-3.4, -2.8, 0]))
        self.decir("Los dos casos extremos: en fase las amplitudes se suman; en oposición se restan, y si son iguales "
                   "la vibración desaparece. Es exactamente la interferencia constructiva y destructiva de la óptica.",
                   FadeIn(casos))
        self.limpiar()

    # ================================================================== § 56
    def s56(self):
        self.seccion(56, "Pulsaciones")
        pasos = [(r"x=a\cos\omega t+a\cos(\omega+\Delta\omega)t,\qquad \Delta\omega\ll\omega",
                  "Sumemos ahora dos vibraciones de la misma dirección y amplitud, pero con frecuencias ligeramente "
                  "distintas."),
                 (r"\cos A+\cos B=2\cos\frac{A-B}{2}\cos\frac{A+B}{2}",
                  "Aplicamos la fórmula de la suma de cosenos."),
                 (r"x=\underbrace{2a\cos\frac{\Delta\omega}{2}t}_{\text{amplitud lenta}}\cdot\cos\omega t",
                  "El resultado es una vibración rápida, de frecuencia prácticamente omega, modulada por una amplitud "
                  "que varía lentamente."),
                 (r"T_{\text{puls}}=\frac{2\pi}{\Delta\omega}\quad\text{(el valor absoluto tiene \emph{doble} frecuencia)}",
                  "El período de las pulsaciones es dos pi dividido por la diferencia de frecuencias. Ojo a un detalle: "
                  "como la amplitud es el valor absoluto del coseno, la intensidad sonora pulsa con el doble de esa "
                  "frecuencia.")]
        self.cadena(pasos, size=34, centro_y=1.52, alto=3.0)
        ax, g = grafica([0, 40, 5], [-2.3, 2.3, 1], "t", "x", 12.0, 2.6, centro=DOWN * 2.05)
        w, dw = 3.0, 0.32
        gr = ax.plot(lambda t: np.cos(w * t) + np.cos((w + dw) * t), x_range=[0, 40, 0.008], color=ORO, stroke_width=2)
        env1 = ax.plot(lambda t: 2 * abs(np.cos(dw * t / 2)), x_range=[0, 40, 0.04], color=ROJO, stroke_width=2.5)
        env2 = ax.plot(lambda t: -2 * abs(np.cos(dw * t / 2)), x_range=[0, 40, 0.04], color=ROJO, stroke_width=2.5)
        self.decir("Aquí está el resultado: la envolvente roja va y viene entre cero y dos a. Así se afinan los "
                   "instrumentos: al acercar dos notas se oyen batidos cada vez más lentos, y desaparecen cuando las "
                   "frecuencias coinciden. El oído humano detecta diferencias de menos de un hercio por este método, "
                   "mucho mejor de lo que distinguiría las dos notas por separado.",
                   Create(g), Create(gr), Create(env1), Create(env2), run_time=4)
        self.limpiar()

    # ================================================================== § 57
    def s57(self):
        self.seccion(57, "Composición de vibraciones perpendiculares entre sí")
        eqs = VGroup(M(r"x=a\cos\omega t,\qquad y=b\cos(\omega t+\alpha)", size=36),
                     M(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{2xy}{ab}\cos\alpha=\sin^2\alpha", size=36, color=ORO))
        eqs.arrange(DOWN, buff=0.3).move_to([0, 2.4, 0])
        self.decir("Si el punto vibra a la vez en dos direcciones perpendiculares con la misma frecuencia, eliminando "
                   "el tiempo entre las dos ecuaciones se obtiene la ecuación de una elipse inscrita en un "
                   "rectángulo de lados dos a y dos be.", Write(eqs), run_time=3)
        casos = [(0, r"$\alpha=0$"), (PI / 4, r"$\alpha=\pi/4$"), (PI / 2, r"$\alpha=\pi/2$"),
                 (3 * PI / 4, r"$\alpha=3\pi/4$"), (PI, r"$\alpha=\pi$")]
        figs = VGroup()
        for al, lab in casos:
            c = ParametricFunction(lambda s, al=al: np.array([1.0 * np.cos(s), 0.72 * np.cos(s + al), 0]),
                                   t_range=[0, 2 * PI, 0.02], color=AZUL, stroke_width=3)
            figs.add(VGroup(c, X(lab, size=27).next_to(c, DOWN, buff=0.22)))
        figs.arrange(RIGHT, buff=0.6).move_to([0, 0.1, 0])
        self.decir("Según la diferencia de fase, la elipse cambia: degenera en una recta si las vibraciones están en "
                   "fase o en oposición, y tiene los ejes sobre los de coordenadas si el desfase es noventa grados. "
                   "En óptica esto es exactamente la polarización lineal, elíptica y circular de la luz.",
                   LaggedStart(*[Create(f[0]) for f in figs], lag_ratio=0.25),
                   LaggedStart(*[FadeIn(f[1]) for f in figs], lag_ratio=0.25), run_time=4)
        self.limpiar()
        self.titulo("Figuras de Lissajous")
        relaciones = [(1, 2, PI / 2), (2, 3, PI / 4), (3, 4, PI / 3)]
        grupos = VGroup()
        for i, (p, q, dd) in enumerate(relaciones):
            centro = np.array([-4.3 + 4.3 * i, -0.5, 0])
            marco_ = Square(side_length=3.2, color=TENUE, stroke_width=1).move_to(centro)
            grupos.add(VGroup(marco_, X(r"$\omega_x:\omega_y=%d:%d$" % (p, q), size=27).next_to(marco_, DOWN, buff=0.25)))
        t = ValueTracker(0)
        trazos = VGroup()
        for i, (p, q, dd) in enumerate(relaciones):
            centro = np.array([-4.3 + 4.3 * i, -0.5, 0])
            f = (lambda tt, p=p, q=q, dd=dd, centro=centro:
                 centro + 1.4 * np.array([np.sin(p * tt + dd), np.sin(q * tt), 0]))
            trazos.add(always_redraw(lambda f=f: ParametricFunction(f, t_range=[0, max(t.get_value(), 0.01), 0.008],
                                                                    color=ORO, stroke_width=3)))
        with self.voz("Si las frecuencias son distintas pero su cociente es racional, la trayectoria se cierra y "
                      "aparecen las figuras de Lissajous. Contando cuántas veces toca la figura cada lado del "
                      "rectángulo se lee directamente el cociente de frecuencias: era el método estándar para "
                      "comparar frecuencias con un osciloscopio. Si el cociente es irracional, la curva nunca se "
                      "cierra y acaba llenando el rectángulo.") as d:
            self.play(FadeIn(grupos), FadeIn(trazos), run_time=1)
            self.play(t.animate.set_value(2 * PI), run_time=max(d - 1.2, 6), rate_func=linear)
        for tr in trazos:
            tr.clear_updaters()
        self.limpiar()

    # ================================================================== § 58
    def s58(self):
        self.seccion(58, "Vibraciones amortiguadas")
        pasos = [(r"m\ddot x=-kx-r\dot x",
                  "Añadamos rozamiento. Si la fuerza de resistencia es proporcional a la velocidad, que es el caso de "
                  "velocidades pequeñas en un fluido, la ecuación del movimiento es ésta."),
                 (r"\ddot x+2\beta\dot x+\omega_0^2x=0,\qquad \beta=\frac{r}{2m},\ \ \omega_0^2=\frac km",
                  "Dividiendo por la masa queda la forma canónica, con el coeficiente de amortiguamiento beta."),
                 (r"\lambda=-\beta\pm\sqrt{\beta^2-\omega_0^2}",
                  "Las raíces de la ecuación característica. Y aquí el discriminante decide el comportamiento: todo "
                  "depende de si beta es menor o mayor que omega cero."),
                 (r"\beta<\omega_0:\quad x=a_0\ee^{-\beta t}\cos(\omega t+\alpha),\quad \omega=\sqrt{\omega_0^2-\beta^2}",
                  "Si el amortiguamiento es débil, las raíces son complejas y la solución oscila con amplitud que "
                  "decae exponencialmente. Observa además que la frecuencia es algo menor que la propia: el "
                  "rozamiento no sólo amortigua, también frena.")]
        self.cadena(pasos, size=34, centro_y=0.9)
        ax, g = grafica([0, 12, 2], [-1.15, 1.15, 1], "t", "x", 7.6, 2.4, centro=DOWN * 2.1 + LEFT * 1.6)
        b, w = 0.22, 2.6
        gr = ax.plot(lambda t: np.exp(-b * t) * np.cos(w * t), x_range=[0, 12, 0.008], color=ORO, stroke_width=3)
        e1 = ax.plot(lambda t: np.exp(-b * t), x_range=[0, 12], color=ROJO, stroke_width=2)
        e2 = ax.plot(lambda t: -np.exp(-b * t), x_range=[0, 12], color=ROJO, stroke_width=2)
        self.play(Create(g), Create(gr), Create(e1), Create(e2), run_time=2)
        self.limpiar()
        self.titulo("Cómo se mide el amortiguamiento")
        defs = VGroup(
            marco(VGroup(T("Decremento logarítmico", size=26, color=AZUL, bold=True),
                         M(r"\lambda=\ln\frac{a(t)}{a(t+T)}=\beta T", size=32),
                         X(r"Si en $N_e$ oscilaciones la amplitud cae en un factor $\ee$, entonces "
                           r"$\lambda=1/N_e$.", size=25, ancho=4.3)).arrange(DOWN, buff=0.18), color=AZUL),
            marco(VGroup(T("Factor de calidad", size=26, color=VERDE, bold=True),
                         M(r"Q=\frac{\pi}{\lambda}=\frac{\omega}{2\beta}", size=32),
                         X(r"$Q\approx2\pi\dfrac{E}{|\Delta E|_{\text{por ciclo}}}$: cuántos radianes dura la "
                           r"oscilación.", size=25, ancho=4.3)).arrange(DOWN, buff=0.18), color=VERDE),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.6, 0])
        self.decir("El amortiguamiento se caracteriza con dos números. El decremento logarítmico es el logaritmo del "
                   "cociente de dos amplitudes separadas un período, y vale beta por te. Y el factor de calidad, cu, "
                   "es pi dividido por el decremento; mide cuántos radianes de oscilación aguanta el sistema antes de "
                   "apagarse, o equivalentemente cuánta energía conserva por ciclo.", FadeIn(defs), run_time=4)
        t = tabla([[r"Péndulo en aire", r"$\sim10^3$"], [r"Cuerda de guitarra", r"$\sim10^3$"],
                   [r"Cristal de cuarzo de reloj", r"$\sim10^5$"], [r"Cavidad superconductora", r"$\sim10^{11}$"]],
                  cabeceras=["Sistema", r"$Q$ típico"], colores=[TEXTO, ORO], size=27)
        ajustar(t, ancho=7.0, alto=2.4, centro=np.array([0, -1.8, 0]))
        self.decir("Para que te hagas una idea de los órdenes de magnitud: un péndulo en aire tiene cu del orden de "
                   "mil; el cristal de cuarzo de un reloj, cien mil; y una cavidad superconductora de un acelerador "
                   "puede llegar a diez a la once. Cuanto mayor es cu, mejor reloj es el sistema.", FadeIn(t), run_time=3.5)
        self.limpiar()
        self.titulo("Los tres regímenes")
        ax, g = grafica([0, 8, 1], [-0.7, 1.15, 0.5], "t", "x", 8.6, 3.6, centro=LEFT * 1.8 + DOWN * 0.6)
        w0 = 2.6
        g1 = ax.plot(lambda t: np.exp(-0.25 * t) * (np.cos(np.sqrt(w0 ** 2 - 0.0625) * t)), x_range=[0, 8, 0.008],
                     color=ORO, stroke_width=3)
        g2 = ax.plot(lambda t: (1 + w0 * t) * np.exp(-w0 * t), x_range=[0, 8, 0.01], color=VERDE, stroke_width=3)
        b3 = 2.2 * w0
        r1, r2 = -b3 + np.sqrt(b3 ** 2 - w0 ** 2), -b3 - np.sqrt(b3 ** 2 - w0 ** 2)
        g3 = ax.plot(lambda t: (r2 * np.exp(r1 * t) - r1 * np.exp(r2 * t)) / (r2 - r1), x_range=[0, 8, 0.01],
                     color=AZUL, stroke_width=3)
        ley = VGroup(X(r"{\color[HTML]{F2C14E}$\beta<\omega_0$}: \textbf{subamortiguado}, oscila.", size=26, ancho=4.3),
                     X(r"{\color[HTML]{81C784}$\beta=\omega_0$}: \textbf{crítico}, vuelve al equilibrio en el "
                       r"\emph{menor tiempo posible} sin pasarse.", size=26, ancho=4.3),
                     X(r"{\color[HTML]{4FC3F7}$\beta>\omega_0$}: \textbf{sobreamortiguado}, vuelve \emph{más despacio}.",
                       size=26, ancho=4.3))
        ley.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.5, 0.4, 0])
        self.decir("Si aumentamos el amortiguamiento, llega un momento en que las raíces dejan de ser complejas y ya "
                   "no hay oscilación. Hay tres regímenes, y merece la pena verlos juntos, todos con las mismas "
                   "condiciones iniciales.", Create(g), Create(g1), FadeIn(ley[0]), run_time=2.5)
        self.decir("En el caso crítico, cuando beta iguala a omega cero, el sistema vuelve al equilibrio en el menor "
                   "tiempo posible sin pasarse. Y, contra lo que podría pensarse, si seguimos aumentando el "
                   "amortiguamiento la vuelta es más lenta, no más rápida: el sistema queda como atrapado en un "
                   "fluido espeso.", Create(g2), Create(g3), FadeIn(ley[1:]), run_time=3.5)
        apl = X(r"Por eso los amortiguadores de un coche, las puertas con cierre automático y las agujas de los "
                r"instrumentos de medida se diseñan \emph{cerca del amortiguamiento crítico}.", size=27, ancho=11.0,
                color=CIAN).move_to([0, -3.1, 0])
        self.decir("Por eso los amortiguadores de un coche, las puertas con cierre automático y las agujas de los "
                   "instrumentos de medida se ajustan cerca del amortiguamiento crítico.", FadeIn(apl))
        self.limpiar()

    # ================================================================== § 59
    def s59(self):
        self.seccion(59, "Autovibraciones")
        self.titulo("Un sistema que se alimenta solo")
        caja1 = marco(VGroup(T("Fuente de energía", size=25, color=ORO, bold=True),
                             X(r"pesa, resorte, batería: \emph{constante}, no periódica", size=24, ancho=2.9)
                             ).arrange(DOWN, buff=0.15), color=ORO).move_to(LEFT * 4.5 + UP * 1.0)
        caja2 = marco(VGroup(T("Válvula", size=25, color=ROJO, bold=True),
                             X(r"deja pasar energía \emph{en el momento oportuno} de cada ciclo", size=24, ancho=2.9)
                             ).arrange(DOWN, buff=0.15), color=ROJO).move_to(UP * 1.0)
        caja3 = marco(VGroup(T("Sistema oscilante", size=25, color=AZUL, bold=True),
                             X(r"péndulo, volante, cuerda: fija la \emph{frecuencia}", size=24, ancho=2.9)
                             ).arrange(DOWN, buff=0.15), color=AZUL).move_to(RIGHT * 4.5 + UP * 1.0)
        f1 = flecha(caja1.get_right(), caja2.get_left(), color=TEXTO, grosor=3)
        f2 = flecha(caja2.get_right(), caja3.get_left(), color=TEXTO, grosor=3)
        f3 = CurvedArrow(caja3.get_bottom() + DOWN * 0.05, caja2.get_bottom() + DOWN * 0.05, angle=-PI / 3, color=VERDE)
        lf3 = T("realimentación", size=23, color=VERDE).next_to(f3, DOWN, buff=0.08)
        self.decir("Las vibraciones amortiguadas se apagan. Para mantenerlas hace falta reponer energía, y una manera "
                   "de hacerlo es que el propio sistema la administre.", FadeIn(caja1), FadeIn(caja3))
        self.decir("El esquema tiene tres piezas: una fuente de energía constante, no periódica; una válvula que deja "
                   "entrar esa energía en el momento oportuno de cada ciclo; y el sistema oscilante, que es quien "
                   "gobierna la válvula. Ese lazo de realimentación es la esencia del asunto.",
                   FadeIn(caja2), GrowArrow(f1), GrowArrow(f2), Create(f3), FadeIn(lf3), run_time=3)
        pts = [(r"\textbf{Reloj de péndulo}: la pesa es la fuente; el escape, la válvula; el péndulo, el oscilador. "
                r"El escape da un impulso en cada paso por la vertical.",
                "El ejemplo clásico es el reloj de péndulo: la pesa es la fuente, el escape es la válvula, y el "
                "péndulo manda. El escape entrega un pequeño impulso en cada paso por la vertical."),
               (r"\textbf{Violín}: el arco frotando aprovecha que el rozamiento estático es mayor que el cinético: la "
                r"cuerda se engancha y se suelta periódicamente.",
                "El violín funciona igual: el arco aprovecha que el rozamiento estático es mayor que el cinético, de "
                "modo que la cuerda se engancha y se suelta periódicamente."),
               (r"Diferencia esencial con las forzadas: la \textbf{amplitud} y la \textbf{frecuencia} de régimen las "
                r"fija el propio sistema, no las condiciones iniciales ni una fuerza externa.",
                "Y la diferencia esencial con las vibraciones forzadas: aquí no hay ninguna fuerza externa periódica. "
                "La amplitud y la frecuencia de régimen las fija el propio sistema, y no dependen de cómo se haya "
                "arrancado: el sistema tiende siempre al mismo ciclo, lo que en matemáticas se llama un ciclo "
                "límite."),
               (r"\emph{Complemento}: el modelo matemático típico es la ecuación de \textbf{van der Pol}, "
                r"$\ddot x-\mu(1-x^2)\dot x+\omega_0^2x=0$: amortiguamiento \emph{negativo} para amplitudes pequeñas "
                r"y positivo para grandes.",
                "Como complemento, el modelo matemático estándar es la ecuación de van der Pol, en la que el término "
                "de amortiguamiento es negativo para amplitudes pequeñas, de modo que la oscilación crece sola, y "
                "positivo para amplitudes grandes, lo que la limita. El equilibrio entre ambos fija el ciclo límite.")]
        esquema = VGroup(caja1, caja2, caja3, f1, f2, f3, lf3)
        self.play(esquema.animate.shift(UP * 0.8).scale(0.88,
                  about_point=np.array([0, Y_TOP, 0])), run_time=0.8)
        self.puntos(pts, size=26, ancho=11.5, buff=0.3, x=0, alto=3.75, centro_y=-1.5)
        self.limpiar()

    # ================================================================== § 60
    def s60(self):
        self.seccion(60, "Vibraciones forzadas")
        pasos = [(r"\ddot x+2\beta\dot x+\omega_0^2x=f_0\cos\omega t",
                  "Ahora actúa una fuerza exterior periódica. La ecuación es no homogénea, y su solución general es la "
                  "de la homogénea más una particular."),
                 (r"x=\underbrace{a_0\ee^{-\beta t}\cos(\omega' t+\alpha_0)}_{\text{transitorio, se apaga}}"
                  r"+\underbrace{a\cos(\omega t-\varphi)}_{\text{régimen estacionario}}",
                  "La parte homogénea contiene la exponencial decreciente: es el transitorio, y se apaga. Lo que "
                  "queda es el régimen estacionario, que oscila a la frecuencia de la fuerza, no a la propia del "
                  "sistema."),
                 (r"a=\frac{f_0}{\sqrt{(\omega_0^2-\omega^2)^2+4\beta^2\omega^2}}",
                  "Sustituyendo en forma compleja y despejando, se obtiene la amplitud del régimen estacionario."),
                 (r"\tan\varphi=\frac{2\beta\omega}{\omega_0^2-\omega^2}",
                  "Y el retraso de fase del desplazamiento respecto de la fuerza.")]
        self.cadena(pasos, size=32, centro_y=0.1)
        self.limpiar()
        self.titulo("Las curvas de resonancia")
        ax, g = grafica([0, 2.2, 0.5], [0, 6.8, 1], r"\omega/\omega_0", "a", 6.6, 3.8, centro=LEFT * 2.9 + DOWN * 0.7)
        curvas = VGroup()
        for b, col in [(0.08, ROJO), (0.15, ORO), (0.3, VERDE), (0.6, AZUL)]:
            curvas.add(ax.plot(lambda w, b=b: min(1 / np.sqrt((1 - w * w) ** 2 + 4 * b * b * w * w), 6.6),
                               x_range=[0, 2.2, 0.004], color=col, stroke_width=3))
        txt = VGroup(
            M(r"\omega_{\text{res}}=\sqrt{\omega_0^2-2\beta^2}", size=32, color=ORO),
            X(r"El máximo \emph{no} está exactamente en $\omega_0$, sino un poco por debajo.", size=26, ancho=4.8),
            X(r"Cuanto menor es $\beta$, más alto y \textbf{más estrecho} el pico.", size=26, ancho=4.8),
            M(r"\frac{a_{\text{res}}}{a_{\text{est}}}\approx Q,\qquad \frac{\Delta\omega}{\omega_0}\approx\frac1Q", size=30, color=VERDE),
            X(r"La anchura relativa del pico es $1/Q$: por eso un receptor de radio con $Q$ alto sintoniza una emisora "
              r"y no las vecinas.", size=26, ancho=4.8, color=CIAN),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([4.0, 0.0, 0])
        self.decir("Representemos la amplitud frente a la frecuencia de la fuerza, para varios amortiguamientos. "
                   "Cuando la frecuencia de la fuerza se acerca a la propia del sistema, la amplitud crece "
                   "enormemente: es la resonancia.",
                   Create(g), LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.3), run_time=3)
        self.decir("Y hay dos detalles cuantitativos que conviene saber. El máximo no está exactamente en omega cero, "
                   "sino un poco por debajo. Y la altura del pico es cu veces la amplitud estática, mientras que su "
                   "anchura relativa es uno partido por cu. Por eso un receptor de radio con factor de calidad alto "
                   "sintoniza una emisora sin oír las vecinas.", FadeIn(txt), run_time=4)
        self.limpiar()
        self.titulo("La resonancia, en el tiempo")
        ts, xs = forzado(w=2.4, w0=2.4, beta=0.18, tmax=34)
        ax, g = grafica([0, 34, 5], [-6.5, 6.5, 2], "t", "x", 12.0, 3.4, centro=DOWN * 0.9)
        t = ValueTracker(0)
        curva_x = always_redraw(lambda: ax.plot_line_graph(
            ts[ts <= max(t.get_value(), 0.05)], xs[ts <= max(t.get_value(), 0.05)],
            line_color=ORO, add_vertex_dots=False, stroke_width=2.5))
        txt = X(r"Oscilador con $\omega=\omega_0$ y $Q\approx7$, partiendo del \textbf{reposo}: la amplitud crece "
                r"durante el transitorio y se estabiliza cuando la energía que entrega la fuerza iguala a la que "
                r"disipa el rozamiento.", size=27, ancho=11.0).move_to([0, 2.3, 0])
        self.add(curva_x)
        with self.voz("Y así se ve la resonancia en el tiempo. Un oscilador en reposo, excitado exactamente a su "
                      "frecuencia propia. La amplitud no salta de golpe: crece poco a poco durante el transitorio, y "
                      "se estabiliza cuando la energía que entrega la fuerza en cada ciclo iguala exactamente a la que "
                      "disipa el rozamiento. Cuanto mayor es el factor de calidad, mayor es la amplitud final y más "
                      "tarda en alcanzarse.") as d:
            self.play(Create(g), FadeIn(txt), run_time=1.2)
            self.play(t.animate.set_value(34), run_time=max(d - 1.5, 8), rate_func=linear)
        curva_x.clear_updaters()
        self.limpiar()
        self.titulo("Resonancia: imprescindible y peligrosa")
        izq = VGroup(T("Se busca", size=26, color=VERDE, bold=True),
                     vineta(X(r"Instrumentos musicales (cajas de resonancia).", size=25, ancho=4.2), color=VERDE),
                     vineta(X(r"Sintonía de radio y televisión.", size=25, ancho=4.2), color=VERDE),
                     vineta(X(r"Resonancia magnética nuclear; espectroscopía.", size=25, ancho=4.2), color=VERDE),
                     vineta(X(r"Relojes de cuarzo y atómicos.", size=25, ancho=4.2), color=VERDE))
        izq.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        der = VGroup(T("Se evita", size=26, color=ROJO, bold=True),
                     vineta(X(r"Ejes y rotores: hay que atravesar deprisa las velocidades críticas.", size=25, ancho=4.2), color=ROJO),
                     vineta(X(r"Edificios en terremotos: amortiguadores de masa sintonizada.", size=25, ancho=4.2), color=ROJO),
                     vineta(X(r"Puentes peatonales: el \emph{Millennium} (Londres, 2000) osciló porque la multitud "
                               r"\textbf{realimenta} el modo lateral y el amortiguamiento efectivo se vuelve negativo "
                               r"(el mecanismo fino se sigue discutiendo). Se arregló con 91 amortiguadores.",
                               size=25, ancho=4.2), color=ROJO),
                     vineta(X(r"Estrategia: \emph{alejar} las frecuencias o \emph{aumentar} el amortiguamiento.", size=25, ancho=4.2), color=ROJO))
        der.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        cols = self.dos_columnas(izq, der, ("", ""), (VERDE, ROJO),
                          narr="La resonancia se busca cuando queremos amplificar algo: instrumentos musicales, "
                               "sintonía de radio, resonancia magnética, relojes de cuarzo. Y se evita cuando puede "
                               "destruir: ejes que giran, edificios en un terremoto, puentes peatonales como el Millennium "
                               "de Londres, donde la propia multitud realimentaba la oscilación. La estrategia "
                               "es siempre la misma: alejar las frecuencias o aumentar el amortiguamiento.")
        err = error_frecuente(r"El colapso del puente de Tacoma (1940) se cita casi siempre como «resonancia». Los "
                              r"estudios posteriores lo atribuyen a una \textbf{inestabilidad aeroelástica} "
                              r"(\emph{flameo}): el propio tablero regulaba el aporte de energía del viento, que es "
                              r"constante. Es decir, se parece mucho más a una \emph{autovibración} que a una "
                              r"resonancia forzada.", ancho=11.0)
        err.move_to([0, -2.62, 0])
        tope = err.get_top()[1] + 0.3
        destino = cols.copy()
        ajustar(destino, ancho=ANCHO, alto=Y_TOP - tope, centro=np.array([0, (Y_TOP + tope) / 2, 0]))
        self.decir("Y un matiz que conviene decir en voz alta. El colapso del puente de Tacoma, en mil novecientos "
                   "cuarenta, se cita casi siempre como ejemplo de resonancia. Los estudios posteriores lo atribuyen "
                   "a una inestabilidad aeroelástica, el flameo, en la que el propio tablero regulaba el aporte de "
                   "energía de un viento constante. Es decir: se parece mucho más a una autovibración, el parágrafo "
                   "anterior, que a una resonancia forzada.", Transform(cols, destino), FadeIn(err),
                   run_time=4)
        self.limpiar()

    # ================================================================== § 61
    def s61(self):
        self.seccion(61, "Resonancia paramétrica")
        self.titulo("Columpiarse sin que nadie te empuje")
        datos = columpio(n_ciclos=8)
        tmax = datos[-1, 0]
        piv = LEFT * 3.4 + UP * 2.5
        esc = 3.4
        t = ValueTracker(0)

        def estado():
            i = min(int(np.searchsorted(datos[:, 0], t.get_value())), len(datos) - 1)
            return datos[i]

        def pend():
            _, ph, l = estado()
            p = piv + esc * l * np.array([np.sin(ph), -np.cos(ph), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.15, color=ORO))
        pd = always_redraw(pend)
        techo = Line(piv + LEFT * 0.7, piv + RIGHT * 0.7, color=TENUE, stroke_width=6)
        ax, g = grafica([0, tmax, 10], [-0.6, 0.6, 0.3], "t", r"\varphi", 6.0, 2.5, centro=RIGHT * 3.6 + DOWN * 1.72)
        traza = always_redraw(lambda: ax.plot_line_graph(
            datos[::30, 0][datos[::30, 0] <= max(t.get_value(), 0.1)],
            datos[::30, 1][datos[::30, 0] <= max(t.get_value(), 0.1)],
            line_color=ORO, add_vertex_dots=False, stroke_width=2) if t.get_value() > 0.5 else VGroup())
        txt = VGroup(
            X(r"Se \emph{acorta} el hilo al pasar por la vertical y se \emph{alarga} en los extremos.", size=27, ancho=5.0),
            X(r"El parámetro $l$ varía con el \textbf{doble} de la frecuencia propia: $\omega_{\text{par}}=2\omega_0$.",
              size=27, ancho=5.0, color=ORO),
            X(r"En cada medio ciclo se hace trabajo \emph{positivo}: la amplitud crece \textbf{exponencialmente}, sin "
              r"necesidad de ninguna fuerza externa periódica.", size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        ajustar(txt, ancho=5.4, alto=2.5, centro=np.array([3.6, 1.2, 0]))
        self.decir("Y queda la cuarta manera de excitar un oscilador: variar periódicamente uno de sus parámetros. "
                   "El ejemplo que todos hemos hecho de niños es el columpio.", FadeIn(techo), FadeIn(pd), Create(g))
        self.add(traza)
        with self.voz("Si acortamos el hilo justo al pasar por la vertical y lo alargamos en los extremos, hacemos "
                      "trabajo positivo en cada medio ciclo: al acortar en el punto bajo tiramos contra la tensión "
                      "máxima, y al alargar arriba la tensión es mínima. El parámetro varía con el doble de la "
                      "frecuencia propia, y la amplitud crece exponencialmente. Eso es exactamente lo que hace un "
                      "niño agachándose y levantándose dos veces por oscilación.") as d:
            self.play(FadeIn(txt), run_time=1.2)
            self.play(t.animate.set_value(tmax), run_time=max(d - 1.4, 8), rate_func=linear)
        pd.clear_updaters()
        traza.clear_updaters()
        self.limpiar()
        self.complemento()
        comp = marco(VGroup(
            X(r"La ecuación de un oscilador con un parámetro modulado es la \textbf{ecuación de Mathieu}:", size=28, ancho=10.5),
            M(r"\ddot x+\omega_0^2\left(1+h\cos\Omega t\right)x=0", size=38, color=CIAN),
            X(r"Tiene zonas de inestabilidad (crecimiento exponencial) alrededor de $\Omega=2\omega_0/n$, siendo la "
              r"más intensa la de $n=1$, es decir $\Omega=2\omega_0$.", size=28, ancho=10.5),
            X(r"Diferencias con la resonancia forzada: aquí el crecimiento es \emph{exponencial} (no lineal), hace "
              r"falta una amplitud inicial \emph{no nula} para arrancar, y basta con que $\Omega$ caiga dentro de una "
              r"\emph{banda}, no en un valor exacto.", size=27, ancho=10.5, color=CIAN),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        comp.move_to([0, 0.3, 0])
        self.decir("Como complemento, el tratamiento formal lleva a la ecuación de Mathieu, que tiene bandas de "
                   "inestabilidad alrededor de dos omega cero partido por ene, siendo la más intensa la primera. Y "
                   "tres diferencias con la resonancia ordinaria que conviene subrayar: aquí el crecimiento es "
                   "exponencial y no lineal; hace falta una amplitud inicial no nula para que arranque, porque si el "
                   "columpio está completamente quieto no hay nada que amplificar; y basta con que la frecuencia caiga "
                   "dentro de una banda, no en un valor exacto.", FadeIn(comp), run_time=5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo VII", [
            ("Armónicas", [r"$x=a\cos(\omega_0t+\alpha)$, \ $\omega_0=\sqrt{k/m}$",
                           r"Toda vibración pequeña es armónica: $k=U''(x_0)$",
                           r"$E=ka^2/2$; \ $\langle T\rangle=\langle U\rangle=E/2$"]),
            ("Herramientas", [r"$\ee^{i\varphi}=\cos\varphi+i\sin\varphi$; derivar $=\times i\omega$",
                              r"$\lambda^2+2\beta\lambda+\omega_0^2=0$",
                              r"Diagrama vectorial: sumar vibraciones $=$ sumar vectores"]),
            ("Péndulo", [r"Matemático: $T=2\pi\sqrt{l/g}$",
                         r"Físico: $T=2\pi\sqrt{I/mgl}$, \ $l_{\text{red}}=I/ml$",
                         r"Corrección: $\left(1+\varphi_0^2/16+\dots\right)$"]),
            ("Composición", [r"$a^2=a_1^2+a_2^2+2a_1a_2\cos\Delta\alpha$",
                             r"Pulsaciones: $T_{\text{puls}}=2\pi/\Delta\omega$",
                             r"Perpendiculares: elipse; Lissajous"]),
            ("Amortiguadas", [r"$x=a_0\ee^{-\beta t}\cos\omega t$, \ $\omega=\sqrt{\omega_0^2-\beta^2}$",
                              r"$\lambda=\beta T$, \ $Q=\pi/\lambda=\omega/2\beta$",
                              r"$\beta\ge\omega_0$: aperiódico (crítico $=$ el más rápido)"]),
            ("Con aporte", [r"Forzadas: $a=f_0/\sqrt{(\omega_0^2-\omega^2)^2+4\beta^2\omega^2}$",
                            r"$\omega_{\text{res}}=\sqrt{\omega_0^2-2\beta^2}$; \ anchura $\sim\omega_0/Q$",
                            r"Autovibraciones: fuente $+$ válvula $+$ realimentación",
                            r"Paramétrica: parámetro a $2\omega_0$"]),
        ], ["Recojamos el capítulo, que es el más largo del curso.",
            "La idea central es que cualquier sistema cerca de un equilibrio estable oscila armónicamente, porque "
            "toda curva suave se parece a una parábola en su mínimo. Los complejos y el diagrama vectorial hacen el "
            "resto.",
            "El péndulo es el ejemplo de referencia, con un isocronismo que sólo es aproximado. Sumando vibraciones "
            "aparecen las pulsaciones y las figuras de Lissajous.",
            "El rozamiento introduce el factor de calidad y tres regímenes, de los que el crítico es el que vuelve "
            "antes al equilibrio.",
            "Y hay tres maneras de mantener una oscilación: una fuerza periódica, con resonancia; una válvula "
            "gobernada por el propio sistema; o la variación periódica de un parámetro al doble de la frecuencia "
            "propia."])
        self.cierre("Hemos supuesto todo el tiempo que el tiempo transcurre igual para todos y que las velocidades se "
                    "suman. En el capítulo ocho veremos qué ocurre cuando las velocidades se acercan a la de la luz, y "
                    "ambas suposiciones se vienen abajo.")
