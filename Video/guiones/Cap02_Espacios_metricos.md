# Capítulo 2. Espacios métricos

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo dos: espacios métricos. Fréchet, en 1906, llevó las nociones de distancia, límite y continuidad a conjuntos cuyos elementos no son números, por ejemplo funciones. En este capítulo vemos los ejemplos fundamentales, probamos que los abiertos métricos cumplen los tres axiomas que Hausdorff tomará como definición de topología, y estudiamos completitud, continuidad y la función continua sin derivada de Weierstrass.

## 2. Plan del video

**[00:36]** El plan: definición de métrica y cinco ejemplos; bolas abiertas y el teorema de los abiertos, que anticipa la definición de topología; convergencia, sucesiones de Cauchy y el hueco de raíz de dos en los racionales; continuidad épsilon delta y continuidad secuencial; y, por último, convergencia uniforme y la función de Weierstrass.

## 3. Definición de espacio métrico

**[01:05]** Una métrica en un conjunto X es una función d de X por X en los reales no negativos que cumple tres axiomas. Uno: la distancia de x a y es cero si y solo si x es igual a y. Dos: simetría. Tres: la desigualdad triangular, la distancia de x a z es menor o igual que la de x a y más la de y a z.

**[01:30]** Una consecuencia útil: la desigualdad triangular inversa. El valor absoluto de la diferencia entre d de x z y d de y z es menor o igual que d de x y. Prueba: por la triangular, d de x z menos d de y z es menor o igual que d de x y; intercambiando x e y y usando la simetría, sale la otra desigualdad.

## 4. Tres métricas en ^nR^n

**[01:57]** En R n hay tres métricas clásicas: d uno, la suma de las diferencias en valor absoluto, llamada del taxista; d dos, la euclídea, raíz de la suma de cuadrados; y d infinito, el máximo de las diferencias.

**[02:16]** Sus bolas unidad en el plano son muy distintas: un rombo para d uno, un disco para d dos, un cuadrado para d infinito. Sin embargo, veremos que definen exactamente los mismos abiertos.

**[02:33]** Para d uno y d infinito los axiomas salen directamente de los del valor absoluto. Para la desigualdad triangular de la euclídea se necesita la desigualdad de Cauchy Schwarz, que probamos a continuación.

## 5. Desigualdad de Cauchy--Schwarz

**[02:50]** Lema de Cauchy Schwarz: el valor absoluto de la suma de a i por b i es menor o igual que la raíz de la suma de a i cuadrado por la raíz de la suma de b i cuadrado.

**[03:03]** Paso uno: si b es cero no hay nada que probar. Si no, definimos el polinomio p de t igual a la suma de a i más t b i, al cuadrado.

**[03:16]** Paso dos: p de t es mayor o igual que cero para todo t, por ser suma de cuadrados.

**[03:24]** Paso tres: desarrollando, p de t es A más dos B t más C t cuadrado, con A la suma de a i cuadrado, B la suma de a i b i, y C la suma de b i cuadrado, que es positiva.

**[03:40]** Paso cuatro: un polinomio de segundo grado con coeficiente principal positivo que nunca es negativo tiene discriminante menor o igual que cero. Si fuera positivo, el polinomio sería negativo entre sus dos raíces.

**[03:58]** Paso cinco: B cuadrado es menor o igual que A por C, que es la desigualdad buscada.

**[04:07]** Con esto, la triangular de d dos: la norma de u más v al cuadrado es norma de u al cuadrado, más dos veces la suma de u i v i, más norma de v al cuadrado; por Cauchy Schwarz, esto es menor o igual que norma de u más norma de v, al cuadrado.

## 6. Comparación de las métricas y otros ejemplos

**[04:27]** Proposición: d infinito es menor o igual que d dos, que es menor o igual que d uno, que es menor o igual que n por d infinito. Con c i igual a la diferencia en la coordenada i y M el máximo: M cuadrado es menor o igual que la suma de cuadrados; el cuadrado de la suma es mayor o igual que la suma de cuadrados; y la suma es a lo sumo n veces el máximo.

**[04:55]** Otros ejemplos. La métrica discreta: distancia uno entre puntos distintos y cero entre iguales. La triangular se cumple porque si x es distinto de z, el punto intermedio y no puede ser igual a ambos, así que el lado derecho vale al menos uno.

**[05:17]** La métrica uniforme en las funciones continuas de a b en los reales: el supremo de la diferencia. Sus puntos son funciones: este es el tipo de espacio que motivó a Fréchet. Y todo subconjunto de un métrico hereda la métrica: los racionales, el intervalo cero uno, o el conjunto de Cantor.

## 7. Bolas abiertas y conjuntos abiertos

**[05:41]** La bola abierta de centro x y radio r es el conjunto de puntos a distancia menor que r de x. Un conjunto U es abierto si cada punto suyo tiene una bola alrededor contenida en U.

**[05:55]** Proposición: toda bola abierta es un conjunto abierto. Paso uno: sea y en la bola y s igual a r menos la distancia de x a y, que es positivo.

**[06:09]** Paso dos: sea z en la bola de centro y y radio s.

**[06:15]** Paso tres: por la triangular, la distancia de x a z es menor que d de x y más s, que es r.

**[06:24]** Paso cuatro: z está en la bola grande, así que la bolita de y está contenida en la bola de x.

## 8. Teorema: los abiertos de un espacio métrico

**[06:33]** Este es el teorema central del capítulo. La familia de abiertos de un espacio métrico cumple tres propiedades. A uno: el vacío y X son abiertos. A dos: la unión de cualquier familia de abiertos es abierta. A tres: la intersección de dos abiertos, y por inducción de un número finito, es abierta.

**[06:59]** Prueba. A uno: el vacío cumple la definición vacuamente, porque no tiene puntos; para X sirve cualquier radio. A dos: si x está en la unión, está en algún U j, que contiene una bola de x, y esa bola está en la unión.

**[07:19]** A tres: si x está en U y en V, hay radios r uno y r dos con las bolas dentro de U y de V. El mínimo de los dos radios sirve para la intersección.

**[07:32]** Cuidado: las intersecciones infinitas no sirven. La intersección de los intervalos menos uno sobre n, uno sobre n, es solo el cero, que no es abierto. El mínimo de finitos positivos es positivo, pero el ínfimo de infinitos puede ser cero. Hausdorff tomará estas tres propiedades como definición de topología, en el capítulo tres.

## 9. Métricas equivalentes

**[08:01]** Dos métricas son topológicamente equivalentes si definen los mismos abiertos, y fuertemente equivalentes si cada una está acotada por un múltiplo de la otra.

**[08:15]** Proposición: fuertemente equivalentes implica topológicamente equivalentes. Si d prima es menor o igual que beta d, la d bola de radio r sobre beta está dentro de la d prima bola de radio r. En particular, d uno, d dos y d infinito definen los mismos abiertos en R n: la topología usual.

**[08:39]** Un ejemplo instructivo: la métrica acotada, el mínimo entre d y uno, es topológicamente equivalente a d, porque las bolas de radio menor que uno coinciden. Pero si d no es acotada, no son fuertemente equivalentes. Moraleja: ser acotado no es una propiedad topológica.

## 10. Convergencia y sucesiones de Cauchy

**[09:03]** Una sucesión converge a x si para todo épsilon existe N tal que a partir de N los términos están a distancia menor que épsilon de x. Equivalentemente, cada bola de x contiene a todos los términos salvo finitos. Es de Cauchy si a partir de N los términos están cerca entre sí.

**[09:26]** Unicidad del límite: si una sucesión convergiera a x y a y distintos, con épsilon la mitad de su distancia, para n grande x n estaría a menos de épsilon de ambos, y la triangular daría que d de x y es menor que d de x y. Observe que las bolas de radio épsilon son disjuntas: es, en germen, la propiedad de Hausdorff del capítulo once.

**[09:54]** Además, toda convergente es de Cauchy, y toda sucesión de Cauchy es acotada. Un espacio es completo si toda sucesión de Cauchy converge en él.

## 11. Q no es completo: el hueco de 2raíz de 2

**[10:08]** Ejemplo histórico. Sea x uno igual a dos y x n más uno igual a x n medios más uno sobre x n: el método de Newton para x cuadrado igual a dos. Veamos que es de Cauchy en los racionales y no converge en los racionales.

**[10:27]** Uno: todos los términos son racionales positivos, por inducción.

**[10:34]** Dos: x n más uno al cuadrado menos dos es un cuadrado perfecto, x n medios menos uno sobre x n, al cuadrado. Luego es mayor o igual que dos.

**[10:49]** Tres: x n menos x n más uno es x n cuadrado menos dos, sobre dos x n, que es mayor o igual que cero. La sucesión es decreciente.

**[11:03]** Cuatro: decreciente y acotada inferiormente, converge en los reales a un L positivo. Pasando al límite en la recurrencia, L es L medios más uno sobre L, así que L cuadrado es dos.

**[11:20]** Cinco: es convergente en los reales, luego de Cauchy, también con la métrica de los racionales. Si convergiera a un racional q, por unicidad q sería L y q cuadrado sería dos, imposible por el capítulo cero.

## 12. Los reales de Cantor (1872)

**[11:38]** Cantor construyó los reales precisamente con estas sucesiones, que llamaba series fundamentales. Paso uno: sea S el conjunto de sucesiones de Cauchy de racionales, con la relación a n equivalente a b n si a n menos b n tiende a cero. Es una equivalencia; la transitividad es la desigualdad triangular.

**[12:04]** Paso dos: se define R como el cociente. Cada racional se identifica con la clase de la sucesión constante.

**[12:15]** Paso tres: suma y producto término a término, comprobando que no dependen de los representantes. Paso cuatro: con esto, R es un cuerpo ordenado, los racionales son densos y toda sucesión de Cauchy converge.

**[12:34]** La clase de la sucesión del ejemplo anterior es raíz de dos: el hueco se rellena con la propia sucesión que lo detectaba. Aquí solo esbozamos la construcción; la verificación completa es larga y rutinaria. La misma idea aplicada a cualquier espacio métrico produce su completado.

## 13. Continuidad –epsilon-delta y continuidad secuencial

**[12:57]** f de X en Y, entre espacios métricos, es continua en a si para todo épsilon existe delta tal que la imagen de la bola de radio delta en a cae dentro de la bola de radio épsilon en f de a.

**[13:12]** La ida es directa. La vuelta, por contrarrecíproco, usando la negación de la continuidad del capítulo cero.

**[13:22]** Paso uno: si f no es continua en a, existe épsilon tal que para todo delta hay un x a distancia menor que delta con imagen lejos.

**[13:35]** Paso dos: particularizamos delta en uno sobre n y elegimos x n.

**[13:42]** Paso tres: x n tiende a a, pero f de x n no tiende a f de a, porque todos sus términos están fuera de la bola de radio épsilon.

**[13:54]** Una función que usaremos al final del curso: la distancia a un conjunto A. Cumple que la diferencia de valores está acotada por la distancia entre los puntos, así que es continua. Con ella demostraremos que todo espacio métrico es normal.

## 14. Convergencia uniforme

**[14:14]** Una sucesión de funciones converge puntualmente si converge en cada punto, y uniformemente si el supremo de las diferencias tiende a cero: el mismo N sirve para todos los puntos.

**[14:29]** Ejemplo: x a la n en el intervalo cero uno converge puntualmente a la función que vale cero para x menor que uno, y uno en x igual a uno. El límite es discontinuo, y la convergencia no es uniforme: el supremo de x a la n en cero uno abierto es uno para todo n.

## 15. El límite uniforme de continuas es continuo

**[14:51]** Teorema: si f n son continuas y convergen uniformemente a f, entonces f es continua. Es el argumento de épsilon tercios.

**[15:04]** Paso uno: por convergencia uniforme, hay un N con f N a menos de épsilon tercios de f en todo punto.

**[15:14]** Paso dos: f N es continua en a, así que hay delta con f N de x a menos de épsilon tercios de f N de a.

**[15:24]** Paso tres: si x está a menos de delta de a, la desigualdad triangular parte la diferencia en tres trozos, cada uno menor que épsilon tercios. Total: menor que épsilon.

**[15:40]** La clave es el paso uno: usamos el mismo N en x y en a. Con convergencia solo puntual, N dependería de x y el argumento se rompería, como muestra el ejemplo x a la n.

## 16. Criterio M y la función de Weierstrass (1872)

**[15:55]** Criterio M de Weierstrass: si cada g k está acotada por M k y la serie de los M k converge, la serie de las g k converge uniformemente. La cola de la serie está acotada por la cola de los M k, que no depende de x y tiende a cero.

**[16:15]** La función de Weierstrass, presentada el dieciocho de julio de 1872: W de x es la suma de a a la n por coseno de b a la n pi x, con a entre cero y uno y b entero impar. Es continua en todos los reales; y bajo la condición de Weierstrass, no es derivable en ningún punto.

**[16:39]** Prueba de la continuidad: cada término es continuo y está acotado por a a la n; la serie geométrica de a a la n converge; por el criterio M la serie converge uniformemente; y por el teorema anterior el límite es continuo.

## 17. Continuo no implica liso

**[16:58]** Aquí ve dos sumas parciales con a igual a un medio y b igual a tres. Cada término añade oscilaciones tres veces más rápidas y dos veces más pequeñas. En el límite, la curva es continua pero tiene picos en todas partes.

**[17:16]** Lo que no demostramos: la no derivabilidad requiere un análisis fino de los cocientes incrementales. Weierstrass la probó bajo su condición; Hardy, en 1916, la extendió a a por b mayor o igual que uno, que cubre este dibujo. El mensaje histórico es epistemológico: continuo no implica liso, y la intuición geométrica deja de ser criterio de verdad. Por eso hacen falta definiciones precisas.

## 18. Prácticas propuestas

**[17:51]** Prácticas propuestas del capítulo. Uno: en un espacio métrico discreto, todo subconjunto es abierto, y una sucesión converge si y solo si es finalmente constante. Dos: la función valor absoluto de x menos y, sobre uno más ese valor absoluto, es una métrica acotada por uno, equivalente a la usual.

**[18:18]** Tres: en las funciones continuas de cero uno, x a la n tiende a cero con la métrica integral, pero no con la uniforme; luego esas dos métricas no son equivalentes. Cuatro: el intervalo abierto cero uno no es completo, pero es homeomorfo a los reales, que sí lo son. ¿Qué dice esto de la completitud como propiedad topológica? Las pistas están en el apéndice de la guía.

## 19. Resumen

**[18:50]** Resumen. Una métrica tiene tres axiomas, y d uno, d dos y d infinito definen la misma topología en R n. Los abiertos métricos cumplen los tres axiomas A uno, A dos y A tres: el vacío y el total, uniones arbitrarias, intersecciones finitas.

**[19:13]** Los racionales no son completos, y Cantor construyó los reales rellenando esos huecos. La continuidad épsilon delta equivale a la secuencial, el límite uniforme de continuas es continuo, y la función de Weierstrass muestra que continuo no implica liso. Próximo video: espacios topológicos, bases y entornos, donde las propiedades A uno a A tres se convierten en definición.

*Duración total: 19 min 44 s.*
