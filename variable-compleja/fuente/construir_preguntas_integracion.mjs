// Genera documento/Preguntas_integracion_compleja.pdf: respuestas a cinco preguntas sobre parametrización e integración.
//   node construir_preguntas_integracion.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, circ, seg, curva, pto, etq, corte } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Preguntas_integracion_compleja.pdf');

// Figuras
const figRadios = plano({ x: [-3.4, 3.4], y: [-3.1, 3.1], w: 520 },
  ejes(),
  circ([0, 0], 1, { flecha: [0.13], c: 'c2' }),
  circ([0, 0], 1.6, { flecha: [0.13] }),
  circ([0, 0], 2.7, { flecha: [0.13], c: 'c3' }),
  pto([0, 0], '0', { tipo: 'polo', pos: 'sw' }),
  pto([2.1, 0], '2', { tipo: 'polo', pos: 'n' }),
  etq([0.55, 0.55], 'r_1', { c: 'ci chica' }),
  etq([1.25, 1.25], 'r_2', { c: 'am chica' }),
  etq([2.05, 2.05], 'r_3', { c: 've chica' }),
);

const figSegmento = plano({ x: [-1.3, 2.9], y: [-0.4, 2.5], w: 420 },
  ejes(),
  seg([0, 1], [1, 2], { flecha: 'medio' }),
  pto([0, 1], 'i\\ \\ (t=0)', { pos: 'w' }),
  pto([1, 2], '1+2i\\ \\ (t=1)', { pos: 'e' }),
  pto([0.5, 1.5], 't=\\tfrac12', { pos: 'se', c: 'am' }),
);

const figParabola = plano({ x: [-0.7, 3.2], y: [-1.4, 1.4], w: 420 },
  ejes(),
  curva((t) => [t * t, t], -1, 1, { flecha: [0.75] }),
  pto([1, -1], '1-i\\ \\ (t=-1)', { pos: 'e' }),
  pto([1, 1], '1+i\\ \\ (t=1)', { pos: 'e' }),
  pto([0, 0], 't=0', { pos: 'nw', c: 'am' }),
);

const figLog = plano({ x: [-1.7, 1.8], y: [-0.6, 1.6], w: 420 },
  ejes(),
  corte([-1.6, 0], [0, 0], { tex: '\\text{corte}', c: 'ro chica' }),
  seg([1, 0], [0, 1], { flecha: 0.55 }),
  pto([1, 0], '1', { pos: 's' }),
  pto([0, 1], 'i', { pos: 'e' }),
);

const sec = (n, titulo, cuerpo) => `<section class="preg"><h2><span>${n}</span>${titulo}</h2>${cuerpo}</section>`;
const sub = (t) => `<h3>${t}</h3>`;
const M = mate;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · PREGUNTAS SOBRE INTEGRACIÓN</div><h1>Parametrización e integración de contorno</h1>
<p class="lema">Respuestas paso a paso a cinco preguntas: las dos parametrizaciones básicas, por qué el radio no influye, cómo evaluar los límites, de dónde salen los límites de integración y la primitiva de ${M('$\\Log z$')}.</p></header>`,

  // ---------------- 1 ----------------
  sec(1, '¿Por qué las parametrizaciones que hay que saber de memoria son dos?', M(r`

${sub('a) Son las dos piezas con las que se construyen casi todos los contornos')}
<table class="t"><tr><th>Parametrización</th><th>Describe</th></tr>
<tr><td>$\gamma(t)=z_0+t\,(z_1-z_0),\ \ 0\le t\le1$</td><td>movimiento en <b>línea recta</b> (dirección fija)</td></tr>
<tr><td>$\gamma(t)=c+r\,e^{it},\ \ \theta_1\le t\le\theta_2$</td><td>giro a <b>distancia fija</b> de un punto (arco o circunferencia)</td></tr></table>
<p>Casi todos los contornos de los ejercicios se forman pegando estas dos piezas:</p>
<ul class="l"><li>Triángulos, rectángulos, polígonos: solo segmentos.</li>
<li>Fórmula de Cauchy y residuos (Niveles 3 y 4): circunferencias $|z-c|=r$.</li>
<li>Integrales impropias (Nivel 6): un segmento $[-R,R]$ más una semicircunferencia, y semicírculos pequeños alrededor de los polos reales.</li></ul>
<p>Otras curvas (parábolas, gráficas como $t+i\arctan t$) aparecen solo en ejercicios de «parametrizar por definición» y siguen el método general: tomar como parámetro la variable que recorre la curva.</p>
${sub('b) Corresponden a las dos formas de escribir un número complejo')}
<ul class="l"><li><b>Forma cartesiana</b>, $z=x+iy$: lo natural para moverse en línea recta es que $x$ e $y$ cambien de forma <b>lineal</b> en $t$. Eso es el segmento.</li>
<li><b>Forma polar</b>, $z=r\,e^{i\theta}$: lo natural para moverse en círculo es dejar $r$ fijo y que el <b>ángulo</b> cambie. Eso es la circunferencia.</li></ul>
${sub('c) Hacen que las cuentas sean mínimas')}
<p>En ambas, la derivada es muy simple: $\gamma'(t)=z_1-z_0$ es una constante y $\gamma'(t)=i\,r\,e^{it}$ es casi igual a $\gamma(t)-c$. Por eso la integral queda corta.</p>
<p class="pie"><b>Nota:</b> la circunferencia también se escribe $x=a+r\cos t,\ y=b+r\sen t$; es la misma curva que $c+r\,e^{it}$ por la fórmula de Euler. Se prefiere $e^{it}$ porque derivar y multiplicar exponenciales es más fácil que manejar productos de senos y cosenos.</p>`)),

  // ---------------- 2 ----------------
  sec(2, '¿Por qué el radio desaparece y el resultado no depende de él?', M(r`
<div class="figura">${figRadios}<p class="pie-fig">Mismo resultado con $r_1$ y $r_2$, que solo rodean al $0$. Con $r_3$ cambia, porque también rodea al $2$.</p></div>
${sub('a) La cuenta: el radio se cancela')}
<p>Sobre $|z-c|=r$: $\ z-c=r\,e^{it}$ y $dz=i\,r\,e^{it}\,dt$. Entonces</p>
$$\frac{dz}{z-c}=\frac{i\,r\,e^{it}\,dt}{r\,e^{it}}=i\,dt.$$
<p>El factor $r$ aparece en $dz$ (la curva es más larga cuanto mayor es el radio) y también en el denominador (los puntos están más lejos de $c$, así que el integrando es más pequeño). Los dos efectos se compensan exactamente.</p>
$$\oint_{|z-c|=r}\frac{dz}{z-c}=\int_0^{2\pi}i\,dt=2\pi i\quad\text{para todo } r>0.$$
${sub('b) Con otras potencias el radio sí aparece, pero multiplicado por cero')}
$$\oint_{|z-c|=r}(z-c)^n\,dz=\int_0^{2\pi}r^n e^{int}\cdot i\,r\,e^{it}\,dt=i\,r^{n+1}\int_0^{2\pi}e^{i(n+1)t}\,dt.$$
<p>Si $n\neq-1$, la integral de $e^{i(n+1)t}$ sobre una vuelta completa vale $0$ (ver la pregunta 3), así que el resultado es $i\,r^{n+1}\cdot0=0$ para cualquier radio. Solo con $n=-1$ desaparece el factor $r$, porque $r^{n+1}=r^0=1$.</p>
${sub('c) Interpretación geométrica')}
<p>Escribiendo $z-c=\rho\,e^{i\theta}$ (con $\rho$ variable), se tiene</p>
$$\frac{dz}{z-c}=\frac{d\rho}{\rho}+i\,d\theta .$$
<p>Sobre una circunferencia $\rho=r$ es constante, así que $d\rho=0$ y solo queda $i\,d\theta$. La integral <b>mide cuánto gira el ángulo</b> alrededor de $c$: una vuelta son $2\pi$, sin importar el tamaño de la vuelta.</p>
${sub('d) La razón de fondo: el teorema de Cauchy')}
<p>Entre dos circunferencias centradas en $c$ la función $\frac{1}{z-c}$ es analítica, sin singularidades. Por el <b>principio de deformación</b> (Nivel 3), la integral no cambia al agrandar o encoger el contorno mientras no se cruce una singularidad.</p>
<div class="ojo"><span class="rot">Cuidado: no siempre es independiente del radio.</span>
<ul class="l"><li><b>Si al cambiar el radio se cruza una singularidad</b>, el resultado cambia. Ejemplo: $\displaystyle\oint_{|z|=r}\frac{dz}{z(z-2)}$ vale $-\pi i$ si $r<2$ y $0$ si $r>2$ (residuos $-\tfrac12$ y $+\tfrac12$).</li>
<li><b>Si la función no es analítica</b>, tampoco: $\displaystyle\oint_{|z|=r}\bar z\,dz=\int_0^{2\pi}r\,e^{-it}\,i\,r\,e^{it}\,dt=2\pi i\,r^2$, que depende de $r$.</li></ul></div>`)),

  // ---------------- 3 ----------------
  sec(3, '¿Cómo se evalúan los límites de integración?', M(r`
<p>Primero la integral concreta de la circunferencia; después la regla general que justifica cada paso.</p>
${sub('a) La integral de la circunferencia, paso a paso')}
<p>Calcular $\displaystyle\oint_{|z-c|=r}\frac{dz}{z-c}$.</p>
<ol class="l">
<li><b>De dónde salen los límites.</b> Con $\gamma(t)=c+r\,e^{it}$, el parámetro $t$ es el ángulo. Una vuelta completa en sentido antihorario empieza en el ángulo $0$ y termina en el ángulo $2\pi$. Por tanto $t$ va de $0$ a $2\pi$.
<br>Comprobación: $\gamma(0)=c+r\,e^{0}=c+r$ y $\gamma(2\pi)=c+r\,e^{2\pi i}=c+r$. Empieza y termina en el mismo punto, como debe pasar en una curva cerrada.</li>
<li><b>Sustituir.</b> $z-c=r\,e^{it}$ y $dz=\gamma'(t)\,dt=i\,r\,e^{it}\,dt$:
$$\oint_{|z-c|=r}\frac{dz}{z-c}=\int_{t=0}^{t=2\pi}\frac{i\,r\,e^{it}}{r\,e^{it}}\,dt .$$
Los límites se escriben en $t$, no en $z$: después de parametrizar, la integral es una integral real ordinaria en la variable $t$.</li>
<li><b>Simplificar.</b> $\dfrac{i\,r\,e^{it}}{r\,e^{it}}=i$, una constante:
$$\int_0^{2\pi}i\,dt .$$</li>
<li><b>Primitiva.</b> La primitiva de la constante $i$ respecto a $t$ es $G(t)=i\,t$. Comprobación: $G'(t)=i$ ✓</li>
<li><b>Evaluar en el límite superior:</b> $\;G(2\pi)=i\cdot2\pi=2\pi i$.</li>
<li><b>Evaluar en el límite inferior:</b> $\;G(0)=i\cdot0=0$.</li>
<li><b>Restar:</b>
<div class="res centro">$$\oint_{|z-c|=r}\frac{dz}{z-c}=\Big[\,i\,t\,\Big]_0^{2\pi}=G(2\pi)-G(0)=2\pi i-0=2\pi i .$$</div></li></ol>
<p><b>Con números</b> (ejemplo de la ficha de la circunferencia: $c=1+2i$, $r=3$). Los límites son los mismos, $0$ y $2\pi$, porque siguen describiendo una vuelta completa; el centro y el radio no cambian el rango del ángulo:</p>
$$\oint_{|z-(1+2i)|=3}\frac{dz}{z-(1+2i)}=\int_0^{2\pi}\frac{3i\,e^{it}}{3\,e^{it}}\,dt=\int_0^{2\pi}i\,dt=\Big[\,i\,t\,\Big]_0^{2\pi}=2\pi i-0=2\pi i .$$
<p><b>Si solo se recorre un arco</b>, los límites son los ángulos inicial y final del arco, y el procedimiento es idéntico. Por ejemplo, un cuarto de vuelta: $\displaystyle\int_0^{\pi/2}i\,dt=\Big[\,i\,t\,\Big]_0^{\pi/2}=\frac{\pi}{2}\,i-0=\frac{\pi}{2}\,i$.</p>
<div class="ojo"><span class="rot">¿Por qué no evaluar en $z$, si la curva empieza y termina en el mismo punto?</span>
Una primitiva de $\frac{1}{z-c}$ sería $\Log(z-c)$. Si se evaluara en $z$, como el punto final y el inicial coinciden, daría $\Log(r)-\Log(r)=0$, que es <b>falso</b>. El error es que $\Log(z-c)$ no es continuo a lo largo de toda la vuelta: su argumento salta $2\pi$ al cruzar el corte de rama. Ese salto es exactamente el $2\pi i$ que falta. Por eso esta integral se calcula en $t$, donde el ángulo crece sin saltos de $0$ a $2\pi$.</div>
${sub('b) La regla: teorema fundamental del cálculo, también para funciones complejas')}
<p>Si $g(t)=u(t)+i\,v(t)$ es una función de variable real con valores complejos y $G'(t)=g(t)$, entonces</p>
<div class="res centro">$$\int_a^b g(t)\,dt=\Big[G(t)\Big]_a^b=G(b)-G(a).$$</div>
<p><b>Por qué vale.</b> Por definición, $\int_a^b g\,dt=\int_a^b u\,dt+i\int_a^b v\,dt$. Si $G=U+iV$ con $U'=u$ y $V'=v$, se aplica la regla de Barrow real a cada parte:</p>
$$\int_a^b g\,dt=\big[U(b)-U(a)\big]+i\big[V(b)-V(a)\big]=G(b)-G(a).$$
${sub('c) Procedimiento')}
<ol class="l"><li>Hallar una primitiva $G(t)$ del integrando.</li>
<li>Comprobarla derivando: $G'(t)$ debe ser el integrando.</li>
<li>Evaluar en el límite <b>superior</b>: $G(b)$.</li>
<li>Evaluar en el límite <b>inferior</b>: $G(a)$.</li>
<li>Restar $G(b)-G(a)$ y simplificar con la tabla de $e^{i\theta}$.</li></ol>
<table class="t"><tr><th>$\theta$</th><td>$0$</td><td>$\pi/2$</td><td>$\pi$</td><td>$3\pi/2$</td><td>$2\pi$</td><td>$2\pi k$ ($k$ entero)</td></tr>
<tr><th>$e^{i\theta}$</th><td>$1$</td><td>$i$</td><td>$-1$</td><td>$-i$</td><td>$1$</td><td>$1$</td></tr></table>
${sub('d) Ejemplo 1: la integral de una vuelta completa')}
<p>Calcular $\displaystyle\int_0^{2\pi}e^{ikt}\,dt$ con $k\neq0$ entero.</p>
<ol class="l"><li>Primitiva: $G(t)=\dfrac{e^{ikt}}{ik}$.</li>
<li>Comprobación: $G'(t)=\dfrac{ik\,e^{ikt}}{ik}=e^{ikt}$ ✓</li>
<li>Límite superior: $G(2\pi)=\dfrac{e^{2\pi ik}}{ik}=\dfrac{1}{ik}$, porque $e^{2\pi ik}=1$.</li>
<li>Límite inferior: $G(0)=\dfrac{e^0}{ik}=\dfrac{1}{ik}$.</li>
<li>Resta: $G(2\pi)-G(0)=\dfrac{1}{ik}-\dfrac{1}{ik}=0$.</li></ol>
<p>Si $k=0$, el integrando es $1$ y la integral vale $2\pi$. Este es el paso clave de la pregunta 2b, con $k=n+1$.</p>
${sub('e) Ejemplo 2: un cuarto de vuelta, comprobado de dos formas')}
<p>Calcular $\displaystyle\int_0^{\pi/2}e^{2it}\,dt$.</p>
<p><b>Con la primitiva compleja:</b></p>
$$\Big[\frac{e^{2it}}{2i}\Big]_0^{\pi/2}=\frac{e^{i\pi}}{2i}-\frac{e^{0}}{2i}=\frac{-1-1}{2i}=\frac{-2}{2i}=-\frac1i=i .$$
<p>(Se usó $\tfrac1i=-i$, así que $-\tfrac1i=i$.)</p>
<p><b>Separando parte real e imaginaria:</b> $e^{2it}=\cos2t+i\sen2t$.</p>
$$\int_0^{\pi/2}\cos2t\,dt=\Big[\tfrac{\sen2t}{2}\Big]_0^{\pi/2}=0,\qquad \int_0^{\pi/2}\sen2t\,dt=\Big[-\tfrac{\cos2t}{2}\Big]_0^{\pi/2}=\tfrac12+\tfrac12=1.$$
<p>Total: $0+i\cdot1=i$ ✓. Las dos formas coinciden.</p>
${sub('f) Ejemplo 3: con una primitiva en la variable z')}
<p>Si $F'(z)=f(z)$, se evalúa en los <b>puntos</b> inicial y final de la curva, no en los valores de $t$:</p>
$$\int_\gamma f(z)\,dz=F(\text{punto final})-F(\text{punto inicial}).$$
<p>Ejemplo: $\int_\gamma z^2\,dz$ con $\gamma(t)=\cos t$, $0\le t\le\pi/2$. La curva va de $\gamma(0)=1$ a $\gamma(\pi/2)=0$:</p>
$$\Big[\tfrac{z^3}{3}\Big]_{z=1}^{z=0}=\tfrac{0^3}{3}-\tfrac{1^3}{3}=-\tfrac13 .$$
<div class="ojo"><span class="rot">Errores típicos.</span> Restar al revés ($G(a)-G(b)$); olvidar evaluar el límite inferior porque «da cero», cuando $e^{0}=1$; y mezclar evaluaciones en $t$ con evaluaciones en $z$.</div>`)),

  // ---------------- 4 ----------------
  sec(4, '¿Cómo sé que los límites son [0, 1] si el enunciado no lo dice?', M(r`
${sub('a) En el ejemplo 3 el enunciado sí lo dice')}
<p>El ejercicio 3 de la lista de curvas dice literalmente: «$f(z)=\Re^2(z)+1$; $\ \alpha(t)=t+i\arctan t,\ \ 0\le t\le1$». El intervalo viene dado. Si no lo viste, es porque en el título del ejemplo del video y de la guía solo puse la curva, y el intervalo aparece en el primer paso.</p>
<p>Lo que define la curva es la <b>pareja</b> fórmula + intervalo. La misma fórmula $t+i\arctan t$ con $-1\le t\le1$ sería otra curva, más larga, y la integral cambiaría.</p>
${sub('b) Cuando el enunciado da la curva de forma geométrica')}
<p>Si el enunciado describe la curva («el segmento de $i$ a $1+2i$», «el arco de parábola de $1-i$ a $1+i$»), los límites los decides tú al construir la parametrización. La regla es una sola:</p>
<div class="res">Se eligen $a$ y $b$ de modo que $\gamma(a)$ sea el <b>punto inicial</b> y $\gamma(b)$ el <b>punto final</b>. Es decir, se resuelven las ecuaciones $\gamma(a)=z_{\text{inicial}}$ y $\gamma(b)=z_{\text{final}}$.</div>
<div class="fila"><div class="col-t">
<p><b>Ejemplo: segmento de $i$ a $1+2i$.</b> Con la fórmula del segmento:</p>
$$\gamma(t)=i+t\,\big((1+2i)-i\big)=i+t\,(1+i)=t+i\,(1+t).$$
<ul class="l"><li>¿Para qué $t$ es $\gamma(t)=i$? Parte real $t=0$ ⟹ $t=0$.</li>
<li>¿Para qué $t$ es $\gamma(t)=1+2i$? Parte real $t=1$ ⟹ $t=1$.</li></ul>
<p>Por eso $0\le t\le1$. En el segmento siempre sale $[0,1]$ porque la fórmula está construida así: en $t=0$ no se ha avanzado nada y en $t=1$ se ha recorrido el vector completo $z_1-z_0$.</p>
</div><div class="fig-t">${figSegmento}</div></div>
<div class="fila"><div class="col-t">
<p><b>Ejemplo: arco de parábola $x=y^2$ de $1-i$ a $1+i$.</b> Tomamos $t=y$: $\ \gamma(t)=t^2+i\,t$.</p>
<ul class="l"><li>Inicio $1-i$: la parte imaginaria es $-1$ ⟹ $t=-1$. Comprobación: $(-1)^2+i(-1)=1-i$ ✓</li>
<li>Final $1+i$: la parte imaginaria es $1$ ⟹ $t=1$. Comprobación: $1^2+i=1+i$ ✓</li></ul>
<p>Aquí los límites son $[-1,1]$, no $[0,1]$: dependen de la parametrización elegida.</p>
</div><div class="fig-t">${figParabola}</div></div>
<p><b>Ejemplo: circunferencia o arco.</b> Con $\gamma(t)=c+r\,e^{it}$ el parámetro es el ángulo: se toman los ángulos inicial y final. Vuelta completa: $[0,2\pi]$; semicircunferencia superior: $[0,\pi]$; cuarto de círculo en el primer cuadrante: $[0,\pi/2]$.</p>
<p class="pie">Si eliges otra parametrización de la misma curva (por ejemplo, $\gamma(s)=z_0+\tfrac{s}{2}(z_1-z_0)$ con $0\le s\le2$), los límites cambian pero la integral no, siempre que se recorra la misma curva en el mismo sentido.</p>`)),

  // ---------------- 5 ----------------
  sec(5, 'La integral de Log z por partes, paso a paso', M(r`
${sub('a) Fórmula de integración por partes')}
<p>Viene de la regla del producto, que vale igual para funciones analíticas: $(u\,v)'=u'\,v+u\,v'$. Integrando y despejando:</p>
$$\int u\,dv=u\,v-\int v\,du .$$
${sub('b) Elección de u y dv')}
<p>Se escribe $\Log z=\Log z\cdot1$ y se elige</p>
$$u=\Log z\quad\Longrightarrow\quad du=\frac1z\,dz,\qquad\qquad dv=dz\quad\Longrightarrow\quad v=z .$$
<p>Se deriva el logaritmo porque su derivada, $\tfrac1z$, es más simple que él. La parte que se integra es $1$, que es inmediata.</p>
${sub('c) Aplicar la fórmula')}
$$\begin{aligned}\int\Log z\,dz&=u\,v-\int v\,du\\&=z\Log z-\int z\cdot\frac1z\,dz\\&=z\Log z-\int 1\,dz\\&=\boxed{z\Log z-z+C} .\end{aligned}$$
${sub('d) Comprobación derivando')}
$$\frac{d}{dz}\big(z\Log z-z\big)=\underbrace{1\cdot\Log z+z\cdot\frac1z}_{\text{regla del producto}}-1=\Log z+1-1=\Log z\ \ \checkmark$$
${sub('e) Dónde vale')}
<p>$\Log z$ es analítico en $\C\setminus(-\infty,0]$, así que $F(z)=z\Log z-z$ es primitiva solo en esa región. Para usarla en una integral de contorno, la curva <b>no debe cruzar el corte</b> $(-\infty,0]$.</p>
<div class="fila"><div class="col-t">
${sub('f) Aplicación: ejercicio 5 de la lista de curvas')}
<p>$\displaystyle\int_\gamma\Log z\,dz$ con $\gamma$ el segmento de $1$ a $i$. El segmento está en el primer cuadrante y no toca el corte ✓</p>
<p><b>Punto final</b> $z=i$. Como $\Log i=\ln|i|+i\Arg i=0+i\,\tfrac{\pi}{2}$:</p>
$$F(i)=i\cdot\frac{\pi}{2}i-i=\frac{\pi}{2}\,i^2-i=-\frac{\pi}{2}-i .$$
<p><b>Punto inicial</b> $z=1$. Como $\Log1=0$:</p>
$$F(1)=1\cdot0-1=-1 .$$
</div><div class="fig-t">${figLog}</div></div>
<div class="res"><b>Resta:</b>
$$\int_\gamma\Log z\,dz=F(i)-F(1)=\Big(-\frac{\pi}{2}-i\Big)-(-1)=1-\frac{\pi}{2}-i\approx-0{,}5708-i .$$<span class="pie">Coincide con la integración numérica directa sobre el segmento (comprobación C5 de verificar_listas.py).</span></div>`)),
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:14mm 16mm 15mm 16mm}
*{box-sizing:border-box}
html{font-size:10.2pt}
body{font-family:'IBM Plex Sans',sans-serif;color:var(--tinta);line-height:1.45;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header .et{font-weight:700;letter-spacing:.22em;font-size:8.6pt;color:var(--ac)}
h1{font-size:22pt;line-height:1.1;margin:2mm 0 2mm;letter-spacing:-.01em}
.lema{margin:0 0 4mm;color:var(--tenue);font-size:11pt}
.preg{margin:0 0 6mm}
.preg h2{break-after:avoid}
.preg+.preg{margin-top:7mm}
.preg h2{font-size:14pt;margin:0 0 2.5mm;display:flex;align-items:center;gap:3mm;border-bottom:1.4px solid var(--tinta);padding-bottom:1.2mm;line-height:1.2}
.preg h2 span{display:inline-grid;place-items:center;width:7.5mm;height:7.5mm;border-radius:50%;background:#f0ae2e;color:#1f1602;font-size:11pt;flex:none}
.preg h3{font-size:11pt;margin:3.2mm 0 1mm;color:var(--cian);break-after:avoid}
.preg p{margin:0 0 1.6mm}
.mate{margin:1.5mm 0}
.res,.ojo{margin:2mm 0;break-inside:avoid}
.res.centro .katex{font-size:1.2em}
.figura{float:right;width:62mm;margin:0 0 3mm 6mm;font-size:38px;text-align:center}
.figura .plano{zoom:.42;margin:0 auto}
.pie-fig{font-size:8.3pt;color:var(--tenue);margin:1mm 0 0;font-family:'IBM Plex Sans';text-align:left;line-height:1.35}
.fila{display:flex;gap:6mm;align-items:flex-start;break-inside:avoid}
.col-t{flex:1;min-width:0}
.fig-t{flex:none;width:52mm;font-size:30px}
.fig-t .plano{zoom:.42}
table.t{width:100%;font-size:9.6pt;margin:1mm 0 2mm}
table.t td,table.t th{text-align:center}
table.t tr:first-child th:first-child{text-align:left}
ol.l li,ul.l li{margin:.6mm 0}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Preguntas sobre integración compleja</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'preguntas_integracion.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>Variable compleja · preguntas sobre integración</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
