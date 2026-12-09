"""Inventario de los elementos tipográficos de «Solución de problemas propuestos — Análisis 2»
que NO salen de la muestra manuscrita (fuente LetraKevin), y documento LaTeX que los muestra.

1. Lee el PDF compilado y cuenta cada glifo que no es LetraKevin (fuente + código, páginas).
2. Vuelve a dibujar las figuras registrando qué símbolos toma matplotlib de su fuente de respaldo.
3. Escribe Elementos_tipograficos_externos.tex (compilar con lualatex, dos veces).

Requiere pdfminer.six y el PDF ya compilado.
"""
import collections
import json
import os
import re
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(AQUI, 'Solucion_problemas_propuestos_Analisis_2.pdf')
TEX = os.path.join(AQUI, 'Solucion_problemas_propuestos_Analisis_2.tex')
SALIDA = os.path.join(AQUI, 'Elementos_tipograficos_externos.tex')


# ---------------------------------------------------------------- 1. inventario del PDF
def inventario_pdf():
    import pdfminer.converter as cv
    from pdfminer.layout import LTChar, LTContainer
    from pdfminer.high_level import extract_pages
    orig = cv.PDFLayoutAnalyzer.render_char

    def rc(self, matrix, font, fontsize, scaling, rise, cid, ncs, gs):
        adv = orig(self, matrix, font, fontsize, scaling, rise, cid, ncs, gs)
        self.cur_item._objs[-1].cid = cid
        return adv
    cv.PDFLayoutAnalyzer.render_char = rc
    res = collections.defaultdict(lambda: [0, set()])

    def walk(o, pag, fig):
        if isinstance(o, LTChar):
            base = re.sub(r'^[A-Z]{6}\+', '', o.fontname)
            if base.startswith('LetraKevin'):
                return
            # Type1 de TeX: el código del carácter; TrueType de matplotlib: el Unicode del ToUnicode
            clave = (base, ord(o.get_text()) if fig else o.cid, fig)
            res[clave][0] += 1
            res[clave][1].add(pag)
        elif isinstance(o, LTContainer):
            f = fig or type(o).__name__ == 'LTFigure'
            for c in o:
                walk(c, pag, f)
    for i, page in enumerate(extract_pages(PDF, laparams=None), 1):
        for o in page:
            walk(o, i, False)
    cv.PDFLayoutAnalyzer.render_char = orig
    return {k: (v[0], sorted(v[1])) for k, v in res.items()}


# ---------------------------------------------------------------- 2. respaldo de matplotlib
def registro_figuras():
    os.environ['LETRA_MANO'] = os.path.join(AQUI, '..', 'fuente')
    os.environ['FIG_DIR'] = tempfile.mkdtemp()
    sys.path.insert(0, os.path.join(AQUI, 'figuras'))
    import matplotlib
    matplotlib.use('pdf')
    import matplotlib._mathtext as mt
    import matplotlib.mathtext as mtx
    reg = collections.defaultdict(set)
    actual = ['?']
    orig = mt.TruetypeFonts._get_info

    def info(self, fontname, font_class, sym, fontsize, dpi):
        r = orig(self, fontname, font_class, sym, fontsize, dpi)
        if 'Letra' not in r.font.family_name:
            reg[(os.path.basename(r.font.fname), int(r.num))].add((sym, actual[0]))
        return r
    mt.TruetypeFonts._get_info = info
    import figuras_problemas as fp
    import figuras_apuntes as fa
    for f in fp.TODAS + fa.TODAS:
        mtx.MathTextParser._parse_cached.cache_clear()
        actual[0] = f.__name__
        f()
    mt.TruetypeFonts._get_info = orig
    return reg, os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')


def figura_a_problema():
    """nombre de figura -> números de problema (una figura puede aparecer en dos problemas)."""
    n, m = 0, collections.defaultdict(set)
    for lin in open(TEX):
        if lin.startswith(r'\planteamiento'):
            n += 1
        for f in re.findall(r'\\figura[a-z]*(?:\[[0-9.]+\])?\{(\w+)\}', lin):
            m[f.split('_')[0]].add(n)
    return m


# ---------------------------------------------------------------- 3. descripciones
# (fuente, código) -> (qué es, comando LaTeX)
T = {
    ('EURM10', 0): ('gamma mayúscula', 'Gamma'),
    ('EURM10', 1): ('delta mayúscula (incrementos)', 'Delta'),
    ('EURM10', 11): ('alfa', 'alpha'),
    ('EURM10', 12): ('beta', 'beta'),
    ('EURM10', 13): ('gamma', 'gamma'),
    ('EURM10', 14): ('delta', 'delta'),
    ('EURM10', 17): ('eta', 'eta'),
    ('EURM10', 26): ('ro', 'rho'),
    ('EURM10', 34): ('épsilon', 'varepsilon'),
    ('EURM10', 39): ('fi', 'varphi'),
    ('EURM10', 58): ('punto de los puntos suspensivos en fórmulas (3 por cada «…»)', 'dots'),
    ('EURM10', 96): ('ele caligráfica (longitud de un intervalo)', 'ell'),
    ('EUEX10', 33): ('flecha (tiende a, va a)', 'to'),
    ('EUEX10', 35): ('flecha hacia abajo (decrece a)', 'downarrow'),
    ('EUEX10', 40): ('implicación hacia la izquierda', 'Leftarrow'),
    ('EUEX10', 41): ('implicación', 'Rightarrow'),
    ('EUEX10', 49): ('infinito', 'infty'),
    ('EUEX10', 80): ('sumatoria, tamaño de texto', 'sum'),
    ('EUEX10', 81): ('productoria, tamaño de texto', 'prod'),
    ('EUEX10', 82): ('integral, tamaño de texto', 'int'),
    ('EUEX10', 88): ('sumatoria, tamaño destacado', 'sum'),
    ('EUEX10', 89): ('productoria, tamaño destacado', 'prod'),
    ('EUEX10', 90): ('integral, tamaño destacado', 'int'),
    ('EUEX8', 33): (r'flecha en subíndice ($n\to\infty$ bajo el lim)', 'to'),
    ('EUEX8', 49): ('infinito en subíndice o exponente', 'infty'),
    ('EUSM10', 95): ('«o» lógico: partición común de dos particiones', 'vee'),
    ('EUFM10', 61): ('cuerpo de la flecha larga de implicación (no es un «=» suelto)', 'implies'),
    ('CMSY10', 1): ('punto centrado (producto)', 'cdot'),
    ('CMSY10', 2): ('por (producto cartesiano, producto)', 'times'),
    ('CMSY10', 3): (r'asterisco matemático, en la etiqueta ($\ast$)', 'ast'),
    ('CMSY10', 6): ('más o menos', 'pm'),
    ('CMSY10', 14): ('composición', 'circ'),
    ('CMSY10', 17): ('idénticamente igual', 'equiv'),
    ('CMSY10', 19): ('contiene o es igual (refinamiento)', 'supseteq'),
    ('CMSY10', 20): ('menor o igual', 'leq'),
    ('CMSY10', 21): ('mayor o igual', 'geq'),
    ('CMSY10', 25): ('aproximadamente igual', 'approx'),
    ('CMSY10', 26): ('subconjunto', 'subset'),
    ('CMSY10', 50): ('pertenece', 'in'),
    ('CMSY10', 54): ('barra de negación: con tu «=» forma el «distinto de»', 'neq'),
    ('CMSY10', 55): ('pie de la flecha «se manda a»', 'mapsto'),
    ('CMSY10', 56): ('para todo', 'forall'),
    ('CMSY10', 57): ('existe', 'exists'),
    ('CMSY10', 76): ('ele caligráfica (integral inferior en Fubini)', r'mathcal\{L\}'),
    ('CMSY10', 82): ('erre caligráfica (funciones integrables)', r'mathcal\{R\}'),
    ('CMSY10', 85): ('u caligráfica (integral superior en Fubini)', r'mathcal\{U\}'),
    ('CMSY10', 91): ('unión', 'cup'),
    ('CMSY10', 92): ('intersección', 'cap'),
    ('CMSY10', 100): ('techo, izquierda', 'lceil'),
    ('CMSY10', 101): ('techo, derecha', 'rceil'),
    ('CMSY10', 106): ('barra de valor absoluto', 'lvert'),
    ('CMSY10', 107): ('doble barra de norma', 'lVert'),
    ('CMSY10', 112): ('raíz cuadrada (el trazo es una raya)', 'sqrt'),
    ('CMSY8', 1): ('punto centrado, en subíndice', 'cdot'),
    ('CMSY8', 2): ('por, en subíndice', 'times'),
    ('CMSY8', 26): ('subconjunto, en subíndice', 'subset'),
    ('CMSY8', 48): ('prima (derivada, partición nueva)', "'"),
    ('CMSY8', 50): ('pertenece, en subíndice', 'in'),
    ('CMSY8', 91): ('unión, en subíndice', 'cup'),
    ('CMSY8', 106): ('barra, en subíndice', 'lvert'),
    ('CMSY8', 112): ('raíz, en exponente o subíndice', 'sqrt'),
    ('CMSY6', 48): ('prima en segundo nivel de subíndice', "'"),
    ('CMEX10', 0): ('paréntesis izquierdo, tamaño «big»', 'big('),
    ('CMEX10', 1): ('paréntesis derecho, tamaño «big»', 'big)'),
    ('CMEX10', 2): ('corchete izquierdo, tamaño «big»', 'big['),
    ('CMEX10', 3): ('corchete derecho, tamaño «big»', 'big]'),
    ('CMEX10', 12): ('tramo de barra extensible (valor absoluto grande)', r'left|'),
    ('CMEX10', 13): ('tramo de doble barra extensible (norma grande)', r'left\textbackslash|'),
    ('CMEX10', 16): ('paréntesis izquierdo, tamaño «Big»', 'Big('),
    ('CMEX10', 17): ('paréntesis derecho, tamaño «Big»', 'Big)'),
    ('CMEX10', 40): ('llave izquierda de definición por casos', r'begin\{cases\}'),
    ('CMEX10', 104): ('corchete izquierdo, tamaño «Big»', 'Big['),
    ('CMEX10', 105): ('corchete derecho, tamaño «Big»', 'Big]'),
    ('CMEX10', 112): ('raíz cuadrada grande', 'sqrt'),
    ('MSAM10', 4): ('cuadrado negro de fin de demostración', 'blacksquare'),
    ('MSAM10', 88): ('visto bueno (verificación)', 'checkmark'),
    ('MSBM10', 63): ('conjunto vacío', 'varnothing'),
    ('MSBM10', 78): ('naturales', r'mathbb\{N\}'),
    ('MSBM10', 81): ('racionales', r'mathbb\{Q\}'),
    ('MSBM10', 82): ('reales', r'mathbb\{R\}'),
}
# símbolo de mathtext -> qué es
F = {
    r'\int': 'integral', r'\sum': 'sumatoria', r'\varepsilon': 'épsilon', r'\delta': 'delta',
    r'\Delta': 'delta mayúscula', r'\to': 'flecha', r'\Rightarrow': 'implicación', r'\prime': 'prima',
    r'\infty': 'infinito', r'\in': 'pertenece', r'\cup': 'unión', r'\cap': 'intersección',
    r'\vee': 'partición común', r'\lceil': 'techo, izquierda', r'\rceil': 'techo, derecha',
    r'\cdot': 'punto centrado', r'\pm': 'más o menos', r'\circ': 'composición',
    r'\geq': 'mayor o igual', r'\approx': 'aproximadamente igual', r'\subset': 'subconjunto',
    r'\leq': 'menor o igual', r'\iint': 'integral doble', r'\mapsto': 'se manda a',
    'Q': 'racionales (doble trazo)',
}
FAMILIA = {
    'EURM10': ('Euler Roman', 'Hermann Zapf para la AMS (Euler)', r'letras griegas, $\ell$, punto de $\dots$'),
    'EUEX10': ('Euler Extension', 'Hermann Zapf para la AMS (Euler)', r'$\sum$ $\prod$ $\int$, flechas, $\infty$'),
    'EUEX8': ('Euler Extension 8 pt', 'Hermann Zapf para la AMS (Euler)', r'$\to$ e $\infty$ en subíndices'),
    'EUSM10': ('Euler Script', 'Hermann Zapf para la AMS (Euler)', r'$\vee$'),
    'EUFM10': ('Euler Fraktur', 'Hermann Zapf para la AMS (Euler)', r'cuerpo de $\implies$'),
    'CMSY10': ('Computer Modern Symbols', 'Donald Knuth (Computer Modern)', 'relaciones y operadores'),
    'CMSY8': ('Computer Modern Symbols 8 pt', 'Donald Knuth (Computer Modern)', 'lo mismo en subíndices'),
    'CMSY6': ('Computer Modern Symbols 6 pt', 'Donald Knuth (Computer Modern)', 'prima en segundo nivel'),
    'CMEX10': ('Computer Modern Extension', 'Donald Knuth (Computer Modern)', 'delimitadores grandes'),
    'MSAM10': ('AMS Symbols A', 'American Mathematical Society', r'$\blacksquare$ $\checkmark$'),
    'MSBM10': ('AMS Symbols B', 'American Mathematical Society', r'$\N$ $\Q$ $\R$ $\varnothing$'),
}
ORDEN = ['EURM10', 'EUEX10', 'EUEX8', 'EUSM10', 'EUFM10', 'CMSY10', 'CMSY8', 'CMSY6', 'CMEX10',
         'MSAM10', 'MSBM10']
TTF = {'Cmsy10': 'cmsy10.ttf', 'Cmex10': 'cmex10.ttf', 'Cmmi10': 'cmmi10.ttf', 'Cmr10': 'cmr10.ttf',
       'STIXGeneral-Regular': 'STIXGeneral.ttf', 'STIXGeneral-Italic': 'STIXGeneralItalic.ttf'}
TTF_FAM = {
    'cmsy10.ttf': ('Computer Modern Symbols (BaKoMa, TrueType)', 'Knuth; conversión de B. K. Malyshev, incluida en matplotlib'),
    'cmex10.ttf': ('Computer Modern Extension (BaKoMa)', 'ídem'),
    'cmmi10.ttf': ('Computer Modern Math Italic (BaKoMa)', 'ídem'),
    'cmr10.ttf': ('Computer Modern Roman (BaKoMa)', 'ídem'),
    'STIXGeneral.ttf': ('STIX General', 'consorcio STI Pub, incluida en matplotlib'),
    'STIXGeneralItalic.ttf': ('STIX General Italic', 'ídem'),
}


def paginas(ps):
    """[2,3,4,8,10,11] -> '2–4, 8, 10–11'"""
    out, i = [], 0
    while i < len(ps):
        j = i
        while j + 1 < len(ps) and ps[j + 1] == ps[j] + 1:
            j += 1
        out.append(str(ps[i]) if i == j else f'{ps[i]}–{ps[j]}')
        i = j + 1
    return ', '.join(out)


def main():
    inv = inventario_pdf()
    reg, ttfdir = registro_figuras()
    fig2prob = figura_a_problema()
    w = []
    a = w.append

    txt = {k: v for k, v in inv.items() if not k[2]}
    fig = {k: v for k, v in inv.items() if k[2]}
    faltan = [k for k in txt if (k[0], k[1]) not in T]
    if faltan:
        raise SystemExit(f'glifos sin descripción: {faltan}')
    usos_txt = sum(v[0] for v in txt.values())
    usos_fig = sum(v[0] for v in fig.values())

    a(r'''\documentclass[11pt]{article}
\usepackage{apuntes_mano}
\usepackage{longtable}
\fancyhead[L]{\color{tinta}Elementos tipográficos externos}
\fancyhead[R]{\color{tinta}Análisis 2}
\setlength{\LTpre}{4pt}\setlength{\LTpost}{6pt}
% glifo de una fuente TFM de TeX (fuente, código) o de un TrueType (ruta, código)
\newcommand{\gT}[3][20pt]{\gcentro{\font\gx=#2 at #1\gx\char#3\relax}}
\newcommand{\gF}[3][20pt]{\gcentro{\font\gx=[''' + ttfdir + r'''/#2] at #1\gx\char#3\relax}}
\newcommand{\gcentro}[1]{\raisebox{\dimexpr 0.32em-(\height-\depth)/2\relax}{#1}}
\newcommand{\cmd}[1]{{\color{tinta!85!black}\textbackslash #1}}
\newcommand{\fila}{\rule{0pt}{2.6ex}}
\begin{document}
\thispagestyle{empty}
\begin{center}
{\color{tinta}\rule{\linewidth}{1.2pt}\par\vspace{0.3cm}
{\fontsize{26}{32}\selectfont\bfseries Elementos tipográficos externos\par}\vspace{0.15cm}
{\large Lo que en «Solución de problemas propuestos — Análisis 2» no sale de tu muestra manuscrita\par}
\vspace{0.3cm}\rule{\linewidth}{1.2pt}\par}
\end{center}
''')
    n_txt = len(txt)
    n_fig = len(fig)
    a(r'''\begin{enunciado}
\textbf{\color{tinta}Qué es esto.} Tu muestra trae el alfabeto, los dígitos y
\# @ * \% ( ) [ ] \{ \}. Todo el texto del documento, los dígitos, las letras dentro de las
fórmulas y los rótulos de las figuras salen de esa muestra. Lo que sigue es lo que \emph{no} sale de
ella porque no estaba en la muestra: los símbolos matemáticos. No los dibujé: el documento los toma
tal cual de tipografías ya existentes que vienen con \TeX{} y con matplotlib.

\textbf{\color{tinta}Cómo lo conté.} No es una lista hecha a ojo. Un script
(\textit{elementos\_externos.py}) lee el PDF compilado, recorre cada carácter de las 39 páginas
(figuras incluidas) y anota los que no son de la fuente \textit{Letra Kevin}: fuente, código del
glifo, cuántas veces aparece y en qué páginas. Para las figuras además vuelve a dibujarlas y registra
qué símbolo pidió cada una a la fuente de respaldo de matplotlib.
\end{enunciado}

\section*{Resumen}
''' + f'''En el texto aparecen \\textbf{{{n_txt} glifos externos distintos}}, usados \\textbf{{{usos_txt} veces}};
en las figuras, \\textbf{{{n_fig} glifos distintos}} usados \\textbf{{{usos_fig} veces}}. Todos son
símbolos matemáticos o delimitadores; ninguna letra latina ni ningún dígito sale de fuera.
''' + r'''

\begin{duda}
\begin{itemize}[leftmargin=1.2em,itemsep=2pt]
\item Las fuentes \emph{Euler} (Hermann Zapf, para la AMS) dan las letras griegas, $\sum$, $\int$ y las flechas
porque el estilo carga el paquete \textit{euler}; los demás símbolos ($\leq$, $\in$, $\subset$, …) vienen de
\emph{Computer Modern} (Knuth), que es la fuente matemática por omisión de \LaTeX.
\item En las figuras, matplotlib busca primero el símbolo en tu fuente y, si no está, usa su
respaldo: Computer Modern en versión TrueType (BaKoMa) y, para la integral doble, la flecha «se manda a» y
la Q de los racionales, la fuente STIX. Por eso la épsilon de las figuras
(\gF[11pt]{cmmi10.ttf}{34}, Computer Modern) no es idéntica a la del texto ($\eps$, Euler).
\item La $\Delta$ y la $\nabla$ \emph{sí} están en tu muestra, pero no las pasé a la fuente: la $\Delta$ del documento sale
de Euler (texto) y de Computer Modern (figura del problema 26). Es lo más fácil de corregir.
\item Las rayas (de fracción, de la raíz, de las tablas), los marcos de los recuadros, el mapa de
dependencias y los dibujos de las figuras no son glifos de ninguna tipografía: son líneas trazadas por
\LaTeX, TikZ o matplotlib, y no aparecen en este inventario.
\end{itemize}
\end{duda}

\begin{center}\small
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{6.2cm} >{\raggedright\arraybackslash}p{2.2cm} >{\raggedright\arraybackslash}p{4.3cm} r r@{}}
\toprule
\textbf{Fuente} & \textbf{Diseño} & \textbf{Qué aporta} & \textbf{Glifos} & \textbf{Usos}\\
\midrule
\multicolumn{5}{@{}l}{\textit{En el texto (\LaTeX)}}\\
''')
    corto = {'Hermann Zapf para la AMS': 'Zapf (AMS)', 'Donald Knuth': 'Knuth',
             'American Mathematical Society': 'AMS'}
    for f in ORDEN:
        ks = [k for k in txt if k[0] == f]
        nom, dis, que = FAMILIA[f]
        a(rf'{nom} \textit{{({f.lower()})}} & {corto[dis.split(" (")[0]]} & {que} & {len(ks)} & {sum(txt[k][0] for k in ks)}\\')
    a(r'\midrule \multicolumn{5}{@{}l}{\textit{En las figuras (respaldo de matplotlib)}}\\')
    for pdfname, archivo in TTF.items():
        ks = [k for k in fig if k[0] == pdfname]
        nom, dis = TTF_FAM[archivo]
        dis = 'Knuth, Malyshev' if archivo.startswith('cm') else 'STI Pub'
        a(rf'{nom.split(" (")[0]} \textit{{({archivo})}} & {dis} & & {len(ks)} & {sum(fig[k][0] for k in ks)}\\')
    a(r'''\bottomrule
\end{tabular}
\end{center}

''')

    # ------------------------------------------------ tablas por fuente (texto)
    a(r'\section*{1. Símbolos del texto, por tipografía}')
    a(r'''En cada fila: el glifo tal como está en la fuente original, qué es, el comando de \LaTeX\ que lo
produce, cuántas veces aparece y en qué páginas del documento.''')
    for f in ORDEN:
        ks = sorted([k for k in txt if k[0] == f], key=lambda k: k[1])
        nom, dis, que = FAMILIA[f]
        a(r'\needspace{6\baselineskip}')
        a(rf'\subsection*{{{nom} \textmd{{\textit{{({f.lower()}, {dis})}}}}}}')
        a(r'''\begin{longtable}{@{}>{\centering\arraybackslash}m{1.6cm} >{\raggedright\arraybackslash}m{5.8cm} >{\raggedright\arraybackslash}m{3.0cm} >{\raggedleft\arraybackslash}m{0.9cm} >{\raggedright\arraybackslash}m{3.2cm}@{}}
\toprule \textbf{Glifo} & \textbf{Qué es} & \textbf{Comando} & \textbf{Usos} & \textbf{Páginas}\\ \midrule \endhead
\bottomrule \endfoot \bottomrule \endlastfoot''')
        for k in ks:
            n, ps = txt[k]
            que, cm = T[(k[0], k[1])]
            com = cm if cm == "'" else r'\cmd{' + cm + '}'
            a(rf'\gT{{{f.lower()}}}{{{k[1]}}} & \fila {que} & {com} & {n} & {paginas(ps)}\\')
        a(r'\end{longtable}')

    a(r'''\subsection*{Símbolos compuestos}
Algunos símbolos del documento no son un glifo sino varios pegados; en la tabla de arriba aparecen
por piezas:
\begin{center}
\begin{tabular}{@{}c l@{}}
\toprule
\textbf{Se ve} & \textbf{Piezas}\\ \midrule
$\implies$ & cuerpo «=» de Euler Fraktur + punta $\Rightarrow$ de Euler Extension\\
$\neq$ & barra de negación de Computer Modern + el «=» de tu letra (*)\\
$\mapsto$ & pie de Computer Modern + flecha de Euler Extension\\
$\sqrt{x}$ & signo de raíz de Computer Modern + una raya horizontal\\
$\dots$ & tres puntos de Euler Roman (en el texto normal «…» es de tu letra)\\
$\Big(\ \Big)$, $\big[\ \big]$ & tamaños fijos de Computer Modern Extension\\
\bottomrule
\end{tabular}
\end{center}
(*) La barra está pensada para el «=» de Computer Modern, que es más ancho que el tuyo, y por eso
queda corrida hacia la izquierda: se nota en las 7 apariciones de «distinto de» del documento
(páginas 21--23, 25 y 38). Se arregla dibujando el «distinto de» con tu propia barra «/».
''')

    # ------------------------------------------------ figuras
    a(r'''\section*{2. Símbolos de las figuras}
Las figuras se dibujaron con matplotlib usando tu fuente; estos símbolos no estaban en ella y matplotlib
los tomó de su fuente de respaldo. La columna «Problema» dice en la figura de qué problema aparece.
\begin{longtable}{@{}>{\centering\arraybackslash}m{1.5cm} >{\raggedright\arraybackslash}m{3.6cm} >{\raggedright\arraybackslash}m{3.5cm} >{\raggedleft\arraybackslash}m{0.95cm} >{\raggedright\arraybackslash}m{2.4cm} >{\raggedright\arraybackslash}m{2.0cm}@{}}
\toprule \textbf{Glifo} & \textbf{Qué es} & \textbf{Fuente} & \textbf{Usos} & \textbf{Páginas} & \textbf{Problema}\\ \midrule \endhead
\bottomrule \endfoot \bottomrule \endlastfoot''')
    for k in sorted(fig, key=lambda k: (TTF[k[0]], k[1])):
        n, ps = fig[k]
        archivo = TTF[k[0]]
        info = reg.get((archivo, k[1]), set())
        syms = sorted({s for s, _ in info})
        figs = sorted({p for _, fn in info for p in fig2prob.get(fn, ())})
        que = ', '.join(F.get(s, s) for s in syms) or '?'
        a(rf'\gF{{{archivo}}}{{{k[1]}}} & \fila {que} & \textit{{{archivo}}} & {n} & {paginas(ps)} & '
          + ', '.join(str(p) for p in figs) + r'\\')
    a(r'\end{longtable}')

    # ------------------------------------------------ apéndice: sintéticos de LetraKevin
    sint = ['.', ',', ';', ':', '!', '?', '¿', '¡', '-', '–', '—', '−', '+', '=', '<', '>', '/', '\\',
            '|', '_', "'", '"', '‘', '’', '“', '”', '~', '^', '`', '°', '·', '•', '×', '…', '&', '«',
            '»', '$', 'ı']
    acent = list('áéíóúüñàèâêÁÉÍÓÚÜÑ')
    a(r'''\section*{Apéndice A. Lo que está en tu fuente pero no en tu muestra}
Esto \emph{no} viene de una tipografía externa, pero tampoco de tu mano: lo dibujé yo con la misma
«pluma» de grosor constante que uso para re-trazar tus letras, porque la muestra no lo traía. Lo
incluyo para que tengas el panorama completo de lo que no es tuyo.

\textbf{Signos dibujados con la pluma} (¿ y ¡ son ? y ! girados; \$ es tu S con una barra):
\begin{center}
''' + r'\ '.join(rf'\fbox{{\fontsize{{20}}{{24}}\selectfont\strut\char{ord(c)}\relax}}' for c in sint) + r'''
\end{center}
\textbf{Letras con tilde}: la letra es tuya, la tilde o la diéresis la dibujé yo:
\begin{center}
''' + r'\ '.join(rf'\fbox{{\fontsize{{20}}{{24}}\selectfont\strut {c}}}' for c in acent) + r'''
\end{center}
\textbf{Negrita y cursiva}: no son muestras aparte. La negrita es tu trazo con una pluma más gruesa
y la cursiva es tu letra inclinada 11°; por ejemplo:
\textbf{negrita}, \textit{cursiva}, \textbf{\textit{las dos}}.
''')

    # ------------------------------------------------ apéndice: plantilla
    grupos = [
        ('Letras griegas', [('eurm10', 11), ('eurm10', 12), ('eurm10', 13), ('eurm10', 14),
                            ('eurm10', 34), ('eurm10', 17), ('eurm10', 26), ('eurm10', 39),
                            ('eurm10', 0), ('eurm10', 1)]),
        ('Relaciones', [('cmsy10', 20), ('cmsy10', 21), ('cmsy10', 25), ('cmsy10', 17),
                        ('cmsy10', 50), ('cmsy10', 26), ('cmsy10', 19), ('neq', 0)]),
        ('Operadores', [('euex10', 88), ('euex10', 89), ('euex10', 90), ('stix', 0x222C),
                        ('cmsy10', 91), ('cmsy10', 92), ('eusm10', 95), ('cmsy10', 2), ('cmsy10', 1),
                        ('cmsy10', 3), ('cmsy10', 6), ('cmsy10', 14), ('cmsy10', 112)]),
        ('Flechas y lógica', [('euex10', 33), ('euex10', 35), ('euex10', 41), ('euex10', 40),
                              ('implies', 0), ('mapsto', 0), ('cmsy10', 56), ('cmsy10', 57)]),
        ('Conjuntos y otros', [('msbm10', 78), ('msbm10', 81), ('msbm10', 82), ('msbm10', 63),
                               ('euex10', 49), ('cmsy8', 48), ('eurm10', 96), ('cmsy10', 107),
                               ('cmsy10', 100), ('cmsy10', 101), ('msam10', 4), ('msam10', 88),
                               ('cmsy10', 76), ('cmsy10', 82), ('cmsy10', 85)]),
    ]

    def ref(f, c):
        if f == 'neq':
            return r'$\neq$'
        if f == 'implies':
            return r'$\implies$'
        if f == 'mapsto':
            return r'$\mapsto$'
        if f == 'stix':
            return rf'{{\font\gx=[{ttfdir}/STIXGeneral.ttf] at 14pt\gx\char{c}\relax}}'
        return rf'{{\font\gx={f} at 14pt\gx\char{c}\relax}}'
    total = sum(len(g) for _, g in grupos)
    a(r'''\clearpage
\section*{Apéndice B. Plantilla para escribirlos a mano}
Son los ''' + str(total) + r''' símbolos distintos de las tablas anteriores (sin repetir tamaños). Si
escribes cada uno dentro de su caja (con lapicero o lápiz oscuro, apoyado en la línea de base) y me
mandas una foto derecha y bien iluminada, los paso a tu fuente igual que hice con el alfabeto, y el
documento deja de depender de Euler y Computer Modern. Los delimitadores grandes no hacen falta: tus
paréntesis, corchetes y llaves ya están en la muestra, aunque estirarlos cambia el grosor del trazo.
''')
    for titulo, g in grupos:
        a(r'\needspace{9\baselineskip}\subsection*{' + titulo + '}')
        a(r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm]')
        for i, (f, c) in enumerate(g):
            col, fil = i % 7, i // 7
            x, y = col * 2.35, -fil * 2.75
            a(rf'\draw[gris!70,line width=0.5pt] ({x},{y}) rectangle ++(2.1,-2.1);')
            a(rf'\draw[gris!40,dashed,line width=0.3pt] ({x},{y - 1.45}) -- ++(2.1,0);')
            a(rf'\node[anchor=north west,inner sep=2pt,text=gris] at ({x},{y}) {{\small {ref(f, c)}}};')
            if (f, c) == ('eurm10', 1):
                a(rf'\node[text=gris,font=\scriptsize,align=center] at ({x + 1.05},{y - 1.8}) {{ya está en\\tu muestra}};')
        a(r'\end{tikzpicture}\end{center}')
    a(r'\end{document}')
    open(SALIDA, 'w').write('\n'.join(w) + '\n')
    print('escrito', SALIDA, '| texto:', n_txt, 'glifos,', usos_txt, 'usos | figuras:', n_fig, 'glifos,', usos_fig, 'usos')


if __name__ == '__main__':
    main()
