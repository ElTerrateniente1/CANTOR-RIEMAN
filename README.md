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

## Regenerar los archivos

```bash
pip install -r requirements.txt
bash documento/preparar_fuentes.sh
python3 documento/generar_pdf.py
python3 documento/generar_pdf_temas_2_3.py
python3 presentacion/generar_toro.py
(cd presentacion && npm install && node generar_pptx.js)
```

## Análisis II: integral de Riemann → análisis funcional (`analisis2/`, `Video/`)

Desarrollo de los dos documentos del curso (lista de 20 problemas propuestos de
*La integral de Riemann* en $\mathbb{R}^n$ y los apuntes manuscritos escaneados), más una
guía y un video que hacen el puente hacia el análisis funcional.

| Archivo | Contenido |
|---|---|
| [`analisis2/Solucion_problemas_propuestos_Analisis_2.pdf`](analisis2/Solucion_problemas_propuestos_Analisis_2.pdf) | **Documento único en letra manuscrita** (30 págs., blanco y negro, sin recuadros, renglones levemente curvos, todo —texto, títulos, fórmulas, rayas y figuras— con una sola pluma de 0,72 pt, sin negritas): primero los teoremas de los apuntes (problemas 1–15: Lema 1, Teoremas 1–8, Ejemplos 1–3 y tres lemas en $\mathbb{R}^n$), luego los 20 problemas propuestos (problemas 16–35), cada uno como *Planteamiento del problema k* / *Desarrollo del problema k*. |
| [`analisis2/Solucionario_Problemas_Analisis_2.pdf`](analisis2/Solucionario_Problemas_Analisis_2.pdf) | Los 20 problemas resueltos (25 págs.): enunciado, desarrollo, demostración, figura y respuesta; tabla resumen al final. |
| [`analisis2/Apuntes_Integral_Riemann_desarrollados.pdf`](analisis2/Apuntes_Integral_Riemann_desarrollados.pdf) | Los apuntes escaneados transcritos y completados (Lema 1, Teoremas 1–8, ejemplos $x^2$ con $n=8$, $\lim s_n=1/3$, $e^{-x}$ con $n=4$) y mapa de dependencias. |
| [`analisis2/Guia_Riemann_a_Analisis_Funcional.pdf`](analisis2/Guia_Riemann_a_Analisis_Funcional.pdf) | Guía (17 págs.): repaso de Riemann, la integral como funcional, Banach, Hilbert, operadores, dual y Hahn–Banach, Baire, compactos y espectro; diccionario, 10 ejercicios con respuesta y capítulos del video. |
| `Video/Riemann_a_Analisis_Funcional.mp4` | Video narrado (≈ 12:45, 1920×1080) con subtítulos incrustados (pista `mov_text`) y capítulos. |
| [`Video/Riemann_a_Analisis_Funcional.srt`](Video/Riemann_a_Analisis_Funcional.srt), [`Video/guion.md`](Video/guion.md) | Subtítulos y guion con tiempos. |
| `analisis2/*.tex`, `analisis2/apuntes.sty` | Fuentes LaTeX y estilo común. |
| [`analisis2/Elementos_tipograficos_externos.pdf`](analisis2/Elementos_tipograficos_externos.pdf) | Inventario (4 págs.) de lo que en el documento manuscrito **no** sale de la mano de Kevin: comprueba que no queda ningún glifo de tipografías externas, lista los signos trazados sintéticamente con la pluma (con usos y páginas), explica la pluma única y los signos estirados, las rayas que traza LaTeX y el origen de cada figura. Lo genera `analisis2/elementos_externos.py` leyendo el PDF compilado. |
| `analisis2/apuntes_mano.sty`, `analisis2/mano.lua`, `analisis2/unir_solucion.py` | Estilo LuaLaTeX con la letra manuscrita (también los símbolos matemáticos), `mano.lua` (al compilar: variante al azar de cada letra, renglón que sube levemente letra a letra, pequeños desalineos; `mano.pluma` fija el grosor total del trazo en 0,72 pt para cualquier tamaño de letra) y el script que arma el documento único a partir de los apuntes y el solucionario. |
| `analisis2/figuras/dibujos/`, `analisis2/figuras/dibujos_kevin.py`, `analisis2/figuras/figuras_kevin.py`, `analisis2/figuras_kevin/` | Fotos de los dibujos de Kevin (lemas y teoremas), el script que las limpia, recorta y adelgaza hasta la pluma del documento, las gráficas de los problemas rehechas en su estilo (matplotlib) y el resultado que usa el documento. |
| `fuente/` | La tipografía *Letra Kevin* (Regular e Italic, TTF) y *Letra Kevin Trazo* (Regular e Italic: el mismo dibujo con trazo base fino, la que usa el documento manuscrito, con paréntesis, barras, llaves y raíces estirados en 10 alturas), construida a partir de las muestras manuscritas `muestra_letra.jpg` (alfabeto) y `muestra_simbolos.jpg` (símbolos matemáticos y segundo alfabeto): `construir_fuente.py` (vectorización), `cajas.py` (recorte de cada letra), `segmentar_simbolos.py` → `mascaras2/` (recorte de los símbolos) y `muestra2.py` (símbolos, puntuación y variantes). `variantes_kevin.lua` lista las variantes de cada carácter. `prueba.png` es la hoja de muestra. |
| `analisis2/figuras/*.py` | Figuras (matplotlib): `figuras_problemas.py`, `figuras_apuntes.py`, `figuras_guia.py`; estilo en `estilo.py`. |
| `Video/guion_video.py`, `Video/escenas.py`, `Video/generar_video.py` | Guion por escenas, dibujo de cada cuadro y montaje (TTS + ffmpeg). |

La voz del video es sintética (Kokoro, voz `em_alex`, español); algunos apellidos se
escriben "a la española" en el guion para que la pronunciación se acerque a la correcta.

### Regenerar

```bash
pip install -r requirements.txt          # + LaTeX (latexmk, pdflatex), poppler-utils y ffmpeg
cd analisis2/figuras
python3 figuras_problemas.py && python3 figuras_apuntes.py && python3 figuras_guia.py
cd ..
latexmk -pdf Solucionario_Problemas_Analisis_2.tex
latexmk -pdf Apuntes_Integral_Riemann_desarrollados.tex

# Video: modelo de voz (≈ 120 MB) en Video/build/tts_modelo o en $KOKORO_DIR
mkdir -p ../Video/build/tts_modelo && cd ../Video/build/tts_modelo
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd ../.. && python3 generar_video.py     # escribe también analisis2/capitulos_video.tex

cd ../analisis2 && latexmk -g -pdf Guia_Riemann_a_Analisis_Funcional.tex   # incluye los capítulos
```

Documento único en letra manuscrita (necesita LuaLaTeX: `texlive-luatex`):

```bash
cd fuente && python3 segmentar_simbolos.py && python3 construir_fuente.py muestra_letra.jpg . && cd ..
cd analisis2/figuras
python3 dibujos_kevin.py && python3 figuras_kevin.py      # -> ../figuras_kevin/
cd .. && python3 unir_solucion.py
lualatex Solucion_problemas_propuestos_Analisis_2.tex && lualatex Solucion_problemas_propuestos_Analisis_2.tex
python3 elementos_externos.py             # inventario de glifos externos (necesita pdfminer.six)
lualatex Elementos_tipograficos_externos.tex && lualatex Elementos_tipograficos_externos.tex
```

Sobre la letra: los trazos se re-dibujan con una pluma de grosor constante, así que la letra
se parece a la muestra pero no es una copia píxel a píxel. En el documento manuscrito el grosor
total es el mismo (0,72 pt) en texto, títulos, subíndices, signos estirados, rayas de fracción y
figuras; las figuras de matplotlib se dibujan al tamaño exacto con que entran en la página. Los símbolos matemáticos (∫, Σ, ≤,
letras griegas, ℝ, flechas…) salen de la segunda hoja; la puntuación, del «;» manuscrito. Lo que
no está en ninguna de las dos hojas (`< > | ? ‖ ′ ✓ ⌈ ⌉`, comillas, tildes…) se dibujó
sintéticamente con la misma pluma; el inventario dice cuáles y dónde se usan.
