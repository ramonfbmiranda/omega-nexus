// Etapa 05: fotografa a formação do olho e do nome no laboratório (omega-site, rota /intro-lab),
// versão compacta. O motor é determinístico (o quadro só depende de t), então cada foto é tirada
// parando o palco no tempo pedido. Gera:
//   05-formacao-{desktop,celular}.webp   tela inteira, de C1 (corte) até o clímax
//   05-foco-pupila.webp                   recorte da pupila: o foco e o brilho mordendo (C3)
//   05-frente-nome-{desktop,celular}.webp frente reta × barra de 31,4° no começo do nome (C4)
//   05-formacao-lenta-{desktop,celular}.mp4  de t = 0 até o fim do clímax, a 1/4 da velocidade
//
// Uso: com o laboratório aberto ("npm run dev" em omega-site/frontend),
//   node formacao_05.cjs <saída> [url-base, padrão http://127.0.0.1:5173]
// Requer Playwright (Chromium) e ffmpeg com libwebp e libx264.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const SAIDA = path.resolve(process.argv[2] || 'saida-05');
const BASE = (process.argv[3] || 'http://127.0.0.1:5173').replace(/\/$/, '');
const FOTOS = path.join(SAIDA, 'fotos');
fs.mkdirSync(FOTOS, { recursive: true });
const ffmpeg = (args) => execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...args]);
const fmt = (s, casas = 2) => s.toFixed(casas).replace('.', ',');
const TELAS = {
  desktop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  celular: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
};
// tempos da compacta: corte, recuo, foco, nome e clímax
const FORMACAO = [0.2, 0.3, 0.4, 0.5, 0.7, 0.95, 1.05, 1.15, 1.25, 1.4, 1.55, 1.65, 1.75, 1.85, 1.95, 2.175];
const FOCO = [0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4];
const NOME = Array.from({ length: 13 }, (_, i) => 1.5 + i / 40);
const LENTA = { fim: 2.3, fps: 60, fator: 4 };

(async () => {
  const b = await chromium.launch();
  async function abrir(tela, busca) {
    const pagina = await (await b.newContext(TELAS[tela])).newPage();
    await pagina.goto(`${BASE}/intro-lab?auto=0&painel=0${busca}`, { waitUntil: 'networkidle' });
    await pagina.waitForFunction(() => window.__introLab?.duracao > 0);
    await pagina.evaluate(() => document.fonts.ready);
    await pagina.addStyleTag({ content: '[data-lab-pilula]{display:none!important}' });
    return pagina;
  }
  // a home fica parada por baixo (os anéis e a bolinha do hero giram sozinhos)
  async function ir(pagina, t) {
    await pagina.evaluate((t) => window.__introLab.ir(t), t);
    await pagina.evaluate(() => {
      document.getAnimations().forEach((a) => a.pause());
      document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
    });
  }
  // câmera do palco: tela = k · marca + (tx, ty)
  const camera = (pagina) =>
    pagina.evaluate(() => {
      const m = document.querySelector('[data-intro] svg > g > g').getAttribute('transform').match(/[-\d.e]+/g).map(Number);
      return { k: m[0], tx: m[4], ty: m[5] };
    });
  // recorte de uma caixa da marca (unidades do vetor), limitado à tela
  function recorte({ k, tx, ty }, [x0, y0, x1, y1], vp) {
    const a = { x: Math.max(0, tx + k * x0), y: Math.max(0, ty + k * y0) };
    const z = { x: Math.min(vp.width, tx + k * x1), y: Math.min(vp.height, ty + k * y1) };
    return { x: a.x, y: a.y, width: z.x - a.x, height: z.y - a.y };
  }
  const cenaEm = (cenas, t) => cenas.reduce((c, x) => (t >= x.t ? x : c), cenas[0]);

  const dados = {};
  for (const tela of Object.keys(TELAS)) {
    const vp = TELAS[tela].viewport;
    const p = await abrir(tela, '');
    const cenas = await p.evaluate(() => window.__introLab.cenas());
    dados[tela] = { cenas, formacao: [], foco: [], nome: {} };
    // formação: tela inteira
    for (const t of FORMACAO) {
      await ir(p, t);
      const arq = `formacao-${tela}-${fmt(t, 3)}.png`;
      await p.screenshot({ path: path.join(FOTOS, arq) });
      dados[tela].formacao.push({ t, arq, cena: cenaEm(cenas, t) });
    }
    // foco: recorte fixo na pupila e no brilho (o olho está parado em E2 nesse trecho)
    await p.addStyleTag({ content: '.intro-pular{display:none!important}' });
    await ir(p, FOCO[0]);
    const cam = await camera(p);
    for (const t of FOCO) {
      await ir(p, t);
      const arq = `foco-${tela}-${fmt(t, 3)}.png`;
      await p.screenshot({ path: path.join(FOTOS, arq), clip: recorte(cam, [78, 34, 196, 138], vp) });
      dados[tela].foco.push({ t, arq });
    }
    await p.context().close();
    // frente do nome: a mesma janela da marca (do olho ao fim do G) para as duas frentes
    for (const frente of ['reta', 'barra']) {
      const q = await abrir(tela, `&frente=${frente}`);
      await q.addStyleTag({ content: '.intro-pular{display:none!important}' });
      dados[tela].nome[frente] = [];
      for (const t of NOME) {
        await ir(q, t);
        const arq = `nome-${tela}-${frente}-${fmt(t, 3)}.png`;
        await q.screenshot({ path: path.join(FOTOS, arq), clip: recorte(await camera(q), [-10, -15, 840, 235], vp) });
        dados[tela].nome[frente].push({ t, arq });
      }
      await q.context().close();
    }
    // vídeo lento: 60 quadros por segundo de vídeo, a 1/4 da velocidade
    const pasta = path.join(SAIDA, `lenta-${tela}`);
    fs.mkdirSync(pasta, { recursive: true });
    const v = await abrir(tela, '');
    const n = Math.round(LENTA.fim * LENTA.fps * LENTA.fator);
    for (let i = 0; i <= n; i++) {
      await ir(v, i / (LENTA.fps * LENTA.fator));
      await v.screenshot({ path: path.join(pasta, `${String(i).padStart(4, '0')}.png`) });
    }
    await v.context().close();
    const escala = tela === 'celular' ? ['-vf', 'scale=780:-2'] : [];
    ffmpeg(['-framerate', String(LENTA.fps), '-i', path.join(pasta, '%04d.png'), ...escala, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', path.join(SAIDA, `05-formacao-lenta-${tela}.mp4`)]);
  }

  // pranchas (mesmo desenho das etapas 03 e 04)
  const css = `body{margin:0;background:#0a1a3f;color:#e8efff;font:13px/1.4 "DejaVu Sans Mono",ui-monospace,monospace}
  .pr{padding:28px 32px} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
  h2{font:600 13px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.08em;text-transform:uppercase;margin:6px 0 10px;color:#9fc2ff}
  .sub{color:#9fb0d0;margin:0 0 18px;max-width:1100px} .g{display:grid;gap:18px 16px;align-items:start} figure{margin:0}
  img{display:block;border-radius:6px;outline:1px solid rgba(255,255,255,.12)}
  figcaption{margin-top:6px;color:#cfe0ff} figcaption b{color:#fff} figcaption span{color:#9fb0d0}`;
  async function prancha(nome, largura, corpo) {
    const html = `<!doctype html><meta charset="utf-8"><style>${css}</style><div class="pr" id="pr" style="width:${largura}px">${corpo}</div>`;
    fs.writeFileSync(path.join(SAIDA, `${nome}.html`), html);
    const pp = await b.newPage({ viewport: { width: largura + 64, height: 900 }, deviceScaleFactor: 2 });
    await pp.goto('file://' + path.join(SAIDA, `${nome}.html`));
    await (await pp.$('#pr')).screenshot({ path: path.join(SAIDA, `${nome}.png`) });
    await pp.close();
    ffmpeg(['-i', path.join(SAIDA, `${nome}.png`), '-c:v', 'libwebp', '-quality', '88', path.join(SAIDA, `${nome}.webp`)]);
  }
  const img = (arq, larg) => `<img src="fotos/${arq}" width="${larg}">`;

  for (const [tela, col, larg] of [['desktop', 4, 360], ['celular', 8, 150]]) {
    const itens = dados[tela].formacao
      .map((f) => `<figure>${img(f.arq, larg)}<figcaption><b>${f.cena.id}</b> ${f.cena.nome}<br><span>${fmt(f.t, 3)} s</span></figcaption></figure>`)
      .join('');
    await prancha(
      `05-formacao-${tela}`,
      col * larg + (col - 1) * 16,
      `<h1>05 · Formação do olho e do nome · ${tela === 'desktop' ? 'desktop 1440×900' : 'celular 390×844'} · compacta</h1>
      <p class="sub">Do corte (C1) ao clímax (Q7), fotografados no laboratório. Formas preenchidas do vetor, reveladas por recorte (clip-path) e enquadradas por zoom uniforme: nenhuma forma da marca muda de desenho.</p>
      <div class="g" style="grid-template-columns:repeat(${col},${larg}px)">${itens}</div>`,
    );
  }

  {
    const n = FOCO.length;
    const larg = 150;
    const linha = (tela) =>
      dados[tela].foco
        .map((f) => `<figure>${img(f.arq, larg)}<figcaption><span>${fmt(f.t, 3)} s</span></figcaption></figure>`)
        .join('');
    await prancha(
      '05-foco-pupila',
      n * larg + (n - 1) * 16,
      `<h1>05 · Foco (C3) · pupila e brilho</h1>
      <p class="sub">Recorte fixo na pupila, com o olho parado em E2. A pupila vai de 1,1× a 1× (power3.out, 0,95–1,35 s). O brilho cresce do próprio centro (power2.out, 1,05–1,40 s). Agora ele surge 1 unidade antes de encostar na pupila, e a mordida aparece em 1,09 s (antes, 1,14 s).</p>
      <h2>Desktop</h2><div class="g" style="grid-template-columns:repeat(${n},${larg}px)">${linha('desktop')}</div>
      <h2 style="margin-top:18px">Celular</h2><div class="g" style="grid-template-columns:repeat(${n},${larg}px)">${linha('celular')}</div>`,
    );
  }

  for (const [tela, larg] of [['desktop', 520], ['celular', 300]]) {
    const linhas = NOME.map(
      (t, i) =>
        `<figure>${img(dados[tela].nome.reta[i].arq, larg)}</figure><figure>${img(dados[tela].nome.barra[i].arq, larg)}</figure>` +
        `<div style="align-self:center;color:#9fb0d0">${fmt(t, 3)} s</div>`,
    ).join('');
    await prancha(
      `05-frente-nome-${tela}`,
      2 * larg + 90 + 32,
      `<h1>05 · Frente do nome · ${tela === 'desktop' ? 'desktop' : 'celular'}</h1>
      <p class="sub">Começo de C4, a cada 1/40 s, mesma janela da marca. À esquerda, a frente reta (padrão nesta etapa): o M entra pela haste. À direita, a de 31,4° do storyboard: a quina de cima do M aparece solta ao lado do olho, como uma cunha.</p>
      <div class="g" style="grid-template-columns:${larg}px ${larg}px 90px;gap:10px 16px">
      <h2>Reta</h2><h2>Barra 31,4°</h2><div></div>${linhas}</div>`,
    );
  }

  await b.close();
  console.log('ok:', SAIDA);
})();
