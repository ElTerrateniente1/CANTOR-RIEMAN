# Capítulo 6. Continuidad y homeomorfismos

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo seis: continuidad y homeomorfismos. Tras la biyección de Cantor entre el segmento y el cuadrado, Dedekind propuso que la dimensión debía conservarse por correspondencias biunívocas continuas. Así quedó planteada la pregunta topológica por excelencia: qué se conserva por transformaciones continuas con inversa continua. En este video definimos continuidad entre espacios topológicos, estudiamos homeomorfismos, funciones abiertas y cerradas, la continuidad en espacios finitos que pide el taller, y la curva de Peano.

## 2. Plan del video

**[00:43]** El plan: definición y cinco caracterizaciones equivalentes de la continuidad; continuidad topológica frente a épsilon delta; ejemplos que muestran que la continuidad depende de las dos topologías; homeomorfismos, la proyección estereográfica y una biyección continua que no es homeomorfismo.

**[01:07]** Después, funciones abiertas y cerradas, que el taller pregunta por separado; la continuidad en espacios finitos con el abierto minimal; homeomorfismos entre espacios finitos; y el problema de la dimensión con la curva de Peano en la versión de Hilbert.

## 3. Definición de continuidad

**[01:28]** Una función f entre espacios topológicos es continua si la preimagen de todo abierto es abierta. Y es continua en un punto x si para todo entorno W de f de x existe un entorno N de x con f de N dentro de W.

**[01:46]** Teorema: son equivalentes, uno, f continua; dos, la preimagen de todo cerrado es cerrada; tres, f de la clausura de A está contenida en la clausura de f de A; cuatro, f es continua en cada punto; cinco, la preimagen de cada elemento de una subbase, o de una base, es abierta.

**[02:13]** La prueba de cinco es la clave en la práctica: todo abierto es unión de intersecciones finitas de subbásicos, y la preimagen respeta uniones e intersecciones. Por eso basta comprobar la continuidad en una subbase. En espacios finitos, bastará comprobarla en los abiertos minimales.

## 4. Prueba de las caracterizaciones

**[02:36]** Veamos la cadena de implicaciones. Uno implica dos: la preimagen de un cerrado es el complemento de la preimagen de un abierto.

**[02:48]** Dos implica tres: la preimagen de la clausura de f de A es un cerrado que contiene a A, luego contiene a la clausura de A.

**[02:58]** Tres implica dos: si F es cerrado y A es su preimagen, f de la clausura de A está en la clausura de F, que es F. Así la clausura de A está en A, y A es cerrado.

**[03:12]** Uno implica cuatro: si W es entorno de f de x, contiene un abierto V que contiene a f de x, y N igual a la preimagen de V sirve.

**[03:26]** Cuatro implica uno: si V es abierto y x está en su preimagen, hay un entorno de x dentro de la preimagen. La preimagen es entorno de cada uno de sus puntos, luego abierta.

**[03:42]** Y en espacios métricos, la continuidad topológica en un punto coincide con la épsilon delta, porque las bolas forman bases de entornos.

## 5. La continuidad depende de las dos topologías

**[03:54]** Ejemplos. Toda función con dominio discreto es continua, porque toda preimagen es abierta. Y toda función con codominio indiscreto también, porque solo hay que mirar el vacío y el total.

**[04:11]** La identidad de X con tau prima en X con tau es continua si y solo si tau está contenida en tau prima. Más abiertos en el dominio facilita la continuidad.

**[04:24]** La parte entera no es continua de R en R con la usual, pero sí lo es de la recta de Sorgenfrey en R: la preimagen de un abierto es una unión de intervalos n, n más uno, semiabiertos, que son abiertos en Sorgenfrey.

**[04:43]** La composición de continuas es continua. Y el lema de pegado: si X es la unión de dos cerrados A y B y las restricciones a cada uno son continuas, f es continua. La hipótesis de cerrados es necesaria: la función que vale menos uno en los negativos y uno en los no negativos tiene restricciones constantes, pero no es continua.

## 6. Homeomorfismos e invariantes

**[05:10]** Un homeomorfismo es una biyección continua con inversa continua. Si existe, X e Y son homeomorfos. Una propiedad es topológica si, cuando la tiene X, la tiene todo espacio homeomorfo a X.

**[05:28]** Una biyección es homeomorfismo si y solo si U es abierto exactamente cuando f de U es abierto: identifica los puntos y los abiertos. Por eso toda propiedad definida solo con abiertos es topológica: ser discreto, Hausdorff, conexo, compacto.

**[05:49]** Ejemplo: el intervalo menos uno uno es homeomorfo a R con f de x igual a x sobre uno menos valor absoluto de x, cuya inversa es y sobre uno más valor absoluto de y. Ambas son continuas. Moraleja: ser acotado y ser completo no son propiedades topológicas.

## 7. Proyección estereográfica: S^1\N\S1 menos N homeomorfo a R

**[06:12]** La proyección estereográfica. A cada punto P de la circunferencia, salvo el polo norte N, le asociamos el punto donde la recta N P corta al eje horizontal.

**[06:26]** La recta de N a P se parametriza como s x, uno más s por y menos uno.

**[06:34]** Corta al eje cuando uno más s por y menos uno es cero, es decir, s igual a uno sobre uno menos y. Sustituyendo: sigma de x y es x sobre uno menos y.

**[06:47]** La inversa: la recta de N a t cero es s t, uno menos s. Está en la circunferencia si s cuadrado t cuadrado más uno menos s al cuadrado es uno, lo que da s igual a dos sobre t cuadrado más uno.

**[07:04]** Así sigma inversa de t es dos t sobre t cuadrado más uno, t cuadrado menos uno sobre t cuadrado más uno. Ambas funciones son cocientes de polinomios con denominador no nulo: continuas. Es un homeomorfismo.

**[07:23]** En una dimensión más, la esfera menos un punto es homeomorfa al plano: es la base de la esfera de Riemann.

## 8. Biyección continua que no es homeomorfismo

**[07:33]** Cuidado: una biyección continua no tiene por qué ser homeomorfismo. La función e de t igual a coseno de dos pi t, seno de dos pi t, del intervalo cero uno semiabierto en la circunferencia, es continua y biyectiva.

**[07:51]** Pero su inversa no es continua en el punto uno cero: los puntos e de uno menos uno sobre n tienden a uno cero, que es e de cero, pero sus preimágenes uno menos uno sobre n tienden a uno, no a cero.

**[08:08]** Topológicamente: cero, un medio, es abierto en cero uno semiabierto, pero su imagen es un arco que incluye su extremo uno cero, y no es abierto en la circunferencia. Otro ejemplo: la identidad de los reales con la discreta en los reales con la usual.

## 9. Funciones abiertas y cerradas

**[08:29]** f es abierta si lleva abiertos en abiertos, y cerrada si lleva cerrados en cerrados. Proposición: para una biyección continua, ser homeomorfismo, ser abierta y ser cerrada son equivalentes, porque la preimagen por f inversa de U es f de U.

**[08:50]** Pero en general las tres propiedades son independientes. a: x cuadrado es continua y cerrada, pero no abierta: la imagen de menos uno uno es cero uno semiabierto, que no es abierto. Este es el problema dos de la parte cuatro del taller dos.

**[09:11]** b: la proyección del plano en la primera coordenada es continua y abierta, pero no cerrada: la hipérbola x y igual a uno es cerrada y su proyección, R menos cero, no lo es. c: una constante es continua y cerrada, pero no abierta. d: la identidad de la usual en la discreta es abierta y cerrada, pero no continua. Por eso el taller pregunta por separado.

## 10. x^2x al cuadrado es cerrada

**[09:42]** Comprobemos que x cuadrado es cerrada. Sea F cerrado y y en la clausura de f de F: hay x n en F con x n al cuadrado tendiendo a y.

**[09:54]** La sucesión x n está acotada, porque sus cuadrados convergen. Por Bolzano Weierstrass tiene una subsucesión convergente a algún x.

**[10:06]** Como F es cerrado, x está en F, y por continuidad x al cuadrado es y. Luego y está en f de F, y f de F es cerrado.

**[10:18]** Y no es abierta: la imagen de menos uno uno es cero uno semiabierto. Todo intervalo alrededor de cero contiene números negativos, que no son cuadrados. Esto resuelve el problema dos de la parte cuatro del taller: no, x cuadrado no es abierta.

## 11. Continuidad en espacios finitos

**[10:39]** Ahora la herramienta para la parte cuatro del taller. Teorema: si las topologías son finitas, f es continua en x si y solo si la imagen del abierto minimal de x está contenida en el abierto minimal de f de x. Y f es continua si y solo si lo es en todo punto, si y solo si la preimagen de cada U sub y es abierta.

**[11:05]** Ida en uno: U sub f de x es entorno de f de x; hay un entorno N de x con f de N dentro, y U sub x está dentro de N.

**[11:16]** Vuelta: todo entorno W de f de x contiene a U sub f de x, y N igual a U sub x sirve.

**[11:26]** Para dos: si cada preimagen de un minimal es abierta, la preimagen de un abierto V, que es la unión de los U sub y con y en V, es unión de abiertos.

## 12. Ejemplo: continua en unos puntos y en otros no

**[11:39]** Ejemplo. X igual a a b c, con tau igual a vacío, a, a b, X. Los minimales: U a es a, U b es a b, U c es X. Sea f que intercambia a y b y fija c.

**[11:54]** En a: f de U a es b, contenido en U b, que es a b. Continua en a.

**[12:01]** En b: f de U b es a b, que no está contenido en U a, que es a. No es continua en b.

**[12:08]** En c: f de X es X, contenido en U c, que es X. Continua en c.

**[12:16]** Conclusión: f no es continua, y la preimagen que falla es la del abierto a, que es b, y no es abierto. Observe la coherencia: la preimagen falla exactamente en el punto de discontinuidad.

## 13. Homeomorfismos entre espacios finitos

**[12:33]** Proposición: entre espacios finitos, una biyección h es homeomorfismo si y solo si lleva la topología de X exactamente sobre la de Y, si y solo si h de U sub x es U sub h de x para todo x.

**[12:49]** Consecuencias: si X e Y son homeomorfos, tienen el mismo número de puntos, el mismo número de abiertos, los mismos tamaños de abiertos minimales, y el mismo número de puntos abiertos. Estos invariantes resuelven el problema cuatro de la parte cuatro del taller.

**[13:12]** Ejemplo del taller: tau uno igual a X, vacío, a, c d, a c d, b c d e, y tau cuatro igual a X, vacío, a, b e, a b e, b c d e. Son distintas como familias, pero homeomorfas: h fija a, manda c en b, d en e, b en c y e en d. Comprobamos que h de c d es b e, h de a c d es a b e, y h de b c d e es b c d e.

**[13:42]** Moraleja: homeomorfas no significa iguales. Tau uno y tau cuatro son familias distintas de subconjuntos del mismo X, pero son la misma topología salvo renombrar los puntos.

## 14. El problema de la dimensión

**[13:59]** Ejemplo histórico. La biyección de Cantor entre el segmento y el cuadrado mostró que el cardinal no distingue la recta del plano. Dedekind propuso exigir continuidad. En esta guía demostramos tres cosas.

**[14:16]** Uno: no existe homeomorfismo entre el segmento y el cuadrado. Lo probaremos con conexión en el capítulo ocho: quitar un punto desconecta el segmento y no el cuadrado.

**[14:31]** Dos: ni siquiera hay biyección continua, porque una biyección continua de un compacto en un Hausdorff es homeomorfismo, capítulo nueve.

**[14:43]** Tres: en cambio, sí existe una sobreyección continua del segmento sobre el cuadrado: la curva de Peano. La invariancia general de la dimensión la probó Brouwer en 1911, con herramientas de topología algebraica.

## 15. La curva de Peano en la versión de Hilbert (1891)

**[15:03]** La curva de Hilbert. En el paso n, el cuadrado se divide en cuatro a la n cuadraditos, y H n es una poligonal que los recorre en un orden fijo. Primera aproximación: H uno recorre cuatro cuadrantes.

**[15:21]** H dos: cada cuadrante se divide en cuatro, y se recorre en el mismo orden, con las rotaciones adecuadas para que los trozos empalmen.

**[15:33]** H tres y H cuatro. La curva se va llenando el cuadrado.

**[15:40]** Esquema de la prueba. Si t está en el k ésimo intervalo de tiempo del nivel n, H n de t y H m de t, con m mayor que n, están en el mismo cuadradito de lado dos a la menos n. Así la distancia uniforme entre H n y H m es a lo sumo raíz de dos por dos a la menos n: la sucesión es de Cauchy uniforme y converge a una H continua.

**[16:08]** La imagen de H es densa, porque todo punto está cerca de la imagen de H n. Y es cerrada, por ser imagen continua de un compacto en un Hausdorff. Luego es todo el cuadrado. H no es inyectiva: no podría serlo, por el punto dos anterior.

## 16. Prácticas propuestas

**[16:30]** Prácticas propuestas. Uno: f a R es continua si y solo si las preimágenes de las semirrectas son abiertas. Dos: toda inyectiva de la cofinita en la cofinita es continua; ¿y si no es inyectiva?

**[16:48]** Tres: la identidad de Sorgenfrey en R es continua y la inversa no. ¿Es menos x un homeomorfismo de Sorgenfrey? Cuatro: generalice la estereográfica a la esfera de dimensión n. Las pistas están en el apéndice.

## 17. Resumen

**[17:07]** Resumen. Continua significa que las preimágenes de abiertos son abiertas; equivale a cerrados, clausuras, continuidad puntual y subbases. Homeomorfismo es biyección continua con inversa continua; ser acotado o completo no son invariantes. Abierta, cerrada y continua son tres propiedades independientes.

**[17:34]** En espacios finitos: continua en x si y solo si f de U x está dentro de U f de x; y los homeomorfismos conservan el número de abiertos y los tamaños de los minimales. Próximo video: subespacios, productos y cocientes, con la topología relativa del taller.

*Duración total: 17 min 57 s.*
