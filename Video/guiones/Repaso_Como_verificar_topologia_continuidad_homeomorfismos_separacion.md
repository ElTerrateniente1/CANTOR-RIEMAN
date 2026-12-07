# Repaso práctico. Cómo verificar: topología, continuidad, homeomorfismos y separación

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Repaso práctico: cómo verificar. En este video no presentamos teoría nueva. Reunimos en cuatro listas de comprobación lo que hay que revisar para decidir si una familia es una topología, si una función es continua, si es un homeomorfismo, y qué axiomas de separación cumple un espacio. Cada lista viene con ejemplos resueltos paso a paso: uno que cumple, otro que no, en espacios finitos y en los reales.

## 2. Antes de empezar

**[00:33]** Una aclaración de vocabulario. En topología la palabra es homeomorfismo, con e o: una biyección continua con inversa continua. Homomorfismo, sin esa sílaba, es un término de álgebra: una función que respeta operaciones, como la suma de un grupo. Son conceptos distintos; aquí verificamos homeomorfismos.

**[01:01]** El plan: cuatro listas. A: verificar que una familia es una topología. B: verificar continuidad. C: verificar homeomorfismos. D: verificar axiomas de separación. Después, los errores más frecuentes, prácticas propuestas y un resumen. Una idea guía todo el video: para demostrar hay que revisar todos los casos; para refutar basta un solo contraejemplo.

## 3. A. ¿Es topología? La lista de comprobación

**[01:35]** Lista A. Una familia tau de subconjuntos de X es topología si cumple tres axiomas. A uno: vacío y X están en tau. A dos: la unión de cualquier subfamilia, finita o infinita, está en tau. A tres: la intersección de dos, y por tanto de un número finito, está en tau.

**[01:59]** Si tau es finita, basta revisar pares. Toda unión de elementos de tau es una unión finita, y una unión finita se arma de dos en dos, por inducción. Y los pares encajados no hace falta revisarlos: si A está contenido en B, la unión es B y la intersección es A, que ya están en tau.

## 4. A. Ejemplo finito que sí es topología

**[02:24]** Primer ejemplo. En a, b, c, d, la familia vacío, a, b, a b, b c d, y X. A uno se cumple. Los abiertos propios son cuatro. Entre ellos, a está en a b; b está en a b y en b c d: esos pares están encajados. Quedan tres pares no encajados.

**[02:49]** Primer par: a y b. Unión a b, intersección vacío: ambas en tau. Segundo par: a y b c d. Unión X, intersección vacío. Tercer par: a b y b c d. Unión X, intersección b. Todo está en tau.

**[03:07]** Conclusión: tau es una topología. Fíjese en la economía del método: de quince pares posibles entre seis conjuntos, solo hubo que revisar tres.

## 5. A. Ejemplo finito que no es topología

**[03:21]** Segundo ejemplo, tomado del taller dos, parte cuatro. En uno, dos, tres, cuatro, la familia X, vacío, dos, dos tres, dos tres cuatro, tres, dos cuatro, uno dos cuatro, y uno dos tres. Hay que buscar pares no encajados y calcular.

**[03:46]** Por ejemplo: dos tres con dos cuatro, unión dos tres cuatro, intersección dos: bien. Tres con uno dos cuatro: unión X, intersección vacío: bien. Pero uno dos cuatro con uno dos tres: la intersección es uno dos, que no está en la familia.

**[04:08]** Un solo fallo basta: tau uno no es topología. Si se añade uno dos, la familia resultante sí lo es; lo comprobamos por computadora.

## 6. A. Ejemplo infinito: la topología cofinita

**[04:21]** Tercer ejemplo, infinito: la topología cofinita. Sus abiertos son el vacío y los conjuntos cuyo complemento es finito. Aquí no se pueden listar pares: hay que razonar con un elemento genérico, y la herramienta es De Morgan. A uno: el vacío está por definición, y el complemento de X es vacío, que es finito.

**[04:49]** A dos: tomamos una familia de abiertos; si todos son vacíos, la unión es vacía. Si no, alguno, U sub i cero, es no vacío. Por De Morgan, el complemento de la unión es la intersección de los complementos, que está dentro del complemento de U sub i cero, que es finito.

**[05:12]** A tres: si U o V es vacío, la intersección es vacía. Si no, el complemento de la intersección es la unión de los dos complementos, unión de dos finitos: finito. Las tres condiciones se cumplen: es topología.

## 7. A. Uniones arbitrarias: dos familias de semirrectas en ℝ

**[05:32]** Cuarto ejemplo: por qué A dos habla de uniones arbitrarias. En los reales, la familia de las semirrectas abiertas, menos infinito a, junto con vacío y R. La unión de cualquier familia de ellas es la semirrecta hasta el supremo de los a sub i, o todo R si no están acotados. La intersección de dos es la semirrecta hasta el mínimo. Es topología.

**[06:00]** Ahora las semirrectas cerradas, menos infinito a, cerrado en a. Uniones e intersecciones de dos se quedan en la familia. Pero la unión de las semirrectas hasta uno menos uno sobre n, para todo n, es menos infinito uno, abierto en uno: no está en la familia.

**[06:22]** Moraleja: en familias infinitas no basta comprobar uniones de dos. Hay que pensar en uniones arbitrarias, donde aparecen supremos que pueden no alcanzarse.

## 8. B. ¿Es continua? Los métodos

**[06:36]** Lista B: continuidad. Método uno, la definición: la preimagen de todo abierto es abierta. Basta comprobarlo para los abiertos de una base, o incluso de una subbase. Método dos: preimágenes de cerrados. Método tres, en espacios finitos: f de U sub x contenido en U sub f de x, para cada x. Método cuatro, en espacios métricos: épsilon delta, o sucesiones. Método cinco: construir f con piezas continuas, como composiciones y restricciones.

**[07:18]** Por qué basta una base: todo abierto V es unión de básicos, y la preimagen de una unión es la unión de las preimágenes, que es abierta si cada una lo es.

**[07:32]** Para refutar basta un testigo: un abierto con preimagen no abierta, o una sucesión que converge sin que sus imágenes converjan a la imagen del límite, o un punto donde falle el criterio de los abiertos minimales.

## 9. B. Ejemplo finito: dos funciones hacia Sierpiński

**[07:49]** Ejemplo finito. X es uno, dos, tres, con la cadena vacío, uno, uno dos, X. Y es el espacio de Sierpiński, a, b, con abiertos vacío, a, Y. Como los únicos abiertos de Y son vacío, a e Y, solo hay que mirar la preimagen de a.

**[08:11]** La función f lleva uno y dos a a, y tres a b. La preimagen de a es uno dos, que es abierto: f es continua. La función g lleva uno y tres a a, y dos a b. La preimagen de a es uno tres, que no es abierto: g no es continua.

**[08:30]** ¿Dónde falla g? Con los abiertos minimales: U uno es uno, U dos es uno dos, U tres es X. En uno: g de uno es a, dentro de U a. En dos: g de uno dos es a b, dentro de U b, que es Y. En tres: g de X es a b, pero U de g de tres es U a, que es solo a. Falla solo en tres.

## 10. B. Ejemplo métrico: x² es continua (con ε y δ)

**[08:55]** Ejemplo métrico. Probamos que f de x igual a x al cuadrado es continua en cada punto a. Dado épsilon, elegimos delta igual al mínimo entre uno y épsilon sobre dos valor absoluto de a más uno.

**[09:12]** Si x está a menos de delta de a, en particular a menos de uno. Por la desigualdad triangular, valor absoluto de x más a es a lo sumo valor absoluto de x menos a, más dos valor absoluto de a, que es menor que uno más dos valor absoluto de a.

**[09:31]** Entonces x cuadrado menos a cuadrado es valor absoluto de x menos a por valor absoluto de x más a, menor que delta por dos valor absoluto de a más uno, que es menor o igual que épsilon.

**[09:47]** La técnica general: acotar el factor que no controlamos, aquí x más a, usando que delta es a lo sumo uno; y luego elegir delta para que el producto quede por debajo de épsilon.

## 11. B. Refutar con sucesiones; la continuidad depende de las topologías

**[10:03]** Para refutar en espacios métricos son cómodas las sucesiones. Sea H la función que vale uno en cero infinito y cero en los negativos. Con la topología usual en ambos lados, H no es continua en cero: la sucesión menos uno sobre n tiende a cero, pero sus imágenes son cero, y H de cero es uno.

**[10:28]** Cambiemos la topología del dominio por la de Sorgenfrey, con base los intervalos cerrado abierto. La preimagen de cualquier conjunto bajo H es vacío, los negativos, cero infinito, o R. Los negativos son abiertos usuales, luego de Sorgenfrey, y cero infinito es la unión de los cero n cerrado abierto. Ahora H sí es continua.

**[10:56]** Moraleja: continua no es una propiedad de la fórmula, sino de la fórmula junto con las dos topologías. Más abiertos en el dominio, o menos en el codominio, facilitan la continuidad.

## 12. C. ¿Es homeomorfismo? La lista

**[11:12]** Lista C: homeomorfismos. Hay que comprobar tres cosas: f es biyectiva, f es continua, y la inversa es continua. Lo tercero equivale, para una biyección continua, a que f sea abierta, o a que sea cerrada.

**[11:32]** Dos atajos. Uno: una biyección continua de un compacto en un Hausdorff es automáticamente homeomorfismo. Dos: en espacios finitos, una biyección es homeomorfismo si y solo si lleva la lista de abiertos exactamente sobre la lista de abiertos.

**[11:53]** Para refutar que dos espacios sean homeomorfos, basta un invariante que difiera: número de abiertos, tamaños de los abiertos minimales, ser T uno o Hausdorff, conexión, compacidad, o el número de componentes al quitar un punto.

## 13. C. Ejemplo en ℝ: el intervalo (-1,1) es homeomorfo a ℝ

**[12:13]** Ejemplo en los reales. f de menos uno uno en R, f de x igual a x sobre uno menos valor absoluto de x. Proponemos como inversa g de y igual a y sobre uno más valor absoluto de y. Primero, g lleva R dentro de menos uno uno, porque el valor absoluto de y sobre uno más valor absoluto de y es menor que uno.

**[12:38]** Segundo, g de f de x es x: el numerador es x sobre uno menos valor absoluto de x, y el denominador, uno más valor absoluto de x sobre uno menos valor absoluto de x, que es uno sobre uno menos valor absoluto de x. El cociente es x. De la misma manera, f de g de y es y. Así f es biyectiva con inversa g.

**[13:04]** Tercero, f y g son cocientes de funciones continuas con denominadores que no se anulan, luego continuas. Conclusión: menos uno uno es homeomorfo a R. En particular, ser acotado no es una propiedad topológica.

## 14. C. Biyecciones continuas que no son homeomorfismos

**[13:23]** Primer contraejemplo: la identidad de R con la topología discreta en R con la usual. Es biyectiva y continua, porque en el dominio todo conjunto es abierto. Pero su inversa no es continua: el singulete cero es abierto en la discreta y no en la usual.

**[13:45]** Segundo: la función de cero, dos pi, cerrado abierto, en la circunferencia, t va a coseno de t, seno de t. Es biyectiva y continua. No es homeomorfismo; de hecho los espacios no son homeomorfos, porque la circunferencia es compacta y el intervalo no. Concretamente, la inversa falla en el punto uno cero: puntos cercanos a uno cero por debajo vienen de t cercanos a dos pi, no de cero.

**[14:18]** La lección: en la lista C, el punto tres no es decorativo. Y el atajo del compacto en un Hausdorff no se aplica aquí porque el dominio no es compacto.

## 15. C. Ejemplo finito: comparar listas de abiertos

**[14:31]** Ejemplo finito. En a, b, c, la cadena vacío, a, a b, X. En uno, dos, tres, la cadena vacío, tres, dos tres, Y. Un homeomorfismo debe llevar el único abierto de un punto al único abierto de un punto: a va a tres. El único de dos puntos al único de dos puntos: a b va a dos tres, luego b va a dos, y c a uno.

**[15:00]** En cambio, tau tres tiene cinco abiertos y tau uno tiene cuatro. No hay biyección entre las listas: X con tau uno no es homeomorfo a Y con tau tres. No hace falta probar ninguna de las seis biyecciones.

## 16. D. Axiomas de separación: qué revisar

**[15:18]** Lista D: axiomas de separación. Recordamos el convenio del curso: regular y normal no incluyen T uno. La tabla resume qué hay que revisar en general, y el atajo en espacios finitos. T cero: separar en una dirección; en finitos, abiertos minimales distintos. T uno: los puntos son cerrados; en finitos, equivale a topología discreta. T dos: entornos disjuntos; en finitos, también discreta.

**[15:55]** Regular: cada punto con cada cerrado que no lo contiene; en finitos, U sub x no corta a U sub F, donde U sub F es la unión de los U sub y con y en F, el menor abierto que contiene a F. Normal: cada par de cerrados disjuntos; en finitos, U sub F no corta a U sub G. T tres y T cuatro: agregar T uno.

**[16:22]** Dos observaciones. Si no existen dos cerrados no vacíos disjuntos, la normalidad se cumple de forma vacua; los pares con el vacío siempre se separan con X y vacío. Y siempre conviene declarar el convenio antes de responder.

## 17. D. El criterio U_F ∩ U_G=∅ (espacios finitos)

**[16:42]** Justifiquemos el atajo. Lema: en un espacio finito, dos conjuntos F y G se separan con abiertos disjuntos si y solo si U sub F y U sub G son disjuntos.

**[16:56]** Hacia la derecha: si U es abierto y contiene a F, contiene a cada punto y de F, luego contiene a cada minimal U sub y, y por tanto a su unión, U sub F. Igual V contiene a U sub G. Como U y V son disjuntos, también lo son U sub F y U sub G.

**[17:16]** Con F igual a un punto x se obtiene el criterio de regularidad. Además lo comprobamos por computadora en todas las topologías de hasta cuatro puntos: el criterio coincide siempre con la definición.

## 18. D. Ejemplo 1: T₀ y normal, pero no regular

**[17:33]** Ejemplo uno. En a, b, c, la topología vacío, a, b, a b, X. Abiertos minimales: U a es a, U b es b, U c es X. Los cerrados son X, b c, a c, c y vacío.

**[17:51]** T cero: los tres minimales son distintos. Sí. T uno: el minimal de c es X, no c; no es discreta. No.

**[18:03]** Regular: a no está en el cerrado b c. U sub b c es U b unión U c, que es X, y corta a U a. No es regular. Normal: todos los cerrados no vacíos contienen a c, así que no hay dos cerrados no vacíos disjuntos. Es normal, de forma vacua.

## 19. D. Ejemplo 2: T₀ y ni siquiera normal

**[18:25]** Ejemplo dos. En a, b, c, la topología vacío, a, a b, a c, X. Minimales: U a es a, U b es a b, U c es a c. Cerrados: X, b c, c, b, vacío.

**[18:43]** T cero: los minimales son distintos. Sí. Normal: b y c son cerrados disjuntos, pero U b y U c se cortan en a. No es normal. Tampoco es regular: b no está en el cerrado c, y U b corta a U c.

**[19:02]** El punto a está en todos los abiertos no vacíos, y por eso impide separar. Es la topología del punto particular a en tres puntos. Por computadora: de las diecinueve topologías T cero de tres puntos, solo tres no son normales, y son de esta forma.

## 20. D. Ejemplo infinito: la cofinita es T₁ y no T₂

**[19:23]** Ejemplo infinito. X infinito con la topología cofinita. T uno: el complemento de un punto es cofinito, luego abierto; así cada punto es cerrado.

**[19:38]** No es T dos: si U y V son abiertos no vacíos, el complemento de su intersección es la unión de sus complementos, que es finita. Como X es infinito, la intersección no puede ser vacía. Dos abiertos no vacíos siempre se cortan: no hay entornos disjuntos.

**[20:01]** Comparación con los métricos: en un espacio métrico, las bolas de radio la mitad de la distancia son disjuntas, por la desigualdad triangular, y la función distancia a un conjunto separa cerrados. Todo métrico es T cuatro. Y la K topología de los reales, vista en el capítulo quince, es T dos sin ser regular.

## 21. Errores frecuentes

**[20:28]** Errores frecuentes. Uno: en familias infinitas, comprobar solo uniones de dos. Dos: confundir continua con abierta. Continua habla de preimágenes de abiertos; abierta, de imágenes. Tres: concluir homeomorfismo con solo biyectiva y continua.

**[20:52]** Cuatro: probar T uno con un solo par de puntos, o en una sola dirección; hay que cubrir todos los pares, en las dos direcciones. Cinco: olvidar el convenio sobre regular y normal, o el caso vacuo. Seis: olvidar que la continuidad y la separación dependen de la topología elegida, no solo del conjunto.

## 22. Prácticas propuestas

**[21:18]** Prácticas propuestas. Uno: decida si la familia vacío, R, y los intervalos menos a, a, con a positivo, es topología en R. Pista: piense en la unión de todos ellos.

**[21:34]** Dos: en a, b, c, d, con la topología vacío, a, b, a b, X, estudie T cero, T uno, regular y normal con los atajos finitos.

**[21:49]** Tres: pruebe que la función x sobre uno más valor absoluto de x es un homeomorfismo de R sobre menos uno uno, y use la composición para mostrar que dos intervalos abiertos cualesquiera son homeomorfos. Cuatro: halle todas las funciones continuas del espacio de Sierpiński en sí mismo.

## 23. Resumen

**[22:12]** Resumen. A: para una topología, revise vacío y X, uniones arbitrarias e intersecciones de dos; en familias finitas, solo pares no encajados. B: para continuidad, preimágenes de básicos, o el criterio de los abiertos minimales, o épsilon delta. C: para homeomorfismo, biyección, continuidad y continuidad de la inversa; para refutar, un invariante.

**[22:46]** D: para separación, use la tabla; en finitos, abiertos minimales distintos para T cero, discreta para T uno, y el criterio U sub F disjunto de U sub G para regular y normal. Y siempre: demostrar exige todos los casos; refutar, un solo contraejemplo.

*Duración total: 23 min 10 s.*
