"""Capítulo I. Cinemática (§ 1 – § 5)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


class Cap01Cinematica(Leccion):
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
            ["Bienvenidos. Este es el capítulo uno del Curso de Física General de Saveliev: "
             "la cinemática, es decir, la descripción del movimiento sin preguntar todavía por sus causas.",
             "Recorreremos los cinco parágrafos del capítulo: el movimiento mecánico, las herramientas "
             "vectoriales, la velocidad, la aceleración y la cinemática de la rotación.",
             "Cuando agreguemos material que no está en el libro, pero que ayuda a entenderlo, "
             "aparecerá la etiqueta Complemento en la esquina superior derecha."])
        self.s1()
        self.s2()
        self.s3()
        self.s4()
        self.s5()
        self.final()

    # ------------------------------------------------------------------ § 1
    def s1(self):
        self.seccion(1, "Movimiento mecánico")
        d = X(r"\textbf{Movimiento mecánico}: variación de la posición de los cuerpos "
              r"(o de sus partes) unos respecto de otros con el transcurso del tiempo.",
              size=34, ancho=12).shift(UP * 2.3)
        self.decir("El movimiento mecánico es la variación de la posición de los cuerpos, o de sus partes, "
                   "unos respecto de otros, con el transcurso del tiempo.", FadeIn(d, shift=UP * 0.2))
        estado = X(r"Estado mecánico $=$ posición $+$ velocidad en cada instante", size=36, color=ORO)
        estado.next_to(d, DOWN, buff=0.5)
        self.decir("Para describirlo hablamos del estado mecánico: la posición y la velocidad de cada "
                   "cuerpo en cada instante.", Write(estado))
        t1 = tarjeta("Cinemática", r"¿Cómo se mueve? Describe el movimiento sin buscar sus causas.", AZUL)
        t2 = tarjeta("Dinámica", r"¿Por qué se mueve así? Estudia las interacciones (fuerzas).", ROJO)
        t3 = tarjeta("Estática", r"Condiciones de equilibrio de los cuerpos.", VERDE)
        g = VGroup(t1, t2, t3).arrange(RIGHT, buff=0.4).next_to(estado, DOWN, buff=0.6)
        self.decir("La mecánica se divide en tres partes. La cinemática describe cómo se mueve un cuerpo; "
                   "la dinámica explica por qué se mueve así, estudiando las fuerzas; y la estática "
                   "trata del equilibrio. En este capítulo solo hacemos cinemática.",
                   LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in g], lag_ratio=0.4), run_time=3)
        self.limpiar()

        # Abstracción: punto material
        tit = T("Modelos: abstraemos según la escala", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        self.decir("Ningún problema físico es absolutamente exacto. Para poder resolverlo, abstraemos "
                   "los rasgos que no importan a la escala que nos interesa.", FadeIn(tit))
        sol = Circle(radius=0.55, color=ORO, fill_color=ORO, fill_opacity=1).move_to(LEFT * 3 + DOWN * 0.4)
        orbita = Circle(radius=2.6, color=TENUE, stroke_width=2).move_to(sol)
        tierra = Dot(orbita.point_at_angle(0), radius=0.09, color=AZUL)
        lt = T("Tierra = punto", size=22, color=AZUL)
        lt.add_updater(lambda m: m.next_to(tierra, RIGHT, buff=0.15))
        datos = X(r"$R_\oplus\approx 6{,}4\cdot10^{3}$ km\\ $d\approx1{,}5\cdot10^{8}$ km\\[4pt]"
                  r"$R_\oplus/d\approx4\cdot10^{-5}$", size=32).move_to(RIGHT * 3.6 + UP * 0.6)
        pm = X(r"\textbf{Punto material}: cuerpo cuyas dimensiones pueden despreciarse "
               r"en las condiciones del problema.", size=28, ancho=5.2, color=AZUL).next_to(datos, DOWN, buff=0.5)
        with self.voz("El primer modelo es el punto material: un cuerpo cuyas dimensiones pueden despreciarse. "
                      "Al estudiar la órbita de la Tierra alrededor del Sol, el radio terrestre es unas "
                      "cuarenta mil veces menor que la distancia al Sol, así que tratamos a la Tierra como un "
                      "punto y no nos preocupa su rotación sobre sí misma.") as dd:
            self.play(FadeIn(sol), Create(orbita), FadeIn(tierra), FadeIn(lt), run_time=1.5)
            self.play(Rotate(tierra, angle=2 * PI / 3, about_point=sol.get_center()),
                      FadeIn(datos), run_time=min(dd - 2, 6), rate_func=linear)
            self.play(FadeIn(pm))
        self.decir("Pero el mismo cuerpo deja de ser un punto si la pregunta cambia: para estudiar el día y la "
                   "noche necesitamos su tamaño y su rotación. El modelo depende del problema, no del cuerpo.",
                   Rotate(tierra, angle=PI / 3, about_point=sol.get_center()), run_time=3, rate_func=linear)
        lt.clear_updaters()
        self.limpiar()

        # Sólido rígido
        tit = T("Sólido rígido: traslación y rotación", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        forma = Polygon([-0.8, -0.5, 0], [0.9, -0.5, 0], [0.9, 0.1, 0], [0.1, 0.1, 0], [0.1, 0.7, 0],
                        [-0.8, 0.7, 0], color=AZUL, fill_opacity=0.35)
        A = Dot([-0.55, 0.45, 0], color=ORO)
        B = Dot([0.65, -0.3, 0], color=ROJO)
        cuerpo = VGroup(forma, A, B).move_to(LEFT * 4.8 + DOWN * 2.3)
        self.decir("El segundo modelo es el sólido rígido: un cuerpo cuyas deformaciones despreciamos, "
                   "de modo que la distancia entre dos cualesquiera de sus puntos no cambia.",
                   FadeIn(tit), FadeIn(cuerpo))
        ta = TracedPath(A.get_center, stroke_color=ORO, stroke_width=3)
        tb = TracedPath(B.get_center, stroke_color=ROJO, stroke_width=3)
        self.add(ta, tb)
        camino = ArcBetweenPoints(cuerpo.get_center(), cuerpo.get_center() + RIGHT * 3.6 + UP * 1.6, angle=-PI / 3)
        lab1 = T("Traslación: todos los puntos describen trayectorias iguales", size=24, color=TEXTO)
        lab1.to_edge(DOWN, buff=0.7)
        with self.voz("En la traslación, cualquier recta trazada en el cuerpo permanece paralela a sí misma. "
                      "Todos los puntos se desplazan igual y describen trayectorias idénticas, como se ve "
                      "con los puntos amarillo y rojo.") as dd:
            self.play(MoveAlongPath(cuerpo, camino), FadeIn(lab1), run_time=min(4, dd))
        ta.clear_updaters()
        tb.clear_updaters()
        eje = Dot(cuerpo.get_center() + RIGHT * 2.9 + DOWN * 0.2, color=TEXTO)
        leje = T("eje", size=22, color=TENUE).next_to(eje, DOWN, buff=0.1)
        ta2 = TracedPath(A.get_center, stroke_color=ORO, stroke_width=3, dissipating_time=None)
        tb2 = TracedPath(B.get_center, stroke_color=ROJO, stroke_width=3)
        self.add(ta2, tb2)
        lab2 = T("Rotación: los puntos describen circunferencias centradas en el eje", size=24)
        lab2.to_edge(DOWN, buff=0.7)
        with self.voz("En la rotación alrededor de un eje, todos los puntos describen circunferencias "
                      "con centro en ese eje. Saveliev muestra que cualquier movimiento de un sólido "
                      "puede descomponerse en estos dos tipos: traslación y rotación.") as dd:
            self.play(FadeIn(eje), FadeIn(leje), ReplacementTransform(lab1, lab2), run_time=0.8)
            self.play(Rotate(cuerpo, angle=-1.4 * PI, about_point=eje.get_center()), run_time=min(4, dd - 1),
                      rate_func=smooth)
        ta2.clear_updaters()
        tb2.clear_updaters()
        self.limpiar()

        # Sistema de referencia
        tit = T("Sistema de referencia", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        c0 = LEFT * 2.6 + DOWN * 1.2
        ejes = ejes3d(1.3, c0, largo=2.4)
        P = np.array([1.2, 1.6, 1.4])
        pp = P3(P, 1.3, c0)
        punto = Dot(pp, color=ORO)
        rr = flecha(P3([0, 0, 0], 1.3, c0), pp, color=ORO)
        lr = M(r"\vb r", color=ORO).next_to(rr.get_center(), LEFT, buff=0.15)
        base = P3([P[0], P[1], 0], 1.3, c0)
        proy = VGroup(DashedLine(pp, base, color=TENUE),
                      DashedLine(base, P3([P[0], 0, 0], 1.3, c0), color=TENUE),
                      DashedLine(base, P3([0, P[1], 0], 1.3, c0), color=TENUE))
        rl = reloj().move_to(c0 + LEFT * 1.4 + UP * 2.4)
        rl2 = reloj().move_to(c0 + RIGHT * 1.9 + UP * 3.0)
        texto = X(r"Sistema de referencia $=$\\ cuerpo de referencia\\ $+$ sistema de coordenadas\\"
                  r" $+$ relojes sincronizados", size=32).move_to(RIGHT * 3.6 + UP * 0.9)
        coords = M(r"\vb r=x\,\vb e_x+y\,\vb e_y+z\,\vb e_z", size=40, color=ORO).next_to(texto, DOWN, buff=0.6)
        with self.voz("Para describir el movimiento necesitamos un sistema de referencia: un cuerpo de "
                      "referencia, un sistema de coordenadas ligado a él, y relojes sincronizados distribuidos "
                      "por todo el espacio, para saber cuándo está cada punto en cada lugar.") as dd:
            self.play(FadeIn(tit), Create(ejes), run_time=1.5)
            self.play(FadeIn(rl), FadeIn(rl2), Write(texto), run_time=2)
            self.play(Rotate(rl[1], -PI, about_point=rl.get_center()),
                      Rotate(rl2[1], -PI, about_point=rl2.get_center()), run_time=1.5)
        self.decir("La posición de un punto se fija con sus tres coordenadas equis, i griega, zeta, "
                   "o con el radio vector erre, que va del origen al punto.",
                   GrowArrow(rr), FadeIn(punto), FadeIn(lr), Create(proy), Write(coords), run_time=2.5)
        self.limpiar()

        # Trayectoria, camino y desplazamiento
        tit = T("Trayectoria, camino recorrido y desplazamiento", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)

        def f(t):
            return np.array([-4.5 + 3 * t, -1.6 + 2.2 * np.sin(1.4 * t) + 0.3 * t, 0])
        curva = ParametricFunction(f, t_range=[0, 3, 0.01], color=TENUE, stroke_width=3)
        p1, p2 = Dot(f(0), color=ORO), Dot(f(3), color=ORO)
        arco = ParametricFunction(f, t_range=[0, 3, 0.01], color=VERDE, stroke_width=6)
        dr = flecha(f(0), f(3), color=AZUL)
        ls = X(r"camino $\Delta s$ (longitud del arco)", size=30, color=VERDE).move_to(RIGHT * 2 + UP * 2)
        ldr = X(r"desplazamiento $\Delta\vb r$ (vector)", size=30, color=AZUL).move_to(RIGHT * 1.2 + DOWN * 1.5)
        self.decir("La línea que describe el punto al moverse es su trayectoria. Según su forma, el "
                   "movimiento es rectilíneo o curvilíneo.", FadeIn(tit), Create(curva), FadeIn(p1), run_time=2.5)
        self.decir("El camino recorrido, delta ese, es la longitud del tramo de trayectoria: un escalar que "
                   "nunca disminuye. El desplazamiento, delta erre, es el vector que une la posición "
                   "inicial con la final.",
                   Create(arco), FadeIn(p2), GrowArrow(dr), FadeIn(ls), FadeIn(ldr), run_time=3)
        nota = X(r"En general $|\Delta\vb r|\le\Delta s$; coinciden sólo en el movimiento rectilíneo "
                 r"sin retroceso, o en el límite de tramos muy pequeños.", size=28, ancho=12, color=TEXTO)
        nota.to_edge(DOWN, buff=0.5)
        self.decir("En general, el módulo del desplazamiento es menor o igual que el camino. Coinciden "
                   "en el movimiento rectilíneo sin retroceso y, muy importante para lo que sigue, "
                   "en el límite de tramos infinitamente pequeños.", FadeIn(nota))
        self.limpiar()

        self.complemento()
        g = X(r"\textbf{Grados de libertad}: número de coordenadas independientes que fijan la posición."
              r"\\[6pt] Punto material libre: 3 \qquad Sólido rígido libre: 6 (3 de traslación $+$ 3 de rotación)",
              size=32, ancho=12).shift(UP * 0.5)
        self.decir("Un concepto útil para todo el curso es el de grados de libertad: el número de coordenadas "
                   "independientes que fijan la posición. Un punto libre tiene tres; un sólido rígido libre, "
                   "seis: tres de traslación y tres de rotación. Saveliev lo retoma en la mecánica del sólido.",
                   FadeIn(g))
        self.fin_complemento()

    # ------------------------------------------------------------------ § 2
    def s2(self):
        self.seccion(2, "Cierta información acerca de los vectores")
        tit = T("Escalares y vectores", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        esc = X(r"\textbf{Escalar}: queda determinado por un número (masa, tiempo, energía).", size=30, ancho=12)
        vec = X(r"\textbf{Vector}: tiene módulo y dirección \emph{y se suma según la regla del paralelogramo} "
                r"(desplazamiento, velocidad, fuerza).", size=30, ancho=12)
        VGroup(esc, vec).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(tit, DOWN, buff=0.4)
        self.decir("Las magnitudes escalares quedan determinadas por un solo número: la masa, el tiempo, la "
                   "energía.", FadeIn(tit), FadeIn(esc))
        self.decir("Un vector tiene módulo y dirección, pero la definición de Saveliev añade algo esencial: "
                   "los vectores se suman según la regla del paralelogramo.", FadeIn(vec))
        O = LEFT * 1.5 + DOWN * 2.6
        a = flecha(O, O + np.array([3.2, 0.6, 0]), color=AZUL)
        b = flecha(O, O + np.array([1.0, 1.9, 0]), color=VERDE)
        a2 = DashedLine(b.get_end(), b.get_end() + np.array([3.2, 0.6, 0]), color=AZUL)
        b2 = DashedLine(a.get_end(), a.get_end() + np.array([1.0, 1.9, 0]), color=VERDE)
        c = flecha(O, O + np.array([4.2, 2.5, 0]), color=ORO)
        la = M(r"\vb a", color=AZUL).next_to(a, DOWN, buff=0.1)
        lb = M(r"\vb b", color=VERDE).next_to(b.get_center(), LEFT, buff=0.15)
        lc = M(r"\vb c=\vb a+\vb b", color=ORO).next_to(c.get_end(), RIGHT, buff=0.15)
        self.decir("Colocamos los dos vectores con origen común, completamos el paralelogramo, y la diagonal "
                   "es la suma. Equivale a poner un vector a continuación del otro. La suma es conmutativa: "
                   "a más be es igual a be más a.",
                   GrowArrow(a), GrowArrow(b), FadeIn(la), FadeIn(lb), run_time=1.5)
        self.play(Create(a2), Create(b2), run_time=1)
        self.play(GrowArrow(c), Write(lc), run_time=1.2)
        self.wait(0.5)
        self.limpiar()

        # Giros finitos no son vectores
        tit = T("Los giros finitos no son vectores", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        self.decir("Esta definición tiene una consecuencia sorprendente. Un giro finito tiene módulo, el "
                   "ángulo, y dirección, la del eje. Sin embargo, no es un vector, porque dos giros "
                   "sucesivos no se componen de forma conmutativa.", FadeIn(tit))
        cl, cr = LEFT * 3.4 + DOWN * 0.6, RIGHT * 3.4 + DOWN * 0.6
        tl = ValueTracker(0)
        tr = ValueTracker(0)

        def orient(t, primero, segundo):
            ang1 = PI / 2 * min(t, 1)
            R = rot(primero, ang1)
            if t > 1:
                R = rot(segundo, PI / 2 * (t - 1)) @ R
            return R
        ex, ez = np.array([1, 0, 0]), np.array([0, 0, 1])
        cubo_l = always_redraw(lambda: cubo(orient(tl.get_value(), ex, ez), cl, 1.6))
        cubo_r = always_redraw(lambda: cubo(orient(tr.get_value(), ez, ex), cr, 1.6))
        ejl = ejes3d(1.0, cl + DOWN * 0.0, largo=1.9)
        ejr = ejes3d(1.0, cr, largo=1.9)
        txl = X(r"1.º $\pi/2$ en torno a $x$\\ 2.º $\pi/2$ en torno a $z$", size=28).next_to(cl, UP, buff=2.1)
        txr = X(r"1.º $\pi/2$ en torno a $z$\\ 2.º $\pi/2$ en torno a $x$", size=28).next_to(cr, UP, buff=2.1)
        self.decir("Tomemos dos cubos idénticos con caras de colores. Al de la izquierda lo giramos noventa "
                   "grados alrededor del eje equis y luego noventa grados alrededor del eje zeta. Al de la "
                   "derecha le aplicamos los mismos giros, pero en orden inverso.",
                   FadeIn(ejl), FadeIn(ejr), FadeIn(cubo_l), FadeIn(cubo_r), FadeIn(txl), FadeIn(txr))
        with self.voz("Observen el resultado: las orientaciones finales son distintas. Si los giros fueran "
                      "vectores, su suma no dependería del orden. Por eso, los giros finitos no son vectores.") as dd:
            self.play(tl.animate.set_value(1), tr.animate.set_value(1), run_time=1.8)
            self.play(tl.animate.set_value(2), tr.animate.set_value(2), run_time=1.8)
        distintos = T("Orientaciones finales distintas", size=26, color=ROJO).to_edge(DOWN, buff=0.4)
        self.decir("En cambio, veremos en el parágrafo cinco que los giros infinitamente pequeños sí se "
                   "suman como vectores.", FadeIn(distintos))
        cubo_l.clear_updaters()
        cubo_r.clear_updaters()
        self.limpiar()

        # Operaciones básicas
        self.lista([
            (r"Resta: $\vb a-\vb b=\vb a+(-\vb b)$; producto por un escalar: $\lambda\vb a$, de módulo $|\lambda|a$.",
             "La resta se define como la suma del opuesto, y el producto por un escalar lambda multiplica el "
             "módulo por el valor absoluto de lambda, invirtiendo el sentido si lambda es negativo."),
            (r"Versor (vector unitario): $\vb e_a=\vb a/a$, de modo que $\vb a=a\,\vb e_a$.",
             "Un versor es un vector de módulo uno. Todo vector es su módulo por el versor de su dirección."),
            (r"Componentes: $\vb a=a_x\vb e_x+a_y\vb e_y+a_z\vb e_z$, \quad $a=\sqrt{a_x^2+a_y^2+a_z^2}$.",
             "Con los versores de los ejes descomponemos cualquier vector en componentes, y el módulo se "
             "obtiene por el teorema de Pitágoras."),
            (r"Producto escalar: $(\vb a\vb b)=ab\cos\alpha=a_xb_x+a_yb_y+a_zb_z$.",
             "El producto escalar, que Saveliev escribe a be entre paréntesis, vale a por be por el coseno del "
             "ángulo entre ellos; en componentes, la suma de productos. Es nulo si los vectores son "
             "perpendiculares, y mide la proyección de un vector sobre el otro."),
        ], titulo="Operaciones con vectores", inicio="Repasemos las operaciones con vectores.")
        self.limpiar()

        # Producto vectorial en 3D
        tit = T("Producto vectorial", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        c0 = LEFT * 3.3 + DOWN * 1.6
        e = 1.25
        va, vb = np.array([2.0, 0.3, 0]), np.array([0.6, 1.9, 0])
        vc = np.cross(va, vb) / 2.2
        par = Polygon(P3([0, 0, 0], e, c0), P3(va, e, c0), P3(va + vb, e, c0), P3(vb, e, c0),
                      fill_color=AZUL, fill_opacity=0.25, stroke_width=0)
        A = flecha(P3([0, 0, 0], e, c0), P3(va, e, c0), color=AZUL)
        B = flecha(P3([0, 0, 0], e, c0), P3(vb, e, c0), color=VERDE)
        C = flecha(P3([0, 0, 0], e, c0), P3(vc, e, c0), color=ORO)
        la = M(r"\vb a", color=AZUL).next_to(A.get_end(), DOWN, buff=0.1)
        lb = M(r"\vb b", color=VERDE).next_to(B.get_end(), RIGHT, buff=0.1)
        lc = M(r"[\vb a\vb b]", color=ORO).next_to(C.get_end(), UP, buff=0.1)
        props = VGroup(
            X(r"$|[\vb a\vb b]|=ab\sin\alpha$ = área del paralelogramo", size=30),
            X(r"Perpendicular a $\vb a$ y a $\vb b$; sentido por la regla del sacacorchos (dextrógira)", size=30, ancho=6.4),
            X(r"$[\vb a\vb b]=-[\vb b\vb a]$", size=30),
            M(r"[\vb a\vb b]=\begin{vmatrix}\vb e_x&\vb e_y&\vb e_z\\ a_x&a_y&a_z\\ b_x&b_y&b_z\end{vmatrix}", size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.decir("El producto vectorial, que Saveliev escribe entre corchetes, a be, es un vector "
                   "perpendicular al plano de los dos factores. Su módulo, a be seno de alfa, es el área "
                   "del paralelogramo que forman.",
                   FadeIn(tit), FadeIn(par), GrowArrow(A), GrowArrow(B), FadeIn(la), FadeIn(lb), FadeIn(props[0]))
        self.decir("Su sentido lo da la regla del sacacorchos: si giramos el primer factor hacia el segundo "
                   "por el camino más corto, el producto avanza como un tornillo de rosca derecha. Por eso "
                   "el producto es anticonmutativo.",
                   GrowArrow(C), FadeIn(lc), FadeIn(props[1]), FadeIn(props[2]), run_time=2.5)
        self.decir("En componentes se calcula como un determinante.", FadeIn(props[3]))
        self.limpiar()

        self.lista([
            (r"\textbf{Vectores polares}: el desplazamiento $\vb r$, la velocidad, la fuerza. Al invertir los ejes "
             r"($x\to-x,\ y\to-y,\ z\to-z$) sus componentes cambian de signo.",
             "Hay que distinguir dos clases de vectores. Los vectores polares, como el desplazamiento o la "
             "fuerza, cambian el signo de sus componentes si invertimos los tres ejes de coordenadas."),
            (r"\textbf{Seudovectores (axiales)}: $[\vb a\vb b]$, la velocidad angular $\vg\omega$, el momento. "
             r"Su sentido depende de un convenio (la regla dextrógira) y sus componentes \emph{no} cambian de signo.",
             "Los seudovectores, o vectores axiales, como el producto vectorial de dos vectores polares, "
             "dependen del convenio de la mano derecha: al invertir los ejes sus componentes no cambian de "
             "signo. Así serán la velocidad angular y el momento angular."),
            (r"Doble producto vectorial: $[\vb a[\vb b\vb c]]=\vb b(\vb a\vb c)-\vb c(\vb a\vb b)$.",
             "Dos identidades útiles: el doble producto vectorial, que se recuerda como be por a ce, "
             "menos ce por a be,"),
            (r"Producto mixto: $(\vb a[\vb b\vb c])$ = volumen del paralelepípedo construido sobre los tres vectores.",
             "y el producto mixto, igual al volumen del paralelepípedo que forman los tres vectores."),
        ], titulo="Vectores polares y seudovectores", inicio="Vectores polares y seudovectores.", size=30)
        self.limpiar()

        # Derivada de un vector
        self.lista([
            (r"$\dfrac{\dd\vb a}{\dd t}=\lim\limits_{\Delta t\to0}\dfrac{\vb a(t+\Delta t)-\vb a(t)}{\Delta t}$",
             "Si un vector cambia con el tiempo, su derivada se define como el límite del incremento del vector "
             "dividido por el incremento del tiempo."),
            (r"$\dfrac{\dd}{\dd t}(f\vb a)=\dot f\vb a+f\dot{\vb a}$, \quad "
             r"$\dfrac{\dd}{\dd t}(\vb a\vb b)=(\dot{\vb a}\vb b)+(\vb a\dot{\vb b})$, \quad "
             r"$\dfrac{\dd}{\dd t}[\vb a\vb b]=[\dot{\vb a}\vb b]+[\vb a\dot{\vb b}]$",
             "Se cumplen las reglas habituales de derivación de productos; en el producto vectorial hay que "
             "respetar el orden de los factores. El punto sobre una letra indica derivada respecto al tiempo."),
        ], titulo="Derivada de un vector", inicio="Derivada de un vector respecto al tiempo.", size=32)
        self.limpiar()

        # Derivada de un versor
        tit = T("Derivada de un versor", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        O = LEFT * 3.2 + DOWN * 1.8
        R = 3.2
        phi0 = 0.35
        dphi = ValueTracker(0.9)
        circ = Arc(radius=R, start_angle=0, angle=PI / 2 + 0.2, arc_center=O, color=TENUE, stroke_width=2)
        e1 = flecha(O, O + R * np.array([np.cos(phi0), np.sin(phi0), 0]), color=AZUL)
        e2 = always_redraw(lambda: flecha(O, O + R * np.array([np.cos(phi0 + dphi.get_value()),
                                                              np.sin(phi0 + dphi.get_value()), 0]), color=VERDE))
        de = always_redraw(lambda: flecha(e1.get_end(), e2.get_end(), color=ORO, grosor=4))
        ang = always_redraw(lambda: Arc(radius=0.8, start_angle=phi0, angle=dphi.get_value(), arc_center=O, color=TEXTO))
        lang = always_redraw(lambda: M(r"\Delta\varphi", size=30).move_to(
            O + 1.15 * np.array([np.cos(phi0 + dphi.get_value() / 2), np.sin(phi0 + dphi.get_value() / 2), 0])))
        l1 = M(r"\vb e(t)", color=AZUL, size=34).next_to(e1.get_end(), RIGHT, buff=0.1)
        l2 = always_redraw(lambda: M(r"\vb e(t+\Delta t)", color=VERDE, size=34).next_to(e2.get_end(), UP, buff=0.1))
        texto = VGroup(
            X(r"$|\vb e|=1$ siempre: sólo cambia su dirección.", size=30),
            X(r"Triángulo isósceles de lados 1: $|\Delta\vb e|=2\sin\frac{\Delta\varphi}{2}\approx\Delta\varphi$", size=30),
            X(r"Si $\Delta t\to0$, $\Delta\vb e$ se hace perpendicular a $\vb e$.", size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + UP * 1.2)
        res = M(r"\dot{\vb e}=\dot\varphi\,\vb e_\perp", size=56, color=ORO).move_to(RIGHT * 3.4 + DOWN * 1.6)
        self.decir("Ahora, un resultado clave que usaremos una y otra vez: la derivada de un versor. Como su "
                   "módulo es siempre uno, el versor sólo puede cambiar de dirección.",
                   FadeIn(tit), Create(circ), GrowArrow(e1), FadeIn(l1), FadeIn(texto[0]))
        self.decir("En un intervalo delta te, gira un ángulo delta fi. El versor inicial, el final y su "
                   "diferencia forman un triángulo isósceles de lados unitarios, así que el módulo de delta e "
                   "es aproximadamente delta fi.",
                   FadeIn(e2), FadeIn(de), FadeIn(ang), FadeIn(lang), FadeIn(l2), FadeIn(texto[1]), run_time=2)
        with self.voz("Al hacer tender delta te a cero, el ángulo se anula y delta e se vuelve perpendicular "
                      "al versor. Dividiendo por delta te: la derivada del versor es fi punto por el versor "
                      "perpendicular, en el sentido del giro.") as dd:
            self.play(dphi.animate.set_value(0.08), FadeIn(texto[2]), run_time=min(3.5, dd * 0.6))
            self.play(Write(res), run_time=1.2)
        self.play(FadeIn(caja(res)))
        self.decir("Con este resultado, cualquier vector a igual a a por e a tiene derivada a punto por e a, "
                   "que describe el cambio de módulo, más a fi punto por e perpendicular, que describe el "
                   "cambio de dirección.",
                   FadeIn(M(r"\dot{\vb a}=\dot a\,\vb e_a+a\dot\varphi\,\vb e_\perp", size=40).next_to(res, DOWN, buff=0.6)))
        for m in (e2, de, ang, lang, l2):
            m.clear_updaters()

    # ------------------------------------------------------------------ § 3
    def s3(self):
        self.seccion(3, "Velocidad")

        def f(t):
            return np.array([-5 + 2.4 * t, -2.2 + 1.6 * t - 0.28 * t * t + 0.5 * np.sin(2 * t), 0])
        O = LEFT * 5.6 + DOWN * 3.2
        curva = ParametricFunction(f, t_range=[0, 4.2, 0.01], color=TENUE, stroke_width=3)
        tt = ValueTracker(0.3)
        punto = always_redraw(lambda: Dot(f(tt.get_value()), color=ORO))
        rv = always_redraw(lambda: flecha(O, f(tt.get_value()), color=ORO, grosor=4))
        lr = always_redraw(lambda: M(r"\vb r(t)", color=ORO, size=34).next_to(rv.get_center(), RIGHT, buff=0.1))
        orig = Dot(O, color=TEXTO)
        lO = M("O", size=30).next_to(orig, DOWN, buff=0.1)
        self.decir("La posición del punto en cada instante la da el radio vector erre de te. Cuando el punto se "
                   "mueve, el extremo de erre recorre la trayectoria.",
                   Create(curva), FadeIn(orig), FadeIn(lO), FadeIn(punto), FadeIn(rv), FadeIn(lr))
        self.play(tt.animate.set_value(1.4), run_time=2)
        for m in (punto, rv, lr):
            m.clear_updaters()

        # secante -> tangente
        t0 = 1.4
        dt = ValueTracker(1.6)
        P = f(t0)
        Pp = always_redraw(lambda: Dot(f(t0 + dt.get_value()), color=VERDE))
        dr = always_redraw(lambda: flecha(P, f(t0 + dt.get_value()), color=AZUL, grosor=4))
        secante = always_redraw(lambda: Line(P, f(t0 + dt.get_value()), color=AZUL, stroke_width=1.5)
                                .scale(6, about_point=P))
        ldr = always_redraw(lambda: M(r"\Delta\vb r", color=AZUL, size=34).next_to(dr.get_center(), UP + LEFT * 0.3, buff=0.08))
        eqs = VGroup(
            M(r"\langle\vb v\rangle=\frac{\Delta\vb r}{\Delta t}", size=40),
            M(r"\vb v=\lim_{\Delta t\to0}\frac{\Delta\vb r}{\Delta t}=\frac{\dd\vb r}{\dd t}=\dot{\vb r}", size=44, color=ORO),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).to_corner(UR, buff=0.8).shift(DOWN * 0.6)
        self.decir("En un intervalo delta te, el punto pasa de P a P prima, y el radio vector se incrementa "
                   "en delta erre. El cociente delta erre entre delta te es la velocidad media.",
                   FadeIn(Pp), FadeIn(dr), FadeIn(ldr), FadeIn(secante), Write(eqs[0]))
        with self.voz("Si hacemos tender delta te a cero, la cuerda gira hasta coincidir con la tangente a la "
                      "trayectoria. El límite es la velocidad instantánea: la derivada del radio vector respecto "
                      "al tiempo, siempre tangente a la trayectoria.") as dd:
            self.play(dt.animate.set_value(0.04), run_time=min(4, dd * 0.6), rate_func=smooth)
            self.play(Write(eqs[1]))
        for m in (Pp, dr, secante, ldr):
            m.clear_updaters()
        d1 = (f(t0 + 1e-3) - f(t0 - 1e-3)) / 2e-3
        vflecha = flecha(P, P + d1 / np.linalg.norm(d1) * 2.0, color=ROJO)
        lv = M(r"\vb v", color=ROJO).next_to(vflecha.get_end(), UP, buff=0.1)
        self.decir("Este es el vector velocidad.", FadeOut(dr), FadeOut(ldr), FadeOut(Pp), GrowArrow(vflecha), FadeIn(lv))
        mod = X(r"$\dfrac{|\Delta\vb r|}{\Delta s}\to1$ \ $\Rightarrow$ \ $v=|\vb v|=\dfrac{\dd s}{\dd t}$",
                size=36).next_to(eqs, DOWN, buff=0.6).align_to(eqs, LEFT)
        self.decir("Además, en el límite el módulo del desplazamiento y el camino recorrido coinciden. Por eso "
                   "el módulo de la velocidad, la rapidez, es la derivada del camino respecto al tiempo: "
                   "de ese sobre de te.", Write(mod))
        self.limpiar()

        # camino como área
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 4, 1], x_length=6.5, y_length=3.6,
                  axis_config={"color": TENUE, "include_tip": True}).move_to(LEFT * 2.8 + DOWN * 0.6)
        lx = M("t", size=32).next_to(ax.x_axis.get_end(), DOWN)
        ly = M("v", size=32).next_to(ax.y_axis.get_end(), LEFT)
        g = ax.plot(lambda t: 1 + 0.9 * t - 0.12 * t * t, x_range=[0, 6], color=VERDE)
        area = ax.get_area(g, x_range=[1, 5], color=VERDE, opacity=0.35)
        ec = M(r"s=\int_{t_1}^{t_2}v\,\dd t", size=48, color=VERDE).move_to(RIGHT * 4 + UP * 0.5)
        ec2 = X(r"Componentes: $v_x=\dot x,\ v_y=\dot y,\ v_z=\dot z$\\[4pt] $v=\sqrt{v_x^2+v_y^2+v_z^2}$",
                size=32).move_to(RIGHT * 4 + DOWN * 1.6)
        self.decir("Al revés, conociendo la rapidez en función del tiempo, el camino recorrido es la integral "
                   "de ve de te: el área bajo la gráfica de la rapidez.",
                   Create(ax), FadeIn(lx), FadeIn(ly), Create(g), run_time=2)
        self.play(FadeIn(area), Write(ec))
        self.decir("En coordenadas cartesianas, las componentes de la velocidad son las derivadas de las "
                   "coordenadas.", FadeIn(ec2))
        self.limpiar()

        # coordenadas polares
        tit = T("Velocidad en coordenadas polares", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        O = LEFT * 3.4 + DOWN * 0.8
        ph = ValueTracker(0.4)

        def pos(p):
            r = 0.8 + 0.35 * p
            return O + r * np.array([np.cos(p), np.sin(p), 0])
        esp = ParametricFunction(pos, t_range=[0, 4.4, 0.01], color=TENUE, stroke_width=2)

        def vectores():
            p = ph.get_value()
            r = 0.8 + 0.35 * p
            er = np.array([np.cos(p), np.sin(p), 0])
            ep = np.array([-np.sin(p), np.cos(p), 0])
            k = 0.6
            P = pos(p)
            g = VGroup(
                flecha(O, P, color=ORO, grosor=3),
                flecha(P, P + 0.35 * k * er * 2, color=AZUL, grosor=4),
                flecha(P, P + r * k * ep, color=VERDE, grosor=4),
                flecha(P, P + 0.35 * k * er * 2 + r * k * ep, color=ROJO, grosor=5),
                Dot(P, color=ORO),
            )
            return g
        vecs = always_redraw(vectores)
        eqs = VGroup(
            M(r"\vb r=r\,\vb e_r", size=42),
            M(r"\vb v=\dot r\,\vb e_r+r\,\dot{\vb e}_r", size=42),
            M(r"\vb v=\underbrace{\dot r\,\vb e_r}_{\text{radial}}+\underbrace{r\dot\varphi\,\vb e_\varphi}_{\text{transversal}}", size=42),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.2)
        leyenda = X(r"{\color[HTML]{4FC3F7}radial} $+$ {\color[HTML]{81C784}transversal} $=$ "
                    r"{\color[HTML]{FF7043}$\vb v$}", size=30).next_to(eqs, DOWN, buff=0.5)
        self.decir("En el plano conviene a menudo usar coordenadas polares. Escribimos el radio vector como "
                   "erre por el versor radial.", FadeIn(tit), Create(esp), FadeIn(vecs), Write(eqs[0]))
        self.decir("Al derivar, aparece la derivada del versor radial, que ya sabemos calcular: es fi punto "
                   "por el versor transversal.", Write(eqs[1]))
        with self.voz("Resulta que la velocidad es la suma de una componente radial, erre punto, debida al "
                      "cambio de distancia, y otra transversal o angular, erre por fi punto, debida al giro del "
                      "radio vector.") as dd:
            self.play(TransformMatchingShapes(eqs[1].copy(), eqs[2]), FadeIn(leyenda), run_time=1.5)
            self.play(ph.animate.set_value(3.9), run_time=min(5, dd - 1.6), rate_func=linear)
        vecs.clear_updaters()

    # ------------------------------------------------------------------ § 4
    def s4(self):
        self.seccion(4, "Aceleración")
        eqs = VGroup(
            M(r"\vb w=\frac{\dd\vb v}{\dd t}=\dot{\vb v}=\ddot{\vb r}", size=48, color=ORO),
            M(r"w_x=\dot v_x=\ddot x,\quad w_y=\ddot y,\quad w_z=\ddot z", size=40),
        ).arrange(DOWN, buff=0.5).shift(UP * 1.5)
        self.decir("La aceleración, que Saveliev denota con la letra doble ve, es la derivada de la velocidad "
                   "respecto al tiempo, es decir, la segunda derivada del radio vector.", Write(eqs[0]))
        self.decir("En componentes cartesianas, cada componente de la aceleración es la segunda derivada de la "
                   "coordenada correspondiente.", FadeIn(eqs[1]))
        pasos = [
            (r"\vb v=v\,\vg\tau", "Pero la descomposición más reveladora es otra. Escribimos la velocidad como "
             "su módulo por el versor tangente, tau."),
            (r"\vb w=\dot v\,\vg\tau+v\,\dot{\vg\tau}", "Derivando el producto obtenemos dos términos: uno con la "
             "derivada del módulo, y otro con la derivada del versor tangente."),
            (r"\dot{\vg\tau}=\dot\varphi\,\vb n=\frac{v}{R}\,\vb n", "Por el resultado del parágrafo dos, tau punto "
             "es fi punto por la normal ene, donde fi es el ángulo que gira la tangente. Como d fi es d ese entre "
             "erre, fi punto vale ve entre erre."),
            (r"\vb w=\underbrace{\dot v\,\vg\tau}_{\vb w_\tau}+\underbrace{\frac{v^2}{R}\,\vb n}_{\vb w_n}",
             "Así llegamos a la descomposición intrínseca: una aceleración tangencial, ve punto por tau, que "
             "cambia la rapidez, y una aceleración normal, ve cuadrado sobre erre por ene, que cambia la "
             "dirección."),
        ]
        self.pasos(pasos, posicion=DOWN * 1.6, size=46)
        self.limpiar()

        # radio de curvatura y circunferencia osculatriz
        tit = T("Radio de curvatura y aceleración normal", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)

        def f(t):
            return np.array([-5.5 + 2.2 * t, -0.9 + 1.5 * np.sin(1.1 * t) - 0.15 * t, 0])
        curva = ParametricFunction(f, t_range=[0, 5, 0.01], color=TENUE, stroke_width=3)
        tt = ValueTracker(0.6)

        def dibujo():
            p, tau, n, R, c = curvatura(f, tt.get_value())
            R = min(R, 4.5)
            c = p + n * R
            g = VGroup(
                Circle(radius=R, color=LILA, stroke_width=2).move_to(c),
                DashedLine(p, c, color=LILA, stroke_width=2),
                flecha(p, p + 1.4 * tau, color=VERDE, grosor=4),
                flecha(p, p + 1.0 * n, color=AZUL, grosor=4),
                Dot(p, color=ORO),
            )
            return g
        dib = always_redraw(dibujo)
        leyenda = VGroup(X(r"{\color[HTML]{81C784}$\vg\tau$}: tangente", size=28),
                         X(r"{\color[HTML]{4FC3F7}$\vb n$}: normal (hacia el centro de curvatura)", size=28),
                         X(r"{\color[HTML]{CE93D8}circunferencia osculatriz}, de radio $R=\dfrac{\dd s}{\dd\varphi}$", size=28)
                         ).arrange(RIGHT, buff=0.6)
        leyenda.scale_to_fit_width(min(leyenda.width, 13)).next_to(tit, DOWN, buff=0.3)
        self.decir("En cada punto, la curva se aproxima por una circunferencia, la circunferencia osculatriz. "
                   "Su radio es el radio de curvatura erre, igual a d ese sobre d fi, y su centro está del lado "
                   "hacia el que se curva la trayectoria.", FadeIn(tit), Create(curva), FadeIn(dib), FadeIn(leyenda))
        with self.voz("Cuando la curva se cierra, el radio es pequeño y la aceleración normal, ve cuadrado sobre "
                      "erre, es grande. En los tramos casi rectos, el radio tiende a infinito y la aceleración "
                      "normal se anula.") as dd:
            self.play(tt.animate.set_value(4.6), run_time=dd, rate_func=linear)
        dib.clear_updaters()
        self.limpiar()

        self.lista([
            (r"$w=\sqrt{w_\tau^2+w_n^2}$, \quad $w_\tau=\dot v=\dfrac{\dd v}{\dd t}$, \quad $w_n=\dfrac{v^2}{R}$",
             "El módulo de la aceleración total se obtiene por Pitágoras con sus dos componentes."),
            (r"Movimiento rectilíneo: $R\to\infty\Rightarrow w_n=0$.",
             "Si el movimiento es rectilíneo, el radio de curvatura es infinito y no hay aceleración normal."),
            (r"Movimiento uniforme ($v$ = const): $w_\tau=0$; la aceleración es puramente normal.",
             "Si la rapidez es constante, no hay aceleración tangencial: en el movimiento circular uniforme "
             "toda la aceleración apunta al centro y vale ve cuadrado sobre erre."),
        ], titulo="Casos particulares", inicio="Veamos los casos particulares.")
        self.limpiar()

        # Complemento: tiro parabólico
        self.complemento()
        tit = T("Ejemplo: movimiento con aceleración constante", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        g = 9.8
        v0, ang = 9.0, np.radians(55)
        vx, vy = v0 * np.cos(ang), v0 * np.sin(ang)
        T_v = 2 * vy / g
        esc = 0.95
        O = LEFT * 5.5 + DOWN * 3

        def r(t):
            return O + esc * np.array([vx * t, vy * t - g * t * t / 2, 0])
        tray = ParametricFunction(r, t_range=[0, T_v, 0.01], color=TENUE, stroke_width=2)
        suelo = Line(O + LEFT * 0.3, O + RIGHT * 10, color=TENUE)
        tt = ValueTracker(0)

        def dib():
            t = tt.get_value()
            p = r(t)
            v = np.array([vx, vy - g * t, 0])
            tau = v / np.linalg.norm(v)
            n = np.array([tau[1], -tau[0], 0])
            gv = np.array([0, -g, 0])
            wt = np.dot(gv, tau) * tau
            wn = np.dot(gv, n) * n
            k = 0.13
            return VGroup(flecha(p, p + v * k, color=VERDE, grosor=4),
                          flecha(p, p + gv * k, color=ROJO, grosor=4),
                          DashedLine(p, p + wt * k, color=ORO, stroke_width=3),
                          DashedLine(p, p + wn * k, color=AZUL, stroke_width=3),
                          Dot(p, color=TEXTO))
        d = always_redraw(dib)
        eqs = VGroup(M(r"\vb w=\vb g=\text{const}", size=38),
                     M(r"\vb v=\vb v_0+\vb g\,t", size=38),
                     M(r"\vb r=\vb r_0+\vb v_0t+\frac{\vb g\,t^2}{2}", size=38)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_corner(UR, buff=0.8).shift(DOWN * 0.8)
        ley = X(r"{\color[HTML]{81C784}$\vb v$} \ {\color[HTML]{FF7043}$\vb g$} \ "
                r"{\color[HTML]{F2C14E}$\vb w_\tau$} \ {\color[HTML]{4FC3F7}$\vb w_n$}", size=30).next_to(eqs, DOWN, buff=0.4)
        self.decir("Un ejemplo, como complemento: un cuerpo lanzado cerca de la superficie terrestre, "
                   "despreciando el aire, tiene aceleración constante ge. Integrando dos veces obtenemos la "
                   "velocidad y la posición, y la trayectoria es una parábola.",
                   FadeIn(tit), Create(suelo), Create(tray), Write(eqs), FadeIn(d), FadeIn(ley), run_time=3)
        with self.voz("La aceleración es siempre la misma, pero su reparto cambia: al subir, la componente "
                      "tangencial frena al cuerpo; en el punto más alto la aceleración es puramente normal; "
                      "al bajar, la componente tangencial lo acelera.") as dd:
            self.play(tt.animate.set_value(T_v / 2), run_time=dd * 0.5, rate_func=linear)
            self.wait(0.8)
            self.play(tt.animate.set_value(T_v * 0.97), run_time=dd * 0.4, rate_func=linear)
        d.clear_updaters()
        self.limpiar()
        self.lista([
            (r"$w_r=\ddot r-r\dot\varphi^{2}$ \quad (radial)",
             "Derivando una vez más la velocidad en polares se obtienen las componentes de la aceleración. "
             "La radial es erre dos puntos menos erre fi punto al cuadrado: el segundo término es la "
             "aceleración centrípeta."),
            (r"$w_\varphi=r\ddot\varphi+2\dot r\dot\varphi$ \quad (transversal)",
             "La transversal es erre fi dos puntos más dos erre punto fi punto. Ese término doble reaparecerá "
             "en la fuerza de Coriolis y en el movimiento en un campo central."),
        ], titulo="Aceleración en coordenadas polares", inicio="Y una fórmula que usaremos más adelante: "
           "la aceleración en coordenadas polares.", size=36)
        self.fin_complemento()

    # ------------------------------------------------------------------ § 5
    def s5(self):
        self.seccion(5, "Cinemática del movimiento de rotación")
        tit = T("Giros infinitesimales: seudovectores", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        c0 = LEFT * 3.2 + DOWN * 0.8
        e = 1.3
        ang = ValueTracker(0)

        def disco():
            a = ang.get_value()
            pts = [P3([1.6 * np.cos(t), 1.6 * np.sin(t), 0], e, c0) for t in np.linspace(0, 2 * PI, 60)]
            borde = Polygon(*pts, color=AZUL, fill_opacity=0.15, stroke_width=3)
            radio = Line(P3([0, 0, 0], e, c0), P3([1.6 * np.cos(a), 1.6 * np.sin(a), 0], e, c0), color=ORO, stroke_width=4)
            punto = Dot(P3([1.6 * np.cos(a), 1.6 * np.sin(a), 0], e, c0), color=ORO)
            return VGroup(borde, radio, punto)
        d = always_redraw(disco)
        eje = DashedLine(P3([0, 0, -1.3], e, c0), P3([0, 0, 0], e, c0), color=TENUE)
        w = flecha(P3([0, 0, 0], e, c0), P3([0, 0, 2.2], e, c0), color=ROJO)
        lw = M(r"\dd\vg\varphi,\ \vg\omega", color=ROJO).next_to(w.get_end(), RIGHT, buff=0.15)
        flechita = CurvedArrow(P3([1.9, -0.6, 0], e, c0), P3([0.6, 1.9, 0], e, c0), color=TEXTO, angle=PI / 3)
        texto = VGroup(
            X(r"Los giros infinitesimales $\dd\vg\varphi$ \emph{sí} conmutan: son vectores (axiales).", size=30, ancho=6.2),
            X(r"Dirección: a lo largo del eje, según la regla del sacacorchos.", size=30, ancho=6.2),
            M(r"\vg\omega=\frac{\dd\vg\varphi}{\dd t},\qquad \vg\beta=\frac{\dd\vg\omega}{\dd t}", size=42, color=ORO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.6 + UP * 0.2)
        self.decir("Volvamos a los giros. Los giros finitos no conmutan, pero los infinitamente pequeños sí: la "
                   "diferencia entre aplicarlos en un orden o en otro es de segundo orden y desaparece en el "
                   "límite. Por eso un giro elemental d fi se representa con un vector.",
                   FadeIn(tit), FadeIn(d), Create(eje), FadeIn(texto[0]))
        with self.voz("Ese vector va a lo largo del eje de giro, con el sentido que da la regla del sacacorchos: "
                      "es un seudovector. Dividiendo por d te obtenemos la velocidad angular omega, y su derivada "
                      "es la aceleración angular, beta.") as dd:
            self.play(GrowArrow(w), FadeIn(lw), Create(flechita), FadeIn(texto[1]), run_time=1.5)
            self.play(ang.animate.set_value(2 * PI), Write(texto[2]), run_time=min(dd - 1.6, 4), rate_func=linear)
        d.clear_updaters()
        self.limpiar()

        self.lista([
            (r"Rotación uniforme: período $T=\dfrac{2\pi}{\omega}$, \ frecuencia $\nu=\dfrac1T=\dfrac{\omega}{2\pi}$, "
             r"\ $\omega=2\pi\nu$.",
             "Si la rotación es uniforme, el período te es el tiempo de una vuelta, dos pi sobre omega, y la "
             "frecuencia ni es el número de vueltas por unidad de tiempo."),
            (r"$\omega$ se mide en rad/s; $\vg\beta$ tiene la dirección de $\vg\omega$ si la rotación se acelera "
             r"y la opuesta si se frena (eje fijo).",
             "La velocidad angular se mide en radianes por segundo. Si el eje es fijo, beta apunta como omega "
             "cuando el giro se acelera y en sentido opuesto cuando se frena."),
        ], titulo="Rotación uniforme y acelerada", inicio="Algunas definiciones.")
        self.limpiar()

        # Relación lineal-angular
        tit = T("Relación entre magnitudes lineales y angulares", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3.4 + DOWN * 0.6
        Rr = 2.3
        a = ValueTracker(0.3)
        circ = Circle(radius=Rr, color=TENUE).move_to(C)

        def dib():
            t = a.get_value()
            u = np.array([np.cos(t), np.sin(t), 0])
            tg = np.array([-np.sin(t), np.cos(t), 0])
            P = C + Rr * u
            return VGroup(Line(C, P, color=TENUE),
                          flecha(P, P + 1.5 * tg, color=VERDE, grosor=4),
                          flecha(P, P - 1.2 * u, color=AZUL, grosor=4),
                          Dot(P, color=ORO))
        dd_ = always_redraw(dib)
        cen = Dot(C, color=TEXTO)
        eqs = VGroup(
            M(r"\dd s=R\,\dd\varphi\ \Rightarrow\ v=\omega R", size=40),
            M(r"w_\tau=\dot v=\beta R", size=40),
            M(r"w_n=\frac{v^2}{R}=\omega^2R", size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.5 + UP * 0.4)
        ley = X(r"{\color[HTML]{81C784}$\vb v$} tangente, \ {\color[HTML]{4FC3F7}$\vb w_n$} hacia el eje",
                size=28).next_to(eqs, DOWN, buff=0.5)
        self.decir("Conectemos la rotación con las magnitudes lineales. Un punto a distancia erre del eje "
                   "recorre un arco d ese igual a erre d fi. Dividiendo por d te: ve es igual a omega erre.",
                   FadeIn(tit), Create(circ), FadeIn(cen), FadeIn(dd_), Write(eqs[0]))
        with self.voz("Derivando otra vez, la aceleración tangencial es beta erre, y la normal, ve cuadrado "
                      "sobre erre, se convierte en omega cuadrado erre, dirigida hacia el eje.") as dd:
            self.play(Write(eqs[1]), Write(eqs[2]), FadeIn(ley), run_time=2)
            self.play(a.animate.set_value(0.3 + 2 * PI), run_time=max(1, dd - 2.2), rate_func=linear)
        dd_.clear_updaters()
        self.limpiar()

        # forma vectorial
        tit = X(r"\textbf{Forma vectorial: }$\vb v=[\vg\omega\,\vb r]$", size=38, color=ORO).to_edge(UP, buff=0.9)
        c0 = LEFT * 3.0 + DOWN * 1.4
        e = 1.25
        h = 1.6
        ang = ValueTracker(0.4)

        def dib3():
            t = ang.get_value()
            P = np.array([1.7 * np.cos(t), 1.7 * np.sin(t), h])
            v = np.array([-np.sin(t), np.cos(t), 0]) * 1.3
            pts = [P3([1.7 * np.cos(s), 1.7 * np.sin(s), h], e, c0) for s in np.linspace(0, 2 * PI, 60)]
            return VGroup(
                Polygon(*pts, color=TENUE, stroke_width=2),
                flecha(P3([0, 0, 0], e, c0), P3(P, e, c0), color=ORO, grosor=4),
                DashedLine(P3([0, 0, h], e, c0), P3(P, e, c0), color=AZUL),
                flecha(P3(P, e, c0), P3(P + v, e, c0), color=VERDE, grosor=4),
                Dot(P3(P, e, c0), color=ORO),
            )
        d3 = always_redraw(dib3)
        eje = Line(P3([0, 0, -0.6], e, c0), P3([0, 0, 2.6], e, c0), color=TENUE)
        w = flecha(P3([0, 0, 0], e, c0), P3([0, 0, 1.2], e, c0), color=ROJO, grosor=6)
        O = Dot(P3([0, 0, 0], e, c0), color=TEXTO)
        lO = M("O", size=30).next_to(O, LEFT, buff=0.1)
        lw = M(r"\vg\omega", color=ROJO).next_to(w.get_end(), LEFT, buff=0.1)
        texto = VGroup(
            X(r"{\color[HTML]{F2C14E}$\vb r$}: desde cualquier punto $O$ del eje", size=30),
            X(r"$|[\vg\omega\vb r]|=\omega r\sin\theta=\omega R$ \ (${\color[HTML]{4FC3F7}R}$: distancia al eje)", size=30),
            X(r"${\color[HTML]{81C784}\vb v}=[\vg\omega\vb r]$ es tangente a la circunferencia", size=30),
            M(r"\vb w_\tau=[\vg\beta\,\vb r],\qquad \vb w_n=-\omega^2\vb R", size=40, color=ORO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.3 + UP * 0.1)
        self.decir("Estas relaciones admiten una forma vectorial compacta. Tomamos el radio vector erre desde "
                   "cualquier punto O del eje. El producto vectorial omega erre tiene módulo omega erre seno de "
                   "theta, que es justamente omega por la distancia al eje.",
                   FadeIn(tit), Create(eje), GrowArrow(w), FadeIn(lw), FadeIn(O), FadeIn(lO), FadeIn(d3),
                   FadeIn(texto[0]), FadeIn(texto[1]), run_time=3)
        with self.voz("Y su dirección es tangente a la circunferencia del punto. Por tanto, la velocidad es el "
                      "producto vectorial de omega por erre. Análogamente, la aceleración tangencial es beta por "
                      "erre, y la normal es menos omega cuadrado por el vector erre mayúscula, que va del eje al "
                      "punto: el signo menos indica que apunta hacia el eje.") as dd:
            self.play(FadeIn(texto[2]), run_time=1)
            self.play(ang.animate.set_value(0.4 + 2 * PI), Write(texto[3]), run_time=max(1, dd - 1.5), rate_func=linear)
        d3.clear_updaters()

    # ------------------------------------------------------------------ cierre
    def final(self):
        self.resumen("Resumen del capítulo I", [
            r"Modelos: punto material y sólido rígido; sistema de referencia $=$ cuerpo $+$ coordenadas $+$ relojes.",
            r"Vectores: se suman por el paralelogramo; los giros finitos no son vectores. $(\vb a\vb b)=ab\cos\alpha$, $|[\vb a\vb b]|=ab\sin\alpha$.",
            r"Derivada de un versor: $\dot{\vb e}=\dot\varphi\,\vb e_\perp$.",
            r"Velocidad: $\vb v=\dot{\vb r}$, tangente; $v=\dd s/\dd t$; en polares $\vb v=\dot r\vb e_r+r\dot\varphi\vb e_\varphi$.",
            r"Aceleración: $\vb w=\dot v\,\vg\tau+\dfrac{v^2}{R}\vb n$, con $R=\dd s/\dd\varphi$.",
            r"Rotación: $\vg\omega=\dd\vg\varphi/\dd t$, $\vg\beta=\dd\vg\omega/\dd t$; $v=\omega R$, $w_\tau=\beta R$, $w_n=\omega^2R$; $\vb v=[\vg\omega\vb r]$.",
        ], ["Resumamos el capítulo uno.",
            "Elegimos modelos según la escala y fijamos un sistema de referencia. Los vectores se suman por la "
            "regla del paralelogramo, y por eso los giros finitos no son vectores.",
            "La derivada de un versor es fi punto por el versor perpendicular: de ahí salen todas las fórmulas "
            "del capítulo.",
            "La velocidad es tangente a la trayectoria; la aceleración tiene una parte tangencial que cambia la "
            "rapidez y una normal que cambia la dirección.",
            "Y en la rotación, omega y beta son seudovectores que se relacionan con las magnitudes lineales "
            "mediante el radio y el producto vectorial."])
        self.cierre("En el próximo capítulo pasaremos de la descripción a las causas: la dinámica del punto "
                    "material y las leyes de Newton.")
