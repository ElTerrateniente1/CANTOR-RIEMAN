# Cantor y Riemann: la topología a finales del siglo XIX

Material sobre los aportes de Georg Cantor y Bernhard Riemann a la evolución de la
topología, con una transición para enlazarlo con los aportes de Cauchy y Weierstrass.

| Archivo | Contenido |
|---|---|
| [`documento/Cantor_Riemann_Topologia.pdf`](documento/Cantor_Riemann_Topologia.pdf) | Documento de 8 páginas: contexto, Riemann, Cantor, comparación, cronología, matices historiográficos, transición y referencias. |
| [`transicion/Transicion_Cauchy-Weierstrass_a_Riemann-Cantor.md`](transicion/Transicion_Cauchy-Weierstrass_a_Riemann-Cantor.md) | Transición lista para integrar: versión breve, guion oral de ≈ 1 minuto y puentes concretos. |
| [`documento/Temas_2_y_3_Cauchy-Weierstrass_Cantor-Riemann.pdf`](documento/Temas_2_y_3_Cauchy-Weierstrass_Cantor-Riemann.pdf) | Documento breve (5 páginas) de los puntos 2 y 3: qué hizo cada uno (Cauchy, Weierstrass, Riemann, Cantor), con 33 fuentes numeradas y enlazadas. |
| [`presentacion/Temas_2_y_3_Cauchy-Weierstrass_Cantor-Riemann.pptx`](presentacion/Temas_2_y_3_Cauchy-Weierstrass_Cantor-Riemann.pptx) | Presentación PowerPoint (12 diapositivas, con notas del orador) basada en ese documento; mismas citas numeradas. |
| `documento/generar_pdf.py` | Genera el PDF con ReportLab. |
| `documento/generar_pdf_temas_2_3.py` | Genera el PDF de los puntos 2 y 3 y `referencias_temas_2_3.json`. |
| `presentacion/generar_pptx.js`, `presentacion/generar_toro.py` | Generan el .pptx (pptxgenjs) y la ilustración del toro. |
| `documento/preparar_fuentes.sh` | Descarga EB Garamond e IBM Plex Sans (SIL OFL 1.1) y crea las instancias estáticas. |

La presentación (3 diapositivas sobre el tema más 1 de transición, con notas del
orador) está publicada como Artifact de claude.ai y se descarga desde allí como .pptx o PDF.

## Guía de estudio y videos: topología general hasta los axiomas de separación

Práctica completa para un curso de tercer año de licenciatura: teoría con demostraciones
paso a paso (sistemas de deducción con justificación de cada línea), los ejercicios de los dos
talleres de la Universidad de Panamá resueltos uno por uno, y prácticas propuestas con pistas.

| Archivo | Contenido |
|---|---|
| [`guia/Guia_Topologia_General.pdf`](guia/Guia_Topologia_General.pdf) | Guía de estudio (144 páginas, 16 capítulos + apéndice). Fuente LaTeX en `guia/` (`Guia_Topologia_General.tex`, `preambulo.tex`, `capitulos/`). |
| [`guia/Hoja_de_formulas.pdf`](guia/Hoja_de_formulas.pdf) | Hoja de fórmulas (3 páginas): definiciones, caracterizaciones, teoremas y trucos de todos los capítulos (incluidos los radios con la desigualdad triangular), contraejemplos de referencia y resultados de los talleres. Fuente: `guia/Hoja_de_formulas.tex`. |
| [`guia/Solucionario_Taller_Axiomas_de_separacion.pdf`](guia/Solucionario_Taller_Axiomas_de_separacion.pdf) | Solucionario independiente (14 páginas) del taller de axiomas de separación: los 7 ejercicios con demostración paso a paso o contraejemplo, las lecturas de $\tau_X$ (discreta, cofinita, indiscreta, punto particular), el criterio exacto del ejercicio 4 y una tabla con las respuestas según tres convenios (taller, Munkres, Steen–Seebach). Segunda parte: la escala $T_5\Rightarrow T_4\Rightarrow T_3\Rightarrow T_2\Rightarrow T_1\Rightarrow T_0$ y un contraejemplo demostrado para cada recíproco (Sierpiński, cofinita infinita, $\mathbb R_K$, plano de Sorgenfrey, plancha de Tychonoff). Fuente: `guia/Solucionario_Taller_Axiomas_de_separacion.tex`. |
| [`guia/verificar_talleres.py`](guia/verificar_talleres.py) | Comprueba por fuerza bruta todas las respuestas finitas de los talleres (topologías, cerrados, clausuras, continuidad, homeomorfismos, conteos: 29 topologías de 3 puntos, 163 pares comparables, 43 y 60 topologías de 4 y 5 elementos, 19 topologías $T_0$ de 3 puntos, etc.). |
| `Video/CapNN_*.mp4` | Un video narrado por capítulo (1920×1080, H.264 + AAC, subtítulos incrustados desactivables y marcas de capítulo por diapositiva). |
| `Video/subtitulos/*.srt`, `Video/guiones/*.md` | Subtítulos y guion completo de cada video. |
| `Video/fuente/capNN.tex`, `repaso1.tex`, `solucionario1.tex`, `estilo-videos.sty` | Diapositivas beamer con la narración escrita en comentarios `%@`. |
| `Video/generar_videos.py` | Compila las diapositivas, sintetiza la voz y monta los videos. |

### Capítulos

| Cap. | Tema | Video | Duración |
|---|---|---|---|
| 0 | Introducción: de Königsberg a Hausdorff y el arte de demostrar | `Cap00_Introduccion_Konigsberg_y_demostraciones.mp4` | 23:54 |
| 1 | Conjuntos, funciones y cardinalidad | `Cap01_Conjuntos_y_cardinalidad.mp4` | 18:27 |
| 2 | Espacios métricos | `Cap02_Espacios_metricos.mp4` | 19:44 |
| 3 | Espacios topológicos, bases y entornos | `Cap03_Espacios_topologicos_bases_y_entornos.mp4` | 22:41 |
| 4 | Clausura, interior, frontera y conjunto derivado | `Cap04_Clausura_interior_y_conjunto_derivado.mp4` | 18:55 |
| 5 | El conjunto de Cantor y el teorema de Cantor–Bendixson | `Cap05_Conjunto_de_Cantor_y_Cantor-Bendixson.mp4` | 16:24 |
| 6 | Continuidad y homeomorfismos | `Cap06_Continuidad_y_homeomorfismos.mp4` | 17:58 |
| 7 | Subespacios, productos y cocientes | `Cap07_Subespacios_productos_y_cocientes.mp4` | 21:47 |
| 8 | Conexión | `Cap08_Conexion.mp4` | 19:16 |
| 9 | Compacidad | `Cap09_Compacidad.mp4` | 19:36 |
| 10 | Axiomas de numerabilidad | `Cap10_Axiomas_de_numerabilidad.mp4` | 13:05 |
| 11 | Axiomas de separación | `Cap11_Axiomas_de_separacion.mp4` | 32:13 |
| 12 | Taller 2, partes I y II: topologías en conjuntos finitos | `Cap12_Taller2_Partes_I_y_II.mp4` | 25:43 |
| 13 | Taller 2, parte III: construir, contar y comparar topologías | `Cap13_Taller2_Parte_III.mp4` | 21:34 |
| 14 | Taller 2, parte IV: continuidad y homeomorfismos | `Cap14_Taller2_Parte_IV.mp4` | 21:35 |
| 15 | Taller de axiomas de separación: demostrar o refutar | `Cap15_Taller_Axiomas_de_separacion.mp4` | 18:34 |
| Solucionario | Taller de axiomas de separación resuelto y recíprocos de la escala $T_0$–$T_5$ (cofinita, $\mathbb R_K$, plano de Sorgenfrey, plancha de Tychonoff) | `Solucionario_Taller_Axiomas_de_separacion_y_reciprocos.mp4` | 28:45 |
| Repaso | Cómo verificar: topología, continuidad, homeomorfismos y axiomas de separación (listas de comprobación con ejemplos) | `Repaso_Como_verificar_topologia_continuidad_homeomorfismos_separacion.mp4` | 23:10 |

La voz es sintética (Pico TTS, español de España): es inteligible pero plana; el guion `.md`
de cada video permite leer o regrabar la narración.

### Lecturas e interpretaciones de los enunciados

Algunos enunciados de los talleres son ambiguos o tienen erratas; la guía y los videos lo
señalan en cada caso y resuelven con la lectura indicada:

- «Regular» y «normal» **no** incluyen $T_1$; $T_3$ = regular + $T_1$, $T_4$ = normal + $T_1$
  (con el convenio de Munkres cambian las respuestas de los ejercicios 3 y 7 del taller de separación).
- $c_0\tau$ = familia de cerrados; $\sigma$ = frontera (se dan también exterior y clausura);
  $N_p$ = sistema de entornos; $\tau_X$ = topología discreta (se analizan también la indiscreta y la del punto particular).
- Taller 2: III.7 ($\tau^0$ no contiene $\varnothing$; se usa $\tau^0\cup\{\varnothing\}$), III.12 (la conclusión es que $\mathcal B_1$ es base),
  IV.3 ($\tau_1$ no es topología: falta $\{1,2\}$; y $X\not\cong Y$, contra lo que pide el enunciado).

### Regenerar la guía y los videos

```bash
sudo apt-get install texlive-latex-extra texlive-fonts-extra texlive-lang-spanish \
  texlive-pictures texlive-science texlive-plain-generic latexmk poppler-utils \
  libttspico-utils sox ffmpeg
pip install pypdf
python3 guia/compilar_guia.py                     # guía, hoja de fórmulas y solucionario -> guia/*.pdf
python3 guia/verificar_talleres.py                # comprobaciones de los talleres
python3 Video/generar_videos.py --solo-pdf        # compila y verifica la narración
python3 Video/generar_videos.py cap03 cap11       # renderiza solo esos capítulos
python3 Video/generar_videos.py                   # renderiza todos (varios minutos de cómputo por video)
```

## Regenerar los archivos

```bash
pip install -r requirements.txt
bash documento/preparar_fuentes.sh
python3 documento/generar_pdf.py
python3 documento/generar_pdf_temas_2_3.py
python3 presentacion/generar_toro.py
(cd presentacion && npm install && node generar_pptx.js)
```
