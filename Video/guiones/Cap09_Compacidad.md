# Capítulo 9. Compacidad

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo nueve: compacidad. Bolzano y Weierstrass probaron que todo conjunto infinito y acotado de reales tiene un punto límite. Fréchet llevó la idea a espacios cuyos elementos no son números, y la definición actual por recubrimientos abiertos se consolidó en los años veinte del siglo pasado, con Alexandroff y Urysohn. En este video demostramos Heine Borel, la relación entre compactos y espacios de Hausdorff, que cierra la respuesta a Dedekind, las equivalencias métricas, y construimos la esfera de Riemann.

## 2. Plan del video

**[00:40]** El plan. Definición por recubrimientos y por la propiedad de intersección finita; ejemplos, incluidos los espacios finitos. Heine Borel con el argumento del supremo. Propiedades: cerrados, imágenes, uniones; compactos en espacios de Hausdorff y el teorema de la biyección continua.

**[01:06]** Después, el lema del tubo y los productos, el valor extremo, Bolzano Weierstrass por bisección y las equivalencias de la compacidad en métricos. Finalmente, la compactificación por un punto y la esfera de Riemann.

## 3. Definición

**[01:24]** Un recubrimiento abierto de X es una familia de abiertos cuya unión es X. X es compacto si todo recubrimiento abierto tiene un subrecubrimiento finito. Un subconjunto es compacto si lo es con la topología relativa; equivalentemente, si todo recubrimiento de él por abiertos de X tiene una subfamilia finita que lo cubre.

**[01:51]** Proposición, la propiedad de intersección finita. X es compacto si y solo si toda familia de cerrados en la que cada subfamilia finita tiene intersección no vacía tiene intersección no vacía.

**[02:07]** La prueba es por complementos: una familia de cerrados tiene intersección vacía si y solo si sus complementos recubren X; y una subfamilia finita con intersección vacía corresponde a un subrecubrimiento finito.

## 4. Ejemplos

**[02:25]** Ejemplos. Todo espacio finito es compacto, porque solo hay un número finito de abiertos. Todo indiscreto también. Y todo conjunto con la cofinita: un abierto no vacío deja fuera finitos puntos, y cada uno se cubre con un abierto más.

**[02:47]** R no es compacto: los intervalos de menos n a n no tienen subrecubrimiento finito. El intervalo cero uno, abierto en cero, tampoco: los intervalos de uno sobre n a uno. Un discreto infinito no es compacto: los puntos.

**[03:07]** El conjunto K, formado por cero y los uno sobre n, sí es compacto: el abierto que contiene a cero contiene todos los uno sobre n salvo un número finito, y cada uno de esos se cubre con un abierto más.

**[03:25]** Cuidado en espacios no Hausdorff. En el espacio de Sierpiński, el conjunto uno es compacto, por ser finito, pero no es cerrado. Veremos que en espacios de Hausdorff los compactos sí son cerrados.

## 5. Teorema de Heine–Borel

**[03:42]** Teorema de Heine Borel: todo intervalo cerrado a b es compacto. Sea U un recubrimiento por abiertos de R. Paso uno: sea C el conjunto de x en a b tales que a x se cubre con finitos elementos de U. a está en C, y C está acotado por b. Paso dos: sea s su supremo.

**[04:05]** Paso tres: sea U cero un elemento del recubrimiento que contiene a s, y delta con el intervalo de s menos delta a s más delta dentro de U cero. Paso cuatro: hay x en C con s menos delta menor que x menor o igual que s; a x se cubre con U uno hasta U k.

**[04:27]** Paso cinco: U cero, U uno, hasta U k cubren a y para todo y menor que s más delta, porque x y está dentro de U cero. Paso seis: así s está en C, y si s fuera menor que b, habría puntos de C mayores que s. Luego s es b, y b está en C.

## 6. Propiedades básicas

**[04:48]** Proposición. a, un cerrado de un compacto es compacto. b, la imagen continua de un compacto es compacta. c, la unión finita de compactos es compacta.

**[05:04]** Prueba de a: si U recubre el cerrado F con abiertos de X, añadiendo el complemento de F se recubre X; un subrecubrimiento finito, quitando el complemento de F, cubre F. Prueba de b: si los V sub i cubren f de X, sus preimágenes cubren X; bastan finitas, y sus V sub i cubren f de X. Prueba de c: se juntan los subrecubrimientos finitos.

**[05:34]** Para lo que sigue necesitamos la propiedad de Hausdorff, que estudiaremos en el capítulo once: dos puntos distintos tienen abiertos disjuntos que los contienen. Todo espacio métrico es de Hausdorff: basta tomar bolas de radio la mitad de la distancia.

## 7. Compactos en espacios de Hausdorff

**[05:56]** Proposición. En un espacio de Hausdorff, todo compacto K es cerrado. Más aún, si x no está en K, hay abiertos disjuntos U que contiene a x y V que contiene a K.

**[06:11]** Paso uno: para cada y en K hay abiertos disjuntos U sub y que contiene a x y V sub y que contiene a y. Paso dos: los V sub y cubren K; finitos bastan, y su unión es V.

**[06:25]** Paso tres: U, la intersección de los U sub y i, es un abierto que contiene a x. Aquí se usa que el subrecubrimiento es finito: una intersección infinita podría no ser abierta. Paso cuatro: U y V son disjuntos. Paso cinco: U está en el complemento de K, luego el complemento es abierto y K es cerrado.

## 8. Biyección continua de un compacto en un Hausdorff

**[06:52]** Teorema. Si X es compacto, Y es de Hausdorff y f de X en Y es continua y biyectiva, entonces f es homeomorfismo. Basta ver que f es cerrada: si F es cerrado en X, es compacto; f de F es compacto; y un compacto en un Hausdorff es cerrado.

**[07:15]** Este teorema cierra la respuesta a Dedekind del capítulo ocho: una biyección continua del segmento en el cuadrado sería un homeomorfismo, y eso es imposible por conexión.

**[07:29]** Las dos hipótesis son necesarias. Sin compacidad: la biyección del intervalo semiabierto en la circunferencia. Sin Hausdorff, en espacios finitos: la identidad de un finito discreto en el mismo conjunto indiscreto es continua y biyectiva, el dominio es compacto, pero no es homeomorfismo.

## 9. Lema del tubo y productos

**[07:54]** Lema del tubo. Si Y es compacto, x cero está en X, y N es un abierto del producto que contiene a la fibra x cero por Y, existe un abierto W que contiene a x cero con W por Y dentro de N.

**[08:12]** Prueba: para cada y, hay un básico U sub y por V sub y dentro de N que contiene a x cero y. Los V sub y cubren Y; bastan finitos. W, la intersección de los U correspondientes, es abierto, contiene a x cero, y W por Y está en N.

**[08:33]** Teorema: el producto de dos compactos es compacto. Para cada x, la fibra se cubre con finitos elementos, cuya unión N sub x contiene un tubo W sub x por Y. Los W sub x cubren X; bastan finitos. En consecuencia, un subconjunto de R n es compacto si y solo si es cerrado y acotado.

## 10. Tychonoff, valor extremo y dependencia de la topología

**[09:00]** Observación: el teorema de Tychonoff dice que un producto arbitrario de compactos es compacto. Su prueba usa el axioma de elección, y de hecho es equivalente a él; no la incluimos. Para cero uno a la N no hace falta: es homeomorfo al conjunto de Cantor, cerrado y acotado en R.

**[09:23]** Teorema del valor extremo de Weierstrass. Si X es compacto y f de X en R es continua, f alcanza un máximo y un mínimo. f de X es compacto en R, luego cerrado y acotado; el supremo existe y pertenece a f de X por ser cerrado.

**[09:45]** La compacidad depende de la topología. El intervalo cero uno no es compacto en la recta de Sorgenfrey: los intervalos de cero a uno menos uno sobre n, junto con el intervalo de uno a dos, cerrado en uno, forman un recubrimiento abierto sin subrecubrimiento finito. El uno solo está en el último, y finitos de los primeros no cubren el intervalo de cero a uno.

**[10:14]** Y en los espacios finitos del taller, cualquier topología es compacta, de modo que la compacidad no distingue espacios finitos: para eso necesitaremos los axiomas de separación.

## 11. Bolzano–Weierstrass por bisección

**[10:29]** Ejemplo histórico, el teorema de Bolzano Weierstrass: todo subconjunto infinito y acotado de R tiene un punto de acumulación. Paso uno: A está en un intervalo I cero. Paso dos: al partir I n en dos mitades, alguna contiene infinitos puntos de A; esa es I n más uno.

**[10:54]** Paso tres: los intervalos están encajados, su longitud tiende a cero, y cada uno tiene infinitos puntos de A. Paso cuatro: existe x en la intersección. Paso cinco: todo entorno de x contiene algún I n, y por tanto infinitos puntos de A: x es punto de acumulación.

## 12. Compacidad en espacios métricos: definiciones

**[11:18]** Proposición: en un compacto, todo subconjunto infinito tiene un punto de acumulación. Si A no tuviera, cada x tendría un abierto U sub x con a lo sumo un punto de A, el propio x. Finitos U sub x cubren X, y A sería finito.

**[11:39]** Definiciones. Un métrico es secuencialmente compacto si toda sucesión tiene una subsucesión convergente. Es totalmente acotado si para todo épsilon se cubre con finitas bolas de radio épsilon. Un número de Lebesgue de un recubrimiento es un delta tal que todo subconjunto de diámetro menor que delta está en algún elemento del recubrimiento.

**[12:06]** Teorema de compacidad métrica. En un espacio métrico son equivalentes: uno, compacto; dos, todo infinito tiene punto de acumulación; tres, secuencialmente compacto; cuatro, completo y totalmente acotado.

## 13. Prueba de las equivalencias (I)

**[12:27]** Uno implica dos, por la proposición anterior. Dos implica tres: si la sucesión toma finitos valores, uno se repite infinitas veces. Si no, sus valores tienen un punto de acumulación x, y se eligen índices crecientes con distancia a x menor que uno sobre k.

**[12:50]** Tres implica cuatro. Completitud: una sucesión de Cauchy con una subsucesión convergente converge. Acotación total: si para algún épsilon no bastaran finitas bolas, construiríamos una sucesión con términos a distancia al menos épsilon dos a dos, sin subsucesión convergente.

**[13:14]** Cuatro implica tres: finitas bolas de radio uno cubren X, y una contiene infinitos términos; dentro, finitas de radio un medio; y así. Por diagonalización se obtiene una subsucesión de Cauchy, que converge por completitud.

## 14. Prueba de las equivalencias (II): número de Lebesgue

**[13:35]** Lema del número de Lebesgue: si X es secuencialmente compacto, todo recubrimiento abierto tiene número de Lebesgue. Si no, para cada n hay un A sub n de diámetro menor que uno sobre n fuera de todo U; elegimos x sub n en A sub n. Una subsucesión converge a x, que está en un U con una bola de radio épsilon dentro. Para k grande, A sub n k está en esa bola, y por tanto en U: contradicción.

**[14:08]** Tres implica uno: sea delta un número de Lebesgue del recubrimiento. Cubrimos X con finitas bolas de radio delta tercios, que tienen diámetro menor que delta; cada una está en algún elemento del recubrimiento. Esos finitos elementos lo cubren todo.

**[14:29]** Dos consecuencias. Heine: toda función continua en un métrico compacto es uniformemente continua; las preimágenes de bolas de radio épsilon medios forman un recubrimiento, y su número de Lebesgue es el delta buscado. Y si A es compacto, B cerrado y disjuntos, su distancia es positiva: la distancia a B es continua y positiva en A, y alcanza un mínimo positivo.

## 15. Compactificación por un punto

**[15:00]** X es localmente compacto si cada punto tiene un entorno compacto. Dado un Hausdorff X, su compactificación por un punto, de Alexandroff, es X unión un punto infinito, con los abiertos de X y los complementos de compactos de X.

**[15:20]** Teorema. X estrella es compacto, X es un subespacio abierto, y X estrella es de Hausdorff si y solo si X es localmente compacto y de Hausdorff.

**[15:34]** Compacidad: en un recubrimiento, algún abierto contiene a infinito y es X estrella menos un compacto K; los finitos abiertos que cubren K completan el subrecubrimiento. Hausdorff: para separar x de infinito hace falta un entorno compacto K de x: su interior y X estrella menos K son disjuntos.

## 16. La esfera de Riemann: ℂ ∪ {∞} ≅ S²

**[16:00]** Ejemplo histórico. Sea sigma la proyección estereográfica desde el polo norte, que manda X, Y, Z en X más i Y sobre uno menos Z. Extendida con sigma de N igual a infinito, es un homeomorfismo de la esfera en el plano complejo ampliado.

**[16:21]** Paso uno: la inversa manda z en dos veces la parte real de z, dos veces la parte imaginaria, y módulo de z al cuadrado menos uno, todo sobre módulo al cuadrado más uno; e infinito en N. Paso dos: es continua en cada z, por ser racional.

**[16:43]** Paso tres: continuidad en infinito. Si el módulo de z es mayor que R, la tercera coordenada es mayor que R cuadrado menos uno sobre R cuadrado más uno, cerca de uno: los entornos de infinito van a entornos de N. Paso cuatro: C estrella es compacto y la esfera es de Hausdorff: sigma inversa es homeomorfismo.

## 17. El punto del infinito no es especial

**[17:10]** En la esfera de Riemann el punto infinito no es especial: la función uno sobre z, con cero en infinito e infinito en cero, es un homeomorfismo del plano ampliado. Es la superficie de Riemann compacta más sencilla, de género cero.

**[17:30]** Del mismo modo, R estrella es homeomorfo a la circunferencia, y N estrella es homeomorfo a cero junto con los uno sobre n. La compactificación por un punto convierte la sucesión que se escapa al infinito en una sucesión convergente.

## 18. Prácticas propuestas

**[17:49]** Prácticas propuestas. Uno: los racionales del intervalo cero uno no son compactos. Dos: teorema de Cantor de los cerrados encajados con la intersección finita; ¿falla en R con n infinito? Tres: la bola unidad cerrada de las funciones continuas con la norma del supremo es cerrada y acotada pero no compacta.

## 19. Prácticas propuestas (continuación)

**[18:16]** Cuatro: en un Hausdorff, dos compactos disjuntos tienen entornos abiertos disjuntos; será el primer paso para probar que los compactos de Hausdorff son normales. Cinco: N estrella y R estrella. Seis: todo métrico compacto es separable. Siete: todo compacto de la recta de Sorgenfrey es a lo sumo numerable.

## 20. Resumen

**[18:44]** Resumen. Compacto significa que todo recubrimiento abierto tiene un subrecubrimiento finito. Los intervalos cerrados lo son, y en R n los compactos son los cerrados y acotados. La compacidad pasa a cerrados, imágenes continuas y productos.

**[19:06]** En Hausdorff los compactos son cerrados, y por eso una biyección continua de un compacto en un Hausdorff es homeomorfismo. En métricos, compacto equivale a secuencialmente compacto y a completo más totalmente acotado. Y añadiendo un punto en el infinito, el plano complejo se convierte en la esfera de Riemann. En el próximo capítulo, los axiomas de numerabilidad.

*Duración total: 19 min 35 s.*
