"""Une los apuntes desarrollados (teoremas) y el solucionario (problemas) en un solo .tex
con la estructura Planteamiento / Desarrollo del problema k, en letra manuscrita (apuntes_mano.sty)."""
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))

A = open(os.path.join(AQUI, 'Apuntes_Integral_Riemann_desarrollados.tex')).read().split('\n')
S = open(os.path.join(AQUI, 'Solucionario_Problemas_Analisis_2.tex')).read().split('\n')
OFF = 15  # el problema propuesto k es el problema k + OFF


def L(src, a, b):
    """líneas a..b (1-indexadas, inclusivas)"""
    return '\n'.join(src[a - 1:b])


def quitar_entorno(txt, nombre):
    return re.sub(r'\\(begin|end)\{' + nombre + r'\}', '', txt)


def renumerar(txt):
    """Problema~k del solucionario -> problema~(k+OFF)."""
    txt = re.sub(r'Problemas(~|\s+)(\d+)(\s+)y(~|\s+)(\d+)',
                 lambda m: f'problemas~{int(m[2]) + OFF}{m[3]}y~{int(m[5]) + OFF}', txt)
    # al inicio de un pie de figura ("{Problema 1. ...") se conserva la mayúscula
    txt = re.sub(r'\{Problema (\d+)\.', lambda m: '{Problema ' + str(int(m[1]) + OFF) + '.', txt)
    txt = re.sub(r'(?<![\\a-zA-Z{])Problema(~| )(\d+)',
                 lambda m: f'problema~{int(m[2]) + OFF}', txt)
    txt = txt.replace(r'''Las desigualdades del medio son la definición: $\int_I f=\sup_P s(f,P)\ge s(f,P)$ e
$\int_I f=\inf_P S(f,P)\le S(f,P)$.''', r'''Las desigualdades del medio son la definición:
\[
\int_I f=\sup_P s(f,P)\ge s(f,P)\qquad\text{y}\qquad\int_I f=\inf_P S(f,P)\le S(f,P).
\]''')
    txt = txt.replace('Esto lo desarrollo en la guía.', 'Esto lo desarrollo en la guía de análisis funcional.')
    txt = txt.replace(r'Lema~\ref{lem:vol}', r'volumen aditivo (problema~\ref{lem:vol})')
    txt = txt.replace(r'Lema~\ref{lem:hc} (Heine--Cantor)', r'teorema de Heine--Cantor (problema~\ref{lem:hc})')
    txt = txt.replace(r'Lema~\ref{lem:osc}', r'lema de oscilación (problema~\ref{lem:osc})')
    txt = txt.replace(r'Teorema~\ref{teo:crit}', r'criterio $\eps$--$P$')
    txt = txt.replace(r'Teorema~\ref{teo:lebesgue}', r'criterio de Lebesgue (resultado citado al inicio)')
    txt = txt.replace(r'Teorema~\ref{teo:fubini}', r'teorema de Fubini (resultado citado al inicio)')
    return txt


out = []
w = out.append

w(r'''\documentclass[12pt]{article}
\usepackage{apuntes_mano}

\begin{document}
\thispagestyle{empty}
\begin{center}
{\vspace{0.35cm}
{\fontsize{30}{36}\selectfont\bfseries Solución de problemas propuestos\par}\vspace{0.2cm}
{\fontsize{26}{32}\selectfont\bfseries Análisis 2\par}
\vspace{0.35cm}\par}
\vspace{0.2cm}
{\large\color{gris}La integral de Riemann: primero los teoremas de los apuntes (problemas 1 a 15),
luego los 20 problemas propuestos (problemas 16 a 35).\par}
\end{center}

\begin{enunciado}
\textbf{\color{tinta}Notación.}
En $[a,b]$, para una partición $P=\{t_0<t_1<\dots<t_n\}$ y $f$ acotada,
$m_i=\inf_{[t_{i-1},t_i]}f$, $M_i=\sup_{[t_{i-1},t_i]}f$,
\[
L(f,P)=\sum_{i=1}^{n}m_i\,(t_i-t_{i-1}),\qquad U(f,P)=\sum_{i=1}^{n}M_i\,(t_i-t_{i-1}),
\]
y $f$ es integrable si $\sup_P L(f,P)=\inf_P U(f,P)$; ese número es $\int_a^b f$.
En $\R^n$ (problemas propuestos) $I=\prod_k[a_k,b_k]$, $P=P_1\times\dots\times P_n$, los
\emph{bloques} son productos de subintervalos y $s(f,P)=\sum_R m_R\vol(R)$,
$S(f,P)=\sum_R M_R\vol(R)$: son las mismas $L$ y $U$ con bloques en vez de intervalos.
$Q$ refina a $P$ si $Q_k\supseteq P_k$ para cada $k$.

\textbf{\color{tinta}Resultados que cito sin demostrar} (están en Spivak, \emph{Calculus on
Manifolds}, Teoremas 3-8 y 3-10):
\begin{itemize}
\item \emph{Criterio de Lebesgue.} $f$ acotada en $I$ es integrable si y sólo si su conjunto de
discontinuidades tiene medida cero.
\item \emph{Fubini.} Si $f$ es integrable en $A\times B$, con
$\mathcal L(x)=\underline{\int_B}f(x,\cdot)$ y $\mathcal U(x)=\overline{\int_B}f(x,\cdot)$:
$\int_{A\times B}f=\int_A\mathcal L=\int_A\mathcal U$.
\end{itemize}
También uso $\sum_{i=1}^{n}i=\frac{n(n+1)}{2}$ (inducción, igual que en el problema~5).
\end{enunciado}

\begin{duda}
Las hojas escaneadas de los apuntes están cortadas: de cada teorema se ve el enunciado y el
comienzo de la prueba; el resto lo completo yo. La numeración (Lema 1, Teoremas 1 a 8) coincide
con la del capítulo 13 de Spivak, \emph{Calculus}; por eso asumo que el curso sigue ese libro y
agrego los Teoremas 1 y 4, que no aparecen en las hojas pero que las demostraciones usan.
\end{duda}
''')


def problema(etq, origen, plan, des):
    w(r'\planteamiento{' + etq + '}{' + origen + '}')
    w(r'\begin{enunciado}' + '\n' + plan.strip() + '\n' + r'\end{enunciado}')
    w(r'\desarrolloproblema')
    w(des.strip())
    w('')


# ------------------------------------------------------------------ parte I: teoremas
w(r'\parte{Parte I. Teoremas de los apuntes}')

ap = lambda t: re.sub(r'Problema~13\s+del solucionario', 'problema~28', t)
problema('pr:lema1', 'Lema 1 de los apuntes (refinamiento)',
         r'Demuestre el \textbf{Lema 1}: si $Q$ contiene a $P$, es decir, si todos los puntos de $P$ '
         r'están también en $Q$, entonces $L(f,P)\le L(f,Q)$ y $U(f,P)\ge U(f,Q)$.',
         L(A, 69, 93))
problema('pr:teo1', 'Teorema 1',
         r'Demuestre el \textbf{Teorema 1}: si $P_1$ y $P_2$ son particiones cualesquiera de $[a,b]$, '
         r'entonces $L(f,P_1)\le U(f,P_2)$.',
         L(A, 98, 104))
problema('pr:teo2', 'Teorema 2 (criterio de integrabilidad)',
         L(A, 109, 110).replace('Si $f$', r'Demuestre el \textbf{Teorema 2}: si $f$'),
         L(A, 112, 119))
problema('pr:ej1', 'Ejemplo 1 de los apuntes',
         r'Sea $f(x)=x^2$ en $[0,1]$; encuentre $L(f,P_n)$ y $U(f,P_n)$ con $n=8$.',
         quitar_entorno(L(A, 126, 149), 'desarrollo'))
problema('pr:ej2', 'Ejemplo 2 de los apuntes',
         r'Sea $s_n$ la suma de las áreas del ejemplo anterior (problema~4), con $f(x)=x^2$ en $[0,1]$: '
         r'$s_n=\sum_{i=1}^{n}f(x_i)\,\Delta x=\sum_{i=1}^{n}\big(\frac in\big)^2\frac1n$. Demuestre que '
         r'$\lim_{n\to\infty}s_n=\frac13$.',
         L(A, 156, 190))
problema('pr:ej3', 'Ejemplo 3 de los apuntes',
         r'Sea $f(x)=e^{-x}$; encuentre $L(f,P_n)$ y $U(f,P_n)$ en $[0,2]$ con $n=4$.',
         quitar_entorno(L(A, 197, 221), 'desarrollo').replace('Ejemplo~1:', 'Ejemplo~1 (problema~4):'))
problema('pr:teo3', r'Teorema 3 (continua $\Rightarrow$ integrable)',
         r'Demuestre el \textbf{Teorema 3}: si $f$ es continua en $[a,b]$, entonces $f$ es integrable en $[a,b]$.',
         L(A, 232, 257))
problema('pr:teo4', 'Teorema 4 (aditividad en el intervalo)',
         r'Demuestre el \textbf{Teorema 4}: ' + L(A, 262, 264),
         L(A, 266, 275))
problema('pr:teo5', 'Teorema 5 (la suma)',
         r'Demuestre el \textbf{Teorema 5}: si $f$ y $g$ son integrables en $[a,b]$, entonces $f+g$ es '
         r'integrable y $\int_a^b(f+g)=\int_a^bf+\int_a^bg$.',
         ap(L(A, 287, 308)))
problema('pr:teo6', 'Teorema 6 (constante por función)',
         r'Demuestre el \textbf{Teorema 6}: si $f$ es integrable en $[a,b]$ y $c\in\R$, entonces $cf$ es '
         r'integrable y $\int_a^bcf=c\int_a^bf$.',
         L(A, 320, 341))
problema('pr:teo7', 'Teorema 7 (cotas de la integral)',
         r'Demuestre el \textbf{Teorema 7}: si $f$ es integrable en $[a,b]$ y $m\le f(x)\le M$ para todo '
         r'$x\in[a,b]$, entonces $m(b-a)\le\int_a^bf\le M(b-a)$.',
         L(A, 354, 364))
problema('pr:teo8', r'Teorema 8 ($F(x)=\int_a^x f$ es continua)',
         r'Demuestre el \textbf{Teorema 8}: si $f$ es integrable en $[a,b]$ y $F(x)=\int_a^xf$, entonces '
         r'$F$ es continua en $[a,b]$.',
         L(A, 377, 398).replace('centrales de la guía', 'centrales de la guía de análisis funcional') + '\n\n' + r'\textbf{\color{tinta}Cómo encajan los Teoremas 1 a 8.}' + '\n'
         + L(A, 401, 417))

# lemas en R^n (del solucionario, sección "Lo que voy a usar")
problema('lem:vol', r'Lema en $\R^n$: volumen aditivo',
         L(S, 65, 67),
         L(S, 69, 80))
problema('lem:hc', r'Lema en $\R^n$: Heine--Cantor',
         r'Demuestre que si $K\subset\R^n$ es compacto y $f:K\to\R$ es continua, entonces $f$ es '
         r'uniformemente continua.',
         L(S, 128, 135))
problema('lem:osc', 'Lema de oscilación',
         r'Demuestre que para $h$ acotada en un bloque $R$: '
         r'$M_R(h)-m_R(h)=\sup\{\,h(x)-h(y): x,y\in R\,\}$.',
         L(S, 140, 144))


def arreglar_p1(des):
    viejo = (r'\textbf{Verificación del Teorema 1.} $Q$ refina a $P$ porque $Q_x\supseteq P_x$ y' + '\n'
             + r'$Q_y\supseteq P_y$. Y en efecto')
    assert viejo in des
    nuevo = r"""\textbf{Verificación de las desigualdades.} $Q$ refina a $P$ porque $Q_x\supseteq P_x$ y
$Q_y\supseteq P_y$. El enunciado pide las desigualdades del ``Teorema~1''; en este documento eso
abarca dos resultados (ver el matiz al final):
\begin{itemize}
\item \emph{Refinamiento} (Lema~1, problema~1): al refinar, la suma inferior sube y la superior
baja: $s(f,P)=1\le s(f,Q)=\frac52$ y $S(f,Q)=\frac{11}{2}\le S(f,P)=7$.
\item \emph{Teorema~1} (problema~2): toda suma inferior es menor o igual que toda suma superior,
aun con particiones distintas: $s(f,P)=1\le S(f,Q)=\frac{11}{2}$ y $s(f,Q)=\frac52\le S(f,P)=7$.
\end{itemize}
Todo junto es la cadena"""
    des = des.replace(viejo, nuevo)
    viejo2 = r'\end{desarrollo}'
    i = des.index(viejo2) + len(viejo2)
    duda = r"""

\begin{duda}
El enunciado dice ``verifique las desigualdades del Teorema~1'' sin escribirlas. En los apuntes
el Teorema~1 es $L(f,P_1)\le U(f,P_2)$ y el refinamiento es el Lema~1; en Spivak,
\emph{Calculus on Manifolds}, son el Lema~3-1 y el Corolario~3-2. Supongo que se pide la cadena
completa $s(f,P)\le s(f,Q)\le S(f,Q)\le S(f,P)$, que contiene a los dos, y por eso verifico ambos.
\end{duda}"""
    return des[:i] + duda + des[i:]


# ------------------------------------------------------------------ parte II: problemas
w(r'\parte{Parte II. Problemas propuestos}')
texto = '\n'.join(S)
bloques = re.split(r'% =+ PROBLEMA (\d+)\n', texto)
# bloques: [preambulo, '1', cuerpo1, '2', cuerpo2, ...]
for i in range(1, len(bloques), 2):
    k = int(bloques[i])
    cuerpo = bloques[i + 1]
    cuerpo = cuerpo.split('% ======================================================================== TABLA FINAL')[0]
    cuerpo = cuerpo.replace(r'\newpage', '')
    m = re.search(r'\\section\{Problema \d+\. (.*?)\}\n', cuerpo)
    titulo = m.group(1)
    cuerpo = cuerpo[m.end():]
    e0 = cuerpo.index(r'\begin{enunciado}{Enunciado}')
    e1 = cuerpo.index(r'\end{enunciado}')
    plan = cuerpo[e0 + len(r'\begin{enunciado}{Enunciado}'):e1]
    des = cuerpo[e1 + len(r'\end{enunciado}'):]
    if k == 1:
        des = arreglar_p1(des)
    plan, des = renumerar(plan), renumerar(des)
    etq = 'teo:crit' if k == 5 else f'pp:{k}'
    problema(etq, f'Problema propuesto {k}: {titulo}', plan, des)

w(r'''\vspace{1cm}
\textbf{Referencias.}
\begin{itemize}
\item M. Spivak, \emph{Calculus}, cap. 13 (Integrales): Lema 1 y Teoremas 1 a 8.
\item M. Spivak, \emph{Calculus on Manifolds}, cap. 3: criterio de Lebesgue (Teorema 3-8) y Fubini (Teorema 3-10).
\item J. R. Munkres, \emph{Analysis on Manifolds}, cap. 3.
\item T. M. Apostol, \emph{Mathematical Analysis}, cap. 14.
\end{itemize}

\end{document}''')

# ------------------------------------------------------------------ versión «a mano»
# figuras que no se parecen a los dibujos de Kevin (rejillas, 3D, mapas de color): fuera
QUITADAS = ['p01_particiones', 'p02_refinamiento', 'p03_particion_comun', 'p04_darboux_2d',
            'p06_diagonal', 'p07_triangulo', 'p09_dirichlet', 'p10_continuidad_uniforme',
            'p16_rectas', 'p18_region', 'p19_simetria', 'p20_secciones']
# pies de figura que hablaban de colores o de la figura vieja
PIES = {
    r'Lema 1. Al añadir $z$, el rectángulo inferior de la derecha sube de $m_k$ a' + '\n'
    "$m''$: la suma inferior gana el área aqua.":
    r'Lema 1. Izquierda: el rectángulo inferior $m_k(x_k-x_{k-1})$. Derecha: al añadir $z$, el'
    '\n' r'rectángulo de la derecha sube hasta el mínimo de $f$ en $[z,x_k]$; lo que gana la suma'
    '\n' "inferior es la ``ganancia''.",
    r'Los rectángulos naranjas (la diferencia $S-s$)': r'Los rectángulos rayados (la diferencia $S-s$)',
    r'Sumas inferiores (azul) y exceso de las superiores (naranja)' + '\n' + r'con $n=6$':
    r'Rectángulos de las sumas inferiores y, rayado, el exceso de las' + '\n' + r'superiores, con $n=6$',
    r'Problema 32. Cada sección $x=$ constante tiene área':
    r'Problema 32. La sección $x=$ constante de la región bajo $x^2y$ tiene área',
    '\n(círculos rojos de la figura). Faltan vértices': '.\nFaltan vértices',
}


def quitar_figura(txt, nombre):
    """Borra \\figura[...]{nombre}{pie} (el pie puede tener llaves y varias líneas)."""
    m = re.search(r'\\figura(?:aqui)?(?:\[[^\]]*\])?\{' + nombre + r'\}\{', txt)
    if not m:
        return txt
    i, nivel = m.end(), 1
    while nivel:
        nivel += {'{': 1, '}': -1}.get(txt[i], 0)
        i += 1
    while i < len(txt) and txt[i] == '\n':
        i += 1
    return txt[:m.start()] + txt[i:]


def a_mano(txt):
    for n in QUITADAS:
        txt = quitar_figura(txt, n)
        assert n not in txt, n
    for a, b in PIES.items():
        assert a in txt, a[:60]
        txt = txt.replace(a, b)
    # tamaños de las gráficas redibujadas (ahora con un solo panel o con letra más chica)
    txt = txt.replace(r'\figura[0.85]{p17_separable}', r'\figura[0.5]{p17_separable}')
    txt = txt.replace(r'\figura[0.62]{p13_linealidad}', r'\figura[0.86]{p13_linealidad}')
    # diagrama de los teoremas: sin cajas, flechas a pulso
    txt = re.sub(r'caja/\.style=\{[^}]*\}', r'caja/.style={font=\\small,align=center,inner sep=2pt}', txt)
    txt = txt.replace(r'flecha/.style={-{Stealth[length=2mm]},tinta}',
                      r'flecha/.style={-{Straight Barb[length=1.8mm]},line width=.6pt,'
                      r'decorate,decoration={random steps,segment length=6pt,amplitude=.5pt}}')
    # decimales con coma, como los escribe Kevin (no en tamaños ni anchos de figura)
    txt = re.sub(r'(?<![\[\d.])(\d+)\.(\d+)(?!\d|\s*(?:pt|cm|em|ex|mm|\\linewidth|\]))', r'\1{,}\2', txt)
    # con coma decimal, en conjuntos y pares de números el separador es «;»
    txt = re.sub(r'(\\\{|\()([0-9{},]*\{,\}[0-9{},]*)(\\\}|\))',
                 lambda m: m[1] + re.sub(r'(?<!\{),(?!\})', r';\\,', m[2]) + m[3], txt)
    return txt


open(os.path.join(AQUI, 'Solucion_problemas_propuestos_Analisis_2.tex'), 'w').write(a_mano('\n'.join(out)))
print('ok')
