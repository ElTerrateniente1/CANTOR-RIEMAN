# Capítulo 8. Conexión

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo ocho: conexión. Cantor definió el continuo como un conjunto perfecto y conexo, con una noción de conexión por cadenas de saltos pequeños que no coincide en general con la moderna. Riemann distinguía regiones simplemente y múltiplemente conexas. En este video definimos la conexión moderna, demostramos que los conexos de la recta son los intervalos, y la usamos como invariante para responder a Dedekind: el segmento no es homeomorfo al cuadrado.

## 2. Plan del video

**[00:37]** El plan. Definición y caracterizaciones de la conexión, ejemplos, y la conexión en espacios finitos como los del taller. Después, la prueba del supremo de que los intervalos son conexos, el valor intermedio, y la conservación por uniones, clausuras y productos.

**[01:01]** Luego, componentes, espacios totalmente disconexos, conexión por caminos y la curva seno del topólogo. Finalmente, la conexión como invariante, con la respuesta a Dedekind, y la conexión de Cantor por épsilon cadenas.

## 3. Definición y caracterizaciones

**[01:21]** Una separación de X es un par de abiertos U y V, disjuntos, no vacíos, cuya unión es X. X es conexo si no admite separación. Un subconjunto es conexo si lo es con la topología relativa.

**[01:39]** Proposición. Son equivalentes: a, X es conexo; b, los únicos subconjuntos abiertos y cerrados a la vez son el vacío y X; c, toda función continua de X en el espacio discreto cero uno es constante.

**[01:58]** Prueba. De a a b: si U es abierto y cerrado, distinto del vacío y de X, U y su complemento forman una separación. Recíprocamente, en una separación U es el complemento de V, abierto y cerrado. De b a c: la preimagen de cero es abierta y cerrada. De c a b: si U es abierto y cerrado, su función indicadora es continua.

## 4. Ejemplos

**[02:27]** Ejemplos. Todo espacio indiscreto es conexo; un discreto con dos o más puntos no lo es, porque cada punto es abierto y cerrado.

**[02:40]** Los racionales no son conexos: los racionales menores que raíz de dos y los mayores que raíz de dos son abiertos relativos, disjuntos, no vacíos, y cubren Q porque raíz de dos no es racional.

**[02:58]** La recta de Sorgenfrey no es conexa: la semirrecta de cero a infinito, cerrada en cero, es abierta y también cerrada.

**[03:09]** Un conjunto infinito con la topología cofinita es conexo: dos abiertos no vacíos siempre se cortan, porque sus complementos son finitos. No puede haber separación.

## 5. Conexión en espacios finitos

**[03:24]** En espacios finitos hay un criterio rápido. Si algún punto p tiene abierto minimal U sub p igual a X, el espacio es conexo. En efecto, si A es abierto y cerrado y no vacío, A o su complemento contienen a p; el que lo contiene es abierto, luego contiene a U sub p, que es X.

**[03:48]** Ejemplo del taller: X igual a uno, dos, tres, cuatro, seis con tau dos. El único abierto que contiene a uno es X, así que U sub uno es X, y el espacio es conexo. Lo comprobamos a mano: los abiertos propios no vacíos son dos, tres, dos tres, dos cuatro seis, dos tres cuatro seis, y ninguno de sus complementos es abierto, porque todos contienen a uno.

**[04:20]** Y un espacio finito no discreto puede ser incluso conexo por caminos. En el espacio de Sierpiński, cero uno con abiertos vacío, uno y todo, el camino que vale cero en t igual a cero y uno para t positivo es continuo: la preimagen de uno es el intervalo semiabierto de cero a uno, abierto en el intervalo unidad.

## 6. Los intervalos son conexos

**[04:46]** Teorema: todo intervalo de R es conexo. Supongamos que I es la unión de A y B, una separación. A y B son abiertos y también cerrados en I.

**[04:59]** Paso uno: hay a en A y b en B; sin pérdida de generalidad a menor que b, y el intervalo a b está en I. Paso dos: sea s el supremo de A intersecado con a b. Está entre a y b, y en I.

**[05:13]** Paso tres: s está en A, porque es límite de puntos de A y A es cerrado en I. Paso cuatro: s es distinto de b, porque b está en B; luego s es menor que b.

**[05:27]** Paso cinco: como A es abierto en I y s está en A, hay delta positivo con el intervalo de s a s más delta dentro de A y de a b. Paso seis: entonces s más delta medios está en A intersecado con a b y es mayor que s: contradice que s sea el supremo.

## 7. Los conexos de ℝ y el valor intermedio

**[05:48]** Teorema: un subconjunto de R es conexo si y solo si es un intervalo, incluidos el vacío, los puntos, las semirrectas y R. Si A no es un intervalo, hay a menor que c menor que b con a y b en A y c fuera de A; entonces A antes de c y A después de c separan A.

**[06:10]** Teorema: la imagen continua de un conexo es conexa. Si f es continua y sobre, y g de Y en cero uno es continua, g compuesta con f es continua, luego constante; como f es sobreyectiva, g es constante.

**[06:29]** Corolario, el teorema del valor intermedio. Si X es conexo, f de X en R es continua, y f de a es menor que r menor que f de b, existe c con f de c igual a r. Porque f de X es un conexo de R, es decir, un intervalo que contiene a f de a y a f de b, luego a r.

**[06:54]** Aplicación: toda función continua del intervalo cero uno en sí mismo tiene un punto fijo. Basta aplicar el valor intermedio a g de x igual a f de x menos x, que es mayor o igual que cero en cero y menor o igual que cero en uno.

## 8. Uniones, clausuras y productos

**[07:13]** Proposición. a, una unión de conexos con un punto común es conexa. b, si A es conexo y B está entre A y su clausura, B es conexo. c, el producto de dos conexos es conexo.

**[07:31]** Prueba de a: sea f continua en cero uno, y p en la intersección. En cada A sub i, f es constante e igual a f de p; luego es constante en la unión. Prueba de b: f es constante en A, igual a c; si f de x fuera distinto de c para un x en B, la preimagen de f de x sería un entorno de x, que está en la clausura de A, sin cortar a A. Contradicción.

**[08:01]** Prueba de c: fijado un punto a b, cada cruz C sub x, formada por x por Y unión X por b, es conexa por la parte a, porque es la unión de dos conexos que se cortan en x b. Y el producto es la unión de todas las cruces, que comparten X por b.

## 9. Componentes y espacios totalmente disconexos

**[08:22]** La componente de x es la unión de todos los conexos que contienen a x. Por la proposición anterior, es conexa, es el mayor conexo que contiene a x, y es cerrada, porque su clausura es conexa y la contiene. Las componentes forman una partición de X. X es totalmente disconexo si todas sus componentes son puntos.

**[08:49]** Ejemplos. Q es totalmente disconexo: si A tiene dos racionales p menor que q, un irracional entre ellos separa A. El conjunto de Cantor también: entre dos de sus puntos hay un punto que no está en él.

**[09:06]** La recta de Sorgenfrey es totalmente disconexa: si x menor que y están en A, la semirrecta desde y, abierta y cerrada, separa A. Y las componentes de R menos Z son los intervalos abiertos n, n más uno.

**[09:24]** Cuidado: totalmente disconexo no significa discreto. Q y Cantor son totalmente disconexos y ninguno de sus puntos es abierto.

## 10. Conexión por caminos

**[09:37]** Un camino de x a y es una función continua gamma del intervalo cero uno en X, con gamma de cero igual a x y gamma de uno igual a y. X es conexo por caminos si cualquier par de puntos se une con un camino.

**[09:53]** Proposición: conexo por caminos implica conexo. Fijado p, X es la unión de las imágenes de caminos gamma sub y que unen p con y. Cada imagen es conexa, imagen continua de un intervalo, y todas contienen a p.

**[10:12]** Y en abiertos de R n vale el recíproco. Sea A el conjunto de puntos de U que se unen con p por un camino en U. A es abierto, porque cada punto de una bola se une con el centro por un segmento. El complemento de A en U es abierto por el mismo argumento. Como U es conexo, A es U.

## 11. La curva seno del topólogo

**[10:35]** Sea G la gráfica de seno de uno sobre x, para x entre cero y uno. Y sea S su clausura: G más el segmento vertical de cero menos uno a cero uno. G es conexo, imagen continua del intervalo semiabierto, y S está entre G y su clausura: S es conexo.

**[10:58]** Pero S no es conexo por caminos: no hay camino del origen a un punto de G. Lo probamos en la siguiente diapositiva.

## 12. No hay camino del origen a G

**[11:09]** Supongamos un camino gamma, con componentes gamma uno y gamma dos, del origen a un punto de G. Sea t cero el supremo de los t con gamma uno de t igual a cero. Entonces gamma uno de t cero es cero, y gamma uno es positiva después de t cero.

**[11:28]** Para cada n, gamma uno del intervalo de t cero a t cero más uno sobre n es un intervalo de cero a c sub n, con c sub n positivo, por conexión.

**[11:42]** En el intervalo de cero a c sub n hay puntos donde seno de uno sobre x vale uno y otros donde vale menos uno. Así existen s sub n y s prima sub n cerca de t cero con gamma dos igual a uno y a menos uno.

**[11:59]** Entonces s sub n y s prima sub n tienden a t cero, pero gamma dos vale uno en unos y menos uno en otros: gamma dos no es continua en t cero. Contradicción.

## 13. La conexión como invariante

**[12:14]** Teorema: R no es homeomorfo a R dos, y el intervalo cero uno no es homeomorfo a la circunferencia. Si h fuera un homeomorfismo de R en R dos, su restricción a R menos cero sería un homeomorfismo con R dos menos un punto. Pero R menos cero no es conexo, y R dos menos un punto es conexo por caminos: dos puntos se unen con un segmento, o con dos segmentos que rodean el punto quitado.

**[12:47]** Para el intervalo y la circunferencia: quitar un medio desconecta el intervalo, mientras que la circunferencia menos un punto es homeomorfa a R por la proyección estereográfica, y es conexa.

## 14. La respuesta a Dedekind: [0,1] y [0,1]²

**[13:03]** Ejemplo histórico. a, el segmento no es homeomorfo al cuadrado. b, no existe ninguna biyección continua del segmento en el cuadrado; en particular, la biyección de Cantor no es continua.

**[13:21]** Supongamos h biyectiva y continua. Como el segmento es compacto y el cuadrado es de Hausdorff, h es homeomorfismo. Este paso usa compacidad, que se demuestra en el capítulo nueve.

**[13:37]** h se restringe a un homeomorfismo del segmento sin un medio en el cuadrado sin h de un medio. El primero no es conexo. El segundo es conexo por caminos: dos puntos se unen por una poligonal de a lo sumo dos segmentos que evita el punto, porque el cuadrado es convexo.

**[14:00]** Contradicción: la conexión es un invariante topológico. La parte a usa solo los pasos tres a seis. Con la curva de Peano se ve que la inyectividad es imprescindible.

## 15. La conexión de Cantor por cadenas

**[14:15]** Sea X métrico y épsilon positivo. Una épsilon cadena de x a y es una sucesión finita de puntos, de x a y, con saltos menores que épsilon. X es conexo en el sentido de Cantor si para todos x, y y todo épsilon hay una épsilon cadena.

**[14:36]** Ejemplo histórico: Q es conexo para Cantor y no para nosotros. Dados p menor que q y épsilon, se elige n con q menos p sobre n menor que épsilon; los puntos p más k veces q menos p sobre n son racionales y forman una épsilon cadena.

**[14:57]** Teorema. a, todo métrico conexo es conexo para Cantor. b, todo métrico compacto conexo para Cantor es conexo. Para cerrados y acotados de R n coinciden, como afirma el documento histórico.

**[15:16]** Prueba de a: el conjunto A de puntos alcanzables desde x por épsilon cadenas es abierto, porque toda la bola de radio épsilon de un punto alcanzable es alcanzable añadiendo un eslabón. Su complemento también es abierto. Como X es conexo y x está en A, A es todo X.

## 16. Prueba de (b) y el continuo de Cantor

**[15:39]** Prueba de b. Supongamos una separación de X en A y B. Son cerrados en un compacto, luego compactos.

**[15:48]** La distancia delta entre A y B es positiva: la distancia alcanza su mínimo en el compacto A por B, y no se anula porque A y B son disjuntos.

**[16:01]** Tomamos una delta cadena de a en A a b en B. El primer eslabón x sub i que cae en B sigue a uno en A, a distancia menor que delta. Contradicción.

**[16:13]** Observación: con la noción moderna, los cerrados conexos de R con más de un punto son intervalos cerrados no degenerados, que son perfectos. El conjunto de Cantor es perfecto y no conexo; un punto es conexo y no perfecto. La definición de Cantor anticipa la noción actual de continuo: espacio métrico compacto y conexo.

## 17. Regiones simplemente conexas (Riemann)

**[16:41]** Una región conexa por caminos del plano es simplemente conexa si todo camino cerrado puede deformarse continuamente, sin salir de ella, hasta un punto. El disco y el plano lo son; la corona, el plano sin un punto y el toro no. Esta es una noción informal en este curso.

**[17:04]** Por qué importa: para uno sobre z, la integral sobre la circunferencia unidad es dos pi i, distinta de cero. La versión homotópica del teorema de Cauchy implica entonces que esa circunferencia no puede contraerse en el plano complejo sin el origen.

**[17:25]** La formalización, con homotopía y grupo fundamental, pertenece a la topología algebraica y no se desarrolla aquí.

## 18. Prácticas propuestas

**[17:35]** Prácticas propuestas. Uno: componentes de cero junto a los uno sobre n, de los irracionales, de los ejes y de la hipérbola. Dos: no existe función continua e inyectiva de R dos en R. Tres: la circunferencia no es homeomorfa a ningún subconjunto de R.

## 19. Prácticas propuestas (continuación)

**[17:58]** Cuatro: clasifique las letras mayúsculas por homeomorfismo, contando componentes al quitar puntos. Cinco: R menos cero es conexo para Cantor y no conexo; por qué no contradice el teorema. Seis: un producto arbitrario de conexos es conexo, y R a la N con la caja no lo es.

## 20. Resumen

**[18:23]** Resumen. Un espacio es conexo si no se parte en dos abiertos disjuntos no vacíos; los conexos de R son los intervalos. La conexión pasa a imágenes continuas, a uniones con un punto común, a clausuras y a productos. En espacios finitos, un punto con abierto minimal igual a X garantiza la conexión.

**[18:50]** Conexo por caminos implica conexo, pero no al revés, como muestra la curva seno. Quitar puntos y contar componentes es un invariante que responde a Dedekind. La conexión de Cantor por cadenas es más débil y coincide con la moderna en los compactos. En el próximo capítulo estudiaremos la compacidad.

*Duración total: 19 min 15 s.*
