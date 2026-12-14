// Etapa 06: fotografa as composições da intro (laboratório do omega-site, rota /intro-lab) numa
// matriz de telas, para uma regra de escala E3. Para cada tela grava os quadros-chave Q1–Q7 e o
// desenvolvimento (C1–C2, de 0,15 a 1,15 s) a 60 quadros por segundo, mais a câmera de cada
// quadro e as medidas da página. Chamado por composicoes_06.py.
//
//   node composicoes_06.cjs <url-base> <saída> <regra: area|largura>
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [BASE, SAIDA, REGRA] = process.argv.slice(2);
// largura × altura em px CSS; as menores que 640 px de largura usam as regras do celular
const TELAS = {
  ultralarga: [2560, 1080],
  fullhd: [1920, 1080],
  desktop: [1440, 900],
  notebook: [1280, 720],
  tablet_deitado: [1024, 768],
  tablet_em_pe: [768, 1024],
  celular_deitado: [844, 390],
  celular_grande: [430, 932],
  celular: [390, 844],
  celular_360: [360, 780],
  celular_curto: [375, 667],
};
const MOVEIS = ['celular_deitado', 'celular_grande', 'celular', 'celular_360', 'celular_curto'];

(async () => {
  const b = await chromium.launch();
  const info = {};
  for (const [nome, [W, H]] of Object.entries(TELAS)) {
    const pasta = path.join(SAIDA, nome);
    fs.mkdirSync(pasta, { recursive: true });
    const movel = MOVEIS.includes(nome);
    const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, isMobile: movel, hasTouch: movel });
    const p = await ctx.newPage();
    await p.goto(`${BASE.replace(/\/$/, '')}/intro-lab?auto=0&painel=0&e3=${REGRA}`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => window.__introLab?.duracao > 0);
    await p.evaluate(() => document.fonts.ready);
    // sem o botão de pular e o selo do laboratório: só a composição
    await p.addStyleTag({ content: '[data-lab-pilula],.intro-pular{display:none!important}' });
    const ir = async (t) => {
      await p.evaluate((t) => window.__introLab.ir(t), t);
      await p.evaluate(() => {
        document.getAnimations().forEach((a) => a.pause());
        document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
      });
    };
    const camera = () =>
      p.evaluate(() => {
        const m = document.querySelector('[data-intro] svg > g > g').getAttribute('transform').match(/[-\d.e]+/g).map(Number);
        return { k: m[0], tx: m[4], ty: m[5] };
      });
    const quadros = (await p.evaluate(() => window.__introLab.quadros())).filter((q) => ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7'].includes(q.id));
    info[nome] = { W, H, medidas: await p.evaluate(() => window.__introLab.medidas), quadros: [], sequencia: [] };
    for (const q of quadros) {
      await ir(q.t);
      await p.screenshot({ path: path.join(pasta, `${q.id}.png`) });
      info[nome].quadros.push({ id: q.id, nome: q.nome, t: q.t, camera: await camera() });
    }
    for (let i = 0; i <= 60; i++) {
      const t = 0.15 + i / 60;
      await ir(t);
      await p.screenshot({ path: path.join(pasta, `s${String(i).padStart(3, '0')}.png`) });
      info[nome].sequencia.push({ t, camera: await camera() });
    }
    await ctx.close();
  }
  fs.writeFileSync(path.join(SAIDA, 'info.json'), JSON.stringify(info, null, 1));
  await b.close();
})();
