# Contexto del proyecto CANTOR-RIEMAN

Repositorio de trabajos de Topología General (Universidad de Panamá). Idioma de trabajo: **español**.
Tono profesional, directo y claro; matizar toda afirmación no verificada y contrastar en fuentes
académicas confiables cuando haya dudas.

## Contenido del repositorio

| Carpeta | Contenido |
|---|---|
| `documento/`, `presentacion/`, `transicion/` | Trabajo anterior: Cantor y Riemann en la topología del siglo XIX (PDF con ReportLab, PPTX con pptxgenjs). |
| `equipo2_separables_lindelof/` | Material del **Equipo 2** para la revista digital «Explorando la Topología»: espacios separables y de Lindelöf. Ver su `README.md`. |

Rama de trabajo: `claude/topology-digital-magazine-ul0mb8` (la rama por defecto no tiene este material).

## La consigna (resumen)

Revista digital colectiva «Explorando la Topología», 5 equipos de 2 estudiantes. Equipo 2:
*definición de espacio separable, definición de espacio de Lindelöf, propiedades y relación entre
ambos*. Cada artículo debe tener: título, introducción, desarrollo teórico, al menos 2 ejemplos paso
a paso, al menos 2 propiedades o teoremas, un desafío con solución aparte, cierre y referencias.
Entrega en PDF más archivo editable; exposición de 10–12 min con participación de ambos integrantes.
Fecha fijada en la consigna: jueves 26 de noviembre de 2026. Se permite usar IA como apoyo, pero
hay que verificar la exactitud matemática y redactar con palabras propias.

Rúbrica: comprensión 25, precisión matemática 20, ejemplos y desafío 20, redacción 15,
exposición 10, diseño 10.

## Qué está hecho (en `equipo2_separables_lindelof/`)

- `investigacion/Guia_Investigacion_Separables_Lindelof.{tex,pdf}`: 41 págs. Fuente dividida en
  `investigacion/partes/parte1..6_*.tex`. Va de los axiomas de espacio topológico a los espacios S y
  L, el problema de Michael y las variedades; termina con el plan del artículo, desafíos con
  solución, preguntas para la exposición y una lista de verificación.
- `bibliografia/Bibliografia_Separables_Lindelof.{tex,pdf}`: 10 págs. Cada fuente lleva una marca
  de verificación: verificada en línea, parcialmente verificada o «de memoria».
- `ilustraciones/`: 23 figuras (`png/` a 200 ppp y `pdf/` vectoriales) generadas por
  `generar_ilustraciones.py`; atlas `Atlas_Ilustraciones_Lindelof.{tex,pdf}` generado por
  `generar_atlas.py`.
- `video/Video_Separables_y_Lindelof.mp4` (7 min 20 s, 1920x1080, 24 fps, 14 escenas) con su `.srt`.
  Generado por `video/generar_video.py`; el texto de la narración está en
  `video/guion_narracion.py` (subtítulo, texto para la voz, pausa).
- `video/Guion_Video_Presentador.{tex,pdf}`: guion de unos 11 min para grabar con una persona
  (12 escenas, reparto para dos integrantes).
- `latex/estilo_equipo2.sty`: estilo común (paleta navy `#1D3557`, teal `#2A9D8F`, naranja
  `#E76F51`, oro `#E9C46A`, morado `#6A4C93`; cajas `idea`, `matiz`, `cuidado`, `revista`,
  `historia`; teoremas con tcolorbox).

## Cómo compilar y regenerar

```bash
cd equipo2_separables_lindelof
export TEXINPUTS=.:$PWD/latex//:
(cd investigacion && latexmk -pdf Guia_Investigacion_Separables_Lindelof.tex)
(cd bibliografia  && latexmk -pdf Bibliografia_Separables_Lindelof.tex)
(cd ilustraciones && python3 generar_ilustraciones.py && python3 generar_atlas.py && latexmk -pdf Atlas_Ilustraciones_Lindelof.tex)
(cd video && latexmk -pdf Guion_Video_Presentador.tex)
python3 video/generar_video.py --muestras   # sólo fotogramas de prueba en video/build/muestras
python3 video/generar_video.py              # video completo (varios minutos, 4 procesos)
```

Dependencias en macOS: `brew install ffmpeg`; TeX con MacTeX (o BasicTeX más `tlmgr install`
de los paquetes que falten: tcolorbox, titlesec, enumitem, mathpazo, pifont, needspace, etc.);
`pip3 install matplotlib numpy pillow`.

### Sobre la voz del video
- El generador usa espeak-ng + MBROLA (voz `mb-mx2`). Con espeak-ng 1.51 las voces MBROLA en
  español recibían vocales con barra (`e/`, `o/`) y el fonema `l^`, que la base mx2 no conoce y
  sustituía por silencio. `hablar()` exporta los fonemas con `--pho`, quita las barras, cambia
  `l^` por `j` y llama a `mbrola` directamente.
- **En macOS conviene cambiar `hablar()` por el comando `say`** con una voz en español (por
  ejemplo, `say -v Paulina -o salida.aiff "texto"`) y convertir con ffmpeg a WAV mono de 16 kHz.
  Suena mucho mejor que MBROLA. Hay que mantener `SR = 16000` o ajustar `leer_wav`/`escribir_wav`.
  No está probado todavía.

## Decisiones y verificaciones importantes (no deshacer sin revisar)

- **Verificado en línea:** Lindelöf 1903 (*C. R. Acad. Sci.* 137, 697–700); Moore 2006 (*JAMS* 19,
  717–736, DOI 10.1090/S0894-0347-05-00517-5); Sorgenfrey 1947; Jones 1937; Michael 1963; Hewitt
  1946; Pondiczery 1944; Arhangel'skii 1969 (*Soviet Math. Dokl.* 10, 951–955); Todorčević 1983
  (*Trans. AMS* 280, 703–720); Moore 1999 (*Proc. AMS* 127, 2459–2467); fechas de Ernst Lindelöf
  (1870–1946, MacTutor).
- **Matizado en los documentos:** quién acuñó «espacio de Lindelöf» y quién usó primero «separable»
  (atribuciones no verificadas); el problema de Michael figura como abierto según el panorama de
  Tall (2011), sin garantía de que no se haya resuelto después.
- **Definición precisa:** un *espacio de Michael* es un espacio de Lindelöf regular X tal que
  X × irracionales **no es Lindelöf**. La recta de Michael M cumple que M × ℙ no es normal.
- **Convenciones:** «numerable» incluye los finitos; los axiomas de separación siguen la
  convención de Munkres (regular y normal incluyen T1), y se advierte que cambia entre libros.
- En las figuras de matplotlib, los subíndices Unicode (₁, ₙ) y ✗ no existen en STIX: hay que
  usar mathtext o la fuente DejaVu Sans (`SIMB` en el script).
- En LaTeX, los títulos opcionales de teoremas que contienen `[` o `]` van entre llaves:
  `\begin{ejemplo}[{$[0,\omega_1)$ ...}]`.

## Próximo paso previsto

Editar en local los videos grabados por el equipo (los archivos superan el límite de subida al
chat): recortes, unión de tomas, inserción de las ilustraciones de `ilustraciones/png/`,
subtítulos y normalización del audio con ffmpeg, o reemplazo de la voz sintética del video
generado. Los originales van en `videos_originales/`, que está en `.gitignore`; no subirlos al
repositorio (GitHub rechaza archivos de más de 100 MB).
