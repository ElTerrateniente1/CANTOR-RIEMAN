# Capítulo 13. Taller 2, parte III

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo trece: taller dos, parte tres. Contar topologías en conjuntos finitos es un problema clásico sin fórmula cerrada conocida: hay una, una, cuatro, veintinueve, trescientas cincuenta y cinco, seis mil novecientas cuarenta y dos topologías en conjuntos de cero a cinco puntos. La parte tres del taller nos pide construir, contar y comparar topologías, y generar topologías a partir de subbases. Resolvemos los trece problemas.

## 2. Plan del video

**[00:38]** El plan. Empezamos por el problema trece, que pregunta cuándo X, vacío, A, B es topología: da el método para los problemas uno y dos. Luego las topologías de cinco elementos, y la comparación de las veintinueve topologías de tres puntos.

**[01:00]** Después, tres familias concretas, en un conjunto de seis puntos, en los enteros y en los reales; cuatro topologías generadas por subbases; y el problema de ampliar una base. Hay dos erratas que señalaremos.

## 3. Enunciado (problemas 1–7)

**[01:19]** Problemas uno a siete. Uno: en dos cuatro seis, todas las topologías de cuatro términos, con sus cerrados. Dos: diez topologías de cuatro términos en uno dos tres cuatro. Tres: diez de cinco términos en dos cuatro cinco seis. Cuatro: comparar de dos en dos todas las topologías de a b c.

**[01:45]** Cinco: probar que una familia en a b c d e f es topología. Seis: en Z, los A tales que dos n está en A si y solo si dos n menos uno está en A; probar que es topología y hallar N cinco. Siete: en R, los A que contienen a cero; probar que es topología y hallar N uno.

## 4. Enunciado (problemas 8–13)

**[02:08]** Ocho y nueve: hallar la topología generada por una familia en a b c d e. Diez: dos subbases de tau sub X. Once: la topología generada en R por los intervalos cerrados de longitud uno. Doce: si B es base y B uno está entre B y tau, B uno es base. Trece: cuándo X, vacío, A, B es topología.

**[02:35]** Interpretaciones: términos significa elementos de la familia, contando el vacío y X. Tau sub X en el problema diez lo leemos como la topología discreta; comentaremos la alternativa indiscreta. Y en el problema doce, la conclusión correcta es que B uno es base.

## 5. Problema 13: la familia {X,∅,A,B}

**[02:57]** Teorema. X, vacío, A, B es topología si y solo si A y B están encajados, o son complementarios: se cortan en vacío y su unión es X. Solo hay que revisar la unión y la intersección de A y B.

**[03:14]** Hacia la izquierda. Caso uno: si A está en B, la unión es B y la intersección es A, ambos en tau. Caso dos: la unión es X y la intersección es vacío.

**[03:28]** Hacia la derecha: supongamos topología, con A y B no encajados. La intersección está en la familia. No es A, porque A estaría en B; ni B; ni X, porque serían ambos X y estarían encajados. Luego es vacío.

**[03:48]** La unión está en la familia. No es A, porque B estaría en A; ni B; ni vacío, porque serían ambos vacíos. Luego es X. Se cumple la condición dos.

## 6. Problema 13: respuesta y los dos tipos

**[04:02]** Respuesta del problema trece: X, vacío, A, B es topología exactamente cuando A y B están encajados o son complementarios. Si A y B son propios, distintos y no vacíos, la topología tiene cuatro elementos y es de uno de dos tipos: una cadena, o una partición.

**[04:26]** Esto responde también al ejercicio cuatro del taller de axiomas de separación: si A y B son disjuntos, la familia es topología si y solo si su unión es X, o alguno es vacío. Lo veremos en el capítulo quince.

## 7. Problema 1: las topologías de 4 elementos en {2,4,6}

**[04:44]** Problema uno. Por el teorema, una topología de cuatro elementos en dos cuatro seis es vacío, A, B, X. Cadenas: A un punto x, B dos puntos x, y: tres elecciones de x por dos de y, seis. Particiones: A un punto, B los otros dos: tres. No hay más: dos propios del mismo tamaño no se encajan, y dos de dos puntos se cortan sin ser complementarios. Total: nueve.

**[05:20]** Las seis cadenas con sus cerrados. Por ejemplo, vacío, dos, dos cuatro, X tiene cerrados vacío, seis, cuatro seis, X: otra cadena, la invertida.

**[05:36]** Las tres particiones: dos y cuatro seis; cuatro y dos seis; seis y dos cuatro. En ellas los cerrados coinciden con los abiertos: todo abierto es cerrado.

**[05:51]** Respuesta: hay exactamente nueve topologías de cuatro elementos en dos cuatro seis. En las cadenas, los cerrados forman la cadena invertida; en las particiones, los cerrados son los mismos abiertos.

## 8. Problema 2: diez topologías de 4 elementos en {1,2,3,4}

**[06:09]** Problema dos. En uno dos tres cuatro hay treinta y seis cadenas: doce con A de un punto y B de dos, doce con A de un punto y B de tres, doce con A de dos y B de tres. Y siete particiones en dos bloques. Total: cuarenta y tres. Pedían diez; elegimos representantes de cada tipo.

**[06:34]** La tabla: seis cadenas, dos de cada tipo, y cuatro particiones, dos de tipo uno más tres y dos de tipo dos más dos. Los cerrados son los complementos.

**[06:48]** Cada una es topología por el teorema del problema trece. Una práctica: probar que en n puntos hay tres a la n menos tres por dos a la n más tres cadenas, y dos a la n menos uno, menos uno, particiones.

## 9. Problema 3: topologías de 5 elementos en {2,4,5,6}

**[07:06]** Problema tres. Una topología de cinco elementos tiene tres abiertos propios. La computadora encuentra sesenta, en cinco tipos. Tipo A: dos puntos y su unión, seis. Tipo B: cadenas de longitud tres, veinticuatro. Tipo C: dos abiertos que se cortan en un punto y cubren Z, doce. Tipo D: dos disjuntos y su unión, doce. Tipo E: dos de tres puntos con intersección de dos puntos, seis.

**[07:44]** Cada tipo se verifica con el lema de pares no encajados. Por ejemplo, en el tipo C: x y unión x z w es Z, y su intersección es x; los demás pares están encajados.

**[08:01]** Total: seis más veinticuatro más doce más doce más seis, sesenta. Sobre trescientas cincuenta y cinco topologías de cuatro puntos.

## 10. Problema 3: diez topologías, dos de cada tipo

**[08:14]** Diez topologías, dos de cada tipo, con sus cerrados. Tipo A: dos, cuatro, dos cuatro; y cinco, seis, cinco seis. Tipo B: las cadenas dos, dos cuatro, dos cuatro cinco; y seis, cinco seis, cuatro cinco seis.

**[08:37]** Tipo C: dos, dos cuatro, dos cinco seis; y cuatro, cuatro cinco, dos cuatro seis. Tipo D: dos, cuatro cinco, dos cuatro cinco; y seis, dos cuatro, dos cuatro seis. Tipo E: dos cuatro, dos cuatro cinco, dos cuatro seis; y cinco seis, dos cinco seis, cuatro cinco seis.

**[09:08]** Curiosidad: los cerrados de una topología finita forman otra topología, la dual. Los cerrados del tipo A son del tipo E, los del C son del D, y los de una cadena forman otra cadena. La razón: los cerrados son estables por intersecciones arbitrarias y uniones finitas, y en una familia finita toda unión es finita.

## 11. Problema 4: comparar las 29 topologías de {a,b,c}

**[09:34]** Problema cuatro. Dos topologías son comparables si una está contenida en la otra. En la práctica, tau está contenida en tau prima si cada abierto propio de tau aparece en tau prima. Hay veintinueve topologías y cuatrocientos seis pares.

**[09:55]** Las veintinueve, por tamaño: la indiscreta, de dos elementos; seis de tres elementos, con un abierto propio; nueve de cuatro; seis de cinco; seis de seis; y la discreta, de ocho.

**[10:12]** Observación clave: dos topologías con el mismo número de elementos solo son comparables si son iguales, porque si una contiene a la otra y tienen el mismo tamaño, son la misma. Así que solo comparamos entre grupos distintos.

## 12. Problema 4: la tabla (I)

**[10:31]** La tabla, primera mitad. Para cada topología: sus abiertos propios, las topologías estrictamente más finas, y cuántas no son comparables con ella. La indiscreta es menos fina que todas. Tau dos, vacío a X, tiene once más finas y dieciséis no comparables.

**[10:55]** Las de cuatro elementos. Las cadenas, como a, a b, tienen seis más finas y diecinueve no comparables. Las particiones, como a, b c, solo tres más finas y veintidós no comparables.

## 13. Problema 4: la tabla (II)

**[11:13]** Segunda mitad. Las de cinco elementos tienen tres más finas cada una, y diecinueve no comparables. Por ejemplo, a, a b, a c es menos fina que tau veintitrés, tau veinticuatro y la discreta.

**[11:31]** Las de seis elementos solo tienen por encima a la discreta, y dieciséis no comparables. Y la discreta es más fina que todas.

## 14. Problema 4: respuesta

**[11:43]** Respuesta del problema cuatro. Hay veintinueve topologías y cuatrocientos seis pares; ciento sesenta y tres son comparables y doscientos cuarenta y tres no lo son. Verificado por fuerza bruta.

**[12:00]** Ejemplos. Tau dos, vacío a X, está contenida en tau ocho, vacío a a b X: comparables. Tau dos y tau cinco, vacío b X, no son comparables: a no está en tau cinco, y b no está en tau dos.

**[12:20]** Y un caso sutil: tau diez, la partición a, b c, y tau diecisiete, a, a b, a c, no son comparables aunque tau diez tenga menos elementos: b c no está en tau diecisiete. Tener menos abiertos no basta para ser menos fina.

## 15. Problema 5

**[12:41]** Problema cinco. En a b c d e f, tau es X, vacío, a, c d, a c d, b c d e f. Encajados: a en a c d, c d en a c d, c d en b c d e f. No encajados: a con c d da a c d y vacío; a con b c d e f da X y vacío; a c d con b c d e f da X y c d. Todo está: es topología.

**[13:08]** Es la topología tau uno de la parte uno con el punto e desdoblado en e y f: los dos tienen el mismo abierto minimal.

## 16. Problema 6: parejas en ℤ

**[13:18]** Problema seis. Para cada n, sea P sub n la pareja dos n menos uno, dos n. Las parejas forman una partición de Z: menos uno cero, uno dos, tres cuatro, cinco seis, y así. La condición dice que A contiene a los dos elementos de cada pareja o a ninguno: A es unión de parejas.

**[13:44]** a. El vacío y Z están: la equivalencia se cumple trivialmente, con ambos lados falsos o ambos verdaderos. Para una unión: si dos n está en la unión, está en algún A sub i, que contiene entonces a dos n menos uno. Igual al revés.

**[14:05]** Para la intersección: dos n está en A uno y en A dos si y solo si dos n menos uno está en ambos. Vale incluso para intersecciones arbitrarias.

**[14:18]** b. Cinco es dos por tres menos uno: forma pareja con seis. El menor abierto que contiene a cinco es cinco seis. Por tanto N cinco son los subconjuntos de Z que contienen a cinco y a seis. Es la topología de una partición: cada pareja es abierta y cerrada.

## 17. Problema 7: el punto particular (errata)

**[14:41]** Problema siete. Tal como está escrita, tau cero, los A que contienen a cero, no es topología: el vacío no está, porque cero no está en el vacío, y el primer axioma exige el vacío.

**[14:58]** Lo que sí es topología es tau cero unión el vacío: la topología del punto particular cero. Lo probamos. El vacío está por construcción, y R contiene a cero. Una unión: si todos son vacíos, es vacía; si alguno contiene a cero, la unión también. Una intersección de dos: si uno es vacío, es vacía; si no, ambos contienen a cero y la intersección también.

**[15:29]** b. Todo abierto no vacío contiene a cero, y cero uno es abierto: el menor abierto que contiene a uno es cero uno. N uno son los subconjuntos de R que contienen a cero y a uno. En cambio, cero es abierto: es el punto particular.

## 18. Topologías generadas: el procedimiento. Problema 8

**[15:49]** Procedimiento para la topología generada por una subbase: primero, las intersecciones finitas, que forman una base, incluyendo X como intersección vacía; segundo, todas las uniones.

**[16:07]** Problema ocho. Intersecciones: a b c con c d da c; a b c con d e, vacío; c d con d e da d. La base es X, a b c, c d, d e, c, d y vacío.

**[16:23]** Uniones nuevas: a b c con d, a b c d; c con d e, c d e; a b c con d e, X. Las demás repiten.

**[16:33]** Respuesta: la topología generada tiene nueve abiertos: vacío, c, d, c d, d e, a b c, c d e, a b c d, X. Comprobado: todas las uniones e intersecciones quedan dentro; por ejemplo, c d e intersecado con a b c d da c d.

## 19. Problema 9

**[16:55]** Problema nueve, con la subbase a, a b c, c d. Intersecciones: a con a b c da a; a con c d, vacío; a b c con c d da c. La base es X, a, a b c, c d, c, vacío.

**[17:12]** Uniones nuevas: a con c, a c; a con c d, a c d; a b c con c d, a b c d.

**[17:21]** Respuesta: nueve abiertos: vacío, a, c, a c, c d, a b c, a c d, a b c d, X. Abiertos minimales: U a es a, U b es a b c, U c es c, U d es c d, U e es X.

**[17:39]** Detalle: e no está en ningún elemento de la subbase; solo está en X, que entra por el convenio de la intersección vacía.

## 20. Problema 10: dos subbases de τ_X

**[17:50]** Problema diez. Leemos tau sub X como la discreta. Una subbase: los cinco singuletes; todo subconjunto es unión de singuletes. Es incluso una base.

**[18:06]** Otra: los complementos de los puntos. Cada singulete es la intersección de cuatro de ellos: a es la intersección de los X menos x, para x distinto de a. No es base, porque sus elementos no dan a como unión.

**[18:25]** Una tercera: a b, b c, c d, d e, a e: b es la intersección de a b y b c, y así. Y si tau sub X fuera la indiscreta, dos subbases serían X sola, y la familia vacía, que genera vacío y X por el convenio de la intersección vacía.

## 21. Problema 11: intervalos cerrados de longitud 1

**[18:46]** Problema once. Para todo x, los intervalos x menos uno, x, y x, x más uno están en la subbase. Su intersección es el punto x.

**[19:01]** Todo singulete es abierto, y todo subconjunto es unión de singuletes: la topología generada es la discreta.

**[19:11]** Moraleja: una subbase de conjuntos grandes puede generar la topología más fina posible si sus intersecciones son pequeñas. Compare con los intervalos abiertos de longitud uno, que generan la usual.

## 22. Problema 12: ampliar una base

**[19:29]** Problema doce. La conclusión correcta es que B uno es base: que B es base ya es hipótesis. Sea U abierto y x en U. Existe B en la base con x en B dentro de U. Ese B está en B uno.

**[19:45]** Como B uno está contenido en tau y todo abierto es unión de elementos de B uno, B uno es base, por el criterio de base.

**[19:56]** La hipótesis B uno contenida en tau es imprescindible: si B uno tuviera un conjunto no abierto, generaría una topología mayor, y no sería base de tau.

## 23. Prácticas propuestas

**[20:09]** Prácticas propuestas. Uno: cuántas topologías de cuatro elementos hay en n puntos; compruebe nueve para n tres y cuarenta y tres para n cuatro. Dos: si tau es finita, los cerrados forman una topología cuyos abiertos minimales son las clausuras de los puntos. Tres: la topología generada en Z por las parejas consecutivas n, n más uno, y en R por los intervalos abiertos de longitud uno.

## 24. Resumen

**[20:43]** Resumen. La parte tres enseña a fabricar topologías. El teorema de las familias de cuatro elementos, encajadas o complementarias, organiza los problemas uno y dos: nueve y cuarenta y tres. Las de cinco elementos se agrupan en cinco tipos, sesenta en total. Y las veintinueve topologías de tres puntos dan ciento sesenta y tres pares comparables.

**[21:14]** Las topologías generadas se obtienen con intersecciones finitas y uniones, y pueden ser sorprendentemente finas. Hay dos erratas: falta el vacío en tau cero, y B debe ser B uno. En el próximo video, la parte cuatro del taller.

*Duración total: 21 min 34 s.*
