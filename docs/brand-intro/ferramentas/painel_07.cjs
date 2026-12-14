// Etapa 07: captura do laboratório com a linha do tempo (trilhas e cursor), parado num ponto.
//   node painel_07.cjs <url-base> <saída.png> [t, padrão 1.75] [versão, padrão compacta]
const { chromium } = require('playwright');

const [BASE, SAIDA, t = '1.75', versao = 'compacta'] = process.argv.slice(2);

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  const erros = [];
  p.on('pageerror', (e) => erros.push(String(e)));
  p.on('console', (m) => m.type() === 'error' && erros.push(m.text()));
  await p.goto(`${BASE.replace(/\/$/, '')}/intro-lab?versao=${versao}&t=${t}&auto=0`, { waitUntil: 'networkidle' });
  await p.waitForSelector('[data-lab-trilhas]');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => {
    document.getAnimations().forEach((a) => a.pause());
    document.querySelectorAll('svg').forEach((s) => s.pauseAnimations());
  });
  await p.screenshot({ path: SAIDA });
  await b.close();
  if (erros.length) {
    console.error(erros.join('\n'));
    process.exit(1);
  }
})();
