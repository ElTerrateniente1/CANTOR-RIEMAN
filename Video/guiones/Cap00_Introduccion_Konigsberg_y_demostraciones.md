# Capítulo 0. Introducción: de Königsberg a Hausdorff y el arte de demostrar

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Bienvenidos a la guía en video de topología general. Este es el capítulo cero: una introducción que hace dos cosas. Primero, sitúa la topología en su historia, desde los puentes de Königsberg hasta la definición de espacio topológico de Hausdorff. Segundo, repasa el lenguaje lógico y los métodos de demostración que usaremos en todo el curso. Terminaremos resolviendo con rigor el problema de Euler.

## 2. Plan del video

**[00:33]** Este es el plan. Empezamos con un mapa histórico en cinco hitos y con la pregunta de qué estudia la topología.

**[00:43]** Después repasamos el lenguaje lógico: conectivos, tablas de verdad, cuantificadores y, sobre todo, cómo se niega una frase con varios cuantificadores.

**[00:57]** Luego presentamos un sistema de deducción natural y los métodos de demostración: directa, doble inclusión, contrarrecíproco, reducción al absurdo e inducción. Cada uno con un ejemplo completo en formato deductivo.

**[01:16]** Y por último, el problema de los puentes de Königsberg: el modelo como multigrafo, el lema de los apretones de manos, el teorema de Euler y la solución.

## 3. Cinco hitos

**[01:30]** La historia que acompaña a esta guía se resume en cinco hitos. Uno: Euler, en 1736, resuelve el problema de los puentes de Königsberg atendiendo solo a qué regiones conecta cada puente. Dos: Cauchy y Weierstrass, entre 1821 y 1872, dan rigor al análisis, es decir, precisan qué significa acercarse a un punto.

**[02:01]** Tres: Riemann y Cantor, entre 1851 y 1883, se preguntan cómo es el espacio en el que uno se acerca. Riemann piensa en la forma de las superficies; Cantor, en la textura de los conjuntos de puntos. Cuatro: Fréchet, en 1906, define los espacios métricos abstractos. Cinco: Hausdorff, en 1914, define los espacios topológicos mediante entornos.

**[02:38]** La guía recorre estos hitos en orden lógico, no cronológico. Primero las herramientas, conjuntos y métricas. Luego la abstracción de Hausdorff. Y sobre ella, las nociones de Cantor y Riemann convertidas en teoremas. La parte final resuelve los talleres del curso.

## 4. ¿Qué estudia la topología?

**[03:02]** La geometría euclídea estudia lo que se conserva por movimientos rígidos: longitudes, ángulos, áreas. La topología estudia lo que se conserva por deformaciones continuas con inversa continua, llamadas homeomorfismos. Por ejemplo, una circunferencia y un cuadrado son topológicamente iguales: se puede deformar una en el otro sin romper ni pegar.

**[03:32]** En cambio, una circunferencia y un segmento no son homeomorfos. Una forma de verlo, que demostraremos en el capítulo de conexión: si a un segmento se le quita un punto interior, queda partido en dos piezas; a una circunferencia se le quita cualquier punto y sigue en una pieza.

**[03:55]** Las propiedades que sobreviven a toda deformación de ese tipo se llaman invariantes topológicos. En el curso veremos varios: el número de piezas, que es la conexión; la compacidad, que generaliza ser cerrado y acotado; las propiedades de numerabilidad; y la capacidad de separar puntos con abiertos, que son los axiomas de separación, el punto de llegada del curso.

## 5. Conectivos y tablas de verdad

**[04:26]** Pasamos al lenguaje lógico. Si P y Q son proposiciones, tenemos la negación, no P; la conjunción, P y Q; la disyunción, P o Q, que es inclusiva; la implicación, si P entonces Q; y la doble implicación, P si y solo si Q.

**[04:48]** Fíjese en la columna de la implicación: es falsa en un único caso, cuando P es verdadera y Q es falsa. Si P es falsa, la implicación es verdadera, sea cual sea Q. Esto se llama verdad vacua, y aparece constantemente en topología: por ejemplo, el conjunto vacío cumple cualquier propiedad del tipo «para todo punto del conjunto, se cumple tal cosa».

## 6. Tres equivalencias que se usan sin cesar

**[05:18]** De la tabla salen tres equivalencias que usaremos todo el tiempo. La primera es el contrarrecíproco: P implica Q equivale a no Q implica no P.

**[05:30]** La segunda dice cómo se niega una implicación: no es cierto que P implique Q exactamente cuando P es verdadera y Q es falsa. Es decir, para refutar una implicación hay que exhibir un caso en que la hipótesis se cumple y la conclusión no. Eso es un contraejemplo, y es lo que haremos en el taller de axiomas de separación.

**[05:56]** La tercera: el si y solo si equivale a las dos implicaciones. Por eso, para demostrar una equivalencia se prueban las dos direcciones por separado.

**[06:09]** Verifiquemos la segunda con la tabla de verdad. En cada fila calculamos P implica Q, su negación, y P y no Q. Las dos últimas columnas coinciden fila a fila: falso, verdadero, falso, falso. Luego son equivalentes.

**[06:29]** Cuidado con no confundir el contrarrecíproco con el recíproco, Q implica P, que en general no es equivalente. Por ejemplo, todo espacio te cuatro es te tres, pero no todo te tres es te cuatro.

## 7. Cuantificadores y su negación

**[06:47]** Los cuantificadores son dos: para todo, y existe. Sus reglas de negación son simétricas: negar que todos cumplen P es afirmar que existe uno que no cumple P; negar que existe uno que cumple P es afirmar que todos cumplen no P.

**[07:06]** La regla práctica para frases con varios cuantificadores: se recorre la frase de izquierda a derecha, se cambia cada para todo por existe y cada existe por para todo, y al final se niega la condición.

**[07:23]** Y el orden de los cuantificadores importa. Para todo x existe y mayor que x es verdadera en los reales: dado x, basta y igual a x más uno. Pero existe y tal que para todo x, y es mayor que x, es falsa: diría que hay un real mayor que todos los reales, incluido él mismo.

## 8. Ejemplo: negar la continuidad –epsilon-delta

**[07:48]** Apliquemos la regla a la definición de continuidad. Una función f de los reales en los reales es continua en a si para todo épsilon positivo existe delta positivo tal que, para todo x, si la distancia de x a a es menor que delta, entonces la distancia de f de x a f de a es menor que épsilon. Vamos a negarla paso a paso, en formato deductivo: a la izquierda la afirmación, a la derecha la regla que la justifica.

**[08:22]** Paso uno: escribimos la negación de toda la frase.

**[08:28]** Paso dos: la negación atraviesa el primer para todo y lo convierte en existe.

**[08:36]** Paso tres: atraviesa el existe delta, que se convierte en para todo delta.

**[08:44]** Paso cuatro: atraviesa el para todo x, que se convierte en existe x.

**[08:52]** Paso cinco: la negación de una implicación es la hipótesis y la negación de la conclusión. Resultado: existe un épsilon positivo tal que para todo delta positivo hay un x a distancia menor que delta de a cuya imagen está a distancia mayor o igual que épsilon de f de a. En palabras: hay una tolerancia que ningún delta consigue garantizar.

## 9. Aplicación: la función signo no es continua en 00

**[09:18]** Usemos esa negación. La función signo vale menos uno para negativos, cero en cero y uno para positivos. Vamos a probar que no es continua en cero, exhibiendo el épsilon que ningún delta consigue garantizar.

**[09:37]** Tomamos épsilon igual a un medio.

**[09:41]** Sea delta positivo arbitrario. Esto es introducir un para todo: no elegimos delta, nos lo dan.

**[09:51]** Elegimos x igual a delta medios. Entonces la distancia de x a cero es delta medios, que es menor que delta.

**[10:02]** Y el signo de x es uno, el signo de cero es cero, y su distancia es uno, que es mayor o igual que un medio. Hemos verificado la negación de la continuidad: la función signo no es continua en cero.

## 10. Un sistema de deducción natural

**[10:19]** Un sistema de deducción es un conjunto de reglas para pasar de afirmaciones ya establecidas a otras nuevas. El de deducción natural, de Gentzen, de 1934, tiene para cada conectivo una regla de introducción, que dice cómo se demuestra, y una de eliminación, que dice cómo se usa. Empecemos por la conjunción, la disyunción y la implicación.

**[10:49]** Para demostrar una negación, no P, se supone P y se llega a una contradicción. Para demostrar un para todo, se toma un elemento arbitrario, sin propiedades especiales, y se demuestra la propiedad para él. Para usar un para todo, se particulariza a un elemento concreto. Para demostrar un existe, se exhibe un testigo. Para usar un existe, se le pone nombre a un elemento que cumple la propiedad, y se sigue.

**[11:24]** Con estas seis parejas de reglas, más la reducción al absurdo y el principio de inducción, se escriben todas las demostraciones de la guía. En la columna de justificaciones del formato deductivo diremos, cuando ayude, qué regla se está usando.

## 11. Doble inclusión: las leyes de De Morgan

**[11:44]** Primer método: la demostración directa y la doble inclusión. Para probar que dos conjuntos son iguales, se prueba que cada uno está contenido en el otro. Lo aplicamos a la ley de De Morgan para familias: el complemento de una unión es la intersección de los complementos.

**[12:07]** Paso uno: tomamos x arbitrario en el complemento de la unión.

**[12:14]** Paso dos: por definición, x está en X y no existe ningún índice i con x en A sub i.

**[12:22]** Paso tres: no existe equivale a para todo no. Luego, para todo i, x no está en A sub i.

**[12:31]** Paso cuatro: entonces x está en cada complemento, y por tanto en su intersección. Esto prueba una inclusión.

**[12:43]** Paso cinco y seis: recíprocamente, si x está en todos los complementos, no está en ningún A sub i, luego no está en la unión. Las dos inclusiones dan la igualdad.

**[12:58]** La segunda ley se obtiene aplicando la primera a la familia de complementos. Esta proposición es la razón por la que los axiomas de los abiertos, uniones arbitrarias e intersecciones finitas, se traducen en los axiomas de los cerrados: intersecciones arbitrarias y uniones finitas.

## 12. Contrarrecíproco y reducción al absurdo

**[13:21]** Segundo método: el contrarrecíproco. Proposición: si n al cuadrado es par, entonces n es par. En vez de probarlo directamente, probamos que si n es impar, n al cuadrado es impar. Si n es dos k más uno, n al cuadrado es cuatro k cuadrado más cuatro k más uno, que es dos veces algo, más uno: impar.

**[13:49]** Tercer método: la reducción al absurdo. Teorema: no existe un racional cuyo cuadrado sea dos.

**[13:59]** Paso uno: suponemos lo contrario. q es m sobre n, con m y n enteros, n distinto de cero, y la fracción irreducible, es decir, el máximo común divisor de m y n es uno.

**[14:16]** Paso dos: multiplicando por n cuadrado, m cuadrado es dos n cuadrado, que es par. Por la proposición anterior, m es par: m es dos k.

**[14:29]** Paso tres: sustituyendo, cuatro k cuadrado es dos n cuadrado, así que n cuadrado es dos k cuadrado, par, y n es par.

**[14:42]** Paso cuatro: dos divide a m y a n, contra que el máximo común divisor es uno. La suposición es falsa. Este hecho reaparece en el capítulo dos: la sucesión uno, uno coma cuatro, uno coma cuarenta y uno, etcétera, es de Cauchy pero no converge en los racionales.

## 13. Inducción: (X)=2^n|P(X)|=2^n

**[15:05]** Cuarto método: la inducción. Proposición: si X tiene n elementos, su conjunto de partes tiene dos elevado a n elementos.

**[15:18]** Caso base: si n es cero, X es vacío y sus partes son solo el vacío: un elemento, que es dos a la cero.

**[15:29]** Paso inductivo: suponemos el resultado para conjuntos de n elementos y tomamos X igual a Y unión un punto a que no está en Y. Cada subconjunto de X, o no contiene a a, y entonces es un subconjunto de Y, o sí lo contiene, y entonces es S unión a, con S subconjunto de Y, de manera única. Hay dos a la n de cada tipo: en total, dos a la n más uno.

**[15:59]** Una conexión con lo que viene: una topología es una familia de subconjuntos, es decir, un elemento de las partes de las partes de X. Si X tiene tres elementos, hay doscientas cincuenta y seis familias, pero solo veintinueve son topologías. Las contaremos una por una en el capítulo trece, al resolver la parte tres del taller dos.

## 14. Los puentes de Königsberg (Euler, 1736)

**[16:27]** Llegamos al ejemplo histórico. El río Pregel dividía la ciudad de Königsberg en cuatro regiones: la isla Kneiphof, que llamamos A; las orillas norte, B, y sur, C; y la zona oriental entre los dos brazos del río, D. Siete puentes las unían. La pregunta: ¿se puede dar un paseo que cruce cada puente exactamente una vez?

**[16:55]** La idea de Euler: lo único que importa es qué regiones une cada puente. Ni las longitudes, ni la forma de las orillas. Cada región se convierte en un vértice y cada puente en una arista. Deformar el mapa no cambia el problema. Por eso este razonamiento se considera el germen de la topología y de la teoría de grafos.

## 15. Definiciones y lema de los apretones de manos

**[17:22]** Formalicemos. Un multigrafo es un conjunto finito de vértices y uno finito de aristas, cada una con dos extremos, admitiendo aristas repetidas. El grado de un vértice es el número de extremos de aristas en él. Un camino euleriano es una sucesión que alterna vértices y aristas y usa cada arista exactamente una vez.

**[17:49]** Lema de los apretones de manos: la suma de los grados es el doble del número de aristas. En consecuencia, el número de vértices de grado impar es par.

**[18:02]** Demostración: cada arista tiene exactamente dos extremos, así que aporta dos a la suma de los grados. Sumando sobre las aristas obtenemos dos veces el número de aristas. Y si hubiera un número impar de vértices de grado impar, la suma de los grados sería impar, contra la igualdad. Por eso, en cualquier reunión, el número de personas que dieron la mano a un número impar de asistentes es par.

## 16. Teorema de Euler

**[18:34]** Ahora el teorema de Euler: si un multigrafo tiene un camino euleriano, entonces tiene cero o dos vértices de grado impar. Si tiene cero, el camino es cerrado; si tiene dos, empieza en uno y termina en el otro.

**[18:52]** Paso uno: sea un camino euleriano y v un vértice cualquiera.

**[18:59]** Paso dos: cada vez que el camino pasa por v en una posición intermedia, usa dos aristas distintas en v: una para llegar y otra para salir.

**[19:12]** Paso tres: como el camino usa cada arista una vez y las usa todas, el grado de v es dos por el número de pasos intermedios, más uno si v es el inicio, más uno si v es el final.

**[19:28]** Paso cuatro: si v no es ni el inicio ni el final, su grado es par.

**[19:35]** Paso cinco: si el camino es cerrado, el inicio suma uno más uno, dos, y todos los grados son pares. Si no es cerrado, el inicio y el final tienen grado impar y los demás par: exactamente dos impares.

## 17. Solución: el paseo es imposible

**[19:54]** Calculemos los grados en Königsberg. A tiene cinco: dos puentes a B, dos a C y uno a D. B tiene tres, C tiene tres y D tiene tres.

**[20:08]** Comprobación con el lema: cinco más tres más tres más tres es catorce, que es el doble de siete puentes. Cuadra.

**[20:19]** Hay cuatro vértices de grado impar. Por el teorema de Euler, en su forma contrarrecíproca, si el número de impares no es cero ni dos, no hay camino euleriano. El paseo es imposible.

**[20:35]** Un matiz histórico. Euler demostró la condición necesaria. El recíproco, que un multigrafo conexo con cero o dos vértices impares sí tiene camino euleriano, se atribuye a Hierholzer, cuya prueba se publicó póstumamente en 1873. La palabra clave es conexo: la conexión será uno de los invariantes centrales del curso.

## 18. ¿Por qué es un argumento topológico?

**[21:04]** ¿Por qué decimos que este argumento es topológico? Porque la respuesta no depende de longitudes, ángulos ni de la forma de las orillas. Solo depende de un dato combinatorio, la paridad de los grados, que no cambia si el mapa se deforma.

**[21:25]** Ese es el germen de la noción de invariante: un número o propiedad que no cambia bajo las transformaciones permitidas, y que por eso sirve para demostrar imposibilidades. Si dos situaciones tienen invariantes distintos, no pueden ser equivalentes.

**[21:45]** Esta es la estrategia de todo el curso. Por ejemplo, en el capítulo catorce probaremos que dos espacios finitos no son homeomorfos porque uno tiene seis abiertos y el otro siete: el número de abiertos es un invariante.

## 19. Prácticas propuestas

**[22:03]** Antes del resumen, las prácticas propuestas del capítulo. Uno: niegue las frases para todo x existe y mayor que x, y existe y para todo x, y mayor que x, y la definición de convergencia de una sucesión. Dos: pruebe por contrarrecíproco que si n al cuadrado es múltiplo de tres, n lo es, y deduzca que raíz de tres es irracional.

**[22:33]** Tres: variantes de Königsberg. ¿Cuántos puentes hay que añadir para que exista el paseo? ¿Y para que sea cerrado? Pista: cada puente nuevo cambia la paridad de dos vértices. Cuatro: demuestre el recíproco del teorema de Euler con el algoritmo de Hierholzer. Las pistas de todas las prácticas están en el apéndice de la guía.

## 20. Resumen

**[23:02]** Resumen. La topología estudia lo que no cambia bajo deformaciones continuas. Para trabajar con rigor hay que dominar la negación de frases con cuantificadores, la negación de implicaciones, que produce contraejemplos, y un repertorio de métodos: directo, doble inclusión, contrarrecíproco, absurdo e inducción.

**[23:29]** Y el problema de Königsberg muestra en miniatura la estrategia del curso: encontrar un invariante que demuestre que dos situaciones no pueden ser equivalentes. En el próximo video, el capítulo uno: conjuntos, funciones y cardinalidad, con los resultados de Cantor de 1874.

*Duración total: 23 min 54 s.*
