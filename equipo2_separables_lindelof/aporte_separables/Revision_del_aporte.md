# Revisión del aporte «Espacios separables en topología»

El aporte original se integró en el artículo completo del Equipo 2, **«Contar para cubrir: espacios separables y espacios de Lindelöf»**, que sigue el plan de artículo de la guía de investigación (Parte VI).

Archivos:
- `ESPACIO_SEPARABLE_original.pdf`: el aporte original.
- `Espacios_Separables_y_Lindelof.tex`, `.pdf` y `.docx`: el artículo integrado y corregido, de 14 páginas (el `.docx` es editable en Word).

## Errores matemáticos corregidos

| Sección del original | Qué decía | Problema | Cómo quedó |
|---|---|---|---|
| 2 | La separabilidad es «más débil que la compacidad numerable o la propiedad de Lindelöf». | Falso: no hay implicación en ningún sentido. $[0,\omega_1]$ es compacto y no separable; el plano de Sorgenfrey es separable y no Lindelöf. | Se dejó solo 2AN ⇒ separable ⇒ ccc, y se agregó una observación aclarando el error. |
| 3(a) | «…son separables, pues ℚⁿ es denso numerable» (para ℂ, el espacio de Cantor, $c_0$, $\ell^p$, $C[0,1]$…). | El denso no es ℚⁿ en todos los casos. Además, «circunferencia de Sorgenfrey» no es un término estándar. | Tabla con el denso correcto de cada espacio; se eliminó la «circunferencia». |
| 3(b) | Espacio métrico no separable de Roy, «ningún conjunto numerable lo separa». | Mezcla «separar» (desconectar) con «separable», y es un ejemplo difícil de explicar en una exposición. | Se reemplazó por el discreto no numerable y por $\ell^\infty$, con la prueba paso a paso. |
| 3(d) | Plano de Niemytzki con «semiplanos tangentes». | Son **discos** tangentes. | Corregido. |
| 4 | En el plano de Moore, «el complemento del eje real no es separable». | Falso: el complemento del eje es el semiplano abierto, que es abierto en un separable y por lo tanto separable ($\mathbb Q\times\mathbb Q^+$ es denso). El subespacio no separable es **el eje**. | Corregido. |
| 4 | La separabilidad es hereditaria en los espacios «separadamente submetrizables». | Falso. El plano de Sorgenfrey lo es (la identidad sobre ℝ² es continua) y tiene un subespacio discreto no numerable. Un discreto de cardinal 𝔠 también lo es y ni siquiera es separable. | Eliminado. |
| 5 | «El producto de 2^ℵ₀ copias de [0,1] no es separable». | Falso: por Hewitt–Marczewski–Pondiczery, $[0,1]^{\mathfrak c}$ **es** separable. Falla con más de 𝔠 factores, por ejemplo $[0,1]^{2^{\mathfrak c}}$. Además, el «si y solo si» exige factores no triviales. | Corregido y matizado. |
| 5 y 10 | «ccc no implica separable: recta de Souslin». | La existencia de la recta de Souslin no se decide en ZFC: no sirve como contraejemplo seguro. | Se usa un ejemplo en ZFC (la topología co-numerable); Souslin quedó como comentario. |
| 2 y 9 | $L(X)=S(X)$ (medidas en espacios de aproximación). | La notación choca con $L(X)$, el número de Lindelöf, que es un cardinal; confunde en una revista de topología general. | Eliminado. |

## Afirmaciones que no pude verificar (eliminadas o reescritas)

- Sierpiński separable pero su local no (Dube): verifiqué el artículo, pero no ese ejemplo concreto. Quedó una mención general a Dube.
- «Todo GO-espacio separable es hereditariamente monótonamente Lindelöf»: reescrito según el resumen verificable del artículo de Bennett, Lutzer y Matveev.
- «Separadamente submetrizable ⟺ submetrizable y |X| ≤ 𝔠», y la frase «Consistente e independientemente de ZFC…»: eliminadas.

## Referencias

- **Verificadas en línea:** Dube 1994; St. Arnaud y Rudnicki 2013; Bennett, Lutzer y Matveev 2005; Lohman y Stiles 1974 (el original lo mencionaba sin citarlo); Sorgenfrey 1947; Jones 1937; Hewitt 1946; Pondiczery 1944.
- **Tomadas del original sin verificar:** Osipov y Pytkeev 2017; Caserta y Di Maio 2013.
- **De memoria, por confirmar:** Marczewski 1947 y los datos editoriales de los libros.
- El teorema de Hewitt–Marczewski–Pondiczery ahora se cita a sus autores y a Engelking, no a Baekeland y Lowen.

## Qué se agregó sobre espacios de Lindelöf

- Definición, número de Lindelöf, explicación «en nuestras palabras», advertencias (no confundir con «existe una cubierta numerable» ni con «numerablemente compacto») y una nota histórica verificada (Lindelöf, 1903; MacTutor).
- Ejemplos paso a paso: lema de Lindelöf en ℝ, topología co-numerable (Lindelöf y no separable), recta de Sorgenfrey (con la prueba de que es Lindelöf), plano de Sorgenfrey, plano de Niemytzki y $[0,\omega_1)$.
- Propiedades: subespacios cerrados, imágenes continuas, uniones numerables, Lindelöf × compacto, compacto = Lindelöf + numerablemente compacto, regular + Lindelöf ⇒ normal y cerrados discretos numerables.
- Teoremas que unen las dos propiedades: base numerable ⇒ ambas, y equivalencia en métricos.
- Sección «La relación entre ambos conceptos», con la tabla de las cuatro combinaciones y la tabla de permanencia.
- «Para ir más allá»: espacios S y L (Todorčević, Moore), problema de Michael (Tall) y variedades.

## Qué se agregó sobre separabilidad (de la guía, el guion y fuentes contrastadas)

- Introducción y explicación de la definición «en nuestras palabras», con la advertencia de vocabulario.
- Seis ejemplos desarrollados paso a paso.
- Propiedades con demostración: imagen continua, subespacios, 2AN ⇒ separable ⇒ ccc, equivalencias en espacios métricos, Hewitt–Marczewski–Pondiczery y el lema de Jones.
- Una sección sobre la relación con la propiedad de Lindelöf.
- Desafío con solución, cierre, tabla de síntesis corregida y cuatro figuras del atlas.
