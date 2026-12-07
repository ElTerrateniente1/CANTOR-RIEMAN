# Solucionario. Taller de axiomas de separación y recíprocos de la escala T0–T5

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Solucionario del taller de axiomas de separación. En la primera parte resolvemos los siete ejercicios del taller, uno por uno, con demostración paso a paso o con contraejemplo. En la segunda parte subimos por la escala de separación, de T cero a T cinco, y mostramos que ninguna implicación se invierte: T cero no implica T uno, T uno no implica T dos, T dos no implica T tres, T tres no implica T cuatro, y T cuatro no implica T cinco. Un contraejemplo para cada recíproco.

## 2. Plan del video

**[00:40]** El plan. Primera parte: el enunciado, el convenio sobre regular y normal, dos lemas que usaremos todo el tiempo, y los siete ejercicios. Terminamos la primera parte con la tabla de respuestas según tres convenios distintos.

**[01:00]** Segunda parte: definimos T cinco, probamos que cada axioma implica al anterior, y damos un contraejemplo para cada recíproco: el espacio de Sierpiński, la topología cofinita, la K topología, el plano de Sorgenfrey y la plancha de Tychonoff. Los dos últimos son los más profundos: uno usa un argumento de cardinalidad al estilo de Cantor, y el otro usa ordinales.

## 3. El enunciado

**[01:31]** El enunciado. Sea tau una topología sobre un conjunto X no vacío. Si la implicación se verifica, presente una demostración; si no, un contraejemplo. Uno: T cero implica T uno. Dos: si tau es tau sub X, el espacio es T uno. Tres: normal implica regular. Cuatro: si A y B son disjuntos, la familia X, vacío, A, B es una topología.

**[02:04]** Cinco: T cuatro implica T tres. Seis: T dos implica T tres. Siete: regular implica T uno.

## 4. Definiciones y convenio

**[02:16]** Las definiciones. T cero: para dos puntos distintos hay un abierto que contiene a uno y no al otro. T uno: hay un abierto que contiene a x y no a y, y otro que contiene a y y no a x. T dos, o Hausdorff: hay abiertos disjuntos alrededor de cada punto. Regular: un punto y un cerrado que no lo contiene se separan con abiertos disjuntos. Normal: dos cerrados disjuntos se separan con abiertos disjuntos.

**[02:50]** El convenio: regular y normal no incluyen T uno. T tres es regular más T uno, y T cuatro es normal más T uno. Es el convenio de Willard y de Lipschutz, y el único con el que tiene sentido que el taller pregunte por separado normal implica regular, T cuatro implica T tres, y regular implica T uno. Al final de la primera parte veremos qué cambia con otros convenios.

## 5. Dos lemas que usaremos todo el tiempo

**[03:21]** Primer lema: un espacio es T uno si y solo si todo singulete es cerrado. Ida: para cada y distinto de x hay un abierto U sub y que contiene a y y no a x; la unión de todos ellos es el complemento de x, que entonces es abierto. Vuelta: si los singuletes son cerrados, el complemento de y es un abierto que contiene a x y no a y.

**[03:48]** Segundo lema: un espacio finito T uno es discreto. Todo subconjunto es una unión finita de puntos, y los puntos son cerrados, así que todo subconjunto es cerrado; aplicándolo al complemento, todo subconjunto es abierto. Consecuencia importante: en un espacio finito, T uno ya da todos los demás axiomas, porque en la discreta cualquier par de conjuntos disjuntos se separa a sí mismo.

## 6. Ejercicio 1: T₀ ⇒ T₁ es falso

**[04:22]** Ejercicio uno: falso. Contraejemplo: el espacio de Sierpiński. Dos puntos, a y b, con los abiertos vacío, a, y X. Es topología: la unión de a con X es X, y su intersección es a.

**[04:40]** Es T cero: el abierto a contiene a a y no a b.

**[04:45]** No es T uno: haría falta un abierto que contenga a b y no a a, y el único abierto que contiene a b es X. Dicho con el lema uno: el singulete a no es cerrado, porque su complemento, b, no es abierto. En cambio, b sí es cerrado, porque su complemento a es abierto.

**[05:08]** Respuesta: falso. T cero separa en una dirección; T uno, en las dos. El recíproco sí es cierto: T uno implica T cero. En tres puntos hay diecinueve topologías T cero, y dieciocho no son T uno.

## 7. Ejercicio 2: τ=τ_X ⇒ T₁

**[05:27]** Ejercicio dos. El taller no define tau sub X. La lectura más razonable es la topología discreta, la de todos los subconjuntos. Con ella es verdadero. Sean x distinto de y. El singulete x es abierto, contiene a x y no a y; y el singulete y, al revés. Es T uno. De hecho es T cuatro: dos cerrados disjuntos son abiertos y se separan a sí mismos.

**[05:58]** Otras lecturas. Si tau sub X fuera la cofinita, también sería verdadero: el complemento de y es abierto, porque su complemento es finito, y contiene a x pero no a y. Si fuera la indiscreta, sería falso con dos o más puntos: el único abierto que contiene a x es X. Y con la topología del punto particular p, también falso: todo abierto no vacío contiene a p.

## 8. Ejercicio 3: normal ⇒ regular es falso

**[06:29]** Ejercicio tres: falso. De nuevo Sierpiński. Sus cerrados son X, b, que es el complemento de a, y vacío.

**[06:41]** Es normal: en todo par de cerrados disjuntos, uno de ellos es vacío, porque b y X se cortan. Y un par formado por un cerrado F y el vacío se separa con X y vacío, que son abiertos disjuntos.

**[06:59]** No es regular: el punto a no está en el cerrado b. Todo abierto que contenga a b es X, que contiene a a. No hay abiertos disjuntos que separen a de b.

**[07:10]** Por qué falla: la normalidad separa cerrados, y para separar el punto a habría que usarlo como cerrado, lo que exige T uno. Con T uno sí funciona: es el ejercicio cinco. Por computadora: de las veintinueve topologías de tres puntos, veintiuna son normales sin ser regulares.

## 9. Ejercicio 4: A ∩ B=∅ ⇒ {X,∅,A,B} es topología

**[07:34]** Ejercicio cuatro: falso. Contraejemplo: X igual a uno, dos, tres; A igual a uno; B igual a dos. Son disjuntos, pero su unión, uno dos, no está en la familia: falla el axioma de las uniones. Hacen falta tres puntos: con dos, esa familia es la discreta.

**[08:00]** El criterio exacto. Si A y B son disjuntos, la familia es topología si y solo si la unión de A y B es X, o A es vacío, o B es vacío. Ida: la unión A unión B tiene que estar en la familia; si es X, listo; si es A, entonces B está contenido en A y es disjunto de A, luego vacío; si es B, A es vacío. Vuelta: las uniones e intersecciones con vacío y con X son triviales, A intersección B es vacío, y A unión B es X, A o B.

## 10. Ejercicio 5: T₄ ⇒ T₃ es verdadero

**[08:37]** Ejercicio cinco: verdadero. Sea X un espacio T cuatro: normal y T uno. Ya es T uno; falta ver que es regular. Sean F un cerrado y x un punto fuera de F.

**[08:53]** El paso clave: como X es T uno, el singulete x es cerrado, por el lema uno. Y es disjunto de F.

**[09:04]** La normalidad, aplicada a los cerrados disjuntos x y F, da abiertos disjuntos U que contiene a x, y V que contiene a F. Eso es la regularidad. Con T uno, X es T tres.

**[09:20]** Respuesta: verdadero. Toda la prueba descansa en el paso tres: sin T uno el punto no es un cerrado, y la normalidad no se puede aplicar. Es exactamente lo que falla en el ejercicio tres.

## 11. Ejercicio 6: T₂ ⇒ T₃ es falso; la K-topología

**[09:37]** Ejercicio seis: falso, pero el contraejemplo tiene que ser infinito: un finito T dos es T uno, luego discreto por el lema dos, y la discreta es T tres. Tampoco sirve un métrico, porque los métricos son T cuatro.

**[09:57]** El contraejemplo: la K topología de los reales. K es el conjunto de los números uno sobre n. La base está formada por los intervalos a b y por los intervalos a b menos K: a los abiertos usuales se añaden los intervalos agujereados en los puntos de K.

**[10:18]** R K es Hausdorff: todo intervalo es básico, así que su topología es más fina que la usual. Si x es menor que y, con r igual a la mitad de la distancia, los intervalos de radio r alrededor de x y de y son abiertos disjuntos.

## 12. Ejercicio 6: ℝ_K no es regular

**[10:38]** R K no es regular. Primero, K es cerrado: si z no está en K, el básico z menos uno, z más uno, menos K, contiene a z y no corta a K. Cero no está en K. Supongamos abiertos disjuntos U que contiene a cero y V que contiene a K.

**[10:58]** U contiene un básico que contiene a cero; sea cual sea su tipo, contiene un conjunto a b menos K, con a menor que cero menor que b. Tomamos n con uno sobre n menor que b. Como uno sobre n está en V, hay un básico dentro de V que lo contiene, y tiene que ser un intervalo c d, porque los agujereados no contienen a uno sobre n.

**[11:24]** La intersección de a b con c d es un intervalo abierto que contiene a uno sobre n; contiene un irracional z, que no está en K porque K está formado por racionales. Entonces z está en a b menos K, dentro de U, y en c d, dentro de V. U y V se cortan: contradicción. Cero y K no se pueden separar: R K no es regular, luego no es T tres.

## 13. Ejercicio 7: regular ⇒ T₁ es falso

**[11:54]** Ejercicio siete: falso. Contraejemplo: el espacio indiscreto de dos puntos, con abiertos vacío y X. Sus cerrados son vacío y X. Si un punto no está en un cerrado F, F es vacío, y X y vacío lo separan: es regular. Pero no es T uno: el único abierto que contiene a a es X, que contiene a b.

**[12:20]** Otro contraejemplo, con tres puntos: la topología de partición vacío, a, b c, X. Todo abierto es cerrado, los dos bloques separan cualquier punto de cualquier cerrado que no lo contenga, y no es T uno porque todo abierto que contiene a b contiene a c.

**[12:41]** Lo que sí es cierto: regular más T cero implica T dos. Dados x distinto de y, T cero da un abierto U que contiene a uno, digamos x, y no al otro. Entonces y está en el cerrado complemento de U, que no contiene a x, y la regularidad los separa. Por eso los dos contraejemplos fallan ya en T cero.

## 14. Tabla de respuestas según el convenio

**[13:07]** La tabla de respuestas. Con el convenio del taller: uno falso, dos verdadero con la discreta, tres falso, cuatro falso, cinco verdadero, seis falso y siete falso.

**[13:24]** Con otros convenios. En Munkres, regular y normal ya incluyen que los puntos sean cerrados: tres y siete pasan a ser verdaderos. En el libro de Steen y Seebach los nombres se invierten: T tres y T cuatro son las separaciones sin T uno, y regular y normal las añaden; entonces tres y siete son verdaderos, y cinco es falso, por Sierpiński. Un aviso honesto: esta descripción de Steen y Seebach viene de fuentes secundarias; no pude consultar el libro.

## 15. Segunda parte: la escala hasta T₅

**[14:01]** Segunda parte: la escala de separación. Añadimos un peldaño más, T cinco. Dos conjuntos A y B están separados si la clausura de cada uno no corta al otro. Un espacio es completamente normal si dos conjuntos separados cualesquiera tienen abiertos disjuntos que los contienen. T cinco es completamente normal más T uno.

**[14:29]** Dos observaciones. Primera: dos cerrados disjuntos siempre están separados, porque cada uno es su propia clausura; por eso completamente normal es más fuerte que normal. Segunda: un resultado clásico dice que completamente normal equivale a hereditariamente normal, es decir, a que todo subespacio sea normal. El taller no menciona T cinco; usamos el convenio más extendido.

## 16. Cada axioma implica al anterior

**[15:02]** Cada axioma implica al anterior. T cinco implica T cuatro: dos cerrados disjuntos están separados, y la normalidad completa los separa. T cuatro implica T tres: es el ejercicio cinco.

**[15:20]** T tres implica T dos: si x es distinto de y, el singulete y es cerrado y no contiene a x; la regularidad los separa. T dos implica T uno: si U contiene a x, V contiene a y y son disjuntos, entonces y no está en U y x no está en V. T uno implica T cero: basta uno de los dos abiertos.

**[15:46]** Ahora la pregunta del video: ¿se invierte alguna flecha? Ninguna. Y un dato orienta la búsqueda: a partir de T uno, ningún espacio finito sirve como contraejemplo, porque un finito T uno es discreto, y la discreta cumple todo. Los contraejemplos tienen que ser infinitos, y los dos últimos, incluso no numerables.

## 17. Los cinco recíprocos falsos

**[16:14]** El mapa de esta segunda parte. T cero no implica T uno: Sierpiński. T uno no implica T dos: la topología cofinita en un conjunto infinito. T dos no implica T tres: la K topología.

**[16:33]** T tres no implica T cuatro: el plano de Sorgenfrey. Y T cuatro no implica T cinco: la plancha de Tychonoff. Los tres primeros ya los conocemos; los vemos rápido y dedicamos más tiempo a los dos últimos.

## 18. T₀ ⇏ T₁ y T₂ ⇏ T₃: ya los vimos

**[16:51]** T cero no implica T uno: es el ejercicio uno. En Sierpiński, el abierto a distingue a a de b, pero ningún abierto contiene a b sin contener a a. Es el único de los cinco contraejemplos que puede ser finito.

**[17:09]** T dos no implica T tres: es el ejercicio seis. La K topología es Hausdorff, por ser más fina que la usual, y no es regular, porque no separa el punto cero del cerrado K. Falta el caso intermedio, T uno no implica T dos, que vemos ahora.

## 19. T₁ ⇏ T₂: la topología cofinita

**[17:30]** T uno no implica T dos. Contraejemplo: los naturales, o cualquier conjunto infinito, con la topología cofinita: los abiertos son el vacío y los conjuntos de complemento finito.

**[17:47]** Es T uno: si x es distinto de y, el complemento de y es abierto, porque su complemento es el finito y; contiene a x y no a y.

**[17:58]** No es T dos. Sean U y V abiertos no vacíos. Sus complementos son finitos, así que el complemento de U intersección V, que es la unión de los dos complementos, también es finito. Como X es infinito, U intersección V no es vacío: de hecho es infinito. Dos abiertos no vacíos siempre se cortan, y ningún par de puntos se separa.

**[18:28]** Fíjese en que la infinitud es esencial: en un conjunto finito, la cofinita es la discreta, que es T dos. Otro contraejemplo clásico es la recta con dos orígenes.

## 20. T₃ ⇏ T₄: el plano de Sorgenfrey es T₃

**[18:43]** T tres no implica T cuatro. Contraejemplo: el plano de Sorgenfrey. La recta de Sorgenfrey es la recta real con la topología generada por los intervalos semiabiertos a, b, cerrado a la izquierda. El plano de Sorgenfrey es el producto de dos copias; su base son los rectángulos semiabiertos.

**[19:08]** Es T uno: la topología de S es más fina que la usual del plano, porque dentro de cada bola cabe un rectángulo semiabierto alrededor de cada punto; los puntos, cerrados en el plano usual, son cerrados en S. Y cada rectángulo básico es a la vez abierto y cerrado: su complemento es una unión de franjas abiertas.

**[19:34]** Regular: si un punto p no está en un cerrado F, hay un rectángulo básico R con p en R, contenido en el complemento de F. Entonces R y su complemento son abiertos disjuntos, uno con p y otro con F. Así S es regular, y con T uno, es T tres.

## 21. El plano de Sorgenfrey: la antidiagonal

**[19:56]** Ahora la pieza que impide la normalidad: la antidiagonal L, los puntos de la forma x, menos x. Es cerrada en el plano usual, por ser el conjunto de ceros de la función continua x más y; y como S es más fina, también es cerrada en S.

**[20:16]** Cada punto p de L, de la forma a, menos a, tiene un rectángulo básico R sub p que solo toca a L en p. Si un punto x, menos x, está en ese rectángulo, entonces a es menor o igual que x, y menos a es menor o igual que menos x, así que x es igual a a. En el dibujo: el rectángulo sale hacia arriba y a la derecha de p, y la antidiagonal baja.

**[20:46]** Consecuencia: todo subconjunto E de L es cerrado en S. Su complemento es la unión del complemento de L con los rectángulos R sub p de los puntos de L que no están en E. Además, los puntos de coordenadas racionales forman un conjunto denso y numerable.

## 22. El plano de Sorgenfrey no es normal: un argumento de Cantor

**[21:06]** Supongamos que S es normal. Para cada subconjunto E de L, los cerrados E y L menos E son disjuntos; la normalidad da abiertos disjuntos U sub E y V sub E. Definimos fi de E como la intersección de U sub E con el denso D: un subconjunto de D.

**[21:27]** Fi es inyectiva. Si E es distinto de E prima, tomemos p en E y no en E prima. Entonces p está en U sub E y en V sub E prima, que es un abierto no vacío; contiene un punto s del denso. Ese s está en fi de E, y no está en fi de E prima, porque V sub E prima es disjunto de U sub E prima.

**[21:52]** Fi va de las partes de L, que tiene la potencia del continuo, en las partes de D, que es numerable. Inyectiva significa que dos elevado al continuo es menor o igual que dos elevado a alef cero, que es el continuo. Pero el teorema de Cantor dice que dos elevado al continuo es estrictamente mayor que el continuo. Contradicción: S no es normal, y no es T cuatro.

**[22:21]** La prueba no señala dos cerrados concretos: cuenta. Hay demasiados pares de cerrados para tan pocas huellas sobre un denso numerable. Es el lema de Jones, de mil novecientos treinta y siete, y es Cantor en estado puro. De paso: la recta de Sorgenfrey sí es normal, así que el producto de dos espacios T cuatro puede no ser T cuatro.

## 23. T₄ ⇏ T₅: lo que usamos de los ordinales

**[22:49]** El último recíproco, T cuatro no implica T cinco, usa ordinales. Omega es el conjunto de los naturales, y cero coma omega cerrado es cero, uno, dos, etcétera, más un punto final omega. Omega uno es el primer ordinal no numerable: el intervalo cero, omega uno cerrado, es un conjunto bien ordenado no numerable, con máximo omega uno, en el que cada elemento anterior a omega uno tiene solo una cantidad numerable de predecesores. Ambos llevan la topología del orden.

**[23:29]** Cuatro propiedades, que admitimos. Uno: todo subconjunto numerable de los ordinales menores que omega uno tiene supremo menor que omega uno, porque una unión numerable de numerables es numerable. Dos: cada sucesor alfa más uno es un punto aislado, y cada natural n es aislado en cero, omega. Tres: los entornos de omega uno son los intervalos alfa, omega uno; los de omega, los intervalos m, omega. Cuatro: ambos espacios son compactos y de Hausdorff.

## 24. La plancha de Tychonoff es T₄

**[24:09]** La plancha de Tychonoff es el producto de cero, omega uno cerrado, por cero, omega cerrado. Es producto de dos compactos de Hausdorff, así que es compacta y de Hausdorff; y todo compacto de Hausdorff es normal. Es T cuatro.

**[24:29]** Ahora dos lados de la plancha sin la esquina. A es el lado derecho: omega uno por los naturales. B es el lado superior: los ordinales menores que omega uno, por omega. Son disjuntos. Y están separados: la clausura de A está dentro del lado derecho completo, que es cerrado y no toca a B; y la clausura de B está dentro del lado superior completo, que no toca a A. Las clausuras solo pueden añadir la esquina.

## 25. La plancha de Tychonoff no es T₅

**[25:03]** Supongamos abiertos disjuntos U que contiene a A y V que contiene a B. Para cada natural n, el punto omega uno, n, está en U, así que hay un alfa sub n menor que omega uno tal que el segmento horizontal de alfa sub n a omega uno, a altura n, está dentro de U.

**[25:24]** Aquí entra la propiedad clave de omega uno: el supremo alfa de los alfa sub n, que son numerables, sigue siendo menor que omega uno. Y su sucesor beta también. El punto beta, omega está en B, luego en V; como beta es aislado, hay un m tal que la columna de beta, de m a omega, está dentro de V.

**[25:50]** Y ahora el choque. El punto beta, m más uno, está en V, por la columna. Y está en U, porque beta es mayor que alfa, que es mayor o igual que alfa sub m más uno, así que está en el segmento horizontal de la fila m más uno. U y V se cortan: contradicción. A y B están separados, pero no se pueden separar con abiertos: la plancha no es completamente normal, y no es T cinco.

**[26:23]** Una lectura más: si quitamos la esquina, A y B pasan a ser cerrados de la plancha reducida, y la misma prueba muestra que no se separan. La plancha reducida es un subespacio no normal de un espacio normal: la normalidad no se hereda, y por eso T cinco, que es la normalidad hereditaria, es estrictamente más fuerte que T cuatro.

## 26. Resumen de la escala

**[26:50]** El resumen de la escala. Las flechas verdes, de T cinco a T cero, son ciertas. Ninguna flecha roja, en sentido contrario, lo es: la plancha de Tychonoff, el plano de Sorgenfrey, la K topología, la cofinita infinita y Sierpiński son los contraejemplos.

**[27:13]** Lo que enseña cada uno. Sierpiński: separar en una dirección no es separar en las dos. La cofinita: separar puntos no da abiertos disjuntos. La K topología: Hausdorff no basta para separar un punto de un cerrado. Sorgenfrey: separar puntos de cerrados no basta para separar cerrados, y se prueba contando. Tychonoff: incluso un compacto T cuatro puede no separar conjuntos separados.

## 27. Resumen

**[27:47]** Resumen final. Del taller: dos implicaciones verdaderas, tau sub X discreta implica T uno, y T cuatro implica T tres; cinco falsas, con contraejemplos mínimos, salvo la K topología. Las respuestas tres, cinco y siete dependen del convenio: declárelo siempre.

**[28:13]** De la escala: T cinco implica T cuatro, que implica T tres, que implica T dos, que implica T uno, que implica T cero, y ningún recíproco es cierto. Solo el primero admite un contraejemplo finito; a partir de T uno, los finitos son discretos y cumplen todo. El PDF del solucionario tiene todas las demostraciones, paso a paso. Gracias por acompañarnos.

*Duración total: 28 min 45 s.*
