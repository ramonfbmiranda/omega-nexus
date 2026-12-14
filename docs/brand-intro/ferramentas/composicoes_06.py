"""Etapa 06: composições da intro numa matriz de telas, com as duas regras da escala E3.

Uso (a partir desta pasta, com o laboratório aberto: "npm run dev" no omega-site/frontend):
    python composicoes_06.py <pasta-do-omega-site> <pasta-de-saida> [url, padrão http://127.0.0.1:5173]

Para cada uma das 11 telas e cada regra de E3 ('largura', a do storyboard, e 'area', a da etapa 06):
  - fotografa os quadros-chave Q1–Q7 e o desenvolvimento (C1–C2) a 60 quadros/s (composicoes_06.cjs);
  - mede a densidade (fração de branco) em cada quadro-chave;
  - procura lascas no desenvolvimento: pedaços brancos finos (raio inscrito < 3 px) ou minúsculos
    (< 0,1% da tela), separando os que entram pela borda da tela dos que ficam soltos no meio;
  - calcula no motor a janela da marca vista em E3, o zoom do recuo e o pico de escala por quadro.
Grava composicoes.json e as pranchas 06-composicoes.webp e 06-e3-largura-x-area.webp.
Precisa de node + playwright, ffmpeg e numpy, scipy e pillow.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
site, saida = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
url = sys.argv[3] if len(sys.argv) > 3 else 'http://127.0.0.1:5173'
REGRAS = ['largura', 'area']
os.makedirs(saida, exist_ok=True)
for regra in REGRAS:
    subprocess.run(['node', os.path.join(AQUI, 'composicoes_06.cjs'), url, os.path.join(saida, regra), regra], check=True)
info = {r: json.load(open(os.path.join(saida, r, 'info.json'))) for r in REGRAS}
TELAS = list(info['area'])

# números do motor: janela vista em E3 (unidades da marca), zoom E3 → E2 e pico de escala por quadro
motor = os.path.join(site, 'frontend/src/intro/motor.js')
cenas = os.path.join(site, 'frontend/src/intro/cenas.js')
script = '''
import { camera, geometria } from '%s';
import { VERSOES } from '%s';
const medidas = JSON.parse(process.argv[1]);
const out = {};
for (const [nome, m] of Object.entries(medidas)) {
  out[nome] = {};
  for (const regra of ['largura', 'area']) {
    const G = geometria(m, regra);
    const picos = ['compacta', 'expressiva'].map((v) => {
      const T = VERSOES[v]; let p = 0;
      for (let t = 0; t < T.pouso[0]; t += 1 / 60) p = Math.max(p, camera(T, G, t).k / camera(T, G, t + 1 / 60).k - 1);
      return p;
    });
    out[nome][regra] = { olho_e3_px: G.k3 * 243.01, janela: [m.W / G.k3, m.H / G.k3], zoom: G.k3 / G.k2, picos };
  }
}
console.log(JSON.stringify(out));
''' % (motor, cenas)
medidas = {n: info['area'][n]['medidas'] for n in TELAS}
numeros = json.loads(subprocess.run(['node', '--input-type=module', '-e', script, json.dumps(medidas)],
                                    check=True, capture_output=True, text=True).stdout)


def branco(arq):
    return np.asarray(Image.open(arq).convert('RGB'))[..., 0] > 128  # o azul #0066FF tem R = 0


def lascas(m):
    """Pedaços brancos finos ou minúsculos: (quantos entram pela borda, quantos estão soltos)."""
    lab, n = ndimage.label(m)
    if n == 0:
        return 0, 0
    dist = ndimage.distance_transform_edt(m)
    areas = ndimage.sum(m, lab, range(1, n + 1))
    raios = ndimage.maximum(dist, lab, range(1, n + 1))
    H, W = m.shape
    borda = solta = 0
    for i, sl in enumerate(ndimage.find_objects(lab)):
        if raios[i] < 3 or areas[i] < 0.001 * W * H:
            if sl[0].start == 0 or sl[1].start == 0 or sl[0].stop == H or sl[1].stop == W:
                borda += 1
            else:
                solta += 1
    return borda, solta


resultado = {}
for regra in REGRAS:
    for nome in TELAS:
        d = info[regra][nome]
        pasta = os.path.join(saida, regra, nome)
        dens = {q['id']: round(float(branco(os.path.join(pasta, q['id'] + '.png')).mean()), 3) for q in d['quadros']}
        borda, soltas, seguidas, atual, primeiro = 0, 0, 0, 0, None
        for i, s in enumerate(d['sequencia']):
            m = branco(os.path.join(pasta, 's%03d.png' % i))
            if primeiro is None and m.any():
                primeiro = round(s['t'], 3)
            b, so = lascas(m)
            borda += b > 0
            soltas += so > 0
            atual = atual + 1 if so else 0
            seguidas = max(seguidas, atual)
        resultado.setdefault(nome, {'W': d['W'], 'H': d['H']})[regra] = {
            **numeros[nome][regra], 'branco': dens, 'primeiro_branco_s': primeiro,
            'quadros_com_lasca_na_borda': borda, 'quadros_com_lasca_solta': soltas, 'lasca_solta_seguida_max': seguidas}
json.dump(resultado, open(os.path.join(saida, 'composicoes.json'), 'w'), ensure_ascii=False, indent=1)

print('%-16s %-10s | %-28s | %-28s' % ('tela', 'W×H', 'largura: janela, zoom, Q2', 'área: janela, zoom, Q2'))
for nome, r in resultado.items():
    f = lambda x: '%3.0f×%3.0f (%4.0f) %4.1f× %2.0f%%' % (x['janela'][0], x['janela'][1], x['janela'][0] * x['janela'][1], x['zoom'], 100 * x['branco']['Q2'])  # noqa: E731
    print('%-16s %-10s | %s | %s' % (nome, '%d×%d' % (r['W'], r['H']), f(r['largura']), f(r['area'])))

# pranchas
v = lambda x: str(x).replace('.', ',')  # noqa: E731
css = '''body{margin:0;background:#0a1a3f;color:#e8efff;font:13px/1.45 "DejaVu Sans Mono",monospace}
.pr{padding:28px 32px;display:inline-block} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
.sub{color:#9fb0d0;margin:0 0 18px;max-width:1180px} table{border-collapse:separate;border-spacing:12px 10px;margin-left:-12px}
th{font-weight:600;color:#9fc2ff;text-align:left;letter-spacing:.06em} td{vertical-align:middle} td.n{color:#cfe0ff;white-space:nowrap}
td.n b{color:#fff} td.n span{color:#9fb0d0} img{display:block;height:112px;border-radius:4px;outline:1px solid rgba(255,255,255,.12)}'''
NOMES = {'ultralarga': 'ultralarga', 'fullhd': 'full HD', 'desktop': 'desktop', 'notebook': 'notebook', 'tablet_deitado': 'tablet deitado',
         'tablet_em_pe': 'tablet em pé', 'celular_deitado': 'celular deitado', 'celular_grande': 'celular grande', 'celular': 'celular',
         'celular_360': 'celular 360', 'celular_curto': 'celular curto'}


def prancha(arquivo, corpo):
    html = '<!doctype html><meta charset="utf-8"><style>%s</style><div class="pr" id="pr">%s</div>' % (css, corpo)
    caminho = os.path.join(saida, arquivo + '.html')
    open(caminho, 'w').write(html)
    png = os.path.join(saida, arquivo + '.png')
    subprocess.run(['node', '-e', '''
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1800, height: 900 }, deviceScaleFactor: 2 });
await p.goto('file://%s'); await (await p.$('#pr')).screenshot({ path: '%s' }); await b.close(); })();''' % (caminho, png)], check=True)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', png, '-c:v', 'libwebp', '-quality', '86',
                    os.path.join(saida, arquivo + '.webp')], check=True)


linhas = ''
for nome, r in resultado.items():
    a = r['area']
    imgs = ''.join('<td><img src="area/%s/%s.png"></td>' % (nome, q) for q in ['Q1', 'Q2', 'Q3', 'Q4', 'Q7'])
    linhas += '<tr><td class="n"><b>%s</b><br><span>%d×%d</span><br><span>Q2: %d%% branco</span></td>%s</tr>' % (
        NOMES[nome], r['W'], r['H'], round(100 * a['branco']['Q2']), imgs)
prancha('06-composicoes', '''<h1>06 · Composições em 11 telas · compacta, E3 pela área</h1>
<p class="sub">Quadros-chave fotografados no laboratório: Q1 meio do corte, Q2 fim do corte (perto de E3; o recuo já começou), Q3 meio do recuo, Q4 o olho em E2, Q7 o clímax (E1).
Só as formas do vetor, recortadas e enquadradas por escala uniforme; azul e branco da marca; o espaço negativo é o próprio azul do palco.</p>
<table><tr><th></th><th>Q1 corte</th><th>Q2 fim do corte</th><th>Q3 recuo</th><th>Q4 olho</th><th>Q7 clímax</th></tr>%s</table>''' % linhas)

linhas = ''
for nome, r in resultado.items():
    c = ''
    for regra in REGRAS:
        x = r[regra]
        c += '<td><img src="%s/%s/Q2.png"></td><td class="n"><span>janela</span> %s×%s<br><span>área</span> %s<br><span>zoom</span> %s×<br><span>pico</span> %s%%</td>' % (
            regra, nome, round(x['janela'][0]), round(x['janela'][1]), round(x['janela'][0] * x['janela'][1]), v(round(x['zoom'], 1)), v(round(100 * x['picos'][0], 1)))
    linhas += '<tr><td class="n"><b>%s</b><br><span>%d×%d</span></td>%s</tr>' % (NOMES[nome], r['W'], r['H'], c)
prancha('06-e3-largura-x-area', '''<h1>06 · Escala E3 · regra da largura × regra da área</h1>
<p class="sub">Q2, o fim do corte, em cada tela (o recuo já começou: a câmera está um pouco mais aberta que em E3). Janela: o trecho da marca visto em E3, antes do recuo, em unidades do vetor (o olho tem 243×180). Zoom: do E3 ao olho inteiro (E2).
Pico: maior variação de escala por quadro na compacta, a 60 quadros/s. Pela largura (storyboard), a área vista varia 3× entre as telas; pela área, é sempre a mesma.</p>
<table><tr><th></th><th>largura (storyboard)</th><th></th><th>área (etapa 06)</th><th></th></tr>%s</table>''' % linhas)
print('ok:', saida)
