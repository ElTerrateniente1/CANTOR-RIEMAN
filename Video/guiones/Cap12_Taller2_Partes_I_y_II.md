# Capítulo 12. Taller 2, partes I y II

Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.

## 1. Portada

**[00:00]** Capítulo doce: taller dos, partes uno y dos. En este video resolvemos, paso a paso, todos los apartados de las partes uno y dos del taller dos de topología de la Universidad de Panamá: seis familias de subconjuntos de conjuntos finitos, de las cuales cuatro resultan ser topologías. Para cada una calculamos cerrados, derivados, clausuras, topologías relativas, densos, vecindades, interiores y fronteras, y comprobamos cada resultado por un segundo camino.

## 2. Plan del video

**[00:40]** El plan. Primero, el método que usaremos en todo el taller, y cómo leemos la notación del enunciado. Luego la parte uno: verificamos las cuatro familias y resolvemos los ocho apartados para tau uno y para tau cuatro.

**[00:59]** Después la parte dos, con su errata, y los siete apartados para tau uno y tau dos. Terminamos con una tabla resumen de respuestas y prácticas propuestas.

## 3. El método para espacios finitos

**[01:13]** La receta tiene cuatro pasos. Cero: comprobar si la familia es topología; basta revisar uniones e intersecciones de pares de abiertos que no están encajados, porque si U está contenido en V, su unión es V y su intersección es U.

**[01:33]** Uno: construir la tabla de abiertos minimales: U sub x es la intersección de todos los abiertos que contienen a x. Es el menor abierto que contiene a x.

**[01:46]** Dos: leer todo en la tabla. x está en el interior de A si y solo si U sub x está contenido en A. x está en la clausura de A si y solo si U sub x corta a A. Y x está en el derivado de A si y solo si U sub x corta a A sin x.

**[02:03]** Tres: las vecindades de x son los superconjuntos de U sub x, y hay dos elevado al número de puntos fuera de U sub x. La relativa a H son las trazas de los abiertos. Y un conjunto es denso si corta a todo U sub x.

## 4. Cómo leemos la notación del taller

**[02:21]** Antes de empezar, la notación. El taller escribe c sub cero de tau. Lo interpretamos como la familia de cerrados, es decir, los complementos de los abiertos. Es una suposición razonable, pero no está definida en el enunciado.

**[02:42]** Sigma de J lo leemos como la frontera de J: la clausura menos el interior. Por si acaso el profesor quería otra cosa, daremos también el exterior y la clausura.

**[02:57]** N sub c es el sistema de vecindades, o entornos, del punto c: todos los conjuntos que contienen un abierto que contiene a c.

**[03:08]** Y en la parte dos aparece una errata: llave, coma, dos. La leemos como el conjunto dos, y justificaremos por qué.

**[03:20]** Todas las respuestas de este video se comprobaron con el programa verificar talleres de la guía, que calcula por fuerza bruta.

## 5. Parte I: enunciado

**[03:31]** Enunciado de la parte uno. X es a, b, c, d, e. Verifique si las siguientes son topologías. En caso afirmativo: a, busque los cerrados; b, el derivado de G igual a b e; c, la clausura de a, de b y de c d; d, la topología relativa a H igual a a c d; e, qué elementos de tau son densos; f, las vecindades de c y de e; g, el interior de J igual a a b c; h, sigma de J.

**[04:07]** Las cuatro familias. Tau uno: X, vacío, a, c d, a c d, b c d e. Tau dos: X, vacío, a, c d, a c d, b c d. Tau tres: X, vacío, a, c d, a c d, a b d e. Tau cuatro: X, vacío, a, b e, a b e, b c d e.

## 6. Paso 0: τ₁ es topología

**[04:32]** Todas contienen a X y al vacío. Para tau uno, los pares encajados no aportan: a dentro de a c d, c d dentro de a c d, y c d dentro de b c d e.

**[04:46]** Pares no encajados. a con c d: unión a c d, intersección vacío; ambos están. a con b c d e: unión X, intersección vacío.

**[05:00]** a c d con b c d e: unión X, intersección c d, que está. Por tanto tau uno es topología.

**[05:10]** Un dibujo ayuda: los abiertos de tau uno como regiones. a aislado; c d en el centro; a c d a la izquierda y b c d e a la derecha, que se cortan exactamente en c d.

## 7. Paso 0: τ₂ y τ₃ no; τ₄ sí

**[05:25]** Tau dos no es topología: la unión de a con b c d es a b c d, que no está en tau dos. Falla el axioma de la unión.

**[05:36]** Tau tres tampoco: la intersección de a c d con a b d e es a d, que no está. También c d intersecado con a b d e da d, que no está. Falla el axioma de la intersección.

**[05:51]** Tau cuatro sí. Encajados: a en a b e, b e en a b e, b e en b c d e. No encajados: a con b e da a b e y vacío; a con b c d e da X y vacío; a b e con b c d e da X y b e. Todos están.

**[06:08]** Conclusión: los apartados se resuelven para tau uno y para tau cuatro. Ambos espacios son homeomorfos, pero las respuestas difieren, porque G, H y J son los mismos subconjuntos de X y no se transforman por el homeomorfismo.

## 8. Parte I, τ₁: tabla de abiertos minimales

**[06:28]** Paso uno para tau uno. Los abiertos que contienen a a son a, a c d y X: su intersección es a. Los que contienen a b son b c d e y X: U sub b es b c d e.

**[06:42]** Para c y para d: c d, a c d, b c d e y X; la intersección es c d. Para e, como para b: b c d e.

**[06:53]** Resumen de la tabla: U sub a es a; U sub b y U sub e son b c d e; U sub c y U sub d son c d. Con esta tabla resolveremos todo.

**[07:05]** Observe que b y e no se distinguen con abiertos, ni c y d: el espacio no es T cero. Ese fenómeno explicará los derivados raros que veremos.

## 9. Parte I, τ₁: (a) cerrados

**[07:18]** Apartado a. Tomamos el complemento de cada abierto. X va al vacío, el vacío a X, a va a b c d e, c d va a a b e, a c d va a b e, y b c d e va a a.

**[07:32]** Respuesta: c sub cero de tau uno es X, vacío, b c d e, a b e, b e, y a.

**[07:41]** Observe que a y b c d e son abiertos y cerrados a la vez. Por eso el espacio no es conexo: a y b c d e forman una separación.

## 10. Parte I, τ₁: (b) derivado de G={b,e}

**[07:53]** Apartado b. Regla: x está en el derivado de G si U sub x corta a G sin x. Para a: U sub a es a, que no corta a b e. a no está. Para b: U sub b es b c d e, y G sin b es e; se cortan en e. b sí está.

**[08:10]** Para c y d: U sub x es c d, que no corta a b e. No están. Para e: U sub e es b c d e, y G sin e es b; se cortan en b. e sí está.

**[08:24]** Respuesta: G prima es b e. Comprobación: G prima está contenido en G, así que G es cerrado; en efecto, b e está en la lista de cerrados.

**[08:37]** El fenómeno no T uno: b es punto de acumulación de un conjunto con solo dos puntos, porque todo abierto que contiene a b contiene también a e. En R, eso es imposible.

## 11. Parte I, τ₁: (c) clausuras

**[08:52]** Apartado c. La clausura es la intersección de los cerrados que contienen al conjunto. a es cerrado, luego su clausura es a.

**[09:02]** Los cerrados que contienen a b son X, b c d e, a b e y b e. Su intersección es b e.

**[09:10]** Los cerrados que contienen a c d son X y b c d e. Su intersección es b c d e.

**[09:17]** Segundo camino, con la tabla: x está en la clausura de b si b está en U sub x, lo que ocurre para b y e. Y x está en la clausura de c d si U sub x corta a c d: para b, c, d y e.

**[09:33]** Respuesta: la clausura de a es a; la de b es b e; la de c d es b c d e.

## 12. Parte I, τ₁: (d) relativa y (e) densos

**[09:40]** Apartado d, H igual a a c d. Trazas: X da H; vacío da vacío; a da a; c d da c d; a c d da H; y b c d e da c d. Eliminando repeticiones, tau sub H es vacío, a, c d, H.

**[09:59]** Apartado e. Un abierto es denso si corta a todo U sub x. Como U sub b contiene a U sub c, basta cortar a a y a c d. El vacío no corta a ninguno. a corta a a pero no a c d. c d corta a c d, no a a.

**[10:15]** a c d corta a ambos: es denso. b c d e no corta a a: no es denso, de hecho es cerrado. Y X es denso.

**[10:26]** Respuesta: los elementos de tau uno densos en X son a c d y X.

## 13. Parte I, τ₁: (f) vecindades y (g) interior

**[10:33]** Apartado f. N sub c son los conjuntos que contienen a U sub c, que es c d. Se añade a c d cualquier subconjunto de a b e: dos al cubo, ocho vecindades.

**[10:47]** N sub e: U sub e es b c d e, y solo podemos añadir a o no: dos vecindades, b c d e y X.

**[10:57]** Apartado g, J igual a a b c. x está en el interior si U sub x está en J. U sub a es a, contenido: a está. U sub b es b c d e, no contenido, porque d no está en J. U sub c es c d, tampoco. Y d, e no están en J.

## 14. Parte I, τ₁: (h) σ(J), la frontera

**[11:17]** Apartado h. Primero la clausura de J: U sub x corta a J para todo x. U sub a corta en a; U sub b en b c; U sub c y U sub d en c; U sub e en b c. Así la clausura de J es X: J es denso, aunque no es abierto.

**[11:37]** La frontera es la clausura menos el interior: X menos a, que es b c d e. El exterior es el complemento de la clausura: vacío.

**[11:49]** Respuesta: sigma de J, leída como frontera, es b c d e. Comprobación: interior, frontera y exterior forman una partición de X: a, más b c d e, más vacío, es X.

## 15. Parte I, τ₄: tabla y (a) cerrados

**[12:05]** Ahora tau cuatro. Tabla: U sub a es a. Para b y e, los abiertos son b e, a b e, b c d e y X: U sub b igual a U sub e igual a b e. Para c y d, solo b c d e y X: U sub c igual a U sub d igual a b c d e.

**[12:23]** Apartado a: complementos. a va a b c d e; b e va a a c d; a b e va a c d; b c d e va a a. Respuesta: X, vacío, b c d e, a c d, c d, y a.

## 16. Parte I, τ₄: (b) derivado y (c) clausuras

**[12:39]** Apartado b, G igual a b e. a: U sub a no corta a G. b: U sub b es b e, y G sin b es e: se cortan. c y d: U sub x es b c d e, que contiene a b e: están. e: U sub e es b e, y G sin e es b: está.

**[12:59]** Respuesta: G prima es b c d e. Ahora G prima no está contenido en G: G no es cerrado, y su clausura, G unión G prima, es b c d e, que sí es cerrado.

**[13:13]** Apartado c. a es cerrado: su clausura es a. x está en la clausura de b si b está en U sub x: para b, c, d, e. Comprobación: los cerrados que contienen a b son X y b c d e. Y c d es cerrado: su clausura es c d.

## 17. Parte I, τ₄: (d) relativa, (e) densos, (f) vecindades

**[13:32]** Apartado d, H igual a a c d. Trazas: H, vacío, a, b e da vacío, a b e da a, b c d e da c d. Tau sub H es vacío, a, c d, H: la misma que con tau uno.

**[13:48]** Curiosidad: en tau cuatro, H es cerrado, y en tau uno es abierto; la topología relativa no recuerda esa diferencia.

**[14:00]** Apartado e. Los minimales más pequeños son a y b e. Un abierto es denso si contiene a a y corta a b e. Los densos son a b e y X. a es cerrado; b e y b c d e no cortan a a.

**[14:13]** Apartado f. U sub c es b c d e: dos vecindades, b c d e y X. U sub e es b e, y se añade cualquier subconjunto de a c d: ocho vecindades.

## 18. Parte I, τ₄: (g) interior y (h) frontera

**[14:27]** Apartado g, J igual a a b c. U sub a es a, contenido. U sub b es b e, no contenido porque e no está en J. U sub c es b c d e, no contenido. Interior de J: a.

**[14:42]** Apartado h. Todo U sub x corta a J: U sub d corta en b c, U sub e en b. Clausura de J: X. Frontera: X menos a, que es b c d e. Exterior: vacío.

**[14:58]** Respuestas: interior de J, a; sigma de J, b c d e; clausura de J, X; exterior, vacío. Coinciden con las de tau uno, aunque por razones distintas.

## 19. Parte II: enunciado y errata

**[15:15]** Parte dos. X es uno, dos, tres, cuatro, seis. a, los cerrados; b, los derivados de L igual a uno cuatro y M igual a dos seis; c, las clausuras de uno, de uno tres y de dos seis; d, la relativa a P igual a uno tres cuatro seis; e, las vecindades de uno, cuatro y seis; f, el interior de P; g, sigma de L unión M.

**[15:46]** La errata: llave, coma, dos. Si se omite ese elemento, tau uno no es topología: uno dos intersecado con dos seis es dos, que no estaría. Lo leemos como dos. Con él, tau uno es exactamente la familia de todos los subconjuntos de S igual a uno dos seis, más el propio X.

**[16:11]** Paso cero para tau uno. Los ocho subconjuntos de S están, más X: nueve elementos. Uniones e intersecciones de subconjuntos de S son subconjuntos de S; y con X, la unión es X y la intersección es el otro. Es topología.

## 20. Parte II: τ₂ es topología

**[16:33]** Tau dos. Pares no encajados: dos con tres; tres con dos cuatro seis; dos tres con dos cuatro seis. Los demás están encajados, por ejemplo dos dentro de dos cuatro seis.

**[16:50]** Dos con tres: unión dos tres, intersección vacío. Tres con dos cuatro seis: unión dos tres cuatro seis, intersección vacío. Dos tres con dos cuatro seis: unión dos tres cuatro seis, intersección dos. Todos están: tau dos es topología.

**[17:13]** Las dos familias de la parte dos son topologías, con la lectura de la errata. Resolvemos los siete apartados para cada una.

## 21. Parte II, τ₁: tabla, (a) cerrados, (b) derivados

**[17:24]** Tabla de tau uno: uno, dos y seis son abiertos, así que U sub uno es uno, U sub dos es dos, U sub seis es seis. El único abierto que contiene a tres o a cuatro es X: U sub tres igual a U sub cuatro igual a X.

**[17:43]** Apartado a. Los complementos de los subconjuntos de S son los conjuntos que contienen a tres cuatro; el de X es el vacío.

**[17:54]** Apartado b. Para x en uno, dos, seis, U sub x es x, que nunca corta a A sin x: ninguno es de acumulación de nada. Para tres y cuatro, U sub x es X, que corta a cualquier conjunto con un punto distinto de x.

## 22. Parte II, τ₁: (c) clausuras, (d) relativa, (e) vecindades

**[18:14]** Apartado c. La clausura de uno es uno tres cuatro, porque los cerrados que contienen a uno contienen a uno tres cuatro. La de uno tres, también uno tres cuatro. Y la de dos seis es dos seis unión su derivado tres cuatro: dos tres cuatro seis.

**[18:35]** Apartado d, P igual a uno tres cuatro seis. Trazas de los nueve abiertos: vacío, uno, vacío, seis, uno, uno seis, seis, uno seis, P. Tau sub P es vacío, uno, seis, uno seis, P.

**[18:55]** Apartado e. N sub uno son todos los conjuntos que contienen a uno: dos a la cuarta, dieciséis. N sub cuatro es solo X. N sub seis son los dieciséis conjuntos que contienen a seis.

## 23. Parte II, τ₁: (f) interior y (g) frontera

**[19:12]** Apartado f. x está en el interior de P si U sub x está en P: vale para uno y seis; no para tres y cuatro, cuyo U es X; y dos no está en P. Interior de P: uno seis.

**[19:27]** Apartado g, L unión M igual a uno dos cuatro seis. Interior: uno dos seis, porque sus U están contenidos y el de cuatro es X. Clausura: X, porque U sub tres es X y lo corta. Frontera: tres cuatro. Exterior: vacío.

**[19:49]** Respuesta: sigma de L unión M, leída como frontera, es tres cuatro.

## 24. Parte II, τ₂: tabla y (a) cerrados

**[19:57]** Tau dos. Tabla: el único abierto que contiene a uno es X. U sub dos es dos, U sub tres es tres, y U sub cuatro igual a U sub seis igual a dos cuatro seis.

**[20:12]** Apartado a. Complementos de X, dos tres cuatro seis, dos cuatro seis, dos tres, tres, dos y vacío: vacío, uno, uno tres, uno cuatro seis, uno dos cuatro seis, uno tres cuatro seis, y X.

**[20:31]** Observe que uno está en todos los cerrados no vacíos, y que U sub uno es X: el espacio es conexo, como vimos en el capítulo ocho.

## 25. Parte II, τ₂: (b) derivados

**[20:44]** Apartado b. Para uno: U sub uno es X; corta a L sin uno en cuatro, y a M sin uno en dos seis. Uno está en ambos derivados. Para dos y tres: U sub x es x, que no corta a nada más. No están.

**[21:03]** Para cuatro: U sub cuatro es dos cuatro seis, y L sin cuatro es uno: no se cortan, cuatro no está en L prima. Con M sí: se cortan en dos seis. Para seis: U sub seis corta a L en cuatro, y a M sin seis en dos. Seis está en ambos.

**[21:25]** Respuesta: L prima es uno seis, y M prima es uno cuatro seis. Observe que cuatro está en L pero no en L prima, es un punto aislado de L; mientras que seis está en L prima sin estar en L.

## 26. Parte II, τ₂: (c), (d), (e)

**[21:42]** Apartado c. Uno y uno tres son cerrados: sus clausuras son ellos mismos. La clausura de dos seis es dos seis unión M prima: uno dos cuatro seis, que es el único cerrado propio que lo contiene.

**[21:59]** Apartado d, P igual a uno tres cuatro seis. Ya lo calculamos en el capítulo siete: tau sub P es vacío, tres, cuatro seis, tres cuatro seis, P.

**[22:14]** Apartado e. N sub uno es solo X, porque U sub uno es X. N sub cuatro igual a N sub seis: los superconjuntos de dos cuatro seis, que son cuatro: dos cuatro seis, uno dos cuatro seis, dos tres cuatro seis y X.

## 27. Parte II, τ₂: (f) interior y (g) frontera

**[22:33]** Apartado f. U sub tres es tres, contenido en P. U sub uno es X, no. U sub cuatro y U sub seis son dos cuatro seis, no contenidos porque dos no está en P. Interior de P: tres.

**[22:50]** Apartado g, L unión M igual a uno dos cuatro seis. Es cerrado, luego su clausura es él mismo. Interior: U sub dos, U sub cuatro y U sub seis están contenidos, U sub uno no: dos cuatro seis. Frontera: uno. Exterior: tres.

**[23:13]** Respuesta: sigma de L unión M es uno. Comprobación: dos cuatro seis, más uno, más tres, es X.

## 28. Resumen de respuestas

**[23:24]** La tabla resume todas las respuestas. En la parte uno: derivados b e y b c d e; densos a c d y X, o a b e y X; interior de J, a; frontera, b c d e en ambos casos.

**[23:41]** En la parte dos: derivados tres cuatro con tau uno, y uno seis y uno cuatro seis con tau dos; interiores de P, uno seis y tres; fronteras de L unión M, tres cuatro y uno. Recuerde: los cerrados de cada topología están en los apartados a.

## 29. Prácticas propuestas

**[24:02]** Prácticas propuestas. Uno: con tau uno de la parte uno, calcule el derivado y la clausura de a b, el interior de b c d y la relativa a b c e. Dos: con tau dos de la parte dos, cuántos subconjuntos son densos.

**[24:20]** Tres: en un finito, el derivado de un punto x son los y distintos de x cuyo U sub y contiene a x; compruébelo con tau cuatro y x igual a b. Cuatro: una topología con seis abiertos en a b c d e no homeomorfa a tau uno.

**[24:39]** Soluciones breves para comprobar: en uno, el derivado es e, la clausura a b e, el interior c d, y la relativa vacío, c, b c e. En dos, los densos deben contener a dos y a tres: ocho. En tres, c d e.

## 30. Resumen

**[24:58]** Resumen. De las seis familias, cuatro son topologías: tau uno y tau cuatro en la parte uno; tau uno, leída con dos, y tau dos en la parte dos. Todo se calcula con la tabla de abiertos minimales.

**[25:16]** Vecindades son superconjuntos de U sub x. Y cada resultado se comprueba con la clausura igual a A unión su derivado, y con la partición en interior, frontera y exterior. Sin T uno aparecen fenómenos nuevos: puntos que se acumulan sobre conjuntos de dos puntos. En el próximo video, la parte tres del taller.

*Duración total: 25 min 42 s.*
