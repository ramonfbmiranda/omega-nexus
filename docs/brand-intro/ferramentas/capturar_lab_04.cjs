// Etapa 04: fotografa o laboratório da intro rodando no site (omega-site, rota /intro-lab).
// Gera as pranchas dos quadros-chave (desktop e celular, versão compacta), uma foto do painel e
// vídeos de 60 quadros/s montados quadro a quadro (o motor é determinístico: o quadro só depende de t).
//
// Uso: com o laboratório aberto ("npm run dev" em omega-site/frontend),
//   node capturar_lab_04.cjs <saída> [url-base, padrão http://127.0.0.1:5173]
// Requer Playwright (Chromium) e ffmpeg com libwebp e libx264.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const SAIDA = path.resolve(process.argv[2] || 'saida-04');
const BASE = (process.argv[3] || 'http://127.0.0.1:5173').replace(/\/$/, '');
fs.mkdirSync(path.join(SAIDA, 'quadros'), { recursive: true });
const ffmpeg = (args) => execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...args]);
const fmt = (s) => s.toFixed(2).replace('.', ',');
const TELAS = {
  desktop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  celular: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
};

(async () => {
  const b = await chromium.launch();
  async function abrir(tela, busca) {
    const pagina = await (await b.newContext(TELAS[tela])).newPage();
    await pagina.goto(`${BASE}/intro-lab${busca}`, { waitUntil: 'networkidle' });
    await pagina.waitForFunction(() => window.__introLab?.duracao > 0);
    await pagina.evaluate(() => document.fonts.ready);
    // a home fica parada por baixo (os anéis e a bolinha do hero giram sozinhos e mudariam entre os quadros)
    await pagina.addStyleTag({ content: '[data-lab-pilula]{display:none!important}' });
    return pagina;
  }
  const congelar = (pagina) =>
    pagina.evaluate(() => {
      document.getAnimations().forEach((a) => a.pause());
      document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
    });

  // quadros-chave
  const tabela = {};
  for (const tela of Object.keys(TELAS)) {
    const p = await abrir(tela, '?auto=0&painel=0');
    tabela[tela] = await p.evaluate(() => window.__introLab.quadros());
    for (const q of tabela[tela]) {
      await p.evaluate((t) => window.__introLab.ir(t), q.t);
      await congelar(p);
      await p.screenshot({ path: path.join(SAIDA, 'quadros', `${tela}-${q.id}.png`) });
    }
    // vídeo: 60 quadros por segundo de intro, do t = 0 ao fim, mais meio segundo da home
    const pasta = path.join(SAIDA, `video-${tela}`);
    fs.mkdirSync(pasta, { recursive: true });
    const total = await p.evaluate(() => window.__introLab.duracao);
    const n = Math.round(total * 60);
    for (let i = 0; i <= n + 30; i++) {
      await p.evaluate((t) => window.__introLab.ir(t), Math.min(total, i / 60));
      await congelar(p);
      await p.screenshot({ path: path.join(pasta, `${String(i).padStart(4, '0')}.png`) });
    }
    const escala = tela === 'celular' ? ['-vf', 'scale=780:-2'] : [];
    ffmpeg(['-framerate', '60', '-i', path.join(pasta, '%04d.png'), ...escala, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', path.join(SAIDA, `04-lab-compacta-${tela}.mp4`)]);
    await p.context().close();
  }

  // painel do laboratório
  {
    const p = await abrir('desktop', '?t=2.2');
    await congelar(p);
    await p.screenshot({ path: path.join(SAIDA, 'painel.png') });
    ffmpeg(['-i', path.join(SAIDA, 'painel.png'), '-c:v', 'libwebp', '-quality', '88', path.join(SAIDA, '04-lab-painel.webp')]);
    await p.context().close();
  }

  // pranchas (mesmo desenho das da etapa 03)
  const css = `body{margin:0;background:#0a1a3f;color:#e8efff;font:13px/1.4 "DejaVu Sans Mono",ui-monospace,monospace}
  .pr{padding:28px 32px} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
  .sub{color:#9fb0d0;margin:0 0 18px} .g{display:grid;gap:18px 16px} figure{margin:0} img{display:block;border-radius:6px;outline:1px solid rgba(255,255,255,.12)}
  figcaption{margin-top:6px;color:#cfe0ff} figcaption b{color:#fff} figcaption span{color:#9fb0d0}`;
  for (const [tela, col, larg] of [['desktop', 4, 360], ['celular', 6, 196]]) {
    const itens = tabela[tela]
      .map((q) => `<figure><img src="quadros/${tela}-${q.id}.png" width="${larg}"><figcaption><b>${q.id}</b> ${q.nome}<br><span>${fmt(q.t)} s</span></figcaption></figure>`)
      .join('');
    const html = `<!doctype html><meta charset="utf-8"><style>${css}</style><div class="pr" id="pr" style="width:${col * larg + (col - 1) * 16}px">
      <h1>04 · Laboratório · ${tela === 'desktop' ? 'desktop 1440×900' : 'celular 390×844'} · compacta</h1>
      <p class="sub">Fotografados no navegador, na rota /intro-lab do site: o palco da intro por cima da home real, com o motor do laboratório e o vetor provisório.</p>
      <div class="g" style="grid-template-columns:repeat(${col},${larg}px)">${itens}</div></div>`;
    fs.writeFileSync(path.join(SAIDA, `prancha-${tela}.html`), html);
    const pp = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
    await pp.goto('file://' + path.join(SAIDA, `prancha-${tela}.html`));
    await (await pp.$('#pr')).screenshot({ path: path.join(SAIDA, `prancha-${tela}.png`) });
    await pp.close();
    ffmpeg(['-i', path.join(SAIDA, `prancha-${tela}.png`), '-c:v', 'libwebp', '-quality', '88', path.join(SAIDA, `04-lab-quadros-${tela}.webp`)]);
  }
  await b.close();
  console.log('ok:', SAIDA);
})();
