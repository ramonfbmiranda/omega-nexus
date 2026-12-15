// Etapa 07: confere a prévia do laboratório, num domínio próprio (https://dominio/intro-lab) ou numa
// subpasta de outro site estático (https://dominio/intro-lab/). Abre a página no desktop e no celular
// e verifica: nenhum pedido com erro, o logo do cabeçalho carregado e medido, a intro tocada até o
// fim e noindex. Numa subpasta, também a página inicial do site anfitrião intacta (sem nada da
// intro); num domínio próprio, a raiz levando ao laboratório e o noindex no cabeçalho HTTP.
//   node previa_07.cjs <url-base-do-site> [subpasta, padrão intro-lab; "/" = domínio próprio]
const { chromium } = require('playwright');

const [BASE, PASTA_ARG = 'intro-lab'] = process.argv.slice(2);
const raiz = BASE.replace(/\/$/, '');
const PASTA = PASTA_ARG.replace(/^\/+|\/+$/g, '');
const LAB = PASTA ? `${raiz}/${PASTA}/` : `${raiz}/intro-lab`;
const TELAS = {
  desktop: { viewport: { width: 1440, height: 900 } },
  celular: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true },
};

let falhas = 0;
const ok = (cond, texto, extra = '') => {
  if (!cond) falhas++;
  console.log(`${cond ? '  ✓' : '  ✗'} ${texto}${extra ? ` (${extra})` : ''}`);
};

(async () => {
  const b = await chromium.launch();
  for (const [tela, opcoes] of Object.entries(TELAS)) {
    console.log(`\n${tela}`);
    const ctx = await b.newContext(opcoes);
    const p = await ctx.newPage();
    const ruins = [];
    const erros = [];
    p.on('response', (r) => r.status() >= 400 && ruins.push(`${r.status()} ${r.url()}`));
    p.on('requestfailed', (r) => ruins.push(`falhou ${r.url()}`));
    p.on('pageerror', (e) => erros.push(String(e)));
    p.on('console', (m) => m.type() === 'error' && erros.push(m.text()));

    const doc = await p.goto(`${LAB}?auto=0`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => window.__introLab?.duracao > 0, null, { timeout: 15000 });
    const m = await p.evaluate(() => window.__introLab.medidas);
    ok(m.logo.largura > 100, 'o laboratório abre e mede o logo do cabeçalho', `logo ${m.logo.largura.toFixed(1)} px`);
    const logo = await p.evaluate(() => {
      const img = document.querySelector('header img');
      return img ? { src: img.getAttribute('src'), w: img.naturalWidth } : null;
    });
    ok(logo?.w > 0, 'a imagem do logo carrega', logo ? `${logo.src}, ${logo.w} px` : 'sem logo');
    const robots = await p.evaluate(() => [...document.querySelectorAll('meta[name="robots"]')].map((x) => x.content));
    ok(robots.some((c) => c.includes('noindex')), 'a página pede para não ser indexada', robots.join(' | '));
    if (!PASTA) ok((doc.headers()['x-robots-tag'] || '').includes('noindex'), '...também no cabeçalho HTTP', doc.headers()['x-robots-tag'] || 'sem X-Robots-Tag');

    const t0 = Date.now();
    await p.evaluate(() => window.__introLab.tocar());
    await p.waitForFunction(() => window.__introLab.estado === 'concluido', null, { timeout: 15000 });
    const dur = await p.evaluate(() => window.__introLab.duracao);
    ok((Date.now() - t0) / 1000 < dur + 2, 'a intro toca até o fim', `${((Date.now() - t0) / 1000).toFixed(2)} s para ${dur} s`);

    ok(ruins.length === 0, 'nenhum pedido com erro', ruins.slice(0, 5).join(' · '));
    ok(erros.length === 0, 'sem erros no console', erros.slice(0, 3).join(' · '));

    const q = await ctx.newPage();
    if (PASTA) {
      // o site anfitrião continua o mesmo: a página inicial não carrega nada da subpasta
      const daPasta = [];
      q.on('request', (r) => r.url().includes(`/${PASTA}/`) && daPasta.push(r.url()));
      const resp = await q.goto(`${raiz}/`, { waitUntil: 'networkidle' });
      ok(resp.status() === 200 && daPasta.length === 0, 'a página inicial do site continua igual, sem nada da intro', `${resp.status()}, ${daPasta.length} pedidos da subpasta`);
    } else {
      // no domínio próprio, a raiz leva ao laboratório
      await q.goto(`${raiz}/?auto=0`, { waitUntil: 'networkidle' });
      ok(new URL(q.url()).pathname === '/intro-lab', 'a raiz do domínio leva ao laboratório', q.url());
    }
    await ctx.close();
  }
  await b.close();
  console.log(falhas ? `\n${falhas} falha(s)` : '\ntudo certo');
  process.exit(falhas ? 1 : 0);
})();
