// Motor do storyboard da etapa 03: o estado de cada elemento em função do tempo t.
// Roda no navegador (o storyboard_03.cjs monta a página e fotografa os quadros).
// É um esboço para validar tempos e enquadramentos: o motor real é feito no laboratório (etapa 04).
//
// Coordenadas da marca: unidades do vetor provisório (omega-tech.svg, origem no canto do lockup).
// Câmera: tela = k · ponto + (tx, ty). Só escala uniforme e translação (gramática, §5.1).
(function () {
  const M = window.MARCA; // injetado pelo storyboard_03.cjs: paths, focos, pupila, brilho, ângulos

  // ---------- versões: tempos em segundos ----------
  // corte: varredura a 46,6° que revela o olho em E3 · recuo: E3 → E2, pivô na fenda
  // pupila/brilho: foco em E2 · recuo2: E2 → E1 · nome: frente a 31,4° que sai do entalhe
  // pausa: clímax parado · pouso: E1 → E0 (cabeçalho)
  // abre: abertura até a linha interna do hero · expande: até cobrir a tela
  const VERSOES = {
    compacta: {
      palco: [0, 0.15], corte: [0.15, 0.5], recuo: [0.25, 1.15],
      pupila: [0.95, 1.35], brilho: [1.05, 1.4], recuo2: [1.4, 2.0], nome: [1.5, 2.05], pausa: [2.05, 2.3],
      pouso: [2.3, 2.8], abre: [2.6, 2.9], expande: [2.9, 3.3],
    },
    expressiva: {
      palco: [0, 0.2], corte: [0.2, 0.75], recuo: [0.35, 1.6],
      pupila: [1.3, 1.9], brilho: [1.45, 1.95], recuo2: [1.95, 2.85], nome: [2.15, 2.95], pausa: [2.95, 3.45],
      pouso: [3.45, 4.1], abre: [3.85, 4.25], expande: [4.37, 4.85],
    },
  };
  // sentido da varredura: -1 começa no canto de baixo à direita e entrega a frente à borda de 46,6° da pálpebra inferior
  // frente do nome: 'barra' (paralela ao corte superior do entalhe, 31,4°), 'x' (as duas retas do X) ou 'reta' (vertical)
  const OPCOES = { sentidoCorte: -1, frenteNome: 'barra' };

  // ---------- dispositivos: medidas da home real (creative-direction.md §2) ----------
  const DISPOSITIVOS = {
    desktop: {
      W: 1440, H: 900,
      e1: (W) => Math.min(640, Math.max(480, 0.4 * W)), // largura do lockup no centro
      e2: (W, H) => Math.min(0.8 * W, 0.62 * H * (243.01 / 180)), // largura do olho sozinho, pupila no centro
      e3: (W) => 3.2 * W, // largura do olho na escala extrema
      // E0: caixa do desenho dentro do PNG do cabeçalho (164×36 em (152,23); conteúdo 715×153 de 720×158)
      e0: { x: 152 + 3 * (36 / 158), y: 23 + 3 * (36 / 158), w: 715 * (36 / 158) },
      hero: { cx: 719.5, cy: 268, a: 279.5, b: 156 }, // amêndoa externa do hero
    },
    celular: {
      W: 390, H: 844,
      e1: (W) => 0.72 * W,
      e2: (W, H) => Math.min(0.8 * W, 0.62 * H * (243.01 / 180)),
      e3: (W) => 6.1 * W,
      e0: { x: 20 + 3 * (32 / 158), y: 20 + 3 * (32 / 158), w: 715 * (32 / 158) },
      hero: { cx: 195.5, cy: 181.5, a: 144.5, b: 80.5 },
    },
  };
  const LINHA_INTERNA = 335 / 430; // a amêndoa de dentro do hero é a de fora × 0,779

  // ---------- curvas ----------
  const E = {
    p2in: (x) => x * x,
    p2out: (x) => 1 - (1 - x) ** 2,
    p2io: (x) => (x < 0.5 ? 2 * x * x : 1 - (-2 * x + 2) ** 2 / 2),
    p3out: (x) => 1 - (1 - x) ** 3,
    p3io: (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2),
  };
  function bezier(x1, y1, x2, y2) {
    const c = (a, b, t) => 3 * a * t * (1 - t) ** 2 + 3 * b * t * t * (1 - t) + t ** 3;
    return (x) => {
      let lo = 0, hi = 1;
      for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (c(x1, x2, m) < x) lo = m; else hi = m; }
      return c(y1, y2, (lo + hi) / 2);
    };
  }
  // câmera: começa quase parada (deriva), acelera e assenta devagar; o 2º recuo parte do repouso
  E.camera = bezier(0.7, 0, 0.18, 1);
  E.camera2 = bezier(0.5, 0, 0.2, 1);

  const lerp = (a, b, u) => a + (b - a) * u;
  const prog = (t, [a, b]) => Math.min(1, Math.max(0, (t - a) / (b - a)));
  const loglerp = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));

  // ---------- geometria derivada ----------
  function geometria(dev) {
    const D = DISPOSITIVOS[dev], { W, H } = D, L = M.lockup;
    const k1 = D.e1(W) / L.w;
    const t1 = { x: W / 2 - (L.w * k1) / 2, y: H / 2 - (L.h * k1) / 2 };
    const F = M.focos.fenda, Fp = M.focos.pupila;
    // E2: o olho sozinho, grande, com a pupila no centro da tela
    const k2 = D.e2(W, H) / M.olho.w;
    const t2 = { x: W / 2 - k2 * Fp.x, y: H / 2 - k2 * Fp.y };
    const P = { x: t2.x + k2 * F.x, y: t2.y + k2 * F.y }; // a fenda fica parada na tela durante o 1º recuo
    const k3 = D.e3(W) / M.olho.w;
    // pivô do 2º recuo (E2 → E1): o ponto da marca que fica no mesmo lugar nas duas escalas
    const X2 = { x: (t1.x - t2.x) / (k2 - k1), y: (t1.y - t2.y) / (k2 - k1) };
    const q2 = { x: k2 * X2.x + t2.x, y: k2 * X2.y + t2.y };
    const k0 = D.e0.w / L.w;
    const t0 = { x: D.e0.x, y: D.e0.y };
    // pivô do pouso: o ponto da marca que fica no mesmo lugar em E1 e em E0
    const X = { x: (t0.x - t1.x) / (k1 - k0), y: (t0.y - t1.y) / (k1 - k0) };
    const q = { x: k1 * X.x + t1.x, y: k1 * X.y + t1.y };
    // escala da abertura que cobre a tela inteira (pior canto), com 2% de folga
    const h = D.hero;
    let sCobre = 0;
    for (const [cx, cy] of [[0, 0], [W, 0], [0, H], [W, H]]) {
      const dx = Math.abs(cx - h.cx), dy = Math.abs(cy - h.cy);
      const s = (dy + Math.sqrt(dy * dy + (4 * h.b * h.b * dx * dx) / (h.a * h.a))) / (2 * h.b);
      sCobre = Math.max(sCobre, s);
    }
    return { D, W, H, k1, t1, k2, t2, P, k3, X2, q2, k0, t0, X, q, sCobre: sCobre * 1.02 };
  }

  // ---------- câmera em t ----------
  function camera(versao, dev, t) {
    const T = VERSOES[versao], G = geometria(dev), F = M.focos.fenda;
    let k, tx, ty;
    if (t < T.recuo2[0]) {
      k = loglerp(G.k3, G.k2, E.camera(prog(t, T.recuo)));
      tx = G.P.x - k * F.x; ty = G.P.y - k * F.y;
    } else if (t < T.pouso[0]) {
      k = loglerp(G.k2, G.k1, E.camera2(prog(t, T.recuo2)));
      tx = G.q2.x - k * G.X2.x; ty = G.q2.y - k * G.X2.y;
    } else {
      k = loglerp(G.k1, G.k0, E.p3io(prog(t, T.pouso)));
      tx = G.q.x - k * G.X.x; ty = G.q.y - k * G.X.y;
    }
    return { G, k, tx, ty };
  }

  // trecho da varredura em que há branco no quadro (sem tempo morto no começo nem no fim):
  // amostra a tela, testa quais pontos caem nas pálpebras ou na pupila e projeta na direção da varredura
  const cacheCorte = {};
  function faixaCorte(versao, dev) {
    const chave = versao + dev;
    if (cacheCorte[chave]) return cacheCorte[chave];
    const T = VERSOES[versao], c = camera(versao, dev, (T.corte[0] + T.corte[1]) / 2), { W, H } = c.G;
    const a = (M.angulos.fenda * Math.PI) / 180, n = { x: Math.sin(a), y: Math.cos(a) };
    const formas = ['palpebra-superior', 'palpebra-inferior'].map((id) => document.getElementById(id));
    const pt = document.getElementById('tela').createSVGPoint();
    let lo = Infinity, hi = -Infinity;
    for (let i = 0; i <= 80; i++) for (let j = 0; j <= 80; j++) {
      const x = (W * i) / 80, y = (H * j) / 80;
      pt.x = (x - c.tx) / c.k; pt.y = (y - c.ty) / c.k;
      const pu = M.pupila, na = ((pt.x - pu.cx) / (1.1 * pu.rx)) ** 2 + ((pt.y - pu.cy) / (1.1 * pu.ry)) ** 2 <= 1;
      if (na || formas.some((f) => f.isPointInFill(pt))) { const d = x * n.x + y * n.y; lo = Math.min(lo, d); hi = Math.max(hi, d); }
    }
    const folga = 0.04 * (W * n.x + H * n.y);
    return (cacheCorte[chave] = [Math.max(0, lo - folga), Math.min(W * n.x + H * n.y, hi + folga)]);
  }

  // percurso da frente do nome: do primeiro toque numa letra até revelar a última (cantos das caixas)
  function percursoNome() {
    const f = OPCOES.frenteNome, yX = M.focos.entalhe.y;
    const tS = Math.tan((M.angulos.entalheInf * Math.PI) / 180), tI = Math.tan((M.angulos.entalheSup * Math.PI) / 180);
    // posição da frente (no ponto do entalhe) em que o ponto (x, y) passa a aparecer
    const limiar = (x, y) => (f === 'reta' ? x : f === 'barra' ? x - (yX - y) / tI : x + (y < yX ? (yX - y) / tS : (y - yX) / tI));
    let ini = Infinity, fim = -Infinity;
    for (const [x0, y0, x1, y1] of M.caixas) for (const [x, y] of [[x0, y0], [x1, y0], [x0, y1], [x1, y1]]) {
      ini = Math.min(ini, limiar(x, y)); fim = Math.max(fim, limiar(x, y));
    }
    return [ini, fim + 1];
  }

  // ---------- estado em t ----------
  function estado(versao, dev, t) {
    const T = VERSOES[versao];
    const { G, k, tx, ty } = camera(versao, dev, t);
    const faixa = faixaCorte(versao, dev);
    const corte = E.p2io(prog(t, T.corte));
    const pupila = lerp(1.1, 1, E.p3out(prog(t, T.pupila)));
    const brilho = M.brilho.r * E.p2out(prog(t, T.brilho));
    const [n0, n1] = percursoNome();
    const nome = lerp(n0, n1, E.p3io(prog(t, T.nome)));
    let s = 0;
    if (t >= T.abre[0]) {
      if (t < T.abre[1]) s = LINHA_INTERNA * E.p3out(prog(t, T.abre));
      else if (t < T.expande[0]) s = LINHA_INTERNA;
      else s = lerp(LINHA_INTERNA, G.sCobre, E.p2in(prog(t, T.expande)));
    }
    const fim = t >= T.expande[1];
    return { G, k, tx, ty, corte, faixa, pupila, brilho, nome, s, fim };
  }

  // ---------- desenho ----------
  const $ = (id) => document.getElementById(id);
  function desenhar(st) {
    const { G } = st, { W, H } = G, h = G.D.hero;
    const svg = $('tela');
    svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    $('home').setAttribute('width', W); $('home').setAttribute('height', H);
    $('home').setAttribute('href', `home-${G.D === DISPOSITIVOS.desktop ? 'desktop' : 'celular'}.webp`);
    // palco com a abertura (amêndoa do hero, mesmo desenho das curvas quadráticas)
    let d = `M0 0H${W}V${H}H0Z`;
    if (st.s > 0) {
      const A = h.a * st.s, B = h.b * st.s;
      d += `M${h.cx - A} ${h.cy}Q${h.cx} ${h.cy - 2 * B} ${h.cx + A} ${h.cy}Q${h.cx} ${h.cy + 2 * B} ${h.cx - A} ${h.cy}Z`;
    }
    $('palco').setAttribute('d', d);
    $('intro').style.display = st.fim ? 'none' : '';
    // varredura do corte: semiplano atrás de uma reta a 46,6°, que anda na direção normal
    const a = (M.angulos.fenda * Math.PI) / 180;
    const u = { x: Math.cos(a), y: -Math.sin(a) }, n = { x: Math.sin(a), y: Math.cos(a) };
    const [lo, hi] = st.faixa, L = 1e6, sg = OPCOES.sentidoCorte;
    const dist = sg > 0 ? (st.corte >= 1 ? 1e5 : lerp(lo, hi, st.corte)) : (st.corte >= 1 ? -1e5 : lerp(hi, lo, st.corte));
    const c = { x: n.x * dist, y: n.y * dist };
    if (sg < 0) { n.x = -n.x; n.y = -n.y; } // o lado revelado fica à frente da reta
    const pts = [
      [c.x + u.x * L, c.y + u.y * L], [c.x - u.x * L, c.y - u.y * L],
      [c.x - u.x * L - n.x * L, c.y - u.y * L - n.y * L], [c.x + u.x * L - n.x * L, c.y + u.y * L - n.y * L],
    ];
    $('corte-poli').setAttribute('points', pts.map((p) => p.join(',')).join(' '));
    $('corte-m').setAttribute('width', W); $('corte-m').setAttribute('height', H);
    // câmera
    $('camera').setAttribute('transform', `matrix(${st.k} 0 0 ${st.k} ${st.tx} ${st.ty})`);
    // pupila em foco e brilho
    const pc = M.pupila;
    $('pupila').setAttribute('transform', `translate(${pc.cx} ${pc.cy}) scale(${st.pupila}) translate(${-pc.cx} ${-pc.cy}) rotate(${pc.rot} ${pc.cx} ${pc.cy})`);
    $('brilho').setAttribute('r', st.brilho);
    // frente do nome, ancorada na altura do entalhe e transladada para a direita
    const yX = M.focos.entalhe.y, tS = Math.tan((M.angulos.entalheInf * Math.PI) / 180), tI = Math.tan((M.angulos.entalheSup * Math.PI) / 180);
    const xa = st.nome, y0 = -2000, y1 = 2000;
    const f = OPCOES.frenteNome;
    const topo = f === 'x' ? xa - (yX - y0) / tS : f === 'barra' ? xa + (yX - y0) / tI : xa;
    const base = f === 'x' ? xa - (y1 - yX) / tI : f === 'barra' ? xa - (y1 - yX) / tI : xa;
    $('nome-poli').setAttribute('points', [
      [xa, yX], [topo, y0], [-6000, y0], [-6000, y1], [base, y1],
    ].map((p) => p.join(',')).join(' '));
  }

  window.SB = { VERSOES, OPCOES, DISPOSITIVOS, estado, geometria, desenhar, quadro: (v, dev, t) => desenhar(estado(v, dev, t)) };
})();
