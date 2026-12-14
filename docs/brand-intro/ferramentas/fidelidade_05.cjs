// Etapa 05: tira do laboratório o desenho da marca num estado (o grupo da câmera do palco, com
// pupila, brilho e frente do nome como o motor deixou) e o renderiza em escala 1:1, na posição em
// que o logo está no PNG original. Também renderiza o vetor provisório na mesma posição.
// Chamado por fidelidade_05.py; precisa do laboratório aberto ("npm run dev" no omega-site).
//
//   node fidelidade_05.cjs <url-base> <omega-tech.svg> <saida> <origem-x> <origem-y> <largura> <altura> <id:t>...
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [base, vetor, saida, ox, oy, W, H, ...estados] = process.argv.slice(2);
fs.mkdirSync(saida, { recursive: true });
const tela = (corpo) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">` +
  `<rect width="${W}" height="${H}" fill="#000"/><g transform="translate(${ox} ${oy})">${corpo}</g></svg>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const foto = async (svg, arq) => {
    const q = await b.newPage({ viewport: { width: +W, height: +H }, deviceScaleFactor: 1 });
    await q.setContent(`<html><body style="margin:0">${svg}</body></html>`);
    await q.screenshot({ path: arq, clip: { x: 0, y: 0, width: +W, height: +H } });
    await q.close();
  };
  for (const e of estados) {
    const [id, t] = e.split(':');
    await p.goto(`${base.replace(/\/$/, '')}/intro-lab?auto=0&painel=0&t=${t}`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => window.__introLab?.duracao > 0);
    // o grupo da câmera, sem a câmera: só as formas da marca, nas unidades do vetor
    const grupo = await p.evaluate(() => {
      const g = document.querySelector('[data-intro] svg > g > g').cloneNode(true);
      g.removeAttribute('transform');
      return g.outerHTML;
    });
    fs.writeFileSync(path.join(saida, `lab-${id}.svg`), grupo);
    await foto(tela(grupo), path.join(saida, `lab-${id}.png`));
  }
  const corpo = fs.readFileSync(vetor, 'utf8').replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '');
  await foto(tela(`<g fill="#fff">${corpo}</g>`), path.join(saida, 'vetor.png'));
  await b.close();
})();
