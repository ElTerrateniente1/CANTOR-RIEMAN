# Capítulo 5. El conjunto de Cantor y el teorema de Cantor-Bendixson

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo cinco: el conjunto de Cantor y el teorema de Cantor Bendixson. En 1883 Cantor intentó definir el continuo solo con conceptos de conjuntos, y para mostrar que ser perfecto no basta, presentó el conjunto ternario. En este video lo construimos, lo caracterizamos con desarrollos en base tres, probamos sus propiedades topológicas, construimos la escalera del diablo y demostramos el teorema de Cantor Bendixson.

## 2. Plan del video

**[00:36]** Plan: construcción por etapas y la longitud quitada; caracterización ternaria y ejemplos de quién está y quién no; propiedades topológicas: cerrado, sin intervalos, perfecto, de longitud cero y totalmente disconexo; la función de Cantor y la no numerabilidad; y el teorema de Cantor Bendixson con los puntos de condensación.

## 3. La construcción, etapa por etapa

**[01:04]** Empezamos con C cero igual al intervalo cerrado cero uno.

**[01:10]** C uno: quitamos el tercio central abierto, de un tercio a dos tercios. Quedan dos intervalos cerrados: cero, un tercio, y dos tercios, uno.

**[01:25]** C dos: de cada uno quitamos su tercio central. Quedan cuatro intervalos de longitud un noveno.

**[01:34]** C tres: ocho intervalos de longitud un veintisieteavo. Y así sucesivamente.

**[01:43]** C cuatro y C cinco: dieciséis y treinta y dos intervalos. El conjunto de Cantor es lo que queda después de infinitas etapas: la intersección de todos los C n.

**[01:57]** Formalmente: C n más uno es un tercio de C n, unión dos tercios más un tercio de C n. Es decir, dos copias reducidas de C n, una a la izquierda y otra a la derecha. Y el conjunto de Cantor es la intersección de todos los C n.

## 4. Estructura de C_nC\_n y longitud quitada

**[02:17]** Proposición: C n es unión de dos elevado a n intervalos cerrados disjuntos de longitud tres a la menos n. Su longitud total es dos tercios elevado a n. Y los extremos de esos intervalos pertenecen al conjunto de Cantor.

**[02:36]** Prueba por inducción: las dos copias reducidas de C n están en cero, un tercio, y en dos tercios, uno, así que son disjuntas, y cada una tiene dos a la n intervalos de longitud tres a la menos n menos uno. Un extremo de un intervalo de C n es extremo de un intervalo de C n más uno, porque el tercio que se quita es interior: nunca se elimina.

**[03:05]** ¿Cuánta longitud se quita? En el paso n se quitan dos a la n menos uno intervalos de longitud tres a la menos n. La suma total es un tercio por la serie geométrica de razón dos tercios, que da un tercio por tres: uno.

**[03:24]** Se quita toda la longitud del intervalo. Y sin embargo, como veremos, quedan tantos puntos como en el intervalo cero uno.

## 5. Caracterización ternaria

**[03:36]** Todo x de cero uno se escribe en base tres, cero coma a uno a dos a tres, con cifras cero, uno o dos. Los únicos números con dos desarrollos son los de la forma m sobre tres a la n: uno termina en ceros y otro en doses. Por ejemplo, un tercio es cero coma uno, o cero coma cero dos dos dos periódico.

**[04:02]** Afirmación auxiliar, por inducción: x está en C n si y solo si tiene un desarrollo cuyas n primeras cifras están en cero o dos. Para n igual a cero no hay condición.

**[04:17]** Paso inductivo: x está en C n más uno si y solo si x es y tercios o dos más y, tercios, con y en C n. Dividir entre tres desplaza las cifras: aparece un cero o un dos delante.

**[04:33]** Si x está en el conjunto de Cantor, para cada n uno de sus a lo sumo dos desarrollos sirve; por el principio del palomar, uno de ellos sirve para infinitos n, y por tanto para todos.

**[04:49]** Unicidad: si x tiene dos desarrollos, son cero coma a, luego c, seguido de ceros, y cero coma a, luego c menos uno, seguido de doses, con c uno o dos. En ambos casos aparece la cifra uno en alguno.

## 6. ¿Quién está en el conjunto de Cantor?

**[05:08]** Ejemplos. Un tercio es cero coma cero dos dos dos periódico: está, y es extremo de un intervalo quitado.

**[05:19]** Un cuarto es cero coma cero dos cero dos periódico: la suma de dos sobre nueve a la k, que es dos novenos sobre ocho novenos, un cuarto. Está en el conjunto de Cantor, y no es extremo de ningún intervalo quitado. Esto sorprende: hay puntos de Cantor que no son extremos.

**[05:42]** Tres cuartos es cero coma dos cero periódico: también está.

**[05:48]** Un medio es cero coma uno uno uno periódico, su único desarrollo, que contiene unos: no está. En efecto, está en el primer tercio quitado.

**[06:01]** Y un décimo: multiplicando por tres sucesivamente, cero coma tres da cifra cero, cero coma nueve da cero, dos coma siete da dos, dos coma uno da dos, y se repite. Un décimo es cero coma cero cero dos dos periódico: está.

**[06:22]** El algoritmo general: la cifra a k es la parte entera de tres x k menos uno, y el resto es tres x k menos uno menos a k.

## 7. Propiedades topológicas

**[06:32]** Teorema: el conjunto de Cantor, con la topología usual, cumple cinco propiedades. a: es cerrado, acotado y no vacío; por tanto compacto, como veremos en el capítulo nueve. Cada C n es unión finita de cerrados, y el conjunto de Cantor es intersección de cerrados.

**[06:57]** b y e: no contiene intervalos, y entre dos puntos suyos siempre hay un punto fuera. Si x es menor que y y tres a la menos n es menor que y menos x, x e y no caben en el mismo intervalo de C n, y entre sus intervalos hay un hueco.

**[07:17]** c: es perfecto, cada punto es de acumulación. d: tiene longitud cero, porque está dentro de C n, de longitud dos tercios a la n, que tiende a cero.

**[07:32]** Veamos con detalle la prueba de que no hay intervalos.

## 8. El conjunto de Cantor es perfecto

**[07:37]** Probemos con detalle que es perfecto. Paso uno: el derivado está contenido en el conjunto, porque es cerrado.

**[07:48]** Paso dos: sea x en el conjunto de Cantor y épsilon positivo; tomamos n con tres a la menos n menor que épsilon.

**[07:59]** Paso tres: x está en uno de los dos a la n intervalos de C n, digamos I igual a a, a más tres a la menos n.

**[08:10]** Paso cuatro: los extremos de I están en el conjunto de Cantor, y al menos uno es distinto de x.

**[08:19]** Paso cinco: ese extremo está a distancia menor o igual que tres a la menos n de x, menor que épsilon. Así todo entorno de x contiene puntos del conjunto distintos de x: x es de acumulación. Con el paso uno, el conjunto es igual a su derivado: perfecto.

## 9. La función de Cantor

**[08:42]** Definimos la función de Cantor en el conjunto de Cantor: se toma el desarrollo ternario con ceros y doses, se cambian los doses por unos, y se lee el resultado en base dos.

**[08:57]** Bien definida, por la unicidad del desarrollo con ceros y doses. Sobreyectiva: dado y en base dos, cambiando unos por doses obtenemos un punto de Cantor que va a y.

**[09:11]** No decreciente: en la primera cifra en que difieren, el menor tiene cero y el mayor dos. Continua: si dos puntos de Cantor están a distancia menor que tres a la menos n, comparten las n primeras cifras, y sus imágenes están a distancia a lo sumo dos a la menos n.

**[09:33]** Cardinalidad: una sobreyección sobre cero uno permite elegir una inyección de cero uno en el conjunto de Cantor; y el conjunto de Cantor está dentro de los reales. Por Cantor Schröder Bernstein, su cardinal es el del continuo.

**[09:52]** Ejemplo: un cuarto es cero coma cero dos periódico en base tres; cambiando doses por unos queda cero coma cero uno periódico en base dos, que es un tercio. La función de Cantor vale un tercio en un cuarto.

## 10. La escalera del diablo

**[10:10]** En los dos extremos de cada hueco la función de Cantor toma el mismo valor. Por ejemplo, en un tercio y dos tercios vale un medio. Extendiéndola como constante en cada hueco, obtenemos una función en todo cero uno. Aquí está la primera aproximación: constante en el tercio central.

**[10:34]** Segunda etapa: constante también en los huecos de C dos, con valores un cuarto y tres cuartos.

**[10:43]** Cuarta etapa: la escalera tiene ya quince peldaños.

**[10:49]** En el límite: una función continua, no decreciente, que va de cero a uno, con derivada nula fuera del conjunto de Cantor, es decir, en un conjunto de longitud total uno. Toda la subida ocurre en un conjunto de longitud cero. Por eso se llama la escalera del diablo.

## 11. ¿Basta «perfecto» para ser un continuo?

**[11:12]** Respuesta a la pregunta de Cantor. El conjunto de Cantor es perfecto y tiene tantos puntos como cero uno, pero no contiene ningún intervalo: es polvo de puntos. Por eso Cantor añadió la conexión a su definición de continuo, que veremos en el capítulo ocho.

**[11:34]** Un ejemplo que separa dos ideas de tamaño: el Cantor gordo. Si en el paso n se quita de cada intervalo un trozo central de longitud cuatro a la menos n, se quita en total un medio. El resultado, de Smith Volterra Cantor, es cerrado, perfecto y sin intervalos, pero tiene longitud un medio.

**[11:59]** Moraleja: pequeño en sentido topológico, nunca denso, y pequeño en sentido métrico, longitud cero, son nociones independientes. Históricamente, Smith en 1875 y Volterra en 1881 habían dado construcciones parecidas; el aporte de Cantor fue darle un papel teórico central.

## 12. Puntos de condensación y Cantor--Bendixson

**[12:27]** Un punto x es de condensación de A si todo entorno de x contiene una cantidad no numerable de puntos de A.

**[12:36]** Prueba: P es el conjunto de puntos de condensación de F y S es el resto. Usamos la familia numerable de intervalos de extremos racionales.

**[12:49]** Paso dos: cada x de S tiene un intervalo racional I que lo contiene y corta a F en un conjunto numerable. Así S está cubierto por una unión numerable de numerables: S es numerable.

**[13:06]** Paso tres: P es cerrado. Si x está en la clausura de P, todo entorno abierto de x contiene un punto p de P, y es entorno de p, así que contiene no numerables puntos de F.

**[13:21]** Paso cuatro: P no tiene puntos aislados. Si x está en P y U es un entorno, U corta a F en no numerables puntos, y como S es numerable, U corta a P en no numerables puntos, en particular en puntos distintos de x. Luego P es igual a su derivado: perfecto.

## 13. Ejemplos y consecuencia: la hipótesis del continuo para cerrados

**[13:44]** Ejemplos. F igual a cero, los uno sobre n, y el intervalo dos tres: P es dos tres y S es lo demás. Para el conjunto de Cantor, P es todo y S vacío. Y para un cerrado numerable, P es vacío.

**[14:04]** Teorema: todo perfecto no vacío de los reales tiene el cardinal del continuo. La idea es construir un árbol de Cantor dentro de P: a cada palabra finita de ceros y unos se le asigna un intervalo cerrado que corta a P, de modo que los dos hijos son disjuntos. Cada sucesión infinita de ceros y unos da un punto distinto de P.

**[14:30]** Consecuencia: todo cerrado de los reales es numerable o tiene el cardinal del continuo. Los cerrados cumplen la hipótesis del continuo: no hay cerrados de cardinal intermedio. Fue uno de los primeros avances hacia esa hipótesis, que en general es independiente de los axiomas.

## 14. Prácticas propuestas

**[14:53]** Prácticas propuestas. Uno: decida si pertenecen al conjunto de Cantor un noveno, cinco novenos, un treceavo, tres décimos y dos tercios más un veintisieteavo, dando su desarrollo ternario. Dos: calcule la función de Cantor en un cuarto, tres cuartos y un décimo.

**[15:17]** Tres: halle la descomposición de Cantor Bendixson de Cantor unión dos más uno sobre n unión dos. Cuatro, de ampliación: pruebe que el conjunto de Cantor más el conjunto de Cantor es el intervalo cero dos. Las pistas están en el apéndice.

## 15. Resumen

**[15:37]** Resumen. El conjunto de Cantor se obtiene quitando tercios centrales. Sus puntos son los de desarrollo ternario con ceros y doses. Es compacto, perfecto, sin intervalos, de longitud cero, totalmente disconexo, y tiene el cardinal del continuo.

**[16:00]** Con él Cantor mostró que perfecto no basta para ser un continuo. El teorema de Cantor Bendixson descompone todo cerrado de los reales en un núcleo perfecto y un resto numerable. Próximo video: continuidad y homeomorfismos, con la continuidad en espacios finitos que pide el taller.

*Duración total: 16 min 23 s.*
