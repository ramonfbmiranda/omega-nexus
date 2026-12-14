// Etapa 07: fotografa a intro inteira, quadro a quadro a 60 quadros/s, nas variantes e telas pedidas
// (laboratório do omega-site, rota /intro-lab). Cada quadro sai do mesmo t que o relógio usaria;
// as animações da home ficam paradas por baixo, para a imagem depender só da intro. Depois do fim,
// grava mais meio segundo da home. Chamado por ritmo_07.py.
//
//   node ritmo_07.cjs <url-base> <saída> [variantes] [telas, padrão desktop,celular]
//
// Uma variante é "versão" ou "versão:tempos" (os tempos do laboratório: atuais ou storyboard);
// padrão: compacta,expressiva,compacta:storyboard.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [BASE, SAIDA, variantesArg, telasArg] = process.argv.slice(2);
const VARIANTES = (variantesArg || 'compacta,expressiva,compacta:storyboard').split(',').map((v) => {
  const [versao, tempos = 'atuais'] = v.split(':');
  return { versao, tempos, nome: tempos === 'atuais' ? versao : `${versao}-${tempos}` };
});
// o celular sai em 2× para o vídeo ficar nítido; a análise usa a fração de pixels, que não depende disso
const TODAS = {
  desktop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  celular: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
};
const TELAS = (telasArg || 'desktop,celular').split(',');
const QPS = 60;
const CAUDA = 0.5;

(async () => {
  const b = await chromium.launch();
  const info = {};
  for (const tela of TELAS) {
    for (const { versao, tempos, nome } of VARIANTES) {
      const pasta = path.join(SAIDA, `${nome}-${tela}`);
      fs.mkdirSync(pasta, { recursive: true });
      const ctx = await b.newContext(TODAS[tela]);
      const p = await ctx.newPage();
      await p.goto(`${BASE.replace(/\/$/, '')}/intro-lab?auto=0&painel=0&versao=${versao}&tempos=${tempos}`, { waitUntil: 'networkidle' });
      await p.waitForFunction(() => window.__introLab?.duracao > 0);
      await p.evaluate(() => document.fonts.ready);
      await p.addStyleTag({ content: '[data-lab-pilula]{display:none!important}' });
      const ir = async (t) => {
        await p.evaluate((t) => window.__introLab.ir(t), t);
        await p.evaluate(() => {
          document.getAnimations().forEach((a) => a.pause());
          document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
        });
      };
      const duracao = await p.evaluate(() => window.__introLab.duracao);
      const n = Math.round(duracao * QPS);
      const ts = [];
      for (let i = 0; i <= n + Math.round(CAUDA * QPS); i++) ts.push(Math.min(i / QPS, duracao));
      for (const [i, t] of ts.entries()) {
        await ir(t);
        await p.screenshot({ path: path.join(pasta, `q${String(i).padStart(4, '0')}.png`) });
      }
      info[`${nome}-${tela}`] = {
        versao,
        tempos,
        variante: nome,
        tela,
        duracao,
        qps: QPS,
        ts,
        ...TODAS[tela].viewport,
        dpr: TODAS[tela].deviceScaleFactor,
        cenas: await p.evaluate(() => window.__introLab.cenas()),
        quadros: await p.evaluate(() => window.__introLab.quadros()),
        trilhas: await p.evaluate(() => window.__introLab.trilhas()),
        medidas: await p.evaluate(() => window.__introLab.medidas),
      };
      await ctx.close();
    }
  }
  fs.writeFileSync(path.join(SAIDA, 'info.json'), JSON.stringify(info, null, 1));
  await b.close();
})();
