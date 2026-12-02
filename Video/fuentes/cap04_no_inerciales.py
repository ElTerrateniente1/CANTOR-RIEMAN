"""Capítulo IV. Sistemas no inerciales de referencia (§ 32 – § 35). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


class Cap04NoInerciales(LeccionPro):
    CAP = "IV"
    TITULO_CAP = "Sistemas no inerciales de referencia"

    def construct(self):
        self.portada(
            "IV", "Sistemas no inerciales",
            ["§ 32. Fuerzas de inercia", "§ 33. Fuerza centrífuga de inercia", "§ 34. Fuerza de Coriolis",
             "§ 35. Principios de conservación en sistemas no inerciales"],
            ["Capítulo cuatro: los sistemas no inerciales de referencia.",
             "Hasta ahora hemos trabajado siempre desde un sistema inercial, porque es donde valen las leyes de "
             "Newton. Pero casi todos los sistemas que usamos en la práctica —un coche, un tiovivo, la propia "
             "Tierra— no lo son.",
             "La pregunta de este capítulo es: ¿podemos seguir usando la segunda ley en esos sistemas? La respuesta "
             "es que sí, a cambio de añadir unos términos nuevos a los que llamaremos fuerzas de inercia. Y veremos "
             "que esas fuerzas ficticias tienen consecuencias absolutamente reales."])
        self.mapa(
            [("Traslación", [r"$\vb F_{\text{in}}=-m\vb w_0$", "acelerómetro"], AZUL),
             ("Rotación I", [r"$m\omega^2\vb R$", "centrífuga", r"$g$ con la latitud"], VERDE),
             ("Rotación II", [r"$2m[\vb v'\vg\omega]$", "Coriolis", "Foucault, ciclones"], ROJO),
             ("Conservación", [r"$\vb p$, $\vb M$: no", r"$E'$: sí, con $U_{\text{in}}$"], LILA)],
            ["El plan es sencillo.",
             "Primero el caso fácil: un sistema que se traslada con aceleración. Después la rotación, que da lugar a "
             "dos fuerzas distintas: la centrífuga, que actúa sobre todo cuerpo, y la de Coriolis, que sólo actúa "
             "sobre los que se mueven.",
             "Y terminamos preguntándonos qué queda de las leyes de conservación en un sistema que acelera."])
        self.s32()
        self.s33()
        self.s34()
        self.s35()
        self.final()

    # ================================================================== § 32
    def s32(self):
        self.seccion(32, "Fuerzas de inercia")
        self.titulo("El truco algebraico")
        pasos = [(r"\vb r=\vb r_0+\vb r'",
                  "Sea ka un sistema inercial y ka prima otro que se traslada respecto de él, sin girar, con "
                  "aceleración doble ve cero. La posición de una partícula en ka es la del origen de ka prima más su "
                  "posición en ka prima."),
                 (r"\vb w=\vb w_0+\vb w'",
                  "Derivando dos veces, la aceleración en el sistema inercial es la del origen más la aceleración "
                  "relativa."),
                 (r"m\vb w=\vb F\quad\Rightarrow\quad m(\vb w_0+\vb w')=\vb F",
                  "En ka vale la segunda ley, con efe la suma de las fuerzas reales."),
                 (r"m\vb w'=\vb F-m\vb w_0",
                  "Despejamos la aceleración relativa. Y aquí está todo el truco: el término adicional está en el "
                  "segundo miembro, en el mismo sitio donde van las fuerzas."),
                 (r"m\vb w'=\vb F+\vb F_{\text{in}},\qquad \vb F_{\text{in}}\equiv-m\vb w_0",
                  "Si le damos nombre de fuerza, la ecuación recupera exactamente la forma de la segunda ley. A ese "
                  "término lo llamamos fuerza de inercia.")]
        self.cadena(pasos, size=38, centro_y=-0.2)
        self.limpiar()
        self.titulo("Qué clase de objeto es una fuerza de inercia")
        izq = VGroup(T("En qué NO se parece a una fuerza", size=26, color=ROJO, bold=True),
                     vineta(X(r"No la ejerce ningún cuerpo identificable.", size=26, ancho=4.3), color=ROJO),
                     vineta(X(r"\textbf{No tiene reacción}: viola la tercera ley.", size=26, ancho=4.3), color=ROJO),
                     vineta(X(r"Desaparece sin más al cambiar a un sistema inercial.", size=26, ancho=4.3), color=ROJO))
        izq.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        der = VGroup(T("En qué SÍ", size=26, color=VERDE, bold=True),
                     vineta(X(r"Se mide con un dinamómetro: el pasajero \emph{siente} que lo empujan.", size=26, ancho=4.3), color=VERDE),
                     vineta(X(r"Deforma cuerpos y rompe estructuras: sus efectos son reales.", size=26, ancho=4.3), color=VERDE),
                     vineta(X(r"Es \textbf{proporcional a la masa}, igual que la gravedad.", size=26, ancho=4.3), color=VERDE))
        der.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        self.dos_columnas(izq, der, ("", ""), (ROJO, VERDE),
                          narr="Conviene fijar qué clase de objeto es esto. Por un lado, no la ejerce ningún cuerpo, "
                               "no tiene reacción, y desaparece sin más si cambiamos a un sistema inercial. Por otro, "
                               "el pasajero la siente, deforma cuerpos y rompe estructuras. No es una ficción "
                               "matemática inofensiva: dentro de ese sistema es indistinguible de una fuerza "
                               "cualquiera.")
        s = sutileza(r"La última propiedad es la decisiva: $\vb F_{\text{in}}=-m\vb w_0$ es \emph{proporcional a la "
                     r"masa}, exactamente como $\vb P=m\vb g$. Einstein convirtió esa coincidencia en el "
                     r"\textbf{principio de equivalencia} (§ 47): localmente, una fuerza de inercia y la gravedad son "
                     r"\emph{indistinguibles}.", ancho=11.0)
        s.move_to([0, -2.7, 0])
        self.decir("Y fíjate en la última propiedad, que es la más profunda del capítulo. La fuerza de inercia es "
                   "proporcional a la masa, exactamente igual que la fuerza de gravedad. Einstein convirtió esa "
                   "coincidencia en un principio, y de ahí nació la relatividad general. Lo veremos en el parágrafo "
                   "cuarenta y siete.", FadeIn(s))
        self.limpiar()
        self.titulo("El péndulo como acelerómetro")
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 3.1)
        x = ValueTracker(-3.6)
        alfa = ValueTracker(0)
        L = 1.9

        def vagon():
            cx = x.get_value()
            caja_ = Rectangle(width=3.4, height=2.9, color=AZUL, fill_opacity=0.07).move_to([cx, -1.6, 0])
            piv = np.array([cx, -0.2, 0])
            p = piv + L * np.array([-np.sin(alfa.get_value()), -np.cos(alfa.get_value()), 0])
            ruedas = VGroup(Circle(radius=0.17, color=AZUL).move_to([cx - 1.1, -2.93, 0]),
                            Circle(radius=0.17, color=AZUL).move_to([cx + 1.1, -2.93, 0]))
            return VGroup(caja_, ruedas, Line(piv, p, color=TEXTO), Dot(p, radius=0.14, color=ORO),
                          DashedLine(piv, piv + DOWN * L, color=TENUE, stroke_width=1.5))
        vg = always_redraw(vagon)
        w0 = 0.42
        self.decir("Un vagón acelera y de su techo cuelga un péndulo. El hilo se inclina hacia atrás un ángulo alfa y "
                   "se queda ahí, en equilibrio respecto del vagón.", Create(suelo), FadeIn(vg))
        self.play(x.animate.set_value(-0.6), alfa.animate.set_value(np.arctan(w0)), run_time=2.6,
                  rate_func=rate_functions.ease_in_quad)
        vg.clear_updaters()
        cx = -0.6
        piv = np.array([cx, -0.2, 0])
        a = np.arctan(w0)
        p = piv + L * np.array([-np.sin(a), -np.cos(a), 0])
        Tf = flecha(p, p + 1.5 * (piv - p) / L, color=VERDE)
        mg = flecha(p, p + DOWN * 1.25, color=ROJO)
        fin = flecha(p, p + LEFT * 0.56, color=LILA)
        ls = VGroup(M(r"\vb T", size=28, color=VERDE).next_to(Tf.get_end(), RIGHT, buff=0.08),
                    M(r"m\vb g", size=28, color=ROJO).next_to(mg.get_end(), RIGHT, buff=0.08),
                    M(r"-m\vb w_0", size=28, color=LILA).next_to(fin.get_end(), LEFT, buff=0.08))
        eqs = VGroup(
            X(r"\textbf{Desde el andén} ($K$, inercial): sólo hay dos fuerzas, y su resultante \emph{no} es nula: es "
              r"la que acelera el péndulo.", size=27, ancho=5.0),
            M(r"\vb T+m\vb g=m\vb w_0", size=34),
            X(r"\textbf{Desde el vagón} ($K'$): el péndulo está en reposo, así que la resultante \emph{debe} ser "
              r"nula. Hay que añadir $\vb F_{\text{in}}$.", size=27, ancho=5.0),
            M(r"\vb T+m\vb g+\vb F_{\text{in}}=0", size=34),
            M(r"\tan\alpha=\frac{w_0}{g}", size=46, color=ORO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.9, 0.2, 0])
        self.decir("Desde el andén, que es inercial, sólo hay dos fuerzas y su resultante no es nula: es justamente la "
                   "que acelera el péndulo junto con el vagón.", GrowArrow(Tf), GrowArrow(mg), FadeIn(ls[:2]),
                   FadeIn(eqs[:2]), run_time=2.5)
        self.decir("Desde el vagón, el péndulo está quieto, así que la resultante tiene que ser nula. Para que lo sea "
                   "hace falta la tercera fuerza, la de inercia. Las dos descripciones dan el mismo ángulo: la "
                   "tangente de alfa es doble ve cero sobre ge. El péndulo es, literalmente, un acelerómetro.",
                   GrowArrow(fin), FadeIn(ls[2]), FadeIn(eqs[2:]), run_time=3)
        self.limpiar()

    # ================================================================== § 33
    def s33(self):
        self.seccion(33, "Fuerza centrífuga de inercia")
        self.titulo("La misma situación, vista desde dos sistemas")
        C1, C2 = LEFT * 3.6 + DOWN * 0.15, RIGHT * 3.6 + DOWN * 0.15
        R = 1.85
        r = 1.4
        ang = ValueTracker(0)

        def inercial():
            a = ang.get_value()
            disco = Circle(radius=R, color=AZUL, fill_opacity=0.1).move_to(C1)
            marca = Line(C1, C1 + R * rot2([1, 0, 0], a + 1.2), color=AZUL, stroke_width=2)
            p = C1 + r * rot2([1, 0, 0], a)
            return VGroup(disco, marca, Line(C1, p, color=TEXTO), Dot(p, radius=0.15, color=ORO),
                          flecha(p, p + (C1 - p) / r * 0.95, color=VERDE, grosor=4),
                          flecha(p, p + rot2([0, 1, 0], a) * 1.05, color=TENUE, grosor=3))
        i1 = always_redraw(inercial)
        p2 = C2 + RIGHT * r
        rotante = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.1).move_to(C2),
                         Line(C2, C2 + R * rot2([1, 0, 0], 1.2), color=AZUL, stroke_width=2),
                         Line(C2, p2, color=TEXTO), Dot(p2, radius=0.15, color=ORO),
                         flecha(p2, p2 + LEFT * 0.95, color=VERDE, grosor=4),
                         flecha(p2, p2 + RIGHT * 0.95, color=ROJO, grosor=4))
        l1 = X(r"\textbf{Sistema inercial}: la bola gira. La tensión produce la aceleración centrípeta $\omega^2R$. "
               r"No hay nada más.", size=25, ancho=4.8).next_to(C1 + DOWN * R, DOWN, buff=0.22)
        l2 = X(r"\textbf{Sistema del disco}: la bola está \emph{en reposo}. Para que $\sum\vb F=0$ hay que añadir "
               r"$\vb F_{\text{cf}}$.", size=25, ancho=4.8).next_to(C2 + DOWN * R, DOWN, buff=0.22)
        lt = M(r"\vb T", size=28, color=VERDE).next_to(p2 + LEFT * 0.55, UP, buff=0.1)
        lf = M(r"\vb F_{\text{cf}}=m\omega^2\vb R", size=28, color=ROJO).next_to(p2 + RIGHT * 0.95, UP, buff=0.1)
        self.decir("Una bola atada con un hilo al centro de un disco que gira. Desde un sistema inercial no hay "
                   "misterio: la tensión del hilo produce la aceleración centrípeta, y eso es todo. No existe ninguna "
                   "fuerza centrífuga.", FadeIn(i1), FadeIn(l1))
        self.play(ang.animate.set_value(2 * PI), run_time=4, rate_func=linear)
        self.decir("Pero desde el sistema del disco la bola está quieta, y sin embargo el hilo tira de ella. Para que "
                   "la suma de fuerzas sea cero hay que añadir una fuerza dirigida hacia afuera: la fuerza centrífuga "
                   "de inercia, eme omega cuadrado por el vector que va del eje al cuerpo.",
                   FadeIn(rotante), FadeIn(l2), FadeIn(lt), FadeIn(lf), ang.animate.set_value(4 * PI), run_time=4)
        i1.clear_updaters()
        self.limpiar()
        err = error_frecuente(r"«La fuerza centrífuga tira del cuerpo hacia afuera y lo lanza.» En un sistema inercial "
                              r"\textbf{no existe}. Lo que ocurre al soltar el hilo es que la bola sigue \emph{recta}, "
                              r"por la primera ley. Lo que sí es real y hacia afuera es la fuerza que la bola ejerce "
                              r"\emph{sobre el hilo}: ésa es la reacción a la tensión, no una fuerza de inercia.",
                              ancho=11.0)
        err.move_to([0, 1.3, 0])
        prop = VGroup(
            vineta(X(r"Actúa sobre \textbf{todo} cuerpo del sistema giratorio, esté en reposo o en movimiento.", size=27, ancho=10.5), color=ORO),
            vineta(X(r"Es radial, hacia afuera, y vale $m\omega^2R$ con $R$ la \emph{distancia al eje} (no al origen).", size=27, ancho=10.5), color=ORO),
            vineta(X(r"Es \textbf{conservativa}: $U_{\text{cf}}=-\dfrac{m\omega^2R^2}{2}$ (lo usaremos en el § 35).", size=27, ancho=10.5), color=ORO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0, -1.9, 0])
        self.decir("Y aquí el error más extendido de toda la mecánica. En un sistema inercial la fuerza centrífuga no "
                   "existe. Cuando se rompe el hilo, la bola no sale despedida hacia afuera: sale recta, por la "
                   "primera ley. Lo que sí es real y apunta hacia afuera es la fuerza que la bola ejerce sobre el "
                   "hilo, que es la reacción a la tensión, y no tiene nada que ver con una fuerza de inercia.",
                   FadeIn(err), run_time=4)
        self.decir("Tres propiedades que conviene retener: actúa sobre todo cuerpo del sistema giratorio, depende de "
                   "la distancia al eje y no al origen, y es conservativa, cosa que aprovecharemos al final del "
                   "capítulo.", FadeIn(prop), run_time=2.5)
        self.limpiar()
        self.titulo("La Tierra: por qué g depende de la latitud")
        C = LEFT * 3.3 + DOWN * 0.8
        Rt = 2.2
        tierra = Circle(radius=Rt, color=AZUL, fill_opacity=0.15).move_to(C)
        eje = DashedLine(C + DOWN * (Rt + 0.7), C + UP * (Rt + 0.7), color=TENUE)
        w = flecha(C + UP * (Rt + 0.25), C + UP * (Rt + 1.05), color=ROJO, grosor=4)
        lw = M(r"\vg\omega", size=30, color=ROJO).next_to(w, RIGHT, buff=0.1)
        phi = np.radians(42)
        P = C + Rt * np.array([np.cos(phi), np.sin(phi), 0])
        ecuador = DashedLine(C + LEFT * Rt, C + RIGHT * Rt, color=TENUE)
        rad = Line(C, P, color=TENUE)
        la = M(r"\varphi", size=28).move_to(C + 0.75 * np.array([np.cos(phi / 2), np.sin(phi / 2), 0]))
        perp = DashedLine(P, np.array([C[0], P[1], 0]), color=LILA, stroke_width=2)
        lR = M("R=R_\\oplus\\cos\\varphi", size=24, color=LILA).next_to(perp, UP, buff=0.06)
        fg = flecha(P, P + (C - P) / Rt * 1.9, color=VERDE)
        fc = flecha(P, P + RIGHT * 0.8, color=LILA)
        res = flecha(P, P + (C - P) / Rt * 1.9 + RIGHT * 0.8, color=ORO)
        ls = VGroup(X(r"{\color[HTML]{81C784}atracción gravitatoria} (hacia el centro)", size=25, ancho=5.0),
                    X(r"{\color[HTML]{CE93D8}centrífuga $m\omega^2R_\oplus\cos\varphi$} (perpendicular al eje; "
                      r"exagerada en el dibujo)", size=25, ancho=5.0),
                    X(r"{\color[HTML]{F2C14E}resultante $=\vb P=m\vb g$}: lo que llamamos \emph{fuerza de gravedad}",
                      size=25, ancho=5.0)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.9, 1.9, 0])
        self.decir("La Tierra gira, así que un laboratorio terrestre no es inercial y hay que incluir la fuerza "
                   "centrífuga. Sobre un cuerpo en reposo a latitud fi actúan la atracción gravitatoria, dirigida casi "
                   "al centro, y la centrífuga, perpendicular al eje y de módulo eme omega cuadrado por el radio "
                   "terrestre por el coseno de la latitud.",
                   FadeIn(tierra), Create(eje), Create(ecuador), GrowArrow(w), FadeIn(lw), Create(rad), FadeIn(la),
                   Create(perp), FadeIn(lR), GrowArrow(fg), GrowArrow(fc), FadeIn(ls[:2]), run_time=4)
        self.decir("Su resultante es lo que llamamos fuerza de gravedad, eme ge. Por eso ge no apunta exactamente al "
                   "centro de la Tierra salvo en los polos y en el ecuador, y por eso una plomada se desvía unos "
                   "minutos de arco.", GrowArrow(res), FadeIn(ls[2]), run_time=2.5)
        datos = tabla([[r"Polo", r"$\varphi=90^\circ$", r"$0$", r"$9{,}832$"],
                       [r"Latitud $45^\circ$", r"$\varphi=45^\circ$", r"$1{,}7\cdot10^{-2}$", r"$9{,}806$"],
                       [r"Ecuador", r"$\varphi=0$", r"$3{,}4\cdot10^{-2}$", r"$9{,}780$"]],
                      cabeceras=["Lugar", "", r"$\omega^2R$ (m/s$^2$)", r"$g$ (m/s$^2$)"],
                      colores=[ORO, TENUE, LILA, VERDE], size=26)
        ajustar(datos, ancho=5.6, alto=2.2, centro=np.array([3.9, -1.9, 0]))
        self.decir("Con números: la aceleración centrífuga vale cero en el polo y tres coma cuatro centésimas en el "
                   "ecuador. Eso explica buena parte de la variación de ge, de nueve coma ocho tres dos a nueve coma "
                   "siete ocho. El resto lo aporta el achatamiento de la Tierra, que a su vez es consecuencia de la "
                   "misma rotación.", FadeIn(datos), run_time=3.5)
        self.limpiar()

    # ================================================================== § 34
    def s34(self):
        self.seccion(34, "Fuerza de Coriolis")
        self.titulo("Primero, el fenómeno")
        C1, C2 = LEFT * 3.6 + DOWN * 0.1, RIGHT * 3.6 + DOWN * 0.1
        R = 2.05
        om = 0.95
        v = 0.78
        t = ValueTracker(0)
        tmax = R / v * 0.97

        def p_in(tt):
            return C1 + np.array([v * tt, 0, 0])

        def p_rot(tt):
            return C2 + rot2(np.array([v * tt, 0, 0]), -om * tt)

        def disco(c, a):
            g = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.08).move_to(c))
            for k in range(4):
                g.add(Line(c, c + R * rot2([1, 0, 0], a + k * PI / 2), color=AZUL, stroke_width=1.5))
            return g
        d1 = always_redraw(lambda: disco(C1, om * t.get_value()))
        d2 = disco(C2, 0)
        b1 = always_redraw(lambda: Dot(p_in(t.get_value()), radius=0.12, color=ORO))
        b2 = always_redraw(lambda: Dot(p_rot(t.get_value()), radius=0.12, color=ORO))
        tr1 = TracedPath(lambda: p_in(t.get_value()), stroke_color=ORO, stroke_width=3)
        tr2 = TracedPath(lambda: p_rot(t.get_value()), stroke_color=ORO, stroke_width=3)
        l1 = X(r"\textbf{Sistema inercial}: sin fuerzas, línea \emph{recta}.", size=25, ancho=4.8).next_to(C1 + DOWN * R, DOWN, buff=0.25)
        l2 = X(r"\textbf{Sistema del disco}: la trayectoria \emph{se curva} hacia la derecha.", size=25, ancho=4.8).next_to(C2 + DOWN * R, DOWN, buff=0.25)
        self.decir("Lancemos una bola, sin rozamiento, desde el centro de un disco que gira en sentido antihorario. "
                   "Compara las dos ventanas: a la izquierda el disco gira y la bola va recta; a la derecha vemos lo "
                   "mismo desde el disco.", FadeIn(d1), FadeIn(d2), FadeIn(b1), FadeIn(b2), FadeIn(l1), FadeIn(l2))
        self.add(tr1, tr2)
        with self.voz("Desde el sistema inercial la bola no sufre ninguna fuerza y avanza en línea recta, como debe "
                      "ser. Pero desde el disco su trayectoria se curva hacia la derecha del movimiento. Como en ese "
                      "sistema queremos seguir usando la segunda ley, hace falta inventar una fuerza que produzca esa "
                      "curvatura. Y fíjate en lo esencial: esta fuerza sólo aparece cuando el cuerpo se mueve respecto "
                      "del sistema giratorio. Con la bola quieta no habría nada que explicar.") as d:
            self.play(t.animate.set_value(tmax), run_time=min(d, 9), rate_func=linear)
        for m in (d1, b1, b2, tr1, tr2):
            m.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("Ahora, la deducción general")
        pasos = [(r"\left(\frac{\dd\vb A}{\dd t}\right)_{\!\text{fijo}}=\left(\frac{\dd\vb A}{\dd t}\right)_{\!\text{rot}}+[\vg\omega\,\vb A]",
                  "Todo sale de una sola identidad. Para cualquier vector a, su derivada vista desde el sistema fijo es "
                  "la derivada vista desde el sistema que gira, más omega vectorial a. El primer término recoge el "
                  "cambio del vector; el segundo, el giro de los ejes. Es exactamente el resultado del capítulo uno "
                  "sobre la derivada de un versor, escrito en general."),
                 (r"\vb v=\vb v'+[\vg\omega\,\vb r]",
                  "Apliquémosla al radio vector: la velocidad en el sistema fijo es la relativa más la de arrastre."),
                 (r"\vb w=\left(\frac{\dd\vb v}{\dd t}\right)_{\!\text{rot}}+[\vg\omega\,\vb v]",
                  "Y ahora apliquémosla otra vez, al vector velocidad."),
                 (r"\vb w=\vb w'+2[\vg\omega\,\vb v']+[\vg\omega[\vg\omega\,\vb r]]",
                  "Sustituyendo y agrupando, con omega constante, aparecen tres términos. El factor dos del segundo no "
                  "es un capricho: surge de que la identidad se aplica dos veces, una a la posición y otra a la "
                  "velocidad."),
                 (r"m\vb w'=\vb F+2m[\vb v'\,\vg\omega]+m\omega^2\vb R",
                  "Despejando la aceleración relativa y pasando los términos al lado de las fuerzas, obtenemos las dos "
                  "fuerzas de inercia de un sistema giratorio: la de Coriolis y la centrífuga.")]
        self.cadena(pasos, size=32, centro_y=-0.1)
        self.fin_complemento()
        self.limpiar()
        self.titulo("Propiedades de la fuerza de Coriolis")
        res = resultado(r"\vb F_{\text{cor}}=2m\,[\vb v'\,\vg\omega]", size=54)
        res.move_to([0, 2.1, 0])
        props = VGroup(
            vineta(X(r"\textbf{Sólo actúa sobre cuerpos en movimiento} respecto del sistema giratorio: si $\vb v'=0$, "
                     r"se anula.", size=28, ancho=10.5), color=ROJO),
            vineta(X(r"Es \textbf{perpendicular a $\vb v'$}: \emph{no hace trabajo}, no cambia la rapidez. Sólo curva "
                     r"la trayectoria.", size=28, ancho=10.5), color=ROJO),
            vineta(X(r"Se anula también si $\vb v'\parallel\vg\omega$: un cuerpo que se mueve paralelo al eje no la "
                     r"siente.", size=28, ancho=10.5), color=ROJO),
            vineta(X(r"En el hemisferio norte desvía siempre \textbf{hacia la derecha} del movimiento; en el sur, "
                     r"hacia la izquierda.", size=28, ancho=10.5), color=ROJO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([0, -0.9, 0])
        self.decir("Ésta es la fuerza de Coriolis. Sus propiedades se leen directamente del producto vectorial.", FadeIn(res))
        self.decir("Sólo actúa sobre cuerpos que se mueven respecto del sistema giratorio. Es perpendicular a la "
                   "velocidad relativa, así que no hace trabajo: no acelera ni frena, sólo curva. Se anula si el "
                   "movimiento es paralelo al eje. Y en el hemisferio norte desvía siempre hacia la derecha del "
                   "movimiento.", FadeIn(props), run_time=4)
        self.limpiar()
        self.titulo("Efectos observables en la Tierra")
        pts = [(r"\textbf{Ciclones}: el aire que converge hacia un centro de baja presión se desvía a la derecha "
                r"(hemisferio norte) y acaba girando en sentido \emph{antihorario}. En el sur, al revés.",
                "El efecto más visible es el de los ciclones. El aire converge hacia una zona de baja presión, se "
                "desvía a la derecha, y acaba girando en sentido antihorario en el hemisferio norte. En el sur, al "
                "revés. Las fotos de satélite lo muestran todos los días."),
               (r"\textbf{Ley de Baer}: en el hemisferio norte los ríos erosionan más su orilla \emph{derecha}.",
                "A escalas grandes, los ríos del hemisferio norte socavan más su orilla derecha. Es la ley de Baer, "
                "observada en los grandes ríos rusos antes de que se entendiera su causa."),
               (r"\textbf{Caída libre}: un cuerpo que cae se desvía hacia el \textbf{este}.",
                "Un cuerpo que cae libremente no llega exactamente al pie de la vertical: se desvía hacia el este. "
                "Ahora lo calcularemos."),
               (r"\emph{Matiz honesto}: en un lavabo el número de Rossby $U/(fL)$ vale $\sim10^2$–$10^4$; la inercia "
                r"residual domina sobre Coriolis en ese factor. El sentido del remolino \textbf{no} lo decide Coriolis.",
                "Y un matiz que conviene decir en voz alta, porque es un mito muy extendido. En un lavabo, el número "
                "de Rossby —el cociente entre la inercia del agua y la fuerza de Coriolis— vale entre cien y diez mil: "
                "las corrientes residuales y la forma del recipiente dominan por varios órdenes de magnitud. El "
                "sentido del remolino no lo decide la rotación terrestre. Sólo en experimentos muy cuidados, con "
                "recipientes simétricos y el agua en reposo durante un día entero, se ha conseguido observar.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.4)
        self.limpiar()
        self.problema(
            r"Un cuerpo cae desde $h=100$ m a la latitud $\varphi=45^\circ$. ¿Cuánto se desvía hacia el este?",
            [(r"\text{Ejes locales: }x\ \text{este},\ y\ \text{norte},\ z\ \text{arriba};\quad "
              r"\vg\omega=\omega(0,\cos\varphi,\sin\varphi)",
              "Elegimos ejes locales: equis hacia el este, i griega hacia el norte, zeta hacia arriba. En esos ejes, "
              "el vector rotación terrestre tiene componente norte y componente vertical."),
             (r"\vb v'\approx(0,0,-gt)\ \Rightarrow\ \vb F_{\text{cor}}/m=2[\vb v'\vg\omega]=(2\omega g t\cos\varphi,\,0,\,0)",
              "En primera aproximación la velocidad es la de caída libre, vertical hacia abajo. El producto vectorial "
              "da una componente que apunta exactamente hacia el este."),
             (r"\ddot x=2\omega g\cos\varphi\;t\ \Rightarrow\ x=\tfrac13\,\omega g\cos\varphi\;t^3",
              "Integrando dos veces con condiciones iniciales nulas, el desplazamiento hacia el este crece con el cubo "
              "del tiempo."),
             (r"t=\sqrt{2h/g}=4{,}52\ \text{s};\quad \omega=7{,}29\cdot10^{-5}\ \text{s}^{-1}",
              "El tiempo de caída es la raíz de dos hache sobre ge: cuatro coma cinco segundos. Y la velocidad angular "
              "de la Tierra es siete coma tres por diez a la menos cinco radianes por segundo, usando el día sidéreo.")],
            (r"x\approx1{,}6\ \text{cm hacia el este}",
             "Un centímetro y medio: pequeño, pero perfectamente medible, y se ha medido en pozos de mina. Observa de "
             "paso por qué hacia el este: el cuerpo, al estar más alto, tiene más velocidad de arrastre hacia el este "
             "que el suelo, y conserva ese exceso mientras cae."),
            narr_enunciado="Calculemos uno de estos efectos. Un cuerpo cae desde cien metros a cuarenta y cinco grados "
                           "de latitud. ¿Cuánto se desvía hacia el este?")
        self.limpiar()
        self.titulo("El péndulo de Foucault")
        C = LEFT * 3.2 + DOWN * 0.6
        R = 2.5
        t = ValueTracker(0)
        piso = Circle(radius=R, color=TENUE).move_to(C)
        marcas = VGroup(*[Line(C + R * 0.92 * rot2([1, 0, 0], k * PI / 6), C + R * rot2([1, 0, 0], k * PI / 6),
                               color=TENUE) for k in range(12)])
        Om = 0.26

        def bob():
            tt = t.get_value()
            return C + 2.25 * np.cos(4.2 * tt) * rot2([1, 0, 0], -Om * tt)
        b = always_redraw(lambda: Dot(bob(), radius=0.1, color=ORO))
        tr = TracedPath(bob, stroke_color=ORO, stroke_width=1.5, dissipating_time=3.0)
        texto = VGroup(
            X(r"Visto desde las estrellas, el plano de oscilación \emph{no gira}: no hay momento que lo haga girar.",
              size=27, ancho=5.0),
            X(r"Pero el suelo gira debajo. Para el observador terrestre, es el \textbf{plano} el que gira, y lo hace "
              r"en sentido horario (hemisferio norte).", size=27, ancho=5.0),
            M(r"\Omega_{\text{prec}}=\omega\sin\varphi", size=38, color=ORO),
            X(r"Polo: una vuelta en 24 h. \ Latitud $45^\circ$: 33,9 h. \ París ($48{,}9^\circ$): 31,8 h. \ "
              r"Ecuador: \textbf{no gira}.", size=27, ancho=5.0),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.9, 0.2, 0])
        self.decir("Y el experimento más elegante: el péndulo que Foucault colgó del Panteón de París en mil "
                   "ochocientos cincuenta y uno. Visto desde arriba en el polo norte, el plano de oscilación se "
                   "mantiene fijo respecto de las estrellas, porque nada ejerce un momento que lo haga girar.",
                   Create(piso), FadeIn(marcas), FadeIn(b), FadeIn(texto[0]))
        self.add(tr)
        with self.voz("Lo que gira es el suelo, debajo. Para el observador terrestre, en cambio, es el plano del "
                      "péndulo el que gira lentamente, y desde el sistema terrestre quien lo hace girar es la fuerza "
                      "de Coriolis. La velocidad de precesión es omega por el seno de la latitud: una vuelta al día en "
                      "el polo, casi treinta y cuatro horas a cuarenta y cinco grados de latitud, unas treinta y dos "
                      "en París, y en el ecuador no gira en absoluto.") as d:
            self.play(FadeIn(texto[1:]), run_time=1.5)
            self.play(t.animate.set_value(max(d - 2, 6)), run_time=max(d - 2, 6), rate_func=linear)
        b.clear_updaters()
        tr.clear_updaters()
        self.decir("Fue la primera demostración de laboratorio de que la Tierra gira, sin mirar al cielo.")
        self.limpiar()

    # ================================================================== § 35
    def s35(self):
        self.seccion(35, "Principios de conservación en sistemas no inerciales")
        self.titulo("Qué se pierde y qué se salva")
        pts = [(r"Las fuerzas de inercia son \textbf{exteriores} al sistema de cuerpos: no tienen reacción interna. "
                r"Por eso, en $K'$, en general \textbf{no se conservan} ni $\vb p$ ni $\vb M$.",
                "Lo primero es malo. Las fuerzas de inercia hay que tratarlas como exteriores, porque no tienen "
                "reacción dentro del sistema. Por eso, en un sistema no inercial, en general no se conservan ni la "
                "cantidad de movimiento ni el momento angular, aunque el sistema sea cerrado."),
               (r"\textbf{Traslación uniformemente acelerada}: $\vb F_{\text{in}}=-m\vb w_0$ es un campo uniforme, "
                r"exactamente como la gravedad. Es conservativa: $U_{\text{in}}=m\,(\vb w_0\vb r')$.",
                "Pero la energía se puede salvar. Si el sistema se traslada con aceleración constante, la fuerza de "
                "inercia es un campo uniforme, idéntico a un campo gravitatorio, y por tanto conservativa."),
               (r"\textbf{Rotación uniforme}: la centrífuga es conservativa, $U_{\text{cf}}=-\dfrac{m\omega^2R^2}{2}$; "
                r"y la de Coriolis \emph{no hace trabajo}.",
                "Y si el sistema gira uniformemente, la centrífuga también es conservativa, con esa energía potencial "
                "negativa; y la de Coriolis, como es perpendicular a la velocidad, no hace trabajo y no entra en el "
                "balance energético."),
               (r"Entonces $E'=T'+U+U_{\text{in}}=\text{const}$, si las fuerzas reales son conservativas.",
                "Conclusión: en esos dos casos existe una energía conservada en el sistema no inercial, siempre que "
                "las fuerzas reales sean conservativas. Hay que incluir la energía potencial de las fuerzas de "
                "inercia.")]
        self.puntos(pts, size=28, ancho=11.5, buff=0.38)
        self.limpiar()
        self.titulo("Comprobación: la superficie del agua en un cubo que gira")
        C = LEFT * 3.2 + DOWN * 2.6
        W, H = 4.2, 4.2
        vaso = VMobject(color=TEXTO, stroke_width=4).set_points_as_corners(
            [C + LEFT * W / 2 + UP * H, C + LEFT * W / 2, C + RIGHT * W / 2, C + RIGHT * W / 2 + UP * H])
        om = ValueTracker(0)

        def agua():
            k = om.get_value()
            h0 = 2.2 - k * W * W / 24
            xs = np.linspace(-W / 2, W / 2, 60)
            sup = [C + np.array([x, h0 + k * x * x / 2, 0]) for x in xs]
            pts = [C + LEFT * W / 2] + sup + [C + RIGHT * W / 2]
            return Polygon(*pts, color=AZUL, fill_color=AZUL, fill_opacity=0.4, stroke_width=2)
        ag = always_redraw(agua)
        pasos = [(r"U_{\text{total}}=mgz-\frac{m\omega^2r^2}{2}",
                  "En el sistema del cubo el agua está en reposo. Sobre cada gota actúan la gravedad y la centrífuga, "
                  "ambas conservativas, con esta energía potencial total."),
                 (r"\text{Superficie libre}\ \Rightarrow\ U_{\text{total}}=\text{const}",
                  "La superficie libre de un líquido en equilibrio tiene que ser una superficie equipotencial: si no "
                  "lo fuera, habría una componente de fuerza tangente a ella y el agua se movería."),
                 (r"z=z_0+\frac{\omega^2r^2}{2g}",
                  "Despejando la altura, resulta que crece con el cuadrado de la distancia al eje."),
                 (r"\Rightarrow\ \textbf{paraboloide de revolución}",
                  "La superficie es un paraboloide. Es un resultado que se comprueba a simple vista, y con él se "
                  "fabrican espejos de telescopio haciendo girar mercurio o vidrio fundido.")]
        self.play(Create(vaso), FadeIn(ag), run_time=1)
        self.play(om.animate.set_value(0.55), run_time=2)
        self.cadena(pasos, size=32, x=3.7, ancho=6.6, centro_y=0.0)
        ag.clear_updaters()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo IV", [
            ("Traslación", [r"$m\vb w'=\vb F-m\vb w_0$", r"$\vb F_{\text{in}}=-m\vb w_0$ (sin reacción)",
                            r"$\tan\alpha=w_0/g$ (acelerómetro)"]),
            ("Rotación", [r"$m\vb w'=\vb F+m\omega^2\vb R+2m[\vb v'\vg\omega]$",
                          r"Identidad: $\left(\frac{\dd}{\dd t}\right)_{\text{fijo}}=\left(\frac{\dd}{\dd t}\right)_{\text{rot}}+[\vg\omega\ \cdot\,]$"]),
            ("Centrífuga", [r"$m\omega^2\vb R$, radial, sobre \emph{todo} cuerpo",
                            r"$g$ varía con $\varphi$: 9,78 a 9,83 m/s$^2$",
                            r"Conservativa: $U=-m\omega^2R^2/2$"]),
            ("Coriolis", [r"$2m[\vb v'\vg\omega]$, sólo si $\vb v'\ne0$",
                          r"$\perp\vb v'$: no hace trabajo",
                          r"Desvío al este $\tfrac13\omega g t^3\cos\varphi$; Foucault $\omega\sin\varphi$"]),
            ("Conservación", [r"$\vb p$ y $\vb M$: en general \textbf{no}",
                              r"$E'$: sí, incluyendo $U_{\text{in}}$",
                              r"Agua en rotación: paraboloide"]),
            ("Idea clave", [r"$\vb F_{\text{in}}\propto m$, igual que $\vb P=m\vb g$",
                            r"$\Rightarrow$ principio de equivalencia (§ 47)"]),
        ], ["Recojamos el capítulo.",
            "En un sistema que se traslada con aceleración aparece una sola fuerza de inercia, menos eme doble ve "
            "cero, que no tiene reacción pero se mide perfectamente.",
            "En un sistema que gira aparecen dos: la centrífuga, que actúa sobre todo cuerpo y explica la variación de "
            "ge con la latitud, y la de Coriolis, que sólo actúa sobre cuerpos en movimiento y explica los ciclones, "
            "el desvío al este y el péndulo de Foucault.",
            "Las leyes de conservación de la cantidad de movimiento y el momento angular se pierden, pero la energía "
            "se salva incluyendo las energías potenciales de inercia.",
            "Y la idea que conviene llevarse: que las fuerzas de inercia sean proporcionales a la masa, igual que la "
            "gravedad, no es una casualidad."])
        self.cierre("Hemos visto que un sistema acelerado imita a un campo gravitatorio. En el capítulo seis "
                    "convertiremos esa imitación en un principio. Pero antes, en el capítulo cinco, aplicaremos todo "
                    "lo aprendido a los cuerpos extensos: la mecánica del sólido rígido.")
