# Videos: Saveliev, *Curso de Física General*, tomo 1 (Mecánica)

Nueve videos narrados en español, uno por capítulo (I–IX), basados en el índice de
I. V. Saveliev, *Curso de Física General*, t. 1 (Editorial Mir, 1984) y en los guiones
de exposición de los capítulos I, II y III. Cada video tiene subtítulos (`.srt` con el
mismo nombre, para cargarlos en el reproductor).

| Video | Capítulo | Parágrafos | Duración |
|---|---|---|---|
| [`Cap01Cinematica.mp4`](Cap01Cinematica.mp4) | I. Cinemática | § 1 – § 5 | 15:33 |
| [`Cap02Dinamica.mp4`](Cap02Dinamica.mp4) | II. Dinámica de un punto material | § 6 – § 17 | 18:11 |
| [`Cap03Conservacion.mp4`](Cap03Conservacion.mp4) | III. Principios de conservación | § 18 – § 31 | 17:50 |
| [`Cap04NoInerciales.mp4`](Cap04NoInerciales.mp4) | IV. Sistemas no inerciales de referencia | § 32 – § 35 | 8:14 |
| [`Cap05Solido.mp4`](Cap05Solido.mp4) | V. Mecánica del sólido | § 36 – § 44 | 11:22 |
| [`Cap06Gravitacion.mp4`](Cap06Gravitacion.mp4) | VI. Gravitación universal | § 45 – § 48 | 8:20 |
| [`Cap07Vibraciones.mp4`](Cap07Vibraciones.mp4) | VII. Movimiento vibratorio | § 49 – § 61 | 13:42 |
| [`Cap08Relatividad.mp4`](Cap08Relatividad.mp4) | VIII. Mecánica relativista | § 62 – § 71 | 13:04 |
| [`Cap09Hidrodinamica.mp4`](Cap09Hidrodinamica.mp4) | IX. Hidrodinámica | § 72 – § 77 (+ complemento) | 10:40 |

Formato: MP4 (H.264 + AAC), 1920×1080, 30 fps.

## Qué contiene cada video

- Portada con la lista de parágrafos, desarrollo parágrafo por parágrafo (el número y
  título de cada § aparecen arriba a la izquierda), resumen de fórmulas y cierre.
- Animaciones de los conceptos: derivada de un versor, giros finitos que no conmutan,
  circunferencia osculatriz, choques, péndulo con barras de energía, ley de las áreas,
  disco que gira y fuerza de Coriolis, péndulo de Foucault, rueda que rueda, carrera
  esfera–disco–aro, precesión del giroscopio, cañón de Newton, figuras de Lissajous,
  resonancia, reloj de luz, cono de luz, tubo de Venturi, perfil de Poiseuille, etc.
- **Etiqueta «Complemento»** (esquina superior derecha): material añadido que no está
  (o no se pudo verificar que esté) en el libro, pero ayuda a entenderlo.

## Notas y limitaciones (léase)

- La narración usa una **voz sintética** (Piper `es_MX-claude-high`, licencia Apache-2.0),
  generada sin conexión. Algunas palabras pueden sonar poco naturales; los subtítulos
  muestran el texto exacto.
- El contenido se redactó a partir del índice y de los guiones, no de una lectura
  página por página del libro. La física es estándar, pero la **notación o el orden
  exacto de algunos temas pueden diferir** de la edición de Mir. Puntos concretos a
  verificar con el libro:
  - Cap. VIII: si la edición usa «masa relativista» o sólo la masa en reposo (el video
    usa la masa en reposo invariante y lo advierte).
  - Cap. IX: la captura del índice termina en § 77; el tema «cuerpos que se mueven en un
    fluido» se incluye como complemento, sin número de parágrafo.
  - Cap. IX, número de Reynolds crítico: depende de si se usa el radio o el diámetro.
- Se añadieron actualizaciones posteriores a 1984 marcadas como tales (p. ej., masa no
  nula de los neutrinos; satélite MICROSCOPE para el principio de equivalencia).

## Regenerar los videos

Requisitos: Python 3.10+, LaTeX (`texlive-latex-extra`, `texlive-science`,
`texlive-lang-spanish`, `dvisvgm`), Pango/Cairo con cabeceras (`libpango1.0-dev`),
fuente Lato y FFmpeg.

```bash
python3 -m venv venv && ./venv/bin/pip install manim "sherpa-onnx<2" soundfile
# voz Piper en español (formato sherpa-onnx)
curl -LO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_MX-claude-high.tar.bz2
tar xjf vits-piper-es_MX-claude-high.tar.bz2
VOZ_DIR=$PWD/vits-piper-es_MX-claude-high MANIM=./venv/bin/manim \
  bash Video/generar.sh cap01_cinematica Cap01Cinematica cap02_dinamica Cap02Dinamica
```

| Archivo | Escena |
|---|---|
| `fuentes/comun.py` | Marco común: estilo, voz (sherpa-onnx), subtítulos, ayudantes de maquetación |
| `fuentes/cap01_cinematica.py` | `Cap01Cinematica` |
| `fuentes/cap02_dinamica.py` | `Cap02Dinamica` |
| `fuentes/cap03_conservacion.py` | `Cap03Conservacion` |
| `fuentes/cap04_no_inerciales.py` | `Cap04NoInerciales` |
| `fuentes/cap05_solido.py` | `Cap05Solido` |
| `fuentes/cap06_gravitacion.py` | `Cap06Gravitacion` |
| `fuentes/cap07_vibraciones.py` | `Cap07Vibraciones` |
| `fuentes/cap08_relatividad.py` | `Cap08Relatividad` |
| `fuentes/cap09_hidrodinamica.py` | `Cap09Hidrodinamica` |

Las sustituciones de pronunciación (p. ej. «Hooke» → «Juk») están en
`PRONUNCIACION` dentro de `fuentes/comun.py`; sólo afectan al audio.
