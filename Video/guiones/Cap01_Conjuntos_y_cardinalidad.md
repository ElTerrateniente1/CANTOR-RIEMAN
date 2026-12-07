# Capítulo 1. Conjuntos, funciones y cardinalidad

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo uno: conjuntos, funciones y cardinalidad. Aquí reunimos las herramientas conjuntistas del curso: imagen e imagen inversa, que serán la base de la continuidad; relaciones de equivalencia, base de los cocientes; y cardinalidad, con los tres resultados de Cantor que citan los documentos históricos del repositorio.

## 2. Plan del video

**[00:27]** El plan tiene cinco partes. Primero, imagen e imagen inversa, y por qué la preimagen se porta mejor que la imagen. Segundo, relaciones de equivalencia y particiones. Tercero, cardinalidad: finito, numerable, no numerable.

**[00:49]** Cuarto, los resultados de Cantor de 1874: los números algebraicos son numerables y los reales no, con dos demostraciones. Quinto, el teorema de Cantor sobre el conjunto de partes, el teorema de Cantor Schröder Bernstein y la sorprendente equipotencia entre el segmento y el cuadrado.

## 3. Imagen e imagen inversa

**[01:14]** Sea f una función de X en Y. Para A contenido en X, la imagen f de A es el conjunto de los f de a con a en A. Para B contenido en Y, la imagen inversa, o preimagen, f a la menos uno de B, es el conjunto de los x de X cuya imagen cae en B.

**[01:35]** Atención: la preimagen está definida para cualquier función, aunque no sea biyectiva. No es la imagen por una función inversa. Por ejemplo, para f de x igual a x al cuadrado en los reales, la preimagen del intervalo de uno a cuatro, cerrado, es la unión de menos dos a menos uno con uno a dos.

**[02:00]** En el capítulo seis definiremos la continuidad así: f es continua si la preimagen de todo abierto es abierta. En los talleres calcularemos muchas preimágenes en espacios finitos; por eso conviene dominar las propiedades que vienen a continuación.

## 4. La preimagen respeta todas las operaciones

**[02:20]** Proposición: la preimagen de una unión es la unión de las preimágenes; la de una intersección es la intersección de las preimágenes; y la del complemento es el complemento de la preimagen.

**[02:36]** Demostración por cadena de equivalencias, para un x cualquiera. x está en la preimagen de la unión si y solo si f de x está en la unión.

**[02:48]** Esto pasa si y solo si existe un i con f de x en B sub i, es decir, existe i con x en la preimagen de B sub i.

**[02:59]** Y eso es exactamente que x esté en la unión de las preimágenes.

**[03:05]** Para la intersección, la misma cadena con para todo i en lugar de existe i. Y para el complemento: x está en la preimagen del complemento si y solo si f de x no está en B, si y solo si x no está en la preimagen de B.

## 5. La imagen directa solo respeta uniones

**[03:22]** La imagen directa se porta peor. Respeta uniones, pero para intersecciones solo hay una inclusión: la imagen de la intersección está contenida en la intersección de las imágenes.

**[03:38]** Un contraejemplo de la igualdad: f de x igual a x al cuadrado, A uno igual a menos uno y A dos igual a uno. La intersección es vacía, así que su imagen es vacía. Pero las imágenes son ambas el conjunto uno, y su intersección es uno. La inclusión es estricta.

**[04:01]** Las dos últimas inclusiones son igualdades si f es inyectiva, en el primer caso, o sobreyectiva, en el segundo. Esto se usará al estudiar funciones abiertas y homeomorfismos: una función biyectiva es abierta si y solo si su inversa es continua.

## 6. Relaciones de equivalencia y particiones

**[04:22]** Una relación es de equivalencia si es reflexiva, simétrica y transitiva. La clase de x es el conjunto de los elementos relacionados con x; el conjunto cociente es el conjunto de las clases; y la proyección canónica manda cada x a su clase.

**[04:43]** Proposición: las clases forman una partición: son no vacías, cubren X, y dos clases distintas son disjuntas. Prueba: x está en su clase por reflexividad. Si z está en la clase de x y en la de y, por simetría y transitividad x está relacionado con y, y entonces las dos clases coinciden. Recíprocamente, toda partición define una equivalencia: estar en el mismo bloque.

**[05:16]** Tres ejemplos que reaparecerán. Los enteros módulo tres. El intervalo cero uno con cero identificado con uno, que da una circunferencia. Y las sucesiones de Cauchy de racionales módulo tener diferencia que tiende a cero: son los reales de Cantor. Y en el capítulo trece, la topología de las parejas del problema seis del taller es la topología de una partición.

## 7. Cardinalidad

**[05:47]** Dos conjuntos son equipotentes si hay una biyección entre ellos, y A tiene cardinal menor o igual que B si hay una inyección de A en B. Un conjunto es finito si es vacío o equipotente a uno, dos, hasta n; numerable si es equipotente a los naturales; y no numerable si no es finito ni numerable. El cardinal de los naturales es álef cero; el de los reales, el continuo.

**[06:17]** Proposición: todo subconjunto de un numerable es a lo sumo numerable. Si S es un subconjunto infinito de los naturales, lo enumeramos en orden creciente: s uno es el mínimo de S, s dos el mínimo de lo que queda, y así. Por el principio del buen orden esto está bien definido, y cada elemento de S aparece en alguna posición.

## 8. NxN es numerable

**[06:45]** Proposición: el producto de los naturales por sí mismo es numerable. La idea es recorrerlo por diagonales, y la fórmula de la biyección es pi de m n igual a m más n menos uno, por m más n menos dos, sobre dos, más m.

**[07:04]** La diagonal k está formada por los pares con m más n igual a k más uno, y tiene k puntos. Antes de la diagonal k hay uno más dos más hasta k menos uno puntos, es decir, k por k menos uno sobre dos. Dentro de la diagonal, el par m n ocupa el lugar m. Con k igual a m más n menos uno se obtiene la fórmula, y cada natural cae en una única diagonal y un único lugar.

**[07:34]** Corolario: los enteros y los racionales son numerables, y la unión numerable de numerables es numerable. Los enteros se enumeran cero, uno, menos uno, dos, menos dos. Los racionales son la unión, para cada denominador q, de las fracciones p sobre q. Un matiz: elegir a la vez las enumeraciones de infinitos conjuntos usa el axioma de elección numerable; en nuestros ejemplos las enumeraciones son explícitas.

## 9. Cantor, 1874: los algebraicos son numerables

**[08:08]** Primer resultado histórico. Un real es algebraico si es raíz de un polinomio no nulo con coeficientes enteros. Cantor probó en 1874 que los algebraicos son numerables. Usamos la altura de un polinomio: su grado más la suma de los valores absolutos de sus coeficientes.

**[08:33]** Paso uno: para cada altura hay finitos polinomios, porque el grado y cada coeficiente están acotados por la altura.

**[08:44]** Paso dos: cada polinomio de grado n tiene a lo sumo n raíces.

**[08:51]** Paso tres: el conjunto R sub h de raíces de polinomios de altura h es finito, unión finita de finitos.

**[09:02]** Paso cuatro: los algebraicos son la unión de los R sub h, una unión numerable de finitos, luego a lo sumo numerables. Como contienen a los enteros, son numerables.

## 10. Cantor, 1874: R no es numerable

**[09:18]** Segundo resultado: ninguna sucesión contiene a todos los números del intervalo cero uno. Primera demostración, con intervalos encajados, la de 1874 en versión simplificada.

**[09:35]** Paso uno: dividimos el intervalo en tres tercios. El tercio izquierdo y el derecho son disjuntos, así que uno de ellos no contiene a x uno. Lo llamamos I uno.

**[09:50]** Paso dos: repetimos. Dentro de I n menos uno elegimos un tercio cerrado I n que no contenga a x n. Las longitudes son tres a la menos n.

**[10:03]** Paso tres: por la propiedad de los intervalos encajados, consecuencia de la completitud de los reales, existe x en la intersección de todos.

**[10:16]** Paso cuatro: para cada n, x está en I n y x n no, así que x es distinto de x n. Luego x no aparece en la sucesión.

## 11. Segunda prueba: el argumento diagonal (1891)

**[10:28]** La segunda demostración es el argumento diagonal de 1891. Suponemos que los números del intervalo abierto cero uno forman una lista, y escribimos cada uno en decimal sin colas de nueves.

**[10:46]** Construimos y, cuya cifra n es cinco si la cifra diagonal d n n no es cinco, y es cuatro si lo es. Así y difiere de x n en la cifra n.

**[10:59]** Como y no tiene ceros ni nueves, su desarrollo decimal es único, y entonces y es distinto de cada x n. Contradicción: la lista no estaba completa. Corolario: existen números trascendentes, de hecho no numerables, porque si los trascendentes fueran numerables, los reales serían unión de dos numerables.

## 12. El teorema de Cantor: X<(X)|X|<|P(X)|

**[11:26]** El teorema de Cantor dice que ningún conjunto se puede aplicar sobreyectivamente sobre su conjunto de partes.

**[11:35]** Sea g cualquier función de X en las partes de X. Definimos D como el conjunto de los x que no pertenecen a su propia imagen g de x.

**[11:47]** Supongamos que D es g de a para algún a.

**[11:51]** Entonces a está en D si y solo si a no está en g de a, si y solo si a no está en D. Contradicción.

**[11:59]** Luego D no está en la imagen de g, y g no es sobreyectiva. Y la inyección x va al singulete x da la otra desigualdad.

## 13. Cantor--Schröder--Bernstein

**[12:10]** Teorema de Cantor Schröder Bernstein: si hay inyecciones de A en B y de B en A, hay una biyección. Es la herramienta que convierte dos inyecciones, fáciles de construir, en una biyección.

**[12:27]** Construcción: C cero son los puntos de A que no están en la imagen de g. C n más uno es g de f de C n. C es la unión de todos.

**[12:38]** Definimos h igual a f en C, e igual a g a la menos uno fuera de C. Fuera de C estamos en la imagen de g, así que g a la menos uno existe y es único.

**[12:52]** Inyectividad: en cada trozo, h es inyectiva. Si x en C y x prima fuera de C tuvieran la misma imagen, aplicando g, x prima sería g de f de x, que está en C n más uno, contradicción.

**[13:10]** Sobreyectividad: dado y en B, si g de y no está en C, h de g de y es y. Si g de y está en C, no está en C cero, luego está en algún C n más uno: g de y es g de f de x con x en C n, y por inyectividad de g, y es f de x, que es h de x.

## 14. El segmento y el cuadrado tienen tantos puntos (1877)

**[13:31]** Tercer resultado histórico. En 1877 Cantor encontró que el segmento y el cuadrado tienen el mismo cardinal, y escribió a Dedekind: lo veo, pero no lo creo. Lo probamos con Cantor Schröder Bernstein: basta una inyección en cada sentido.

**[13:54]** Paso uno: cada x en el intervalo cero uno, semiabierto, tiene un único desarrollo decimal que no termina en una cola de nueves.

**[14:06]** Paso dos: F entrelaza las cifras. F de cero coma x uno x dos etcétera, y cero coma y uno y dos etcétera, es cero coma x uno y uno x dos y dos, y así.

**[14:21]** Paso tres: F es inyectiva, porque el desarrollo entrelazado no termina en nueves y es único, así que determina las cifras de x y de y.

**[14:33]** Paso cuatro: G de x igual al par x cero es una inyección en el otro sentido. Por Cantor Schröder Bernstein, hay una biyección.

**[14:46]** Cuidado: F no es sobreyectiva. El número cero coma uno nueve cero nueve cero, y así, exigiría y igual a cero coma nueve periódico, desarrollo excluido. Según los historiadores Dauben y Gouvêa, fue Dedekind quien señaló este problema, y Cantor lo resolvió con otra técnica. Gouvêa sostiene además que el lo veo pero no lo creo expresaba duda sobre la prueba, más que asombro; es una interpretación, no un hecho indiscutido.

## 15. La pregunta de Dedekind: ¿qué es la dimensión?

**[15:21]** Si el segmento y el cuadrado tienen tantos puntos, ¿qué distingue la recta del plano? La respuesta de Dedekind: la biyección de Cantor no puede ser continua. En el capítulo ocho probaremos que no hay biyección continua del segmento sobre el cuadrado.

**[15:42]** Conclusión: la dimensión no es una cuestión de número de puntos, sino de cómo están organizados, es decir, de topología. Brouwer probó en 1911 la invariancia de la dimensión: R m es homeomorfo a R n solo si m es igual a n. Ese resultado excede este curso.

**[16:06]** Un último resultado de cardinalidad: los reales tienen el cardinal de las partes de los naturales, dos elevado a álef cero. Una inyección manda un subconjunto S de los naturales al número de desarrollo ternario con cifras dos en las posiciones de S: en germen, el conjunto de Cantor del capítulo cinco.

**[16:31]** La hipótesis del continuo, que no hay cardinales entre álef cero y el continuo, fue planteada por Cantor y es independiente de los axiomas usuales, por los trabajos de Gödel en 1940 y Cohen en 1963.

## 16. Prácticas propuestas

**[16:51]** Prácticas propuestas. Uno: pruebe que la imagen respeta intersecciones para todo par de conjuntos si y solo si f es inyectiva. Dos: dé biyecciones explícitas entre intervalos, por ejemplo de menos uno uno en los reales con x sobre uno menos valor absoluto de x.

**[17:13]** Tres: decida si son numerables los subconjuntos finitos de los naturales, todos los subconjuntos, las sucesiones de ceros y unos, los intervalos de extremos racionales y los polinomios con coeficientes racionales. Cuatro: pruebe que toda familia de intervalos abiertos disjuntos en los reales es a lo sumo numerable. Pista: elija un racional en cada uno.

## 17. Resumen

**[17:43]** Resumen. La preimagen respeta uniones, intersecciones y complementos; la imagen directa no. Las relaciones de equivalencia son lo mismo que las particiones.

**[17:58]** Los naturales, los enteros, los racionales y los algebraicos son numerables; los reales no. Cantor Schröder Bernstein reduce una biyección a dos inyecciones, y permite probar que el segmento y el cuadrado son equipotentes. Esa equipotencia muestra que la dimensión es una cuestión de topología. Próximo video: espacios métricos.

*Duración total: 18 min 27 s.*
