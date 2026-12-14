// Gera os quadros-chave, as pranchas, a linha do tempo e (opcional) o animático do storyboard (etapa 03).
// Uso: node storyboard_03.cjs <pasta-de-saida> [--animatico]
// Lê ../vetor-provisorio e ../capturas/home-*.webp; o motor (tempos e câmera) está em storyboard_03_motor.js.
// Requer Playwright (Chromium) e ffmpeg com libwebp e libx264.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const RAIZ = path.resolve(__dirname, '..');
const SAIDA = path.resolve(process.argv[2] || 'storyboard_03');
const ANIMATICO = process.argv.includes('--animatico');
fs.mkdirSync(path.join(SAIDA, 'quadros'), { recursive: true });

// ---------- marca (vetor provisório) ----------
const logo = fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/omega-tech.svg'), 'utf8');
const cons = fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/construcao-olho-logo.svg'), 'utf8');
const med = JSON.parse(fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/medidas.json'), 'utf8'));
const d = (id) => logo.match(new RegExp(`id="${id}" d="([^"]+)"`))[1];
const foco = (id) => {
  const m = cons.match(new RegExp(`id="f-${id}" cx="([^"]+)" cy="([^"]+)"`));
  return { x: +m[1], y: +m[2] };
};
const vb = logo.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
const lg = med.logo, [ox, oy] = lg.caixa_px;
const [ecx, ecy, erx, ery, erot] = lg.pupila.elipse, [bcx, bcy, br] = lg.pupila.brilho;
const angulos = {
  fenda: lg.retas_olho.find(([a]) => a > 40 && a < 90)[0], // 46,6°
  entalheSup: lg.retas_olho.find(([a]) => a < 40)[0], // 31,4° (corte da pálpebra superior)
  entalheInf: 180 - lg.retas_olho.find(([a]) => a > 90)[0], // 37,9° (corte da pálpebra inferior)
};
const MARCA = {
  lockup: { w: +vb[1], h: +vb[2] },
  olho: { w: +cons.match(/viewBox="0 0 ([\d.]+)/)[1] },
  focos: { fenda: foco('fenda'), entalhe: foco('entalhe'), pupila: foco('pupila'), brilho: foco('brilho') },
  pupila: { cx: ecx - ox, cy: ecy - oy, rx: erx, ry: ery, rot: erot },
  brilho: { cx: bcx - ox, cy: bcy - oy, r: br },
  angulos,
  // caixas das letras de MEGA e TECH, nas unidades do lockup
  caixas: [...lg.mega_caixas, ...lg.tech_caixas].map((b) => [b[0] - ox, b[1] - oy, b[2] - ox, b[3] - oy]),
};
const letras = ['mega-m', 'mega-e', 'mega-g', 'mega-a', 'tech-t', 'tech-e', 'tech-c', 'tech-h'];

const pagina = `<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:#000}svg{display:block}</style>
<svg id="tela" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs><mask id="corte-m" maskUnits="userSpaceOnUse" x="0" y="0"><polygon id="corte-poli" fill="#fff"/></mask></defs>
  <image id="home" x="0" y="0" preserveAspectRatio="none"/>
  <g id="intro">
    <path id="palco" fill="#0066FF" fill-rule="evenodd"/>
    <g mask="url(#corte-m)">
      <g id="camera" fill="#fff">
        <defs>
          <mask id="brilho-m" maskUnits="userSpaceOnUse" x="-3000" y="-3000" width="8000" height="8000">
            <rect x="-3000" y="-3000" width="8000" height="8000" fill="#fff"/>
            <circle id="brilho" cx="${MARCA.brilho.cx}" cy="${MARCA.brilho.cy}" r="0" fill="#000"/>
          </mask>
          <mask id="nome-m" maskUnits="userSpaceOnUse" x="-6000" y="-3000" width="12000" height="8000">
            <polygon id="nome-poli" fill="#fff"/>
          </mask>
        </defs>
        <path id="palpebra-superior" d="${d('palpebra-superior')}"/>
        <path id="palpebra-inferior" d="${d('palpebra-inferior')}"/>
        <g mask="url(#brilho-m)"><ellipse id="pupila" cx="${MARCA.pupila.cx}" cy="${MARCA.pupila.cy}" rx="${MARCA.pupila.rx}" ry="${MARCA.pupila.ry}"/></g>
        <g mask="url(#nome-m)">${letras.map((l) => `<path d="${d(l)}"/>`).join('')}</g>
      </g>
    </g>
  </g>
</svg>
<script>window.MARCA = ${JSON.stringify(MARCA)};</script>
<script>${fs.readFileSync(path.join(__dirname, 'storyboard_03_motor.js'), 'utf8')}</script>`;
fs.writeFileSync(path.join(SAIDA, 'index.html'), pagina);
for (const f of ['home-desktop.webp', 'home-celular.webp']) fs.copyFileSync(path.join(RAIZ, 'capturas', f), path.join(SAIDA, f));

// ---------- quadros-chave: definidos pelo estado, não pelo tempo (valem para as duas versões) ----------
const em = (i, u) => i[0] + (i[1] - i[0]) * u;
const QUADROS = [
  ['Q0', 'C0 · palco azul', (T) => em(T.palco, 0.5)],
  ['Q1', 'C1 · corte a 46,6° (meio)', (T) => em(T.corte, 0.5)],
  ['Q2', 'C1 · dentro do olho (E3)', (T) => T.corte[1]],
  ['Q3', 'C2 · recuo (meio)', (T) => em(T.recuo, 0.5)],
  ['Q4', 'C2 → C3 · o olho chega (E2)', (T) => T.pupila[0]],
  ['Q5', 'C3 · foco e brilho', (T) => T.brilho[1]],
  ['Q6', 'C4 · o nome sai do entalhe', (T) => em(T.nome, 0.45)],
  ['Q7', 'C4 · clímax: [olho]MEGA TECH', (T) => em(T.pausa, 0.5)],
  ['Q8', 'C5 · pouso no cabeçalho', (T) => em(T.pouso, 0.5)],
  ['Q9', 'C6 · abertura na linha do hero', (T) => T.abre[1]],
  ['Q10', 'C6 · a abertura cobre a tela', (T) => em(T.expande, 0.6)],
  ['Q11', 'home', (T) => T.expande[1]],
];
const fmt = (s) => s.toFixed(2).replace('.', ',');

function ffmpeg(args) {
  execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...args]);
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(SAIDA, 'index.html'));
  const VERSOES = await p.evaluate(() => window.SB.VERSOES);
  const DISP = await p.evaluate(() => Object.fromEntries(Object.entries(window.SB.DISPOSITIVOS).map(([k, v]) => [k, { W: v.W, H: v.H }])));
  const fim = (v) => VERSOES[v].expande[1];

  async function foto(v, dev, t, arq) {
    await p.setViewportSize({ width: DISP[dev].W, height: DISP[dev].H });
    await p.evaluate(([v, dev, t]) => window.SB.quadro(v, dev, t), [v, dev, t]);
    await p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    await p.screenshot({ path: arq });
  }

  // quadros de cada dispositivo na versão expressiva (mesmos estados da compacta)
  const tabela = [];
  for (const dev of ['desktop', 'celular']) {
    for (const [id, nome, f] of QUADROS) {
      await foto('expressiva', dev, f(VERSOES.expressiva), path.join(SAIDA, 'quadros', `${dev}-${id}.png`));
      if (dev === 'desktop') tabela.push({ id, nome, e: f(VERSOES.expressiva), c: f(VERSOES.compacta) });
    }
  }
  fs.writeFileSync(path.join(SAIDA, 'quadros.json'), JSON.stringify(tabela, null, 1));

  // pranchas
  const css = `body{margin:0;background:#0a1a3f;color:#e8efff;font:13px/1.4 "DejaVu Sans Mono",ui-monospace,monospace}
  .pr{padding:28px 32px} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
  .sub{color:#9fb0d0;margin:0 0 18px} .g{display:grid;gap:18px 16px} figure{margin:0} img{display:block;border-radius:6px;outline:1px solid rgba(255,255,255,.12)}
  figcaption{margin-top:6px;color:#cfe0ff} figcaption b{color:#fff} figcaption span{color:#9fb0d0}`;
  for (const [dev, col, larg] of [['desktop', 4, 360], ['celular', 6, 196]]) {
    const itens = tabela.map((q) => `<figure><img src="quadros/${dev}-${q.id}.png" width="${larg}"><figcaption><b>${q.id}</b> ${q.nome}<br><span>E ${fmt(q.e)} s · C ${fmt(q.c)} s</span></figcaption></figure>`).join('');
    const html = `<!doctype html><meta charset="utf-8"><style>${css}</style><div class="pr" id="pr" style="width:${col * larg + (col - 1) * 16}px">
      <h1>03 · Quadros-chave · ${dev === 'desktop' ? 'desktop 1440×900' : 'celular 390×844'}</h1>
      <p class="sub">Gerados do vetor provisório pelo motor do storyboard (esboço de tempos, não a animação final). E = versão expressiva, C = compacta: os estados são os mesmos, muda só o tempo. Q9–Q11 sobre a captura real da home.</p>
      <div class="g" style="grid-template-columns:repeat(${col},${larg}px)">${itens}</div></div>`;
    fs.writeFileSync(path.join(SAIDA, `prancha-${dev}.html`), html);
    const pp = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
    await pp.goto('file://' + path.join(SAIDA, `prancha-${dev}.html`));
    await (await pp.$('#pr')).screenshot({ path: path.join(SAIDA, `prancha-${dev}.png`) });
    await pp.close();
    ffmpeg(['-i', path.join(SAIDA, `prancha-${dev}.png`), '-c:v', 'libwebp', '-quality', '88', path.join(SAIDA, `03-quadros-${dev}.webp`)]);
  }

  // linha do tempo: uma faixa por cena, nas duas versões, no mesmo eixo de tempo
  const linhas = [
    ['C0', 'palco', 'palco', 'espera'],
    ['C1', 'corte', 'corte', 'mov'],
    ['C2', 'recuo E3 → E2', 'recuo', 'mov'],
    ['C3', 'pupila em foco', 'pupila', 'mov'],
    ['C3', 'brilho', 'brilho', 'mov'],
    ['C4', 'recuo E2 → E1', 'recuo2', 'mov'],
    ['C4', 'nome', 'nome', 'mov'],
    ['—', 'clímax parado', 'pausa', 'espera'],
    ['C5', 'pouso E1 → E0', 'pouso', 'mov'],
    ['C6', 'abre até o hero', 'abre', 'mov'],
    ['C6', 'cobre a tela', 'expande', 'mov'],
  ];
  const X0 = 210, PX = 190, ALT = 22, TOT = 5;
  const painel = (v) => {
    const T = VERSOES[v];
    let s = `<div class="pn"><h2>${v === 'compacta' ? 'Compacta' : 'Expressiva'} · ${fmt(fim(v))} s</h2><svg width="${X0 + TOT * PX + 20}" height="${linhas.length * (ALT + 8) + 34}">`;
    for (let i = 0; i <= TOT * 2; i++) {
      const x = X0 + (i * PX) / 2;
      s += `<line x1="${x}" x2="${x}" y1="0" y2="${linhas.length * (ALT + 8)}" stroke="${i % 2 ? '#e7edf7' : '#d3ddec'}"/>`;
      if (i % 2 === 0) s += `<text x="${x}" y="${linhas.length * (ALT + 8) + 18}" text-anchor="middle" class="ax">${i / 2} s</text>`;
    }
    linhas.forEach(([id, nome, c, tipo], i) => {
      const y = i * (ALT + 8) + 4;
      s += `<text x="0" y="${y + 15}" class="lb"><tspan class="id">${id}</tspan> ${nome}</text>`;
      const [a, z] = T[c], x = X0 + a * PX, w = Math.max(2, (z - a) * PX);
      s += tipo === 'mov'
        ? `<rect x="${x}" y="${y}" width="${w}" height="${ALT}" rx="4" fill="#0066FF"/>`
        : `<rect x="${x + 0.75}" y="${y + 0.75}" width="${w - 1.5}" height="${ALT - 1.5}" rx="4" fill="url(#hach)" stroke="#0066FF" stroke-width="1.5"/>`;
    });
    return s + '</svg></div>';
  };
  const htmlT = `<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#fff;color:#0f1b33;font:13px/1.4 "DejaVu Sans Mono",monospace}
    .pr{padding:24px 28px;display:inline-block} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 4px}
    .sub{color:#4a5873;margin:0 0 16px} h2{font:600 13px/1 "DejaVu Sans Mono",monospace;margin:14px 0 8px} .lb{font-size:12px;fill:#0f1b33} .id{font-weight:700}
    .ax{font-size:11px;fill:#4a5873} .leg{display:flex;gap:18px;margin-top:10px;color:#4a5873} .sw{display:inline-block;width:22px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:6px}</style>
    <div class="pr" id="pr"><h1>03 · Linha do tempo</h1><p class="sub">Mesmas cenas e estados; a compacta encurta e sobrepõe mais. Tempos iniciais, a validar no laboratório (etapa 04).</p>
    <svg width="0" height="0" style="position:absolute"><defs><pattern id="hach" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#eef4ff"/><line x1="0" y1="0" x2="0" y2="6" stroke="#9cbcff" stroke-width="2"/></pattern></defs></svg>
    ${painel('compacta')}${painel('expressiva')}
    <div class="leg"><span><i class="sw" style="background:#0066FF"></i>movimento</span><span><i class="sw" style="background:#eef4ff;outline:1.5px solid #0066FF"></i>imagem parada</span><span>E3: olho ≈ 3× (desktop) a 6× (celular) a largura da tela · E2: olho sozinho, grande · E1: logo no centro · E0: logo no cabeçalho</span></div></div>`;
  fs.writeFileSync(path.join(SAIDA, 'timeline.html'), htmlT);
  const pt = await b.newPage({ viewport: { width: 1400, height: 800 }, deviceScaleFactor: 2 });
  await pt.goto('file://' + path.join(SAIDA, 'timeline.html'));
  await (await pt.$('#pr')).screenshot({ path: path.join(SAIDA, 'timeline.png') });
  await pt.close();
  ffmpeg(['-i', path.join(SAIDA, 'timeline.png'), '-c:v', 'libwebp', '-quality', '90', path.join(SAIDA, '03-timeline.webp')]);

  // animático: 30 quadros por segundo, com 0,6 s da home parada no fim
  if (ANIMATICO) {
    for (const [v, dev] of [['compacta', 'desktop'], ['expressiva', 'desktop'], ['compacta', 'celular']]) {
      const pasta = path.join(SAIDA, `anim-${v}-${dev}`);
      fs.mkdirSync(pasta, { recursive: true });
      const n = Math.round((fim(v) + 0.6) * 30);
      for (let i = 0; i <= n; i++) await foto(v, dev, i / 30, path.join(pasta, `${String(i).padStart(4, '0')}.png`));
      const esc = dev === 'desktop' ? 'scale=960:600' : 'scale=390:844';
      ffmpeg(['-framerate', '30', '-i', path.join(pasta, '%04d.png'), '-vf', esc, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', path.join(SAIDA, `03-animatico-${v}-${dev}.mp4`)]);
    }
  }
  await b.close();
  console.log('ok:', SAIDA);
})();
