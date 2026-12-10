"""Inventario de los elementos tipográficos de «Solución de problemas propuestos — Análisis 2»
que NO salen de la muestra manuscrita (fuente LetraKevin), y documento LaTeX que los muestra.

1. Lee el PDF compilado y cuenta cada glifo que no es LetraKevin (fuente + código, páginas).
2. Vuelve a dibujar las figuras (figuras_kevin.py) registrando qué símbolos toma matplotlib
   de su fuente de respaldo.
3. Clasifica los caracteres de LetraKevin según su origen (hoja 1, hoja 2, piezas, pluma)
   y cuenta cuántas veces aparece en el documento cada signo trazado con la pluma.
4. Escribe Elementos_tipograficos_externos.tex (compilar con lualatex, dos veces).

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
    import figuras_kevin as fk
    for f in fk.TODAS:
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
            m[f].add(n)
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


# ---------------------------------------------------------------- 4. de dónde sale cada carácter
FIGURAS = {   # nombre -> (origen, retoques)
    'a01_lema1': ('foto de tu hoja 1', ''),
    'a02_x2_n8': ('foto de tu hoja 1 (dos dibujos, lado a lado)', ''),
    'a03_limite_sn': ('foto de tu hoja 2', ''),
    'a04_exp_n4': ('foto de tu hoja 2', r'«0,6064» cambiado a «0,6664» con tu propio «6»'),
    'a05_continua': ('foto de tu hoja 2', ''),
    'a07_teorema6': ('foto de tu hoja 3', ''),
    'p12_cotas': ('foto de tu hoja 3', ''),
    'a06_teorema8': ('foto de tu hoja 4 (dos dibujos, lado a lado)', r'«equina» cambiado a «esquina» con tu propia «s»'),
}
QUITADAS = ['p01_particiones', 'p02_refinamiento', 'p03_particion_comun', 'p04_darboux_2d',
            'p06_diagonal', 'p07_triangulo', 'p09_dirichlet', 'p10_continuidad_uniforme',
            'p16_rectas', 'p18_region', 'p19_simetria', 'p20_secciones']


def origen_de_los_caracteres():
    """Clasifica los caracteres de LetraKevin según de dónde salen (lee el código de la fuente)."""
    sys.path.insert(0, os.path.join(AQUI, '..', 'fuente'))
    import construir_fuente as cf
    import muestra2 as m2
    indice = m2._indice()
    hoja1 = sorted(cf.CAJAS, key=lambda c: (not c.isupper(), not c.islower(), c))
    hoja2 = [k for k in list(m2.CLASES) + list(m2.RELLENO)
             if k in indice and k not in m2.UNICODE and k not in m2.DESCARTADOS and k[-1] not in '2s']
    hoja2 = [k for k in hoja2 if k not in '()[]{}'] + ['∑', '∏']
    de_piezas = {
        '. , : ; · … ⋯': 'el punto y la cola de tu «;»',
        '- – —': 'tu «−», estirado a tres largos',
        '≠': 'tu «=» con tu «/» encima',
        '¿ ¡': 'el «?» y el «!» (trazados por mí) girados',
        '\\$': 'tu «S» con una raya',
        'á é í ó ú ü ñ Á É Í Ó Ú Ü Ñ': 'tu letra con una tilde trazada por mí',
    }
    sustituidos = set(m2.CLASES) | set('.,:;·…-–—$')
    pluma = [c for c in cf.trazos_sinteticos() if c not in sustituidos] + list(m2.trazos_extra())
    return hoja1, hoja2, de_piezas, pluma, sorted(m2.LETRAS_DESCARTADAS)


def usos_letrakevin():
    """carácter -> (veces, páginas) para todo lo que está escrito con LetraKevin."""
    from pdfminer.layout import LTChar, LTContainer
    from pdfminer.high_level import extract_pages
    res = collections.defaultdict(lambda: [0, set()])

    def walk(o, pag):
        if isinstance(o, LTChar):
            if 'LetraKevin' in o.fontname:
                res[o.get_text()][0] += 1
                res[o.get_text()][1].add(pag)
        elif isinstance(o, LTContainer):
            for c in o:
                walk(c, pag)
    for i, page in enumerate(extract_pages(PDF, laparams=None), 1):
        for o in page:
            walk(o, i)
    return {k: (v[0], sorted(v[1])) for k, v in res.items()}


def esc(c):
    return {'\\': r'\textbackslash{}', '_': r'\_', '^': r'\textasciicircum{}', '~': r'\textasciitilde{}',
            '&': r'\&', '$': r'\$', '"': r'\char34{}', "'": r'\char39{}', '`': r'\char96{}',
            '<': r'\char60{}', '>': r'\char62{}', '|': r'\char124{}', '{': r'\{', '}': r'\}',
            '%': r'\%', '#': r'\#'}.get(c, c)


def main():
    inv = inventario_pdf()
    reg, _ = registro_figuras()
    fig2prob = figura_a_problema()
    usos = usos_letrakevin()
    hoja1, hoja2, de_piezas, pluma, descartadas = origen_de_los_caracteres()
    paginas_doc = max(p for _, ps in usos.values() for p in ps)
    w = []
    a = w.append
    externos_txt = {k: v for k, v in inv.items() if not k[2]}
    externos_fig = {k: v for k, v in inv.items() if k[2]}

    a(r'''\documentclass[11pt]{article}
\usepackage{apuntes_mano}
\usepackage{longtable}
\setlength{\LTpre}{4pt}\setlength{\LTpost}{6pt}
\newcommand{\fila}{\rule{0pt}{2.6ex}}
\begin{document}
\begin{center}
{\fontsize{22}{28}\selectfont Elementos tipográficos externos\par}\vspace{0.2cm}
{\large Lo que en «Solución de problemas propuestos -- Análisis 2» no sale de tu mano\par}
\end{center}
\vspace{0.3cm}

\textbf{Qué es esto.} Un script (\textit{elementos\_externos.py}) lee el PDF compilado, recorre
cada carácter de sus ''' + str(paginas_doc) + r''' páginas (figuras incluidas) y anota los que no son de la fuente
\textit{Letra Kevin}. Para las figuras hechas con matplotlib además las vuelve a dibujar y registra
cada símbolo que matplotlib tuvo que pedir a su fuente de respaldo.

\section*{Resumen}
''')
    if not inv and not reg:
        a(r'''\textbf{Ningún glifo del documento sale de una tipografía externa}: ni en el texto, ni en las
fórmulas, ni en las figuras. La versión anterior tenía 80 glifos externos distintos (Euler, Computer
Modern, AMS, y en las figuras BaKoMa y STIX); ahora todos esos símbolos salen de tu segunda hoja.

Eso no quiere decir que todo sea de tu mano. Hay cuatro cosas que no lo son y las detallo abajo:
\begin{enumerate}[leftmargin=1.5em,itemsep=2pt]
\item unos pocos signos que no estaban en ninguna de tus dos hojas y que tracé yo con la misma
«pluma» con la que re-trazo tus letras (sección 2);
\item los paréntesis, barras, llaves y raíces grandes: son los tuyos estirados (sección 3);
\item las rayas que \LaTeX{} traza solo: la de las fracciones, la de encima de la raíz y las de las
tablas (sección 4);
\item las seis gráficas que no dibujaste tú y que rehíce con tu letra y tu forma de graficar (sección 5).
\end{enumerate}

\textbf{Una sola pluma.} Todo el documento (texto, títulos, fórmulas, índices, rayas y figuras) está
trazado con el mismo grosor: 0,72\,pt, como si fuera una pluma de punta fija. No hay negritas: los
títulos son tu misma letra, solo un poco más grande, con el mismo trazo. Para lograrlo la fuente
\textit{Letra Kevin Trazo} tiene un trazo base finísimo y, al compilar, \textit{mano.lua} le añade un
contorno que depende del tamaño de la letra, de modo que el grosor total sea 0,72\,pt en cualquier
tamaño (en el texto normal, en un subíndice o en el título).
''')
    else:
        a(rf'''\textbf{{Atención:}} quedan {len(externos_txt)} glifos externos en el texto y {len(externos_fig)}
en las figuras (tabla de la sección 6), y {len(reg)} símbolos que matplotlib tomó de su respaldo.
''')

    # ------------------------------------------------ 1. hojas
    a(r'''\section*{1. Lo que sale de tus hojas}
\textbf{Hoja 1} (alfabeto): ''' + str(len(hoja1)) + r''' caracteres.
\begin{center}\Large
''' + r'\ '.join(esc(c) for c in hoja1) + r'''
\end{center}
\textbf{Hoja 2} (símbolos): ''' + str(len(hoja2)) + r''' símbolos. Las integrales, la sumatoria y el
productorio se agrandan en las fórmulas centradas; los paréntesis, corchetes y llaves de esta hoja
se usan como segunda versión de los de la hoja 1.
\begin{center}\Large
''' + r'\ '.join(esc(c) for c in hoja2) + r'''
\end{center}
La hoja 2 también trae un alfabeto. Esas letras se usan como segunda versión de las de la hoja 1,
salvo ''' + ', '.join(descartadas[:-1]) + ' y ' + descartadas[-1] + r''', que al recortarlas quedaron
confundibles con otra letra (la n parecía r, la u parecía a) y no las usé.

\textbf{Armados con piezas tuyas:}
\begin{center}
\begin{tabular}{@{}l l@{}}
''' + '\n'.join(rf'{k} & {v}\\' for k, v in de_piezas.items()) + r'''
\end{tabular}
\end{center}
\textbf{Para que no se repita la misma letra:} cada carácter tiene, además del original, dos o tres
versiones levemente deformadas (giro de $\pm2$°, escala de $\pm3\,\%$ y una ondulación muy suave) y, si
está en la hoja 2, la versión de esa hoja. Al compilar, \textit{mano.lua} elige una al azar para cada
letra, sube un poco cada letra respecto de la anterior dentro de cada palabra (la línea se curva hacia
arriba, como escribes tú), mueve cada palabra unas décimas de punto y le da a cada renglón una
inclinación distinta. Son desplazamientos de menos de medio milímetro; la semilla es fija, así que
el PDF sale igual cada vez que se compila.
''')

    # ------------------------------------------------ 2. pluma
    filas = []
    for c in pluma:
        n, ps = usos.get(c, (0, []))
        filas.append((c, n, ps))
    usados = [f for f in filas if f[1]]
    sin_usar = [f for f in filas if not f[1]]
    a(r'''\section*{2. Lo que tracé yo con la pluma}
No está en ninguna de tus hojas. Lo dibujé con trazos a mano alzada y lo pasé por el mismo
proceso que tus letras (esqueleto, pluma de grosor constante), así que tiene el mismo grosor de
trazo, pero la forma es mía. Los que \emph{sí} aparecen en el documento:
\begin{longtable}{@{}c r l@{}}
\textbf{Signo} & \textbf{Veces} & \textbf{Páginas}\\ \endhead
''' + '\n'.join(rf'{{\Large {esc(c)}}} & {n} & {paginas(ps)}\\' for c, n, ps in usados) + r'''
\end{longtable}
Están en la fuente pero este documento no los usa:
''' + r'\ \ '.join('{\\large ' + esc(c) + '}' for c, _, _ in sin_usar) + r'''.

Si escribes los de la primera lista en una hoja (con el mismo lapicero, derechos y sobre una línea)
y me mandas la foto, los cambio por los tuyos como hice con la hoja 2.
''')

    # ------------------------------------------------ 3. rayas
    a(r'''\section*{3. Los signos estirados}
Cuando un paréntesis, un corchete, una llave, una barra de valor absoluto o una raíz tienen que
abarcar una fracción o una suma, no se agranda la letra (eso engordaría el trazo): se estira tu
signo a lo alto, en diez pasos de 20\,\%, y se vuelve a trazar con la misma pluma. Los extremos de los
corchetes, el pico de la llave y la «v» de la raíz no se estiran, para que no se deformen. La
forma es la tuya, pero el estiramiento lo hice yo.

\section*{4. Lo que no es un glifo}
Estas cosas no son letras de ninguna tipografía (ni tuya ni externa): son rayas que dibuja el
programa, y por eso no aparecen en el conteo.
\begin{itemize}[leftmargin=1.2em,itemsep=2pt]
\item \textbf{Raya de fracción} y \textbf{raya de encima de la raíz} (el signo de la raíz es tuyo; la
raya que lo prolonga, no). Tienen el mismo grosor que la pluma (0,72\,pt), pero son rectas
perfectas, y es lo que más se nota a máquina.
\item \textbf{Rayas de las tablas} (la de la suma de Darboux del problema 4, etc.).
\item \textbf{Barras de $\overline{\int}$ y $\underline{\int}$} (integral superior e inferior) y de $\overline{A}$, $\underline{A}$.
\end{itemize}
Lo que pediste quitar ya no está: no hay recuadros, ni colores, ni rayas de título, ni el mapa de
dependencias de los Teoremas 1--8.
''')

    # ------------------------------------------------ 4. figuras
    figs = sorted(fig2prob, key=lambda f: (min(fig2prob[f]), f))
    a(r'''\section*{5. Las figuras}
{\small
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.4cm} >{\raggedright\arraybackslash}p{1.6cm} >{\raggedright\arraybackslash}p{5.2cm} >{\raggedright\arraybackslash}p{4.6cm}@{}}
\textbf{Figura} & \textbf{Problema} & \textbf{De dónde sale} & \textbf{Retoques}\\ \endhead
''')
    for f in figs:
        org, ret = FIGURAS.get(f, ('rehecha con matplotlib en tu estilo', ''))
        a(rf'\textit{{{f.replace("_", chr(92) + "_")}}} & {", ".join(map(str, sorted(fig2prob[f])))} & {org} & {ret}\\')
    a(r'''\end{longtable}}
\textbf{Fotos de tus dibujos.} Limpié el fondo (papel blanco), quité los bordes de la hoja y
adelgacé cada trazo hasta la pluma del documento: el programa (\textit{dibujos\_kevin.py}) busca la
línea central de cada trazo y lo vuelve a dibujar con el grosor reducido en la misma cantidad en
todas partes, de modo que tu trazo normal (entre 1,0 y 1,7\,pt en la foto) queda de 0,72\,pt. El lápiz
gris del primer dibujo del Lema 1 pasa a ser tinta negra. Lo que hiciste más grueso de lo normal
(el eje repasado, los números rellenos) queda algo más grueso en la misma proporción, y donde dos
trazos se cruzan queda un pequeño engrosamiento. Los números muy pequeños que ya se veían
borrosos en la foto (por ejemplo $\frac18$ y $\frac28$ del primer dibujo con $n=8$) siguen viéndose
borrosos: el programa no los reescribe. Los dos retoques usan trazos tuyos recortados de la misma
hoja. No toqué otras cosas que dejaste así en el dibujo: el «(con un salto» sin
cerrar, la $\int_a f$ sin el límite superior y los valores aproximados del eje de la figura del
límite de $s_n$.

\textbf{Gráficas rehechas.} Las de los problemas que no tenían dibujo tuyo: la letra es tu fuente; el
trazo es una línea con un temblor generado (no es tu pulso), con ejes que se cruzan y marcas que
atraviesan el eje como en tus dibujos, rayado a mano en lugar de relleno y decimales con coma.
Líneas y letras van con la misma pluma de 0,72\,pt; cada figura se dibuja al tamaño exacto con que
entra en la página (no se escala después, porque eso cambiaría el grosor), y su texto queda guardado
como trazos.

\textbf{Quitadas} (''' + str(len(QUITADAS)) + r'''): las gráficas en 3D, los mapas de calor y las cuadrículas que
no se parecían a nada de lo que dibujas: ''' + ', '.join(r'\textit{' + q.replace('_', r'\_') + '}' for q in QUITADAS) + r'''.
El texto de esos problemas se ajustó para no mencionarlas.
''')

    # ------------------------------------------------ 5. externos (solo si quedara alguno)
    if inv:
        a(r'''\section*{6. Glifos externos que quedan}
\begin{longtable}{@{}l r l l l@{}}
\textbf{Fuente} & \textbf{Código} & \textbf{Qué es} & \textbf{Veces} & \textbf{Páginas}\\ \endhead
''')
        for k in sorted(inv):
            n, ps = inv[k]
            que = T.get((k[0], k[1]), ('?', ''))[0]
            a(rf'{k[0]} & {k[1]} & {que} & {n} & {paginas(ps)}\\')
        a(r'\end{longtable}')
    a(r'\end{document}')
    open(SALIDA, 'w').write('\n'.join(w) + '\n')
    print('escrito', SALIDA, '| externos:', len(inv), '| respaldo matplotlib:', len(reg),
          '| trazados con pluma usados:', len(usados))


if __name__ == '__main__':
    main()
