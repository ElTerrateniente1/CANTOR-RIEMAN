# Capítulo 10. Axiomas de numerabilidad

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo diez: axiomas de numerabilidad. La demostración de Cantor Bendixson usó un hecho aparentemente técnico: los intervalos con extremos racionales forman una base numerable de R. Hausdorff, en mil novecientos catorce, formuló axiomas de este tipo junto a sus axiomas de entornos. Los estudiamos porque son el puente hacia los axiomas de separación y la metrizabilidad.

## 2. Plan del video

**[00:30]** El plan. Definiciones de primer y segundo axioma de numerabilidad, separabilidad y propiedad de Lindelöf; el teorema de la base numerable; y el caso métrico, donde tres de ellas son equivalentes.

**[00:47]** Después, cuándo bastan las sucesiones para describir la topología. Y el análisis completo de la recta de Sorgenfrey, que no es metrizable, y del plano de Sorgenfrey. Terminamos con una tabla de ejemplos.

## 3. Definiciones

**[01:06]** Un espacio X es primero numerable si cada punto tiene una base de entornos numerable. Es segundo numerable si la topología tiene una base numerable. Es separable si tiene un subconjunto denso a lo sumo numerable. Y es de Lindelöf si todo recubrimiento abierto tiene un subrecubrimiento a lo sumo numerable.

**[01:30]** Ejemplos rápidos. R con la usual cumple los cuatro: los intervalos con extremos racionales son una base numerable. Y todo espacio finito, como los del taller, cumple los cuatro trivialmente: su topología misma es una base finita.

## 4. Segundo numerable implica las demás

**[01:51]** Teorema: si X es segundo numerable, es primero numerable, separable y de Lindelöf. Sea B sub n una base numerable. Paso uno: los B sub n que contienen a x forman una base de entornos numerable de x.

**[02:09]** Paso dos: elegimos un punto d sub n en cada B sub n no vacío. Paso tres: todo abierto no vacío contiene algún B sub n no vacío, luego corta a D: D es denso y numerable.

**[02:26]** Paso cuatro: dado un recubrimiento U, sea J el conjunto de índices n tales que B sub n está dentro de algún elemento del recubrimiento, y elegimos uno, U sub n. Paso cinco: los U sub n cubren X: si x está en U, hay un B sub n con x dentro, contenido en U, así que n está en J.

## 5. El caso métrico

**[02:52]** Teorema: todo espacio métrico es primero numerable, con las bolas de radio uno sobre n. Y para un métrico son equivalentes: segundo numerable, separable y Lindelöf.

**[03:07]** Separable implica segundo numerable: si D es denso numerable, las bolas de centro en D y radio uno sobre n forman una base. Si la bola de x y radio r está en U, tomamos dos sobre n menor que r y q en D a distancia menor que uno sobre n de x: entonces x está en la bola de q y radio uno sobre n, que está dentro de la bola de x y radio r.

**[03:34]** Lindelöf implica separable: para cada n, el recubrimiento por bolas de radio uno sobre n tiene un subrecubrimiento numerable, de centros D sub n. La unión de los D sub n es numerable y densa, porque toda bola de radio uno sobre n contiene algún centro de D sub n.

**[03:56]** Y segundo numerable implica Lindelöf es el teorema anterior. Así se cierra el ciclo.

**[04:05]** El diagrama resume las implicaciones generales. Las flechas que faltan son falsas en general, como mostrarán los ejemplos.

## 6. Las sucesiones en espacios primero numerables

**[04:17]** Lema: si x tiene base de entornos numerable, tiene una decreciente: V n es la intersección de U uno hasta U n.

**[04:27]** Teorema. Si X es primero numerable: a, x está en la clausura de A si y solo si hay una sucesión en A que converge a x. b, f es continua si y solo si conserva límites de sucesiones.

**[04:44]** Prueba de a hacia la derecha: tomamos una base decreciente V n y elegimos a sub n en V n intersecado con A. Todo entorno N contiene algún V m, y por decrecer, todos los siguientes: a sub n está en N desde m en adelante. El recíproco vale en cualquier espacio.

**[05:06]** Prueba de b: hacia la derecha vale siempre. Hacia la izquierda basta ver que f de la clausura de A está en la clausura de f de A: si x está en la clausura, hay a sub n en A que converge a x, y f de a sub n converge a f de x.

## 7. Sin el primer axioma, las sucesiones no bastan

**[05:24]** Recordemos la topología conumerable de R: los abiertos son el vacío y los complementos de conjuntos numerables. Allí, las sucesiones convergentes son eventualmente constantes.

**[05:40]** Sea A, R menos cero. Su clausura es R, porque los cerrados son los numerables y R. Así cero está en la clausura de A, pero ninguna sucesión de A converge a cero. Falla el apartado a.

**[05:56]** Por tanto, el espacio no es primero numerable. Directamente: si U n fuera base de entornos de x, la intersección de los U n tendría complemento numerable y contendría un y distinto de x. Entonces R menos y sería un entorno de x que no contiene ningún U n.

## 8. La recta de Sorgenfrey: no segundo numerable

**[06:18]** Teorema. La recta de Sorgenfrey es primero numerable, separable y de Lindelöf, pero no segundo numerable; en consecuencia, no es metrizable. Primero numerable: los intervalos de x a x más uno sobre n. Separable: todo intervalo semiabierto contiene racionales.

**[06:42]** No segundo numerable. Paso uno: sea B una base. Para cada x, el abierto de x a x más uno contiene a x, así que hay B sub x en la base con x en B sub x, dentro de x, x más uno. Paso dos: entonces x es el mínimo de B sub x.

**[07:05]** Paso tres: si x es distinto de y, B sub x es distinto de B sub y, porque tienen mínimos distintos. Paso cuatro: x en B sub x es inyectiva de R en la base: la base tiene al menos el cardinal del continuo, y no es numerable.

**[07:26]** No metrizable: si lo fuera, por ser separable sería segundo numerable, por el teorema del caso métrico. Contradicción.

## 9. La recta de Sorgenfrey es de Lindelöf

**[07:38]** Basta considerar recubrimientos por básicos, intervalos a alfa, b alfa, cerrados a la izquierda. Paso uno: sea C la unión de los intervalos abiertos correspondientes, abierta en la usual. Paso dos: una subfamilia numerable cubre C, porque C es subespacio de R, segundo numerable, luego de Lindelöf.

**[08:06]** Paso tres: si x no está en C, x está en algún intervalo semiabierto pero no en el abierto: x es un extremo izquierdo a alfa. Elegimos un racional q sub x entre x y b alfa. Paso cuatro: si x menor que y están fuera de C, q sub x es menor o igual que y, porque si no, y estaría en el intervalo abierto, dentro de C.

**[08:34]** Paso cinco: entonces q sub x es menor que q sub y, y la función x en q sub x es inyectiva: el complemento de C es numerable. Paso seis: los intervalos del paso dos, más uno por cada punto fuera de C, forman un subrecubrimiento numerable.

## 10. El plano de Sorgenfrey

**[08:56]** El producto de la recta de Sorgenfrey consigo misma es separable, porque Q por Q es denso, pero no de Lindelöf. La antidiagonal L, de los puntos x, menos x, es cerrada, porque su complemento es abierto incluso en la topología usual, que es menos fina.

**[09:19]** Cada básico, x, x más uno, por menos x, menos x más uno, corta a L solo en el punto x, menos x. En efecto, t debe cumplir t mayor o igual que x y t menor o igual que x.

**[09:36]** El recubrimiento formado por el complemento de L y esos básicos, uno por cada x real, no tiene subrecubrimiento numerable: cada punto de L está solo en su básico, y hay una cantidad no numerable. En particular, L es un subespacio discreto no numerable: la separabilidad no se hereda por subespacios cerrados. Este ejemplo reaparece en el capítulo once como espacio regular y T uno no normal.

## 11. Tabla de ejemplos

**[10:10]** La tabla resume los ejemplos. R n, el conjunto de Cantor y cualquier subespacio de R n cumplen las cuatro propiedades. Un discreto no numerable es primero numerable, pero no las otras tres. La cofinita en un no numerable es separable y Lindelöf, por ser compacta, pero no primero numerable.

**[10:36]** La conumerable en R es Lindelöf, pero no las otras tres. La recta de Sorgenfrey es todo salvo segundo numerable. El plano de Sorgenfrey pierde además la propiedad de Lindelöf. Y el espacio de funciones continuas con la norma del supremo cumple las cuatro, por el teorema de aproximación de Weierstrass, que citamos sin demostrar.

**[11:03]** Algunas verificaciones. En la cofinita de un no numerable, todo numerable infinito es denso, porque su clausura es un cerrado infinito, es decir, todo. En la conumerable, los numerables son cerrados, así que ningún numerable es denso; y es Lindelöf porque un abierto no vacío deja fuera solo numerables puntos.

## 12. Prácticas propuestas

**[11:30]** Prácticas propuestas. Uno: un discreto es separable si y solo si es numerable, y segundo numerable si y solo si es numerable. Dos: subespacios de segundo y primero numerables lo son; cerrados de Lindelöf son Lindelöf. Tres: en un separable, toda familia de abiertos disjuntos no vacíos es numerable.

**[11:57]** Cuatro: si X es segundo numerable, toda base contiene una base numerable. Cinco: Cantor Bendixson generalizado a espacios segundo numerables con puntos cerrados. Seis: R a la R con la topología producto no es primero numerable.

## 13. Resumen

**[12:18]** Resumen. Los axiomas de numerabilidad miden cuántos abiertos hacen falta. Segundo numerable implica primero numerable, separable y Lindelöf; en métricos, las tres últimas son equivalentes. En los espacios primero numerables, las sucesiones describen clausuras y continuidad.

**[12:42]** La recta de Sorgenfrey es primero numerable, separable y Lindelöf, pero no segundo numerable; por eso no es metrizable. Y su plano no es Lindelöf, con una antidiagonal discreta no numerable. En el próximo capítulo, los axiomas de separación.

*Duración total: 13 min 04 s.*
