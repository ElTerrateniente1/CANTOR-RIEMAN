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
| [`analisis2/Solucionario_Problemas_Analisis_2.pdf`](analisis2/Solucionario_Problemas_Analisis_2.pdf) | Los 20 problemas resueltos (25 págs.): enunciado, desarrollo, demostración, figura y respuesta; tabla resumen al final. |
| [`analisis2/Apuntes_Integral_Riemann_desarrollados.pdf`](analisis2/Apuntes_Integral_Riemann_desarrollados.pdf) | Los apuntes escaneados transcritos y completados (Lema 1, Teoremas 1–8, ejemplos $x^2$ con $n=8$, $\lim s_n=1/3$, $e^{-x}$ con $n=4$) y mapa de dependencias. |
| [`analisis2/Guia_Riemann_a_Analisis_Funcional.pdf`](analisis2/Guia_Riemann_a_Analisis_Funcional.pdf) | Guía (17 págs.): repaso de Riemann, la integral como funcional, Banach, Hilbert, operadores, dual y Hahn–Banach, Baire, compactos y espectro; diccionario, 10 ejercicios con respuesta y capítulos del video. |
| `Video/Riemann_a_Analisis_Funcional.mp4` | Video narrado (≈ 12:45, 1920×1080) con subtítulos incrustados (pista `mov_text`) y capítulos. |
| [`Video/Riemann_a_Analisis_Funcional.srt`](Video/Riemann_a_Analisis_Funcional.srt), [`Video/guion.md`](Video/guion.md) | Subtítulos y guion con tiempos. |
| `analisis2/*.tex`, `analisis2/apuntes.sty` | Fuentes LaTeX y estilo común. |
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
