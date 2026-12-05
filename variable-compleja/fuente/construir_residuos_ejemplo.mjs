// Genera documento/Como_se_encuentran_los_residuos.pdf (ejemplo desarrollado paso a paso).
//   node construir_residuos_ejemplo.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, circ, disco, pto, etq } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Como_se_encuentran_los_residuos.pdf');
const M = mate;

const fig = plano({ x: [-3.7, 3.9], y: [-3.6, 3.6], w: 480 },
  disco([0, 0], 3, { c: 'suave' }),
  ejes(),
  circ([0, 0], 3, { flecha: [0.13] }),
  circ([0, 0], 1, { c: 'c2', flecha: [0.13] }),
  pto([0, 0], '0', { tipo: 'polo', pos: 'sw' }),
  pto([2, 0], '2', { tipo: 'polo', pos: 'n' }),
  etq([2.55, 2.55], '|z|=3', { c: 'am chica', pos: 'ne' }),
  etq([0.75, -0.75], '|z|=1', { c: 'ci chica', pos: 'se' }),
);

const sec = (n, t, c) => `<section class="sec"><h2><span>${n}</span>${t}</h2>${M(c)}</section>`;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · EJEMPLO DESARROLLADO</div><h1>Cómo se encuentran los residuos</h1>
<p class="lema">Un ejemplo completo, de principio a fin: encontrar las singularidades, clasificarlas, calcular cada residuo por dos caminos y usarlos en una integral.</p></header>`,

  sec('R', 'Recordatorio: qué es un residuo', r`
<p>Cerca de una singularidad aislada $z_0$, la función se desarrolla en <b>serie de Laurent</b> (potencias positivas y negativas de $z-z_0$):</p>
$$f(z)=\cdots+\frac{a_{-2}}{(z-z_0)^2}+\frac{a_{-1}}{z-z_0}+a_0+a_1(z-z_0)+\cdots$$
<p>El <b>residuo</b> es el coeficiente de $\dfrac{1}{z-z_0}$:</p>
<div class="res centro">$$\operatorname*{Res}_{z=z_0}f=a_{-1}$$</div>
<p>Importa porque es lo único que sobrevive al integrar sobre un círculo pequeño alrededor de $z_0$: todas las demás potencias integran $0$, y $\frac{1}{z-z_0}$ integra $2\pi i$. Por eso $\oint f\,dz=2\pi i\sum\operatorname{Res}$.</p>`),

  `<section class="sec"><h2><span>✎</span>El ejemplo</h2>
<div class="fila"><div class="col">${M(r`
<p>Calcular los residuos de</p>
$$f(z)=\frac{e^z}{z^2\,(z-2)}$$
<p>y usarlos para hallar</p>
$$\oint_{|z|=3}f(z)\,dz\qquad\text{y}\qquad\oint_{|z|=1}f(z)\,dz .$$`)}</div><div class="fig">${fig}</div></div></section>`,

  sec(1, 'Encontrar las singularidades', r`
<p>Una función racional (o cociente de funciones enteras) falla donde se anula el <b>denominador</b>. El numerador $e^z$ es entero y nunca vale $0$.</p>
$$z^2\,(z-2)=0\iff z=0\ \ \text{o}\ \ z=2 .$$
<p>Hay dos singularidades aisladas: $z=0$ y $z=2$.</p>`),

  sec(2, 'Clasificarlas: ¿qué orden tiene cada polo?', r`
<p>Regla: si el numerador <b>no</b> se anula en $z_0$ y el denominador tiene allí un cero de orden $m$, entonces $z_0$ es un <b>polo de orden $m$</b>. El orden se lee en el exponente del factor.</p>
<table class="t izq"><tr><th>Punto</th><th>Factor del denominador</th><th>¿Numerador se anula?</th><th>Tipo</th></tr>
<tr><td>$z=0$</td><td>$z^2$ (exponente $2$)</td><td>$e^0=1\neq0$</td><td><b>polo doble</b> ($m=2$)</td></tr>
<tr><td>$z=2$</td><td>$(z-2)^1$ (exponente $1$)</td><td>$e^2\neq0$</td><td><b>polo simple</b> ($m=1$)</td></tr></table>
<div class="ojo"><span class="rot">Cuidado.</span> Si el numerador también se anula en el punto, el orden baja. Por ejemplo, $\frac{\sen z}{z^2}$ tiene en $0$ un polo <b>simple</b>, no doble, porque $\sen z$ aporta un cero. Ver la sección 6.</div>`),

  sec(3, 'Residuo en el polo simple z = 2', r`
<p><b>Fórmula para polo simple:</b> multiplicar por el factor que se anula y tomar el límite.</p>
$$\operatorname*{Res}_{z=z_0}f=\lim_{z\to z_0}(z-z_0)\,f(z).$$
<ol class="l">
<li>Multiplicar por $(z-2)$: el factor se cancela.
$$(z-2)\,f(z)=(z-2)\cdot\frac{e^z}{z^2\,(z-2)}=\frac{e^z}{z^2}.$$</li>
<li>Evaluar en $z=2$ (la función que queda es continua allí):
$$\operatorname*{Res}_{z=2}f=\frac{e^2}{2^2}=\frac{e^2}{4}\approx1{,}847 .$$</li></ol>
<p><b>Atajo práctico:</b> «tapar» el factor $(z-2)$ con el dedo y evaluar todo lo demás en $z=2$.</p>
<p><b>Comprobación con la regla $p/q$</b> (útil cuando el denominador no está factorizado): si $f=\frac{p}{q}$ con $q$ un cero simple en $z_0$, entonces $\operatorname{Res}=\frac{p(z_0)}{q'(z_0)}$. Aquí $p=e^z$ y $q=z^3-2z^2$, con $q'=3z^2-4z$:</p>
$$\frac{p(2)}{q'(2)}=\frac{e^2}{3\cdot4-4\cdot2}=\frac{e^2}{4}\ \ \checkmark$$`),

  sec(4, 'Residuo en el polo doble z = 0', r`
<p><b>Fórmula para polo de orden $m$:</b></p>
$$\operatorname*{Res}_{z=z_0}f=\frac{1}{(m-1)!}\lim_{z\to z_0}\frac{d^{\,m-1}}{dz^{\,m-1}}\Big[(z-z_0)^m f(z)\Big].$$
<p>Con $m=2$: multiplicar por $(z-z_0)^2$, derivar <b>una</b> vez, evaluar. El factor $\frac{1}{1!}=1$.</p>
<ol class="l">
<li><b>Quitar el polo.</b> Multiplicar por $z^2$:
$$g(z)=z^2\,f(z)=\frac{e^z}{z-2}.$$
$g$ ya es analítica cerca de $0$.</li>
<li><b>Derivar una vez</b> (regla del cociente):
$$g'(z)=\frac{e^z\,(z-2)-e^z\cdot1}{(z-2)^2}=\frac{e^z\,(z-3)}{(z-2)^2}.$$</li>
<li><b>Evaluar en $z=0$:</b>
$$g'(0)=\frac{e^0\,(0-3)}{(0-2)^2}=\frac{-3}{4}.$$</li>
<li><b>Dividir por $(m-1)!=1!=1$:</b>
$$\operatorname*{Res}_{z=0}f=-\frac34 .$$</li></ol>
<div class="ojo"><span class="rot">Error típico.</span> Evaluar $g(0)=-\tfrac12$ sin derivar. Eso es el coeficiente $a_{-2}$ (el de $\frac{1}{z^2}$), no el residuo. En un polo doble <b>siempre</b> hay que derivar una vez.</div>
<p><b>Comprobación con la serie de Laurent.</b> Desarrollamos $g(z)=\frac{e^z}{z-2}$ alrededor de $0$:</p>
$$\frac{1}{z-2}=-\frac12\cdot\frac{1}{1-\frac z2}=-\frac12\Big(1+\frac z2+\frac{z^2}{4}+\cdots\Big),\qquad e^z=1+z+\frac{z^2}{2}+\cdots$$
$$g(z)=-\frac12\Big(1+z+\cdots\Big)\Big(1+\frac z2+\cdots\Big)=-\frac12\Big(1+\frac32\,z+\cdots\Big)=-\frac12-\frac34\,z+\cdots$$
<p>Dividiendo entre $z^2$:</p>
$$f(z)=\frac{g(z)}{z^2}=-\frac{1}{2}\cdot\frac{1}{z^2}\;\boxed{-\;\frac34\cdot\frac1z}\;+\cdots$$
<p>El coeficiente de $\frac1z$ es $-\frac34$ ✓. La serie también muestra por qué hay que derivar: el residuo es el coeficiente de $z$ en $g$, y ese coeficiente es $g'(0)$.</p>`),

  sec(5, 'Usar los residuos en las integrales', r`
<p>Teorema de los residuos: $\displaystyle\oint_\gamma f\,dz=2\pi i\sum\operatorname{Res}$, sumando <b>solo los polos que están dentro</b> de $\gamma$.</p>
<table class="t izq"><tr><th>Curva</th><th>Polos dentro</th><th>Suma de residuos</th><th>Integral</th></tr>
<tr><td>$|z|=3$</td><td>$0$ y $2$ ($|0|,|2|<3$)</td><td>$-\frac34+\frac{e^2}{4}=\frac{e^2-3}{4}$</td><td>$2\pi i\cdot\frac{e^2-3}{4}=\frac{\pi i\,(e^2-3)}{2}\approx6{,}894\,i$</td></tr>
<tr><td>$|z|=1$</td><td>solo $0$ ($|2|=2>1$)</td><td>$-\frac34$</td><td>$2\pi i\cdot\left(-\frac34\right)=-\frac{3\pi i}{2}$</td></tr></table>
<p class="pie">Ambos resultados y los dos residuos coinciden con una integración numérica directa sobre las circunferencias.</p>`),

  sec(6, 'Otros tres casos que conviene reconocer', r`
<table class="t izq"><tr><th>Función y punto</th><th>Tipo</th><th>Cómo se calcula</th><th>Residuo</th></tr>
<tr><td>$\dfrac{\sen z}{z^2}$ en $0$</td><td>polo <b>simple</b> (el seno aporta un cero)</td><td>$\dfrac{\sen z}{z^2}=\dfrac{1}{z}-\dfrac{z}{6}+\cdots$</td><td>$1$</td></tr>
<tr><td>$\dfrac{\sen z}{z}$ en $0$</td><td><b>evitable</b> (sin potencias negativas)</td><td>$\dfrac{\sen z}{z}=1-\dfrac{z^2}{6}+\cdots$</td><td>$0$</td></tr>
<tr><td>$z^2\,e^{1/z}$ en $0$</td><td><b>esencial</b> (infinitas potencias negativas)</td><td>$z^2\Big(1+\dfrac1z+\dfrac{1}{2z^2}+\dfrac{1}{6z^3}+\cdots\Big)$: el término $\frac1z$ es $\frac{1}{6z}$</td><td>$\dfrac16$</td></tr></table>
<p>En una singularidad esencial no hay fórmula: se escribe la serie de Laurent y se lee el coeficiente de $\frac1z$.</p>`),

  sec(7, 'Resumen: qué método usar', r`
<p><b>Orden de trabajo:</b> ① singularidades (ceros del denominador) → ② cuáles están dentro de la curva → ③ orden de cada una (revisar si el numerador también se anula) → ④ residuo con el método de la tabla → ⑤ sumar y multiplicar por $2\pi i$.</p>
<table class="t izq"><tr><th>Situación</th><th>Método</th></tr>
<tr><td>Polo simple, denominador factorizado</td><td>Tapar el factor y evaluar: $\lim (z-z_0)f(z)$</td></tr>
<tr><td>Polo simple, denominador sin factorizar</td><td>Regla $p/q$: $\;p(z_0)/q'(z_0)$</td></tr>
<tr><td>Polo de orden $m\ge2$</td><td>Multiplicar por $(z-z_0)^m$, derivar $m-1$ veces, evaluar y dividir por $(m-1)!$</td></tr>
<tr><td>Singularidad evitable</td><td>Residuo $0$</td></tr>
<tr><td>Singularidad esencial (como $e^{1/z}$)</td><td>Serie de Laurent: leer el coeficiente de $\frac1z$</td></tr></table>
`),
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:12mm 15mm 13mm 15mm}
*{box-sizing:border-box}
html{font-size:9.9pt}
body{font-family:'IBM Plex Sans',sans-serif;color:var(--tinta);line-height:1.45;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header .et{font-weight:700;letter-spacing:.22em;font-size:8.6pt;color:var(--ac)}
h1{font-size:22pt;line-height:1.1;margin:2mm 0 2mm;letter-spacing:-.01em}
.lema{margin:0 0 4mm;color:var(--tenue);font-size:11pt}
.sec{margin:0 0 4mm}
.sec h2{font-size:13.5pt;margin:0 0 2mm;display:flex;align-items:center;gap:3mm;border-bottom:1.4px solid var(--tinta);padding-bottom:1.2mm;line-height:1.2;break-after:avoid}
.sec h2 span{display:inline-grid;place-items:center;width:7.5mm;height:7.5mm;border-radius:50%;background:#f0ae2e;color:#1f1602;font-size:11pt;flex:none}
.sec p{margin:0 0 1.6mm}
.mate{margin:1.5mm 0}
.res,.ojo{margin:2mm 0;break-inside:avoid}
.res.centro .katex{font-size:1.15em}
.fila{display:flex;gap:6mm;align-items:center}
.col{flex:1;min-width:0}
.fig{flex:none;width:62mm;font-size:30px}
.fig .plano{zoom:.42}
table.t{width:100%;font-size:9.6pt;margin:1mm 0 2mm;break-inside:avoid}
table.t td,table.t th{text-align:left;vertical-align:middle}
ol.l li,ul.l li{margin:.8mm 0}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Cómo se encuentran los residuos</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'residuos_ejemplo.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>Variable compleja · cómo se encuentran los residuos</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
