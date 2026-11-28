#!/usr/bin/env python3
"""Genera Atlas_Ilustraciones_Lindelof.tex (compilar con pdflatex usando ../latex/estilo_equipo2.sty)."""
from pathlib import Path

AQUI = Path(__file__).resolve().parent

# (archivo, título, qué muestra, idea clave, leyenda sugerida para la revista, sección de la guía)
FIGS = [
    ("f00_enumeracion_Q", "ℚ es numerable",
     r"El recorrido diagonal de Cantor asigna un número natural a cada fracción positiva reducida, saltando las no reducidas.",
     r"Un conjunto infinito puede ser «pequeño» (numerable) aunque sea denso. La separabilidad descansa en este hecho.",
     r"Cantor enumeró los racionales positivos recorriendo la tabla de fracciones por diagonales: $\Q$ es numerable.",
     r"\S1.1"),
    ("f01_densidad_Q", "Densidad de ℚ en ℝ",
     r"Arriba, los racionales de $[0,1]$ con altura $1/q$; abajo, una ampliación de $(0.40,0.46)$ donde siguen apareciendo infinitos racionales.",
     r"Todo intervalo abierto contiene racionales; como $\Q$ es numerable, $\R$ es separable.",
     r"En cualquier ventana de la recta, por pequeña que sea, hay racionales: $\Q$ es denso y $\R$ es separable.",
     r"Ejemplo de $\R$ separable (Parte II)"),
    ("f02_lindelof_R", "Mecanismo del lema de Lindelöf",
     r"(a) una cubierta abierta arbitraria de $\R$; (b) dentro de cada abierto hay un intervalo de extremos racionales alrededor de cada punto; (c) elegir un abierto por cada intervalo racional útil da una subcubierta numerable.",
     r"Una base numerable «filtra» cualquier cubierta: 2AN $\Rightarrow$ Lindelöf.",
     r"Los intervalos con extremos racionales permiten reducir cualquier cubierta abierta de $\R$ a una numerable.",
     r"Teorema (lema de Lindelöf), Parte III"),
    ("f03_base_numerable_R2", "Base numerable de ℝ²",
     r"Un abierto $U$, un punto $x\in U$ y una bola de centro racional y radio racional que contiene a $x$ y cabe en $U$.",
     r"Las bolas racionales forman una base numerable: $\R^n$ es 2AN.",
     r"Las bolas con centro en $\Q^2$ y radio racional bastan para describir todos los abiertos del plano.",
     r"\S2.3"),
    ("f04_diagrama_implicaciones", "Mapa de implicaciones",
     r"Relaciones entre 2AN, 1AN, separable, Lindelöf, compacto, $\sigma$-compacto, ccc y paracompacto, con las implicaciones que fallan y su contraejemplo.",
     r"Separable y Lindelöf son consecuencias de 2AN, independientes entre sí, y equivalentes en espacios metrizables.",
     r"Qué implica qué: flechas llenas, implicaciones que siempre valen; flechas rojas punteadas, implicaciones falsas en general.",
     r"Parte IV"),
    ("f05_venn_ejemplos", "Dónde vive cada ejemplo",
     r"Diagrama de Venn con las clases separable, Lindelöf y 2AN, y los ejemplos clásicos ubicados en cada región.",
     r"Las cuatro combinaciones (separable o no, Lindelöf o no) ocurren.",
     r"Ejemplos clásicos clasificados según sean separables, de Lindelöf, ambas cosas o ninguna.",
     r"Parte IV, tabla de combinaciones"),
    ("f06_recta_sorgenfrey", "Recta de Sorgenfrey",
     r"La base de intervalos $[a,b)$ y el argumento de que una base debe tener al menos $\cont$ elementos (cada punto es el mínimo de un básico distinto).",
     r"$\Rl$ es separable y Lindelöf pero no 2AN: el recíproco de 2AN $\Rightarrow$ (separable y Lindelöf) es falso.",
     r"La recta de Sorgenfrey: separable y de Lindelöf, pero sin base numerable.",
     r"Ejemplos de Sorgenfrey (Parte III)"),
    ("f07_plano_sorgenfrey", "Plano de Sorgenfrey",
     r"La antidiagonal $L$ y los cuadrados semiabiertos que la cortan en un solo punto.",
     r"$L$ es cerrado, discreto y no numerable: el plano es separable pero no Lindelöf, y el producto de dos Lindelöf no es Lindelöf.",
     r"El producto de dos espacios de Lindelöf puede no ser Lindelöf: la antidiagonal del plano de Sorgenfrey lo impide.",
     r"Ejemplo del plano de Sorgenfrey; Desafío 3"),
    ("f08_punto_particular", "Topología del punto particular",
     r"Un conjunto no numerable con un punto distinguido $p$; los abiertos $\{p,x\}$ forman una cubierta sin subcubierta numerable.",
     r"El contraejemplo más sencillo de «separable $\not\Rightarrow$ Lindelöf»; además muestra que la separabilidad no se hereda.",
     r"Basta un punto para ser denso, pero ninguna cantidad numerable de abiertos cubre el espacio.",
     r"Ejemplos de punto particular (Partes II y III)"),
    ("f09_conumerable", "Topología co-numerable",
     r"Izquierda: un abierto deja fuera sólo numerables puntos, que se cubren uno a uno. Derecha: todo conjunto numerable es cerrado.",
     r"El contraejemplo más sencillo de «Lindelöf $\not\Rightarrow$ separable».",
     r"En la topología co-numerable toda cubierta se reduce a una numerable, pero ningún conjunto numerable es denso.",
     r"Ejemplos co-numerables; Desafío 1"),
    ("f10_ordinal_omega1", "El espacio ordinal [0, ω₁)",
     r"La cubierta por segmentos iniciales $[0,\alpha)$, $\alpha<\omega_1$.",
     r"Un supremo de numerables ordinales numerables es numerable: no hay subcubierta numerable. $[0,\omega_1)$ es numerablemente compacto y no Lindelöf.",
     r"Los segmentos iniciales cubren $[0,\omega_1)$, pero ninguna cantidad numerable de ellos alcanza.",
     r"Ejemplo de $[0,\omega_1)$ (Parte III)"),
    ("f11_plano_niemytzki", "Plano de Niemytzki",
     r"Semiplano superior con discos tangentes como entornos de los puntos del eje $x$.",
     r"Separable, Tychonoff, no Lindelöf (eje cerrado discreto no numerable) y no normal (lema de Jones).",
     r"En el plano de Niemytzki el eje horizontal es cerrado y discreto: el espacio es separable pero no de Lindelöf.",
     r"Ejemplo de Niemytzki (Parte III)"),
    ("f12_metrico_lindelof_separable", "Métrico + Lindelöf ⇒ separable",
     r"Cubiertas por bolas de radio $1$ y $1/2$ y los centros de las subcubiertas numerables.",
     r"Los centros de todas las subcubiertas forman un denso numerable. Es la prueba central de la equivalencia en espacios métricos.",
     r"En un espacio métrico de Lindelöf, los centros de numerables bolas de radio $1/n$ (para cada $n$) forman un conjunto denso numerable.",
     r"Teorema de equivalencia en métricos; Desafío 2"),
    ("f13_ell_infinito", "ℓ^∞ no es separable",
     r"Sucesiones de ceros y unos (funciones características de subconjuntos de $\N$) y las bolas disjuntas de radio $\frac12$ centradas en ellas.",
     r"Hay $\cont$ bolas abiertas disjuntas, así que ningún numerable es denso.",
     r"Cada subconjunto de $\N$ da una sucesión de ceros y unos; dos de ellas distan 1, de modo que $\ell^\infty$ contiene $\cont$ bolas disjuntas.",
     r"Ejemplo de $\ell^\infty$ (Parte II)"),
    ("f14_lindelof_por_compacto", "Lindelöf × compacto",
     r"El lema del tubo: la fibra $\{x\}\times K$ se cubre con finitos rectángulos y se engorda a un tubo $W_x\times K$.",
     r"Numerables tubos con finitos rectángulos cada uno: el producto es Lindelöf.",
     r"El producto de un espacio de Lindelöf por un compacto es de Lindelöf: se cubre por tubos.",
     r"Proposición Lindelöf $\times$ compacto"),
    ("f15_regular_lindelof_normal", "Regular + Lindelöf ⇒ normal",
     r"Dos cerrados disjuntos, cubiertas numerables por entornos con clausuras que evitan al otro cerrado, y la corrección que produce abiertos disjuntos.",
     r"La propiedad de Lindelöf permite pasar de separar puntos de cerrados a separar cerrados.",
     r"Con numerables entornos «recortados» se separan dos cerrados disjuntos en un espacio regular de Lindelöf.",
     r"Teorema regular + Lindelöf $\Rightarrow$ normal"),
    ("f16_tabla_permanencia", "Tabla de permanencia",
     r"Qué construcciones (subespacios, imágenes, productos, uniones) conservan cada propiedad.",
     r"Separable pasa a abiertos y a productos de hasta $\cont$ factores; Lindelöf pasa a cerrados y no a productos.",
     r"Separabilidad y Lindelöf se comportan de forma casi opuesta ante subespacios y productos.",
     r"Parte IV, tabla de permanencia"),
    ("f17_linea_tiempo", "Línea de tiempo",
     r"De Cantor (1874) a Moore (2006): los hitos en la historia de la separabilidad y la propiedad de Lindelöf.",
     r"El tema nace del estudio de los conjuntos de puntos de $\R^n$ y llega a la teoría de conjuntos moderna.",
     r"Más de un siglo de historia: de la numerabilidad de Cantor a los espacios L de Moore.",
     r"Notas históricas; documento de bibliografía"),
    ("f18_funciones_cardinales", "Funciones cardinales",
     r"Diagrama de Hasse con peso, densidad, número de Lindelöf, celularidad, extent, spread y versiones hereditarias.",
     r"Separable y Lindelöf son los casos numerables de $d(X)$ y $L(X)$; en espacios métricos todas las funciones coinciden.",
     r"Las desigualdades entre funciones cardinales muestran dónde se ubican la densidad y el número de Lindelöf.",
     r"Parte V, funciones cardinales"),
    ("f19_espacios_S_L", "Espacios S y L",
     r"Hereditariamente separable frente a hereditariamente Lindelöf para espacios regulares.",
     r"Los espacios L existen en ZFC (Moore, 2006); la existencia de espacios S es independiente de ZFC.",
     r"Una simetría rota: hay espacios L sin hipótesis adicionales, mientras que los espacios S dependen de la teoría de conjuntos.",
     r"Parte V, espacios S y L"),
    ("f20_compacto_lindelof", "Compacto = Lindelöf + numerablemente compacto",
     r"Diagrama de Venn con ejemplos: $\R$ y $\N$ (sólo Lindelöf), $[0,\omega_1)$ (sólo numerablemente compacto), $[0,1]$ y $[0,\omega_1]$ (ambos).",
     r"La compacidad se descompone en dos reducciones: de cualquier cubierta a una numerable y de una numerable a una finita.",
     r"Lindelöf reduce cualquier cubierta a una numerable; la compacidad numerable la reduce a una finita.",
     r"Proposición compacto $=$ Lindelöf $+$ numerablemente compacto"),
    ("f21_compactacion_un_punto", "Compactación de un punto",
     r"Un discreto no numerable $D$ con un punto $\infty$ añadido cuyos entornos son los complementos de finitos.",
     r"Compacto (luego Lindelöf) y no separable; su subespacio abierto $D$ no es Lindelöf.",
     r"La compactación de un punto de un discreto no numerable es compacta pero no separable.",
     r"Ejemplo $A(D)$ (Parte III)"),
    ("f22_lema_jones", "Lema de Jones",
     r"Cadena de funciones inyectivas: subconjuntos de un cerrado discreto $\to$ funciones continuas (Tietze) $\to$ sus valores en un denso numerable.",
     r"En un separable normal, todo cerrado discreto tiene menos de $\cont$ puntos; por eso los planos de Sorgenfrey y Niemytzki no son normales.",
     r"Separabilidad y normalidad juntas limitan el tamaño de los cerrados discretos.",
     r"Lema de Jones (Parte II)"),
]


def tex_escape_title(t):
    return (t.replace("ℚ", r"$\mathbb{Q}$").replace("ℝ²", r"$\mathbb{R}^2$").replace("ℝ", r"$\mathbb{R}$")
             .replace("ω₁", r"$\omega_1$").replace("ℓ^∞", r"$\ell^\infty$").replace("×", r"$\times$")
             .replace("⇒", r"$\Rightarrow$"))


def main():
    partes = [r"""\documentclass[11pt]{article}
\usepackage{estilo_equipo2}
\graphicspath{{pdf/}}
\hypersetup{pdftitle={Atlas de ilustraciones: espacios separables y de Lindelöf}}
\fancyhead[R]{\sffamily\footnotesize\color{gris}Atlas de ilustraciones}
\begin{document}
\begin{titlepage}
\begin{tikzpicture}[remember picture,overlay]
  \fill[navy] (current page.north west) rectangle ([yshift=-7cm]current page.north east);
  \fill[teal] ([yshift=-7cm]current page.north west) rectangle ([yshift=-7.3cm]current page.north east);
  \node[anchor=north west,text=white,font=\sffamily\small] at ([xshift=2.5cm,yshift=-1.6cm]current page.north west)
    {REVISTA «EXPLORANDO LA TOPOLOGÍA» \,·\, EQUIPO 2};
  \node[anchor=north west,text=white,font=\sffamily\bfseries\fontsize{28}{34}\selectfont,align=left]
    at ([xshift=2.5cm,yshift=-2.5cm]current page.north west) {Atlas de ilustraciones};
  \node[anchor=north west,text=oro,font=\sffamily\fontsize{16}{21}\selectfont,align=left]
    at ([xshift=2.5cm,yshift=-4.2cm]current page.north west)
    {Espacios separables y de Lindelöf en 23 figuras};
\end{tikzpicture}
\vspace*{7.6cm}
\begin{center}\includegraphics[width=0.85\linewidth]{f05_venn_ejemplos}\end{center}
\vfill
\noindent{\small Cada lámina incluye: qué muestra la figura, la idea matemática clave, una \textbf{leyenda sugerida} para la revista (redáctenla con sus palabras) y la sección de la guía de investigación donde se explica. Las figuras están en \texttt{png/} (200 ppp, para Canva, PowerPoint o Google Slides) y en \texttt{pdf/} (vectoriales, para LaTeX o impresión). Se regeneran con \texttt{generar\_ilustraciones.py}.}
\end{titlepage}
\section*{Índice de láminas}
\begin{enumerate}[label=\textbf{\arabic*.},itemsep=0pt]
"""]
    for i, f in enumerate(FIGS, start=1):
        partes.append(rf"  \item {tex_escape_title(f[1])} \dotfill \pageref{{lam:{i}}} \quad\texttt{{{f[0].replace('_', chr(92) + '_')}}}" + "\n")
    partes.append("\\end{enumerate}\n")
    for i, (arch, titulo, muestra, idea, leyenda, seccion) in enumerate(FIGS, start=1):
        partes.append(rf"""
\newpage
\section*{{Lámina {i}. {tex_escape_title(titulo)}}}\label{{lam:{i}}}
\begin{{center}}\includegraphics[width=\linewidth,height=0.56\textheight,keepaspectratio]{{{arch}}}\end{{center}}
\begin{{description}}[leftmargin=0pt,itemsep=3pt]
  \item[Qué muestra.] {muestra}
  \item[Idea clave.] {idea}
  \item[Dónde se explica.] Guía de investigación: {seccion}.
\end{{description}}
\begin{{revista}}[Leyenda sugerida para la revista]
{leyenda}
\end{{revista}}
{{\footnotesize\color{{gris}}Archivos: \texttt{{png/{arch.replace('_', chr(92) + '_')}.png}} \quad \texttt{{pdf/{arch.replace('_', chr(92) + '_')}.pdf}}}}
""")
    partes.append("\n\\end{document}\n")
    (AQUI / "Atlas_Ilustraciones_Lindelof.tex").write_text("".join(partes), encoding="utf-8")
    print("Atlas_Ilustraciones_Lindelof.tex generado con", len(FIGS), "láminas")


if __name__ == "__main__":
    main()
