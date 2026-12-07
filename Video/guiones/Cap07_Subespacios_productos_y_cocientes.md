# Capítulo 7. Subespacios, productos y cocientes

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo siete: subespacios, productos y cocientes. Riemann asignó a cada superficie un orden de conexión, dado por el número de cortes que la vuelven simplemente conexa: el toro necesita dos cortes, y queda un rectángulo. La topología cociente recorre ese camino al revés: pega los lados de un rectángulo para fabricar el toro. En este video aprendemos a construir topologías nuevas a partir de otras: la relativa, que el taller llama tau sub H, la producto y la cociente.

## 2. Plan del video

**[00:39]** El plan. Primero, la topología relativa: definición, propiedades, ejemplos en la recta y un cálculo completo en un espacio finito del taller dos. Luego, la topología producto, finita e infinita, frente a la topología caja, con su propiedad universal.

**[01:03]** Después, el conjunto de Cantor como producto de copias de cero uno, y su homeomorfismo con su cuadrado. Finalmente, la topología cociente, las superficies obtenidas pegando lados de un cuadrado, la recta con dos orígenes, y los cortes de Riemann con la característica de Euler.

## 3. Topología relativa

**[01:26]** Sea X un espacio con topología tau, e Y un subconjunto. La topología relativa en Y está formada por las intersecciones de los abiertos de X con Y. Con ella, Y es un subespacio de X.

**[01:42]** Proposición. a, tau sub Y es una topología. b, si B es una base de tau, las intersecciones de los básicos con Y forman una base de tau sub Y. c, los cerrados de Y son las intersecciones de cerrados de X con Y. d, la clausura de A dentro de Y es la clausura de A en X intersecada con Y.

**[02:05]** Y si Y es abierto en X, los abiertos de Y son exactamente los abiertos de X contenidos en Y; si Y es cerrado, lo mismo con cerrados. La razón: la intersección de dos abiertos es abierta, y la de dos cerrados es cerrada.

## 4. Demostración de la proposición

**[02:25]** Demostración de a. El vacío es vacío intersecado con Y, e Y es X intersecado con Y. Las uniones de trazas son la traza de la unión, y la intersección de dos trazas es la traza de la intersección.

**[02:40]** b. Si x está en U intersecado con Y, hay un básico B con x en B contenido en U, y entonces x está en B intersecado con Y, contenido en U intersecado con Y.

**[02:54]** c. El complemento en Y de U intersecado con Y es el complemento de U en X intersecado con Y.

**[03:02]** d. La clausura de A intersecada con Y es un cerrado de Y que contiene a A. Y si F intersecado con Y contiene a A, con F cerrado de X, entonces F contiene a la clausura de A, y F intersecado con Y contiene a la clausura de A intersecada con Y. Así es el menor cerrado de Y que contiene a A.

**[03:24]** Propiedad universal del subespacio: una función f de Z en Y es continua si y solo si su composición con la inclusión en X es continua, porque la preimagen de U por la composición es la preimagen de U intersecado con Y. En particular, la restricción de una función continua a un subespacio es continua.

## 5. Ejemplos en la recta

**[03:49]** Ejemplos. El intervalo de cero a un medio, cerrado en cero, es abierto en el subespacio cero uno, porque es la intersección del abierto de menos uno a un medio con cero uno. No es abierto en R. Ser abierto depende del espacio ambiente.

**[04:09]** Los enteros, y el conjunto de los uno sobre n, son subespacios discretos de R. Por ejemplo, el punto n es la traza del intervalo de n menos un medio a n más un medio.

**[04:23]** En cambio, el cero junto con los uno sobre n no es discreto: todo abierto relativo que contiene a cero contiene casi todos los uno sobre n. El punto cero no es abierto.

**[04:38]** Y en un espacio métrico, la topología de la métrica restringida coincide con la relativa, porque la bola en Y es la bola en X intersecada con Y. Cuidado: si Y no es abierto, un abierto de Y puede no ser abierto en X, como el ejemplo a.

## 6. Topología relativa en un espacio finito

**[04:57]** Ahora un cálculo completo como los del taller. X es uno, dos, tres, cuatro, seis, con la topología tau dos de la parte dos del taller dos: X, vacío, dos, tres, dos tres, dos cuatro seis, y dos tres cuatro seis. Tomamos P igual a uno, tres, cuatro, seis. Intersecamos cada uno de los siete abiertos con P.

**[05:27]** X intersecado con P es P. Vacío con P es vacío. Dos con P es vacío, porque dos no está en P. Tres con P es tres.

**[05:39]** Dos tres con P es tres. Dos cuatro seis con P es cuatro seis. Y dos tres cuatro seis con P es tres cuatro seis.

**[05:50]** Eliminando repeticiones: tau sub P es vacío, tres, cuatro seis, tres cuatro seis, y P. Cinco abiertos, menos que los siete de tau, porque abiertos distintos pueden tener la misma traza. Observe que cuatro seis es abierto en P sin serlo en X.

**[06:12]** Regla práctica: las trazas de los abiertos minimales, U sub x intersecado con P para x en P, forman una base de tau sub P. Aquí U sub uno es X, U sub tres es tres, U sub cuatro y U sub seis son dos cuatro seis. Sus trazas son P, tres y cuatro seis, y generan exactamente tau sub P.

## 7. Topología producto: caso finito

**[06:38]** La topología producto en X por Y es la generada por la base de los rectángulos abiertos U por V. Es base porque la intersección de dos rectángulos es otro rectángulo.

**[06:51]** Proposición. a, las proyecciones son continuas y abiertas. b, una función con valores en el producto es continua si y solo si sus dos componentes lo son. c, la topología producto en R por R es la usual del plano. d, la clausura de A por B es la clausura de A por la clausura de B.

**[07:15]** Pruebas. a: la preimagen de U por la proyección es U por Y, y la imagen de un básico no vacío es U. b: la preimagen de un rectángulo U por V es la intersección de las preimágenes por las componentes, y basta comprobar en básicos. c: los productos de intervalos abiertos son las bolas de la métrica del máximo. d: un punto está en la clausura si todo rectángulo que lo contiene corta a A por B, y eso equivale a que cada lado corte a su factor.

## 8. Productos de espacios finitos y la gráfica

**[07:51]** En espacios finitos, el abierto minimal del punto x y en el producto es el producto de los abiertos minimales: U sub x por U sub y. En efecto, ese rectángulo es abierto, y todo básico que contiene a x y contiene a U sub x por U sub y.

**[08:11]** Ejemplo: el espacio de Sierpiński, cero uno con abiertos vacío, uno y todo. Su cuadrado tiene cuatro puntos. El abierto minimal de uno uno es el propio punto; el de uno cero es uno por S; el de cero uno es S por uno; y el de cero cero es todo. Es una topología con seis abiertos.

**[08:35]** La gráfica de una función continua f de X en Y es homeomorfa a X: la función que manda x en el par x, f de x es continua por la parte b, biyectiva sobre la gráfica, y su inversa es la restricción de la proyección. Por ejemplo, la gráfica de la función de Weierstrass es homeomorfa a R, aunque no tenga tangente en ningún punto.

## 9. Productos infinitos: producto frente a caja

**[09:04]** Para una familia arbitraria de espacios X sub i, la topología producto es la generada por la subbase de las preimágenes de abiertos por las proyecciones. Sus básicos son productos de abiertos donde todos los factores, salvo un número finito, son el espacio completo. La topología caja, en cambio, permite restringir todos los factores a la vez.

**[09:33]** Teorema, propiedad universal del producto: con la topología producto, una función f hacia el producto es continua si y solo si cada componente, p sub i compuesta con f, es continua. Hacia la izquierda: la preimagen de un subbásico es la preimagen por la componente, que es abierta, y basta comprobar en una subbase.

**[09:59]** La caja es demasiado fina. La función diagonal de R en R a la N, que manda t en t, t, t, y así, tiene todas sus componentes iguales a la identidad: es continua en la topología producto. Pero en la caja, el producto de los intervalos de menos uno sobre n a uno sobre n es abierto, y su preimagen es solo el cero, que no es abierto en R. Por eso la topología correcta es la producto.

## 10. El conjunto de Cantor como producto

**[10:31]** Teorema. Sea D el conjunto cero uno con la topología discreta, y D a la N con la producto. La función psi, que manda la sucesión a en la suma de dos a sub k sobre tres a la k, es un homeomorfismo sobre el conjunto de Cantor.

**[10:51]** Paso uno: psi es biyectiva, porque cada punto de Cantor tiene un único desarrollo ternario con cifras cero y dos. Paso dos: los básicos de D a la N son los cilindros: las sucesiones que empiezan por una palabra finita s.

**[11:10]** Paso tres: psi del cilindro s es el conjunto de Cantor dentro del intervalo I sub s de la etapa n, de dirección s. Paso cuatro: ese trozo es abierto en Cantor, porque los demás intervalos de la etapa n están a distancia al menos tres a la menos n.

**[11:30]** Paso cinco: psi es abierta. Paso seis: psi es continua: si tres a la menos n es menor que épsilon, psi del cilindro de las n primeras cifras de a está dentro de la bola de radio épsilon, porque I sub s mide tres a la menos n. Paso siete: biyectiva, continua y abierta, luego homeomorfismo.

## 11. El entrelazado de Cantor, ahora continuo

**[11:57]** Ejemplo histórico. En mil ochocientos setenta y siete, Cantor entrelazó cifras para emparejar el segmento con el cuadrado; esa biyección no puede ser continua. Pero en el conjunto de Cantor sí funciona: separar las cifras de lugar impar y de lugar par da un homeomorfismo del conjunto de Cantor con su cuadrado.

**[12:22]** Es biyectiva, y lleva cilindros en productos de cilindros, y al revés: es continua y abierta. Por el teorema anterior, el conjunto de Cantor es homeomorfo a su cuadrado.

**[12:37]** Moraleja: la idea de entrelazar cifras de mil ochocientos setenta y siete no es continua en el segmento, porque el segmento y el cuadrado tienen dimensiones distintas; en el conjunto de Cantor sí lo es, porque el conjunto de Cantor no tiene dimensión que se lo impida.

## 12. Topología cociente

**[12:59]** Sea q una función sobreyectiva de X en Y. La topología cociente en Y está formada por los conjuntos cuya preimagen por q es abierta. Si hay una relación de equivalencia, X sobre la relación lleva la topología cociente de la proyección: un conjunto de clases es abierto si la unión de esas clases es abierta.

**[13:24]** Tau sub q es una topología, porque la preimagen respeta uniones, intersecciones y complementos, y es la más fina que hace continua a q. Una aplicación continua y sobreyectiva es aplicación cociente si la topología de Y es tau sub q; basta, por ejemplo, que sea abierta o cerrada.

**[13:48]** Teorema, propiedad universal del cociente. Si q es aplicación cociente, g de Y en Z es continua si y solo si g compuesta con q es continua. En particular, toda f continua y constante en las clases induce una única f barra continua en el cociente. La prueba es una línea: la preimagen de W por g compuesta con q es la preimagen por q de la preimagen por g, y esta es abierta en Y si y solo si su preimagen por q es abierta.

## 13. Superficies a partir del cuadrado

**[14:23]** En el cuadrado unidad se identifican los lados según flechas: lados con la misma letra se pegan respetando el sentido. Pegando los lados verticales en el mismo sentido se obtiene el cilindro; en sentido contrario, la banda de Möbius.

**[14:43]** Pegando además los lados horizontales: si ambos pares van en el mismo sentido, el toro. Si los horizontales se invierten, la botella de Klein. Y si ambos pares se invierten, el plano proyectivo.

**[15:00]** Ejemplo: la circunferencia como cociente. En el intervalo cero uno se identifica el cero con el uno. La función e de t, coseno de dos pi t, seno de dos pi t, es continua y constante en las clases; induce una e barra continua y biyectiva del cociente en la circunferencia. Como el cociente es compacto y la circunferencia es de Hausdorff, e barra es homeomorfismo. Sin la identificación, la biyección del intervalo semiabierto en la circunferencia no lo era.

## 14. El toro

**[15:38]** Proposición. Sea T el cuadrado con los lados opuestos identificados en el mismo sentido. Entonces T es homeomorfo al producto de dos circunferencias, y también a la superficie de revolución dada por la parametrización Phi, con radios r menor que R.

**[15:59]** Prueba. F de s t, igual a e de s, e de t, es continua por la propiedad del producto, y vale lo mismo en puntos equivalentes. Induce F barra continua y biyectiva de T en el producto de circunferencias. T es compacto, y el producto, dentro de R cuatro, es de Hausdorff: F barra es homeomorfismo. Con Phi se razona igual: el par de ángulos módulo dos pi se recupera del punto.

## 15. Un cociente no Hausdorff: la recta con dos orígenes

**[16:32]** En X igual a R por cero uno, dos copias de la recta, se identifica x cero con x uno para todo x distinto de cero. El cociente parece la recta, salvo que tiene dos orígenes: cero sub cero y cero sub uno.

**[16:51]** Todo abierto que contiene a cero sub cero contiene las clases de un intervalo menos épsilon épsilon sin el cero; lo mismo para cero sub uno. Por eso dos entornos de los orígenes siempre se cortan.

**[17:08]** Conclusión: cada punto tiene un entorno homeomorfo a R, pero el espacio no es de Hausdorff. Los cocientes pueden destruir la separación. Además, la sucesión de las clases de uno sobre n converge a los dos orígenes a la vez.

## 16. Los cortes de Riemann en el toro

**[17:28]** Ejemplo histórico resuelto. En el modelo del cuadrado, sea a la imagen de los lados verticales y b la de los horizontales: dos circunferencias que se cortan en un punto. Entonces el toro menos a y b es homeomorfo al cuadrado abierto, que es homeomorfo a un disco: tras los dos cortes queda una pieza simplemente conexa.

**[17:54]** Paso uno: la proyección es inyectiva en el cuadrado abierto, cuya imagen es el toro menos a y b, porque las identificaciones solo afectan al borde.

**[18:07]** Paso dos: el cuadrado abierto es abierto y saturado, es decir, unión de clases completas. Si U es abierto dentro de él, la preimagen de pi de U es U, abierta, así que pi de U es abierto en T: pi restringida es abierta.

**[18:27]** Paso tres: pi restringida es biyectiva, continua y abierta: homeomorfismo. Paso cuatro: el cuadrado abierto es homeomorfo al plano, y al disco abierto.

## 17. Género y característica de Euler

**[18:42]** Si una superficie compacta se descompone en V vértices, E aristas y F caras, su característica de Euler es V menos E más F.

**[18:54]** Toro, cuadrado a b a inversa b inversa: los cuatro vértices se identifican en uno; hay dos aristas y una cara. Ji igual a uno menos dos más uno, cero. Esfera, como tetraedro: cuatro menos seis más cuatro, dos. Doble toro, octógono: un vértice, cuatro aristas, una cara: ji igual a menos dos.

**[19:22]** Para superficies cerradas orientables, ji es dos menos dos p, donde p es el género. El número de cortes cerrados de Riemann es dos p.

**[19:34]** Honestidad: que ji no dependa de la descomposición, y el teorema de clasificación de superficies, son resultados de topología algebraica que aquí se enuncian sin demostrar. La clasificación rigurosa llegó ya en el siglo veinte.

## 18. Prácticas propuestas

**[19:53]** Prácticas propuestas. Una: si Y es abierto en X y U es abierto en Y, U es abierto en X; contraejemplo si Y no es abierto. Dos: describa la topología relativa de cero junto a los uno sobre n, y la de Z heredada de Sorgenfrey y de la cofinita.

## 19. Prácticas propuestas (continuación)

**[20:15]** Tres: el interior de A por B es el interior de A por el interior de B, y la diagonal del plano es cerrada. Cuatro: calcule la característica de Euler de la botella de Klein y del plano proyectivo. Cinco: el disco cerrado con su borde colapsado a un punto es homeomorfo a la esfera.

**[20:38]** Seis, sobre espacios finitos: con tau dos del taller, calcule la topología relativa en uno, dos, cuatro y en dos, tres, seis, usando la tabla de abiertos minimales.

## 20. Resumen

**[20:54]** Resumen. La topología relativa toma intersecciones con el subespacio; en espacios finitos se calcula con las trazas de los abiertos minimales. La producto es la más gruesa que hace continuas las proyecciones, y tiene la propiedad universal que la caja no tiene.

**[21:16]** La cociente es la más fina que hace continua la proyección, con la propiedad universal dual. El conjunto de Cantor es el producto de copias de cero uno, y es homeomorfo a su cuadrado. El toro es el cuadrado con lados opuestos pegados; cortarlo por a y b deja un disco, y su característica de Euler cero corresponde al género uno. En el próximo capítulo estudiaremos la conexión.

*Duración total: 21 min 47 s.*
