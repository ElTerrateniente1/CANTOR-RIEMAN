// Genera documento/Como_se_desarrolla_una_serie_de_Laurent.pdf
//   node construir_laurent.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, circ, region, ptsCirc, pto, etq } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Como_se_desarrolla_una_serie_de_Laurent.pdf');
const M = mate;

const figAnillo = plano({ x: [-2.9, 2.9], y: [-2.6, 2.6], w: 460 },
  region([ptsCirc([0, 0], 1.7), ptsCirc([0, 0], 0.9)], { c: 'c2' }),
  ejes(),
  circ([0, 0], 1.7, { c: 'aux', flecha: false }),
  circ([0, 0], 0.9, { c: 'aux', flecha: false }),
  pto([0, 0], 'z_0', { pos: 'sw' }),
  etq([0, 2.15], 'r<|z-z_0|<R', { c: 'ci chica' }),
);

const figTres = plano({ x: [-3.0, 3.0], y: [-2.6, 2.6], w: 460 },
  region([ptsCirc([0, 0], 1)], { c: 'c3', fill: true }),
  region([ptsCirc([0, 0], 2), ptsCirc([0, 0], 1)], { c: 'c2' }),
  ejes(),
  circ([0, 0], 1, { c: 'aux', flecha: false }),
  circ([0, 0], 2, { c: 'aux', flecha: false }),
  pto([1, 0], '1', { tipo: 'polo', pos: 'n' }),
  pto([2, 0], '2', { tipo: 'polo', pos: 'n' }),
  etq([-0.5, 0.45], '\\text{A}', { c: 've' }),
  etq([-1.05, 1.05], '\\text{B}', { c: 'ci' }),
  etq([-2.1, 2.0], '\\text{C}', { c: 'am' }),
);

const sec = (n, t, c) => `<section class="sec"><h2><span>${n}</span>${t}</h2>${M(c)}</section>`;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · TÉCNICA</div><h1>Cómo se desarrolla una serie de Laurent</h1>
<p class="lema">La idea: nunca se calculan los coeficientes con la fórmula integral. Se <b>reutilizan series conocidas</b> (sobre todo la geométrica) después de manipular algebraicamente la función.</p></header>`,

  sec(1, 'Qué es y dónde vale', r`
<div class="fila"><div class="col">
<p>Si $f$ es analítica en un <b>anillo</b> $r<|z-z_0|<R$, ahí se escribe como</p>
$$f(z)=\underbrace{\sum_{n=1}^{\infty}\frac{a_{-n}}{(z-z_0)^n}}_{\text{parte principal}}+\underbrace{\sum_{n=0}^{\infty}a_n\,(z-z_0)^n}_{\text{parte regular (Taylor)}} .$$
<ul class="l"><li>Es una serie de Taylor a la que se le permiten <b>potencias negativas</b>.</li>
<li>Si $r=0$ (disco perforado $0<|z-z_0|<R$), sirve para estudiar la singularidad $z_0$: el residuo es $a_{-1}$.</li>
<li><b>Depende del anillo.</b> La misma función tiene series distintas en anillos distintos. Por eso siempre hay que decir dónde se desarrolla.</li></ul>
</div><div class="fig">${figAnillo}</div></div>`),

  sec(2, 'Las series que hay que saber', r`
<table class="t izq"><tr><th>Serie</th><th>Vale para</th></tr>
<tr><td>$\displaystyle\frac{1}{1-q}=1+q+q^2+q^3+\cdots=\sum_{n=0}^\infty q^n$ &nbsp; <b>(geométrica)</b></td><td>$|q|<1$</td></tr>
<tr><td>$\displaystyle\frac{1}{1+q}=1-q+q^2-q^3+\cdots$</td><td>$|q|<1$</td></tr>
<tr><td>$\displaystyle e^{w}=1+w+\frac{w^2}{2!}+\frac{w^3}{3!}+\cdots$</td><td>todo $w$</td></tr>
<tr><td>$\displaystyle\sen w=w-\frac{w^3}{3!}+\frac{w^5}{5!}-\cdots$</td><td>todo $w$</td></tr>
<tr><td>$\displaystyle\cos w=1-\frac{w^2}{2!}+\frac{w^4}{4!}-\cdots$</td><td>todo $w$</td></tr></table>
<p>La geométrica es la herramienta central: casi todo ejercicio con funciones racionales se reduce a ella. La condición $|q|<1$ es la que decide cómo factorizar.</p>`),

  sec(3, 'El procedimiento', r`
<ol class="l">
<li><b>Fijar el centro $z_0$ y el anillo.</b> Si no te lo dan, es el disco perforado alrededor de la singularidad que estudias.</li>
<li><b>Escribir todo en la variable $w=z-z_0$.</b> Si $z_0=0$, no hace falta.</li>
<li><b>Separar en fracciones simples</b> si es una función racional con varios factores.</li>
<li><b>Llevar cada término a la forma $\dfrac{1}{1-q}$</b> sacando factor común lo necesario para que $|q|<1$ <b>en ese anillo</b>.</li>
<li><b>Sustituir las series conocidas</b>, multiplicar por los factores que quedaron fuera y ordenar por potencias.</li>
<li><b>Leer lo que pidan</b>: el residuo es el coeficiente de $\frac{1}{z-z_0}$; el tipo de singularidad depende de cuántas potencias negativas hay.</li></ol>
<div class="ojo"><span class="rot">La regla de oro del paso 4.</span> Para $\dfrac{1}{z-a}$ con centro $0$:
<ul class="l"><li>Si en el anillo $|z|<|a|$: sacar $-a$ → $\;\dfrac{1}{z-a}=-\dfrac1a\cdot\dfrac{1}{1-\frac za}$, con $q=\frac za$.</li>
<li>Si en el anillo $|z|>|a|$: sacar $z$ → $\;\dfrac{1}{z-a}=\dfrac1z\cdot\dfrac{1}{1-\frac az}$, con $q=\frac az$.</li></ul>
Siempre se divide por <b>lo más grande</b> de los dos, para que el cociente tenga módulo menor que $1$.</div>`),

  sec(4, 'Ejemplo 1 · Sustituir en una serie conocida: sen z / z³ en 0', r`
<ol class="l">
<li>Serie del seno: $\;\sen z=z-\dfrac{z^3}{6}+\dfrac{z^5}{120}-\cdots$</li>
<li>Dividir término a término entre $z^3$:
$$\frac{\sen z}{z^3}=\frac{1}{z^2}-\frac16+\frac{z^2}{120}-\cdots,\qquad 0<|z|<\infty .$$</li>
<li><b>Lectura:</b> la potencia negativa más baja es $z^{-2}$, así que $0$ es un <b>polo doble</b>. No hay término $\frac1z$: el <b>residuo es $0$</b>.</li></ol>`),

  sec(5, 'Ejemplo 2 · Singularidad esencial: e^(1/z) en 0', r`
<ol class="l">
<li>Serie de la exponencial con $w=\frac1z$ (vale para todo $w$, es decir, todo $z\neq0$):
$$e^{1/z}=1+\frac1z+\frac{1}{2!\,z^2}+\frac{1}{3!\,z^3}+\cdots,\qquad 0<|z|<\infty .$$</li>
<li><b>Lectura:</b> infinitas potencias negativas, así que es una <b>singularidad esencial</b>. Coeficiente de $\frac1z$: $1$, el <b>residuo es $1$</b>.</li></ol>`),

  sec(6, 'Ejemplo 3 · Cambiar de centro: 1/(z(z−1))', r`
<p><b>a) Alrededor de $z_0=0$, en $0<|z|<1$.</b> El factor $\frac1z$ ya está en potencias de $z$. El otro, con $|z|<1$:</p>
$$\frac{1}{z-1}=-\frac{1}{1-z}=-(1+z+z^2+\cdots)$$
$$\frac{1}{z(z-1)}=-\frac1z\,(1+z+z^2+\cdots)=-\frac1z-1-z-z^2-\cdots$$
<p>Polo simple en $0$, residuo $-1$.</p>
<p><b>b) Alrededor de $z_0=1$, en $0<|z-1|<1$.</b> Cambio de variable $w=z-1$, es decir, $z=1+w$:</p>
$$\frac{1}{z(z-1)}=\frac{1}{w\,(1+w)}=\frac1w\,(1-w+w^2-\cdots)=\frac1w-1+w-w^2+\cdots$$
<p>Volviendo a $z$: $\;\dfrac{1}{z-1}-1+(z-1)-(z-1)^2+\cdots$ &nbsp; Polo simple en $1$, residuo $1$.</p>
<p class="pie">Misma función, dos series distintas: cada una describe la función cerca de un punto diferente.</p>`),

  sec(7, 'Ejemplo 4 · Una función, tres anillos: 1/((z−1)(z−2))', r`
<div class="fila"><div class="col">
<p>Centro $0$. Las singularidades $1$ y $2$ dividen el plano en tres regiones: <b>A</b> $|z|<1$, <b>B</b> $1<|z|<2$, <b>C</b> $|z|>2$.</p>
<p><b>Paso común: fracciones simples.</b></p>
$$\frac{1}{(z-1)(z-2)}=\frac{1}{z-2}-\frac{1}{z-1}.$$
<p>(Comprobación: $\frac{(z-1)-(z-2)}{(z-1)(z-2)}=\frac{1}{(z-1)(z-2)}$ ✓)</p>
</div><div class="fig">${figTres}</div></div>
<p>Ahora se aplica la regla de oro a cada término, según la región:</p>
<table class="t izq"><tr><th></th><th>$\dfrac{1}{z-2}$</th><th>$-\dfrac{1}{z-1}$</th></tr>
<tr><td><b>A</b> $|z|<1$</td><td>$|z|<2$: $\;-\dfrac12\cdot\dfrac{1}{1-\frac z2}=-\displaystyle\sum_{n\ge0}\frac{z^n}{2^{n+1}}$</td><td>$|z|<1$: $\;\dfrac{1}{1-z}=\displaystyle\sum_{n\ge0}z^n$</td></tr>
<tr><td><b>B</b> $1<|z|<2$</td><td>$|z|<2$: igual que en A</td><td>$|z|>1$: $\;-\dfrac1z\cdot\dfrac{1}{1-\frac1z}=-\displaystyle\sum_{n\ge0}\frac{1}{z^{n+1}}$</td></tr>
<tr><td><b>C</b> $|z|>2$</td><td>$|z|>2$: $\;\dfrac1z\cdot\dfrac{1}{1-\frac2z}=\displaystyle\sum_{n\ge0}\frac{2^n}{z^{n+1}}$</td><td>$|z|>1$: igual que en B</td></tr></table>
<p><b>Resultado en cada región</b> (sumando las dos columnas):</p>
$$\textbf{A:}\quad f(z)=\sum_{n\ge0}\Big(1-\frac{1}{2^{n+1}}\Big)z^n=\frac12+\frac34\,z+\frac78\,z^2+\cdots$$
$$\textbf{B:}\quad f(z)=\cdots-\frac{1}{z^2}-\frac1z\;-\;\frac12-\frac z4-\frac{z^2}{8}-\cdots$$
$$\textbf{C:}\quad f(z)=\sum_{n\ge0}\frac{2^n-1}{z^{n+1}}=\frac{1}{z^2}+\frac{3}{z^3}+\frac{7}{z^4}+\cdots$$
<ul class="l"><li>En <b>A</b> no hay potencias negativas: es la serie de Taylor (la función es analítica en $|z|<1$).</li>
<li>En <b>B</b> hay potencias de los dos signos: es una serie de Laurent genuina.</li>
<li>En <b>C</b> solo hay potencias negativas.</li></ul>
<div class="idea"><span class="rot">Conexión con las integrales.</span> El coeficiente de $\frac1z$ de la serie en un anillo, multiplicado por $2\pi i$, es la integral sobre cualquier circunferencia de ese anillo. En B vale $-1$: $\oint_{|z|=1.5}f\,dz=-2\pi i$ (dentro solo está el polo $1$, de residuo $-1$). En C vale $0$: $\oint_{|z|=3}f\,dz=0$ (los residuos $-1$ y $+1$ se cancelan).</div>
<p class="pie">Todos los coeficientes de los cuatro ejemplos coinciden con su cálculo numérico mediante la fórmula integral de los coeficientes.</p>`),

  sec(8, 'Errores frecuentes', r`
<ul class="l"><li>Usar la geométrica con $|q|>1$: la serie no converge en ese anillo. Revisa siempre qué es más grande, $|z|$ o $|a|$.</li>
<li>No hacer el cambio $w=z-z_0$ cuando el centro no es $0$: el desarrollo tiene que quedar en potencias de $z-z_0$.</li>
<li>Olvidar multiplicar por el factor que se sacó fuera (el $-\frac1a$ o el $\frac1z$).</li>
<li>Confundir el residuo con el coeficiente de una potencia distinta: es solo el de $\frac{1}{z-z_0}$, en el desarrollo <b>alrededor de $z_0$</b>.</li></ul>`),
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:13mm 15mm 14mm 15mm}
*{box-sizing:border-box}
html{font-size:10pt}
body{font-family:'IBM Plex Sans',sans-serif;color:var(--tinta);line-height:1.45;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header .et{font-weight:700;letter-spacing:.22em;font-size:8.6pt;color:var(--ac)}
h1{font-size:22pt;line-height:1.1;margin:2mm 0 2mm;letter-spacing:-.01em}
.lema{margin:0 0 4mm;color:var(--tenue);font-size:11pt}
.sec{margin:0 0 4.5mm}
.sec h2{font-size:13pt;margin:0 0 2mm;display:flex;align-items:center;gap:3mm;border-bottom:1.4px solid var(--tinta);padding-bottom:1.2mm;line-height:1.2;break-after:avoid}
.sec h2 span{display:inline-grid;place-items:center;width:7.5mm;height:7.5mm;border-radius:50%;background:#f0ae2e;color:#1f1602;font-size:11pt;flex:none}
.sec p{margin:0 0 1.6mm}
.mate{margin:1.5mm 0}
.res,.ojo,.idea{margin:2mm 0;break-inside:avoid}
.fila{display:flex;gap:6mm;align-items:center}
.col{flex:1;min-width:0}
.fig{flex:none;width:58mm;font-size:30px}
.fig .plano{zoom:.42}
table.t{width:100%;font-size:9.5pt;margin:1mm 0 2mm;break-inside:avoid}
table.t td,table.t th{text-align:left;vertical-align:middle}
ol.l li,ul.l li{margin:.8mm 0}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Cómo se desarrolla una serie de Laurent</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'laurent.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 15mm;display:flex;justify-content:space-between"><span>Variable compleja · series de Laurent</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
