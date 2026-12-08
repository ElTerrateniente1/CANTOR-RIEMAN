# Guion del video: De la integral de Riemann al análisis funcional

Duración: 12 min 45 s. Voz: síntesis neural (Kokoro, voz `em_alex`, español). Subtítulos en `Riemann_a_Analisis_Funcional.srt`.

## 1. De la integral de Riemann al análisis funcional  (0:00)

- `00:00` Hola.
- `00:01` En este video voy a contar, con mis palabras, lo que necesitamos de la integral de Riemann y cómo, casi sin darnos cuenta, nos lleva al análisis funcional.
- `00:10` La ruta es esta:
- `00:12` primero las sumas de Darboux y el criterio de integrabilidad;
- `00:15` después las integrales en varias variables;
- `00:18` y al final vamos a reinterpretar todo como espacios de funciones, normas y operadores.
- `00:24` Todo lo que aparece aquí está demostrado en el solucionario de los veinte problemas, en los apuntes desarrollados y en la guía que acompañan a este video.

## 2. Particiones y sumas de Darboux  (0:34)

- `00:35` Empecemos en una variable.
- `00:37` Tomamos una función acotada en un intervalo y lo partimos con una partición:
- `00:42` una cantidad finita de puntos ordenados.
- `00:45` En cada subintervalo miramos el ínfimo y el supremo de la función.
- `00:49` El ínfimo por la longitud da un rectángulo que queda por debajo de la gráfica;
- `00:54` el supremo, uno que queda por encima.
- `00:57` Sumando obtenemos la suma inferior, L de f y P, y la suma superior, U de f y P.
- `01:02` En los problemas en varias variables las escribimos con s minúscula y S mayúscula.
- `01:08` Por ejemplo, para x al cuadrado en el intervalo de cero a uno, con ocho subintervalos, la suma inferior es treinta y cinco sobre ciento veintiocho y la superior cincuenta y uno sobre ciento veintiocho.
- `01:20` Un tercio queda en medio.

## 3. Refinar: el Lema 1  (1:23)

- `01:24` ¿Qué pasa si agregamos puntos a la partición?
- `01:27` Ese es el Lema uno:
- `01:29` al refinar, la suma inferior no baja y la superior no sube.
- `01:33` La razón es simple:
- `01:35` el ínfimo sobre un pedazo más pequeño es mayor o igual que el ínfimo sobre todo el intervalo.
- `01:40` Con el supremo pasa al revés.
- `01:43` Miren cómo, al duplicar los puntos, la diferencia entre la suma superior y la inferior se va a cero.
- `01:49` Para x al cuadrado con particiones uniformes, esa diferencia es exactamente uno sobre n.
- `01:56` Y una consecuencia importante:
- `01:58` cualquier suma inferior es menor o igual que cualquier suma superior, aunque vengan de particiones distintas.
- `02:05` Basta pasar por la partición común.

## 4. El criterio de integrabilidad  (2:08)

- `02:09` Una función acotada es integrable si el supremo de las sumas inferiores coincide con el ínfimo de las sumas superiores.
- `02:16` En la práctica usamos el criterio épsilon partición:
- `02:20` la función es integrable si y sólo si, para cada épsilon positivo, existe una partición donde la suma superior menos la inferior es menor que épsilon.
- `02:29` Hay un detalle fino en la demostración.
- `02:32` La partición que aproxima la integral inferior y la que aproxima la superior pueden ser distintas.
- `02:38` La solución es tomar su refinamiento común, que mejora a las dos a la vez.
- `02:43` Con este criterio salen los teoremas clásicos:
- `02:46` las funciones continuas son integrables por la continuidad uniforme, y las monótonas también, porque la diferencia se vuelve una suma telescópica.

## 5. Varias variables: particiones rectangulares  (2:56)

- `02:56` En R n todo funciona igual, pero con rectángulos.
- `02:59` Una partición es un producto de particiones de cada lado, y los bloques son pequeños rectángulos.
- `03:06` Cuidado con la partición común.
- `03:08` Si unimos los bloques de dos particiones, se solapan y cubren todo dos veces.
- `03:13` Si unimos sólo los vértices, faltan puntos.
- `03:16` Lo correcto es unir coordenada por coordenada.
- `03:19` Así obtenemos una malla que refina a las dos.
- `03:23` Por ejemplo, para x al cuadrado más y al cuadrado en el cuadrado unidad, con la malla uniforme de n por n, la suma superior menos la inferior da exactamente dos sobre n, y la integral es dos tercios.

## 6. Discontinuidades y medida cero  (3:36)

- `03:37` ¿Qué pasa con las funciones discontinuas?
- `03:39` Tomemos la indicadora del triángulo donde x más y es menor o igual que uno.
- `03:45` Los bloques que están dentro cuentan en las dos sumas.
- `03:48` Los que cortan la frontera sólo cuentan en la superior.
- `03:51` Son dos n menos uno bloques, con área total menor que dos sobre n.
- `03:56` Entonces la diferencia tiende a cero y la integral es un medio, el área del triángulo.
- `04:01` Con la diagonal pasa lo mismo:
- `04:03` tres n menos dos bloques, cuya área se va a cero.
- `04:07` La idea general es el criterio de Lebesgue:
- `04:10` una función acotada es integrable exactamente cuando el conjunto de sus discontinuidades tiene medida cero.
- `04:16` Rectas, curvas continuas y conjuntos numerables tienen medida cero.

## 7. La función de Dirichlet  (4:22)

- `04:22` Ahora el contraejemplo famoso:
- `04:25` la función que vale uno cuando las dos coordenadas son racionales, y cero en otro caso.
- `04:30` En cualquier bloque, por pequeño que sea, hay puntos con coordenadas racionales y puntos con una coordenada irracional.
- `04:37` Así que el ínfimo siempre es cero y el supremo siempre es uno.
- `04:42` Toda suma inferior vale cero y toda suma superior vale uno, por mucho que refinemos:
- `04:47` la función de Dirichlet no es integrable de Riemann.
- `04:50` Guarden este ejemplo, porque más adelante explica por qué necesitamos espacios completos.

## 8. Fubini y una advertencia  (4:57)

- `04:57` Para calcular integrales dobles usamos Fubini:
- `05:01` si la función es integrable en el rectángulo, la integral doble es la integral de las integrales de sección.
- `05:07` Así salen, por ejemplo, treinta y dos tercios para x al cuadrado por y en el rectángulo de cero a dos por uno a tres, y tres veinteavos para x más y en la región entre la parábola y la recta.
- `05:19` Pero hay que tener cautela.
- `05:21` La existencia de la integral doble no garantiza que cada sección sea integrable.
- `05:26` Si la función vale uno en los puntos racionales de la recta x igual a un medio, la integral doble es cero, pero esa sección es la función de Dirichlet.
- `05:36` Fubini se salva usando las integrales inferior y superior de cada sección.
- `05:41` Las secciones existen para casi todo x, no necesariamente para todo.

## 9. El puente: la integral es un funcional  (5:46)

- `05:47` Y aquí viene el puente.
- `05:48` Miremos la integral como una máquina que recibe una función y devuelve un número.
- `05:54` Esa máquina es lineal:
- `05:56` la integral de alfa f más beta g es alfa por la integral de f más beta por la integral de g.
- `06:01` Eso fue el problema trece.
- `06:04` Es positiva y además acotada:
- `06:06` el valor absoluto de la integral es a lo sumo el volumen por el supremo de la función.
- `06:11` Eso fue el problema doce.
- `06:13` En lenguaje de análisis funcional, la integral es un funcional lineal continuo, de norma igual al volumen.
- `06:20` Y es continua con la convergencia uniforme:
- `06:23` si f n converge uniformemente a f, entonces f es integrable y las integrales convergen.

## 10. Donde Riemann se queda corto: completitud  (6:30)

- `06:31` Pero con límites puntuales la integral de Riemann falla.
- `06:34` Enumeremos los racionales y tomemos la indicadora de los primeros n.
- `06:39` Cada una tiene integral cero.
- `06:41` Sin embargo, el límite es la función de Dirichlet, que no es integrable.
- `06:45` El espacio de funciones integrables de Riemann no es cerrado bajo límites.
- `06:50` Pasa algo parecido con la norma uno, la integral del valor absoluto.
- `06:55` Estas rampas continuas forman una sucesión de Cauchy, pero su límite es un escalón.
- `07:00` Al espacio le faltan puntos:
- `07:02` no es completo.
- `07:04` La integral de Lebesgue repara exactamente esto.
- `07:07` El espacio L uno es completo, y es la completación de las funciones continuas con la norma uno.

## 11. Normas y espacios de Banach  (7:14)

- `07:14` Formalicemos.
- `07:16` Una norma mide el tamaño de un vector:
- `07:18` vale cero sólo en el cero, saca los escalares en valor absoluto y cumple la desigualdad triangular.
- `07:25` En el plano, las normas p tienen bolas unidad distintas:
- `07:29` un rombo para p igual a uno, el círculo para p igual a dos y un cuadrado para infinito.
- `07:34` En dimensión finita todas las normas son equivalentes.
- `07:38` En dimensión infinita no.
- `07:40` Las potencias x a la n tienen norma del supremo igual a uno, pero norma uno igual a uno sobre n más uno, que tiende a cero.
- `07:48` Ninguna constante compara las dos normas.
- `07:51` Un espacio normado donde toda sucesión de Cauchy converge se llama espacio de Banach.
- `07:57` Las funciones continuas con la norma del supremo forman un espacio de Banach;
- `08:01` con la norma uno, no.

## 12. Espacios de Hilbert y Fourier  (8:04)

- `08:05` Cuando la norma viene de un producto interno tenemos geometría:
- `08:09` ángulos, ortogonalidad y proyecciones.
- `08:11` Si además el espacio es completo, se llama espacio de Hilbert, como L dos.
- `08:16` El teorema de la proyección dice que en un subespacio cerrado siempre hay un punto más cercano, y que el error es ortogonal al subespacio.
- `08:25` Con una base ortonormal, cada función se escribe como su serie de Fourier.
- `08:29` Aquí la onda cuadrada:
- `08:31` las sumas parciales convergen en energía, aunque cerca del salto persiste el pico de Gibbs.
- `08:37` Y la igualdad de Parseval convierte energía en coeficientes.
- `08:41` Con la onda cuadrada sale que la suma de los inversos de los cuadrados impares es pi al cuadrado sobre ocho.

## 13. Operadores acotados: Volterra  (8:48)

- `08:49` Un operador lineal entre espacios normados es continuo si y sólo si es acotado:
- `08:54` existe una constante C tal que la norma de T x es menor o igual que C por la norma de x.
- `09:00` El ejemplo central viene del teorema ocho de los apuntes:
- `09:04` el operador de Volterra, que manda f a su integral desde a hasta x.
- `09:08` Es acotado, y convierte funciones discontinuas en continuas.
- `09:13` La derivada, en cambio, no es acotada con la norma del supremo:
- `09:17` seno de n x tiene norma uno, pero su derivada tiene norma n.
- `09:21` Con Volterra podemos resolver ecuaciones integrales.
- `09:25` La serie de Neumann suma las potencias del operador, y como la norma de V a la n es a lo sumo el largo a la n sobre n factorial, la serie converge siempre.
- `09:34` Para la ecuación u igual a uno más la integral de u, la solución es e a la x.

## 14. El dual y Hahn–Banach  (9:40)

- `09:41` El dual de un espacio es el conjunto de sus funcionales lineales continuos.
- `09:45` En un espacio de Hilbert, el teorema de Riesz dice que todo funcional continuo es un producto interno con un vector fijo.
- `09:53` En L dos, eso es integrar contra una función.
- `09:56` En las funciones continuas, el teorema de representación de Riesz dice que todo funcional continuo es una integral de Riemann Stieltjes.
- `10:04` Las sumas de Riemann vuelven a aparecer.
- `10:08` Y el teorema de Hahn Banach permite extender funcionales controlados por una función sublineal.
- `10:13` La integral superior es sublineal, así que la integral de Riemann se puede extender, de manera lineal y positiva, a todas las funciones acotadas.
- `10:22` Otra idea clave es el lema de Riemann Lebesgue:
- `10:25` la integral de una función integrable por seno de n x tiende a cero.
- `10:30` Las oscilaciones rápidas se cancelan;
- `10:32` eso es convergencia débil.

## 15. Los grandes teoremas  (10:36)

- `10:36` En espacios de Banach, gracias al teorema de Baire, tenemos tres grandes teoremas.
- `10:41` El de acotación uniforme:
- `10:43` si una familia de operadores está acotada en cada punto, está acotada en norma.
- `10:48` Con él se prueba que existe una función continua cuya serie de Fourier diverge en un punto, porque las constantes de Lebesgue crecen como el logaritmo de n.
- `10:58` El de la aplicación abierta:
- `11:00` un operador acotado y sobreyectivo entre espacios de Banach es abierto, y si es biyectivo su inversa es acotada.
- `11:07` Y el del gráfico cerrado:
- `11:09` un operador con gráfico cerrado entre espacios de Banach es acotado.
- `11:13` La derivada tiene gráfico cerrado pero no es acotada, y no hay contradicción, porque su dominio con la norma del supremo no es completo.

## 16. Operadores compactos y espectro  (11:22)

- `11:23` Por último, los operadores compactos:
- `11:25` los que mandan conjuntos acotados en conjuntos relativamente compactos.
- `11:30` En dimensión infinita la bola unidad no es compacta, así que esta propiedad es valiosa.
- `11:36` Por el teorema de Arzelà Ascoli, los operadores integrales con núcleo continuo son compactos.
- `11:42` Volterra también lo es, y su espectro es sólo el cero.
- `11:45` Para compactos autoadjuntos vale el teorema espectral:
- `11:49` hay una base de autovectores.
- `11:51` Para el núcleo mínimo de x e y, los autovectores son senos y los autovalores son uno sobre, k menos un medio, al cuadrado, por pi al cuadrado.
- `12:00` Y su suma da un medio, que es justamente la integral del núcleo sobre la diagonal.
- `12:05` La suma de Parseval de la onda cuadrada aparece otra vez.

## 17. Resumen: el diccionario  (12:10)

- `12:10` Resumiendo:
- `12:12` las sumas de Darboux nos dieron un funcional lineal, positivo y acotado.
- `12:16` Sus fallas con los límites nos llevaron a la completitud, a Lebesgue y a los espacios de Banach y de Hilbert.
- `12:22` El teorema ocho se volvió el operador de Volterra, la integral superior nos dio Hahn Banach, y Fubini nos dio los operadores con núcleo.
- `12:31` Para estudiar:
- `12:32` resuelvan primero los veinte problemas con el solucionario, luego lean la guía con el diccionario entre Riemann y análisis funcional, y hagan los diez ejercicios del final.
- `12:42` Gracias por ver.

