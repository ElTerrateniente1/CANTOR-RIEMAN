# Física II (UTP): tercer parcial, corriente eléctrica continua

Material de tutoría para el tercer parcial (tema VII: conductividad y resistividad, fem,
caída de tensión, ley de Ohm, resistencias, reglas de Kirchhoff, ley de Joule-Lenz, potencia).

| Archivo | Contenido |
|---|---|
| `01_Guia_Fundamentos_y_Ruta.pdf` | Análisis del estilo del profesor (parciales 1 y 2), predicción del examen, ruta de aprendizaje en 3 etapas, técnicas de estudio, plan de sesión y teoría completa con deducciones (16 págs.). |
| `02_Simulacros_Enunciados.pdf` | 3 simulacros en el formato del profesor (20 preguntas, 4 grupos, se responde 1 por grupo): confianza, nivel del profesor y nivel superior (11 págs.). |
| `03_Solucionario.pdf` | Solución de las 60 preguntas y rúbrica de 25 puntos por pregunta (23 págs.). |
| `04_Mapa_Conceptual_Demostraciones.pdf` | Mapa conceptual de 30 nodos, de las leyes de Kepler a los circuitos RC; cada demostración en forma de silogismo (18 págs.). |
| `05_Guia_Semestral.pdf` | Guía del semestral: análisis del semestral anterior y los 3 parciales, plan de 10 días, teoría de 9 unidades (incluye magnetismo, inducción y Maxwell), exámenes reales resueltos y simulacro semestral con soluciones (18 págs.). |
| `05b_Guia_Semestral_Manuscrita.pdf` | Guía del semestral escrita a mano con «Letra Kevin»: solo contenido (9 unidades de teoría desarrolladas, exámenes reales resueltos y simulacro con soluciones paso a paso), con rayas y renglones a mano alzada (30 págs.). |
| `06_Simulacro_Semestral.pdf` | Simulacro semestral independiente: enunciados con figuras para imprimir (3 págs.) y solucionario detallado con rúbrica de 25 puntos por pregunta (6 págs.). |
| `07_Solucionario_Simulacro_Semestral.pdf` | Solo el solucionario del simulacro semestral, separado para no entregarlo junto con los enunciados (6 págs.). |

## Regenerar

Requiere TeX Live con `circuitikz` y `babel-spanish`.

```bash
cd fuente
for f in 01_guia_fundamentos 02_simulacros 03_solucionario 04_mapa_conceptual 05_guia_semestral 06_simulacro_semestral; do pdflatex $f && pdflatex $f; done
```

La versión manuscrita se compila con LuaLaTeX (necesita `texlive-luatex`); usa las fuentes `fuente/LetraKevinTrazo-*.ttf`, `fuente/variantes_kevin.lua` y el estilo `manuscrito/apuntes_mano.sty` + `manuscrito/mano.lua`, tomados de la rama `ccr-36454d86-9i63fm`:

```bash
cd manuscrito
lualatex guia_semestral_manuscrita && lualatex guia_semestral_manuscrita
```
