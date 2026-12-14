// Fotografa as pranchas geradas por pranchas_02.py (na pasta atual), em DPR 2.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const n of ['A', 'B', 'C']) {
    const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
    await p.goto('file://' + process.cwd() + `/prancha_${n}.html`);
    const el = await p.$('.pr'); await el.screenshot({ path: `prancha_${n}.png` });
    await p.close();
  }
  await b.close();
})();
