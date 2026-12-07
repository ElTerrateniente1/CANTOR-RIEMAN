# Capítulo 14. Taller 2, parte IV

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo catorce: taller dos, parte cuatro. Continuidad, funciones abiertas, funciones cerradas y homeomorfismos. En espacios finitos todo se reduce a cuentas con listas de abiertos, y eso permite decidir cada pregunta con total precisión. Resolvemos los cuatro problemas, y en el tercero encontraremos un error del enunciado que hay que detectar y explicar.

## 2. Plan del video

**[00:30]** El plan. Primero, dos herramientas: el criterio de continuidad puntual con abiertos minimales, y la caracterización de los homeomorfismos entre espacios finitos. Después, el problema uno, continuidad global y en un punto, y el problema dos, la función x al cuadrado.

**[00:54]** Luego, el problema tres: cuatro funciones entre dos espacios de cuatro puntos, donde una de las familias no es topología, y donde se pide probar algo falso. Y el problema cuatro: cuáles de tres espacios de cinco puntos son homeomorfos.

## 3. Enunciado (problemas 1 y 2)

**[01:15]** Problema uno. En el conjunto a, b, c, d, con la topología formada por X, vacío, a, b, a b, y b c d, se da una función f mediante un diagrama de flechas. Se pregunta si f es continua, y si es continua en el punto d.

**[01:37]** Problema dos. En los reales con la topología usual, la función f de x igual a x al cuadrado. ¿Es una función abierta?

## 4. Enunciado (problemas 3 y 4)

**[01:49]** Problema tres. X igual a uno, dos, tres, cuatro con una familia tau uno de nueve conjuntos, e Y igual a a, b, c, d con tau dos de cinco conjuntos. Cuatro funciones, f y g de X en Y, h y k de Y en X, dadas por diagramas. Se pide estudiar si son continuas, abiertas o cerradas, y probar que X es homeomorfo a Y.

**[02:19]** Problema cuatro. Tres espacios de cinco puntos, X, Y y Z, con topologías tau uno, tau dos y tau tres. Se pregunta cuáles son homeomorfos: X con X, X con Y, Y con Z, Z con X y Z con Z.

## 5. Herramienta 1: continuidad puntual en espacios finitos

**[02:40]** Recordemos. f es continua en x si para todo abierto V que contiene a f de x existe un abierto U que contiene a x con f de U contenido en V. Y f es continua si la preimagen de todo abierto es abierta, lo que equivale a ser continua en todos los puntos. En un espacio finito, U sub x denota el abierto minimal de x: la intersección de todos los abiertos que contienen a x, que es abierta por ser una intersección finita.

**[03:14]** Demostración. Hacia la derecha: tomamos V igual a U sub f de x, que es abierto y contiene a f de x. Existe un abierto U con x en U y f de U dentro de U sub f de x. Como U contiene a x, contiene al minimal U sub x, y entonces f de U sub x está contenido en f de U, contenido en U sub f de x.

**[03:40]** Hacia la izquierda: si V es un abierto que contiene a f de x, entonces V contiene al minimal U sub f de x. Basta tomar U igual a U sub x: f de U sub x está en U sub f de x, que está en V.

## 6. Herramienta 2: homeomorfismos entre espacios finitos

**[03:58]** Segunda herramienta. Sea phi una biyección de X en Y. Phi es homeomorfismo si y solo si la imagen de la lista de abiertos de X es exactamente la lista de abiertos de Y. En otras palabras, un homeomorfismo es un renombramiento de los puntos que lleva abiertos en abiertos.

**[04:19]** Hacia la derecha. Phi inversa es continua, así que phi es abierta: cada phi de U es abierto. Recíprocamente, todo abierto V de Y es phi de U con U igual a la preimagen de V, que es abierta por continuidad.

**[04:37]** Hacia la izquierda. Phi lleva abiertos en abiertos: es abierta. Y si V es abierto de Y, V es phi de U con U abierto, y por ser phi biyectiva la preimagen de V es exactamente U: phi es continua.

**[04:55]** Consecuencia práctica: invariantes. Dos espacios homeomorfos tienen el mismo número de abiertos, el mismo número de abiertos de cada tamaño, y los mismos tamaños de abiertos minimales, porque phi de U sub x es U sub phi de x. Para refutar un homeomorfismo basta que un invariante difiera.

## 7. Problema 1: los datos

**[05:19]** Problema uno. Leemos el diagrama: la flecha de a llega a b; la de b baja a d; la de c sube a b; y la de d sube a c. Así, f de a es b, f de b es d, f de c es b, y f de d es c.

**[05:36]** Comprobamos que tau es topología. Los únicos pares no encajados que importan son a con b c d, cuya unión es X y cuya intersección es vacío, y a b con b c d, unión X e intersección b. Todo queda en tau.

**[05:54]** Abiertos minimales. El minimal de a es a, el de b es b. Los únicos abiertos que contienen a c son b c d y X: el minimal de c es b c d. Lo mismo para d.

## 8. Problema 1 (a): f no es continua

**[06:07]** Parte a. Calculamos preimágenes de abiertos. Nadie va a parar a a, así que la preimagen de a es vacía, abierta. Pero a y c van a b: la preimagen de b es a c, que no está en tau.

**[06:23]** Basta un abierto cuya preimagen no es abierta: f no es continua. Para completar la lista, la preimagen de a b también es a c, no abierta, y la de b c d es todo X, abierta.

**[06:40]** Fíjese: la preimagen que falla, a c, falla en el punto c, porque a es interior a ella pero c no. Eso anticipa que el punto problemático será c.

## 9. Problema 1 (b): continuidad punto a punto

**[06:53]** Parte b. Aplicamos el criterio, f de U sub x contenido en U sub f de x, a cada punto. En a: f de a es b, y b está en el minimal de b. Sí. En b: f de b es d, que está en b c d. Sí.

**[07:11]** En c: f de b c d es d b c, pero f de c es b, cuyo minimal es solo b. No está contenido: f no es continua en c. En d: f de d es c, cuyo minimal es b c d, y f de b c d es b c d. Sí: f es continua en d.

**[07:30]** Respuesta. a: f no es continua, porque la preimagen de b es a c. b: f sí es continua en d. El único punto de discontinuidad es c, coherente con la parte a.

## 10. Problema 2: f(x)=x² no es abierta

**[07:44]** Problema dos. Una función es abierta si la imagen de todo abierto es abierta. Buscamos un abierto cuya imagen no lo sea. Tomemos el intervalo menos uno, uno.

**[08:00]** Su imagen es cero, uno cerrado en cero: los cuadrados de números entre menos uno y uno son exactamente los números de cero, incluido, a uno, excluido. Ese conjunto no es abierto: cualquier intervalo alrededor de cero contiene negativos, que no están. Luego f no es abierta.

**[08:24]** Respuesta: no es abierta. Ocurre con cualquier abierto que contenga a cero: su imagen contiene a cero pero ningún negativo. En cambio, restringida a los positivos, x al cuadrado es un homeomorfismo de cero infinito en sí mismo, con inversa la raíz cuadrada.

## 11. Complemento: x² sí es continua y cerrada

**[08:47]** Complemento. x al cuadrado es continua, por ser polinómica. Y además es cerrada: la imagen de todo cerrado es cerrada. Demostración con sucesiones. Sea F cerrado e y sub n igual a x sub n al cuadrado, con x sub n en F, convergiendo a y.

**[09:09]** Como los x sub n están acotados, por Bolzano Weierstrass hay una subsucesión que converge a algún x, y x está en F porque F es cerrado. Por continuidad, y es x al cuadrado, que pertenece a f de F. Luego f de F es cerrado.

**[09:30]** Moraleja: continua, abierta y cerrada son tres propiedades independientes. x al cuadrado es continua y cerrada sin ser abierta. En el problema tres veremos una función continua que no es abierta ni cerrada, y otra abierta que no es continua.

## 12. Problema 3: los diagramas y un error del enunciado

**[09:51]** Problema tres. Leemos los diagramas del enunciado. f lleva uno y dos a a, tres a d y cuatro a c. g lleva uno a b, dos y tres a c, y cuatro a d. h lleva a a dos, b a tres, c a cuatro y d a uno. Y k lleva a a dos, b a cuatro, c y d a tres.

**[10:13]** Cuidado: tau uno, tal como está escrita, no es topología. La intersección de uno dos cuatro con uno dos tres es uno dos, y uno dos no está en tau uno: falla el axioma de intersecciones. Lo comprobamos por computadora: es el único fallo. Añadiendo uno dos se obtiene tau uno estrella, una topología de diez elementos. Resolvemos con ella; las respuestas de la parte a no cambian si se usa la familia literal.

**[10:48]** Datos. Los cerrados de Y son Y, vacío, a b d, a b, y d. Los cerrados de X con tau uno estrella son los complementos de sus diez abiertos: vacío, uno, tres, cuatro, uno tres, uno cuatro, tres cuatro, uno dos cuatro, uno tres cuatro, y X.

## 13. Problema 3: la función f: X → Y

**[11:11]** La función f. Continuidad: solo cuatro va a c, así que la preimagen del abierto c es cuatro, que no es abierto en X. f no es continua. También falla c d, cuya preimagen es tres cuatro.

**[11:28]** Abierta: el conjunto dos es abierto en X, y su imagen, a, no es abierto en Y. No es abierta.

**[11:38]** Cerrada: el conjunto uno es cerrado en X, y su imagen, a, no es cerrado en Y, porque no aparece en la lista de cerrados. No es cerrada.

**[11:52]** Conclusión: f no es continua, ni abierta, ni cerrada.

## 14. Problema 3: la función g: X → Y

**[11:59]** La función g. Preimágenes de los abiertos de Y. La de c es dos tres, abierto. La de c d es dos tres cuatro, abierto. La de a b c es uno dos tres, abierto. Y las de Y y vacío son X y vacío. g es continua.

**[12:18]** Abierta: algunas imágenes son abiertas, como g de dos igual a c, o g de dos cuatro igual a c d. Pero g de uno dos cuatro es b c d, que no está en tau dos. No es abierta.

**[12:33]** Cerrada: uno es cerrado en X y su imagen, b, no es cerrado en Y. No es cerrada.

**[12:42]** Conclusión: g es continua, pero no es abierta ni cerrada. Es el ejemplo de que continua no implica abierta.

## 15. Problema 3: la función h: Y → X

**[12:53]** La función h. Solo a va a dos, así que la preimagen del abierto dos es a, que no es abierto en Y. h no es continua.

**[13:03]** Abierta: el abierto c tiene imagen cuatro, que no es abierto en X. No es abierta.

**[13:12]** Cerrada: d es cerrado y su imagen, uno, es cerrado; eso no basta. Hay que mirar todos: a b es cerrado en Y, y su imagen, dos tres, no es cerrado en X. No es cerrada.

**[13:28]** Conclusión: h es biyectiva, pero no es continua, ni abierta, ni cerrada. Volveremos a ella en la parte b.

## 16. Problema 3: la función k: Y → X

**[13:39]** La función k. Solo a va a dos: la preimagen de dos es a, no abierto. k no es continua.

**[13:48]** Abierta: calculamos las imágenes de los cinco abiertos de Y. k de c es tres; k de c d es tres; k de a b c es dos tres cuatro; k de Y es dos tres cuatro; k de vacío es vacío. Todas están en tau uno estrella. k es abierta.

**[14:08]** Cerrada: a b es cerrado en Y, y su imagen, dos cuatro, no es cerrado en X. No es cerrada.

**[14:18]** Conclusión: k es abierta, pero no es continua ni cerrada. Es el ejemplo de que abierta no implica continua.

## 17. Problema 3 (a): tabla de respuestas

**[14:28]** Resumen de la parte a en una tabla, con el testigo de cada respuesta negativa. Solo g es continua, y solo k es abierta. Ninguna es cerrada.

**[14:42]** Las respuestas son las mismas con la familia tau uno literal, porque ningún testigo usa el conjunto uno dos, y la condición de que la imagen o la preimagen esté en la familia se comprueba igual. Lo verificamos también por computadora.

## 18. Problema 3 (b): X no es homeomorfo a Y

**[15:01]** Parte b: pruebe que X es homeomorfo a Y. Esto es falso. Si phi fuera un homeomorfismo de X en Y, U flecha phi de U sería una biyección de tau uno estrella sobre tau dos, por la segunda herramienta. Pero tau uno estrella tiene diez elementos, y tau dos tiene cinco.

**[15:23]** No hay biyección entre conjuntos de diez y de cinco elementos: no existe tal phi. Con la familia literal, de nueve elementos, el argumento es el mismo. En particular h, la única biyección de los diagramas, no es homeomorfismo; ni siquiera es continua.

**[15:46]** Respuesta. El enunciado pide probar algo falso. Lo correcto es que X no es homeomorfo a Y. Otro invariante lo confirma: en Y hay un solo punto cuyo abierto minimal es un singulete, c; en X hay dos, dos y tres.

## 19. Problema 4: son topologías; (a) y (e)

**[16:05]** Problema cuatro. Tau uno es la familia del problema cinco de la parte tres, que ya probamos que es topología; tau dos es tau uno con los nombres cambiados. Para tau tres revisamos los pares no encajados: uno dos con uno tres cuatro, uno tres cuatro con uno dos cinco, y uno dos tres cuatro con uno dos cinco. Uniones e intersecciones quedan en tau tres.

**[16:35]** Partes a y e. Todo espacio es homeomorfo a sí mismo: la identidad es biyectiva, y la preimagen de cada abierto es él mismo. ¿Hay otros? Un homeomorfismo de X en sí mismo debe fijar a, porque a es el único abierto de un punto; debe preservar c d, el único abierto de dos puntos; y por tanto preserva b e. Se puede intercambiar c con d, y b con e: cuatro homeomorfismos.

**[17:06]** En Z: uno es fijo por ser uno el único abierto unitario; dos es fijo porque uno dos es el único abierto de dos puntos; cinco es fijo porque uno dos cinco es el único de tres puntos. Solo queda intercambiar tres con cuatro: dos homeomorfismos.

## 20. Problema 4 (b): X ≅ Y

**[17:28]** Parte b. Buscamos una biyección que lleve abiertos sobre abiertos. Los abiertos de un punto deben corresponderse: a con v. Los de dos puntos también: c d con w z. Y lo que queda, b e, con x y. Proponemos phi: a a v, c a w, d a z, b a x, e a y.

**[17:52]** Calculamos las imágenes de los seis abiertos de X: a va a v; c d a w z; a c d a v w z; b c d e a x w z y; X a Y y vacío a vacío. Son exactamente los seis abiertos de Y. Por la segunda herramienta, phi es un homeomorfismo.

**[18:15]** Respuesta: X es homeomorfo a Y. Hay exactamente cuatro homeomorfismos de X en Y: phi compuesto con cada uno de los cuatro de X en sí mismo.

## 21. Problema 4 (c) y (d): Z no es homeomorfo a X ni a Y

**[18:27]** Partes c y d. Tau uno y tau dos tienen seis abiertos; tau tres tiene siete. Un homeomorfismo induce una biyección entre las topologías, y no hay biyección entre seis y siete elementos. Luego Y no es homeomorfo a Z, y Z no es homeomorfo a X.

**[18:48]** Confirmación con otro invariante, los tamaños de los abiertos minimales. En X: uno, cuatro, dos, dos, cuatro; igual en Y. En Z: el minimal de uno es uno; el de dos es uno dos; el de tres y el de cuatro, uno tres cuatro; el de cinco, uno dos cinco. Tamaños uno, dos, tres, tres, tres. No coinciden.

**[19:19]** Las cinco respuestas, verificadas por búsqueda exhaustiva sobre las ciento veinte biyecciones: a, sí, con cuatro homeomorfismos; b, sí, con cuatro; c, no; d, no; e, sí, con dos.

## 22. Prácticas propuestas

**[19:38]** Prácticas propuestas. Uno: en el problema uno de esta parte, modifique un solo valor de f para que f sea continua. Pista: el problema es f de c igual a b; pruebe con f de c igual a c, o igual a d, y compruebe los demás puntos.

**[19:59]** Dos: halle todas las biyecciones continuas del espacio Y del problema tres en sí mismo. ¿Cuáles son homeomorfismos? Pista: deben fijar c y d; quedan la identidad y el intercambio de a con b. Y en espacios finitos, toda biyección continua de un espacio en sí mismo es homeomorfismo: ¿por qué?

**[20:25]** Tres: pruebe que una función constante es continua, y que es abierta si y solo si el punto imagen es abierto, y cerrada si y solo si el punto imagen es cerrado, suponiendo el dominio no vacío.

## 23. Resumen

**[20:42]** Resumen. En espacios finitos la continuidad se comprueba con preimágenes de abiertos, y la continuidad puntual con el criterio f de U sub x contenido en U sub f de x. En el problema uno, f no es continua, pero sí lo es en d; falla solo en c. x al cuadrado es continua y cerrada, pero no abierta.

**[21:07]** En el problema tres, tau uno no es topología y hay que añadir uno dos; g es solo continua, k es solo abierta; y X no es homeomorfo a Y, al revés de lo que dice el enunciado. En el problema cuatro, X es homeomorfo a Y, pero Z no lo es a ninguno de los dos. En el próximo video, el taller de axiomas de separación.

*Duración total: 21 min 34 s.*
