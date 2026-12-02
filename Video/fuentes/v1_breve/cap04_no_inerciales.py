"""Capítulo IV. Sistemas no inerciales de referencia (§ 32 – § 35)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: E402,F403


def rot2(v, a):
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0])


class Cap04NoInerciales(Leccion):
    CAP = "IV"
    TITULO_CAP = "Sistemas no inerciales de referencia"

    def construct(self):
        self.portada(
            "IV", "Sistemas no inerciales de referencia",
            ["§ 32. Fuerzas de inercia", "§ 33. Fuerza centrífuga de inercia", "§ 34. Fuerza de Coriolis",
             "§ 35. Principios de conservación en sistemas no inerciales de referencia"],
            ["Capítulo cuatro: los sistemas no inerciales de referencia.",
             "Hasta ahora describimos el movimiento desde sistemas inerciales. Pero a menudo es natural usar un "
             "sistema que acelera o gira, como un vehículo o la propia Tierra. Veremos cómo cambian las leyes de "
             "Newton en esos sistemas.",
             "Son cuatro parágrafos: las fuerzas de inercia en general, la fuerza centrífuga, la fuerza de Coriolis "
             "y las leyes de conservación."])
        self.s32()
        self.s33()
        self.s34()
        self.s35()
        self.final()

    # ------------------------------------------------------------------ § 32
    def s32(self):
        self.seccion(32, "Fuerzas de inercia")
        pasos = [
            (r"\vb r=\vb r_0+\vb r'", "Sea ka un sistema inercial y ka prima un sistema que se traslada respecto de él "
             "con aceleración doble ve cero. El radio vector de un punto en ka es el del origen de ka prima más el "
             "radio vector en ka prima."),
            (r"\vb w=\vb w_0+\vb w'", "Derivando dos veces, la aceleración en ka es la de ka prima más la relativa."),
            (r"m\vb w'=\vb F-m\vb w_0", "En ka vale la segunda ley, eme doble ve igual a efe. Despejando la aceleración "
             "relativa, en ka prima aparece un término adicional."),
            (r"m\vb w'=\vb F+\vb F_{\text{in}},\qquad \vb F_{\text{in}}=-m\vb w_0", "Ese término se llama fuerza de "
             "inercia: menos eme doble ve cero. Con ella, en el sistema no inercial podemos seguir usando la forma de "
             "la segunda ley."),
        ]
        self.pasos(pasos, posicion=UP * 1.6, size=50)
        notas = VGroup(
            X(r"$\vb F_{\text{in}}$ no se debe a la acción de ningún cuerpo: \textbf{no tiene reacción} (no cumple la 3.ª ley).", size=30, ancho=12),
            X(r"Pero en $K'$ es tan «real» como cualquier otra: puede medirse con un dinamómetro.", size=30, ancho=12),
            X(r"Es proporcional a la masa, igual que la fuerza de gravedad (§\,47).", size=30, ancho=12),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 1.4)
        self.decir("Las fuerzas de inercia son peculiares. No se deben a la acción de ningún cuerpo, así que no tienen "
                   "reacción y no cumplen la tercera ley.", FadeIn(notas[0]))
        self.decir("Pero para el observador de ka prima son tan reales como las demás: puede medirlas con un "
                   "dinamómetro. Y son proporcionales a la masa, igual que la gravedad, algo que será la base del "
                   "principio de equivalencia del capítulo seis.", FadeIn(notas[1]), FadeIn(notas[2]))
        self.limpiar()

        tit = T("Ejemplo: péndulo en un vagón que acelera", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        suelo = Line(LEFT * 7, RIGHT * 7, color=TENUE).shift(DOWN * 2.6)
        x = ValueTracker(-4.0)
        alfa = ValueTracker(0)
        L = 2.0

        def vagon():
            cx = x.get_value()
            caja_ = Rectangle(width=3.6, height=3.0, color=AZUL, fill_opacity=0.08).move_to([cx, -0.95, 0])
            piv = np.array([cx, 0.5, 0])
            p = piv + L * np.array([-np.sin(alfa.get_value()), -np.cos(alfa.get_value()), 0])
            ruedas = VGroup(Circle(radius=0.16, color=AZUL).move_to([cx - 1.2, -2.6 + 0.16, 0]),
                            Circle(radius=0.16, color=AZUL).move_to([cx + 1.2, -2.6 + 0.16, 0]))
            return VGroup(caja_, ruedas, Line(piv, p, color=TEXTO), Dot(p, radius=0.14, color=ORO),
                          DashedLine(piv, piv + DOWN * L, color=TENUE, stroke_width=1.5))
        vg = always_redraw(vagon)
        self.decir("Un vagón acelera hacia la derecha con aceleración doble ve cero, y de su techo cuelga un péndulo. "
                   "El hilo se inclina hacia atrás, formando un ángulo alfa con la vertical.",
                   FadeIn(tit), Create(suelo), FadeIn(vg))
        w0 = 0.45
        self.play(x.animate.set_value(-1.0), alfa.animate.set_value(np.arctan(w0)), run_time=2.5, rate_func=rate_functions.ease_in_quad)
        vg.clear_updaters()
        cx = -1.0
        piv = np.array([cx, 0.5, 0])
        a = np.arctan(w0)
        p = piv + L * np.array([-np.sin(a), -np.cos(a), 0])
        Tf = flecha(p, p + 1.6 * (piv - p) / L, color=VERDE)
        mg = flecha(p, p + DOWN * 1.4, color=ROJO)
        fin = flecha(p, p + LEFT * 0.63, color=LILA)
        ls = VGroup(M(r"\vb T", size=30, color=VERDE).next_to(Tf.get_end(), RIGHT, buff=0.08),
                    M(r"m\vb g", size=30, color=ROJO).next_to(mg.get_end(), RIGHT, buff=0.08),
                    M(r"-m\vb w_0", size=30, color=LILA).next_to(fin.get_end(), LEFT, buff=0.08))
        eqs = VGroup(
            X(r"En $K$ (andén): $\vb T+m\vb g=m\vb w_0$", size=30),
            X(r"En $K'$ (vagón): $\vb T+m\vb g+\vb F_{\text{in}}=0$", size=30),
            M(r"\tan\alpha=\frac{w_0}{g}", size=48, color=ORO),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.9 + UP * 0.6)
        self.decir("Desde el andén, sistema inercial, la tensión y la gravedad no se equilibran: su resultante produce "
                   "la aceleración del péndulo junto con el vagón.", GrowArrow(Tf), GrowArrow(mg), FadeIn(ls[:2]), FadeIn(eqs[0]))
        self.decir("Desde el vagón, el péndulo está en reposo; para explicarlo hay que agregar la fuerza de inercia, "
                   "menos eme doble ve cero, y entonces las tres fuerzas se equilibran. En ambos casos, la tangente de "
                   "alfa es doble ve cero sobre ge: el péndulo es un acelerómetro.",
                   GrowArrow(fin), FadeIn(ls[2]), FadeIn(eqs[1]), Write(eqs[2]))
        self.limpiar()

    # ------------------------------------------------------------------ § 33
    def s33(self):
        self.seccion(33, "Fuerza centrífuga de inercia")
        tit = T("Un disco que gira", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C1, C2 = LEFT * 3.5 + DOWN * 0.6, RIGHT * 3.5 + DOWN * 0.6
        R = 2.2
        r = 1.6
        ang = ValueTracker(0)

        def inercial():
            a = ang.get_value()
            disco = Circle(radius=R, color=AZUL, fill_opacity=0.1).move_to(C1)
            marca = Line(C1, C1 + R * rot2([1, 0, 0], a + 1.2), color=AZUL, stroke_width=2)
            p = C1 + r * rot2([1, 0, 0], a)
            return VGroup(disco, marca, Line(C1, p, color=TEXTO), Dot(p, radius=0.16, color=ORO),
                          flecha(p, p + (C1 - p) / r * 1.0, color=VERDE, grosor=4),
                          flecha(p, p + rot2([0, 1, 0], a) * 1.1, color=TENUE, grosor=3))
        i1 = always_redraw(inercial)
        p2 = C2 + RIGHT * r
        rotante = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.1).move_to(C2),
                         Line(C2, C2 + R * rot2([1, 0, 0], 1.2), color=AZUL, stroke_width=2),
                         Line(C2, p2, color=TEXTO), Dot(p2, radius=0.16, color=ORO),
                         flecha(p2, p2 + LEFT * 1.0, color=VERDE, grosor=4),
                         flecha(p2, p2 + RIGHT * 1.0, color=ROJO, grosor=4))
        l1 = X(r"Sistema inercial: la tensión produce\\ la aceleración centrípeta $\omega^2R$", size=26).next_to(C1 + DOWN * R, DOWN, buff=0.2)
        l2 = X(r"Sistema del disco: la bola está en reposo;\\ $\vb T$ se equilibra con $\vb F_{\text{cf}}$", size=26).next_to(C2 + DOWN * R, DOWN, buff=0.2)
        lt = M(r"\vb T", size=30, color=VERDE).next_to(p2 + LEFT * 0.6, UP, buff=0.1)
        lf = M(r"\vb F_{\text{cf}}=m\omega^2\vb R", size=30, color=ROJO).next_to(p2 + RIGHT * 1.0, UP, buff=0.1)
        self.decir("Una bola está atada con un hilo al centro de un disco que gira con velocidad angular omega. Desde "
                   "un sistema inercial, la bola describe una circunferencia: la tensión del hilo le da la aceleración "
                   "centrípeta, omega cuadrado erre.", FadeIn(tit), FadeIn(i1), FadeIn(l1))
        self.play(ang.animate.set_value(2 * PI), run_time=4, rate_func=linear)
        self.decir("Pero desde el sistema del disco, la bola está en reposo. Para que las fuerzas se equilibren hay que "
                   "agregar una fuerza de inercia dirigida hacia afuera, la fuerza centrífuga de inercia, eme omega "
                   "cuadrado erre, donde erre va desde el eje hasta la bola.",
                   FadeIn(rotante), FadeIn(l2), FadeIn(lt), FadeIn(lf), ang.animate.set_value(4 * PI), run_time=4)
        i1.clear_updaters()
        nota = X(r"Actúa sobre todo cuerpo en un sistema que gira, esté en reposo o en movimiento respecto de él.",
                 size=28, ancho=12, color=TEXTO).to_edge(DOWN, buff=0.35)
        self.decir("La fuerza centrífuga actúa sobre cualquier cuerpo en un sistema que gira, esté en reposo o en "
                   "movimiento respecto de él.", FadeOut(l1), FadeOut(l2), FadeIn(nota))
        self.limpiar()

        tit = T("La Tierra: gravedad y latitud", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3.2 + DOWN * 1.0
        Rt = 2.2
        tierra = Circle(radius=Rt, color=AZUL, fill_opacity=0.15).move_to(C)
        eje = DashedLine(C + DOWN * (Rt + 0.6), C + UP * (Rt + 0.6), color=TENUE)
        w = flecha(C + UP * (Rt + 0.2), C + UP * (Rt + 1.0), color=ROJO, grosor=4)
        lw = M(r"\vg\omega", size=32, color=ROJO).next_to(w, RIGHT, buff=0.1)
        phi = np.radians(40)
        P = C + Rt * np.array([np.cos(phi), np.sin(phi), 0])
        ecuador = DashedLine(C + LEFT * Rt, C + RIGHT * Rt, color=TENUE)
        rad = Line(C, P, color=TENUE)
        la = M(r"\varphi", size=30).move_to(C + 0.7 * np.array([np.cos(phi / 2), np.sin(phi / 2), 0]))
        fg = flecha(P, P + (C - P) / Rt * 1.8, color=VERDE)
        fc = flecha(P, P + RIGHT * 0.7, color=LILA)
        res = flecha(P, P + (C - P) / Rt * 1.8 + RIGHT * 0.7, color=ORO)
        ls = VGroup(X(r"{\color[HTML]{81C784}atracción gravitatoria}", size=26),
                    X(r"{\color[HTML]{CE93D8}fuerza centrífuga $m\omega^2R\cos\varphi$ (exagerada)}", size=26),
                    X(r"{\color[HTML]{F2C14E}fuerza de gravedad $\vb P=m\vb g$}", size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 3.6 + UP * 1.6)
        datos = VGroup(
            X(r"$\omega^2R\approx0{,}034$ m/s$^2$ en el ecuador", size=28),
            X(r"$g_{\text{polo}}\approx9{,}83$ m/s$^2$, \ $g_{\text{ecuador}}\approx9{,}78$ m/s$^2$", size=28),
            X(r"La plomada no apunta exactamente al centro (salvo en el polo y el ecuador).", size=28, ancho=6.0),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 1.2)
        self.decir("La Tierra gira, así que un sistema ligado a ella no es exactamente inercial. Sobre un cuerpo en "
                   "reposo a latitud fi actúan la atracción gravitatoria, dirigida casi hacia el centro, y la fuerza "
                   "centrífuga, perpendicular al eje.",
                   FadeIn(tit), FadeIn(tierra), Create(eje), Create(ecuador), GrowArrow(w), FadeIn(lw), Create(rad),
                   FadeIn(la), GrowArrow(fg), GrowArrow(fc), FadeIn(ls[:2]), run_time=3)
        self.decir("Su resultante es lo que Saveliev llama fuerza de gravedad, eme ge. Por eso ge depende de la latitud "
                   "y la plomada no apunta exactamente al centro de la Tierra.", GrowArrow(res), FadeIn(ls[2]))
        self.decir("En el ecuador, la aceleración centrífuga vale unos tres centésimos de metro por segundo cuadrado. "
                   "Ge vale unos nueve coma ochenta y tres en los polos y nueve coma setenta y ocho en el ecuador; la "
                   "diferencia se debe a la rotación y, en parte, al achatamiento de la Tierra.", FadeIn(datos))
        self.limpiar()

    # ------------------------------------------------------------------ § 34
    def s34(self):
        self.seccion(34, "Fuerza de Coriolis")
        tit = T("Un cuerpo libre visto desde un disco que gira", size=34, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C1, C2 = LEFT * 3.5 + DOWN * 0.7, RIGHT * 3.5 + DOWN * 0.7
        R = 2.4
        om = 0.9
        v = 0.75
        t = ValueTracker(0)
        tmax = R / v * 0.98

        def p_in(tt):
            return C1 + np.array([v * tt - 0.0, 0, 0])

        def p_rot(tt):
            q = np.array([v * tt, 0, 0])
            return C2 + rot2(q, -om * tt)

        def disco1():
            a = om * t.get_value()
            return VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.08).move_to(C1),
                          *[Line(C1, C1 + R * rot2([1, 0, 0], a + k * PI / 2), color=AZUL, stroke_width=1.5) for k in range(4)])
        d1 = always_redraw(disco1)
        d2 = VGroup(Circle(radius=R, color=AZUL, fill_opacity=0.08).move_to(C2),
                    *[Line(C2, C2 + R * rot2([1, 0, 0], k * PI / 2), color=AZUL, stroke_width=1.5) for k in range(4)])
        b1 = always_redraw(lambda: Dot(p_in(t.get_value()), radius=0.12, color=ORO))
        b2 = always_redraw(lambda: Dot(p_rot(t.get_value()), radius=0.12, color=ORO))
        tr1 = TracedPath(lambda: p_in(t.get_value()), stroke_color=ORO, stroke_width=3)
        tr2 = TracedPath(lambda: p_rot(t.get_value()), stroke_color=ORO, stroke_width=3)
        l1 = T("Sistema inercial", size=24, color=TEXTO).next_to(C1 + DOWN * R, DOWN, buff=0.2)
        l2 = T("Sistema que gira con el disco", size=24, color=TEXTO).next_to(C2 + DOWN * R, DOWN, buff=0.2)
        self.decir("Ahora un cuerpo que se mueve respecto del sistema que gira. Lancemos una bola, sin rozamiento, desde "
                   "el centro de un disco que gira en sentido antihorario.",
                   FadeIn(tit), FadeIn(d1), FadeIn(d2), FadeIn(b1), FadeIn(b2), FadeIn(l1), FadeIn(l2))
        self.add(tr1, tr2)
        with self.voz("Desde el sistema inercial, la bola no sufre fuerzas y avanza en línea recta. Pero desde el disco, "
                      "su trayectoria se curva hacia la derecha del movimiento. En el disco hace falta una nueva fuerza de "
                      "inercia, que sólo existe cuando el cuerpo se mueve respecto del sistema que gira: la fuerza de "
                      "Coriolis.") as d:
            self.play(t.animate.set_value(tmax), run_time=min(d, 7), rate_func=linear)
        for m in (d1, b1, b2, tr1, tr2):
            m.clear_updaters()
        self.limpiar()

        pasos = [
            (r"\vb w=\vb w'+2[\vg\omega\,\vb v']+[\vg\omega[\vg\omega\vb r']]", "En general, para un sistema que gira "
             "uniformemente, la aceleración en el sistema inercial se relaciona con la relativa así: aparece el término "
             "de Coriolis, dos omega vectorial ve prima, y el centrípeto."),
            (r"m\vb w'=\vb F+2m[\vb v'\vg\omega]+m\omega^2\vb R", "Despejando eme doble ve prima: además de las fuerzas "
             "reales aparecen dos fuerzas de inercia."),
            (r"\vb F_{\text{cor}}=2m[\vb v'\vg\omega],\qquad \vb F_{\text{cf}}=m\omega^2\vb R", "La fuerza de Coriolis, dos "
             "eme ve prima vectorial omega, y la centrífuga ya conocida."),
        ]
        self.pasos(pasos, posicion=UP * 1.5, size=44)
        props = VGroup(
            X(r"$\vb F_{\text{cor}}\perp\vb v'$: no realiza trabajo, sólo curva la trayectoria.", size=30),
            X(r"Se anula si $\vb v'\parallel\vg\omega$ o si el cuerpo está en reposo en $K'$.", size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 1.4)
        self.complemento("Complemento: derivación general")
        self.decir("Sus propiedades: es perpendicular a la velocidad relativa, así que no realiza trabajo, sólo curva la "
                   "trayectoria. Y se anula si el cuerpo se mueve paralelo al eje de rotación. La deducción general la "
                   "señalamos como complemento: Saveliev llega a ella a partir de casos particulares.", FadeIn(props))
        self.fin_complemento()
        self.limpiar()

        self.lista([
            (r"Un cuerpo que cae libremente se desvía hacia el \textbf{este} ($\approx1{,}5$ cm en una caída de 100 m a $45^\circ$ de latitud).",
             "Sobre la Tierra la fuerza de Coriolis tiene efectos observables. Un cuerpo en caída libre se desvía "
             "ligeramente hacia el este: del orden de un centímetro y medio en una caída de cien metros a latitudes "
             "medias."),
            (r"En el hemisferio norte los ríos erosionan más su orilla \textbf{derecha} (ley de Baer) y los vientos "
             r"se desvían a la derecha: los ciclones giran en sentido antihorario.",
             "En el hemisferio norte, los cuerpos que se mueven horizontalmente se desvían a la derecha: los ríos "
             "socavan más su orilla derecha, y los vientos que convergen en un ciclón lo hacen girar en sentido "
             "antihorario. En el sur, al revés."),
            (r"\textbf{Péndulo de Foucault}: su plano de oscilación gira respecto de la Tierra con velocidad angular "
             r"$\omega\sin\varphi$ (una vuelta en 24 h en el polo).",
             "Y el péndulo de Foucault: su plano de oscilación gira lentamente respecto del suelo, con velocidad angular "
             "omega seno de fi. En el polo da una vuelta en un día; en el ecuador no gira."),
            (r"\emph{Matiz}: en un lavabo doméstico el efecto es demasiado débil; el sentido del remolino lo deciden "
             r"otras perturbaciones.",
             "Un matiz honesto: el sentido del remolino de un lavabo no lo decide la fuerza de Coriolis, que a esa "
             "escala es demasiado débil; dominan las corrientes residuales del agua."),
        ], titulo="Efectos en la Tierra", inicio="Efectos de la fuerza de Coriolis en la Tierra.", size=29)
        self.limpiar()

        tit = T("Péndulo de Foucault (vista desde arriba, en el polo norte)", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3.0 + DOWN * 0.6
        R = 2.6
        t = ValueTracker(0)
        piso = Circle(radius=R, color=TENUE).move_to(C)
        marcas = VGroup(*[Line(C + R * 0.92 * rot2([1, 0, 0], k * PI / 6), C + R * rot2([1, 0, 0], k * PI / 6), color=TENUE) for k in range(12)])
        Om = 0.25

        def bob():
            tt = t.get_value()
            plano = -Om * tt
            return C + 2.3 * np.cos(4.0 * tt) * rot2([1, 0, 0], plano)
        b = always_redraw(lambda: Dot(bob(), radius=0.1, color=ORO))
        tr = TracedPath(bob, stroke_color=ORO, stroke_width=1.5, dissipating_time=2.5)
        self.add(tr)
        texto = X(r"El suelo gira bajo el péndulo; respecto del suelo, el plano de oscilación gira en sentido horario.",
                  size=30, ancho=5.6).move_to(RIGHT * 3.8 + DOWN * 0.4)
        with self.voz("Visto desde arriba en el polo norte, el plano de oscilación se mantiene fijo respecto de las "
                      "estrellas, mientras la Tierra gira debajo. Para un observador en el suelo, el plano gira en "
                      "sentido horario: desde el sistema terrestre, es la fuerza de Coriolis la que lo hace girar.") as d:
            self.play(FadeIn(tit), Create(piso), FadeIn(marcas), FadeIn(b), FadeIn(texto), run_time=1)
            self.play(t.animate.set_value(d - 1.2), run_time=d - 1.2, rate_func=linear)
        b.clear_updaters()
        tr.clear_updaters()
        self.limpiar()

    # ------------------------------------------------------------------ § 35
    def s35(self):
        self.seccion(35, "Principios de conservación en sistemas no inerciales")
        self.lista([
            (r"Las fuerzas de inercia son \textbf{exteriores} para cualquier sistema de cuerpos: en $K'$ no se conservan, "
             r"en general, ni $\vb p$ ni $\vb M$.",
             "Para las leyes de conservación hay que tratar las fuerzas de inercia como fuerzas exteriores: no tienen "
             "reacción. Por eso, en un sistema no inercial, en general no se conservan ni la cantidad de movimiento ni "
             "el momento angular."),
            (r"Traslación con $\vb w_0=$ const: $\vb F_{\text{in}}=-m\vb w_0$ es como un campo uniforme: "
             r"$U_{\text{in}}=m\,\vb w_0\vb r'$.",
             "Pero la energía puede salvarse. Si el sistema se traslada con aceleración constante, la fuerza de inercia es "
             "uniforme, como un campo de gravedad, y tiene energía potencial."),
            (r"Rotación uniforme: la centrífuga es conservativa, $U_{\text{cf}}=-\dfrac{m\omega^2R^2}{2}$; la de Coriolis no hace trabajo.",
             "Y si el sistema gira uniformemente, la fuerza centrífuga es conservativa, con energía potencial menos eme "
             "omega cuadrado erre cuadrado medios, y la de Coriolis no realiza trabajo."),
            (r"Entonces $E'=T'+U+U_{\text{in}}=$ const si las fuerzas reales son conservativas.",
             "Así, en esos casos, la energía en el sistema no inercial, incluyendo la energía potencial de las fuerzas de "
             "inercia, se conserva."),
        ], titulo="Qué se conserva en un sistema no inercial", inicio="¿Qué se conserva en un sistema no inercial?", size=30)
        self.limpiar()
        self.complemento()
        tit = T("Ejemplo: superficie del agua en un vaso que gira", size=32, color=ORO, bold=True).to_edge(UP, buff=0.9)
        C = LEFT * 3.2 + DOWN * 2.6
        W, H = 4.0, 4.2
        vaso = VMobject(color=TEXTO, stroke_width=4).set_points_as_corners([C + LEFT * W / 2 + UP * H, C + LEFT * W / 2, C + RIGHT * W / 2, C + RIGHT * W / 2 + UP * H])
        om = ValueTracker(0)

        def agua():
            k = om.get_value()
            h0 = 2.2 - k * W * W / 24
            xs = np.linspace(-W / 2, W / 2, 60)
            sup = [C + np.array([x, h0 + k * x * x / 2, 0]) for x in xs]
            pts = [C + LEFT * W / 2] + sup + [C + RIGHT * W / 2]
            return Polygon(*pts, color=AZUL, fill_color=AZUL, fill_opacity=0.4, stroke_width=2)
        ag = always_redraw(agua)
        eqs = VGroup(
            M(r"U=mgz-\frac{m\omega^2r^2}{2}", size=42),
            X(r"La superficie libre es una superficie de igual energía potencial:", size=28, ancho=6),
            M(r"z=z_0+\frac{\omega^2r^2}{2g}", size=48, color=ORO),
            X(r"un \textbf{paraboloide de revolución}.", size=28),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.6 + DOWN * 0.3)
        self.decir("Un ejemplo bonito. Un vaso con agua gira uniformemente. En el sistema del vaso el agua está en reposo, "
                   "y sobre cada gota actúan la gravedad y la fuerza centrífuga, ambas conservativas.",
                   FadeIn(tit), Create(vaso), FadeIn(ag), Write(eqs[0]))
        with self.voz("En equilibrio, la superficie libre debe ser equipotencial. Igualando la energía potencial total a "
                      "una constante, la altura crece con el cuadrado de la distancia al eje: la superficie es un "
                      "paraboloide de revolución.") as d:
            self.play(om.animate.set_value(0.55), FadeIn(eqs[1]), Write(eqs[2]), FadeIn(eqs[3]), run_time=min(4, d))
        ag.clear_updaters()
        self.fin_complemento()

    def final(self):
        self.resumen("Resumen del capítulo IV", [
            r"Traslación acelerada: $m\vb w'=\vb F-m\vb w_0$; fuerza de inercia $\vb F_{\text{in}}=-m\vb w_0$ (sin reacción).",
            r"Rotación uniforme: $m\vb w'=\vb F+m\omega^2\vb R+2m[\vb v'\vg\omega]$.",
            r"Centrífuga $m\omega^2\vb R$: explica la variación de $g$ con la latitud.",
            r"Coriolis $2m[\vb v'\vg\omega]$: perpendicular a $\vb v'$; desvío al este, ley de Baer, ciclones, péndulo de Foucault ($\omega\sin\varphi$).",
            r"Conservación: $\vb p$ y $\vb M$ en general no; $E'$ sí, con $U_{\text{in}}$, si las fuerzas reales son conservativas.",
        ], ["Resumamos el capítulo cuatro.",
            "En un sistema que se traslada con aceleración aparece la fuerza de inercia menos eme doble ve cero, que no "
            "tiene reacción pero es medible.",
            "En un sistema que gira aparecen dos: la centrífuga, que modifica ge con la latitud, y la de Coriolis, que "
            "sólo actúa sobre cuerpos en movimiento y explica el péndulo de Foucault.",
            "Las leyes de conservación de pe y eme mayúscula se pierden en general, pero la energía se conserva "
            "incluyendo las energías potenciales de inercia."])
        self.cierre("En el próximo capítulo aplicaremos todo lo aprendido a los cuerpos extensos: la mecánica del sólido "
                    "rígido.")
