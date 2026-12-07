# Capítulo 11. Axiomas de separación

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo once: axiomas de separación. El cuarto axioma de entornos de Hausdorff, de mil novecientos catorce, decía: si x es distinto de y, existen entornos disjuntos. Formaba parte de su definición de espacio topológico. La topología posterior lo separó de la definición y lo convirtió en el primero de una escala de axiomas. Varios hechos anteriores dependían, sin decirlo, de ellos: la unicidad del límite, o que una biyección continua del segmento en el cuadrado sea homeomorfismo. Este capítulo es la base teórica del taller de axiomas de separación.

## 2. Plan del video

**[00:46]** El plan. Definiciones y dibujos de los axiomas, y el convenio del taller, que es crucial. Luego T cero y T uno, los espacios de Hausdorff, los regulares, qué se pierde sin T uno, y la clasificación completa en espacios finitos.

**[01:08]** Después, los espacios normales: métricos, compactos de Hausdorff, regulares de Lindelöf y la recta de Sorgenfrey; y el plano de Sorgenfrey, que no es normal, con el lema de Jones. Finalmente, el lema de Urysohn completo, la jerarquía, el teorema de Tietze, la metrización y la tabla final.

## 3. Definiciones

**[01:33]** Un espacio es T cero si para cada par de puntos distintos hay un abierto que contiene a uno y no al otro. Es T uno si para cada par x, y hay un abierto que contiene a x y no a y, y otro que contiene a y y no a x. Es T dos, o de Hausdorff, si cada par de puntos distintos tiene abiertos disjuntos que los contienen.

**[01:59]** Regular: para cada cerrado F y cada x fuera de F hay abiertos disjuntos que contienen a x y a F. T tres: regular y T uno. Completamente regular: hay una función continua al intervalo cero uno que vale cero en x y uno en F; T tres y medio, o de Tychonoff, si además es T uno.

**[02:23]** Normal: dos cerrados disjuntos tienen abiertos disjuntos que los contienen. Y T cuatro: normal y T uno.

## 4. Qué se separa en cada caso

**[02:34]** En T uno, cada punto tiene un abierto que evita al otro, pero los abiertos pueden cortarse. En T dos, los abiertos son disjuntos. En T tres se separa un punto de un cerrado. En T cuatro, dos cerrados.

**[02:53]** Veremos la jerarquía: T cuatro implica T tres y medio, que implica T tres, que implica T dos, que implica T uno, que implica T cero. Ninguna flecha se invierte. Y, muy importante, sin T uno la escala se rompe: normal no implica regular, y regular no implica T uno.

## 5. Convenios: hay tres en uso

**[03:18]** Cuidado: los libros no coinciden, y la respuesta a algunas preguntas del taller depende del convenio. En el convenio de esta guía y del taller, que es el de Lipschutz y Willard, regular y normal no incluyen T uno; T tres es regular más T uno, y T cuatro es normal más T uno. El taller pregunta por separado si normal implica regular, si T cuatro implica T tres, y si regular implica T uno: esas preguntas solo tienen interés con este convenio.

**[03:55]** En el convenio de Munkres, regular y normal ya incluyen que los puntos sean cerrados; con él, regular implica T uno y normal implica regular son verdaderas.

**[04:09]** Steen y Seebach llaman T tres a separar punto y cerrado sin T uno, y regular a T tres más T cero. Con él, regular implica T uno también es verdadera.

**[04:23]** Moraleja: al consultar otra fuente, compruebe su convenio antes de comparar enunciados. En este video y en el taller usamos el primero.

## 6. T_0 y T_1

**[04:35]** Proposición: son equivalentes: a, X es T uno; b, todo unipuntual es cerrado; c, todo finito es cerrado; d, la topología es más fina que la cofinita.

**[04:51]** a implica b: para cada y distinto de x hay un abierto U sub y que contiene a y y no a x; el complemento de x es la unión de los U sub y, abierto. b implica c: un finito es unión finita de puntos.

**[05:08]** c implica d: los abiertos cofinitos son complementos de finitos, que son cerrados. d implica a: X menos y es un abierto cofinito que contiene a x y no a y.

**[05:23]** Ejemplos. Un indiscreto de dos o más puntos no es T cero. El espacio de Sierpiński es T cero, porque el abierto uno distingue los puntos, pero no es T uno, porque uno no es cerrado. Y la cofinita es la menos fina de las topologías T uno.

**[05:44]** Consecuencia clave para el taller: todo espacio T uno finito es discreto. Todo subconjunto es finito, luego cerrado, y su complemento también: todo subconjunto es abierto.

## 7. Espacios de Hausdorff

**[06:01]** Ejemplo histórico: el axioma D de Hausdorff es literalmente la condición T dos. Por eso Hausdorff obtenía la unicidad de los límites dentro de su definición de espacio.

**[06:15]** Proposición. a, X es de Hausdorff si y solo si la diagonal es cerrada en X por X. b, en un Hausdorff toda sucesión tiene a lo sumo un límite. c, subespacios y productos de Hausdorff son Hausdorff. d, si f y g son continuas con valores en un Hausdorff, el conjunto donde coinciden es cerrado; si coinciden en un denso, coinciden en todo X.

**[06:45]** a: un punto x, y fuera de la diagonal tiene un básico U por V disjunto de la diagonal si y solo si U y V son disjuntos. b: si x sub n tiende a x y a y distintos, y U, V los separan, casi todos los términos estarían en ambos.

**[07:06]** c: en un subespacio se intersecan U y V; en un producto, si x e y difieren en la coordenada i, se usan las preimágenes de abiertos que separan esas coordenadas. d: el conjunto donde f y g coinciden es la preimagen de la diagonal por el par f, g; y un cerrado que contiene a un denso es todo.

## 8. T_1 que no es T_2

**[07:32]** Ejemplo a: un conjunto infinito con la cofinita es T uno, y dos abiertos no vacíos siempre se cortan: no es T dos. En ella, una sucesión de puntos distintos converge a todos los puntos.

**[07:49]** Ejemplo b: la recta con dos orígenes. Los puntos son cerrados, porque cada clase tiene preimagen cerrada, pero los dos orígenes no se separan. Es localmente homeomorfa a R y no es de Hausdorff: por eso la definición de variedad exige T dos explícitamente.

**[08:12]** Y la historia: la unicidad del límite de Cauchy y Weierstrass necesita T dos. En la cofinita, sin T dos, los límites dejan de ser únicos.

## 9. Espacios regulares

**[08:25]** Proposición: X es regular si y solo si para todo x y todo abierto U que contiene a x hay un abierto V con x en V y la clausura de V dentro de U.

**[08:37]** Hacia la derecha: se separa x del cerrado X menos U con abiertos disjuntos V y W. V está en el complemento de W, que es cerrado, luego la clausura de V también, y está dentro de U. Hacia la izquierda: dado x fuera de F, se aplica a U igual al complemento de F; V y el complemento de la clausura de V separan.

**[09:05]** Proposición: los subespacios y los productos de dos regulares son regulares. En un subespacio, si x no está en F igual a la clausura de F intersecada con Y, x no está en la clausura de F; se separa en X y se interseca. En el producto, se usan las clausuras de los rectángulos.

## 10. Regular sin T_1: qué se pierde (I)

**[09:29]** Proposición. a, un indiscreto es regular y normal, y con dos o más puntos no es T cero. b, todo regular y T cero es T dos, y por tanto T tres.

**[09:44]** Prueba de a. En el indiscreto los cerrados son el vacío y X. Si x no está en F, F es vacío, y X y vacío separan. Dos cerrados disjuntos: uno es vacío; se separan igual. Y si x es distinto de y, el único abierto que contiene a uno es X, que contiene a ambos: no es T cero.

**[10:09]** Prueba de b. Sean x distinto de y. Por T cero, hay un abierto U que contiene a uno y no al otro; digamos x en U, y fuera. F, el complemento de U, es cerrado, contiene a y y no a x. Por regularidad hay abiertos disjuntos V con x y W que contiene a F, luego a y: x e y quedan separados.

**[10:34]** Moraleja: en presencia de T cero, regular ya fuerza T dos. Por eso un regular que no es T uno tiene que fallar incluso T cero, como el indiscreto o una partición.

## 11. Regular sin T_1: qué se pierde (II)

**[10:49]** c, todo normal y T uno es regular; es decir, T cuatro implica T tres. Si X es T uno, x es un cerrado; dados x fuera de F, se separan los cerrados disjuntos x y F por normalidad.

**[11:08]** d, el espacio de Sierpiński: X cero uno, abiertos vacío, uno y X; cerrados vacío, cero y X. No hay dos cerrados disjuntos no vacíos, porque cero solo es disjunto del vacío: es normal vacuamente.

**[11:27]** Pero uno no está en el cerrado cero, y el único abierto que contiene a cero es X, que contiene a uno: no es regular. Así, normal no implica regular cuando falta T uno.

**[11:43]** Resumen de lo que falla sin T uno: normal no implica regular, por Sierpiński; regular no implica T uno, por el indiscreto. Con T uno todo vuelve a su sitio: T cuatro implica T tres implica T dos.

## 12. Espacios finitos: la clasificación completa

**[12:01]** Proposición sobre espacios finitos. a, X es T uno si y solo si es discreto, y entonces es T cuatro. b, X es regular si y solo si todo abierto es cerrado, si y solo si los abiertos minimales forman una partición de X.

**[12:21]** Prueba de b hacia la derecha. Paso uno: por la caracterización, con U igual a U sub x, hay un abierto V con x en V y su clausura dentro de U sub x. Paso dos: V contiene a U sub x por minimalidad, así que la clausura de U sub x está en U sub x: U sub x es cerrado. Paso tres: todo abierto es unión finita de minimales, luego cerrado.

**[12:51]** Paso cuatro: si y está en U sub x, x está en U sub y; si no, x estaría en el complemento de U sub y, abierto, y U sub x estaría dentro de él, contra y en ambos. Paso cinco: entonces U sub x es U sub y: dos minimales coinciden o son disjuntos.

**[13:14]** Hacia la izquierda: si los minimales son bloques de una partición, todo abierto, unión de bloques, es cerrado. Dados x fuera de un cerrado F, F es unión de bloques que no contienen a x: U sub x y F separan.

## 13. Ejemplo: las 29 topologías de \a,b,c\

**[13:34]** En X igual a a, b, c hay veintinueve topologías. Las regulares son exactamente las cinco de partición: la discreta, la indiscreta, y las tres de la forma vacío, x, y z, X. Solo la discreta es T uno; las otras cuatro son regulares y no T uno.

**[13:57]** Clasifiquemos tres topologías. La primera, vacío, a, X: cerrados vacío, b c, y X. No hay dos cerrados disjuntos no vacíos: es normal. No es regular: a no está en b c, y el único abierto que contiene a b c es X. Y no es T cero: b y c no se distinguen.

**[14:22]** La segunda, vacío, a, a b, X: es T cero, porque a se distingue con a, y b de c con a b. Cerrados: vacío, c, b c, X; todos los no vacíos contienen a c, así que es normal. No es regular: a no está en b c, pero el único abierto que contiene a b c es X.

**[14:46]** La tercera, la partición vacío, a, b c, X: es regular y normal, porque los abiertos son también cerrados. No es T cero: b y c no se distinguen.

**[15:02]** Todo esto se comprobó exhaustivamente con el programa verificar talleres de la guía: de las veintinueve, veintiuna son normales y no regulares.

## 14. : Hausdorff y no regular

**[15:14]** La topología K en R tiene por base los intervalos abiertos y los intervalos abiertos menos K, donde K es el conjunto de los uno sobre n. Es de Hausdorff, porque es más fina que la usual. Pero no es regular.

**[15:32]** Paso uno: K es cerrado, porque su complemento es unión de básicos. Paso dos: cero no está en K; supongamos abiertos disjuntos U que contiene a K y V que contiene a cero.

**[15:48]** Paso tres: V contiene un básico con cero, que contiene a, b menos K, con a negativo y b positivo. Paso cuatro: elegimos n con uno sobre n menor que b. Como uno sobre n está en U, hay un intervalo c d alrededor de uno sobre n dentro de U.

**[16:09]** Paso cinco: la intersección de c d con a b es un intervalo abierto que contiene a uno sobre n, y contiene puntos z fuera de K, porque K no contiene intervalos. Paso seis: z está en U y en V: contradicción.

## 15. Espacios normales: caracterización y métricos

**[16:28]** Proposición: X es normal si y solo si para todo cerrado A y todo abierto U que lo contiene hay un abierto V con A en V y la clausura de V en U. La prueba es la misma que en el caso regular, cambiando el punto por el cerrado.

**[16:46]** Teorema: tres familias de espacios normales. a, todo métrico es T cuatro. b, todo compacto de Hausdorff es T cuatro. c, todo regular de Lindelöf es normal; en particular todo regular segundo numerable.

**[17:06]** Prueba de a. Sean A y B cerrados disjuntos. U es el conjunto de puntos más cerca de A que de B, y V el de los más cerca de B. Son abiertos, por ser preimágenes por la función continua d A menos d B; disjuntos; y A está en U porque la distancia de a a B es positiva, al ser B cerrado y a fuera de B.

## 16. Compactos de Hausdorff y regulares de Lindelöf

**[17:30]** Prueba de b. Sean A y B cerrados disjuntos de un compacto de Hausdorff; son compactos. Para cada a en A hay abiertos disjuntos U sub a con a, y V sub a que contiene a B. Finitos U sub a cubren A; la intersección de los V correspondientes es un abierto que contiene a B, disjunto de la unión.

**[17:53]** Prueba de c, con un truco. Por regularidad, cada a en A tiene un abierto U con clausura disjunta de B, y cada b en B uno V con clausura disjunta de A. Por Lindelöf, bastan numerables: U n y V n.

**[18:11]** El truco de quitar lo anterior: U n prima es U n menos las clausuras de V uno hasta V n, y V n prima es V n menos las clausuras de U uno hasta U n. Son abiertos. Su unión U prima contiene a A, y V prima contiene a B.

**[18:29]** Finalmente, si x estuviera en U j prima y en V k prima con j menor o igual que k, x estaría en U j, pero V k prima excluye la clausura de U j. El caso k menor o igual que j es simétrico. Así U prima y V prima son disjuntos.

## 17. La recta de Sorgenfrey es normal

**[18:50]** Proposición: la recta de Sorgenfrey es normal. Es T uno, por ser más fina que la usual. Sean A y B cerrados disjuntos. Para cada a en A hay x sub a mayor que a con el intervalo a, x sub a disjunto de B; igual para cada b en B.

**[19:11]** Si un intervalo de A cortara a uno de B y, por ejemplo, a fuera menor que b, entonces b estaría en a, x sub a, que no corta a B. Contradicción. El caso b menor que a es simétrico. Así U y V son disjuntos.

## 18. El lema de Jones (1937)

**[19:30]** Lema de Jones. Si X es separable y normal, y D es cerrado y discreto, entonces dos elevado al cardinal de D es menor o igual que dos elevado a alef cero.

**[19:43]** Paso uno: sea S denso numerable. Todo subconjunto E de D es cerrado en X, porque D es discreto y cerrado. Paso dos: por normalidad, hay abiertos disjuntos U sub E que contiene a E y V sub E que contiene a D menos E. Paso tres: definimos Phi de E como U sub E intersecado con S.

**[20:07]** Paso cuatro: si E es distinto de E prima, sea p en E y no en E prima. Entonces p está en U sub E y en V sub E prima, abierto no vacío. Paso cinco: ese abierto contiene un punto s de S; como V sub E prima es disjunto de U sub E prima, s no está en U sub E prima: s está en Phi de E y no en Phi de E prima.

**[20:34]** Paso seis: Phi es inyectiva de partes de D en partes de S, así que dos a la D es menor o igual que dos a la S, que es dos a la alef cero.

## 19. El plano de Sorgenfrey no es normal

**[20:46]** Teorema. El plano de Sorgenfrey es T tres, de hecho T tres y medio, pero no es normal. Es regular por ser producto de regulares, y T uno por ser producto de T uno. Es separable, y la antidiagonal L es cerrada, discreta y de cardinal el continuo.

**[21:09]** Si fuera normal, el lema de Jones daría dos a la c menor o igual que dos a la alef cero, que es c. Pero el teorema de Cantor dice que dos a la c es mayor que c. Contradicción.

**[21:23]** Observación: la prueba no exhibe dos cerrados concretos que no se puedan separar: cuenta. Hay demasiados pares de cerrados para tan pocos abiertos distintos sobre el denso. Es un argumento de cardinalidad en la tradición de Cantor.

## 20. Lema de Urysohn: enunciado y paso 1

**[21:42]** Lema de Urysohn. Si X es normal y A y B son cerrados disjuntos, existe una función continua f de X en cero uno con f igual a cero en A y uno en B.

**[21:55]** Sea D el conjunto de los racionales diádicos k sobre dos a la n del intervalo cero uno. Paso uno: construimos abiertos U sub r, para r diádico, con A dentro de U cero, U uno igual al complemento de B, y si p es menor que q, la clausura de U sub p dentro de U sub q.

**[22:17]** U uno es el complemento de B, un abierto que contiene a A. Elegimos U cero con A dentro, y su clausura dentro de U uno, por la caracterización de normalidad.

**[22:31]** Supongamos definidos los U r para denominador dos a la n. Cada nuevo r, dos k más uno sobre dos a la n más uno, está entre dos consecutivos p y q, con la clausura de U p dentro de U q. Elegimos U r con la clausura de U p dentro de U r y la clausura de U r dentro de U q.

## 21. Lema de Urysohn: la función

**[22:53]** La figura muestra la familia: abiertos encajados entre A y el complemento de B, como curvas de nivel. f de x será el primer nivel r en el que x entra.

**[23:07]** Paso dos: f de x es el ínfimo de los diádicos r con x en U sub r. Vale entre cero y uno; vale cero en A, porque A está en U cero; y uno en B, porque B no corta a ningún U r con r menor o igual que uno.

**[23:25]** Paso tres, dos desigualdades. Uno: si x está en la clausura de U r, f de x es menor o igual que r, porque x está en todos los U s con s mayor que r. Dos: si x no está en U r, f de x es mayor o igual que r, porque los U s con s menor o igual que r están dentro de U r.

## 22. Lema de Urysohn: continuidad

**[23:50]** Paso cuatro, continuidad. Sea x cero y un intervalo c d alrededor de f de x cero. Elegimos diádicos p y q con c menor que p menor que f de x cero menor que q menor que d. Sea W igual a U q menos la clausura de U p.

**[24:09]** x cero está en U q y no en la clausura de U p, por los contrarrecíprocos de las dos desigualdades. Así x cero está en W, que es abierto.

**[24:22]** Si x está en W: x está en U q, luego en su clausura, y f de x es menor o igual que q, menor que d. Y x no está en la clausura de U p, luego tampoco en U p, y f de x es mayor o igual que p, mayor que c.

**[24:41]** En un métrico, la función de Urysohn es explícita: f de x es la distancia a A sobre la suma de las distancias a A y a B. Y el recíproco vale: si existe tal f, las preimágenes de cero a un medio y de un medio a uno separan. Así, el lema de Urysohn caracteriza los espacios normales.

## 23. La jerarquía

**[25:04]** Corolario: T cuatro implica T tres y medio, que implica T tres, que implica T dos, que implica T uno, que implica T cero. T cuatro implica T tres y medio: en un T uno, x es cerrado; se aplica Urysohn a x y F.

**[25:24]** T tres y medio implica T tres: si f de x es cero y f vale uno en F, las preimágenes de cero a un medio y de un medio a uno separan. T tres implica T dos: se separa x del cerrado y. Y T dos implica T uno implica T cero son inmediatas.

**[25:46]** Ninguna se invierte. T cero no T uno: Sierpiński. T uno no T dos: la cofinita y la recta con dos orígenes. T dos no T tres: R K. T tres y medio no T cuatro: el plano de Sorgenfrey. Y T tres no T tres y medio existe, con ejemplos delicados que no incluimos.

## 24. Teorema de extensión de Tietze

**[26:11]** Teorema de Tietze. Si X es normal, A es cerrado y f de A en menos uno uno es continua, existe F en todo X, continua, con F igual a f en A. Lo mismo con R en lugar de menos uno uno.

**[26:28]** Lema de aproximación. Si g de A en menos r, r es continua, hay h en X con valores entre menos r tercios y r tercios, con g menos h menor o igual que dos r tercios en A. Se aplica Urysohn a los cerrados donde g es menor que menos r tercios y mayor que r tercios.

**[26:51]** Iteración. Con f y r uno, h uno. Con f menos h uno y dos tercios, h dos. Inductivamente, h n está acotada por un tercio de dos tercios a la n menos uno, y f menos la suma de los h k es menor que dos tercios a la n.

**[27:12]** La serie de los h k converge uniformemente por el criterio M de Weierstrass, y su suma F es continua. Además F está acotada por la serie geométrica, que suma uno, y F es f en A.

**[27:28]** La hipótesis A cerrado es necesaria: seno de uno sobre x en el intervalo de cero a uno, abierto en cero, no se extiende continuamente a cero uno.

## 25. Metrización de Urysohn

**[27:41]** Teorema de metrización de Urysohn, que enunciamos sin demostración completa: todo espacio T tres segundo numerable es metrizable. La idea: es normal por ser regular de Lindelöf; con Urysohn se construye una sucesión de funciones que separan puntos de cerrados, y la función que manda x en la sucesión de valores es un homeomorfismo sobre un subespacio del cubo de Hilbert, que es metrizable.

**[28:13]** La hipótesis T uno no se puede quitar: un indiscreto de dos puntos es regular y segundo numerable, pero no es metrizable. Para segundo numerables: metrizable si y solo si T tres. Y la recta de Sorgenfrey, normal pero no metrizable, no contradice el teorema, porque no es segundo numerable.

**[28:38]** En particular, todo compacto de Hausdorff segundo numerable es metrizable: el conjunto de Cantor, el toro, la esfera de Riemann.

## 26. Tabla final

**[28:50]** La tabla final. El indiscreto y la partición son regulares y normales, sin T cero. Sierpiński es T cero y normal, no regular. La cofinita infinita y la recta con dos orígenes son T uno y no T dos.

**[29:09]** R K es Hausdorff y no regular. El plano de Sorgenfrey es T tres y medio y no normal. Y la recta de Sorgenfrey, los métricos, los compactos de Hausdorff y el conjunto de Cantor lo cumplen todo.

**[29:26]** Justificación de las columnas de regular y normal para los T uno que no son T tres: si fueran regulares serían T tres, y si fueran normales serían T cuatro, luego T tres y T dos. Y sobre herencia: T cero hasta T tres y medio pasan a subespacios y a productos arbitrarios; T cuatro no pasa a productos ni a subespacios en general, aunque sí a subespacios cerrados.

## 27. Prácticas propuestas

**[29:56]** Prácticas propuestas. Uno: X es T cero si y solo si puntos distintos tienen clausuras distintas; halle las topologías T cero en dos puntos. Dos: el conjunto de puntos fijos de una continua en un Hausdorff es cerrado. Tres: todo cerrado de un normal es normal.

**[30:20]** Cuatro, al estilo del taller: clasifique vacío, a, X; vacío, a, a b, X; y vacío, a, b c, X en a b c. Cinco: en un normal, cerrados disjuntos tienen entornos de clausuras disjuntas.

## 28. Prácticas propuestas (continuación)

**[30:40]** Seis: la recta de Sorgenfrey es de Tychonoff, de dos maneras. Siete: todo localmente compacto de Hausdorff es de Tychonoff. Ocho: en R K, uno sobre n no converge a cero. Nueve: los racionales y los irracionales de la antidiagonal son cerrados disjuntos del plano de Sorgenfrey. Diez: la versión real de Tietze.

## 29. Resumen

**[31:08]** Resumen. Los axiomas de separación miden qué se puede separar con abiertos: puntos, en T cero, T uno y T dos; un punto y un cerrado, en regular, T tres y T tres y medio; o dos cerrados, en normal y T cuatro. Sin T uno la escala se rompe: hay normales no regulares y regulares no T uno. En espacios finitos, T uno es discreto y regular es partición.

**[31:40]** El axioma D de Hausdorff es T dos y garantiza límites únicos. Los métricos, los compactos de Hausdorff y los regulares de Lindelöf son normales. Ninguna implicación se invierte. El lema de Urysohn convierte la separación por abiertos en separación por funciones, y da Tietze y la metrización. En los próximos cuatro videos resolvemos, paso a paso, todos los ejercicios de los dos talleres.

*Duración total: 32 min 13 s.*
