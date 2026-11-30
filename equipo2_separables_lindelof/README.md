# Equipo 2 · Espacios separables y de Lindelöf

Material de apoyo para el artículo del Equipo 2 en la revista **«Explorando la Topología»**
(Topología General, Universidad de Panamá).

| Archivo | Contenido |
|---|---|
| [`investigacion/Guia_Investigacion_Separables_Lindelof.pdf`](investigacion/Guia_Investigacion_Separables_Lindelof.pdf) | Guía de investigación (41 págs.): de los axiomas de espacio topológico a los espacios S y L. Incluye definiciones, ejemplos paso a paso, teoremas con demostración, la relación entre ambos conceptos, el nivel avanzado, el plan del artículo, desafíos con solución, preguntas probables en la exposición y una lista de verificación. |
| [`bibliografia/Bibliografia_Separables_Lindelof.pdf`](bibliografia/Bibliografia_Separables_Lindelof.pdf) | Bibliografía comentada (10 págs.): ruta de lectura, qué fuente usar en cada sección del artículo, libros, artículos originales, recursos en línea y ejemplos de cita en APA 7. Cada fuente indica si sus datos se verificaron en línea o vienen de memoria. |
| [`ilustraciones/Atlas_Ilustraciones_Lindelof.pdf`](ilustraciones/Atlas_Ilustraciones_Lindelof.pdf) | Atlas de 23 ilustraciones con explicación y leyenda sugerida. Las figuras sueltas están en `ilustraciones/png/` (200 ppp, para Canva o PowerPoint) y `ilustraciones/pdf/` (vectoriales). |
| [`video/Video_Separables_y_Lindelof.mp4`](video/Video_Separables_y_Lindelof.mp4) | Video explicativo (7 min 20 s, 1080p, 19 MB) con animaciones, narración por voz sintética y subtítulos incrustados. Subtítulos aparte: `video/Video_Separables_y_Lindelof.srt`. |
| [`aporte_separables/Espacios_Separables_y_Lindelof.pdf`](aporte_separables/Espacios_Separables_y_Lindelof.pdf) | **Artículo del equipo** (14 págs.; también en `.docx` editable): integra el aporte sobre espacios separables con la propiedad de Lindelöf, siguiendo el plan de artículo de la guía. `Revision_del_aporte.md` detalla las correcciones al aporte original. |
| [`video/Guion_Video_Presentador.pdf`](video/Guion_Video_Presentador.pdf) | Guion para grabar un video protagonizado por una persona (≈ 11 min): ficha técnica, escaleta, 12 escenas con plano, acción, gráficos y diálogo; reparto para dos integrantes y consejos de grabación. |

## Advertencias

- **Honestidad académica.** La consigna pide redactar con palabras propias y verificar la exactitud
  matemática. Estos documentos son material de estudio: comprueben cada resultado en los libros
  de la bibliografía y citen los libros, no este material.
- **Verificación de datos.** Las afirmaciones históricas y bibliográficas que no pudieron
  contrastarse con una fuente primaria están marcadas en los documentos («Matiz», «datos de memoria»).
- **Voz del video.** La narración es sintética (espeak-ng + MBROLA, voz mexicana `mx2`); suena
  robótica. Para la entrega conviene grabar una voz humana siguiendo el guion o reemplazar la pista de audio.

## Regenerar los archivos

Requisitos: TeX Live (con `latexmk`), Python 3 con `matplotlib`, `numpy` y `pillow`,
`ffmpeg`, `espeak-ng` y `mbrola-mx2`.

```bash
cd equipo2_separables_lindelof
python3 ilustraciones/generar_ilustraciones.py      # figuras PNG y PDF
python3 ilustraciones/generar_atlas.py               # fuente LaTeX del atlas
export TEXINPUTS=.:$PWD/latex//:
(cd ilustraciones && latexmk -pdf Atlas_Ilustraciones_Lindelof.tex)
(cd investigacion && latexmk -pdf Guia_Investigacion_Separables_Lindelof.tex)
(cd bibliografia && latexmk -pdf Bibliografia_Separables_Lindelof.tex)
(cd video && latexmk -pdf Guion_Video_Presentador.tex)
python3 video/generar_video.py                       # video MP4 y subtítulos (unos minutos)
```

El estilo común (colores, cajas, teoremas) está en `latex/estilo_equipo2.sty`. Los archivos `.tex`
son la versión editable de cada documento. El texto de la narración del video está en
`video/guion_narracion.py`.
