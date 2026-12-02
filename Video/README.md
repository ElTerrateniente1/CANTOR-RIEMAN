# Videos: Saveliev, *Curso de Física General*, tomo 1 (Mecánica)

Nueve videos narrados en español, uno por capítulo (I–IX), sobre el contenido de
I. V. Saveliev, *Curso de Física General*, t. 1 (Editorial Mir, 1984).
Cada video tiene subtítulos en un `.srt` con el mismo nombre.

| Video | Capítulo | Parágrafos | Duración |
|---|---|---|---|
| [`Cap01Cinematica.mp4`](Cap01Cinematica.mp4) | I. Cinemática | § 1 – § 5 | 22:35 |
| [`Cap02Dinamica.mp4`](Cap02Dinamica.mp4) | II. Dinámica de un punto material | § 6 – § 17 | 27:03 |
| [`Cap03Conservacion.mp4`](Cap03Conservacion.mp4) | III. Principios de conservación | § 18 – § 31 | DUR03 |
| [`Cap04NoInerciales.mp4`](Cap04NoInerciales.mp4) | IV. Sistemas no inerciales | § 32 – § 35 | DUR04 |
| [`Cap05Solido.mp4`](Cap05Solido.mp4) | V. Mecánica del sólido | § 36 – § 44 | DUR05 |
| [`Cap06Gravitacion.mp4`](Cap06Gravitacion.mp4) | VI. Gravitación universal | § 45 – § 48 | DUR06 |
| [`Cap07Vibraciones.mp4`](Cap07Vibraciones.mp4) | VII. Movimiento vibratorio | § 49 – § 61 | DUR07 |
| [`Cap08Relatividad.mp4`](Cap08Relatividad.mp4) | VIII. Mecánica relativista | § 62 – § 71 | DUR08 |
| [`Cap09Hidrodinamica.mp4`](Cap09Hidrodinamica.mp4) | IX. Hidrodinámica | § 72 – § 77 (+ complemento) | DUR09 |

Formato: MP4 (H.264 + AAC), 1920×1080, 30 fps, audio normalizado a −16 LUFS.

## Cómo está construido cada video

1. **Portada** y **mapa del capítulo**: el recorrido completo antes de empezar.
2. **Parágrafo por parágrafo**: motivación → deducción encadenada (todos los pasos
   quedan a la vista) → animación del fenómeno → dominio de validez.
3. **Cajas de rigor**, con código de color:
   - verde «Hipótesis»: bajo qué supuestos vale un resultado;
   - azul «Punto sutil»: lo que suele pasarse por alto;
   - rojo «Error frecuente»: el malentendido típico, enunciado y corregido;
   - celeste «Complemento»: material que no está en el libro (o que no he podido
     contrastar con él) y que añado porque hace falta para entenderlo a fondo.
4. **Problemas resueltos** con el enunciado, todos los pasos y la discusión del
   resultado (límites, comprobación dimensional, significado físico).
5. **Formulario final** del capítulo.

Algunas animaciones: giros finitos que no conmutan, derivada de un versor, triedro
de Frenet sobre una hélice, paridad de vectores polares y axiales, circunferencia
osculatriz, proyectil que explota y su centro de masas, péndulo con barras de
energía, potencial efectivo junto a la órbita real, disco giratorio y fuerza de
Coriolis, péndulo de Foucault, elipsoide de inercia, **efecto Dzhanibékov integrando
las ecuaciones de Euler**, carrera esfera–disco–aro, precesión del giroscopio, cañón
de Newton, fuerzas de marea, reloj de luz, **diagramas de Minkowski con los ejes del
observador móvil y la paradoja de los gemelos**, resonancia creciendo en el tiempo,
figuras de Lissajous, resonancia paramétrica, perfil de Poiseuille y **flujo con
circulación alrededor de un cilindro**.

## Notas y limitaciones (léase)

- La narración usa una **voz sintética** (Piper `es_MX-claude-high`, Apache-2.0),
  generada sin conexión. Los subtítulos llevan el texto exacto.
- **El contenido no se extrajo del libro**: se redactó a partir del índice (capturas
  aportadas), de los guiones de los capítulos I–III y de física estándar. La física
  es la habitual, pero **la notación o el orden exacto de algunos temas pueden diferir**
  de la edición de Mir. Se mantiene la notación que aparece en los guiones: `w` para la
  aceleración, `M` para el momento angular, `N` para el momento de una fuerza, `γ` para
  la constante de gravitación y `[ab]` para el producto vectorial.
- Puntos concretos que conviene contrastar con el libro:
  - **Cap. VIII**: si esa edición usa «masa relativista» o sólo la masa en reposo. El
    video usa la masa en reposo invariante y lo advierte en voz alta.
  - **Cap. IX**: la captura del índice termina en § 77; «cuerpos que se mueven en un
    fluido» se incluye como complemento, sin número de parágrafo.
  - **Cap. IX**: el número de Reynolds crítico (≈ 2300) depende de si se usa el radio o
    el diámetro; en el video se dice explícitamente.
- Se incluyen actualizaciones posteriores a 1984, marcadas como tales: masa no nula de
  los neutrinos (1998, Nobel 2015), MICROSCOPE (2022) para el principio de equivalencia,
  y la interpretación actual del colapso del puente de Tacoma (flameo, no resonancia).

## Regenerar los videos

Requisitos: Python 3.10+, LaTeX (`texlive-latex-extra`, `texlive-science`,
`texlive-lang-spanish`, `dvisvgm`), Pango/Cairo con cabeceras (`libpango1.0-dev`),
la fuente Lato y FFmpeg.

```bash
python3 -m venv venv && ./venv/bin/pip install manim "sherpa-onnx<2" soundfile
# voz Piper en español (formato sherpa-onnx)
curl -LO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_MX-claude-high.tar.bz2
tar xjf vits-piper-es_MX-claude-high.tar.bz2
VOZ_DIR=$PWD/vits-piper-es_MX-claude-high MANIM=./venv/bin/manim \
  bash Video/generar.sh cap01_cinematica Cap01Cinematica cap02_dinamica Cap02Dinamica
```

`generar.sh` renderiza a 1080p30, normaliza el audio a −16 LUFS y copia el `.mp4` y el
`.srt` a `Video/`.

| Archivo | Escena |
|---|---|
| `fuentes/comun.py` | Estilo, voz (sherpa-onnx), subtítulos, ayudantes básicos |
| `fuentes/pro.py` | Marco ampliado: maquetación previa, derivaciones, cajas, problemas, Minkowski, 3D |
| `fuentes/cap01_cinematica.py` … `cap09_hidrodinamica.py` | Un capítulo por archivo |
| `fuentes/v1_breve/` | Versiones breves anteriores (8–18 min), por si sirven de resumen |

Las sustituciones de pronunciación (p. ej. «Hooke» → «Juk») están en `PRONUNCIACION`,
dentro de `fuentes/comun.py`; sólo afectan al audio, no a los subtítulos.
