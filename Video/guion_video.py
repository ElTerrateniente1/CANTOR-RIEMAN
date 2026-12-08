"""Guion narrado del video «De la integral de Riemann al análisis funcional».

Cada escena tiene un título y una lista de «tiempos» (beats). Cada beat es
(texto narrado, duración de la animación al empezar el beat):
  0      -> imagen fija durante todo el beat
  x > 0  -> animación de x segundos y luego se mantiene el último cuadro
  None   -> animación durante todo el beat
El texto escrito es el de los subtítulos; PRONUNCIACION ajusta sólo la voz.
"""

PRONUNCIACION = {
    "Darboux": "Darbú",
    "Hahn": "Jan",
    "Banach": "Bánaj",
    "Stieltjes": "Stíltyes",
    "Lebesgue": "Lebég",
    "Hilbert": "Jílbert",
    "Fourier": "Furiér",
    "Neumann": "Nóiman",
    "Volterra": "Voltérra",
    "Baire": "Ber",
    "Arzelà": "Arzelá",
    "Riesz": "Ris",
    "Steinhaus": "Stáinjaus",
    "Gibbs": "Guibs",
    "Parseval": "Parsevál",
    "Riemann": "Ríman",
    "Fubini": "Fubíni",
}

ESCENAS = [
    {"id": "portada", "titulo": "De la integral de Riemann al análisis funcional", "beats": [
        ("Hola. En este video voy a contar, con mis palabras, lo que necesitamos de la integral "
         "de Riemann y cómo, casi sin darnos cuenta, nos lleva al análisis funcional.", 0),
        ("La ruta es esta: primero las sumas de Darboux y el criterio de integrabilidad; después "
         "las integrales en varias variables; y al final vamos a reinterpretar todo como espacios "
         "de funciones, normas y operadores.", None),
        ("Todo lo que aparece aquí está demostrado en el solucionario de los veinte problemas, en "
         "los apuntes desarrollados y en la guía que acompañan a este video.", 1.2),
    ]},
    {"id": "darboux", "titulo": "Particiones y sumas de Darboux", "beats": [
        ("Empecemos en una variable. Tomamos una función acotada en un intervalo y lo partimos "
         "con una partición: una cantidad finita de puntos ordenados.", 1.5),
        ("En cada subintervalo miramos el ínfimo y el supremo de la función. El ínfimo por la "
         "longitud da un rectángulo que queda por debajo de la gráfica; el supremo, uno que queda "
         "por encima.", None),
        ("Sumando obtenemos la suma inferior, L de f y P, y la suma superior, U de f y P. En los "
         "problemas en varias variables las escribimos con s minúscula y S mayúscula.", 1.0),
        ("Por ejemplo, para x al cuadrado en el intervalo de cero a uno, con ocho subintervalos, "
         "la suma inferior es treinta y cinco sobre ciento veintiocho y la superior cincuenta y "
         "uno sobre ciento veintiocho. Un tercio queda en medio.", 1.5),
    ]},
    {"id": "refinar", "titulo": "Refinar: el Lema 1", "beats": [
        ("¿Qué pasa si agregamos puntos a la partición? Ese es el Lema uno: al refinar, la suma "
         "inferior no baja y la superior no sube.", 1.5),
        ("La razón es simple: el ínfimo sobre un pedazo más pequeño es mayor o igual que el "
         "ínfimo sobre todo el intervalo. Con el supremo pasa al revés.", 0),
        ("Miren cómo, al duplicar los puntos, la diferencia entre la suma superior y la inferior "
         "se va a cero. Para x al cuadrado con particiones uniformes, esa diferencia es "
         "exactamente uno sobre n.", None),
        ("Y una consecuencia importante: cualquier suma inferior es menor o igual que cualquier "
         "suma superior, aunque vengan de particiones distintas. Basta pasar por la partición "
         "común.", 1.0),
    ]},
    {"id": "criterio", "titulo": "El criterio de integrabilidad", "beats": [
        ("Una función acotada es integrable si el supremo de las sumas inferiores coincide con el "
         "ínfimo de las sumas superiores.", 1.0),
        ("En la práctica usamos el criterio épsilon partición: la función es integrable si y sólo "
         "si, para cada épsilon positivo, existe una partición donde la suma superior menos la "
         "inferior es menor que épsilon.", 1.0),
        ("Hay un detalle fino en la demostración. La partición que aproxima la integral inferior "
         "y la que aproxima la superior pueden ser distintas. La solución es tomar su refinamiento "
         "común, que mejora a las dos a la vez.", 2.5),
        ("Con este criterio salen los teoremas clásicos: las funciones continuas son integrables "
         "por la continuidad uniforme, y las monótonas también, porque la diferencia se vuelve una "
         "suma telescópica.", 1.0),
    ]},
    {"id": "rn", "titulo": "Varias variables: particiones rectangulares", "beats": [
        ("En R n todo funciona igual, pero con rectángulos. Una partición es un producto de "
         "particiones de cada lado, y los bloques son pequeños rectángulos.", 1.0),
        ("Cuidado con la partición común. Si unimos los bloques de dos particiones, se solapan y "
         "cubren todo dos veces. Si unimos sólo los vértices, faltan puntos.", 1.0),
        ("Lo correcto es unir coordenada por coordenada. Así obtenemos una malla que refina a las "
         "dos.", 1.0),
        ("Por ejemplo, para x al cuadrado más y al cuadrado en el cuadrado unidad, con la malla "
         "uniforme de n por n, la suma superior menos la inferior da exactamente dos sobre n, y la "
         "integral es dos tercios.", 1.0),
    ]},
    {"id": "fronteras", "titulo": "Discontinuidades y medida cero", "beats": [
        ("¿Qué pasa con las funciones discontinuas? Tomemos la indicadora del triángulo donde x "
         "más y es menor o igual que uno.", 1.0),
        ("Los bloques que están dentro cuentan en las dos sumas. Los que cortan la frontera sólo "
         "cuentan en la superior. Son dos n menos uno bloques, con área total menor que dos sobre "
         "n.", 1.5),
        ("Entonces la diferencia tiende a cero y la integral es un medio, el área del triángulo. "
         "Con la diagonal pasa lo mismo: tres n menos dos bloques, cuya área se va a cero.", None),
        ("La idea general es el criterio de Lebesgue: una función acotada es integrable "
         "exactamente cuando el conjunto de sus discontinuidades tiene medida cero. Rectas, "
         "curvas continuas y conjuntos numerables tienen medida cero.", 1.0),
    ]},
    {"id": "dirichlet", "titulo": "La función de Dirichlet", "beats": [
        ("Ahora el contraejemplo famoso: la función que vale uno cuando las dos coordenadas son "
         "racionales, y cero en otro caso.", 1.0),
        ("En cualquier bloque, por pequeño que sea, hay puntos con coordenadas racionales y "
         "puntos con una coordenada irracional. Así que el ínfimo siempre es cero y el supremo "
         "siempre es uno.", None),
        ("Toda suma inferior vale cero y toda suma superior vale uno, por mucho que refinemos: la "
         "función de Dirichlet no es integrable de Riemann. Guarden este ejemplo, porque más "
         "adelante explica por qué necesitamos espacios completos.", 1.0),
    ]},
    {"id": "fubini", "titulo": "Fubini y una advertencia", "beats": [
        ("Para calcular integrales dobles usamos Fubini: si la función es integrable en el "
         "rectángulo, la integral doble es la integral de las integrales de sección.", 1.0),
        ("Así salen, por ejemplo, treinta y dos tercios para x al cuadrado por y en el rectángulo "
         "de cero a dos por uno a tres, y tres veinteavos para x más y en la región entre la "
         "parábola y la recta.", 1.0),
        ("Pero hay que tener cautela. La existencia de la integral doble no garantiza que cada "
         "sección sea integrable. Si la función vale uno en los puntos racionales de la recta x "
         "igual a un medio, la integral doble es cero, pero esa sección es la función de "
         "Dirichlet.", 1.0),
        ("Fubini se salva usando las integrales inferior y superior de cada sección. Las "
         "secciones existen para casi todo x, no necesariamente para todo.", 1.0),
    ]},
    {"id": "puente", "titulo": "El puente: la integral es un funcional", "beats": [
        ("Y aquí viene el puente. Miremos la integral como una máquina que recibe una función y "
         "devuelve un número.", 1.5),
        ("Esa máquina es lineal: la integral de alfa f más beta g es alfa por la integral de f "
         "más beta por la integral de g. Eso fue el problema trece.", 1.0),
        ("Es positiva y además acotada: el valor absoluto de la integral es a lo sumo el volumen "
         "por el supremo de la función. Eso fue el problema doce. En lenguaje de análisis "
         "funcional, la integral es un funcional lineal continuo, de norma igual al volumen.", 1.0),
        ("Y es continua con la convergencia uniforme: si f n converge uniformemente a f, "
         "entonces f es integrable y las integrales convergen.", None),
    ]},
    {"id": "completitud", "titulo": "Donde Riemann se queda corto: completitud", "beats": [
        ("Pero con límites puntuales la integral de Riemann falla. Enumeremos los racionales y "
         "tomemos la indicadora de los primeros n. Cada una tiene integral cero.", None),
        ("Sin embargo, el límite es la función de Dirichlet, que no es integrable. El espacio de "
         "funciones integrables de Riemann no es cerrado bajo límites.", 0),
        ("Pasa algo parecido con la norma uno, la integral del valor absoluto. Estas rampas "
         "continuas forman una sucesión de Cauchy, pero su límite es un escalón. Al espacio le "
         "faltan puntos: no es completo.", None),
        ("La integral de Lebesgue repara exactamente esto. El espacio L uno es completo, y es la "
         "completación de las funciones continuas con la norma uno.", 1.0),
    ]},
    {"id": "normas", "titulo": "Normas y espacios de Banach", "beats": [
        ("Formalicemos. Una norma mide el tamaño de un vector: vale cero sólo en el cero, saca los "
         "escalares en valor absoluto y cumple la desigualdad triangular.", 1.0),
        ("En el plano, las normas p tienen bolas unidad distintas: un rombo para p igual a uno, "
         "el círculo para p igual a dos y un cuadrado para infinito. En dimensión finita todas "
         "las normas son equivalentes.", None),
        ("En dimensión infinita no. Las potencias x a la n tienen norma del supremo igual a uno, "
         "pero norma uno igual a uno sobre n más uno, que tiende a cero. Ninguna constante "
         "compara las dos normas.", None),
        ("Un espacio normado donde toda sucesión de Cauchy converge se llama espacio de Banach. "
         "Las funciones continuas con la norma del supremo forman un espacio de Banach; con la "
         "norma uno, no.", 1.0),
    ]},
    {"id": "hilbert", "titulo": "Espacios de Hilbert y Fourier", "beats": [
        ("Cuando la norma viene de un producto interno tenemos geometría: ángulos, ortogonalidad "
         "y proyecciones. Si además el espacio es completo, se llama espacio de Hilbert, como L "
         "dos.", 1.0),
        ("El teorema de la proyección dice que en un subespacio cerrado siempre hay un punto más "
         "cercano, y que el error es ortogonal al subespacio.", 1.5),
        ("Con una base ortonormal, cada función se escribe como su serie de Fourier. Aquí la onda "
         "cuadrada: las sumas parciales convergen en energía, aunque cerca del salto persiste el "
         "pico de Gibbs.", None),
        ("Y la igualdad de Parseval convierte energía en coeficientes. Con la onda cuadrada sale "
         "que la suma de los inversos de los cuadrados impares es pi al cuadrado sobre ocho.", 1.0),
    ]},
    {"id": "operadores", "titulo": "Operadores acotados: Volterra", "beats": [
        ("Un operador lineal entre espacios normados es continuo si y sólo si es acotado: existe "
         "una constante C tal que la norma de T x es menor o igual que C por la norma de x.", 1.0),
        ("El ejemplo central viene del teorema ocho de los apuntes: el operador de Volterra, que "
         "manda f a su integral desde a hasta x. Es acotado, y convierte funciones discontinuas "
         "en continuas.", None),
        ("La derivada, en cambio, no es acotada con la norma del supremo: seno de n x tiene norma "
         "uno, pero su derivada tiene norma n.", None),
        ("Con Volterra podemos resolver ecuaciones integrales. La serie de Neumann suma las "
         "potencias del operador, y como la norma de V a la n es a lo sumo el largo a la n sobre "
         "n factorial, la serie converge siempre. Para la ecuación u igual a uno más la integral "
         "de u, la solución es e a la x.", None),
    ]},
    {"id": "dual", "titulo": "El dual y Hahn–Banach", "beats": [
        ("El dual de un espacio es el conjunto de sus funcionales lineales continuos. En un "
         "espacio de Hilbert, el teorema de Riesz dice que todo funcional continuo es un producto "
         "interno con un vector fijo. En L dos, eso es integrar contra una función.", 1.0),
        ("En las funciones continuas, el teorema de representación de Riesz dice que todo "
         "funcional continuo es una integral de Riemann Stieltjes. Las sumas de Riemann vuelven a "
         "aparecer.", 1.0),
        ("Y el teorema de Hahn Banach permite extender funcionales controlados por una función "
         "sublineal. La integral superior es sublineal, así que la integral de Riemann se puede "
         "extender, de manera lineal y positiva, a todas las funciones acotadas.", 1.5),
        ("Otra idea clave es el lema de Riemann Lebesgue: la integral de una función integrable "
         "por seno de n x tiende a cero. Las oscilaciones rápidas se cancelan; eso es convergencia "
         "débil.", None),
    ]},
    {"id": "grandes", "titulo": "Los grandes teoremas", "beats": [
        ("En espacios de Banach, gracias al teorema de Baire, tenemos tres grandes teoremas.", 1.0),
        ("El de acotación uniforme: si una familia de operadores está acotada en cada punto, está "
         "acotada en norma. Con él se prueba que existe una función continua cuya serie de "
         "Fourier diverge en un punto, porque las constantes de Lebesgue crecen como el logaritmo "
         "de n.", None),
        ("El de la aplicación abierta: un operador acotado y sobreyectivo entre espacios de Banach "
         "es abierto, y si es biyectivo su inversa es acotada.", 1.0),
        ("Y el del gráfico cerrado: un operador con gráfico cerrado entre espacios de Banach es "
         "acotado. La derivada tiene gráfico cerrado pero no es acotada, y no hay contradicción, "
         "porque su dominio con la norma del supremo no es completo.", 1.0),
    ]},
    {"id": "compactos", "titulo": "Operadores compactos y espectro", "beats": [
        ("Por último, los operadores compactos: los que mandan conjuntos acotados en conjuntos "
         "relativamente compactos. En dimensión infinita la bola unidad no es compacta, así que "
         "esta propiedad es valiosa.", 1.0),
        ("Por el teorema de Arzelà Ascoli, los operadores integrales con núcleo continuo son "
         "compactos. Volterra también lo es, y su espectro es sólo el cero.", 1.0),
        ("Para compactos autoadjuntos vale el teorema espectral: hay una base de autovectores. "
         "Para el núcleo mínimo de x e y, los autovectores son senos y los autovalores son uno "
         "sobre, k menos un medio, al cuadrado, por pi al cuadrado.", None),
        ("Y su suma da un medio, que es justamente la integral del núcleo sobre la diagonal. La "
         "suma de Parseval de la onda cuadrada aparece otra vez.", 1.0),
    ]},
    {"id": "cierre", "titulo": "Resumen: el diccionario", "beats": [
        ("Resumiendo: las sumas de Darboux nos dieron un funcional lineal, positivo y acotado. "
         "Sus fallas con los límites nos llevaron a la completitud, a Lebesgue y a los espacios "
         "de Banach y de Hilbert.", 1.5),
        ("El teorema ocho se volvió el operador de Volterra, la integral superior nos dio Hahn "
         "Banach, y Fubini nos dio los operadores con núcleo.", 1.5),
        ("Para estudiar: resuelvan primero los veinte problemas con el solucionario, luego lean "
         "la guía con el diccionario entre Riemann y análisis funcional, y hagan los diez "
         "ejercicios del final. Gracias por ver.", 1.0),
    ]},
]
