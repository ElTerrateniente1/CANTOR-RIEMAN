"""Capítulo I. Cinemática (§ 1 – § 5). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


def frenet(f, t, h=1e-4):
    """Triedro de Frenet de una curva: (p, tau, n, b, kappa, torsion)."""
    p = f(t)
    d1 = (f(t + h) - f(t - h)) / (2 * h)
    d2 = (f(t + h) - 2 * p + f(t - h)) / h ** 2
    d3 = (f(t + 2 * h) - 2 * f(t + h) + 2 * f(t - h) - f(t - 2 * h)) / (2 * h ** 3)
    v = np.linalg.norm(d1)
    tau = d1 / v
    c = np.cross(d1, d2)
    nc = np.linalg.norm(c)
    b = c / nc if nc > 1e-12 else np.array([0, 0, 1.0])
    n = np.cross(b, tau)
    kappa = nc / v ** 3
    tors = float(np.dot(c, d3) / nc ** 2) if nc > 1e-12 else 0.0
    return p, tau, n, b, kappa, tors


class Cap01Cinematica(LeccionPro):
    CAP = "I"
    TITULO_CAP = "Cinemática"

    def construct(self):
        self.portada(
            "I", "Cinemática",
            ["§ 1. Movimiento mecánico",
             "§ 2. Cierta información acerca de los vectores",
             "§ 3. Velocidad",
             "§ 4. Aceleración",
             "§ 5. Cinemática del movimiento de rotación"],
            ["Bienvenido al capítulo uno del Curso de Física General de Saveliev: la cinemática.",
             "La cinemática responde a una sola pregunta: cómo se mueve un cuerpo. Todavía no pregunta por qué. Pero "
             "no es un trámite previo a la dinámica: es el lenguaje con el que escribiremos todo el curso, y contiene "
             "resultados nada triviales.",
             "Vamos a hacerlo con rigor. Cada fórmula se deduce, cada aproximación se señala, y al final de cada "
             "parágrafo veremos qué se puede concluir y qué no.",
             "Cuando añadamos material que no está en el libro, pero hace falta para entenderlo a fondo, aparecerá la "
             "etiqueta Complemento en la esquina superior derecha."])
        self.mapa(
            [("Marco", ["punto material", "sólido rígido", "sistema de referencia"], AZUL),
             ("Herramienta", ["vectores y seudovectores", r"$\dot{\vb e}=\dot\varphi\,\vb e_\perp$"], VERDE),
             ("Velocidad", [r"$\vb v=\dot{\vb r}$", "cartesianas y polares"], ORO),
             ("Aceleración", [r"$\vb w_\tau+\vb w_n$", "curvatura, Frenet"], ROJO),
             ("Rotación", [r"$\vg\omega$, $\vg\beta$", r"$\vb v=[\vg\omega\vb r]$"], LILA)],
            ["Este es el mapa del capítulo.",
             "Primero fijamos el marco: qué idealizamos y respecto de qué medimos. Después construimos la herramienta "
             "matemática, el álgebra vectorial, cuyo resultado central será la derivada de un versor.",
             "Con esa herramienta obtenemos la velocidad y la aceleración, y descubrimos que la aceleración se parte "
             "en dos piezas con significados físicos distintos. Terminamos con la cinemática de la rotación, que lo "
             "unifica todo mediante el producto vectorial."])
        self.s1()
        self.s2()
        self.s3()
        self.s4()
        self.s5()
        self.final()

    # ================================================================== § 1
    def s1(self):
        self.seccion(1, "Movimiento mecánico")

        self.titulo("No existe el movimiento absoluto",
                    "Empecemos por la definición. El movimiento mecánico es la variación de la posición de unos "
                    "cuerpos respecto de otros con el transcurso del tiempo.")
        d = X(r"\textbf{Movimiento mecánico}: variación de la posición de unos cuerpos, o de sus partes, "
              r"\emph{respecto de otros}, con el transcurso del tiempo.", size=32, ancho=12)
        d.move_to([0, 1.9, 0])
        self.decir("Fíjate en tres palabras: respecto de otros. No tienen sentido las frases «este cuerpo se mueve» o "
                   "«este cuerpo está en reposo» a secas. Sólo lo tienen respecto de algo.", FadeIn(d))
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 2.9)
        t = ValueTracker(0)
        V = 1.1

        def vagon():
            x = -4.2 + V * t.get_value()
            caja_ = Rectangle(width=3.4, height=1.8, color=AZUL, fill_opacity=0.08).move_to([x, -1.85, 0])
            ruedas = VGroup(Circle(radius=0.17, color=AZUL).move_to([x - 1.1, -2.73, 0]),
                            Circle(radius=0.17, color=AZUL).move_to([x + 1.1, -2.73, 0]))
            pasajero = Dot([x - 0.5, -1.9, 0], radius=0.13, color=ORO)
            taza = Dot([x + 0.8, -2.45, 0], radius=0.1, color=VERDE)
            return VGroup(caja_, ruedas, pasajero, taza)
        vg = always_redraw(vagon)
        obs = VGroup(Dot([5.4, -2.6, 0], radius=0.13, color=ROJO),
                     T("andén", size=20, color=ROJO).move_to([5.4, -3.15, 0]))
        with self.voz("Una taza sobre la mesa de un tren está en reposo para el pasajero y se mueve a cien kilómetros "
                      "por hora para quien espera en el andén. Las dos descripciones son igual de válidas: ninguna es "
                      "privilegiada. Esto no es un detalle filosófico, es el germen del principio de relatividad.") as dd:
            self.play(Create(suelo), FadeIn(vg), FadeIn(obs), run_time=1)
            self.play(t.animate.set_value(6.6), run_time=min(dd - 1.2, 7), rate_func=linear)
        vg.clear_updaters()
        self.limpiar()

        self.titulo("Primera idealización: el punto material",
                    "Ningún problema físico se resuelve con el cuerpo real completo. Siempre idealizamos, y la primera "
                    "idealización es el punto material.")
        pm = X(r"\textbf{Punto material}: cuerpo cuyas dimensiones pueden despreciarse \emph{en las condiciones del "
               r"problema}.", size=32, ancho=11.5).move_to([0, 2.0, 0])
        self.decir("Un punto material es un cuerpo cuyas dimensiones pueden despreciarse en las condiciones del "
                   "problema. Lo importante es el final de la frase: no es una propiedad del cuerpo, es una propiedad "
                   "del problema.", FadeIn(pm))
        crit = M(r"\frac{\text{tamaño del cuerpo}}{\text{distancias del problema}}\ll1", size=42, color=ORO)
        crit.move_to([0, 0.75, 0])
        self.decir("El criterio es cuantitativo: el tamaño del cuerpo debe ser mucho menor que las distancias "
                   "características del problema.", Write(crit))
        ej = tabla([[r"Tierra en su órbita", r"$R_\oplus/d\approx4\cdot10^{-5}$", r"sí"],
                    [r"Tierra y el día y la noche", r"la rotación \emph{es} el problema", r"no"],
                    [r"Bloque que desliza sin girar", r"todos los puntos igual", r"sí"],
                    [r"Pelota con efecto", r"el giro cambia la trayectoria", r"no"]],
                   cabeceras=["Situación", "Criterio", "¿Punto?"], colores=[TEXTO, TEXTO, VERDE], size=26)
        ajustar(ej, ancho=12.0, alto=2.6, centro=np.array([0, -1.7, 0]))
        self.decir("Mira la tabla. La Tierra es un punto cuando estudiamos su órbita, porque su radio es cuarenta mil "
                   "veces menor que la distancia al Sol. Deja de serlo en cuanto preguntamos por el día y la noche, "
                   "porque entonces la rotación propia es justo lo que queremos describir. Un bloque que desliza sin "
                   "girar es un punto; una pelota con efecto, no.", FadeIn(ej), run_time=2)
        self.limpiar()

        self.titulo("Segunda idealización: el sólido rígido")
        defi = M(r"|\vb r_i-\vb r_j|=\text{const}\quad\text{para todo par de puntos}", size=40)
        defi.move_to([0, 2.0, 0])
        self.decir("La segunda idealización es el sólido rígido: un cuerpo en el que la distancia entre dos puntos "
                   "cualesquiera no cambia. Equivale a despreciar las deformaciones.", Write(defi))
        self.complemento()
        pasos = [(r"3N", "Contemos sus grados de libertad, es decir, el número de coordenadas independientes que fijan "
                  "su posición. Si el cuerpo tiene ene partículas, hay tres ene coordenadas."),
                 (r"\text{Basta fijar 3 puntos no alineados: }3\times3=9",
                  "Pero las distancias fijas son ligaduras. De hecho, basta con fijar tres de sus puntos no alineados: "
                  "todos los demás quedan determinados. Eso son nueve coordenadas."),
                 (r"9-3=6\quad(\text{3 distancias mutuas fijas})",
                  "Y entre esos tres puntos hay tres distancias que no pueden cambiar: tres ligaduras más."),
                 (r"\boxed{6}=3\ \text{de traslación}\,+\,3\ \text{de rotación}",
                  "Seis grados de libertad: tres para situar un punto, por ejemplo el centro de masas, y tres ángulos "
                  "para orientar el cuerpo alrededor de él. Este número reaparecerá en el capítulo cinco.")]
        self.cadena(pasos, size=38, centro_y=-0.4)
        self.fin_complemento()
        self.limpiar()

        self.titulo("Sistema de referencia: cuerpo, coordenadas y relojes")
        c0 = LEFT * 3.4 + DOWN * 1.3
        ejes = ejes3d_pro(2.5, 1.2, c0)
        P = np.array([1.3, 1.7, 1.5])
        pp = P3(P, 1.2, c0)
        punto = Dot(pp, color=ORO)
        rr = flecha(P3(np.zeros(3), 1.2, c0), pp, color=ORO)
        lr = M(r"\vb r", color=ORO, size=34).move_to((P3(np.zeros(3), 1.2, c0) + pp) / 2 + LEFT * 0.32)
        base = P3([P[0], P[1], 0], 1.2, c0)
        proy = VGroup(DashedLine(pp, base, color=TENUE, stroke_width=1.5),
                      DashedLine(base, P3([P[0], 0, 0], 1.2, c0), color=TENUE, stroke_width=1.5),
                      DashedLine(base, P3([0, P[1], 0], 1.2, c0), color=TENUE, stroke_width=1.5))
        relojes = VGroup(*[reloj(0.28).move_to(c0 + v) for v in
                           (np.array([-1.7, 2.7, 0]), np.array([1.6, 3.2, 0]), np.array([2.7, 1.1, 0]))])
        texto = VGroup(
            X(r"\textbf{Sistema de referencia} $=$", size=30),
            vineta(X(r"un cuerpo de referencia", size=27, ancho=4.4), color=AZUL),
            vineta(X(r"un sistema de coordenadas ligado a él", size=27, ancho=4.4), color=AZUL),
            vineta(X(r"relojes \emph{sincronizados} en todo el espacio", size=27, ancho=4.4), color=AZUL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.8, 1.55, 0])
        self.decir("Para medir hace falta un sistema de referencia: un cuerpo al que referirlo todo, un sistema de "
                   "coordenadas ligado a ese cuerpo, y relojes sincronizados repartidos por el espacio.",
                   Create(ejes), FadeIn(texto), FadeIn(relojes), run_time=2)
        self.decir("La posición de un punto queda fijada por sus tres coordenadas, o por el radio vector erre que va "
                   "del origen al punto.", GrowArrow(rr), FadeIn(punto), FadeIn(lr), Create(proy),
                   FadeIn(M(r"\vb r=x\vb e_x+y\vb e_y+z\vb e_z", size=34, color=ORO).move_to([3.8, -0.65, 0])))
        s = sutileza(r"¿Por qué «sincronizados»? Porque decir \emph{cuándo} ocurre algo lejos exige comparar relojes "
                     r"separados. Newton lo daba por evidente: el tiempo era absoluto. En el capítulo VIII veremos que "
                     r"no lo es, y que la sincronización define la simultaneidad.", ancho=4.3, size=24)
        s.move_to([3.9, -2.15, 0])
        self.decir("Detengámonos en la palabra sincronizados. Decir cuándo ocurre algo lejos de nosotros exige "
                   "comparar relojes separados. Newton lo daba por evidente, porque suponía el tiempo absoluto. En el "
                   "capítulo ocho veremos que esa suposición es falsa, y que precisamente la sincronización es lo que "
                   "define la simultaneidad.", FadeIn(s))
        self.limpiar()

        self.titulo("Trayectoria, camino y desplazamiento")

        def f(t):
            return np.array([-5.4 + 3.1 * t, -1.2 + 2.0 * np.sin(1.35 * t) + 0.25 * t, 0])
        tray = curva(f, (0, 3), color=TENUE, grosor=3)
        arco = curva(f, (0, 3), color=VERDE, grosor=6)
        p1, p2 = Dot(f(0), color=ORO), Dot(f(3), color=ORO)
        dr = flecha(f(0), f(3), color=AZUL)
        et = VGroup(X(r"{\color[HTML]{8D98A8}trayectoria}: la línea que describe el punto", size=26),
                    X(r"{\color[HTML]{81C784}camino $\Delta s$}: longitud del arco; escalar, nunca decrece", size=26),
                    X(r"{\color[HTML]{4FC3F7}desplazamiento $\Delta\vb r$}: vector del punto inicial al final", size=26))
        et.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([0, 2.15, 0])
        self.decir("La línea que describe el punto al moverse es su trayectoria.", Create(tray), FadeIn(et[0]), run_time=1.5)
        self.decir("El camino recorrido, delta ese, es la longitud de ese arco: un escalar que nunca disminuye.",
                   Create(arco), FadeIn(p1), FadeIn(p2), FadeIn(et[1]))
        self.decir("Y el desplazamiento, delta erre, es el vector que une la posición inicial con la final. Son cosas "
                   "distintas y conviene no mezclarlas.", GrowArrow(dr), FadeIn(et[2]))
        des = M(r"|\Delta\vb r|=\left|\int_1^2\dd\vb r\right|\le\int_1^2|\dd\vb r|=\Delta s", size=42, color=ORO)
        des.move_to([0, -2.55, 0])
        self.decir("La relación entre ambos es una desigualdad y se demuestra en una línea: el módulo de una suma de "
                   "vectores nunca supera a la suma de los módulos. Integrando, el módulo del desplazamiento es menor "
                   "o igual que el camino.", Write(des))
        self.decir("La igualdad vale sólo si todos los desplazamientos elementales son paralelos, es decir, en el "
                   "movimiento rectilíneo sin retroceso. Y vale también, lo que será decisivo, en el límite de "
                   "intervalos infinitamente pequeños.",
                   FadeIn(X(r"Igualdad $\iff$ todos los $\dd\vb r$ paralelos $\iff$ rectilíneo sin retroceso; "
                            r"y \emph{siempre} en el límite $\Delta t\to0$.", size=28, ancho=11.5).move_to([0, -3.2, 0])))
        self.limpiar()

        self.titulo("La trayectoria también es relativa")
        C1, C2 = LEFT * 3.6 + UP * 0.3, RIGHT * 3.4 + UP * 0.3
        R = 1.0
        t = ValueTracker(0)
        suelo1 = Line(C1 + LEFT * 2.4 + DOWN * R, C1 + RIGHT * 2.4 + DOWN * R, color=TENUE)
        suelo2 = Line(C2 + LEFT * 3.2 + DOWN * R, C2 + RIGHT * 3.2 + DOWN * R, color=TENUE)

        def disco(c, ph):
            g = VGroup(Circle(radius=R, color=AZUL, stroke_width=3).move_to(c))
            for k in range(4):
                g.add(Line(c, c + R * rot2([1, 0, 0], ph + k * PI / 2), color=AZUL, stroke_width=1.5))
            g.add(Dot(c + R * rot2([0, -1, 0], ph), radius=0.1, color=ORO))
            return g
        r1 = always_redraw(lambda: disco(C1, -t.get_value()))

        def centro2():
            return C2 + RIGHT * (-2.3 + R * t.get_value())

        def punto2():
            return centro2() + R * rot2([0, -1, 0], -t.get_value())
        r2 = always_redraw(lambda: disco(centro2(), -t.get_value()))
        tr1 = Circle(radius=R, color=ORO, stroke_width=2.5).move_to(C1)
        tr2 = TracedPath(punto2, stroke_color=ORO, stroke_width=3)
        l1 = X(r"Visto desde el \textbf{eje}: circunferencia", size=26).next_to(suelo1, DOWN, buff=0.45)
        l2 = X(r"Visto desde el \textbf{suelo}: cicloide", size=26).next_to(suelo2, DOWN, buff=0.45)
        self.add(tr2)
        with self.voz("Una consecuencia que conviene tener presente: la trayectoria misma depende del sistema de "
                      "referencia. Un punto del borde de una rueda describe una circunferencia para quien viaja en el "
                      "eje, y una cicloide para quien mira desde el suelo. Es el mismo movimiento, descrito desde dos "
                      "sitios.") as d:
            self.play(Create(suelo1), Create(suelo2), FadeIn(r1), FadeIn(r2), FadeIn(l1), FadeIn(l2), run_time=1)
            self.play(Create(tr1), run_time=0.8)
            self.play(t.animate.set_value(4.4), run_time=min(d - 2, 7), rate_func=linear)
        r1.clear_updaters()
        r2.clear_updaters()
        tr2.clear_updaters()
        self.limpiar()

    # ================================================================== § 2
    def s2(self):
        self.seccion(2, "Cierta información acerca de los vectores")

        self.titulo("Qué es de verdad un vector")
        malo = X(r"«Un vector es algo con módulo y dirección.»", size=32, color=TENUE).move_to([0, 2.25, 0])
        self.decir("Casi siempre se define el vector como algo que tiene módulo y dirección. Esa definición es "
                   "insuficiente, y Saveliev lo señala con un ejemplo que veremos enseguida.", FadeIn(malo))
        bueno = VGroup(
            X(r"\textbf{Definición operativa}: un vector es un trío de números que, al girar los ejes, se transforma "
              r"igual que las coordenadas,", size=30, ancho=11.5),
            M(r"a'_i=\sum_k R_{ik}\,a_k", size=44, color=ORO),
            X(r"y que \emph{se suma según la regla del paralelogramo}.", size=30, ancho=11.5),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.35, 0])
        self.decir("La definición correcta es operativa. Un vector es un trío de números que, al girar los ejes de "
                   "coordenadas, se transforma exactamente igual que las coordenadas de un punto; y que se suma según "
                   "la regla del paralelogramo.", FadeIn(bueno), run_time=2)
        s = sutileza(r"La suma vectorial \emph{no} es una convención: es un hecho experimental sobre desplazamientos, "
                     r"velocidades y fuerzas. Y hay magnitudes con módulo y dirección que \textbf{no} la cumplen.",
                     ancho=10.5).move_to([0, -2.4, 0])
        self.decir("Esto no es pedantería. La regla del paralelogramo tiene contenido físico, se comprueba "
                   "experimentalmente con desplazamientos y con fuerzas, y hay magnitudes con módulo y dirección que "
                   "no la cumplen.", FadeIn(s))
        self.limpiar()

        self.titulo("Los giros finitos no son vectores")
        cl, cr = LEFT * 3.6 + DOWN * 0.6, RIGHT * 3.6 + DOWN * 0.6
        tl, tr = ValueTracker(0), ValueTracker(0)

        def orient(t, primero, segundo):
            R = rot(primero, PI / 2 * min(t, 1))
            if t > 1:
                R = rot(segundo, PI / 2 * (t - 1)) @ R
            return R
        ex, ez = np.array([1, 0, 0]), np.array([0, 0, 1])
        cubo_l = always_redraw(lambda: cubo(orient(tl.get_value(), ex, ez), cl, 1.5))
        cubo_r = always_redraw(lambda: cubo(orient(tr.get_value(), ez, ex), cr, 1.5))
        ejl = ejes3d_pro(1.9, 1.0, cl)
        ejr = ejes3d_pro(1.9, 1.0, cr)
        txl = X(r"1.º $\pi/2$ en torno a $x$\\ 2.º $\pi/2$ en torno a $z$", size=26).move_to(cl + UP * 2.65)
        txr = X(r"1.º $\pi/2$ en torno a $z$\\ 2.º $\pi/2$ en torno a $x$", size=26).move_to(cr + UP * 2.65)
        self.decir("Un giro finito tiene módulo, el ángulo, y dirección, la del eje. Tomemos dos cubos idénticos y "
                   "apliquémosles los mismos dos giros en orden distinto.",
                   FadeIn(ejl), FadeIn(ejr), FadeIn(cubo_l), FadeIn(cubo_r), FadeIn(txl), FadeIn(txr))
        with self.voz("A la izquierda, primero noventa grados alrededor de equis y luego noventa alrededor de zeta. A "
                      "la derecha, los mismos giros en orden inverso.") as d:
            self.play(tl.animate.set_value(1), tr.animate.set_value(1), run_time=1.8)
            self.play(tl.animate.set_value(2), tr.animate.set_value(2), run_time=1.8)
        dif = T("Orientaciones finales distintas", size=28, color=ROJO).move_to([0, -3.15, 0])
        self.decir("Las orientaciones finales son distintas. Si los giros fuesen vectores su suma sería conmutativa y "
                   "los dos cubos acabarían igual. Conclusión: los giros finitos no son vectores, por mucho módulo y "
                   "dirección que tengan.", FadeIn(dif))
        cubo_l.clear_updaters()
        cubo_r.clear_updaters()
        self.limpiar()

        self.complemento()
        self.titulo("Pero los giros infinitesimales sí conmutan")
        pasos = [(r"R(\delta\vg\varphi)\approx \mathbb{1}+\delta\Phi,\qquad \delta\Phi\ \text{pequeña}",
                  "Un giro de ángulo pequeño delta fi se escribe como la identidad más una matriz pequeña, "
                  "proporcional a delta fi."),
                 (r"R_1R_2\approx \mathbb{1}+\delta\Phi_1+\delta\Phi_2+\delta\Phi_1\delta\Phi_2",
                  "Multipliquemos dos de estos giros, conservando los términos de segundo orden."),
                 (r"R_1R_2-R_2R_1=\delta\Phi_1\delta\Phi_2-\delta\Phi_2\delta\Phi_1=\mathcal{O}(\delta^2)",
                  "La diferencia entre aplicarlos en un orden o en otro es el conmutador de las dos matrices pequeñas, "
                  "y es de segundo orden: un infinitésimo de orden superior."),
                 (r"\Rightarrow\ \text{a primer orden }R_1R_2=R_2R_1",
                  "Por tanto, a primer orden conmutan. Al pasar al límite, los giros infinitesimales sí se suman como "
                  "vectores, y por eso existe el vector velocidad angular que veremos en el parágrafo cinco.")]
        self.cadena(pasos, size=36)
        self.fin_complemento()
        self.limpiar()

        self.titulo("Productos escalar y vectorial")
        O = LEFT * 3.6 + DOWN * 1.3
        va, vb = np.array([3.0, 0.5, 0]), np.array([1.0, 2.5, 0])
        A = flecha(O, O + va, color=AZUL)
        B = flecha(O, O + vb, color=VERDE)
        la = M(r"\vb a", color=AZUL, size=34).next_to(A.get_end(), DOWN, buff=0.1)
        lb = M(r"\vb b", color=VERDE, size=34).next_to(B.get_end(), UP, buff=0.1)
        u = va / np.linalg.norm(va)
        proy = np.dot(vb, u) * u
        pl = DashedLine(O + vb, O + proy, color=TENUE)
        pr = Line(O, O + proy, color=ORO, stroke_width=6)
        par = Polygon(O, O + va, O + va + vb, O + vb, color=VERDE, fill_opacity=0.18, stroke_width=0)
        esc = VGroup(M(r"(\vb a\vb b)=ab\cos\alpha=a_xb_x+a_yb_y+a_zb_z", size=32),
                     X(r"Proyección de $\vb b$ sobre $\vb a$, por $a$. \textbf{Invariante}: no cambia al girar los "
                       r"ejes. Nulo $\iff$ perpendiculares.", size=26, ancho=5.2))
        esc.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.7, 1.7, 0])
        self.decir("El producto escalar, que Saveliev escribe con los dos vectores entre paréntesis, vale a be coseno "
                   "del ángulo. Geométricamente es la proyección de un vector sobre el otro multiplicada por el módulo "
                   "del segundo, y es invariante: su valor no cambia al girar los ejes.",
                   GrowArrow(A), GrowArrow(B), FadeIn(la), FadeIn(lb), Create(pl), Create(pr), FadeIn(esc), run_time=2.5)
        vec = VGroup(M(r"[\vb a\vb b]=\begin{vmatrix}\vb e_x&\vb e_y&\vb e_z\\ a_x&a_y&a_z\\ b_x&b_y&b_z\end{vmatrix}", size=32),
                     X(r"$|[\vb a\vb b]|=ab\sin\alpha=$ área del paralelogramo; perpendicular al plano; "
                       r"$[\vb a\vb b]=-[\vb b\vb a]$.", size=26, ancho=5.2))
        vec.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.7, -1.5, 0])
        self.decir("El producto vectorial, entre corchetes, tiene por módulo el área del paralelogramo que forman los "
                   "dos vectores, es perpendicular a su plano y es anticonmutativo: al intercambiar los factores "
                   "cambia de signo.", FadeIn(par), FadeIn(vec), run_time=2)
        self.limpiar()

        self.titulo("Vectores polares y seudovectores: la prueba del espejo")
        C = LEFT * 3.5 + DOWN * 0.4
        sgn = ValueTracker(1.0)
        a0, b0 = np.array([1.9, 0.3, 0]), np.array([0.5, 1.7, 0])

        def dib():
            s_ = sgn.get_value()
            a, b = a0 * s_, b0 * s_
            c = np.cross(a0, b0)
            cc = c / np.linalg.norm(c) * 1.7
            return VGroup(flecha(C, C + a, color=AZUL, grosor=5),
                          flecha(C, C + b, color=VERDE, grosor=5),
                          flecha(C, C + cc, color=ROJO, grosor=6),
                          M(r"\vb a", size=30, color=AZUL).move_to(C + a * 1.2),
                          M(r"\vb b", size=30, color=VERDE).move_to(C + b * 1.25),
                          M(r"[\vb a\vb b]", size=30, color=ROJO).move_to(C + cc + UP * 0.3))
        d = always_redraw(dib)
        ejes = VGroup(flecha(C + LEFT * 2.5, C + RIGHT * 2.5, color=TENUE, grosor=2),
                      flecha(C + DOWN * 2.2, C + UP * 2.2, color=TENUE, grosor=2))
        txt = VGroup(
            X(r"Invirtamos los tres ejes: $x\to-x$, $y\to-y$, $z\to-z$.", size=28, ancho=5.3),
            X(r"\textbf{Vectores polares} ($\vb r$, $\vb v$, $\vb F$): sus componentes \emph{cambian de signo}.",
              size=28, ancho=5.3, color=AZUL),
            X(r"\textbf{Seudovectores} ($[\vb a\vb b]$, $\vg\omega$, $\vb M$): \emph{no} cambian, porque los dos "
              r"signos menos se cancelan.", size=28, ancho=5.3, color=ROJO),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.8, 0.7, 0])
        self.decir("Hay una segunda clase de objetos vectoriales, y la prueba para distinguirlos es invertir los tres "
                   "ejes de coordenadas.", FadeIn(ejes), FadeIn(d), FadeIn(txt[0]))
        with self.voz("Los vectores polares, como el desplazamiento, la velocidad o la fuerza, cambian el signo de sus "
                      "componentes. Pero el producto vectorial de dos vectores polares no cambia: los dos signos menos "
                      "se cancelan. Observa cómo se invierten la flecha azul y la verde mientras la roja se queda "
                      "quieta.") as dd:
            self.play(FadeIn(txt[1]), run_time=0.8)
            self.play(sgn.animate.set_value(-1.0), run_time=2.0)
            self.play(FadeIn(txt[2]), run_time=0.8)
            self.play(sgn.animate.set_value(1.0), run_time=1.5)
        d.clear_updaters()
        s = sutileza(r"Un seudovector no apunta «de verdad» a ningún sitio: su sentido depende del convenio de la mano "
                     r"derecha. Por eso $\vg\omega$ y $\vb M$ son \emph{axiales}, y por eso una ley física nunca iguala "
                     r"un vector polar a un seudovector.", ancho=10.5).move_to([0, -3.0, 0])
        self.decir("La consecuencia profunda es que un seudovector no señala de verdad a ningún sitio: su sentido "
                   "depende del convenio de la mano derecha. Por eso una ley física nunca puede igualar un vector "
                   "polar con un seudovector; sería como igualar un objeto con su imagen en el espejo.", FadeIn(s))
        self.limpiar()

        self.titulo("El resultado central: la derivada de un versor")
        O = LEFT * 3.7 + DOWN * 1.9
        R = 3.1
        phi0 = 0.35
        dphi = ValueTracker(0.95)
        arco = Arc(radius=R, start_angle=0, angle=PI / 2 + 0.2, arc_center=O, color=TENUE, stroke_width=2)
        e1 = flecha(O, O + R * np.array([np.cos(phi0), np.sin(phi0), 0]), color=AZUL)
        e2 = always_redraw(lambda: flecha(O, O + R * np.array([np.cos(phi0 + dphi.get_value()),
                                                               np.sin(phi0 + dphi.get_value()), 0]), color=VERDE))
        de = always_redraw(lambda: flecha(e1.get_end(), e2.get_end(), color=ORO, grosor=4))
        ang = always_redraw(lambda: Arc(radius=0.8, start_angle=phi0, angle=dphi.get_value(), arc_center=O, color=TEXTO))
        lang = always_redraw(lambda: M(r"\Delta\varphi", size=26).move_to(
            O + 1.2 * np.array([np.cos(phi0 + dphi.get_value() / 2), np.sin(phi0 + dphi.get_value() / 2), 0])))
        l1 = M(r"\vb e(t)", color=AZUL, size=30).next_to(e1.get_end(), RIGHT, buff=0.1)
        dem1 = VGroup(
            T("Demostración geométrica", size=26, color=VERDE, bold=True),
            X(r"$|\vb e|=1$: sólo puede cambiar la dirección.", size=25, ancho=5.1),
            X(r"Triángulo isósceles de lados $1$: $|\Delta\vb e|=2\sin\frac{\Delta\varphi}{2}\to\Delta\varphi$.",
              size=25, ancho=5.1),
            X(r"Sus ángulos en la base valen $\frac{\pi-\Delta\varphi}{2}\to\frac{\pi}{2}$: $\Delta\vb e\perp\vb e$.",
              size=25, ancho=5.1),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([3.9, 1.45, 0])
        self.decir("Y llegamos al resultado que usaremos durante todo el curso. Un versor tiene módulo uno, así que "
                   "sólo puede cambiar de dirección. Si en un intervalo gira un ángulo delta fi, el versor inicial, el "
                   "final y su diferencia forman un triángulo isósceles de lados unitarios.",
                   Create(arco), GrowArrow(e1), FadeIn(l1), FadeIn(e2), FadeIn(de), FadeIn(ang), FadeIn(lang),
                   FadeIn(dem1[:2]), run_time=2.5)
        self.decir("La base de ese triángulo mide dos seno de delta fi medios, que en el límite tiende a delta fi. Y "
                   "sus ángulos en la base tienden a noventa grados, de modo que delta e se vuelve perpendicular al "
                   "versor.", FadeIn(dem1[2:]), dphi.animate.set_value(0.08), run_time=2.5)
        dem2 = VGroup(
            T("Demostración algebraica", size=26, color=CIAN, bold=True),
            M(r"(\vb e\vb e)=1", size=32),
            M(r"\frac{\dd}{\dd t}(\vb e\vb e)=2(\vb e\dot{\vb e})=0", size=32),
            M(r"\Rightarrow\ \dot{\vb e}\perp\vb e", size=32, color=CIAN),
        ).arrange(DOWN, buff=0.16).move_to([3.9, -1.95, 0])
        self.decir("Hay una segunda demostración, más corta y más general. El producto escalar del versor consigo "
                   "mismo vale uno. Derivando, dos e por e punto es cero, luego la derivada es perpendicular al "
                   "versor. Sin dibujos y sin aproximaciones.", FadeIn(dem2), run_time=2.5)
        for m in (e2, de, ang, lang):
            m.clear_updaters()
        self.limpiar()
        res = resultado(r"\dot{\vb e}=\dot\varphi\,\vb e_\perp", size=64)
        res.move_to([0, 1.5, 0])
        gen = M(r"\vb a=a\,\vb e_a\ \Longrightarrow\ \dot{\vb a}=\underbrace{\dot a\,\vb e_a}_{\text{cambia el módulo}}"
                r"+\underbrace{a\dot\varphi\,\vb e_\perp}_{\text{cambia la dirección}}", size=40)
        gen.move_to([0, -0.5, 0])
        self.decir("Juntando módulo y dirección: la derivada de un versor es fi punto por el versor perpendicular, en "
                   "el sentido del giro.", FadeIn(res))
        self.decir("De aquí sale la regla general: al derivar cualquier vector aparecen dos términos, uno que describe "
                   "el cambio de su módulo y otro que describe el cambio de su dirección. Casi todas las fórmulas de "
                   "este capítulo son casos particulares de ésta.", Write(gen), run_time=2.5)
        self.decir("Guarda bien esta fórmula. La velocidad en polares, la aceleración normal, la fuerza de Coriolis y "
                   "la precesión del giroscopio son, en el fondo, la misma cuenta.",
                   FadeIn(X(r"Velocidad en polares $\cdot$ aceleración normal $\cdot$ fuerza de Coriolis $\cdot$ "
                            r"precesión del giroscopio: todas salen de aquí.", size=28, ancho=11.5).move_to([0, -2.6, 0])))
        self.limpiar()

    # ================================================================== § 3
    def s3(self):
        self.seccion(3, "Velocidad")

        self.titulo("De la secante a la tangente")

        def f(t):
            return np.array([-5.2 + 2.6 * t, -2.4 + 1.7 * t - 0.3 * t * t + 0.5 * np.sin(2 * t), 0])
        O = LEFT * 6.2 + DOWN * 3.1
        tray = curva(f, (0, 4.0), color=TENUE, grosor=3)
        t0 = 1.5
        P = f(t0)
        dt = ValueTracker(1.7)
        orig = Dot(O, color=TEXTO)
        lO = M("O", size=28).next_to(orig, DOWN, buff=0.08)
        r1 = flecha(O, P, color=ORO, grosor=3)
        r2 = always_redraw(lambda: flecha(O, f(t0 + dt.get_value()), color=ROSA, grosor=3))
        Pp = always_redraw(lambda: Dot(f(t0 + dt.get_value()), color=VERDE))
        dr = always_redraw(lambda: flecha(P, f(t0 + dt.get_value()), color=AZUL, grosor=4))
        sec = always_redraw(lambda: Line(P, f(t0 + dt.get_value()), color=AZUL, stroke_width=1.5).scale(7, about_point=P))
        eqs = VGroup(
            M(r"\langle\vb v\rangle=\frac{\Delta\vb r}{\Delta t}", size=36),
            M(r"\vb v=\lim_{\Delta t\to0}\frac{\Delta\vb r}{\Delta t}=\frac{\dd\vb r}{\dd t}=\dot{\vb r}", size=38, color=ORO),
        ).arrange(DOWN, buff=0.4).move_to([3.9, 2.1, 0])
        self.decir("La posición la da el radio vector erre de te. En un intervalo delta te el punto pasa de pe a pe "
                   "prima, y el radio vector se incrementa en delta erre. El cociente es la velocidad media.",
                   Create(tray), FadeIn(orig), FadeIn(lO), GrowArrow(r1), FadeIn(r2), FadeIn(Pp),
                   FadeIn(dr), FadeIn(sec), Write(eqs[0]), run_time=3)
        with self.voz("Al hacer tender delta te a cero, la cuerda gira hasta coincidir con la tangente a la "
                      "trayectoria. El límite es la velocidad instantánea: la derivada del radio vector, siempre "
                      "tangente a la trayectoria y en el sentido del movimiento.") as d:
            self.play(dt.animate.set_value(0.03), run_time=min(4, d * 0.6), rate_func=smooth)
            self.play(Write(eqs[1]))
        for m in (r2, Pp, dr, sec):
            m.clear_updaters()
        d1 = (f(t0 + 1e-3) - f(t0 - 1e-3)) / 2e-3
        vf = flecha(P, P + d1 / np.linalg.norm(d1) * 2.0, color=ROJO)
        mod = VGroup(M(r"\frac{|\Delta\vb r|}{\Delta s}\xrightarrow[\Delta t\to0]{}1", size=34),
                     M(r"v=|\vb v|=\frac{\dd s}{\dd t}", size=40, color=ORO))
        mod.arrange(DOWN, buff=0.3).move_to([3.9, -1.2, 0])
        self.decir("Y como en el límite el módulo del desplazamiento coincide con el camino, el módulo de la "
                   "velocidad —la rapidez— es la derivada del camino respecto al tiempo.",
                   FadeOut(dr), FadeOut(Pp), GrowArrow(vf), FadeIn(mod), run_time=2)
        self.limpiar()

        self.titulo("Dos «velocidades medias» que no son la misma")
        izq = VGroup(M(r"\langle\vb v\rangle=\frac{\Delta\vb r}{\Delta t}", size=40),
                     X(r"vectorial; en un trayecto cerrado \textbf{vale cero}", size=26, ancho=4.3))
        izq.arrange(DOWN, buff=0.3)
        der = VGroup(M(r"\langle v\rangle=\frac{\Delta s}{\Delta t}", size=40),
                     X(r"escalar; nunca es cero si el cuerpo se movió", size=26, ancho=4.3))
        der.arrange(DOWN, buff=0.3)
        self.dos_columnas(izq, der, ("Velocidad media vectorial", "Rapidez media"), (AZUL, VERDE),
                          narr="Antes de seguir, una distinción que se cuela en muchos exámenes. La velocidad media "
                               "vectorial es el desplazamiento dividido por el tiempo; la rapidez media es el camino "
                               "dividido por el tiempo. En un recorrido cerrado la primera es exactamente cero y la "
                               "segunda no.")
        self.limpiar()
        self.problema(
            r"Un coche recorre la ida a $60$ km/h y la vuelta, por el mismo camino, a $40$ km/h. "
            r"¿Cuál es su rapidez media en el viaje completo?",
            [(r"t_1=\frac{L}{v_1},\qquad t_2=\frac{L}{v_2}",
              "Llamemos ele a la distancia de ida. Los tiempos de ida y vuelta son ele sobre uve uno y ele sobre uve dos."),
             (r"\langle v\rangle=\frac{2L}{t_1+t_2}=\frac{2L}{L/v_1+L/v_2}",
              "La rapidez media es el camino total, dos ele, dividido por el tiempo total. La ele se cancela: el "
              "resultado no depende de la distancia."),
             (r"\langle v\rangle=\frac{2v_1v_2}{v_1+v_2}=\frac{2\cdot60\cdot40}{60+40}",
              "Queda la media armónica de las dos rapideces, no la media aritmética.")],
            (r"\langle v\rangle=48\ \text{km/h}\ \ (\ne 50)",
             "Cuarenta y ocho kilómetros por hora, no cincuenta. La razón física es que el coche pasa más tiempo yendo "
             "despacio, así que la velocidad baja pesa más en la media. Y la velocidad media vectorial de este viaje "
             "es exactamente cero, porque vuelve al punto de partida."),
            narr_enunciado="Y ahora un problema breve para fijarlo. Un coche hace la ida a sesenta kilómetros por hora "
                           "y la vuelta, por el mismo camino, a cuarenta. ¿Cuál es su rapidez media?")
        self.limpiar()

        self.titulo("El camino es el área bajo la rapidez")
        ax, g = grafica([0, 6, 1], [0, 4, 1], "t", "v", 6.4, 3.5, centro=LEFT * 3.0 + DOWN * 0.7)
        gr = ax.plot(lambda t: 1 + 0.95 * t - 0.13 * t * t, x_range=[0, 6], color=VERDE)
        area = ax.get_area(gr, x_range=[1, 5], color=VERDE, opacity=0.35)
        ec = VGroup(M(r"\dd s=v\,\dd t", size=38),
                    M(r"s=\int_{t_1}^{t_2}v\,\dd t", size=44, color=VERDE),
                    X(r"Componentes: $v_x=\dot x$, $v_y=\dot y$, $v_z=\dot z$;\\[4pt] $v=\sqrt{v_x^2+v_y^2+v_z^2}$",
                      size=28, ancho=4.8))
        ec.arrange(DOWN, buff=0.4).move_to([4.0, -0.4, 0])
        self.decir("Al revés: si conocemos la rapidez en función del tiempo, el camino es su integral, es decir, el "
                   "área bajo la gráfica de ve de te. Y en coordenadas cartesianas las componentes de la velocidad son "
                   "simplemente las derivadas de las coordenadas.", Create(g), Create(gr), FadeIn(area), FadeIn(ec), run_time=3)
        self.limpiar()

        self.titulo("Velocidad en coordenadas polares")
        O = LEFT * 3.6 + DOWN * 0.9
        ph = ValueTracker(0.3)

        def rad(p):
            return 0.7 + 0.3 * p

        def pos(p):
            return O + rad(p) * np.array([np.cos(p), np.sin(p), 0])
        esp = curva(pos, (0, 4.6), color=TENUE, grosor=2)

        def vectores():
            p = ph.get_value()
            r = rad(p)
            er = np.array([np.cos(p), np.sin(p), 0])
            ep = np.array([-np.sin(p), np.cos(p), 0])
            P = pos(p)
            k = 0.6
            vr = 0.3 * k * er * 2.4
            vt = r * k * ep
            return VGroup(flecha(O, P, color=TENUE, grosor=2.5),
                          flecha(P, P + 0.7 * er, color=ROSA, grosor=2.5),
                          flecha(P, P + 0.7 * ep, color=CIAN, grosor=2.5),
                          flecha(P, P + vr, color=AZUL, grosor=4),
                          flecha(P, P + vt, color=VERDE, grosor=4),
                          flecha(P, P + vr + vt, color=ROJO, grosor=5),
                          Dot(P, color=ORO))
        vecs = always_redraw(vectores)
        pasos = [(r"\vb r=r\,\vb e_r",
                  "En el plano suele convenir usar coordenadas polares. El radio vector es, simplemente, erre por el "
                  "versor radial."),
                 (r"\vb v=\dot r\,\vb e_r+r\,\dot{\vb e}_r",
                  "Derivamos el producto. El segundo término contiene la derivada del versor radial, que ya sabemos "
                  "calcular."),
                 (r"\dot{\vb e}_r=\dot\varphi\,\vb e_\varphi,\qquad \dot{\vb e}_\varphi=-\dot\varphi\,\vb e_r",
                  "Al girar el sistema polar, el versor radial se desplaza hacia el transversal, y el transversal hacia "
                  "menos el radial. Cada derivada vale fi punto por el otro versor."),
                 (r"\vb v=\underbrace{\dot r\,\vb e_r}_{\text{radial}}+\underbrace{r\dot\varphi\,\vb e_\varphi}_{\text{transversal}}",
                  "Resultado: la velocidad tiene una componente radial, erre punto, debida al cambio de distancia, y "
                  "una transversal, erre por fi punto, debida al giro del radio vector.")]
        self.play(Create(esp), FadeIn(vecs), run_time=1.2)
        self.cadena(pasos, size=34, x=3.7, centro_y=-0.2, ancho=6.4)
        ley = X(r"{\color[HTML]{4FC3F7}radial} $+$ {\color[HTML]{81C784}transversal} $=$ {\color[HTML]{FF7043}$\vb v$}",
                size=28).move_to([-3.6, -3.15, 0])
        with self.voz("Observa cómo se reparten mientras el punto recorre la espiral: cuanto más deprisa gira el radio "
                      "vector y más largo es, mayor resulta la componente transversal.") as d:
            self.play(FadeIn(ley), run_time=0.5)
            self.play(ph.animate.set_value(4.4), run_time=max(d - 0.8, 3), rate_func=linear)
        vecs.clear_updaters()
        self.limpiar()
        self.complemento()
        tabla_c = tabla([[r"Cartesianas", r"$\vb v=\dot x\,\vb e_x+\dot y\,\vb e_y+\dot z\,\vb e_z$"],
                         [r"Polares (plano)", r"$\vb v=\dot r\,\vb e_r+r\dot\varphi\,\vb e_\varphi$"],
                         [r"Cilíndricas", r"$\vb v=\dot\rho\,\vb e_\rho+\rho\dot\varphi\,\vb e_\varphi+\dot z\,\vb e_z$"],
                         [r"Esféricas", r"$\vb v=\dot r\,\vb e_r+r\dot\theta\,\vb e_\theta+r\sin\theta\,\dot\varphi\,\vb e_\varphi$"]],
                        cabeceras=["Sistema", "Velocidad"], colores=[ORO, TEXTO], size=30)
        ajustar(tabla_c, ancho=12.0, alto=4.2, centro=np.array([0, 0.2, 0]))
        self.decir("Como complemento, la misma cuenta en los demás sistemas de coordenadas que usarás en el curso. "
                   "Todas salen de derivar los versores correspondientes. El factor seno de theta en esféricas aparece "
                   "porque el radio del paralelo no es erre, sino erre seno de theta.", FadeIn(tabla_c), run_time=2.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 4
    def s4(self):
        self.seccion(4, "Aceleración")
        self.titulo("La descomposición intrínseca")
        pasos = [(r"\vb w=\frac{\dd\vb v}{\dd t}=\dot{\vb v}=\ddot{\vb r}",
                  "La aceleración, que Saveliev denota con la letra doble ve, es la derivada de la velocidad: la "
                  "segunda derivada del radio vector."),
                 (r"\vb v=v\,\vg\tau",
                  "Pero escribamos la velocidad como su módulo por el versor tangente, tau. Ésta es la descomposición "
                  "reveladora."),
                 (r"\vb w=\dot v\,\vg\tau+v\,\dot{\vg\tau}",
                  "Derivamos el producto: dos términos, exactamente como anunciaba la regla general del parágrafo dos."),
                 (r"\dot{\vg\tau}=\dot\varphi\,\vb n,\qquad \dd s=R\,\dd\varphi\ \Rightarrow\ \dot\varphi=\frac{v}{R}",
                  "La derivada del versor tangente es fi punto por la normal, donde fi es el ángulo que gira la "
                  "tangente. Y como el arco recorrido es erre por d fi, fi punto vale ve entre erre."),
                 (r"\vb w=\underbrace{\dot v\,\vg\tau}_{\vb w_\tau}+\underbrace{\frac{v^2}{R}\,\vb n}_{\vb w_n}",
                  "Y aquí está el resultado: la aceleración tiene una componente tangencial, que mide el cambio de "
                  "rapidez, y una componente normal, que mide el cambio de dirección.")]
        self.cadena(pasos, size=38, centro_y=-0.2)
        self.limpiar()
        sig = VGroup(
            marco(VGroup(M(r"\vb w_\tau=\dot v\,\vg\tau", size=38, color=VERDE),
                         X(r"Paralela a $\vb v$. \textbf{Cambia la rapidez}. Nula en el movimiento uniforme.",
                           size=26, ancho=4.4)).arrange(DOWN, buff=0.25), color=VERDE),
            marco(VGroup(M(r"\vb w_n=\frac{v^2}{R}\,\vb n", size=38, color=AZUL),
                         X(r"Perpendicular a $\vb v$, hacia el centro de curvatura. \textbf{Cambia la dirección}. "
                           r"Nula en el movimiento rectilíneo.", size=26, ancho=4.4)).arrange(DOWN, buff=0.25), color=AZUL),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.3, 0])
        self.decir("Vale la pena separar bien sus significados. La tangencial es paralela a la velocidad y cambia sólo "
                   "la rapidez; se anula en el movimiento uniforme. La normal es perpendicular, apunta hacia el centro "
                   "de curvatura y cambia sólo la dirección; se anula en el movimiento rectilíneo.", FadeIn(sig), run_time=2.5)
        tot = M(r"w=\sqrt{w_\tau^2+w_n^2}", size=42, color=ORO).move_to([0, -1.05, 0])
        err = error_frecuente(r"«Si la rapidez es constante, no hay aceleración.» Falso: en el movimiento circular "
                              r"uniforme $w_\tau=0$ pero $w_n=v^2/R\ne0$. La velocidad es un \emph{vector}: cambiar su "
                              r"dirección ya es acelerar.", ancho=10.0)
        err.move_to([0, -2.6, 0])
        self.decir("El módulo total sale por Pitágoras, porque las dos componentes son perpendiculares.", Write(tot))
        self.decir("Y aquí el error más frecuente del capítulo: creer que si la rapidez no cambia no hay aceleración. "
                   "En el movimiento circular uniforme la aceleración tangencial es cero pero la normal no: vale ve "
                   "cuadrado sobre erre. La velocidad es un vector, y cambiar su dirección ya es acelerar.", FadeIn(err))
        self.limpiar()

        self.titulo("Radio de curvatura y circunferencia osculatriz")

        def f(t):
            return np.array([-5.6 + 2.3 * t, -1.0 + 1.45 * np.sin(1.15 * t) - 0.12 * t, 0])
        tray = curva(f, (0, 5), color=TENUE, grosor=3)
        tt = ValueTracker(0.55)

        def dibujo():
            p, tau, n, b, k, _ = frenet(f, tt.get_value())
            R = min(1 / max(k, 1e-6), 4.2)
            c = p + n * R
            return VGroup(Circle(radius=R, color=LILA, stroke_width=2).move_to(c),
                          DashedLine(p, c, color=LILA, stroke_width=2),
                          flecha(p, p + 1.4 * tau, color=VERDE, grosor=4),
                          flecha(p, p + 1.0 * n, color=AZUL, grosor=4),
                          Dot(p, color=ORO))
        dib = always_redraw(dibujo)
        defs = VGroup(M(r"R=\frac{\dd s}{\dd\varphi}", size=38, color=LILA),
                      X(r"Radio de la circunferencia que mejor se ajusta a la curva en ese punto: la "
                        r"\textbf{osculatriz}. Su centro cae del lado hacia el que se curva la trayectoria.",
                        size=26, ancho=4.6))
        defs.arrange(DOWN, buff=0.3).move_to([4.3, 1.55, 0])
        ley = X(r"{\color[HTML]{81C784}$\vg\tau$} \quad {\color[HTML]{4FC3F7}$\vb n$} \quad "
                r"{\color[HTML]{CE93D8}circunferencia osculatriz}", size=27).move_to([0, -3.2, 0])
        self.decir("En cada punto, la curva se confunde con una circunferencia: la circunferencia osculatriz. Su radio "
                   "es el radio de curvatura, igual a de ese sobre de fi, y su centro cae del lado hacia el que se "
                   "curva la trayectoria.", Create(tray), FadeIn(dib), FadeIn(defs), FadeIn(ley), run_time=2.5)
        with self.voz("Mira cómo cambia mientras recorremos la curva. Donde la trayectoria se cierra, el radio es "
                      "pequeño y la aceleración normal es grande. En los tramos casi rectos el radio crece y la "
                      "componente normal se desvanece. En un punto de inflexión el radio se hace infinito y la "
                      "aceleración es puramente tangencial.") as d:
            self.play(tt.animate.set_value(4.55), run_time=max(d - 0.5, 6), rate_func=linear)
        dib.clear_updaters()
        self.limpiar()
        self.complemento()
        form = VGroup(
            X(r"Para una curva $y(x)$ del plano:", size=30),
            M(r"R=\frac{\left(1+y'^2\right)^{3/2}}{|y''|}", size=50, color=ORO),
            X(r"El exponente $3/2$ no es caprichoso: $R$ es una propiedad geométrica y debe ser invariante frente a "
              r"giros del plano. Ésta es la única combinación de $y'$ e $y''$ que lo cumple.", size=27, ancho=10.0),
        ).arrange(DOWN, buff=0.4).move_to([0, 0.4, 0])
        self.decir("Como complemento, la fórmula explícita del radio de curvatura para una curva dada como i griega de "
                   "equis. El exponente tres medios no es caprichoso: el radio de curvatura es una propiedad "
                   "geométrica, no puede depender de cómo orientemos los ejes, y ésta es la única combinación de la "
                   "primera y la segunda derivada que es invariante frente a giros.", FadeIn(form), run_time=3)
        self.fin_complemento()
        self.limpiar()

        self.complemento()
        self.titulo("En el espacio: el triedro móvil")
        c0 = LEFT * 3.3 + DOWN * 0.5
        esc = 1.0

        def hel(t):
            return np.array([1.9 * np.cos(t), 1.9 * np.sin(t), 0.42 * t - 1.5])
        hel_curva = VMobject(color=TENUE, stroke_width=3).set_points_smoothly(
            [P3(hel(t), esc, c0) for t in np.linspace(-1.5, 8.5, 250)])
        th = ValueTracker(0.2)

        def triedro():
            t = th.get_value()
            p, tau, n, b, k, tor = frenet(hel, t)
            return VGroup(flecha3d(p, p + 1.3 * tau, esc, c0, color=VERDE, grosor=5),
                          flecha3d(p, p + 1.3 * n, esc, c0, color=AZUL, grosor=5),
                          flecha3d(p, p + 1.3 * b, esc, c0, color=ROSA, grosor=5),
                          Dot(P3(p, esc, c0), radius=0.08, color=ORO))
        tri = always_redraw(triedro)
        fren = VGroup(
            X(r"{\color[HTML]{81C784}$\vg\tau$} tangente, {\color[HTML]{4FC3F7}$\vb n$} normal, "
              r"{\color[HTML]{F48FB1}$\vb b=[\vg\tau\vb n]$} binormal", size=26, ancho=5.0),
            M(r"\frac{\dd\vg\tau}{\dd s}=\kappa\,\vb n", size=32),
            M(r"\frac{\dd\vb n}{\dd s}=-\kappa\,\vg\tau+\varkappa\,\vb b", size=32),
            M(r"\frac{\dd\vb b}{\dd s}=-\varkappa\,\vb n", size=32),
            X(r"$\kappa=1/R$: \textbf{curvatura} (cuánto se dobla). $\varkappa$: \textbf{torsión} (cuánto se sale del "
              r"plano). Curva plana $\Rightarrow\varkappa=0$.", size=25, ancho=5.0),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([3.9, 0.25, 0])
        self.decir("En tres dimensiones, la tangente y la normal definen el plano osculador, y su producto vectorial "
                   "da un tercer versor, la binormal. Los tres forman el triedro de Frenet, que viaja con el punto.",
                   Create(hel_curva), FadeIn(tri), FadeIn(fren[0]), run_time=2.5)
        with self.voz("Sus derivadas respecto del arco son las fórmulas de Frenet y Serret. Aparecen dos cantidades: "
                      "la curvatura, que es el inverso del radio de curvatura y mide cuánto se dobla la curva, y la "
                      "torsión, que mide cuánto se sale del plano osculador. Una curva plana tiene torsión nula; la "
                      "hélice tiene ambas constantes.") as d:
            self.play(FadeIn(fren[1:]), run_time=1.5)
            self.play(th.animate.set_value(8.0), run_time=max(d - 2, 5), rate_func=linear)
        tri.clear_updaters()
        self.decir("Y un detalle que importa a la física: la aceleración de un punto material nunca tiene componente "
                   "binormal. Siempre vive en el plano osculador, porque es combinación de tau y de ene.",
                   FadeIn(M(r"\vb w=\dot v\,\vg\tau+\frac{v^2}{R}\,\vb n+0\cdot\vb b", size=36, color=ORO).move_to([0, -3.1, 0])))
        self.fin_complemento()
        self.limpiar()

        self.titulo("Aceleración en coordenadas polares")
        pasos = [(r"\vb v=\dot r\,\vb e_r+r\dot\varphi\,\vb e_\varphi", "Partimos de la velocidad en polares."),
                 (r"\vb w=\ddot r\,\vb e_r+\dot r\,\dot{\vb e}_r+(\dot r\dot\varphi+r\ddot\varphi)\,\vb e_\varphi"
                  r"+r\dot\varphi\,\dot{\vb e}_\varphi",
                  "Derivamos término a término, sin olvidar que los dos versores también cambian con el tiempo."),
                 (r"\dot{\vb e}_r=\dot\varphi\,\vb e_\varphi,\qquad \dot{\vb e}_\varphi=-\dot\varphi\,\vb e_r",
                  "Sustituimos las derivadas de los versores."),
                 (r"\vb w=\underbrace{(\ddot r-r\dot\varphi^{\,2})}_{w_r}\vb e_r"
                  r"+\underbrace{(r\ddot\varphi+2\dot r\dot\varphi)}_{w_\varphi}\vb e_\varphi",
                  "Y agrupamos. Aparecen dos términos que no estaban en la velocidad y que conviene mirar con cuidado.")]
        self.cadena(pasos, size=34, centro_y=0.3)
        self.limpiar()
        dos = VGroup(
            marco(VGroup(M(r"-r\dot\varphi^{\,2}", size=42, color=AZUL),
                         X(r"\textbf{Aceleración centrípeta}. Existe aunque $r$ sea constante: es el $-\omega^2R$ del "
                           r"movimiento circular.", size=26, ancho=4.5)).arrange(DOWN, buff=0.25), color=AZUL),
            marco(VGroup(M(r"2\dot r\dot\varphi", size=42, color=ROJO),
                         X(r"\textbf{Término de Coriolis}. Sólo aparece si el punto se acerca o se aleja "
                           r"\emph{mientras} gira. Volverá en el § 34 como una fuerza.", size=26, ancho=4.5)
                         ).arrange(DOWN, buff=0.25), color=ROJO),
        ).arrange(RIGHT, buff=0.5).move_to([0, 1.1, 0])
        self.decir("El primero, menos erre por fi punto al cuadrado, es la aceleración centrípeta: está ahí aunque la "
                   "distancia no cambie. El segundo, dos erre punto fi punto, sólo aparece si el punto se acerca o se "
                   "aleja mientras gira: es el término de Coriolis, que en el capítulo cuatro reaparecerá disfrazado "
                   "de fuerza.", FadeIn(dos), run_time=3)
        s = sutileza(r"Estos términos no son fuerzas ni efectos físicos nuevos: salen de derivar los \emph{versores} "
                     r"de un sistema de coordenadas curvilíneo. Toda la cinemática de Coriolis está ya aquí, antes de "
                     r"hablar de dinámica.", ancho=10.0).move_to([0, -2.2, 0])
        self.decir("Y subraya esto: no son fuerzas ni efectos nuevos. Salen de que los versores polares giran. Toda la "
                   "cinemática de Coriolis está ya aquí, antes de hablar de dinámica.", FadeIn(s))
        self.limpiar()

        self.problema(
            r"Un proyectil se lanza con rapidez $v_0$ formando un ángulo $\alpha$ con la horizontal. Despreciando el "
            r"aire, ¿cuál es el radio de curvatura de su trayectoria en el punto más alto?",
            [(r"\text{En el vértice: }\vb v\ \text{horizontal},\quad v=v_0\cos\alpha",
              "En el punto más alto la velocidad es horizontal y vale uve cero por el coseno de alfa, porque la "
              "componente horizontal no cambia durante el vuelo."),
             (r"\vb w=\vb g\ \text{(vertical)}\ \Rightarrow\ \vb w\perp\vb v\ \Rightarrow\ w_\tau=0,\ \ w_n=g",
              "La aceleración es ge, vertical, y por tanto perpendicular a la velocidad. Luego la componente "
              "tangencial es nula y toda la aceleración es normal: doble ve ene vale ge."),
             (r"w_n=\frac{v^2}{R}\ \Rightarrow\ R=\frac{v^2}{w_n}",
              "Ahora usamos la descomposición intrínseca al revés: despejamos el radio de curvatura."),
             (r"R=\frac{v_0^2\cos^2\alpha}{g}", "Y sustituimos.")],
            (r"R_{\text{vértice}}=\frac{v_0^2\cos^2\alpha}{g}",
             "Fíjate en lo que acabamos de hacer: hemos obtenido una propiedad puramente geométrica de la parábola sin "
             "escribir su ecuación ni derivar dos veces. Sólo con la descomposición de la aceleración. Y un caso "
             "límite para comprobarla: si alfa es noventa grados, el lanzamiento es vertical, el radio se anula y la "
             "trayectoria degenera en una recta recorrida de ida y vuelta."),
            narr_enunciado="Un problema que muestra la potencia de la descomposición intrínseca. Un proyectil se lanza "
                           "con rapidez uve cero y ángulo alfa. Despreciando el aire, ¿cuál es el radio de curvatura "
                           "de su trayectoria en el punto más alto?")
        self.limpiar()

    # ================================================================== § 5
    def s5(self):
        self.seccion(5, "Cinemática del movimiento de rotación")
        self.titulo("La velocidad angular es un seudovector")
        c0 = LEFT * 3.4 + DOWN * 0.7
        e = 1.25
        ang = ValueTracker(0)

        def disco():
            a = ang.get_value()
            pts = [P3([1.7 * np.cos(t), 1.7 * np.sin(t), 0], e, c0) for t in np.linspace(0, 2 * PI, 64)]
            borde = Polygon(*pts, color=AZUL, fill_opacity=0.15, stroke_width=3)
            radio = Line(P3(np.zeros(3), e, c0), P3([1.7 * np.cos(a), 1.7 * np.sin(a), 0], e, c0),
                         color=ORO, stroke_width=4)
            punto = Dot(P3([1.7 * np.cos(a), 1.7 * np.sin(a), 0], e, c0), color=ORO)
            return VGroup(borde, radio, punto)
        d = always_redraw(disco)
        eje = DashedLine(P3([0, 0, -1.4], e, c0), P3(np.zeros(3), e, c0), color=TENUE)
        w = flecha3d(np.zeros(3), [0, 0, 2.2], e, c0, color=ROJO, grosor=6)
        lw = M(r"\dd\vg\varphi,\ \vg\omega", color=ROJO, size=32).next_to(w.get_end(), RIGHT, buff=0.12)
        giro = CurvedArrow(P3([2.0, -0.7, 0], e, c0), P3([0.6, 2.0, 0], e, c0), color=TEXTO, angle=PI / 3)
        texto = VGroup(
            X(r"Los giros \emph{infinitesimales} $\dd\vg\varphi$ sí se suman como vectores (§ 2).", size=28, ancho=5.2),
            X(r"Dirección: a lo largo del eje; sentido: regla del sacacorchos. Es \textbf{axial}.", size=28, ancho=5.2),
            M(r"\vg\omega=\frac{\dd\vg\varphi}{\dd t},\qquad \vg\beta=\frac{\dd\vg\omega}{\dd t}", size=38, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.9, 0.4, 0])
        self.decir("Ya demostramos que los giros infinitesimales sí se suman como vectores. Eso nos autoriza a definir "
                   "el vector velocidad angular como el giro elemental dividido por el tiempo.",
                   FadeIn(d), Create(eje), FadeIn(texto[0]))
        with self.voz("Su dirección es la del eje de rotación y su sentido lo da la regla del sacacorchos. Como ese "
                      "sentido depende de un convenio, omega es un seudovector, igual que el producto vectorial. Su "
                      "derivada es la aceleración angular, beta.") as dd:
            self.play(GrowArrow(w), FadeIn(lw), Create(giro), FadeIn(texto[1]), run_time=1.5)
            self.play(ang.animate.set_value(2 * PI), Write(texto[2]), run_time=min(dd - 1.6, 4), rate_func=linear)
        d.clear_updaters()
        self.limpiar()

        self.titulo("De las magnitudes angulares a las lineales")
        C = LEFT * 3.5 + DOWN * 0.5
        Rr = 2.1
        a = ValueTracker(0.3)
        circ = Circle(radius=Rr, color=TENUE).move_to(C)
        cen = Dot(C, color=TEXTO)

        def dib():
            t = a.get_value()
            u = np.array([np.cos(t), np.sin(t), 0])
            tg = np.array([-np.sin(t), np.cos(t), 0])
            P = C + Rr * u
            return VGroup(Line(C, P, color=TENUE), flecha(P, P + 1.35 * tg, color=VERDE, grosor=4),
                          flecha(P, P - 1.1 * u, color=AZUL, grosor=4), Dot(P, color=ORO))
        dd_ = always_redraw(dib)
        pasos = [(r"\dd s=R\,\dd\varphi",
                  "Un punto a distancia erre del eje recorre un arco igual a erre por el ángulo girado. Es la "
                  "definición misma de radián."),
                 (r"v=\omega R", "Dividiendo por d te obtenemos la relación entre la rapidez y la velocidad angular."),
                 (r"w_\tau=\dot v=\beta R", "Derivando otra vez, la aceleración tangencial es beta por erre."),
                 (r"w_n=\frac{v^2}{R}=\omega^2R",
                  "Y la normal, sustituyendo ve por omega erre, vale omega cuadrado por erre, siempre dirigida hacia "
                  "el eje.")]
        self.play(Create(circ), FadeIn(cen), FadeIn(dd_), run_time=1)
        self.cadena(pasos, size=38, x=3.8, ancho=6.2, centro_y=0.0)
        with self.voz("Observa que la distancia al eje es el único factor de conversión entre el mundo angular y el "
                      "lineal. Todos los puntos del cuerpo comparten omega y beta, pero cada uno tiene su propia "
                      "velocidad y su propia aceleración.") as d:
            self.play(a.animate.set_value(0.3 + 2 * PI), run_time=max(d - 0.3, 3), rate_func=linear)
        dd_.clear_updaters()
        self.limpiar()

        self.titulo("La forma vectorial")
        c0 = LEFT * 3.1 + DOWN * 1.2
        e = 1.15
        h = 1.5
        ang = ValueTracker(0.4)
        Rp = 1.7

        def dib3():
            t = ang.get_value()
            P = np.array([Rp * np.cos(t), Rp * np.sin(t), h])
            v = np.array([-np.sin(t), np.cos(t), 0]) * 1.35
            pts = [P3([Rp * np.cos(s), Rp * np.sin(s), h], e, c0) for s in np.linspace(0, 2 * PI, 64)]
            return VGroup(Polygon(*pts, color=TENUE, stroke_width=2),
                          flecha3d(np.zeros(3), P, e, c0, color=ORO, grosor=4),
                          DashedLine(P3([0, 0, h], e, c0), P3(P, e, c0), color=AZUL, stroke_width=2),
                          flecha3d(P, P + v, e, c0, color=VERDE, grosor=5),
                          Dot(P3(P, e, c0), color=ORO))
        d3 = always_redraw(dib3)
        eje = Line(P3([0, 0, -0.8], e, c0), P3([0, 0, 3.0], e, c0), color=TENUE, stroke_width=2)
        w = flecha3d(np.zeros(3), [0, 0, 1.3], e, c0, color=ROJO, grosor=6)
        lw = M(r"\vg\omega", color=ROJO, size=32).next_to(w.get_end(), LEFT, buff=0.1)
        Od = Dot(P3(np.zeros(3), e, c0), color=TEXTO)
        lO = M("O", size=28).next_to(Od, LEFT, buff=0.08)
        texto = VGroup(
            X(r"Tomamos {\color[HTML]{F2C14E}$\vb r$} desde \emph{cualquier} punto $O$ del eje.", size=27, ancho=5.1),
            M(r"|[\vg\omega\vb r]|=\omega r\sin\theta=\omega R", size=32),
            X(r"El módulo da $\omega R$ y la dirección es tangente a la circunferencia: justo la velocidad.",
              size=27, ancho=5.1),
            M(r"\vb v=[\vg\omega\,\vb r]", size=44, color=ORO),
            M(r"\vb w_\tau=[\vg\beta\,\vb r],\qquad \vb w_n=-\omega^2\vb R", size=32),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([4.0, 0.1, 0])
        self.decir("Todo esto se condensa en una sola fórmula vectorial. Tomemos el radio vector desde cualquier punto "
                   "del eje. El producto vectorial de omega por erre tiene por módulo omega erre seno de theta, que es "
                   "exactamente omega por la distancia al eje.",
                   Create(eje), GrowArrow(w), FadeIn(lw), FadeIn(Od), FadeIn(lO), FadeIn(d3), FadeIn(texto[:2]), run_time=3)
        with self.voz("Y su dirección es tangente a la circunferencia que describe el punto. Por tanto, la velocidad "
                      "es omega vectorial erre. Observa además que el resultado no depende de qué punto del eje "
                      "elijamos: si lo desplazamos a lo largo del eje, lo que añadimos es paralelo a omega y su "
                      "producto vectorial se anula.") as dd:
            self.play(FadeIn(texto[2]), Write(texto[3]), run_time=1.5)
            self.play(ang.animate.set_value(0.4 + 2 * PI), FadeIn(texto[4]), run_time=max(dd - 2, 3), rate_func=linear)
        d3.clear_updaters()
        self.limpiar()

        self.titulo("Rotación uniforme y uniformemente acelerada")
        t = tabla([[r"$v=v_0+wt$", r"$\omega=\omega_0+\beta t$"],
                   [r"$x=x_0+v_0t+\tfrac12wt^2$", r"$\varphi=\varphi_0+\omega_0t+\tfrac12\beta t^2$"],
                   [r"$v^2=v_0^2+2w\,\Delta x$", r"$\omega^2=\omega_0^2+2\beta\,\Delta\varphi$"],
                   [r"", r"$T=\dfrac{2\pi}{\omega}$, \quad $\nu=\dfrac1T=\dfrac{\omega}{2\pi}$"]],
                  cabeceras=["Traslación rectilínea", "Rotación con eje fijo"], colores=[AZUL, VERDE], size=30)
        ajustar(t, ancho=12.0, alto=4.4, centro=np.array([0, -0.1, 0]))
        self.decir("Si beta es constante, las ecuaciones de la rotación son idénticas a las del movimiento rectilíneo "
                   "uniformemente acelerado, cambiando cada magnitud lineal por su análoga angular. No es casualidad: "
                   "en ambos casos estamos integrando dos veces una constante.", FadeIn(t), run_time=3)
        self.decir("El período es el tiempo de una vuelta, dos pi sobre omega, y la frecuencia es su inverso. Cuidado "
                   "con no confundir la frecuencia ni, medida en hercios, con la frecuencia cíclica omega, medida en "
                   "radianes por segundo: difieren en un factor dos pi.")
        self.limpiar()

        self.titulo("La rueda que rueda: velocidades y una sorpresa")
        R = 1.2
        y0 = -1.5
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(UP * (y0 - R))
        xr = ValueTracker(-4.6)

        def rueda():
            xc = xr.get_value()
            c = np.array([xc, y0, 0])
            phi = -(xc + 4.6) / R
            g = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.08, stroke_width=3).move_to(c))
            for k in range(4):
                g.add(Line(c, c + R * rot2([1, 0, 0], phi + k * PI / 2), color=AZUL, stroke_width=1.5))
            g.add(Dot(c + R * rot2([0, -1, 0], phi), radius=0.09, color=ORO))
            return g
        rd = always_redraw(rueda)

        def punto():
            return np.array([xr.get_value(), y0, 0]) + R * rot2([0, -1, 0], -(xr.get_value() + 4.6) / R)
        traza = TracedPath(punto, stroke_color=ORO, stroke_width=3)
        self.decir("Cerramos el capítulo con la rueda que rueda sin deslizar, el ejemplo donde todo lo anterior "
                   "coopera. El punto del borde describe una cicloide.", Create(suelo), FadeIn(rd))
        self.add(traza)
        with self.voz("Se detiene al tocar el suelo y es más rápido en lo alto.") as d:
            self.play(xr.animate.set_value(-4.6 + 2 * PI * R), run_time=max(d, 3.5), rate_func=linear)
        rd.clear_updaters()
        traza.clear_updaters()
        xc = xr.get_value()
        c = np.array([xc, y0, 0])
        P0 = c + DOWN * R
        vel = VGroup()
        for a in (PI / 2, PI / 4, 0, -PI / 4, 3 * PI / 4, PI):
            p = c + R * np.array([np.cos(a), np.sin(a), 0])
            v = rot2(p - P0, -PI / 2) * 0.6
            vel.add(flecha(p, p + v, color=VERDE, grosor=4))
        vc = flecha(c, c + RIGHT * R * 0.6, color=ROJO, grosor=5)
        txt = VGroup(
            X(r"Rodar sin deslizar $\iff$ el punto de contacto tiene velocidad \textbf{nula}.", size=27, ancho=5.0),
            X(r"Tomándolo como origen, $\vb v=[\vg\omega\,\vb r_P]$ para todos los puntos:", size=27, ancho=5.0),
            M(r"v_{\text{contacto}}=0,\ \ v_{\text{centro}}=\omega R,\ \ v_{\text{cima}}=2\omega R", size=27, color=ORO),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.0, 1.75, 0])
        self.decir("Rodar sin deslizar significa que el punto de contacto está, en ese instante, en reposo. Si lo "
                   "tomamos como origen, la velocidad de cualquier punto es omega vectorial su radio vector desde el "
                   "contacto: proporcional a la distancia a ese punto. El centro va a omega erre y la cima al doble.",
                   LaggedStart(*[GrowArrow(v) for v in vel], lag_ratio=0.12), GrowArrow(vc), FadeIn(txt), run_time=3)
        self.limpiar()
        s = sutileza(r"El punto de contacto tiene velocidad \textbf{nula}, pero su \textbf{aceleración no lo es}: "
                     r"vale $\omega^2R$ y apunta hacia el centro. Si también fuera nula, ese punto seguiría en reposo "
                     r"y la rueda no podría girar.\\[6pt] Velocidad cero \textbf{no} implica aceleración cero: son "
                     r"derivadas distintas.", ancho=10.0, size=30)
        s.move_to([0, 0.3, 0])
        self.decir("Y ahora la sorpresa, que es una de las preguntas más traicioneras de este tema. El punto de "
                   "contacto tiene velocidad cero, pero su aceleración no es cero: vale omega cuadrado por erre, "
                   "dirigida hacia el centro. Si también fuese nula, ese punto seguiría en reposo y la rueda no podría "
                   "girar. Velocidad nula no implica aceleración nula: son derivadas distintas.", FadeIn(s))
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo I", [
            ("Marco", [r"Punto material si $\ell_{\text{cuerpo}}\ll\ell_{\text{problema}}$",
                       r"Sólido rígido: 6 grados de libertad",
                       r"$|\Delta\vb r|\le\Delta s$ (igualdad si $\Delta t\to0$)"]),
            ("Vectores", [r"$(\vb a\vb b)=ab\cos\alpha$; \ $|[\vb a\vb b]|=ab\sin\alpha$",
                          r"Polares cambian de signo al invertir los ejes; axiales no",
                          r"$\dot{\vb e}=\dot\varphi\,\vb e_\perp$"]),
            ("Velocidad", [r"$\vb v=\dot{\vb r}$, tangente", r"$v=\dd s/\dd t$, \ $s=\int v\,\dd t$",
                           r"$\vb v=\dot r\,\vb e_r+r\dot\varphi\,\vb e_\varphi$"]),
            ("Aceleración", [r"$\vb w=\dot v\,\vg\tau+\dfrac{v^2}{R}\,\vb n$", r"$R=\dd s/\dd\varphi$",
                             r"$w_r=\ddot r-r\dot\varphi^{\,2}$; \ $w_\varphi=r\ddot\varphi+2\dot r\dot\varphi$"]),
            ("Rotación", [r"$\vg\omega=\dd\vg\varphi/\dd t$, \ $\vg\beta=\dd\vg\omega/\dd t$ (axiales)",
                          r"$v=\omega R$, \ $w_\tau=\beta R$, \ $w_n=\omega^2R$",
                          r"$\vb v=[\vg\omega\vb r]$, \ $T=2\pi/\omega$"]),
            ("No olvidar", [r"Rapidez constante $\ne$ sin aceleración",
                            r"$\langle\vb v\rangle\ne\langle v\rangle$",
                            r"Velocidad nula $\ne$ aceleración nula"]),
        ], ["Recojamos el capítulo entero en un formulario.",
            "El marco: qué idealizamos, y la desigualdad entre desplazamiento y camino. La herramienta: el álgebra "
            "vectorial, con la distinción entre vectores polares y axiales y, sobre todo, la derivada de un versor.",
            "La velocidad es siempre tangente y su módulo es la derivada del camino. La aceleración se parte en una "
            "componente tangencial, que cambia la rapidez, y una normal, que cambia la dirección.",
            "La rotación se describe con dos seudovectores, omega y beta, que se convierten en magnitudes lineales "
            "multiplicando por la distancia al eje, o mediante el producto vectorial.",
            "Y tres advertencias que conviene memorizar: rapidez constante no significa sin aceleración; las dos "
            "velocidades medias son cosas distintas; y velocidad nula no implica aceleración nula."])
        self.cierre("Hemos descrito el movimiento sin preguntar ni una sola vez por sus causas. En el capítulo dos "
                    "haremos esa pregunta, y la cinemática que acabamos de construir se convertirá en el idioma en el "
                    "que escribiremos las leyes de Newton.")
