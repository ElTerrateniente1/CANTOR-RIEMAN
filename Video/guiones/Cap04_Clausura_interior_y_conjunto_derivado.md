# Capítulo 4. Clausura, interior, frontera y conjunto derivado

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo cuatro: clausura, interior, frontera y conjunto derivado. Son los operadores con los que se trabaja en cualquier espacio topológico, y son los que piden los talleres para cada topología finita. Al final del capítulo tendremos reglas mecánicas para calcularlos con el abierto minimal, y veremos los derivados sucesivos de Cantor que dieron origen a la topología de conjuntos de puntos.

## 2. Plan del video

**[00:31]** El plan: primero los conjuntos cerrados y la notación c cero tau de los talleres. Luego interior, clausura, frontera y exterior, con su caracterización por entornos. Después los axiomas de clausura de Kuratowski y la densidad.

**[00:51]** A continuación, puntos de acumulación y el conjunto derivado. Luego, lo más útil para los talleres: las reglas de cálculo con el abierto minimal y un ejemplo completo. Y por último, los ejemplos históricos de derivados sucesivos y la tabla de Cantor.

## 3. Conjuntos cerrados

**[01:13]** Un conjunto es cerrado si su complemento es abierto. La familia de cerrados la denotamos C sub tau.

**[01:23]** Los talleres piden buscar c cero tau antes de calcular clausuras. Lo interpretamos como la familia de cerrados, también llamada cotopología: la notación sugiere co tau, los complementos de los elementos de tau. Es una interpretación nuestra; si en el curso significa otra cosa, conviene confirmarlo con la profesora.

**[01:50]** Teorema: el vacío y X son cerrados; la intersección de cualquier familia de cerrados es cerrada; la unión de dos cerrados es cerrada. Es la traducción de los axiomas de los abiertos por De Morgan.

**[02:07]** Cuidado: cerrado no es lo contrario de abierto. En los reales, cero uno semiabierto no es ni abierto ni cerrado, y el vacío y R son ambas cosas. En la recta de Sorgenfrey, cero uno semiabierto es abierto y cerrado a la vez.

## 4. Ejemplo: c_0c0tau de una topología finita

**[02:27]** Calculemos la familia de cerrados de la topología del taller dos, parte uno: complementamos cada abierto.

**[02:37]** El complemento de a es b c d e. El de c d es a b e. El de a c d es b e. Y el de b c d e es a.

**[02:44]** Resultado: c cero tau es el vacío, X, b c d e, a b e, b e y a. Observe que a es abierto y cerrado a la vez, y lo mismo b c d e. Eso indica que este espacio no es conexo, como veremos en el capítulo ocho.

## 5. Interior, clausura, frontera, exterior

**[03:03]** Definiciones. El interior de A es la unión de todos los abiertos contenidos en A: el mayor abierto dentro de A. La clausura es la intersección de todos los cerrados que contienen a A: el menor cerrado que contiene a A. La frontera es la clausura de A intersección la clausura de su complemento. Y el exterior es el interior del complemento: el mayor abierto disjunto de A.

**[03:30]** Consecuencias: A es abierto si y solo si es igual a su interior, y cerrado si y solo si es igual a su clausura.

**[03:41]** Sobre la notación sigma de los talleres. Piden, después del interior, encontrar sigma de J. No encontramos esa notación en los textos de referencia. Por su posición en la lista, es el único operador básico que falta, la interpretamos como la frontera. Para cubrir otra lectura razonable, en los capítulos de prácticas damos también el exterior.

## 6. Caracterización por entornos

**[04:10]** Teorema: sea B una base. x está en el interior de A si y solo si A es entorno de x. Y x está en la clausura de A si y solo si todo entorno de x corta a A, si y solo si todo básico que contiene a x corta a A.

**[04:27]** Probamos dos por contrarrecíproco. x no está en la clausura si y solo si hay un cerrado F que contiene a A y no a x.

**[04:37]** Pasando a complementos: si y solo si hay un abierto U que contiene a x y no corta a A.

**[04:45]** Si y solo si hay un entorno de x que no corta a A; y si y solo si hay un básico que contiene a x y no corta a A, porque todo abierto que contiene a x contiene un básico que contiene a x.

**[05:00]** Corolario en espacios métricos: x está en la clausura de A si y solo si la distancia de x a A es cero, si y solo si hay una sucesión de A que converge a x.

## 7. Dualidad y la partición interior--frontera--exterior

**[05:12]** Proposición de dualidad: el complemento de la clausura de A es el interior del complemento, y el complemento del interior es la clausura del complemento. En consecuencia, la frontera es la clausura menos el interior, y es cerrada.

**[05:31]** Proposición: interior, frontera y exterior son disjuntos dos a dos y su unión es X. Además la clausura es el interior unión la frontera. Esta partición es una comprobación excelente en los ejercicios.

**[05:49]** Prueba: el exterior es el complemento de la clausura, por dualidad. Como el interior está dentro de A y A dentro de la clausura, interior y exterior son disjuntos.

**[06:03]** La frontera es clausura menos interior: disjunta del interior, y disjunta del exterior por estar dentro de la clausura. Y X es la clausura unión su complemento, es decir, interior, frontera y exterior.

## 8. Kuratowski y densidad

**[06:21]** Teorema de Kuratowski: la clausura del vacío es vacía; A está contenido en su clausura; la clausura de la clausura es la clausura; y la clausura de una unión es la unión de las clausuras.

**[06:37]** Para K cuatro: la clausura de A y la de B están en la clausura de la unión, por monotonía. Y la unión de las clausuras es un cerrado que contiene a A unión B, así que contiene a la clausura de la unión, que es el menor.

**[06:55]** Cuidado: con intersecciones solo hay una inclusión. Los racionales y los irracionales son disjuntos, pero sus clausuras son ambas R.

**[07:07]** A es denso si su clausura es X, es decir, si corta a todo abierto no vacío; y nunca denso si el interior de su clausura es vacío. Los racionales son densos en los reales; los enteros son nunca densos.

## 9. Un cálculo en R y en otras topologías

**[07:25]** Un ejemplo en los reales: A igual a cero uno semiabierto, unión el dos, unión los racionales entre tres y cuatro. Su interior es cero uno abierto; su clausura es cero uno cerrado, unión dos, unión tres cuatro cerrado; su frontera es cero, uno, dos, unión tres cuatro.

**[07:49]** Justificación: un intervalo alrededor de uno contiene puntos mayores que uno, que no están en A; alrededor de dos o de un punto de tres cuatro siempre hay puntos fuera de A, por ejemplo irracionales; y cero, tres y cuatro son límites de puntos de A.

**[08:09]** La misma pregunta en otras topologías da otras respuestas. En Sorgenfrey, la clausura de a b es a b semiabierto: a está porque todo a, a más épsilon corta al intervalo, pero b no, porque b, b más uno no lo corta. En la cofinita de un infinito, todo conjunto infinito es denso. En Sierpiński con abiertos vacío, uno y X, la clausura de uno es todo, y la de cero es cero.

## 10. Punto de acumulación y conjunto derivado

**[08:42]** x es punto de acumulación de A si todo entorno de x contiene un punto de A distinto de x. El conjunto derivado A prima es el conjunto de los puntos de acumulación. Un punto de A que no es de acumulación es aislado. Los derivados sucesivos se definen iterando.

**[09:03]** Prueba. A está en su clausura, y si x es de acumulación, todo entorno corta a A, así que x está en la clausura.

**[09:14]** Recíprocamente, si x está en la clausura y no en A, todo entorno corta a A en un punto que necesariamente es distinto de x. Luego x es de acumulación.

**[09:27]** Y A es cerrado si y solo si A es su clausura, si y solo si A prima está contenido en A.

## 11. La definición original de Cantor y el papel de T_1T1

**[09:35]** Cantor definía el punto de acumulación como aquel cuyos entornos contienen infinitos puntos del conjunto. Proposición: si los puntos son cerrados, las dos definiciones coinciden.

**[09:51]** Por absurdo: supongamos que un entorno abierto U de x contiene solo finitos puntos de A distintos de x, a uno hasta a k.

**[10:02]** El conjunto finito F de esos puntos es cerrado, por ser unión finita de puntos cerrados. Entonces U menos F es un abierto que contiene a x y no contiene puntos de A distintos de x: contradicción.

**[10:20]** Sin te uno la equivalencia falla. En la indiscreta de dos puntos con A igual al punto a: el único entorno de b es X, que contiene a a. Luego b es de acumulación de un conjunto de un solo punto, y además A prima, igual a b, no es cerrado. Esto aparece constantemente en los talleres, donde los espacios finitos casi nunca son te uno.

## 12. Cálculo en espacios finitos: las reglas

**[10:47]** Llegamos a la sección más útil para los talleres. Si la topología es finita, la caracterización por entornos con la base de abiertos minimales da reglas mecánicas. Uno: x está en el interior de A si y solo si U sub x está contenido en A.

**[11:07]** Dos: x está en la clausura de A si y solo si U sub x corta a A. Porque todos los básicos que contienen a x contienen a U sub x, basta mirar U sub x.

**[11:20]** Tres: x está en el derivado si y solo si U sub x corta a A menos x. Es la regla de la clausura, quitando el propio x.

**[11:31]** Cuatro: x está en la frontera si U sub x corta a A sin estar contenido en A; y en el exterior si U sub x no corta a A.

**[11:41]** Cinco: A es denso si y solo si corta a todo U sub x; y basta comprobarlo con los minimales que no contienen propiamente a otro.

## 13. Ejemplo completo en cuatro puntos

**[11:53]** Ejemplo. X igual a a b c d con tau igual a vacío, a, a b, c, a c, a b c y X. Los minimales son: U a igual a a, U b igual a a b, U c igual a c, y U d igual a X. Tomemos A igual a b c y llenemos una tabla, punto por punto.

**[12:14]** Para a: U a es a, que no corta a A. a no está en la clausura, ni en el derivado, ni en el interior.

**[12:23]** Para b: U b es a b, corta a A en b, pero A menos b es c, y a b no lo corta. b está en la clausura, no en el derivado, y no en el interior porque a b no está contenido en A.

**[12:38]** Para c: U c es c, corta a A, no corta a A menos c, y está contenido en A. c está en la clausura y en el interior, pero no en el derivado.

**[12:51]** Para d: U d es X, que corta a A y a A menos d, y no está contenido en A. d está en la clausura y en el derivado.

**[13:01]** Leyendo las columnas: la clausura es b c d; el derivado es d; el interior es c; la frontera es b d; y el exterior es a. Comprobaciones: la clausura es A unión A prima, y c, b d y a forman una partición de X. Además, un conjunto es denso si y solo si contiene a a y a c, así que los abiertos densos son a c, a b c y X.

## 14. Derivados sucesivos: P=\1n\P = \1/n\

**[13:29]** Ejemplos históricos de Cantor. Sea P el conjunto de los uno sobre n. Su derivado es el cero, y el segundo derivado es vacío.

**[13:41]** Uno: cero es de acumulación: dado épsilon, si n es mayor que uno sobre épsilon, uno sobre n está en menos épsilon, épsilon, y es distinto de cero.

**[13:55]** Dos: un punto negativo o mayor que uno tiene un entorno disjunto de P. Un punto entre uno sobre n más uno y uno sobre n también.

**[14:07]** Tres: cada uno sobre n tiene un entorno, de uno sobre n más uno a uno sobre n menos uno, que solo contiene ese punto de P: es aislado.

**[14:20]** Conclusión: P prima es cero. Y el derivado de un punto en un métrico es vacío. Como cero no está en P, P no es cerrado: su clausura es P unión cero.

## 15. Tres derivaciones: P=\1m+1n\P = \1/m+1/n\

**[14:35]** Segundo ejemplo: P es el conjunto de los uno sobre m más uno sobre n. Su derivado son los uno sobre m y el cero; su segundo derivado es el cero; y el tercero es vacío.

**[14:49]** Cada uno sobre m es límite de los puntos uno sobre m más uno sobre n, distintos entre sí. Y cero es límite de dos sobre n. Recíprocamente, si una sucesión de puntos distintos de P converge a x, o bien m se estabiliza en algún valor y x es uno sobre m, o bien m tiende a infinito y x es cero.

**[15:15]** Cantor, en 1872, probó que si una serie trigonométrica converge a cero salvo en un conjunto P con algún derivado vacío, todos sus coeficientes son nulos. Estos ejemplos son conjuntos admitidos con dos y tres derivaciones; y con k sumandos se necesitan exactamente k más una. Iterar más allá de lo finito llevó a Cantor a los ordinales transfinitos.

## 16. La tabla de Cantor en lenguaje topológico

**[15:46]** La tabla de nociones de Cantor traducidas. Denso: la clausura es X; ejemplos, los racionales y los irracionales; no ejemplo, los enteros. Aislado: A no corta a su derivado; ejemplos, los enteros y los uno sobre n.

**[16:06]** Cerrado: el derivado está dentro de A; ejemplos, cero uno cerrado, los enteros, cero unión los uno sobre n; no ejemplos, los uno sobre n solos y los racionales. Denso en sí: A está dentro de su derivado; ejemplos, los racionales y cero uno abierto.

**[16:29]** Perfecto: A igual a su derivado. Ejemplos: cero uno cerrado, R, el vacío y el conjunto de Cantor, que estudiaremos en el próximo capítulo. No son perfectos los racionales ni cero uno abierto.

**[16:48]** Dos advertencias sobre sucesiones. En la topología conumerable de los reales, una sucesión converge solo si es finalmente constante, y sin embargo el cero está en la clausura de R menos cero. Las sucesiones no bastan sin una base numerable de entornos. Y en la cofinita de un infinito, una sucesión de puntos distintos converge a todos los puntos: la unicidad del límite es una propiedad de separación.

## 17. Prácticas propuestas

**[17:21]** Prácticas propuestas. Uno: pruebe que en un espacio te uno el derivado de cualquier conjunto es cerrado. Dos: pruebe que el interior de una intersección es la intersección de los interiores, y que con uniones solo hay una inclusión. Como ejercicio adicional, repita el cálculo de cuatro puntos con A igual a a d.

**[17:46]** Tres: pruebe que el conjunto de las sumas de k fracciones unitarias tiene k derivado igual a cero y k más uno derivado vacío. Cuatro: pruebe que un operador que cumple los axiomas de Kuratowski define una única topología. Las pistas están en el apéndice de la guía.

## 18. Resumen

**[18:07]** Resumen. Cerrado es complemento de abierto, y c cero tau la familia de cerrados. Interior, clausura, frontera y exterior se caracterizan por entornos, y el interior, la frontera y el exterior forman una partición de X.

**[18:27]** La clausura es A unión su derivado. En espacios finitos, todo se calcula con el abierto minimal: interior, U x contenido en A; clausura, U x corta a A; derivado, U x corta a A menos x. Y los derivados sucesivos de Cantor nos llevan al próximo capítulo: el conjunto de Cantor y el teorema de Cantor Bendixson.

*Duración total: 18 min 55 s.*
