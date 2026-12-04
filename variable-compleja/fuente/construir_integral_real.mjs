// Genera documento/Integral_real_con_residuos.pdf (ejemplo desarrollado: ∫ dx/(x⁴+1)).
//   node construir_integral_real.mjs
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { mate, r } from './lib/mate.mjs';
import { cssFuentes, cssKatex, CSS_BLOQUES, TEMA_CLARO, RAIZ } from './lib/estilos.mjs';
import { plano, ejes, arco, seg, pto, etq, PI } from './lib/plano.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BUILD = process.env.VC_BUILD || path.join(RAIZ, 'build');
const PDF = path.join(RAIZ, '..', 'documento', 'Integral_real_con_residuos.pdf');
const M = mate;
const s2 = Math.SQRT1_2;

const fig = plano({ x: [-2.9, 2.9], y: [-1.3, 2.9], w: 470 },
  ejes(),
  seg([-2.3, 0], [2.3, 0], { flecha: 0.75 }),
  arco([0, 0], 2.3, 0, PI, { flecha: [0.3, 0.7] }),
  pto([s2, s2], 'e^{i\\pi/4}', { tipo: 'polo', pos: 'e' }),
  pto([-s2, s2], 'e^{3i\\pi/4}', { tipo: 'polo', pos: 'w' }),
  pto([s2, -s2], 'e^{-i\\pi/4}', { tipo: 'polo', pos: 'e', c: 'fuera' }),
  pto([-s2, -s2], 'e^{-3i\\pi/4}', { tipo: 'polo', pos: 'w', c: 'fuera' }),
  etq([2.3, 0], 'R', { pos: 's', c: 'tenue chica' }),
  etq([-2.3, 0], '-R', { pos: 's', c: 'tenue chica' }),
  etq([1.75, 1.75], 'C_R', { c: 'am', pos: 'ne' }),
);

const sec = (n, t, c) => `<section class="sec"><h2><span>${n}</span>${t}</h2>${M(c)}</section>`;

const cuerpo = [
  `<header><div class="et">VARIABLE COMPLEJA · EJEMPLO DESARROLLADO</div><h1>Una integral real calculada con residuos</h1>
<p class="lema">Calcular $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{x^4+1}$. Con cálculo de una variable exige fracciones simples con factores cuadráticos y arcotangentes. Con residuos son unas pocas líneas.</p></header>`.replace(/\$[^$]+\$/g, (m) => M(m)),

  sec('★', 'La idea en una frase', r`
<p>La recta real se completa con un semicírculo grande para formar una <b>curva cerrada</b>. Sobre ella se aplica el teorema de los residuos. Después se demuestra que el semicírculo no aporta nada cuando su radio tiende a infinito, y lo que queda es justo la integral real.</p>`),

  sec(1, 'Comprobar que la integral existe', r`
<p>$\dfrac{1}{x^4+1}$ es continua en todo $\R$ (el denominador nunca se anula para $x$ real, porque $x^4+1\ge1$), y para $|x|$ grande se comporta como $\dfrac{1}{x^4}$, que es integrable en el infinito. La integral converge. Además el integrando es positivo, así que el resultado tiene que ser un <b>número real positivo</b>: es el primer control de calidad.</p>`),

  sec(2, 'Pasar al plano complejo y elegir el contorno', r`
<div class="fila"><div class="col">
<p>Se cambia $x$ por $z$:</p>
$$f(z)=\frac{1}{z^4+1}.$$
<p>Contorno cerrado $\Gamma_R$, recorrido en sentido antihorario:</p>
<ul class="l"><li>el segmento $[-R,R]$ del eje real, que es donde vive la integral que buscamos;</li>
<li>el semicírculo superior $C_R$: $\;z=R\,e^{it}$, $\;0\le t\le\pi$.</li></ul>
$$\oint_{\Gamma_R}f\,dz=\underbrace{\int_{-R}^{R}\frac{dx}{x^4+1}}_{\text{lo que buscamos}}+\underbrace{\int_{C_R}\frac{dz}{z^4+1}}_{\text{debe desaparecer}} .$$
</div><div class="fig">${fig}</div></div>`),

  sec(3, 'Encontrar los polos y ver cuáles quedan dentro', r`
<p>Los polos son las soluciones de $z^4=-1$. En forma polar, $-1=e^{i\pi}$, y las raíces cuartas tienen módulo $1$ y argumentos $\frac{\pi+2\pi k}{4}$:</p>
$$z_k=e^{i\pi/4},\quad e^{3i\pi/4},\quad e^{5i\pi/4}=e^{-3i\pi/4},\quad e^{7i\pi/4}=e^{-i\pi/4}.$$
<p>Para $R>1$, dentro del semidisco quedan solo los dos del <b>semiplano superior</b> (parte imaginaria positiva):</p>
$$z_1=e^{i\pi/4}=\frac{\sqrt2}{2}+\frac{\sqrt2}{2}\,i,\qquad z_2=e^{3i\pi/4}=-\frac{\sqrt2}{2}+\frac{\sqrt2}{2}\,i .$$
<p>Los dos son polos <b>simples</b>, porque las cuatro raíces de $z^4+1$ son distintas.</p>`),

  sec(4, 'Calcular los residuos', r`
<p>Como el denominador no está factorizado, se usa la <b>regla $p/q$</b> para polos simples: $\;\operatorname{Res}_{z=z_k}\dfrac{p}{q}=\dfrac{p(z_k)}{q'(z_k)}$, con $p=1$ y $q=z^4+1$, $\;q'=4z^3$:</p>
$$\operatorname*{Res}_{z=z_k}f=\frac{1}{4z_k^3}.$$
<p><b>Truco para simplificar:</b> multiplicar arriba y abajo por $z_k$ y usar que $z_k^4=-1$:</p>
$$\frac{1}{4z_k^3}=\frac{z_k}{4z_k^4}=\frac{z_k}{4\cdot(-1)}=-\frac{z_k}{4}.$$
<p>Por tanto:</p>
$$\operatorname*{Res}_{z=z_1}f=-\frac{e^{i\pi/4}}{4},\qquad \operatorname*{Res}_{z=z_2}f=-\frac{e^{3i\pi/4}}{4}.$$
<p><b>Suma de residuos.</b> Las partes reales de $z_1$ y $z_2$ son opuestas y se cancelan:</p>
$$z_1+z_2=\Big(\tfrac{\sqrt2}{2}+\tfrac{\sqrt2}{2}i\Big)+\Big(-\tfrac{\sqrt2}{2}+\tfrac{\sqrt2}{2}i\Big)=\sqrt2\,i,$$
$$\sum\operatorname{Res}=-\frac{z_1+z_2}{4}=-\frac{\sqrt2\,i}{4}.$$`),

  sec(5, 'Aplicar el teorema de los residuos', r`
$$\oint_{\Gamma_R}f\,dz=2\pi i\sum\operatorname{Res}=2\pi i\cdot\Big(-\frac{\sqrt2\,i}{4}\Big)=-\frac{2\sqrt2\,\pi\,i^2}{4}=\frac{\sqrt2\,\pi}{2}=\frac{\pi}{\sqrt2}.$$
<p>(Se usó $i^2=-1$.) Este valor es el mismo para todo $R>1$, porque siempre quedan dentro los mismos dos polos.</p>`),

  sec(6, 'Demostrar que el semicírculo no aporta nada', r`
<p>Se acota con la desigualdad $ML$: $\;\left|\int_{C_R}f\,dz\right|\le M\cdot L$.</p>
<ul class="l"><li><b>Longitud</b> del semicírculo: $\;L=\pi R$.</li>
<li><b>Cota de la función</b> sobre $C_R$, donde $|z|=R$. Por la desigualdad triangular inversa, $|z^4+1|\ge|z|^4-1=R^4-1$, así que
$$\Big|\frac{1}{z^4+1}\Big|\le\frac{1}{R^4-1}=M .$$</li></ul>
$$\Big|\int_{C_R}\frac{dz}{z^4+1}\Big|\le\frac{\pi R}{R^4-1}\xrightarrow[R\to\infty]{}0 .$$
<table class="t"><tr><th>$R$</th><td>$2$</td><td>$5$</td><td>$10$</td><td>$100$</td></tr>
<tr><th>Cota $\frac{\pi R}{R^4-1}$</th><td>$0{,}42$</td><td>$0{,}025$</td><td>$0{,}0031$</td><td>$0{,}0000031$</td></tr></table>
<p class="pie">Regla general: para $\frac{P}{Q}$ racional basta que el grado del denominador supere al del numerador en <b>al menos 2</b>; aquí $4-0=4$.</p>`),

  sec(7, 'Tomar el límite y concluir', r`
<p>De la sección 2, con el valor de la sección 5:</p>
$$\int_{-R}^{R}\frac{dx}{x^4+1}=\frac{\pi}{\sqrt2}-\int_{C_R}\frac{dz}{z^4+1}.$$
<p>Cuando $R\to\infty$, el último término tiende a $0$ (sección 6):</p>
<div class="res centro">$$\int_{-\infty}^{\infty}\frac{dx}{x^4+1}=\frac{\pi}{\sqrt2}\approx2{,}2214$$</div>
<p><b>Controles:</b> el resultado es real y positivo ✓, y coincide con la integración numérica directa ($2{,}221441469\ldots$) ✓.</p>
<p><b>Consecuencia gratis:</b> como el integrando es par, $\displaystyle\int_0^{\infty}\frac{dx}{x^4+1}=\frac{\pi}{2\sqrt2}$.</p>`),

  sec('∑', 'La receta, para cualquier integral de este tipo', r`
<p>Para $\displaystyle\int_{-\infty}^{\infty}\frac{P(x)}{Q(x)}\,dx$ con $Q$ sin raíces reales y $\operatorname{gr}Q\ge\operatorname{gr}P+2$:</p>
<ol class="l"><li>Hallar las raíces de $Q(z)$ y quedarse con las del <b>semiplano superior</b>.</li>
<li>Calcular sus residuos (regla $p/q$ si son simples).</li>
<li>Resultado: $\;\displaystyle\int_{-\infty}^{\infty}\frac{P(x)}{Q(x)}\,dx=2\pi i\sum_{\Im z_k>0}\operatorname{Res}_{z=z_k}\frac{P}{Q}$.</li></ol>
<p class="pie">Si aparece $\cos(ax)$ o $\sen(ax)$ con $a>0$, se integra $\frac{P(z)}{Q(z)}e^{iaz}$, se usa el lema de Jordan (basta $\operatorname{gr}Q\ge\operatorname{gr}P+1$) y al final se toma la parte real o imaginaria. Si hay polos en el eje real, cuentan con $\pi i$ (valor principal). Ambos casos están en el Nivel 6.</p>`),
].join('\n');

const CSS = String.raw`
@page{size:A4;margin:13mm 15mm 14mm 15mm}
*{box-sizing:border-box}
html{font-size:10.1pt}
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
.res.centro .katex{font-size:1.2em}
.fila{display:flex;gap:6mm;align-items:center}
.col{flex:1;min-width:0}
.fig{flex:none;width:60mm;font-size:30px}
.fig .plano{zoom:.42}
table.t{width:100%;font-size:9.6pt;margin:1mm 0 2mm;break-inside:avoid}
table.t td,table.t th{text-align:center}
ol.l li,ul.l li{margin:.8mm 0}
`;

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Integral real con residuos</title>
<style>${cssFuentes({ familias: ['IBM Plex Sans'] })}\n${cssKatex()}\n${TEMA_CLARO}\n${CSS_BLOQUES}\n${CSS}</style></head><body>${cuerpo}</body></html>`;

fs.mkdirSync(BUILD, { recursive: true });
const tmp = path.join(BUILD, 'integral_real.html');
fs.writeFileSync(tmp, html);
const nav = await chromium.launch();
const pag = await nav.newPage();
await pag.goto('file://' + tmp);
await pag.evaluate(() => document.fonts.ready);
await pag.pdf({ path: PDF, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-family:sans-serif;font-size:7.5px;color:#6b7686;width:100%;padding:0 15mm;display:flex;justify-content:space-between"><span>Variable compleja · integral real con residuos</span><span class="pageNumber"></span></div>' });
await nav.close();
console.log(PDF, (fs.statSync(PDF).size / 1e3).toFixed(0) + ' kB');
