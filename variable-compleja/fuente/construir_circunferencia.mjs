// Genera documento/Parametrizacion_circunferencia.pdf (ficha: parametrización de la circunferencia paso a paso).
//   node construir_circunferencia.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, circ, seg, arco, pto, etq } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Parametrizacion_circunferencia.pdf');

const t0 = 0.75, c = [1, 1.2], R = 1.35;
const P = [c[0] + R * Math.cos(t0), c[1] + R * Math.sin(t0)];
const figGeneral = plano({ x: [-0.6, 3.3], y: [-0.5, 3.0], w: 560 },
  ejes(),
  circ(c, R, { flecha: [0.3, 0.8] }),
  seg(c, P, { c: 'c2 fina', tex: 'r', pos: 'nw' }),
  seg(c, [c[0] + R, c[1]], { c: 'aux' }),
  arco(c, 0.42, 0, t0, { c: 'c3 fina', flecha: false, tex: 't', pos: 'e' }),
  seg([P[0], c[1]], P, { c: 'aux' }),
  pto(c, 'c=a+ib', { pos: 'sw' }),
  pto(P, '\\gamma(t)=c+re^{it}', { pos: 'ne' }),
  pto([c[0] + R, c[1]], '\\gamma(0)', { pos: 'se', c: 'am' }),
  etq([P[0] + 0.2, (P[1] + c[1]) / 2], 'r\\,\\mathrm{sen}\\,t', { pos: 'e', c: 'tenue chica' }),
  etq([(c[0] + P[0]) / 2, c[1] - 0.05], 'r\\cos t', { pos: 's', c: 'tenue chica' }),
);

const cE = [1, 2], RE = 3;
const figEjemplo = plano({ x: [-3.4, 5.4], y: [-1.8, 5.8], w: 470 },
  ejes(),
  circ(cE, RE, { flecha: [0.12, 0.62] }),
  pto(cE, '1+2i', { pos: 'se' }),
  pto([4, 2], '4+2i', { pos: 'e', c: 'am' }),
  pto([1, 5], '1+5i', { pos: 'ne' }),
  pto([-2, 2], '-2+2i', { pos: 'w' }),
  pto([1, -1], '1-i', { pos: 'se' }),
);

const paso = (n, titulo, cuerpo) => `<section class="paso"><h2><span>${n}</span>${titulo}</h2>${mate(cuerpo)}</section>`;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · FICHA DE ESTUDIO</div><h1>Parametrización de la circunferencia, paso a paso</h1>
<p class="lema">${mate(r`Objetivo: parametrizar la circunferencia de centro $c=a+ib$ y radio $r$, recorrida una vez en sentido antihorario (orientación positiva).`)}</p></header>`,
  `<div class="figura">${figGeneral}<p class="pie-fig">${mate(r`El parámetro $t$ es el ángulo del radio con la horizontal.`)}</p></div>`,
  paso(1, 'Escribir la ecuación de la curva', r`<p>Un punto $z=x+iy$ está en la circunferencia si su distancia al centro es $r$:</p>
$$|z-c|=r.$$
<p>En coordenadas reales, elevando al cuadrado:</p>
$$(x-a)^2+(y-b)^2=r^2.$$`),
  paso(2, 'Llevarla a la forma de una identidad conocida', r`<p>Dividiendo entre $r^2$:</p>
$$\left(\frac{x-a}{r}\right)^2+\left(\frac{y-b}{r}\right)^2=1.$$
<p>Son dos cantidades cuyos cuadrados suman $1$: exactamente la forma de la identidad</p>
$$\cos^2 t+\sen^2 t=1.$$`),
  paso(3, 'Elegir el parámetro', r`<p>Igualamos cada cantidad a la función correspondiente de la identidad:</p>
$$\frac{x-a}{r}=\cos t,\qquad \frac{y-b}{r}=\sen t.$$
<p>Con esta elección la ecuación del paso 2 se cumple <b>para todo</b> $t$. El parámetro $t$ es el <b>ángulo</b> que forma el radio con la horizontal.</p>`),
  paso(4, 'Despejar x(t) e y(t)', r`$$x(t)=a+r\cos t,\qquad y(t)=b+r\sen t.$$`),
  paso(5, 'Escribirlo como número complejo', r`$$\begin{aligned}\gamma(t)&=x(t)+i\,y(t)\\&=(a+r\cos t)+i\,(b+r\sen t)\\&=(a+ib)+r\,(\cos t+i\sen t).\end{aligned}$$
<p>Por la fórmula de Euler, $\cos t+i\sen t=e^{it}$, así que</p>
<div class="res centro">$$\gamma(t)=c+r\,e^{it}$$</div>`),
  paso(6, 'Elegir el intervalo', r`<ul class="l"><li>En $t=0$: $\gamma(0)=c+r$, el punto más a la derecha.</li>
<li>Al aumentar $t$, el ángulo crece y el punto gira en <b>sentido antihorario</b>.</li>
<li>En $t=2\pi$ se vuelve a $c+r$, tras una vuelta completa.</li></ul>
<p>Para una vuelta en sentido positivo: $\;0\le t\le 2\pi$. Para el sentido <b>horario</b> se usa $\gamma(t)=c+r\,e^{-it}$ en el mismo intervalo.</p>`),
  paso(7, 'Verificar', r`<ol class="l"><li><b>Está sobre la curva:</b> $\;|\gamma(t)-c|=|r\,e^{it}|=r\,|e^{it}|=r\cdot1=r$. ✓</li>
<li><b>Extremos:</b> empieza y termina en $c+r$, como corresponde a una curva cerrada. ✓</li>
<li><b>Sentido:</b> el ángulo crece, así que el giro es antihorario. ✓</li></ol>`),
  paso(8, 'Calcular lo que pide la integral', r`$$\gamma'(t)=i\,r\,e^{it},\qquad dz=i\,r\,e^{it}\,dt.$$
<p>Con esto:</p>
$$\oint_{|z-c|=r}f(z)\,dz=\int_0^{2\pi}f\big(c+r\,e^{it}\big)\,i\,r\,e^{it}\,dt.$$`),
  `<section class="paso ejemplo"><h2><span>✎</span>Ejemplo numérico</h2>
<p>${mate(r`Circunferencia $|z-(1+2i)|=3$: centro $c=1+2i$, radio $r=3$.`)}</p>
<div class="fila-ej"><div class="col-ej">
<table class="t">${[
    ['Ecuación real', r`$(x-1)^2+(y-2)^2=9$`],
    ['Coordenadas', r`$x=1+3\cos t,\quad y=2+3\sen t$`],
    ['Forma compleja', r`$\gamma(t)=1+2i+3e^{it},\quad 0\le t\le 2\pi$`],
    ['Derivada', r`$\gamma'(t)=3i\,e^{it}$`],
  ].map(([a, b]) => `<tr><th>${a}</th><td>${mate(b)}</td></tr>`).join('')}</table>
<p class="sub">Comprobación en algunos puntos</p>
<table class="t">
<tr><th>${mate('$t$')}</th><th>${mate(r`$\gamma(t)$`)}</th><th>Posición</th></tr>
${[['0', '4+2i', 'derecha'], ['\\pi/2', '1+5i', 'arriba'], ['\\pi', '-2+2i', 'izquierda'], ['3\\pi/2', '1-i', 'abajo']]
    .map(([a, b, p]) => `<tr><td>${mate('$' + a + '$')}</td><td>${mate('$' + b + '$')}</td><td>${p}</td></tr>`).join('')}
</table>
<p>El recorrido derecha → arriba → izquierda → abajo confirma el sentido antihorario.</p>
</div><div class="fig-ej">${figEjemplo}</div></div>
<p><b>Aplicación:</b></p>
${mate(r`$$\oint_{|z-(1+2i)|=3}\frac{dz}{z-(1+2i)}=\int_0^{2\pi}\frac{3i\,e^{it}}{3e^{it}}\,dt=\int_0^{2\pi}i\,dt=2\pi i.$$`)}
</section>`,
  `<section class="paso"><h2><span>+</span>Variantes frecuentes</h2>
<table class="t ancha">
<tr><th>Curva</th><th>Parametrización</th></tr>
${[
    ['Arco del ángulo θ₁ al θ₂', r`$c+r\,e^{it},\quad \theta_1\le t\le\theta_2$`],
    ['Semicircunferencia superior centrada en 0', r`$r\,e^{it},\quad 0\le t\le\pi$`],
    ['Cuarto de círculo en el primer cuadrante', r`$r\,e^{it},\quad 0\le t\le\pi/2$`],
    ['Circunferencia en sentido horario', r`$c+r\,e^{-it},\quad 0\le t\le 2\pi$`],
  ].map(([a, b]) => `<tr><td>${a}</td><td>${mate(b)}</td></tr>`).join('')}
</table></section>`,
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:13mm 16mm 14mm 16mm}
*{box-sizing:border-box}
html{font-size:10.2pt}
body{font-family:'IBM Plex Sans',sans-serif;color:var(--tinta);line-height:1.45;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header .et{font-weight:700;letter-spacing:.22em;font-size:8.6pt;color:var(--ac)}
h1{font-size:22pt;line-height:1.1;margin:2mm 0 2mm;letter-spacing:-.01em}
.lema{margin:0 0 4mm;color:var(--tenue);font-size:11pt}
.figura{float:right;width:66mm;margin:0 0 3mm 6mm;font-size:38px;text-align:center}
.figura .plano{zoom:.42;margin:0 auto}
.pie-fig{font-size:8.5pt;color:var(--tenue);margin:1mm 0 0;font-family:'IBM Plex Sans'}
.paso{margin:0 0 3.2mm;break-inside:avoid}
.paso h2{font-size:12.5pt;margin:0 0 1.5mm;display:flex;align-items:center;gap:2.5mm;border-bottom:1.2px solid var(--tinta);padding-bottom:1mm}
.paso h2 span{display:inline-grid;place-items:center;width:6.5mm;height:6.5mm;border-radius:50%;background:var(--ac-lleno,#f0ae2e);color:#1f1602;font-size:9.5pt;flex:none}
.paso p{margin:0 0 1.5mm}
.mate{margin:1.5mm 0}
.res{padding:2mm 3mm;margin:1.5mm 0}
.res .katex{font-size:1.25em}
.ejemplo{break-inside:auto}
.fila-ej{display:flex;gap:6mm;align-items:flex-start}
.col-ej{flex:1;min-width:0}
.fig-ej{flex:none;width:58mm;font-size:38px}
.fig-ej .plano{zoom:.42}
.sub{font-weight:600;margin:3mm 0 1mm!important}
table.t{width:100%;font-size:9.8pt;margin:0 0 2mm}
table.t th{white-space:nowrap}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Parametrización de la circunferencia</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'circunferencia.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 17mm;display:flex;justify-content:space-between"><span>Variable compleja · parametrización de la circunferencia</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
