// Exporta o vetor provisório (../vetor-provisorio) como módulo JS para a intro do site.
// Uso: node exportar_marca.cjs <omega-site>/frontend/src/intro/marca.js
// Quando o arquivo vetorial original existir, refaça o vetor (vetorizar_marca.py ou o original) e rode de novo.
const fs = require('fs');
const path = require('path');

const RAIZ = path.resolve(__dirname, '..');
const destino = process.argv[2];
if (!destino) {
  console.error('uso: node exportar_marca.cjs <destino/marca.js>');
  process.exit(1);
}
const logo = fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/omega-tech.svg'), 'utf8');
const cons = fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/construcao-olho-logo.svg'), 'utf8');
const med = JSON.parse(fs.readFileSync(path.join(RAIZ, 'vetor-provisorio/medidas.json'), 'utf8'));

const d = (id) => logo.match(new RegExp(`id="${id}" d="([^"]+)"`))[1];
const foco = (id) => {
  const m = cons.match(new RegExp(`id="f-${id}" cx="([^"]+)" cy="([^"]+)"`));
  return { x: +m[1], y: +m[2] };
};
const r2 = (v) => Math.round(v * 100) / 100;
const [lw, lh] = logo.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/).slice(1).map(Number);
const [ow, oh] = cons.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/).slice(1).map(Number);
const lg = med.logo;
const [ox, oy] = lg.caixa_px;
const [ecx, ecy, erx, ery, erot] = lg.pupila.elipse;
const [bcx, bcy, br] = lg.pupila.brilho;
const angulo = (f) => r2(lg.retas_olho.map(([a]) => a).find(f));

const MARCA = {
  lockup: { largura: lw, altura: lh },
  olho: { largura: ow, altura: oh },
  caminhos: {
    palpebraSuperior: d('palpebra-superior'),
    palpebraInferior: d('palpebra-inferior'),
    letras: ['mega-m', 'mega-e', 'mega-g', 'mega-a', 'tech-t', 'tech-e', 'tech-c', 'tech-h'].map((id) => ({ id, d: d(id) })),
  },
  pupila: { cx: r2(ecx - ox), cy: r2(ecy - oy), rx: r2(erx), ry: r2(ery), rotacao: r2(erot) },
  brilho: { cx: r2(bcx - ox), cy: r2(bcy - oy), r: r2(br) },
  focos: { fenda: foco('fenda'), entalhe: foco('entalhe'), pupila: foco('pupila'), brilho: foco('brilho') },
  angulos: {
    fenda: angulo((a) => a > 40 && a < 90),
    entalheSuperior: angulo((a) => a < 40),
    entalheInferior: r2(180 - lg.retas_olho.map(([a]) => a).find((a) => a > 90)),
  },
  caixasLetras: [...lg.mega_caixas, ...lg.tech_caixas].map((b) => [b[0] - ox, b[1] - oy, b[2] - ox, b[3] - oy].map(r2)),
};

// JSON legível: listas de números e objetos só de números numa linha só
const compacto = (v) =>
  JSON.stringify(v, null, 2)
    .replace(/"([a-zA-Z]+)":/g, '$1:')
    .replace(/\[\s+([-\d.,\s]+?)\s+\]/g, (_, l) => `[${l.split(/,\s*/).join(', ')}]`)
    .replace(/\{\s+((?:[a-zA-Z]+: -?[\d.]+,?\s+)+)\}/g, (_, l) => `{ ${l.trim().split(/,\s*/).join(', ')} }`);

const texto = `// PROVISÓRIO: marca Omega Tech vetorizada a partir dos PNG originais (omega-site/marca/originais),
// base de trabalho da Brand Intro aprovada na etapa 02. Substituir pelo arquivo vetorial original
// assim que existir; os nomes abaixo continuam valendo.
// Gerado por omega-nexus/docs/brand-intro/ferramentas/exportar_marca.cjs (não editar à mão).
// Unidades: pixels do PNG de origem, com a origem no canto de cima, à esquerda, do lockup.
export const MARCA = ${compacto(MARCA)};

// O logo do cabeçalho é o PNG omega-branco.png (720×158). O desenho ocupa a caixa (3, 3)–(718, 156)
// dele (medido pelo canal alfa): é nessa caixa que o logo da intro pousa.
export const LOGO_CABECALHO = { largura: 720, altura: 158, desenho: [3, 3, 718, 156] };

export const CORES = { palco: '#0066FF', forma: '#FFFFFF' };
`;
fs.writeFileSync(destino, texto);
console.log('ok:', destino);
