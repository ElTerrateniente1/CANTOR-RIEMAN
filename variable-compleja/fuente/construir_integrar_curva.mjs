// Genera documento/Que_es_integrar_sobre_una_curva.pdf
//   node construir_integrar_curva.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, circ, seg, curva, pto, etq } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Que_es_integrar_sobre_una_curva.pdf');
const M = mate;

// Figura 1: la recta real cortada en trozos
const figReal = plano({ x: [-0.3, 4.3], y: [-0.7, 1.0], w: 520 },
  seg([0, 0], [4, 0], { c: 'fina' }),
  ...[0, 1, 2, 3, 4].map((k) => pto([k, 0], `x_${k}`, { pos: 's' })),
  ...[0, 1, 2, 3].map((k) => seg([k + 0.08, 0.35], [k + 0.92, 0.35], { c: 'c2 fina', flecha: 'fin', tam: 0.7 })),
  etq([1.5, 0.62], '\\Delta x_k', { c: 'ci' }),
);

// Figura 2: una curva cortada en trozos, con los pasos Δz como flechas
const G = (t) => [0.3 + 3.2 * t, 0.4 + 2.2 * Math.sin(Math.PI * t * 0.9) + 0.3 * t];
const ts = [0, 0.2, 0.4, 0.6, 0.8, 1];
const figCurva = plano({ x: [-0.4, 4.1], y: [-0.3, 3.2], w: 560 },
  ejes(),
  curva(G, 0, 1, { c: 'aux' }),
  ...ts.slice(1).map((t, k) => seg(G(ts[k]), G(t), { c: 'c2', flecha: 'fin', tam: 0.8 })),
  ...ts.map((t, k) => pto(G(t), `z_${k}`, { pos: k === 0 ? 'w' : k === 5 ? 'e' : 'nw' })),
  etq([2.6, 0.55], '\\Delta z_k=z_k-z_{k-1}', { c: 'ci' }),
);

// Figura 3: en la circunferencia, cada paso es perpendicular al radio
const a = 0.9;
const P = [Math.cos(a), Math.sin(a)];
const figPaso = plano({ x: [-1.6, 1.9], y: [-1.5, 1.9], w: 460 },
  ejes({ nombres: false }),
  circ([0, 0], 1, { c: 'aux', flecha: false }),
  seg([0, 0], P, { c: 'fina' }),
  etq([0.42, 0.22], 'z-c=r\\,e^{it}', { c: 'chica', pos: 'e' }),
  seg(P, [P[0] - 0.6 * Math.sin(a), P[1] + 0.6 * Math.cos(a)], { c: 'c2', flecha: 'fin' }),
  etq([-1.0, 1.55], 'dz=i\\,r\\,e^{it}dt', { c: 'ci' }),
  pto([0, 0], 'c', { pos: 'sw' }),
);

const sec = (n, t, c) => `<section class="sec"><h2><span>${n}</span>${t}</h2>${M(c)}</section>`;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · CONCEPTO CLAVE</div><h1>¿Qué significa integrar sobre una curva?</h1>
<p class="lema">La idea es la misma que en cálculo: <b>cortar en trozos pequeños, multiplicar y sumar</b>. Lo único nuevo es que ahora se camina por una curva del plano, y cada paso es un número complejo.</p></header>`,

  sec(1, 'Recordatorio: la integral de cálculo', r`
<div class="fila"><div class="col">
<p>$\int_a^b f(x)\,dx$ significa:</p>
<ol class="l"><li>Cortar el segmento $[a,b]$ en trozos con puntos $a=x_0<x_1<\dots<x_n=b$.</li>
<li>En cada trozo, multiplicar el <b>valor de la función</b> $f(x_k)$ por el <b>tamaño del paso</b> $\Delta x_k=x_k-x_{k-1}$.</li>
<li>Sumar todo y hacer los trozos cada vez más pequeños:</li></ol>
$$\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{k=1}^n f(x_k)\,\Delta x_k .$$
<p>El símbolo $dx$ significa «paso pequeño a lo largo del camino». En cálculo el camino es un trozo del eje real, así que los pasos son números reales.</p>
</div><div class="fig">${figReal}</div></div>`),

  sec(2, 'La integral sobre una curva: la misma receta', r`
<div class="fila"><div class="col">
<p>Ahora el camino es una curva $\gamma$ en el plano complejo, recorrida en un sentido. $\int_\gamma f(z)\,dz$ significa:</p>
<ol class="l"><li><b>Caminar</b> por la curva, del punto inicial al final, marcando puntos en orden: $z_0,z_1,\dots,z_n$.</li>
<li>Cada <b>paso</b> es $\Delta z_k=z_k-z_{k-1}$. Es un número complejo: tiene <b>longitud</b> (cuánto avanzas) y <b>dirección</b> (hacia dónde).</li>
<li>Multiplicar el valor de la función en ese punto por el paso, $f(z_k)\,\Delta z_k$, y sumar:</li></ol>
</div><div class="fig">${figCurva}</div></div>
<div class="res centro">$$\int_\gamma f(z)\,dz=\lim_{n\to\infty}\sum_{k=1}^n f(z_k)\,\Delta z_k$$</div>
<p><b>Esto es la definición.</b> Todo lo demás (parametrizar, primitivas, residuos) son técnicas para calcular ese límite sin sumar a mano.</p>
<div class="ojo"><span class="rot">Lo que NO es.</span> No es el «área bajo la curva». El paso $\Delta z_k$ es complejo, así que $f(z_k)\,\Delta z_k$ es un producto de números complejos: rota y escala. Por eso:
<ul class="l"><li>el resultado es en general un número complejo;</li>
<li>el <b>sentido</b> importa: recorrer la curva al revés invierte todos los pasos y cambia el signo del resultado;</li>
<li>dos caminos distintos entre los mismos puntos pueden dar resultados distintos (salvo que $f$ tenga primitiva).</li></ul></div>`),

  sec(3, 'Verlo con números: 1/z alrededor de la circunferencia unitaria', r`
<p>Tomamos $f(z)=\frac1z$ y la circunferencia $|z|=1$. Repartimos $n$ puntos igualmente espaciados, $z_k=e^{2\pi i k/n}$, y calculamos la suma $\sum f(z_k)\,\Delta z_k$ directamente, sin ninguna fórmula:</p>
<table class="t"><tr><th>Número de trozos $n$</th><td>$4$</td><td>$8$</td><td>$16$</td><td>$100$</td><td>$1000$</td></tr>
<tr><th>$\sum f(z_k)\,\Delta z_k$</th><td>$4+4i$</td><td>$2{,}343+5{,}657\,i$</td><td>$1{,}218+6{,}123\,i$</td><td>$0{,}197+6{,}279\,i$</td><td>$0{,}020+6{,}283\,i$</td></tr></table>
<p>Al hacer los trozos más pequeños, la suma se acerca a $0+6{,}2832\,i=2\pi i$. Ese límite es la integral:</p>
$$\oint_{|z|=1}\frac{dz}{z}=2\pi i .$$
<p class="pie">Para $n=4$: los puntos son $1,i,-1,-i$. Cada término vale $\frac{1}{z_k}(z_k-z_{k-1})=1-\frac{z_{k-1}}{z_k}=1-(-i)=1+i$, y cuatro términos suman $4+4i$.</p>`),

  sec(4, 'De la suma a la fórmula: por qué aparece γ′(t)', r`
<p>Para calcular el límite sin sumar a mano, se etiqueta cada punto del camino con un número real $t$, como si fuera el <b>tiempo</b>: en el instante $t$ estás en el punto $z=\gamma(t)$. Eso es parametrizar.</p>
<p>Si entre dos marcas pasa un tiempo pequeño $\Delta t$, el paso que das es aproximadamente <b>velocidad × tiempo</b>:</p>
$$\Delta z_k=\gamma(t_k)-\gamma(t_{k-1})\approx\gamma'(t_k)\,\Delta t .$$
<p>Sustituyendo en la suma:</p>
$$\sum_k f(z_k)\,\Delta z_k\;\approx\;\sum_k f\big(\gamma(t_k)\big)\,\gamma'(t_k)\,\Delta t\;\xrightarrow[\Delta t\to0]{}\;\int_a^b f\big(\gamma(t)\big)\,\gamma'(t)\,dt .$$
<div class="res centro">$$\int_\gamma f(z)\,dz=\int_a^b f\big(\gamma(t)\big)\,\gamma'(t)\,dt,\qquad dz=\gamma'(t)\,dt$$</div>
<p>Cada pieza de la fórmula tiene un significado:</p>
<table class="t izq"><tr><th>Pieza</th><th>Significado</th></tr>
<tr><td>$\gamma(t)$</td><td>dónde estás en el instante $t$</td></tr>
<tr><td>$a\le t\le b$</td><td>cuándo empiezas y cuándo terminas de caminar (los límites)</td></tr>
<tr><td>$f(\gamma(t))$</td><td>el valor de la función donde estás</td></tr>
<tr><td>$\gamma'(t)\,dt$</td><td>el paso pequeño que das: velocidad por tiempo</td></tr>
<tr><td>$\int_a^b\dots dt$</td><td>sumar todas las contribuciones del recorrido</td></tr></table>`),

  sec(5, 'La circunferencia, leída con esta idea', r`
<div class="fila"><div class="col">
<p>En $\oint_{|z-c|=r}\frac{dz}{z-c}$, con $\gamma(t)=c+r\,e^{it}$:</p>
<ul class="l"><li><b>Dónde estás:</b> a distancia $r$ del centro, en el ángulo $t$: $\;z-c=r\,e^{it}$.</li>
<li><b>El paso:</b> $dz=i\,r\,e^{it}\,dt$. Multiplicar por $i$ gira $90^\circ$, así que el paso es <b>perpendicular al radio</b> (tangente a la circunferencia) y mide $r\,dt$ (radio por ángulo, la longitud de un arco).</li>
<li><b>La contribución de cada paso:</b>
$$f(z)\,dz=\frac{1}{r\,e^{it}}\cdot i\,r\,e^{it}\,dt=i\,dt .$$
Cada paso aporta $i$ por el ángulo que avanzaste.</li>
<li><b>Sumar todo el recorrido:</b> el ángulo total de una vuelta es $2\pi$, así que $\int_0^{2\pi}i\,dt=2\pi i$.</li></ul>
</div><div class="fig">${figPaso}</div></div>
<p>Por eso el resultado no depende del radio: lo que se suma es el ángulo recorrido, y una vuelta siempre son $2\pi$.</p>`),

  sec(6, 'Cómo usar esto al desarrollar una integral', r`
<p>Antes de escribir fórmulas, responde estas tres preguntas. Cada respuesta es un paso del cálculo:</p>
<table class="t izq"><tr><th>Pregunta</th><th>Se traduce en</th><th>Circunferencia $|z-c|=r$</th></tr>
<tr><td>1. ¿Por dónde camino y cuándo empiezo y termino?</td><td>$\gamma(t)$ y los límites $a\le t\le b$</td><td>$c+r\,e^{it}$, $\;0\le t\le2\pi$</td></tr>
<tr><td>2. ¿Qué paso doy en cada instante?</td><td>$dz=\gamma'(t)\,dt$</td><td>$i\,r\,e^{it}\,dt$</td></tr>
<tr><td>3. ¿Cuánto vale la función donde estoy?</td><td>$f(\gamma(t))$</td><td>$\dfrac{1}{r\,e^{it}}$</td></tr>
<tr><td>Sumar</td><td>$\int_a^b f(\gamma(t))\,\gamma'(t)\,dt$</td><td>$\int_0^{2\pi}i\,dt=2\pi i$</td></tr></table>
<p class="pie"><b>Interpretación física (opcional).</b> Escribiendo $f=u+iv$ y $dz=dx+i\,dy$: $\;\int_\gamma f\,dz=\int_\gamma(u\,dx-v\,dy)+i\int_\gamma(v\,dx+u\,dy)$. La parte real es el trabajo (circulación) del campo vectorial $(u,-v)$ a lo largo de la curva, y la parte imaginaria es su flujo a través de ella. Es la conexión con las integrales de línea de cálculo vectorial.</p>`),
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:14mm 16mm 15mm 16mm}
*{box-sizing:border-box}
html{font-size:10.3pt}
body{font-family:'IBM Plex Sans',sans-serif;color:var(--tinta);line-height:1.45;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header .et{font-weight:700;letter-spacing:.22em;font-size:8.6pt;color:var(--ac)}
h1{font-size:22pt;line-height:1.1;margin:2mm 0 2mm;letter-spacing:-.01em}
.lema{margin:0 0 4mm;color:var(--tenue);font-size:11pt}
.sec{margin:0 0 5mm}
.sec h2{font-size:13.5pt;margin:0 0 2mm;display:flex;align-items:center;gap:3mm;border-bottom:1.4px solid var(--tinta);padding-bottom:1.2mm;line-height:1.2;break-after:avoid}
.sec h2 span{display:inline-grid;place-items:center;width:7.5mm;height:7.5mm;border-radius:50%;background:#f0ae2e;color:#1f1602;font-size:11pt;flex:none}
.sec p{margin:0 0 1.6mm}
.mate{margin:1.5mm 0}
.res,.ojo{margin:2mm 0;break-inside:avoid}
.res.centro .katex{font-size:1.15em}
.fila{display:flex;gap:6mm;align-items:flex-start}
.col{flex:1;min-width:0}
.fig{flex:none;width:60mm;font-size:30px;margin-top:2mm}
.fig .plano{zoom:.42}
table.t{width:100%;font-size:9.6pt;margin:1mm 0 2mm;break-inside:avoid}
table.t td,table.t th{text-align:center}
table.t.izq td,table.t.izq th{text-align:left}
ol.l li,ul.l li{margin:.6mm 0}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Qué es integrar sobre una curva</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'integrar_curva.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>Variable compleja · qué es integrar sobre una curva</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
