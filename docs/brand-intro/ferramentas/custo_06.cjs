// Etapa 06: quanto os recortes (clipPath) custam por quadro, e onde aparecem os quadros longos.
//
// Uso (a partir do omega-site/frontend, com o laboratório aberto: "npm run dev"):
//   node <omega-nexus>/docs/brand-intro/ferramentas/custo_06.cjs <url-base> <saída.json> [repetições, padrão 3]
//
// Para o desktop (1440×900) e o celular (390×844, 3×), toca a compacta inteira com a CPU 4× mais
// lenta, em cinco variantes: tudo, sem o recorte do corte, sem o do nome, sem o do brilho e sem os
// três. Lê o rastreamento do Chromium (JS do quadro, pintura, rasterização…) e o intervalo entre
// quadros, e anota os quadros acima de 20 ms com o t da intro em que aconteceram. A home fica
// parada por baixo, para medir só a intro. Mostra a mediana das repetições.
const fs = require('fs');
const { chromium } = require('playwright');

const [base, saida, repArg] = process.argv.slice(2);
if (!base || !saida) {
  console.error('uso: node custo_06.cjs <url-base> <saída.json> [repetições]');
  process.exit(1);
}
const REPETICOES = Number(repArg) || 3;
const TELAS = {
  desktop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  celular: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true },
};
const VARIANTES = {
  tudo: [],
  'sem corte': ['corte'],
  'sem nome': ['nome'],
  'sem brilho': ['brilho'],
  'sem recortes': ['corte', 'nome', 'brilho'],
};
const EVENTOS = ['FireAnimationFrame', 'Paint', 'RasterTask', 'PrePaint', 'Layerize', 'Commit', 'Layout'];

(async () => {
  const navegador = await chromium.launch();
  const resultado = {};
  for (const [tela, opcoes] of Object.entries(TELAS)) {
    for (const [variante, tirar] of Object.entries(VARIANTES)) {
      const amostras = [];
      for (let rep = 0; rep < REPETICOES; rep++) {
        const contexto = await navegador.newContext(opcoes);
        const p = await contexto.newPage();
        await p.goto(`${base}/intro-lab?auto=0&painel=0`, { waitUntil: 'networkidle' });
        await p.waitForFunction(() => window.__introLab?.duracao > 0);
        await p.addStyleTag({ content: '[data-lab-pilula]{display:none!important}' });
        await p.evaluate(() => {
          document.getAnimations().forEach((a) => a.pause());
          document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
        });
        await p.evaluate((tirar) => {
          for (const r of tirar) {
            if (r === 'corte') document.querySelector('[data-intro] svg > g').removeAttribute('clip-path');
            else document.querySelector(`[data-intro] g[clip-path$="-${r})"]`).removeAttribute('clip-path');
          }
        }, tirar);
        const cdp = await contexto.newCDPSession(p);
        await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
        await navegador.startTracing(p, { categories: ['devtools.timeline', 'disabled-by-default-devtools.timeline', 'disabled-by-default-devtools.timeline.frame'] });
        await p.evaluate(() => {
          window.__iv = [];
          let antes = performance.now();
          const quadro = (agora) => {
            window.__iv.push([window.__introLab.t, agora - antes]);
            antes = agora;
            if (window.__introLab.estado !== 'concluido') requestAnimationFrame(quadro);
          };
          requestAnimationFrame(quadro);
          window.__introLab.ir(0);
          window.__introLab.tocar();
        });
        await p.waitForFunction(() => window.__introLab.estado === 'concluido', null, { timeout: 30000 });
        const rastro = JSON.parse((await navegador.stopTracing()).toString()).traceEvents;
        const iv = (await p.evaluate(() => window.__iv)).slice(2);
        const soma = {};
        for (const e of rastro) if (e.ph === 'X' && EVENTOS.includes(e.name)) soma[e.name] = (soma[e.name] || 0) + e.dur / 1000;
        const ms = iv.map(([, d]) => d).sort((a, b) => a - b);
        const n = ms.length;
        amostras.push({
          quadros: n,
          p50: ms[Math.floor(n * 0.5)],
          p95: ms[Math.floor(n * 0.95)],
          max: ms[n - 1],
          porQuadro: Object.fromEntries(EVENTOS.map((k) => [k, (soma[k] || 0) / n])),
          longos: iv.filter(([, d]) => d > 20).map(([t, d]) => ({ t: Number(t.toFixed(3)), ms: Number(d.toFixed(1)) })),
        });
        await contexto.close();
      }
      resultado[`${tela} · ${variante}`] = amostras;
      const mediana = (f) => amostras.map(f).sort((a, b) => a - b)[Math.floor(amostras.length / 2)];
      const pq = (k) => mediana((a) => a.porQuadro[k]).toFixed(2);
      const longos = amostras.flatMap((a) => a.longos).map((l) => `${l.t}s:${Math.round(l.ms)}ms`);
      console.log(
        `${tela.padEnd(8)} ${variante.padEnd(13)} | intervalo p50 ${mediana((a) => a.p50).toFixed(1)} p95 ${mediana((a) => a.p95).toFixed(1)} ms` +
          ` | por quadro: JS ${pq('FireAnimationFrame')} pintura ${pq('Paint')} rasterização ${pq('RasterTask')} ms` +
          ` | acima de 20 ms: ${longos.join(' ') || '—'}`,
      );
    }
  }
  fs.writeFileSync(saida, JSON.stringify(resultado, null, 1));
  await navegador.close();
})();
