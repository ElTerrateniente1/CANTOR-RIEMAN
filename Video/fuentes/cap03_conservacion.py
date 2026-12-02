"""Capítulo III. Principios de conservación (§ 18 – § 31). Versión ampliada."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pro import *  # noqa: E402,F403


def kepler_E(Mn, e):
    E = Mn
    for _ in range(40):
        E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
    return E


def kepler(t, a=3.0, e=0.6, periodo=1.0):
    """Posición en una elipse kepleriana con el foco en el origen."""
    E = kepler_E(2 * PI * (t / periodo), e)
    b = a * np.sqrt(1 - e * e)
    return np.array([a * (np.cos(E) - e), b * np.sin(E), 0])


def kepler_r(t, a=3.0, e=0.6, periodo=1.0):
    E = kepler_E(2 * PI * (t / periodo), e)
    return a * (1 - e * np.cos(E))


class Cap03Conservacion(LeccionPro):
    CAP = "III"
    TITULO_CAP = "Principios de conservación"

    def construct(self):
        self.portada(
            "III", "Principios de conservación",
            ["§ 18. Magnitudes que se conservan", "§ 19. Energía cinética", "§ 20. Trabajo",
             "§ 21. Fuerzas conservativas", "§ 22. Energía potencial en un campo exterior",
             "§ 23. Energía potencial de interacción", "§ 24. Conservación de la energía",
             "§ 25. Energía de la deformación elástica", "§ 26. Condiciones de equilibrio",
             "§ 27. Conservación de la cantidad de movimiento", "§ 28. Choque de dos cuerpos",
             "§ 29. Conservación del momento angular", "§ 30. Movimiento en un campo central",
             "§ 31. Problema de los dos cuerpos"],
            ["Capítulo tres: los principios de conservación. Es el corazón del curso, y probablemente el capítulo más "
             "importante de toda la física que vas a estudiar.",
             "La razón es ésta. Las leyes de Newton nos dan ecuaciones diferenciales que casi nunca sabemos resolver. "
             "Las leyes de conservación, en cambio, dan respuestas exactas sin resolver nada.",
             "Y hay algo más profundo: cuando la mecánica de Newton se derrumbó, primero con la relatividad y después "
             "con la cuántica, las tres leyes de conservación sobrevivieron intactas. Son más fundamentales que las "
             "leyes de fuerzas de las que las vamos a deducir."])
        self.mapa(
            [("Energía", [r"$T$, $A$, $U$", r"$E=T+U$", "equilibrio"], ORO),
             ("Cantidad de movimiento", [r"$\vb p=m\vb v$", "centro de masas", "choques"], AZUL),
             ("Momento angular", [r"$\vb M=[\vb r\vb p]$", "campo central", "dos cuerpos"], VERDE)],
            ["El capítulo tiene tres bloques, uno por cada magnitud que se conserva.",
             "Primero la energía: construiremos el trabajo, la energía cinética y la potencial, y veremos qué dice la "
             "curva de energía potencial sobre el equilibrio.",
             "Después la cantidad de movimiento, con el centro de masas y los choques. Y por último el momento "
             "angular, que gobierna el movimiento en un campo central y el problema de los dos cuerpos."])
        self.s18()
        self.s19()
        self.s20()
        self.s21()
        self.s22()
        self.s23()
        self.s24()
        self.s25()
        self.s26()
        self.s27()
        self.s28()
        self.s29()
        self.s30()
        self.s31()
        self.final()

    # ================================================================== § 18
    def s18(self):
        self.seccion(18, "Magnitudes que se conservan")
        self.titulo("Integrales del movimiento")
        d = VGroup(
            X(r"En un \textbf{sistema cerrado} (sus partículas sólo interactúan entre sí) existen funciones de las "
              r"posiciones y las velocidades que \emph{no cambian con el tiempo}: las \textbf{integrales del "
              r"movimiento}.", size=30, ancho=11.5),
            X(r"Tres de ellas son \textbf{aditivas}: el valor para el sistema es la suma de los valores de sus partes. "
              r"Eso las hace especialmente útiles.", size=30, ancho=11.5),
        ).arrange(DOWN, buff=0.3).move_to([0, 1.8, 0])
        self.decir("En un sistema cerrado, es decir, uno cuyas partículas sólo interactúan entre sí, existen funciones "
                   "de las posiciones y las velocidades que no cambian con el tiempo. Se llaman integrales del "
                   "movimiento.", FadeIn(d[0]))
        self.decir("De todas ellas, tres son aditivas: el valor para el sistema completo es la suma de los valores de "
                   "sus partes. Esa propiedad es la que las hace tan útiles.", FadeIn(d[1]))
        cards = VGroup(
            marco(VGroup(T("Energía", size=30, color=ORO, bold=True), M("E", size=40, color=ORO),
                         X(r"homogeneidad del \textbf{tiempo}", size=25, ancho=3.4)).arrange(DOWN, buff=0.15), color=ORO),
            marco(VGroup(T("Cantidad de movimiento", size=26, color=AZUL, bold=True), M(r"\vb p", size=40, color=AZUL),
                         X(r"homogeneidad del \textbf{espacio}", size=25, ancho=3.4)).arrange(DOWN, buff=0.15), color=AZUL),
            marco(VGroup(T("Momento angular", size=28, color=VERDE, bold=True), M(r"\vb M", size=40, color=VERDE),
                         X(r"\textbf{isotropía} del espacio", size=25, ancho=3.4)).arrange(DOWN, buff=0.15), color=VERDE),
        ).arrange(RIGHT, buff=0.45).move_to([0, -1.5, 0])
        self.decir("Son la energía, la cantidad de movimiento y el momento angular. Y cada una está ligada a una "
                   "simetría del espacio y del tiempo.", LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.3), run_time=2.5)
        self.limpiar()
        self.complemento()
        self.titulo("Simetría y conservación: el teorema de Noether")
        t = tabla([[r"El tiempo es \textbf{homogéneo}", r"las leyes son hoy las mismas que mañana", r"$E$"],
                   [r"El espacio es \textbf{homogéneo}", r"da igual \emph{dónde} se haga el experimento", r"$\vb p$"],
                   [r"El espacio es \textbf{isótropo}", r"da igual \emph{cómo se oriente} el experimento", r"$\vb M$"]],
                  cabeceras=["Simetría", "Qué significa", "Se conserva"],
                  colores=[TEXTO, TENUE, ORO], size=28)
        ajustar(t, ancho=12.4, alto=3.0, centro=np.array([0, 0.9, 0]))
        self.decir("La correspondencia es ésta. Si el tiempo es homogéneo, es decir, si las leyes de la física son hoy "
                   "las mismas que mañana, se conserva la energía. Si el espacio es homogéneo, si da igual dónde "
                   "hagamos el experimento, se conserva la cantidad de movimiento. Y si el espacio es isótropo, si da "
                   "igual cómo lo orientemos, se conserva el momento angular.", FadeIn(t), run_time=4)
        noe = marco(VGroup(
            X(r"Esta correspondencia es un \textbf{teorema}, demostrado por Emmy Noether en 1918: a cada simetría "
              r"continua de las leyes le corresponde una magnitud conservada.", size=28, ancho=10.5),
            X(r"Saveliev obtiene las tres leyes a partir de las de Newton, que es lo que haremos aquí. Pero la "
              r"dirección profunda es la contraria: las leyes de conservación son \emph{más fundamentales} que las "
              r"leyes de fuerzas, y por eso sobreviven a la relatividad y a la cuántica.", size=28, ancho=10.5, color=CIAN),
        ).arrange(DOWN, buff=0.25), color=CIAN)
        noe.move_to([0, -2.0, 0])
        self.decir("Esta correspondencia no es una analogía: es un teorema, demostrado por Emmy Noether en mil "
                   "novecientos dieciocho. A cada simetría continua de las leyes le corresponde una magnitud "
                   "conservada. Nosotros seguiremos el camino de Saveliev, deduciéndolas de las leyes de Newton; pero "
                   "la dirección profunda es la contraria, y por eso las leyes de conservación sobreviven cuando las "
                   "de Newton caen.", FadeIn(noe), run_time=4)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 19
    def s19(self):
        self.seccion(19, "Energía cinética")
        self.titulo("Una cantidad que aparece sola")
        pasos = [(r"m\frac{\dd\vb v}{\dd t}=\vb F",
                  "Partimos de la segunda ley para una partícula. No vamos a añadir nada nuevo: todo lo que sigue sale "
                  "de aquí por manipulación algebraica."),
                 (r"m\,\dd\vb v=\vb F\,\dd t\ \Big|\cdot\vb v",
                  "Multiplicamos escalarmente los dos miembros por la velocidad."),
                 (r"m(\vb v\,\dd\vb v)=\vb F\cdot\vb v\,\dd t=\vb F\,\dd\vb s",
                  "A la derecha aparece la fuerza por el desplazamiento elemental, porque ve d te es d ese."),
                 (r"(\vb v\,\dd\vb v)=\tfrac12\,\dd(\vb v\vb v)=\dd\!\left(\tfrac{v^2}{2}\right)",
                  "Y a la izquierda ocurre algo notable: ve escalar d ve es la diferencial de ve cuadrado medios, "
                  "porque la derivada del producto escalar de un vector consigo mismo da dos veces ese producto."),
                 (r"\dd\!\left(\frac{mv^2}{2}\right)=\vb F\,\dd\vb s",
                  "Juntándolo: la variación de la cantidad eme ve cuadrado medios es igual a efe d ese. Esa cantidad "
                  "no la hemos elegido nosotros: ha aparecido sola.")]
        self.cadena(pasos, size=38, centro_y=-0.2)
        self.limpiar()
        defi = VGroup(resultado(r"T=\frac{mv^2}{2}=\frac{p^2}{2m}", size=54),
                      X(r"\textbf{Energía cinética}. Es un escalar, siempre $\ge0$, y \textbf{aditiva}: la de un "
                        r"sistema es la suma de las de sus partículas.", size=29, ancho=10.5),
                      X(r"Depende del sistema de referencia: un cuerpo en reposo para ti puede tener mucha $T$ para "
                        r"otro observador. No es una propiedad absoluta del cuerpo.", size=29, ancho=10.5, color=CIAN))
        defi.arrange(DOWN, buff=0.4).move_to([0, 0.4, 0])
        self.decir("Llamamos energía cinética a esa cantidad. Puede escribirse también como pe cuadrado sobre dos eme, "
                   "forma que será útil en relatividad y en cuántica. Es un escalar, nunca negativo, y aditiva.",
                   FadeIn(defi[:2]), run_time=2.5)
        self.decir("Y conviene recordar que depende del sistema de referencia. Un vagón en reposo para ti tiene "
                   "energía cinética enorme para quien lo ve pasar. La energía cinética no es una propiedad absoluta "
                   "del cuerpo.", FadeIn(defi[2]))
        self.limpiar()

    # ================================================================== § 20
    def s20(self):
        self.seccion(20, "Trabajo")
        self.titulo("Qué mide el producto F·ds")

        def f(t):
            return np.array([-5.6 + 2.4 * t, -1.8 + 1.5 * np.sin(1.0 * t), 0])
        tray = curva(f, (0, 3.2), color=TENUE, grosor=3)
        t0 = 1.4
        P = f(t0)
        d1 = (f(t0 + 1e-3) - f(t0 - 1e-3)) / 2e-3
        u = d1 / np.linalg.norm(d1)
        ds = flecha(P, P + u * 1.1, color=VERDE, grosor=4)
        Fv = np.array([1.7, -1.3, 0])
        F = flecha(P, P + Fv, color=ROJO)
        Fs = Line(P, P + np.dot(Fv, u) * u, color=ORO, stroke_width=6)
        proy = DashedLine(P + Fv, P + np.dot(Fv, u) * u, color=TENUE, stroke_width=1.5)
        lF = M(r"\vb F", color=ROJO, size=32).next_to(F.get_end(), RIGHT, buff=0.1)
        lds = M(r"\dd\vb s", color=VERDE, size=32).next_to(ds.get_end(), UP, buff=0.1)
        eqs = VGroup(
            M(r"\dd A=\vb F\,\dd\vb s=F\,\dd s\cos\alpha=F_s\,\dd s", size=34),
            M(r"A_{12}=\int_1^2\vb F\,\dd\vb s", size=38),
            M(r"A_{12}=T_2-T_1", size=46, color=ORO),
        ).arrange(DOWN, buff=0.35).move_to([3.8, 1.7, 0])
        self.decir("El producto escalar de la fuerza por el desplazamiento elemental se llama trabajo elemental. Vale "
                   "efe d ese por el coseno del ángulo: es decir, sólo la componente de la fuerza a lo largo del "
                   "movimiento hace trabajo.",
                   Create(tray), GrowArrow(ds), GrowArrow(F), FadeIn(lF), FadeIn(lds), Create(proy), Create(Fs),
                   Write(eqs[0]), run_time=3)
        self.decir("Sumando a lo largo de la trayectoria obtenemos el trabajo total: una integral de línea, que en "
                   "general depende del camino.", Write(eqs[1]))
        self.decir("Y el resultado del parágrafo anterior se convierte en el teorema de la energía cinética: el "
                   "trabajo de la resultante es igual al incremento de la energía cinética. Es un teorema, no una "
                   "definición.", Write(eqs[2]))
        self.play(FadeIn(caja(eqs[2])), run_time=0.4)
        signos = VGroup(
            X(r"$\alpha<\pi/2$: $A>0$, la fuerza \emph{acelera} $\Rightarrow$ $T$ aumenta.", size=27, ancho=5.2, color=VERDE),
            X(r"$\alpha>\pi/2$: $A<0$, la fuerza \emph{frena} $\Rightarrow$ $T$ disminuye.", size=27, ancho=5.2, color=ROJO),
            X(r"$\vb F\perp\dd\vb s$: $A=0$. La fuerza centrípeta en el movimiento circular uniforme \textbf{no hace "
              r"trabajo}.", size=27, ancho=5.2, color=CIAN),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.8, -1.8, 0])
        self.decir("De aquí salen los signos. Si la fuerza tiene componente a favor, el trabajo es positivo y la "
                   "energía cinética aumenta. Si va en contra, el trabajo es negativo. Y si la fuerza es "
                   "perpendicular, no hace trabajo: por eso la fuerza centrípeta de un movimiento circular uniforme no "
                   "cambia la energía cinética, aunque cambie la velocidad.", FadeIn(signos), run_time=3)
        self.limpiar()
        self.titulo("Potencia, unidades y lectura gráfica")
        ax, g = grafica([0, 6, 1], [0, 3, 1], "s", "F_s", 6.6, 3.4, centro=LEFT * 2.9 + DOWN * 1.0)
        gr = ax.plot(lambda s: 1 + 0.8 * np.sin(s) + 0.15 * s, x_range=[0, 6], color=ROJO)
        area = ax.get_area(gr, x_range=[1, 5], color=ROJO, opacity=0.3)
        txt = VGroup(M(r"P=\frac{\dd A}{\dd t}=\vb F\vb v", size=42, color=ORO),
                     X(r"Unidades: trabajo y energía en \textbf{julios} (J $=$ N$\cdot$m); potencia en "
                       r"\textbf{vatios} (W $=$ J/s).", size=27, ancho=4.8),
                     X(r"$A_{12}=$ \textbf{área} bajo la curva $F_s(s)$. Si $F_s<0$, el área cuenta negativa.",
                       size=27, ancho=4.8, color=ROJO))
        txt.arrange(DOWN, buff=0.35).move_to([4.1, 0.3, 0])
        self.decir("El trabajo por unidad de tiempo es la potencia, que vale efe escalar ve. El trabajo y la energía "
                   "se miden en julios, y la potencia en vatios.", Create(g), Create(gr), FadeIn(txt[:2]), run_time=2.5)
        self.decir("Y gráficamente, el trabajo es el área bajo la curva de la componente tangencial de la fuerza "
                   "frente al camino. Donde la fuerza frena, el área cuenta en negativo.", FadeIn(area), FadeIn(txt[2]))
        self.limpiar()

    # ================================================================== § 21
    def s21(self):
        self.seccion(21, "Fuerzas conservativas")
        self.titulo("Cuatro condiciones que son la misma")
        eqs = VGroup(
            vineta(X(r"El trabajo \textbf{no depende del camino}, sólo de los puntos inicial y final.", size=28, ancho=10.5), color=ORO),
            vineta(X(r"$\displaystyle\oint\vb F\,\dd\vb s=0$ para todo camino cerrado.", size=28, ancho=10.5), color=ORO),
            vineta(X(r"Existe una función $U(\vb r)$ tal que $A_{12}=U_1-U_2$.", size=28, ancho=10.5), color=ORO),
            vineta(X(r"$\vb F=-\nabla U$, \ y por tanto $\nabla\times\vb F=0$ (en un dominio simplemente conexo).",
                     size=28, ancho=10.5), color=ORO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 1.3, 0])
        self.decir("Una fuerza es conservativa si su trabajo no depende del camino, sino sólo de los puntos inicial y "
                   "final.", FadeIn(eqs[0]))
        self.decir("Eso equivale a decir que su trabajo a lo largo de cualquier camino cerrado es nulo. La "
                   "equivalencia es inmediata: si vamos de uno a dos por un camino y volvemos por otro, el trabajo "
                   "total es la diferencia de los dos trabajos, y se anula si y sólo si son iguales.", FadeIn(eqs[1]))
        self.decir("Y eso equivale, a su vez, a que exista una función de la posición cuya diferencia dé el trabajo; "
                   "esa función es la energía potencial, y la fuerza es menos su gradiente. En un dominio simplemente "
                   "conexo, equivale además a que el rotacional de la fuerza sea nulo.", FadeIn(eqs[2]), FadeIn(eqs[3]), run_time=3)
        s = sutileza(r"Las cuatro afirmaciones son \textbf{equivalentes}. Cuál se toma como definición es cuestión de "
                     r"gusto; en los problemas conviene usar la segunda para \emph{descartar} fuerzas (basta un "
                     r"circuito con trabajo no nulo) y la cuarta para \emph{confirmarlas}.", ancho=10.5)
        s.move_to([0, -2.3, 0])
        self.decir("Las cuatro son equivalentes, y en los problemas conviene usar la del camino cerrado para descartar "
                   "fuerzas, porque basta encontrar un circuito con trabajo no nulo, y la del rotacional para "
                   "confirmarlas.", FadeIn(s))
        self.limpiar()
        self.titulo("Las fuerzas centrales son conservativas")
        O = LEFT * 3.6 + DOWN * 0.6
        centro = Dot(O, radius=0.14, color=ORO)
        caminos = VGroup(
            ArcBetweenPoints(O + np.array([1.0, 0.9, 0]), O + np.array([2.6, 1.9, 0]), angle=-1.6, color=AZUL),
            Line(O + np.array([1.0, 0.9, 0]), O + np.array([2.6, 1.9, 0]), color=VERDE),
            VMobject(color=LILA).set_points_smoothly([O + np.array([1.0, 0.9, 0]), O + np.array([0.6, 2.4, 0]),
                                                      O + np.array([2.0, 2.8, 0]), O + np.array([2.6, 1.9, 0])]))
        d1, d2 = Dot(O + np.array([1.0, 0.9, 0]), color=ORO), Dot(O + np.array([2.6, 1.9, 0]), color=ORO)
        rad = VGroup(*[Line(O, O + 3.4 * np.array([np.cos(a), np.sin(a), 0]), color=TENUE, stroke_width=1)
                       for a in np.linspace(0.1, 1.3, 7)])
        circ = VGroup(*[Arc(radius=r, start_angle=0.05, angle=1.35, arc_center=O, color=TENUE, stroke_width=1)
                        for r in (1.3, 2.0, 2.7, 3.3)])
        pasos = [(r"\vb F=f(r)\,\vb e_r", "Una fuerza central está dirigida siempre hacia un mismo punto y su módulo "
                  "sólo depende de la distancia a ese centro."),
                 (r"\vb F\,\dd\vb s=f(r)\,(\vb e_r\,\dd\vb s)=f(r)\,\dd r",
                  "Su trabajo elemental es efe de erre por la proyección del desplazamiento sobre la dirección radial, "
                  "que es exactamente d erre."),
                 (r"A_{12}=\int_{r_1}^{r_2}f(r)\,\dd r",
                  "Al integrar sólo intervienen las distancias inicial y final: el camino ha desaparecido de la "
                  "fórmula. Toda fuerza central es conservativa."),
                 (r"U(r)=-\int f(r)\,\dd r",
                  "Y su energía potencial se obtiene integrando. La gravitación y la fuerza de Coulomb son de este "
                  "tipo, y por eso tienen energía potencial.")]
        self.play(FadeIn(centro), FadeIn(rad), FadeIn(circ), Create(caminos), FadeIn(d1), FadeIn(d2), run_time=2)
        self.cadena(pasos, size=34, x=3.7, ancho=6.4, centro_y=0.0)
        self.limpiar()
        self.titulo("Y el rozamiento no lo es")
        mesa = Line(LEFT * 5.8, RIGHT * 1.0, color=TENUE).shift(DOWN * 1.8)
        bl = bloque(1.0, 0.7, AZUL).next_to(mesa, UP, buff=0).shift(LEFT * 4.5)
        ida = flecha(LEFT * 4.5 + DOWN * 0.8, LEFT * 0.6 + DOWN * 0.8, color=VERDE, grosor=4)
        vuelta = flecha(LEFT * 0.6 + DOWN * 0.3, LEFT * 4.5 + DOWN * 0.3, color=VERDE, grosor=4)
        lid = X(r"ida: $A=-kF_n\,L$", size=26, color=ROJO).next_to(ida, DOWN, buff=0.12)
        lvu = X(r"vuelta: $A=-kF_n\,L$", size=26, color=ROJO).next_to(vuelta, UP, buff=0.12)
        txt = VGroup(
            X(r"El rozamiento se opone \emph{siempre} a la velocidad: su trabajo es \textbf{siempre negativo}.",
              size=28, ancho=5.0),
            M(r"\oint\vb F_{\text{roz}}\,\dd\vb s=-2kF_nL\ne0", size=32, color=ROJO),
            X(r"Cuanto más largo el camino, más trabajo negativo. Es una fuerza \textbf{disipativa}.", size=28, ancho=5.0),
            X(r"La energía que «pierde» no desaparece: se convierte en energía interna (calor). Lo veremos en el § 24.",
              size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.9, 0.6, 0])
        self.decir("El rozamiento, en cambio, se opone siempre a la velocidad, de modo que su trabajo es siempre "
                   "negativo. Si llevamos el bloque de ida y vuelta al mismo punto, el trabajo total no es cero: es "
                   "doblemente negativo.", Create(mesa), FadeIn(bl), GrowArrow(ida), GrowArrow(vuelta),
                   FadeIn(lid), FadeIn(lvu), FadeIn(txt[:2]), run_time=3)
        self.decir("El trabajo depende de la longitud del camino, no sólo de los extremos. Es una fuerza disipativa. "
                   "Pero la energía que parece perderse no desaparece: se transforma en energía interna, y a eso "
                   "llegaremos en el parágrafo veinticuatro.", FadeIn(txt[2:]), run_time=2.5)
        self.limpiar()
        self.complemento()
        giro = marco(VGroup(
            T("Un tercer tipo: fuerzas giroscópicas", size=28, color=CIAN, bold=True),
            X(r"Hay fuerzas que dependen de la velocidad pero son \emph{siempre perpendiculares} a ella: la fuerza "
              r"magnética $q[\vb v\vb B]$ y la de Coriolis (§ 34).", size=28, ancho=10.0),
            X(r"No son conservativas (dependen de $\vb v$, no sólo de $\vb r$), pero \textbf{no hacen trabajo}: no "
              r"alteran la energía. Curvan la trayectoria sin acelerar ni frenar.", size=28, ancho=10.0, color=CIAN),
        ).arrange(DOWN, buff=0.25), color=CIAN)
        giro.move_to([0, 0.4, 0])
        self.decir("Y existe una tercera categoría que conviene conocer: las fuerzas giroscópicas. Dependen de la "
                   "velocidad, así que no son conservativas, pero son siempre perpendiculares a ella y por tanto no "
                   "hacen trabajo. La fuerza magnética y la de Coriolis son de este tipo: curvan la trayectoria sin "
                   "acelerar ni frenar el cuerpo.", FadeIn(giro), run_time=3.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 22
    def s22(self):
        self.seccion(22, "Energía potencial en un campo exterior de fuerzas")
        pasos = [(r"A_{12}=U_1-U_2",
                  "Si la fuerza es conservativa, su trabajo se escribe como la diferencia de valores de una función de "
                  "la posición. A esa función la llamamos energía potencial."),
                 (r"U\to U+\text{const}\ \text{no cambia nada}",
                  "Está definida salvo una constante aditiva, porque sólo intervienen diferencias. El cero de energía "
                  "potencial se elige por comodidad, y ninguna magnitud física depende de esa elección."),
                 (r"\dd A=\vb F\,\dd\vb s=-\dd U",
                  "En forma diferencial, el trabajo elemental es menos la diferencial de u."),
                 (r"F_x\,\dd x+F_y\,\dd y+F_z\,\dd z=-\left(\frac{\partial U}{\partial x}\dd x+"
                  r"\frac{\partial U}{\partial y}\dd y+\frac{\partial U}{\partial z}\dd z\right)",
                  "Escribiendo los dos miembros en componentes, e igualando término a término, porque los "
                  "desplazamientos son arbitrarios e independientes..."),
                 (r"\vb F=-\nabla U",
                  "...resulta que la fuerza es menos el gradiente de la energía potencial. Toda la información sobre "
                  "la fuerza, que es un vector, está contenida en una sola función escalar.")]
        self.cadena(pasos, size=34, centro_y=-0.1)
        self.limpiar()
        self.titulo("Qué es el gradiente, visto")
        C = LEFT * 3.4 + DOWN * 0.5
        niveles = VGroup()
        for i, c in enumerate([0.3, 0.8, 1.5, 2.4, 3.5]):
            e = Ellipse(width=2 * np.sqrt(c / 0.32), height=2 * np.sqrt(c / 0.75),
                        color=interpolate_color(ManimColor(AZUL), ManimColor(ROJO), i / 4), stroke_width=2.5).move_to(C)
            niveles.add(e)
        fl = VGroup()
        for ang in np.linspace(0, 2 * PI, 9)[:-1]:
            c = 2.4
            p = C + np.array([np.sqrt(c / 0.32) * np.cos(ang), np.sqrt(c / 0.75) * np.sin(ang), 0])
            gr = np.array([0.64 * (p[0] - C[0]), 1.5 * (p[1] - C[1]), 0])
            fl.add(flecha(p, p - gr / np.linalg.norm(gr) * 0.85, color=VERDE, grosor=3))
        txt = VGroup(
            X(r"Las curvas $U=$ const son las \textbf{equipotenciales}.", size=28, ancho=5.0),
            X(r"$\nabla U$ apunta hacia donde $U$ \emph{crece más deprisa}, y su módulo mide la rapidez de ese "
              r"crecimiento.", size=28, ancho=5.0),
            X(r"Por tanto {\color[HTML]{81C784}$\vb F=-\nabla U$} es \textbf{perpendicular} a las equipotenciales y "
              r"apunta hacia $U$ menor: «cuesta abajo».", size=28, ancho=5.0, color=VERDE),
            X(r"Moverse sobre una equipotencial no cuesta trabajo.", size=27, ancho=5.0, color=CIAN),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([3.9, 0.2, 0])
        self.decir("Visualicemos el gradiente, porque es la herramienta que más se usa y la que peor se entiende. Las "
                   "curvas donde la energía potencial es constante son las equipotenciales; aquí, un pozo con el "
                   "mínimo en el centro.", LaggedStart(*[Create(n) for n in niveles], lag_ratio=0.2), FadeIn(txt[0]), run_time=2.5)
        self.decir("El gradiente apunta hacia donde u crece más deprisa, y su módulo mide esa rapidez. Como la fuerza "
                   "es menos el gradiente, resulta perpendicular a las equipotenciales y apunta cuesta abajo.",
                   FadeIn(txt[1]), LaggedStart(*[GrowArrow(f) for f in fl], lag_ratio=0.1), FadeIn(txt[2]), run_time=3)
        self.decir("Y una consecuencia práctica: moverse a lo largo de una equipotencial no cuesta trabajo. Por eso un "
                   "satélite en órbita circular no gasta energía, y por eso los caminos de montaña siguen las curvas "
                   "de nivel.", FadeIn(txt[3]))
        self.limpiar()
        self.titulo("Los tres casos que usarás siempre")
        t = tabla([[r"Gravedad uniforme", r"$U=mgh$", r"$F_z=-mg$"],
                   [r"Resorte", r"$U=\dfrac{kx^2}{2}$", r"$F_x=-kx$"],
                   [r"Gravitación", r"$U=-\gamma\dfrac{mM}{r}$", r"$F_r=-\gamma\dfrac{mM}{r^2}$"]],
                  cabeceras=["Campo", "Energía potencial", r"Fuerza $=-\nabla U$"],
                  colores=[ORO, TEXTO, VERDE], size=30)
        ajustar(t, ancho=12.0, alto=3.4, centro=np.array([0, 1.0, 0]))
        self.decir("Éstos son los tres casos que aparecerán una y otra vez. Comprueba en cada fila que derivando la "
                   "energía potencial y cambiando el signo se recupera la fuerza. En la gravitación se elige el cero "
                   "en el infinito, y por eso la energía potencial es negativa: hay que hacer trabajo positivo para "
                   "alejar los cuerpos.", FadeIn(t), run_time=3.5)
        cons = VGroup(M(r"A_{12}=T_2-T_1\quad\text{y}\quad A_{12}=U_1-U_2", size=38),
                      M(r"\Longrightarrow\quad T_1+U_1=T_2+U_2\quad\Longrightarrow\quad T+U=\text{const}", size=38, color=ORO))
        cons.arrange(DOWN, buff=0.3).move_to([0, -2.0, 0])
        self.decir("Y juntando el teorema de la energía cinética con la definición de energía potencial sale, en dos "
                   "líneas, la primera forma de la ley de conservación de la energía: si sólo actúan fuerzas "
                   "conservativas, te más u no cambia.", FadeIn(cons), run_time=2.5)
        self.limpiar()

    # ================================================================== § 23
    def s23(self):
        self.seccion(23, "Energía potencial de interacción")
        self.titulo("Cuando la fuerza no viene de fuera")
        c1 = Dot(LEFT * 4.0 + UP * 0.6, radius=0.2, color=AZUL)
        c2 = Dot(LEFT * 0.4 + DOWN * 0.9, radius=0.25, color=ROJO)
        lin = DashedLine(c1.get_center(), c2.get_center(), color=TENUE)
        dvec = c2.get_center() - c1.get_center()
        f12 = flecha(c1.get_center(), c1.get_center() + dvec * 0.3, color=AZUL)
        f21 = flecha(c2.get_center(), c2.get_center() - dvec * 0.3, color=ROJO)
        lr = M("r_{12}", size=32).move_to((c1.get_center() + c2.get_center()) / 2 + UP * 0.45)
        pasos = [(r"\dd A_{\text{int}}=\vb F_{12}\,\dd\vb r_1+\vb F_{21}\,\dd\vb r_2",
                  "El trabajo de las dos fuerzas internas es la suma de cada fuerza por el desplazamiento de su "
                  "partícula."),
                 (r"=\vb F_{12}\,\dd(\vb r_1-\vb r_2)",
                  "Usando la tercera ley, efe dos uno es menos efe uno dos, y los dos términos se combinan en uno solo "
                  "que depende del vector que une las partículas."),
                 (r"=f(r_{12})\,\dd r_{12}=-\dd U(r_{12})",
                  "Y si la fuerza es central, el mismo argumento del parágrafo veintiuno nos dice que esto es la "
                  "diferencial de una función de la distancia entre ellas."),
                 (r"U_{\text{int}}=\frac12\sum_{i\ne k}U_{ik}(r_{ik})",
                  "Para ene partículas, la energía potencial de interacción es la suma sobre todos los pares. El "
                  "factor un medio evita contar cada par dos veces.")]
        self.play(FadeIn(c1), FadeIn(c2), Create(lin), GrowArrow(f12), GrowArrow(f21), FadeIn(lr), run_time=1.5)
        self.cadena(pasos, size=32, x=3.4, ancho=6.8, centro_y=0.0)
        s = sutileza(r"Diferencia clave: $U_{\text{ext}}$ depende de \emph{dónde está} el sistema; $U_{\text{int}}$ "
                     r"depende sólo de \emph{cómo están colocadas sus partes entre sí}. Trasladar o girar el sistema "
                     r"entero no cambia $U_{\text{int}}$: ahí está, otra vez, la simetría del espacio.", ancho=10.0, size=25)
        s.move_to([0, -2.6, 0])
        self.decir("Y aquí una diferencia que conviene tener clara. La energía potencial externa depende de dónde está "
                   "el sistema; la interna depende sólo de cómo están colocadas sus partes unas respecto de otras. "
                   "Trasladar o girar el sistema entero no cambia la energía interna. Ahí aparece de nuevo la simetría "
                   "del espacio.", FadeIn(s))
        self.limpiar()

    # ================================================================== § 24
    def s24(self):
        self.seccion(24, "Principio de conservación de la energía")
        pasos = [(r"\Delta T=A_{\text{int}}+A_{\text{ext}}^{\text{cons}}+A_{\text{nc}}",
                  "Para un sistema, el incremento de la energía cinética total es el trabajo de todas las fuerzas: las "
                  "internas, las externas conservativas y las no conservativas."),
                 (r"A_{\text{int}}=-\Delta U_{\text{int}},\qquad A_{\text{ext}}^{\text{cons}}=-\Delta U_{\text{ext}}",
                  "Los dos primeros trabajos se escriben como menos la variación de las energías potenciales "
                  "correspondientes."),
                 (r"\Delta\left(T+U_{\text{int}}+U_{\text{ext}}\right)=A_{\text{nc}}",
                  "Pasando todo al primer miembro, la variación de la suma de los tres términos es el trabajo de las "
                  "fuerzas no conservativas."),
                 (r"E\equiv T+U_{\text{int}}+U_{\text{ext}}:\quad \Delta E=A_{\text{nc}}",
                  "A esa suma la llamamos energía mecánica total."),
                 (r"A_{\text{nc}}=0\ \Longrightarrow\ E=\text{const}",
                  "Y si no hay fuerzas no conservativas, la energía mecánica se conserva. Fíjate en que no hemos "
                  "supuesto nada sobre las fuerzas internas salvo que sean centrales.")]
        self.cadena(pasos, size=34, centro_y=-0.1)
        self.limpiar()
        self.titulo("El péndulo: la energía cambia de forma, no de valor")
        piv = LEFT * 2.6 + UP * 2.3
        L = 3.4
        th0 = 0.85
        t = ValueTracker(0)
        amort = ValueTracker(0)

        def theta():
            return th0 * np.exp(-amort.get_value() * t.get_value()) * np.cos(1.6 * t.get_value())

        def pend():
            th = theta()
            p = piv + L * np.array([np.sin(th), -np.cos(th), 0])
            return VGroup(Line(piv, p, color=TENUE), Dot(p, radius=0.19, color=AZUL))
        pd = always_redraw(pend)
        techo = Line(piv + LEFT * 0.8, piv + RIGHT * 0.8, color=TENUE, stroke_width=6)
        base = RIGHT * 2.4 + DOWN * 2.7
        Emax = 1 - np.cos(th0)

        def valores():
            th = theta()
            tt = t.get_value()
            Eact = 1 - np.cos(th0 * np.exp(-amort.get_value() * tt))
            U = 1 - np.cos(th)
            return [max(Eact - U, 0), U, Emax - Eact]
        br, et = barras(valores, ["T", "U", "Q"], [VERDE, AZUL, ROJO], base, alto_max=3.6, val_max=Emax, sep=1.3)
        suma = always_redraw(lambda: Line(base + LEFT * 0.45 + UP * 3.6, base + RIGHT * 3.05 + UP * 3.6,
                                          color=ORO, stroke_width=3))
        lsum = M(r"E_{\text{total}}", size=28, color=ORO).move_to(base + RIGHT * 4.0 + UP * 3.6)
        self.decir("Veámoslo en un péndulo. Las barras muestran la energía cinética, la potencial y, en rojo, la "
                   "energía disipada. Sin rozamiento, la energía pasa de una forma a otra pero la suma, la línea "
                   "dorada, no se mueve.", FadeIn(techo), FadeIn(pd), FadeIn(br), FadeIn(et), FadeIn(suma), FadeIn(lsum))
        self.play(t.animate.set_value(2 * 2 * PI / 1.6), run_time=6.5, rate_func=linear)
        t.set_value(0)
        amort.set_value(0.17)
        with self.voz("Añadamos ahora rozamiento. La energía mecánica disminuye, pero fíjate en la barra roja: lo que "
                      "pierde la mecánica lo gana el calor, y la línea dorada sigue sin moverse. Esto es lo que "
                      "convierte la conservación de la energía mecánica en una ley general de conservación de la "
                      "energía, válida también cuando hay disipación.") as d:
            self.play(t.animate.set_value(d), run_time=d, rate_func=linear)
        pd.clear_updaters()
        br.clear_updaters()
        suma.clear_updaters()
        self.limpiar()
        s = marco(VGroup(
            X(r"\textbf{Ley general de conservación de la energía}: la energía no se crea ni se destruye; sólo se "
              r"transforma de una clase en otra y pasa de unos cuerpos a otros.", size=29, ancho=10.5),
            X(r"La mecánica sólo ve una parte del balance. Cuando aparece rozamiento, hay que incluir la energía "
              r"interna de los cuerpos: eso ya es termodinámica.", size=28, ancho=10.5, color=CIAN),
        ).arrange(DOWN, buff=0.25), color=ORO)
        s.move_to([0, 0.4, 0])
        self.decir("Enunciada en general: la energía no se crea ni se destruye, sólo se transforma y pasa de unos "
                   "cuerpos a otros. La mecánica ve sólo una parte del balance; cuando hay rozamiento hay que incluir "
                   "la energía interna, y eso ya es termodinámica.", FadeIn(s), run_time=3)
        self.limpiar()

    # ================================================================== § 25
    def s25(self):
        self.seccion(25, "Energía de la deformación elástica")
        ax, g = grafica([0, 4, 1], [0, 4, 1], "x", "F=kx", 5.0, 3.8, centro=LEFT * 3.4 + DOWN * 0.6)
        gr = ax.plot(lambda x: 0.9 * x, x_range=[0, 3.8], color=ROJO)
        area = ax.get_area(gr, x_range=[0, 3], color=ORO, opacity=0.4)
        pasos = [(r"A=\int_0^x kx'\,\dd x'=\frac{kx^2}{2}",
                  "Para estirar un resorte hay que vencer una fuerza que crece linealmente. El trabajo es el área del "
                  "triángulo: ka equis cuadrado medios. Fíjate en el factor un medio: es el error más común, "
                  "multiplicar la fuerza final por el desplazamiento."),
                 (r"U=\frac{kx^2}{2}=\frac{ES}{2l_0}(\Delta l)^2",
                  "Ese trabajo queda almacenado como energía potencial elástica. Sustituyendo la rigidez de una barra, "
                  "e ese sobre ele cero, queda en función del alargamiento."),
                 (r"U=\frac{E\varepsilon^2}{2}\,(Sl_0)=\frac{E\varepsilon^2}{2}\,V",
                  "Y reordenando aparece el volumen de la barra multiplicando a todo lo demás."),
                 (r"u=\frac{U}{V}=\frac{E\varepsilon^2}{2}=\frac{\sigma^2}{2E}",
                  "Eso sugiere hablar de densidad de energía: energía por unidad de volumen, que ya no depende del "
                  "tamaño de la pieza sino sólo del material y de la deformación."),
                 (r"u=\frac{G\gamma^2}{2}\quad(\text{cizalladura})",
                  "Para la cizalladura sale la fórmula análoga con el módulo ge. La energía está repartida por todo el "
                  "volumen del cuerpo deformado, y ésta es la idea que en electromagnetismo llevará a la densidad de "
                  "energía del campo.")]
        self.play(Create(g), Create(gr), FadeIn(area), run_time=1.5)
        self.cadena(pasos, size=32, x=3.6, ancho=6.8, centro_y=0.0)
        self.limpiar()

    # ================================================================== § 26
    def s26(self):
        self.seccion(26, "Condiciones de equilibrio de un sistema mecánico")
        self.titulo("Todo lo que dice la curva U(x)")
        ax, g = grafica([0, 10, 1], [0, 5, 1], "x", "U", 11.5, 4.4, centro=DOWN * 0.8)

        def U(x):
            return 2.6 + 1.4 * np.sin(0.95 * x - 0.6) + 0.036 * (x - 5) ** 2
        gr = ax.plot(U, x_range=[0.2, 9.8], color=AZUL, stroke_width=4)
        eq = M(r"F_x=-\frac{\dd U}{\dd x}", size=38).to_corner(UR, buff=0.7).shift(DOWN * 0.3)
        self.decir("Para un sistema con un solo grado de libertad, la curva de energía potencial lo dice casi todo. La "
                   "fuerza es menos la pendiente: empuja siempre cuesta abajo, y su módulo es tanto mayor cuanto más "
                   "inclinada está la curva.", Create(g), Create(gr), Write(eq), run_time=2.5)
        xs = np.linspace(0.3, 9.7, 3000)
        dU = np.gradient(U(xs), xs)
        ext = [xs[i] for i in range(1, len(xs)) if np.sign(dU[i]) != np.sign(dU[i - 1])]
        marcas = VGroup()
        for x in ext:
            d2 = (U(x + 0.01) - 2 * U(x) + U(x - 0.01)) / 1e-4
            col = VERDE if d2 > 0 else ROJO
            marcas.add(VGroup(Dot(ax.c2p(x, U(x)), color=col, radius=0.08),
                              T("estable" if d2 > 0 else "inestable", size=20, color=col)
                              .next_to(ax.c2p(x, U(x)), DOWN if d2 > 0 else UP, buff=0.15)))
        self.decir("Donde la pendiente es cero no hay fuerza: son las posiciones de equilibrio. En un mínimo el "
                   "equilibrio es estable, porque cualquier desplazamiento genera una fuerza que devuelve el cuerpo. "
                   "En un máximo es inestable: la fuerza lo aleja todavía más.", FadeIn(marcas), run_time=3)
        cond = tabla([[r"$\dfrac{\dd U}{\dd x}=0$, \ $\dfrac{\dd^2U}{\dd x^2}>0$", r"mínimo", r"\textbf{estable}"],
                      [r"$\dfrac{\dd U}{\dd x}=0$, \ $\dfrac{\dd^2U}{\dd x^2}<0$", r"máximo", r"\textbf{inestable}"]],
                     colores=[TEXTO, TENUE, VERDE], size=28)
        ajustar(cond, ancho=9.0, alto=1.8, centro=np.array([0, -2.9, 0]))
        self.play(FadeIn(cond), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(cond), FadeOut(eq), run_time=0.5)
        E = 3.55
        lineaE = DashedLine(ax.c2p(0.2, E), ax.c2p(9.8, E), color=ORO)
        lE = M("E", size=32, color=ORO).next_to(lineaE, RIGHT, buff=0.1)
        pozo = [x for x in ext if (U(x + 0.01) - 2 * U(x) + U(x - 0.01)) > 0]
        x0 = pozo[0]
        izq = max([xx for xx in xs if xx < x0 and U(xx) >= E], default=0.3)
        der = min([xx for xx in xs if xx > x0 and U(xx) >= E], default=9.7)
        ret = VGroup(DashedLine(ax.c2p(izq, 0), ax.c2p(izq, E), color=TENUE),
                     DashedLine(ax.c2p(der, 0), ax.c2p(der, E), color=TENUE))
        tt = ValueTracker(0)

        def xpos():
            s_ = (np.sin(tt.get_value()) + 1) / 2
            return izq + 0.02 + (der - izq - 0.04) * (3 * s_ * s_ - 2 * s_ ** 3)
        bola = always_redraw(lambda: Dot(ax.c2p(xpos(), U(xpos())), radius=0.12, color=ORO))
        tbar = always_redraw(lambda: Line(ax.c2p(xpos(), U(xpos())), ax.c2p(xpos(), E), color=VERDE, stroke_width=6))
        lT = always_redraw(lambda: M("T", size=26, color=VERDE).next_to(tbar, RIGHT, buff=0.08))
        self.decir("Demos ahora al cuerpo una energía total e, la línea dorada. Como la energía cinética es la "
                   "diferencia entre e y u, y no puede ser negativa, el cuerpo sólo puede estar donde la curva queda "
                   "por debajo de la línea.", Create(lineaE), FadeIn(lE), FadeIn(bola), FadeIn(tbar), FadeIn(lT))
        with self.voz("Queda atrapado entre dos puntos de retorno, donde u iguala a e y la velocidad se anula. Es un "
                      "pozo de potencial, y el movimiento es finito. La barra verde es la energía cinética: máxima en "
                      "el fondo del pozo y nula en los extremos. Si la energía superara la barrera, el movimiento sería "
                      "infinito y el cuerpo escaparía.") as d:
            self.play(Create(ret), run_time=0.8)
            self.play(tt.animate.set_value(3 * PI), run_time=max(d - 1.2, 6), rate_func=linear)
        for m in (bola, tbar, lT):
            m.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("Por qué todas las oscilaciones pequeñas son armónicas")
        pasos = [(r"U(x)=U(x_0)+U'(x_0)(x-x_0)+\tfrac12U''(x_0)(x-x_0)^2+\dots",
                  "Desarrollemos la energía potencial en serie de Taylor alrededor de un mínimo."),
                 (r"U'(x_0)=0\ \text{(es un mínimo)}",
                  "El término lineal se anula, precisamente porque estamos en un punto de equilibrio."),
                 (r"U(x)\approx U(x_0)+\tfrac12k\,(x-x_0)^2,\qquad k\equiv U''(x_0)>0",
                  "Queda una parábola, con una constante ka que es la segunda derivada y es positiva por ser un "
                  "mínimo."),
                 (r"F_x=-k\,(x-x_0)\ \Rightarrow\ \text{oscilación armónica de }\ \omega_0=\sqrt{k/m}",
                  "Y la fuerza resulta proporcional al desplazamiento y opuesta a él: exactamente la de un resorte. "
                  "Por eso toda oscilación pequeña alrededor de cualquier equilibrio estable es armónica, sea un "
                  "péndulo, una molécula o un puente. Es el contenido del capítulo siete.")]
        self.cadena(pasos, size=34, centro_y=0.1)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 27
    def s27(self):
        self.seccion(27, "Principio de conservación de la cantidad de movimiento")
        pasos = [(r"\frac{\dd\vb p_i}{\dd t}=\sum_{k\ne i}\vb F_{ik}+\vb F_i^{\text{ext}}",
                  "Escribimos la segunda ley para cada una de las ene partículas: las fuerzas internas que le hacen "
                  "las demás, más la fuerza externa."),
                 (r"\frac{\dd}{\dd t}\sum_i\vb p_i=\sum_i\sum_{k\ne i}\vb F_{ik}+\sum_i\vb F_i^{\text{ext}}",
                  "Sumamos las ene ecuaciones."),
                 (r"\sum_i\sum_{k\ne i}\vb F_{ik}=0\quad\text{(tercera ley, por pares)}",
                  "Y ahora el paso decisivo: en la doble suma, cada fuerza aparece junto a su reacción. Por la tercera "
                  "ley, cada par suma cero, y toda la doble suma se anula."),
                 (r"\frac{\dd\vb p}{\dd t}=\sum\vb F^{\text{ext}}",
                  "Queda que la derivada de la cantidad de movimiento total es la suma de las fuerzas externas. Las "
                  "internas, por intensas que sean, no pueden cambiarla."),
                 (r"\text{Sistema cerrado:}\quad \vb p=\sum m_i\vb v_i=\text{const}",
                  "Y en un sistema cerrado se conserva.")]
        self.cadena(pasos, size=34, centro_y=-0.2)
        self.limpiar()
        parc = marco(VGroup(
            T("Conservación parcial", size=28, color=CIAN, bold=True),
            X(r"Aunque el sistema \emph{no} sea cerrado, si la suma de las fuerzas externas tiene proyección nula "
              r"sobre un eje, se conserva esa componente de $\vb p$.", size=28, ancho=10.0),
            X(r"Ejemplo: en una explosión sobre el suelo, $p_x$ se conserva aunque la gravedad y la normal actúen en "
              r"vertical.", size=27, ancho=10.0, color=TENUE),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        parc.move_to([0, 2.0, 0])
        self.decir("Un detalle muy útil en problemas: aunque el sistema no sea cerrado, si las fuerzas externas no "
                   "tienen componente sobre un eje, la componente de pe sobre ese eje se conserva. Por eso en una "
                   "explosión cerca del suelo se conserva la componente horizontal, aunque la gravedad actúe.",
                   FadeIn(parc), run_time=3)
        eqs = VGroup(M(r"\vb r_C=\frac{\sum m_i\vb r_i}{m},\qquad m=\sum m_i", size=38),
                     M(r"\vb p=m\vb v_C", size=42, color=ORO),
                     M(r"m\vb w_C=\sum\vb F^{\text{ext}}", size=44, color=ORO))
        eqs.arrange(DOWN, buff=0.3).move_to([0, -1.2, 0])
        self.decir("Definamos ahora el centro de masas, el promedio de las posiciones pesado por las masas. Derivando, "
                   "la cantidad de movimiento del sistema es la masa total por la velocidad del centro de masas. Y "
                   "derivando otra vez: el centro de masas se mueve como un punto material con toda la masa, sometido "
                   "a la resultante de las fuerzas externas.", FadeIn(eqs), run_time=3.5)
        self.limpiar()
        self.titulo("La prueba visual: un proyectil que explota")
        g = 1.6
        O = LEFT * 6.1 + DOWN * 3.2
        vx, vy = 2.05, 3.2
        te = 1.8
        tt = ValueTracker(0)

        def cm(t):
            return O + np.array([vx * t, vy * t - g * t * t / 2, 0])
        parab = ParametricFunction(cm, t_range=[0, 3.95, 0.02], color=TENUE, stroke_width=2).set_stroke(opacity=0.55)
        m1, m2 = 1.0, 2.0
        dv1 = np.array([1.5, 0.9, 0])
        dv2 = -m1 / m2 * dv1

        def frag(dv):
            def pos(t):
                if t < te:
                    return cm(t)
                q = cm(t) + dv * (t - te)
                q[1] = max(q[1], O[1])
                return q
            return pos
        p1, p2 = frag(dv1), frag(dv2)
        d1 = always_redraw(lambda: Dot(p1(tt.get_value()), radius=0.09, color=AZUL))
        d2 = always_redraw(lambda: Dot(p2(tt.get_value()), radius=0.13, color=ROJO))
        c = always_redraw(lambda: Cross(scale_factor=0.13, stroke_color=ORO, stroke_width=5).move_to(cm(tt.get_value())))
        tr1 = TracedPath(lambda: p1(tt.get_value()), stroke_color=AZUL, stroke_width=2)
        tr2 = TracedPath(lambda: p2(tt.get_value()), stroke_color=ROJO, stroke_width=2)
        suelo = Line(O + LEFT * 0.4, O + RIGHT * 13, color=TENUE)
        self.add(tr1, tr2)
        with self.voz("Un proyectil explota en pleno vuelo. Las fuerzas de la explosión son internas, enormes pero "
                      "internas, así que no pueden alterar el movimiento del centro de masas. La cruz dorada sigue "
                      "exactamente la misma parábola que habría seguido el proyectil intacto, como si nada hubiera "
                      "pasado. Es una de las predicciones más contraintuitivas y más exactas de la mecánica.") as d:
            self.play(Create(suelo), Create(parab), FadeIn(d1), FadeIn(d2), FadeIn(c), run_time=1)
            self.play(tt.animate.set_value(3.9), run_time=min(8, d - 1.2), rate_func=linear)
        for m in (d1, d2, c, tr1, tr2):
            m.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("El cohete: Tsiolkovski")
        pasos = [(r"m\,\dd\vb v=-\vb u\,\dd m",
                  "En el espacio libre, el sistema cohete más gases es cerrado. Si en un instante se expulsa una masa "
                  "d eme con velocidad u relativa al cohete, la conservación de la cantidad de movimiento da esta "
                  "relación. Ojo al signo: d eme es negativa, porque el cohete pierde masa."),
                 (r"\dd v=-u\,\frac{\dd m}{m}",
                  "Separamos variables proyectando sobre la dirección del movimiento."),
                 (r"v=u\ln\frac{m_0}{m}",
                  "E integramos desde la masa inicial hasta la final: la fórmula de Tsiolkovski."),
                 (r"\frac{m_0}{m}=\ee^{v/u}",
                  "Escrita al revés, es demoledora. Como la dependencia es exponencial, alcanzar una velocidad igual "
                  "a la de los gases ya exige que el sesenta y tres por ciento de la masa inicial sea combustible; el "
                  "doble, el ochenta y seis por ciento; el triple, el noventa y cinco. Por eso los cohetes son, casi "
                  "todo, depósito, y por eso se construyen por etapas.")]
        self.cadena(pasos, size=38, centro_y=0.0)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 28
    def s28(self):
        self.seccion(28, "Choque de dos cuerpos")
        self.titulo("Dos casos límite")
        izq = VGroup(T("Perfectamente inelástico", size=27, color=ROJO, bold=True),
                     X(r"Los cuerpos quedan unidos. Sólo se conserva $\vb p$.", size=27, ancho=4.4),
                     M(r"\vb v=\frac{m_1\vb v_1+m_2\vb v_2}{m_1+m_2}=\vb v_C", size=30))
        izq.arrange(DOWN, buff=0.25)
        der = VGroup(T("Perfectamente elástico", size=27, color=VERDE, bold=True),
                     X(r"No hay deformación residual. Se conservan $\vb p$ \emph{y} $T$.", size=27, ancho=4.4),
                     M(r"v_1'=\frac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}", size=26))
        der.arrange(DOWN, buff=0.25)
        self.dos_columnas(izq, der, ("", ""), (ROJO, VERDE),
                          narr="Los choques son el laboratorio natural de las leyes de conservación, porque las fuerzas "
                               "durante el impacto son desconocidas y enormes, y aun así podemos predecir el "
                               "resultado. Hay dos casos límite: el perfectamente inelástico, en que los cuerpos quedan "
                               "unidos y sólo se conserva la cantidad de movimiento, y el perfectamente elástico, en "
                               "que se conservan además la energía cinética.")
        self.limpiar()
        self.titulo("Choque inelástico: cuánta energía se pierde")
        suelo = Line(LEFT * 6.8, RIGHT * 6.8, color=TENUE).shift(UP * 0.6)
        tt = ValueTracker(0)
        m1, m2, v1, v2 = 1.0, 2.0, 2.0, -0.5
        V = (m1 * v1 + m2 * v2) / (m1 + m2)
        tc = 1.4
        x1i, x2i = -4.6, -4.6 + 1.5 + (v1 - v2) * tc

        def xs(t):
            if t < tc:
                return x1i + v1 * t, x2i + v2 * t
            return x1i + v1 * tc + V * (t - tc), x2i + v2 * tc + V * (t - tc)
        b1 = always_redraw(lambda: bloque(1.2, 0.8, AZUL, "m_1").next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[0]))
        b2 = always_redraw(lambda: bloque(1.6, 1.0, ROJO, "m_2").next_to(suelo, UP, buff=0).set_x(xs(tt.get_value())[1]))
        pasos = [(r"m_1\vb v_1+m_2\vb v_2=(m_1+m_2)\vb v",
                  "La conservación de la cantidad de movimiento da directamente la velocidad común, que resulta ser la "
                  "del centro de masas: era de esperar, porque el centro de masas nunca se entera del choque."),
                 (r"T_{\text{perd}}=\frac12\,\frac{m_1m_2}{m_1+m_2}\,(\vb v_1-\vb v_2)^2",
                  "Calculando la energía cinética antes y después, la diferencia es esta expresión, siempre positiva."),
                 (r"=\frac{\mu\,v_{\text{rel}}^2}{2},\qquad \mu=\frac{m_1m_2}{m_1+m_2}",
                  "La combinación de masas que aparece es la masa reducida, que volveremos a encontrar en el parágrafo "
                  "treinta y uno. Lo que se pierde es, exactamente, la energía cinética del movimiento relativo."),
                 (r"\text{Si }m_2\gg m_1:\ T_{\text{perd}}\to T_1\ \ \text{(se pierde \emph{todo})}",
                  "Y de aquí un resultado práctico: al clavar un clavo, interesa un martillo mucho más pesado que el "
                  "clavo, porque entonces casi toda la energía se emplea en deformar. Al forjar sobre un yunque, "
                  "interesa lo contrario.")]
        self.play(Create(suelo), FadeIn(b1), FadeIn(b2), run_time=1)
        self.play(tt.animate.set_value(3.0), run_time=3.2, rate_func=linear)
        b1.clear_updaters()
        b2.clear_updaters()
        self.cadena(pasos, size=32, centro_y=-1.2, ancho=12.0)
        self.limpiar()
        self.titulo("Choque elástico central: tres casos que hay que saber")
        eqs = VGroup(M(r"m_1v_1+m_2v_2=m_1v_1'+m_2v_2'", size=34),
                     M(r"\frac{m_1v_1^2}{2}+\frac{m_2v_2^2}{2}=\frac{m_1v_1'^2}{2}+\frac{m_2v_2'^2}{2}", size=34))
        eqs.arrange(DOWN, buff=0.25).move_to([0, 2.1, 0])
        self.decir("En el choque elástico central tenemos dos ecuaciones: cantidad de movimiento y energía cinética. "
                   "Resolver el sistema es un ejercicio de álgebra que conviene hacer una vez en la vida.", FadeIn(eqs), run_time=2.5)
        casos = VGroup(
            marco(VGroup(M(r"m_1=m_2", size=34, color=ORO),
                         X(r"\textbf{Intercambian velocidades}. La que llega se para; la que estaba quieta sale "
                           r"disparada. Es la base del péndulo de Newton.", size=26, ancho=3.5)).arrange(DOWN, buff=0.2), color=ORO),
            marco(VGroup(M(r"m_2\gg m_1,\ v_2=0", size=30, color=AZUL),
                         X(r"$v_1'\approx-v_1$: rebote contra una pared, sin pérdida de rapidez.", size=26, ancho=3.5)
                         ).arrange(DOWN, buff=0.2), color=AZUL),
            marco(VGroup(M(r"m_1\gg m_2,\ v_2=0", size=30, color=VERDE),
                         X(r"$v_1'\approx v_1$ y $v_2'\approx2v_1$: el ligero sale al \textbf{doble} de velocidad.",
                           size=26, ancho=3.5)).arrange(DOWN, buff=0.2), color=VERDE),
        ).arrange(RIGHT, buff=0.35).move_to([0, -0.6, 0])
        self.decir("De la solución general conviene memorizar tres casos. Si las masas son iguales, intercambian las "
                   "velocidades: la que llega se detiene y la otra sale disparada. Si el blanco es mucho más pesado, "
                   "el proyectil rebota con la misma rapidez. Y si el blanco es mucho más ligero, sale despedido al "
                   "doble de la velocidad del proyectil, que apenas se entera.",
                   LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in casos], lag_ratio=0.3), run_time=4)
        nota = X(r"El tercer caso explica por qué en un reactor nuclear se usa agua o grafito para frenar neutrones: "
                 r"el moderador eficaz tiene núcleos de masa \emph{parecida} a la del neutrón, como el hidrógeno. "
                 r"Contra el plomo, el neutrón rebotaría casi sin perder energía.", size=27, ancho=11.5, color=CIAN)
        nota.move_to([0, -2.8, 0])
        self.decir("El segundo caso explica algo importante: para frenar neutrones en un reactor se usa agua o "
                   "grafito, no plomo. Un neutrón que choca contra un núcleo pesado rebota sin perder energía; contra "
                   "un núcleo de masa parecida, como el hidrógeno, se la cede casi toda.", FadeIn(nota))
        self.limpiar()
        self.complemento()
        self.titulo("El truco del sistema del centro de masas")
        C1, C2 = LEFT * 3.5, RIGHT * 3.5
        y0 = 0.6
        txt = VGroup(
            X(r"En el sistema del centro de masas, $\vb p_{\text{total}}=0$ \emph{siempre}: las dos partículas llegan "
              r"y salen con cantidades de movimiento opuestas.", size=27, ancho=5.3),
            X(r"Si el choque es elástico, además $|\vb p_1|$ no cambia: el choque \textbf{sólo gira} los vectores.",
              size=27, ancho=5.3, color=VERDE),
            X(r"Por eso en ese sistema el problema es trivial, y basta volver al laboratorio sumando $\vb v_C$.",
              size=27, ancho=5.3),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([0, 1.75, 0])
        fl = VGroup(
            flecha(C1 + LEFT * 1.4 + DOWN * 1.2, C1 + DOWN * 1.2, color=AZUL, grosor=5),
            flecha(C1 + RIGHT * 1.4 + DOWN * 1.2, C1 + DOWN * 1.2, color=ROJO, grosor=5),
            flecha(C2 + DOWN * 1.2, C2 + DOWN * 1.2 + np.array([-1.0, 1.0, 0]), color=AZUL, grosor=5),
            flecha(C2 + DOWN * 1.2, C2 + DOWN * 1.2 - np.array([-1.0, 1.0, 0]), color=ROJO, grosor=5),
        )
        l1 = T("antes", size=24, color=TENUE).move_to(C1 + DOWN * 2.6)
        l2 = T("después", size=24, color=TENUE).move_to(C2 + DOWN * 2.6)
        self.decir("Y un complemento que ahorra páginas de álgebra: resolver el choque en el sistema del centro de "
                   "masas. Allí la cantidad de movimiento total es siempre cero, de modo que las dos partículas llegan "
                   "y salen con cantidades de movimiento opuestas.", FadeIn(txt[0]), FadeIn(fl[:2]), FadeIn(l1), run_time=2.5)
        self.decir("Si además el choque es elástico, los módulos no cambian: el choque se limita a girar los dos "
                   "vectores un cierto ángulo. El problema se vuelve trivial, y para volver al laboratorio basta sumar "
                   "la velocidad del centro de masas.", FadeIn(txt[1:]), FadeIn(fl[2:]), FadeIn(l2), run_time=2.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 29
    def s29(self):
        self.seccion(29, "Principio de conservación del momento de la cantidad de movimiento")
        self.titulo("Momento angular y momento de una fuerza")
        O = LEFT * 4.4 + DOWN * 2.1
        P = O + np.array([2.6, 1.7, 0])
        r = flecha(O, P, color=ORO)
        pv = np.array([2.0, -0.45, 0])
        p = flecha(P, P + pv, color=VERDE)
        lr = M(r"\vb r", color=ORO, size=32).move_to((O + P) / 2 + LEFT * 0.35)
        lp = M(r"\vb p", color=VERDE, size=32).next_to(p.get_end(), UP, buff=0.1)
        Od = Dot(O, color=TEXTO)
        lO = M("O", size=28).next_to(Od, DOWN, buff=0.08)
        u = pv / np.linalg.norm(pv)
        recta = DashedLine(P - u * 3.5, P + u * 2.2, color=TENUE)
        pie = P + np.dot(O - P, u) * u
        brazo = Line(O, pie, color=LILA, stroke_width=5)
        lb = M("l", color=LILA, size=32).move_to((O + pie) / 2 + RIGHT * 0.3 + UP * 0.1)
        eqs = VGroup(M(r"\vb M=[\vb r\,\vb p]", size=42, color=ORO),
                     M(r"\vb N=[\vb r\,\vb F],\qquad N=F\,l", size=36),
                     X(r"$l$: \textbf{brazo}, distancia de $O$ a la recta de acción. Ambos son \emph{seudovectores} y "
                       r"dependen del punto $O$ elegido.", size=27, ancho=5.0))
        eqs.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.9, 1.6, 0])
        self.decir("Para el tercer principio necesitamos dos definiciones nuevas. El momento angular de una partícula "
                   "respecto de un punto O es el producto vectorial del radio vector por la cantidad de movimiento.",
                   FadeIn(Od), FadeIn(lO), GrowArrow(r), GrowArrow(p), FadeIn(lr), FadeIn(lp), FadeIn(eqs[0]), run_time=2.5)
        self.decir("Y el momento de una fuerza, análogamente, es erre vectorial efe. Su módulo es la fuerza por el "
                   "brazo: la distancia del punto O a la recta de acción de la fuerza. Los dos son seudovectores y los "
                   "dos dependen del punto que elijamos como origen.",
                   Create(recta), Create(brazo), FadeIn(lb), FadeIn(eqs[1:]), run_time=3)
        self.limpiar()
        pasos = [(r"\frac{\dd\vb M}{\dd t}=\left[\frac{\dd\vb r}{\dd t}\,\vb p\right]+\left[\vb r\,\frac{\dd\vb p}{\dd t}\right]",
                  "Derivemos el momento angular respecto al tiempo, usando la regla del producto para el producto "
                  "vectorial y respetando el orden de los factores."),
                 (r"\left[\vb v\,m\vb v\right]=m\,[\vb v\vb v]=0",
                  "El primer término contiene el producto vectorial de la velocidad por sí misma, que es nulo. Éste es "
                  "el motivo por el que la definición con el producto vectorial funciona tan bien."),
                 (r"\frac{\dd\vb M}{\dd t}=\vb N",
                  "Queda que la derivada del momento angular es el momento de la fuerza. Es el análogo rotacional de "
                  "la segunda ley."),
                 (r"\frac{\dd\vb M}{\dd t}=\sum\vb N^{\text{ext}}",
                  "Para un sistema, al sumar sobre todas las partículas, los momentos de las fuerzas internas se "
                  "cancelan por pares: la pareja acción-reacción tiene el mismo brazo respecto de cualquier punto, "
                  "porque está sobre la misma recta. Aquí hace falta la forma fuerte de la tercera ley."),
                 (r"\text{Sistema cerrado:}\quad \vb M=\sum[\vb r_i\vb p_i]=\text{const}",
                  "Y en un sistema cerrado, el momento angular total se conserva.")]
        self.cadena(pasos, size=34, centro_y=-0.1)
        self.limpiar()
        ejes = marco(VGroup(
            T("Momento respecto de un eje", size=28, color=CIAN, bold=True),
            X(r"$M_z$ es la \emph{proyección} de $\vb M$ sobre el eje $z$, calculada desde cualquier punto del eje. "
              r"A diferencia de $\vb M$, \textbf{no depende} de qué punto del eje se elija.", size=28, ancho=10.0),
            X(r"Si $\sum N_z^{\text{ext}}=0$, se conserva $M_z$ aunque el sistema no sea cerrado. Es la forma que más "
              r"se usa con sólidos en rotación (cap. V).", size=28, ancho=10.0, color=CIAN),
        ).arrange(DOWN, buff=0.22), color=CIAN)
        ejes.move_to([0, 0.4, 0])
        self.decir("En la práctica se usa casi siempre el momento respecto de un eje, que es la proyección del vector "
                   "sobre él, y que a diferencia del vector completo no depende de qué punto del eje se elija. Si el "
                   "momento externo respecto de un eje es nulo, esa componente se conserva aunque el sistema no sea "
                   "cerrado.", FadeIn(ejes), run_time=3.5)
        self.limpiar()

    # ================================================================== § 30
    def s30(self):
        self.seccion(30, "Movimiento en un campo central de fuerzas")
        self.titulo("Dos consecuencias inmediatas")
        pasos = [(r"\vb F=f(r)\,\vb e_r\ \Rightarrow\ \vb N=[\vb r\vb F]=f(r)\,[\vb r\,\vb e_r]=0",
                  "En un campo central la fuerza es paralela al radio vector, así que su momento respecto del centro "
                  "es idénticamente nulo."),
                 (r"\Rightarrow\ \vb M=\text{const}\ \ \text{(en módulo y dirección)}",
                  "Por tanto el momento angular se conserva, tanto en módulo como en dirección."),
                 (r"\vb M=[\vb r\vb p]\perp\vb r\ \ \text{siempre}\ \Rightarrow\ \vb r\perp\vb M=\text{const}",
                  "Y como el radio vector es siempre perpendicular a un vector fijo, el movimiento transcurre en un "
                  "plano. Un problema de tres dimensiones se ha reducido a dos, sin resolver nada."),
                 (r"\dd S=\tfrac12|[\vb r\,\dd\vb r]|\ \Rightarrow\ \frac{\dd S}{\dd t}=\frac{|[\vb r\vb v]|}{2}=\frac{M}{2m}=\text{const}",
                  "Y el área barrida por el radio vector en un tiempo d te es la mitad del producto vectorial de erre "
                  "por d erre. Dividiendo por d te, la velocidad areolar es eme mayúscula sobre dos eme: constante. Es "
                  "la segunda ley de Kepler, y acabamos de demostrarla para cualquier fuerza central, no sólo para la "
                  "gravitación.")]
        self.cadena(pasos, size=32, centro_y=0.0)
        self.limpiar()
        self.titulo("La ley de las áreas, en movimiento")
        F = LEFT * 2.3 + DOWN * 0.6
        a, e = 2.4, 0.6
        orb = ParametricFunction(lambda s: F + kepler(s, a, e), t_range=[0, 1, 0.002], color=TENUE, stroke_width=2)
        sol = Dot(F, radius=0.15, color=ORO)
        tt = ValueTracker(0)
        pl = always_redraw(lambda: Dot(F + kepler(tt.get_value(), a, e), radius=0.1, color=AZUL))
        rv = always_redraw(lambda: Line(F, F + kepler(tt.get_value(), a, e), color=AZUL, stroke_width=2))

        def sector(t0, t1, col):
            pts = [F] + [F + kepler(s, a, e) for s in np.linspace(t0, t1, 40)]
            return Polygon(*pts, color=col, fill_color=col, fill_opacity=0.45, stroke_width=1)
        txt = VGroup(M(r"\frac{\dd S}{\dd t}=\frac{M}{2m}=\text{const}", size=40, color=ORO),
                     X(r"Cerca del centro el planeta va deprisa; lejos, despacio. Pero en tiempos iguales barre "
                       r"\textbf{áreas iguales}.", size=28, ancho=4.8),
                     X(r"Los dos sectores coloreados corresponden al \emph{mismo} intervalo de tiempo.", size=28, ancho=4.8, color=CIAN))
        txt.arrange(DOWN, buff=0.3).move_to([4.0, 1.3, 0])
        self.decir("Aquí está la ley de las áreas en acción.", Create(orb), FadeIn(sol), FadeIn(pl), FadeIn(rv), FadeIn(txt[0]))
        s1 = sector(-0.055, 0.055, VERDE)
        s2 = sector(0.445, 0.555, ROJO)
        with self.voz("Cerca del foco el planeta se mueve deprisa y el radio vector es corto; lejos, se mueve despacio "
                      "y el radio vector es largo. Los dos efectos se compensan exactamente, y las áreas barridas en "
                      "tiempos iguales son idénticas. Los dos sectores coloreados corresponden al mismo intervalo de "
                      "tiempo.") as d:
            self.play(tt.animate.set_value(1.0), FadeIn(txt[1]), run_time=min(6, d * 0.65), rate_func=linear)
            self.play(FadeIn(s1), FadeIn(s2), FadeIn(txt[2]), run_time=1.2)
        pl.clear_updaters()
        rv.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("La energía potencial efectiva")
        pasos = [(r"E=\frac{m\dot r^2}{2}+\frac{m r^2\dot\varphi^2}{2}+U(r)",
                  "Escribamos la energía en coordenadas polares, usando la velocidad que dedujimos en el capítulo uno."),
                 (r"M=mr^2\dot\varphi\ \Rightarrow\ \frac{mr^2\dot\varphi^2}{2}=\frac{M^2}{2mr^2}",
                  "El momento angular es eme erre cuadrado fi punto, y se conserva. Eso permite eliminar fi punto del "
                  "término transversal."),
                 (r"E=\frac{m\dot r^2}{2}+\underbrace{\frac{M^2}{2mr^2}+U(r)}_{U_{\text{ef}}(r)}",
                  "Y el problema se convierte en uno unidimensional: una partícula que se mueve en la coordenada erre, "
                  "dentro de una energía potencial efectiva que incluye un término nuevo, la barrera centrífuga.")]
        self.cadena(pasos, size=34, centro_y=0.1)
        self.limpiar()
        self.titulo("La órbita, vista como una oscilación en r")
        a, e = 2.2, 0.55
        rmin, rmax = a * (1 - e), a * (1 + e)
        L2 = a * (1 - e * e)
        E0 = -1 / (2 * a)
        ax, g = grafica([0, 6, 1], [-0.45, 0.45, 0.2], "r", r"U_{\text{ef}}", 6.0, 2.6, centro=RIGHT * 3.5 + DOWN * 2.0)
        gr = ax.plot(lambda r: L2 / (2 * r * r) - 1 / r, x_range=[0.75, 6, 0.01], color=AZUL)
        lE = DashedLine(ax.c2p(0.75, E0), ax.c2p(6, E0), color=ORO)
        lab = M("E", size=26, color=ORO).next_to(lE, RIGHT, buff=0.08)
        F = LEFT * 3.0 + DOWN * 1.6
        orb = ParametricFunction(lambda s: F + kepler(s, a * 0.85, e), t_range=[0, 1, 0.003], color=TENUE, stroke_width=2)
        sol = Dot(F, radius=0.12, color=ORO)
        tt = ValueTracker(0)
        pl = always_redraw(lambda: Dot(F + kepler(tt.get_value(), a * 0.85, e), radius=0.09, color=VERDE))
        marcador = always_redraw(lambda: Dot(ax.c2p(kepler_r(tt.get_value(), a, e), E0), radius=0.08, color=VERDE))
        lims = VGroup(DashedLine(ax.c2p(rmin, -0.45), ax.c2p(rmin, E0), color=TENUE, stroke_width=1.5),
                      DashedLine(ax.c2p(rmax, -0.45), ax.c2p(rmax, E0), color=TENUE, stroke_width=1.5),
                      M("r_{\\min}", size=22, color=TENUE).next_to(ax.c2p(rmin, -0.45), DOWN, buff=0.05),
                      M("r_{\\max}", size=22, color=TENUE).next_to(ax.c2p(rmax, -0.45), DOWN, buff=0.05))
        with self.voz("Y ahora mira las dos ventanas a la vez. A la izquierda, la órbita real; a la derecha, la "
                      "partícula equivalente moviéndose en la energía potencial efectiva. La barrera centrífuga impide "
                      "caer al centro, y el pozo impide escapar: por eso la distancia oscila entre un mínimo y un "
                      "máximo, el perihelio y el afelio. La elipse de Kepler no es más que esta oscilación, vista en "
                      "el plano.") as d:
            self.play(Create(g), Create(gr), Create(lE), FadeIn(lab), FadeIn(lims),
                      Create(orb), FadeIn(sol), FadeIn(pl), FadeIn(marcador), run_time=2)
            self.play(tt.animate.set_value(2.0), run_time=max(d - 2.2, 6), rate_func=linear)
        pl.clear_updaters()
        marcador.clear_updaters()
        self.fin_complemento()
        self.limpiar()

    # ================================================================== § 31
    def s31(self):
        self.seccion(31, "Problema de los dos cuerpos")
        pasos = [(r"m_1\ddot{\vb r}_1=\vb F_{12},\qquad m_2\ddot{\vb r}_2=-\vb F_{12}",
                  "Dos cuerpos interactúan con una fuerza central y nada más actúa sobre ellos. Son seis ecuaciones "
                  "acopladas: a primera vista, un problema temible."),
                 (r"\ddot{\vb r}_1=\frac{\vb F_{12}}{m_1},\qquad \ddot{\vb r}_2=-\frac{\vb F_{12}}{m_2}",
                  "Dividimos cada una por su masa."),
                 (r"\ddot{\vb r}_1-\ddot{\vb r}_2=\left(\frac1{m_1}+\frac1{m_2}\right)\vb F_{12}",
                  "Y restamos. A la izquierda aparece la segunda derivada del vector relativo, erre igual a erre uno "
                  "menos erre dos."),
                 (r"\mu\,\ddot{\vb r}=\vb F(r),\qquad \mu\equiv\frac{m_1m_2}{m_1+m_2}",
                  "Definiendo la masa reducida como el inverso de la suma de los inversos, queda la ecuación de un "
                  "solo cuerpo, de masa mu, en un campo central fijo. El problema de dos cuerpos se ha reducido "
                  "exactamente, sin aproximaciones, al de uno."),
                 (r"m_2\gg m_1\ \Rightarrow\ \mu\approx m_1",
                  "Y si uno de los cuerpos es mucho más masivo, la masa reducida es prácticamente la del ligero: "
                  "recuperamos el problema del planeta alrededor de un Sol inmóvil.")]
        self.cadena(pasos, size=34, centro_y=0.0)
        self.limpiar()
        self.titulo("Las dos órbitas alrededor del centro de masas")
        C = DOWN * 0.9
        m1, m2 = 1.0, 2.6
        tt = ValueTracker(0)

        def rel(t):
            return kepler(t, 1.9, 0.42)

        def p1(t):
            return C + m2 / (m1 + m2) * rel(t) + RIGHT * 0.95 * t

        def p2(t):
            return C - m1 / (m1 + m2) * rel(t) + RIGHT * 0.95 * t
        d1 = always_redraw(lambda: Dot(p1(tt.get_value()), radius=0.11, color=AZUL))
        d2 = always_redraw(lambda: Dot(p2(tt.get_value()), radius=0.17, color=ROJO))
        cm = always_redraw(lambda: Cross(scale_factor=0.11, stroke_color=ORO, stroke_width=4)
                           .move_to(C + RIGHT * 0.95 * tt.get_value()))
        tr1 = TracedPath(lambda: p1(tt.get_value()), stroke_color=AZUL, stroke_width=2)
        tr2 = TracedPath(lambda: p2(tt.get_value()), stroke_color=ROJO, stroke_width=2)
        txt = VGroup(X(r"El centro de masas (cruz dorada) se mueve con \textbf{velocidad constante}: el sistema es "
                       r"cerrado.", size=28, ancho=11.0),
                     X(r"Respecto de él, los dos cuerpos describen órbitas \emph{semejantes}, de tamaños inversamente "
                       r"proporcionales a sus masas, y siempre en oposición.", size=28, ancho=11.0))
        txt.arrange(DOWN, buff=0.2).move_to([0, 2.0, 0])
        self.add(tr1, tr2)
        self.play(FadeIn(d1), FadeIn(d2), FadeIn(cm), FadeIn(txt), run_time=1)
        with self.voz("Así se ve el resultado. El centro de masas avanza con velocidad constante, porque el sistema es "
                      "cerrado. Y respecto de él, los dos cuerpos describen órbitas semejantes, de tamaños "
                      "inversamente proporcionales a sus masas, siempre en lados opuestos. Así se mueven las estrellas "
                      "dobles, y así se detectan muchos planetas extrasolares: observando el bamboleo de la estrella "
                      "alrededor del centro de masas común.") as d:
            self.play(tt.animate.set_value(2.3), run_time=max(d - 1.2, 7), rate_func=linear)
        for m in (d1, d2, cm, tr1, tr2):
            m.clear_updaters()
        self.limpiar()
        self.complemento()
        self.titulo("Un regalo: el teorema del virial")
        pasos = [(r"\text{Para } U\propto r^{n}\ \text{y movimiento finito:}\quad 2\langle T\rangle=n\,\langle U\rangle",
                  "Existe un resultado general sobre los promedios temporales en sistemas ligados: el teorema del "
                  "virial. Si la energía potencial es una potencia de la distancia, relaciona la energía cinética "
                  "media con la potencial media."),
                 (r"\text{Gravitación }(n=-1):\quad 2\langle T\rangle=-\langle U\rangle",
                  "Para la gravitación, el exponente es menos uno, y queda que el doble de la energía cinética media "
                  "es menos la potencial media."),
                 (r"\langle E\rangle=\langle T\rangle+\langle U\rangle=-\langle T\rangle=\tfrac12\langle U\rangle",
                  "De donde la energía total es menos la cinética media: negativa, como corresponde a un sistema "
                  "ligado."),
                 (r"\text{Resorte }(n=2):\quad \langle T\rangle=\langle U\rangle",
                  "Y para un oscilador armónico, las dos energías medias son iguales, resultado que comprobaremos "
                  "explícitamente en el capítulo siete.")]
        self.cadena(pasos, size=32, centro_y=0.5)
        ap = X(r"Con este teorema, Fritz Zwicky estimó en 1933 la masa del cúmulo de Coma a partir de las velocidades "
               r"de sus galaxias, y encontró mucha más masa de la visible: fue el primer indicio de la \textbf{materia "
               r"oscura}.", size=28, ancho=11.0, color=CIAN).move_to([0, -2.7, 0])
        self.decir("Y una aplicación histórica: con este teorema, Fritz Zwicky estimó en mil novecientos treinta y "
                   "tres la masa del cúmulo de Coma a partir de las velocidades de sus galaxias, y le salió mucha más "
                   "masa de la que se veía. Fue el primer indicio de la materia oscura. Todo a partir de un promedio "
                   "temporal en un sistema ligado.", FadeIn(ap), run_time=3.5)
        self.fin_complemento()
        self.limpiar()

    # ================================================================== cierre
    def final(self):
        self.formulario("Formulario del capítulo III", [
            ("Energía", [r"$T=\dfrac{mv^2}{2}=\dfrac{p^2}{2m}$", r"$\dd A=\vb F\dd\vb s$; \ $A_{12}=T_2-T_1$",
                         r"$P=\vb F\vb v$"]),
            ("Conservativas", [r"$\oint\vb F\dd\vb s=0\iff\vb F=-\nabla U$", r"Centrales: siempre conservativas",
                               r"Rozamiento: disipativa"]),
            ("Conservación de $E$", [r"$E=T+U_{\text{int}}+U_{\text{ext}}$", r"$\Delta E=A_{\text{nc}}$",
                                     r"Elástica: $u=E\varepsilon^2/2=\sigma^2/2E$"]),
            ("Equilibrio", [r"$\dd U/\dd x=0$; mínimo estable", r"Pozo $\Rightarrow$ movimiento finito",
                            r"$k=U''(x_0)\Rightarrow$ oscilación armónica"]),
            ("Cantidad de mov.", [r"$\dd\vb p/\dd t=\sum\vb F^{\text{ext}}$", r"$\vb p=m\vb v_C$",
                                  r"Inelástico: $\vb v=\vb v_C$; elástico: $\vb p$ y $T$",
                                  r"$T_{\text{perd}}=\mu v_{\text{rel}}^2/2$"]),
            ("Momento angular", [r"$\vb M=[\vb r\vb p]$, \ $\dd\vb M/\dd t=\sum\vb N^{\text{ext}}$",
                                 r"Central: órbita plana, $\dd S/\dd t=M/2m$",
                                 r"Dos cuerpos: $\mu=m_1m_2/(m_1+m_2)$"]),
        ], ["Recojamos el capítulo, que es largo pero tiene una sola idea.",
            "Multiplicando la segunda ley por el desplazamiento aparecen la energía cinética y el trabajo. Para "
            "fuerzas conservativas, el trabajo define la energía potencial, cuyo gradiente cambiado de signo es la "
            "fuerza.",
            "La energía mecánica se conserva si no hay fuerzas disipativas, y la curva de energía potencial revela los "
            "equilibrios, los pozos y las oscilaciones pequeñas.",
            "Sumando las ecuaciones de todas las partículas, las fuerzas internas se cancelan y se conserva la "
            "cantidad de movimiento: con ella se resuelven los choques sin conocer las fuerzas del impacto.",
            "Y multiplicando vectorialmente por el radio vector se conserva el momento angular, de donde salen la ley "
            "de las áreas y la reducción del problema de dos cuerpos."])
        self.cierre("Fíjate en lo que hemos conseguido: resolver choques, órbitas y equilibrios sin integrar ni una "
                    "sola ecuación del movimiento. En el capítulo cuatro haremos lo contrario: nos saldremos de los "
                    "sistemas inerciales y veremos qué precio hay que pagar por ello.")
