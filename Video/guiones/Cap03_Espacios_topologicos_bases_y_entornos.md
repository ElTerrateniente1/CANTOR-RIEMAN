# Capítulo 3. Espacios topológicos, bases y entornos

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo tres: espacios topológicos, bases y entornos. Es el capítulo central de la teoría: aquí las tres propiedades de los abiertos métricos se convierten en definición. Veremos los ejemplos fundamentales, cómo verificar que una familia finita es una topología, bases y subbases, el abierto minimal de los espacios finitos, que es la herramienta clave de los talleres, y los entornos, que fueron el punto de partida de Hausdorff en 1914.

## 2. Plan del video

**[00:38]** El plan tiene seis partes. Uno, la definición. Dos, los ejemplos fundamentales: discreta, indiscreta, Sierpiński, punto particular, partición, cofinita, Sorgenfrey y la K topología. Tres, el lema de verificación para familias finitas, que se usa en todos los talleres.

**[01:05]** Cuatro, comparación de topologías y bases y subbases, con el procedimiento para generar una topología desde una subbase finita. Cinco, el abierto minimal U sub x. Seis, entornos o vecindades, el sistema de vecindades de un punto y los axiomas originales de Hausdorff.

## 3. Definición de espacio topológico

**[01:29]** Una topología en un conjunto X es una familia tau de subconjuntos de X que cumple tres axiomas. A uno: el vacío y X están en tau. A dos: la unión de cualquier familia de elementos de tau está en tau. A tres: la intersección de dos elementos de tau está en tau. Los elementos de tau se llaman abiertos.

**[01:55]** Por inducción, A tres da que la intersección de un número finito de abiertos es abierta. Y el teorema del capítulo dos dice exactamente que los abiertos de un espacio métrico forman una topología. Un espacio es metrizable si su topología proviene de alguna métrica.

**[02:17]** Sobre la notación de los talleres. Escriben tau para la topología; tau sub H para la topología relativa a H; N sub p para el sistema de vecindades de p; y c cero tau, que interpretamos como la familia de cerrados. Esa interpretación es nuestra: el taller no la define, y la explicamos en el capítulo cuatro.

## 4. Discreta, indiscreta y Sierpiński

**[02:44]** En cualquier conjunto hay dos topologías extremas: la discreta, en la que todo subconjunto es abierto, y la indiscreta, en la que solo el vacío y X lo son. La discreta proviene de la métrica discreta.

**[03:01]** La indiscreta, con al menos dos puntos, no es metrizable. En un métrico, si x es distinto de y, la bola de centro x y radio d de x y es un abierto que contiene a x y no a y. En la indiscreta, el único abierto que contiene a x es X entero, que también contiene a y.

**[03:24]** El espacio de Sierpiński: dos puntos, con abiertos el vacío, uno solo de los puntos, y el total. En un conjunto de dos puntos hay exactamente cuatro topologías: la indiscreta, la discreta, y las dos de Sierpiński, que son iguales salvo renombrar los puntos. Sierpiński será el contraejemplo estrella del taller de separación: es te cero y no es te uno.

## 5. Verificación en familias finitas

**[03:54]** En los talleres siempre se pregunta: ¿es tau una topología sobre X? Para familias finitas hay un criterio simple. Lema: si tau es finita y contiene al vacío y a X, entonces es topología si y solo si es cerrada para uniones e intersecciones de dos en dos.

**[04:17]** La ida es un caso particular de A dos y A tres.

**[04:22]** La vuelta. Una unión arbitraria de elementos de tau tiene a lo sumo tantos elementos distintos como tau: es en realidad una unión finita, U uno hasta U k, porque repetir un conjunto no cambia la unión.

**[04:40]** Y una unión de k conjuntos se obtiene por inducción, uniendo de dos en dos. La unión de la familia vacía es el vacío, que está en tau. Así vale A dos, y A tres es la hipótesis.

**[04:55]** Cómo se demuestra que una familia no es topología: basta un contraejemplo, dos elementos cuya unión o intersección no está, o que falte el vacío o X. Para demostrar que sí lo es, hay que revisar todos los pares. Truco: si U está contenido en V, el par no aporta nada, porque la unión es V y la intersección es U.

## 6. Ejemplo: ¿es topología?

**[05:22]** Ejemplo. En X igual a a b c, la familia vacío, a, b, X no es topología: a unión b es a b, que no está. Falla A dos.

**[05:35]** En cambio, vacío, a, a b, X sí lo es: es una cadena, todos los pares están encajados. Ahora un ejemplo del taller dos: X igual a a b c d e y tau igual a X, vacío, a, c d, a c d, b c d e. Revisemos solo los pares no encajados.

**[05:58]** a con c d: la unión es a c d y la intersección es vacía; ambas están.

**[06:05]** a con b c d e: la unión es X y la intersección vacía. Están.

**[06:13]** a c d con b c d e: la unión es X y la intersección es c d. Están. Y c d está contenido en los otros, así que no hay más pares que revisar.

**[06:26]** Conclusión: es topología. De las doscientas cincuenta y seis familias de subconjuntos de un conjunto de tres puntos, solo veintinueve son topologías. Las construiremos todas en el capítulo trece.

## 7. Punto particular y topología de una partición

**[06:44]** Topología del punto particular: fijado p, son abiertos el vacío y todos los conjuntos que contienen a p. Es topología: una unión de conjuntos que contienen a p contiene a p, y la intersección de dos también. Atención: si se omite el vacío, deja de ser topología. Esa es exactamente la trampa del problema siete de la parte tres del taller dos.

**[07:13]** Topología de una partición: si partimos X en bloques, las uniones de bloques forman una topología. La intersección de dos uniones de bloques es la unión de los bloques comunes, porque los bloques son disjuntos. Cada bloque es abierto y cerrado a la vez. En los enteros con los bloques dos n menos uno, dos n, obtenemos la topología del problema seis del taller.

**[07:44]** Estas dos familias son también las que aparecen en el taller de axiomas de separación: la partición da espacios regulares que no son te uno.

## 8. La topología cofinita

**[07:55]** La topología cofinita: los abiertos son el vacío y los conjuntos de complemento finito. Probemos que es topología.

**[08:06]** A uno: el vacío está por definición, y el complemento de X es vacío, que es finito.

**[08:15]** A dos: si todos los U i son vacíos, la unión es vacía. Si no, hay un U j no vacío, y el complemento de la unión es la intersección de los complementos, por De Morgan, contenida en el complemento de U j, que es finito.

**[08:35]** A tres: si alguno es vacío, la intersección es vacía. Si no, el complemento de la intersección es la unión de dos finitos, que es finita.

**[08:48]** Si X es finito, la cofinita es la discreta. Si X es infinito, dos abiertos no vacíos siempre se cortan, porque X no es unión de dos finitos. Veremos que por eso la cofinita de un conjunto infinito es te uno pero no Hausdorff, y por tanto no es metrizable. La topología conumerable es análoga, con complementos a lo sumo numerables.

## 9. Topologías en R: usual, Sorgenfrey y KK

**[09:17]** Tres topologías en los reales. La usual: U es abierto si cada punto tiene un intervalo centrado dentro de U.

**[09:27]** La recta de Sorgenfrey, o topología del límite inferior: generada por los intervalos semiabiertos a, b, cerrado a la izquierda. Será una fuente inagotable de contraejemplos en conexión, numerabilidad y separación.

**[09:46]** La K topología: con K el conjunto de los uno sobre n, la base son los intervalos abiertos y los intervalos abiertos menos K. Será el contraejemplo del ejercicio seis del taller de separación: es Hausdorff pero no regular.

## 10. Comparación de topologías

**[10:05]** Si tau está contenida en tau prima, decimos que tau prima es más fina. Dos topologías son comparables si una contiene a la otra. La indiscreta es la menos fina y la discreta la más fina.

**[10:21]** Ejemplo en los reales: la cofinita está estrictamente contenida en la usual. El complemento de un conjunto finito es una unión de intervalos abiertos, y el intervalo cero uno es abierto usual pero no cofinito, porque su complemento es infinito.

**[10:41]** Y en el taller dos, parte tres, problema cuatro, se compararán todas las parejas de topologías de un conjunto de tres puntos: de cuatrocientas seis parejas, ciento sesenta y tres son comparables.

## 11. Bases

**[10:59]** Una familia B es una base si cumple dos condiciones. B uno: todo punto está en algún elemento de B. B dos: si x está en la intersección de dos básicos, hay un tercer básico que contiene a x y está dentro de la intersección. La topología generada por B son los U tales que cada punto de U tiene un básico que lo contiene dentro de U.

**[11:25]** A uno: el vacío, vacuamente, y X por B uno. A dos: si x está en la unión, está en algún U j, que contiene un básico alrededor de x.

**[11:38]** A tres: si x está en U intersección V, hay básicos B uno y B dos alrededor de x dentro de U y de V, y por B dos un B tres dentro de su intersección.

**[11:52]** Finalmente, cada abierto es la unión de los básicos B sub x elegidos en cada uno de sus puntos.

## 12. Comparar con bases: Rl y RK

**[12:02]** Lema: tau está contenida en tau prima si y solo si, para cada básico B de tau y cada x en B, hay un básico de tau prima que contiene a x y está dentro de B.

**[12:15]** Uno: si x está en a b, entonces x está en x b, cerrado a la izquierda, contenido en a b. Luego la usual está contenida en Sorgenfrey. Y cero uno semiabierto es de Sorgenfrey pero no usual: todo intervalo abierto que contiene al cero contiene negativos.

**[12:36]** Dos: todo intervalo abierto es básico de la K topología, luego la usual está contenida. Y menos uno uno menos K no es usual: todo intervalo que contiene al cero contiene algún uno sobre n.

**[12:53]** Tres: no son comparables. Diez once semiabierto es de Sorgenfrey y no de la K topología, porque cerca de diez los básicos de K contienen puntos menores que diez. Y menos uno uno menos K no es de Sorgenfrey, porque todo cero c semiabierto contiene algún uno sobre n.

## 13. Subbases y el procedimiento finito

**[13:15]** Una subbase es una familia cualquiera de subconjuntos. La topología generada son las uniones de intersecciones finitas de elementos de la subbase: es la topología menos fina que la contiene. Por ejemplo, las semirrectas abiertas generan la topología usual de los reales, porque a b es la intersección de dos semirrectas.

**[13:42]** Procedimiento en un conjunto finito, que usaremos en los problemas nueve y diez del taller dos. Paso uno: formar todas las intersecciones finitas; por convenio, la intersección de la familia vacía es X. Así se obtiene una base. Paso dos: formar todas las uniones, incluida la vacía. Paso tres: verificar con el lema de los pares.

**[14:11]** Ejemplo: X igual a a b c d, S igual a a b y b c. Intersecciones: X, a b, b c, y su intersección b. Uniones: vacío, b, a b, b c, a b c y X. Seis abiertos. El punto d solo está en X.

**[14:31]** Y una proposición que es el problema doce del taller: si B es base de tau y B uno contiene a B y está contenida en tau, entonces B uno también es base. Basta el lema criterio: todo abierto y todo punto suyo tienen un básico de B, que también está en B uno.

## 14. Espacios finitos: el abierto minimal U_xU\_x

**[14:52]** Llegamos a la herramienta más útil para los talleres. En un espacio con un número finito de abiertos, el abierto minimal de x es la intersección de todos los abiertos que contienen a x.

**[15:07]** a: U sub x es intersección de finitos abiertos, luego abierto por A tres; contiene a x y está contenido en cualquier abierto que contenga a x.

**[15:20]** b: si y está en U sub x, entonces U sub x es un abierto que contiene a y, y como U sub y es el menor, U sub y está contenido en U sub x.

**[15:32]** c: todo abierto U y x en U cumplen x en U sub x contenido en U, así que los minimales forman una base. Si B es otra base, hay un básico entre x y U sub x, que por minimalidad es U sub x. Luego U sub x está en toda base.

**[15:52]** d: si cada punto de U tiene su minimal dentro de U, entonces U es la unión de esos minimales, que es abierta.

## 15. Ejemplo: la tabla de abiertos minimales

**[16:03]** Volvamos a la topología tau uno del taller dos. Para cada punto listamos los abiertos que lo contienen y los intersecamos.

**[16:14]** El punto a está en a, en a c d y en X: su minimal es a. El punto b está solo en b c d e y en X: su minimal es b c d e.

**[16:25]** Los puntos c y d están en c d, a c d, b c d e y X: su minimal es c d. Y e, igual que b, tiene minimal b c d e.

**[16:36]** Con esta tabla haremos todos los cálculos de los capítulos cuatro, seis y doce: clausura, interior, derivado, continuidad. Por ejemplo, un conjunto es abierto si y solo si contiene el minimal de cada uno de sus puntos.

**[16:56]** Una observación de Alexandroff, de 1937: en un espacio finito, la relación x precede a y si x está en U sub y es reflexiva y transitiva. Una topología finita es lo mismo que un preorden. No la usaremos más allá de esta observación.

## 16. Entornos (vecindades)

**[17:18]** Un conjunto N es entorno, o vecindad, de x si hay un abierto U con x en U contenido en N. La familia de entornos de x se denota N sub x en los talleres: el sistema de vecindades. Una base de entornos es una subfamilia tal que todo entorno contiene alguno de ella.

**[17:40]** Proposición: en un espacio finito, los entornos de x son exactamente los superconjuntos de U sub x, y hay dos elevado al cardinal de X menos el cardinal de U sub x. Porque un superconjunto de U sub x se obtiene añadiendo cualquier subconjunto de los puntos que faltan.

**[18:03]** En el ejemplo, los entornos de e son b c d e y X: dos elevado a cinco menos cuatro, dos entornos. Los entornos de c son los ocho superconjuntos de c d.

**[18:17]** Y una proposición básica: U es abierto si y solo si es entorno de cada uno de sus puntos. Si es abierto, él mismo sirve; y si es entorno de cada punto, es la unión de los abiertos correspondientes.

## 17. Propiedades de los entornos (V1)--(V4)

**[18:35]** Teorema. Para todo x: V uno, hay entornos y todos contienen a x. V dos, un superconjunto de un entorno es entorno. V tres, la intersección de dos entornos es entorno. V cuatro, todo entorno N contiene un entorno M tal que N es entorno de cada punto de M.

**[18:59]** Las propiedades se prueban directamente: X es entorno; el mismo abierto sirve para el superconjunto; la intersección de los abiertos sirve para la intersección; y para V cuatro, M igual al abierto U entre x y N.

**[19:17]** Lo notable es el recíproco: si a cada punto se le asigna una familia que cumple V uno a V cuatro, hay una única topología cuyos entornos son exactamente esas familias: los abiertos son los conjuntos que son entorno de cada uno de sus puntos. Por eso una topología se puede definir por entornos, como hizo Hausdorff.

## 18. Los axiomas de Hausdorff (1914)

**[19:43]** Ejemplo histórico. Hausdorff no partía de todos los entornos sino de entornos abiertos asignados a cada punto. Sus axiomas, como suelen transcribirse, son cuatro. A: cada punto tiene al menos un entorno, que lo contiene. B: si U x y V x son entornos de x, hay un entorno W x contenido en su intersección.

**[20:12]** C: si y está en U x, hay un entorno U y contenido en U x. D: si x es distinto de y, hay entornos disjuntos.

**[20:24]** Lectura moderna. A y B son B uno y B dos: la familia de todos los entornos básicos es una base. C dice que cada básico es abierto en la topología generada. Y D no forma parte de la definición actual de espacio topológico: es el axioma de separación te dos, y los espacios que lo cumplen se llaman hoy espacios de Hausdorff. Lo estudiaremos en el capítulo once.

**[20:54]** Ejemplos de bases de entornos: en un métrico, las bolas de radio uno sobre n, una base numerable; en Sorgenfrey, los intervalos x, x más uno sobre n, cerrados a la izquierda.

## 19. Prácticas propuestas

**[21:11]** Prácticas propuestas. Uno: liste las cuatro topologías de un conjunto de dos puntos y compruebe que hay veintinueve en uno de tres. Dos: pruebe que la intersección de dos topologías es topología, y que la unión no lo es en general.

**[21:31]** Tres: en un conjunto finito, defina x precede a y si x está en U sub y, y pruebe que es un preorden. Cuatro: halle la topología generada por la subbase uno dos, dos tres y cuatro en el conjunto uno dos tres cuatro: tiene diez abiertos. Las pistas están en el apéndice.

## 20. Resumen

**[21:54]** Resumen. Una topología es una familia con el vacío y el total, cerrada por uniones arbitrarias e intersecciones finitas. En familias finitas, basta revisar los pares; para refutar, basta un par que falle.

**[22:14]** Las bases generan topologías por uniones, y las subbases por uniones de intersecciones finitas. En espacios finitos, el abierto minimal U sub x es la base mínima, y los entornos de x son los superconjuntos de U sub x. Próximo video: clausura, interior y conjunto derivado, con las reglas de cálculo en espacios finitos.

*Duración total: 22 min 41 s.*
