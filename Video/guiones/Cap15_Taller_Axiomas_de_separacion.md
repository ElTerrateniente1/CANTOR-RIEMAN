# Capítulo 15. Taller de axiomas de separación

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo quince: el taller de axiomas de separación. Son siete implicaciones, y en cada una hay que decidir si es verdadera, y entonces demostrarla, o falsa, y entonces dar un contraejemplo. Veremos que casi todas se refutan con espacios de dos o tres puntos, salvo una, que exige un espacio infinito. Y veremos que dos de las respuestas dependen del convenio sobre qué significan regular y normal.

## 2. Plan del video

**[00:33]** El plan. Primero, el enunciado, un repaso de la escala de separación y el convenio que usaremos. Luego, tres herramientas para espacios finitos, que nos darán los contraejemplos.

**[00:50]** Después, los siete ejercicios, uno por uno. El sexto, T dos implica T tres, se lleva tres diapositivas: es el único que necesita un espacio infinito, la K topología de los reales. Cerramos con la tabla de respuestas y las prácticas.

## 3. Enunciado

**[01:12]** El enunciado. Sea tau una topología sobre un conjunto X no vacío. Si la implicación se verifica, presente una demostración; de lo contrario, un contraejemplo. Uno: T cero implica T uno. Dos: si tau es tau sub X, el espacio es T uno. Tres: normal implica regular. Cuatro: si A y B son disjuntos, X, vacío, A, B es una topología.

**[01:45]** Cinco: T cuatro implica T tres. Seis: T dos implica T tres. Siete: regular implica T uno.

## 4. Recordatorio: la escala de separación

**[01:57]** Repaso. T cero: para dos puntos distintos hay un abierto que contiene a uno y no al otro. T uno: para cada uno de los dos puntos hay un abierto que lo contiene y no contiene al otro; equivale a que los singuletes sean cerrados. T dos, o Hausdorff: los dos puntos tienen entornos abiertos disjuntos.

**[02:23]** Regular: un punto y un cerrado que no lo contiene se separan con abiertos disjuntos. Normal: dos cerrados disjuntos se separan con abiertos disjuntos. T tres es regular más T uno; T cuatro es normal más T uno.

**[02:42]** Cuidado con el convenio. Usamos el del capítulo once, que es el único que da sentido a que el taller pregunte por separado normal implica regular, y T cuatro implica T tres. En Munkres, regular y normal ya incluyen la condición de que los puntos sean cerrados; en el catálogo de Steen y Seebach los nombres T tres y regular aparecen intercambiados respecto a este convenio. Los ejercicios tres y siete cambian de respuesta según el convenio.

## 5. Herramientas para espacios finitos

**[03:17]** Tres herramientas para espacios finitos, demostradas en el capítulo once. Primera: un espacio finito T uno es discreto. En efecto, todo subconjunto es finito, luego unión finita de puntos cerrados, luego cerrado; y su complemento también: todo subconjunto es abierto.

**[03:42]** Segunda: un espacio finito es regular si y solo si todo abierto es cerrado, si y solo si los abiertos minimales forman una partición. Tercera, en general: si los únicos abiertos que contienen a un punto o a un cerrado son grandes, no hay separación posible. La técnica será buscar contraejemplos mínimos, de dos o tres puntos.

## 6. Ejercicio 1: T₀ ⇒ T₁ es falso

**[04:10]** Ejercicio uno. Falso. Contraejemplo: el espacio de Sierpiński, dos puntos a y b, con abiertos vacío, a, y X. Es topología: la unión de a con X es X, y su intersección es a.

**[04:27]** Es T cero: para el único par de puntos, el abierto a contiene a a y no a b.

**[04:34]** No es T uno: haría falta un abierto que contenga a b y no a a. Pero el único abierto que contiene a b es X, que contiene a a. Dicho de otro modo, el singulete a no es cerrado, porque su complemento b no es abierto.

**[04:52]** Respuesta: falso. T cero separa en una dirección; T uno exige separar en las dos. En espacios finitos, T cero equivale a que los abiertos minimales de puntos distintos sean distintos, y T uno equivale a la topología discreta.

## 7. Ejercicio 2: τ=τ_X ⇒ T₁

**[05:12]** Ejercicio dos. El enunciado no define tau sub X. Lo leemos como la topología discreta, la de todos los subconjuntos, la misma lectura que en el problema diez de la parte tres del taller dos. Como la respuesta depende de la lectura, analizaremos también las otras.

**[05:35]** Con la discreta es verdadero. Sean x distinto de y. El singulete x es abierto, contiene a x y no a y; y el singulete y contiene a y y no a x. Es T uno. De hecho es T cuatro: los singuletes son disjuntos, y dos cerrados disjuntos son abiertos y se separan a sí mismos.

**[05:58]** Respuesta: verdadero, con tau sub X la discreta.

## 8. Ejercicio 2: otras lecturas de τ_X

**[06:04]** Otras lecturas. Si tau sub X fuera la topología indiscreta, vacío y X, la implicación sería falsa en cuanto X tenga dos puntos: el único abierto que contiene a x es X, que también contiene a y. Con un solo punto sería verdadera de forma trivial.

**[06:26]** Si fuera la topología del punto particular p, formada por el vacío y los conjuntos que contienen a p, también sería falsa con dos o más puntos: todo abierto no vacío contiene a p, así que ningún abierto contiene a un x distinto de p sin contener a p.

**[06:47]** Moraleja: la respuesta al ejercicio dos depende de la lectura del símbolo. Con la discreta, que es la lectura más natural, es verdadero. Al entregar el taller conviene escribir explícitamente qué se entiende por tau sub X.

## 9. Ejercicio 3: normal ⇒ regular es falso

**[07:05]** Ejercicio tres. Falso con el convenio del taller. De nuevo Sierpiński. Sus cerrados son X, b, que es el complemento de a, y vacío.

**[07:20]** Es normal: en cualquier par de cerrados disjuntos uno de ellos es vacío, porque b y X se cortan. Y un par formado por F y vacío se separa con X y vacío.

**[07:34]** No es regular: el punto a no está en el cerrado b. Un abierto que contenga a b es X, que contiene a a. No hay abiertos disjuntos que separen a de b.

**[07:46]** Por qué falla: la normalidad separa cerrados, y para separar el punto a como cerrado haría falta que a fuera cerrado, lo que es T uno. Con T uno sí vale: es el ejercicio cinco. Con el convenio de Munkres, donde normal incluye T uno, la respuesta sería verdadero. Por computadora: de las veintinueve topologías de tres puntos, veintiuna son normales sin ser regulares.

## 10. Ejercicio 4: A ∩ B=∅ ⇒ {X,∅,A,B} topología

**[08:17]** Ejercicio cuatro. Falso. Contraejemplo: X igual a uno, dos, tres; A igual a uno; B igual a dos. Son disjuntos. Pero la unión, uno dos, no está en la familia: falla el axioma de uniones.

**[08:37]** Cuándo sí. Por el teorema del problema trece de la parte tres, con A y B disjuntos la familia es topología si y solo si A unión B es X, es decir, son complementarios, o uno de los dos es vacío, y entonces están encajados. La implicación correcta es: si A y B son disjuntos y su unión es X, la familia es topología. En ese caso A y B son a la vez abiertos y cerrados.

## 11. Ejercicio 5: T₄ ⇒ T₃ es verdadero

**[09:09]** Ejercicio cinco. Verdadero. Sea X un espacio T cuatro: normal y T uno. Ya es T uno; falta ver que es regular. Sean F un cerrado y x un punto fuera de F.

**[09:25]** Paso clave: como X es T uno, el singulete x es cerrado. Además es disjunto de F, porque x no está en F.

**[09:37]** La normalidad, aplicada a los cerrados disjuntos x y F, da abiertos disjuntos U que contiene a x y V que contiene a F. Eso es exactamente la regularidad. Luego X es T tres.

**[09:53]** Respuesta: verdadero. El paso clave es el cuatro: sin T uno, el punto no es cerrado y la normalidad no se puede aplicar, que es lo que pasó en el ejercicio tres. Por computadora, en tres puntos la única topología T cuatro es la discreta, que también es T tres.

## 12. Ejercicio 6: T₂ ⇒ T₃ es falso; ¿por qué no sirve un finito?

**[10:16]** Ejercicio seis. Falso, pero el contraejemplo tiene que ser infinito. En efecto, un espacio finito T dos es T uno, luego discreto, y la discreta es T tres. Tampoco puede ser métrico, porque los métricos son T cuatro. Hay que salir de las topologías usuales.

**[10:40]** El contraejemplo: la K topología de los reales. K es el conjunto de los números uno sobre n, con n natural. La base está formada por los intervalos abiertos a b, y por los conjuntos a b menos K. Es decir, a los abiertos usuales se añaden los intervalos agujereados en los puntos de K.

**[11:04]** Hay que probar dos cosas: que R K es Hausdorff, y que no es regular. Así no es T tres.

## 13. Ejercicio 6: ℝ_K es Hausdorff

**[11:14]** R K es Hausdorff. Todo intervalo a b es básico en R K, así que la topología de R K contiene a la usual: es más fina. Si x es menor que y, con r igual a la mitad de la distancia, los intervalos de radio r alrededor de x y de y son abiertos disjuntos de R K.

**[11:36]** Observación general: una topología más fina que una Hausdorff es Hausdorff, porque los mismos abiertos disjuntos siguen sirviendo. La regularidad, en cambio, no se hereda al afinar: al haber más abiertos hay también más cerrados que separar.

## 14. Ejercicio 6: ℝ_K no es regular

**[11:57]** R K no es regular. Primero, K es cerrado: su complemento es la unión de todos los a b menos K, que son básicos. Cero no está en K. Supongamos, por reducción al absurdo, abiertos disjuntos U que contiene a cero y V que contiene a K.

**[12:17]** U contiene un básico que contiene a cero: un a b, o un a b menos K, con a menor que cero menor que b. En ambos casos, a b menos K está dentro de U. Tomemos n con uno sobre n menor que b. Como uno sobre n está en V, hay un básico W con uno sobre n en W dentro de V; necesariamente W es un intervalo c d, porque los agujereados no contienen a uno sobre n.

**[12:48]** El intervalo c d intersección a b es un intervalo abierto que contiene a uno sobre n, así que contiene un irracional z, que no está en K. Entonces z está en a b menos K, dentro de U, y en c d, dentro de V. U y V se cortan: contradicción. Cero y K no se pueden separar.

**[13:11]** Respuesta: falso. R K es T dos y no es regular, luego no es T tres. Hay otros contraejemplos clásicos, pero R K es el más sencillo de comprobar. Ojo: el plano de Niemytzki no sirve aquí, porque sí es regular, e incluso completamente regular.

## 15. Ejercicio 7: regular ⇒ T₁ es falso

**[13:34]** Ejercicio siete. Falso con el convenio del taller. Contraejemplo: tres puntos con la topología de partición, vacío, a, b c, y X. Sus cerrados son X, b c, a y vacío: todo abierto es cerrado.

**[13:54]** Es regular: si x no está en un cerrado F no vacío, F es uno de los bloques y x está en el otro; los dos bloques son abiertos disjuntos que los separan. Si F es vacío, sirven X y vacío. No es T uno: todo abierto que contiene a b contiene a c.

**[14:16]** Un contraejemplo aún más simple: un espacio indiscreto de dos puntos. Sus únicos cerrados son vacío y X, así que la regularidad se cumple de forma vacua, y no es ni siquiera T cero.

## 16. Ejercicio 7: qué cambia con otros convenios

**[14:32]** Con otros convenios cambia la respuesta. Con Munkres, regular incluye que los puntos sean cerrados: la implicación es verdadera por definición. Con Steen y Seebach, regular es separación punto cerrado más T cero, y también es verdadera: regular más T cero implica T dos, que implica T uno.

**[14:58]** Veamos por qué regular más T cero implica T dos. Sean x distinto de y. Por T cero hay un abierto W que contiene a uno de los dos y no al otro; renombrando, y está en W y x no. Entonces x está en el cerrado F, complemento de W, e y no está en F. La regularidad separa y de F con abiertos disjuntos: U que contiene a y, y V que contiene a F, y por tanto a x. Es T dos.

**[15:30]** Por eso el taller pregunta precisamente esto: obliga a fijarse en el convenio. Al responder, declare siempre qué definición está usando.

## 17. Tabla de respuestas del taller

**[15:43]** La tabla final. Uno, T cero implica T uno: falso, Sierpiński. Dos: verdadero con tau sub X la discreta; falso con la indiscreta. Tres, normal implica regular: falso, Sierpiński, con el convenio del taller. Cuatro: falso, dos singuletes en tres puntos.

**[16:09]** Cinco, T cuatro implica T tres: verdadero, porque los puntos son cerrados y se aplica la normalidad. Seis, T dos implica T tres: falso, con la K topología; ningún finito sirve. Siete, regular implica T uno: falso, con un indiscreto o una partición, aunque verdadero con Munkres o Steen y Seebach.

## 18. Prácticas propuestas

**[16:38]** Prácticas propuestas. Uno: demuestre o refute T uno implica T cero, T dos implica T uno, T tres implica T dos, y regular implica normal. Pista: las tres primeras son verdaderas; la última es falsa, con el plano de Sorgenfrey, que es T tres y no normal.

**[17:02]** Dos: pruebe que un subespacio de un regular es regular, y que un subespacio de un T cero es T cero. ¿Es todo subespacio de un normal, normal? Pista: no en general; sí si el subespacio es cerrado.

**[17:21]** Tres: en a b c, encuentre todas las topologías T cero, y diga cuáles son normales. Pista: corresponden a los órdenes parciales en tres elementos, y son diecinueve; de ellas, dieciséis son normales. Compruebe su lista con el script de verificación de la guía.

## 19. Resumen

**[17:44]** Resumen. De las siete implicaciones, dos son verdaderas: tau sub X discreta implica T uno, y T cuatro implica T tres. Las otras cinco son falsas, y los contraejemplos son mínimos: Sierpiński, dos singuletes en tres puntos, un indiscreto o una partición. Solo T dos no implica T tres necesita un espacio infinito: la K topología.

**[18:15]** Las respuestas tres y siete dependen del convenio sobre regular y normal; con el del taller son falsas. Con este capítulo termina la serie: de Cantor y Riemann a los axiomas de separación. Gracias por acompañarnos.

*Duración total: 18 min 34 s.*
