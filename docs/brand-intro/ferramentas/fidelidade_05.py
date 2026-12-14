"""Etapa 05: fidelidade do desenho do laboratório ao logo original.

Uso (a partir desta pasta, com o laboratório aberto: "npm run dev" no omega-site/frontend):
    python fidelidade_05.py <pasta-do-omega-site> <pasta-de-saida> [url, padrão http://127.0.0.1:5173]

Compara, em escala 1:1 sobre o PNG original (marca/originais/logo-fundo-azul.png):
  - o olho depois do foco (Q5: pupila no tamanho final, brilho inteiro), só na área do olho;
  - o lockup no clímax (Q7: olho e nome inteiros);
  - o vetor provisório (omega-tech.svg), para separar o que é do vetor do que é do laboratório.
Imprime IoU e desvio de borda (também só em MEGA e só em TECH) e grava as imagens de diferença
e a prancha 05-fidelidade.webp.
Precisa de node + playwright, ffmpeg e numpy, scipy, scikit-image e pillow.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from vetorizar_marca import cobertura  # noqa: E402

site, saida = sys.argv[1], os.path.abspath(sys.argv[2])
url = sys.argv[3] if len(sys.argv) > 3 else 'http://127.0.0.1:5173'
os.makedirs(saida, exist_ok=True)
medidas = json.load(open(os.path.join(RAIZ, 'vetor-provisorio/medidas.json')))['logo']
# O vetor provisório saiu de contornos do skimage, que medem nos centros dos pixels: a borda que
# ele marca em x = 338,73 é, no PNG, a borda do pixel que cobre de 338,73 + 0,5. Por isso o
# desenho entra no PNG com meio pixel a mais nos dois eixos. Sem essa correção sobra um desvio
# fixo de 0,5 px para cima e para a esquerda (IoU 0,962 em vez de 0,985). Isso não muda nada na
# intro, que usa o vetor sempre do mesmo jeito; só a comparação com o PNG depende disso.
ox, oy = (v + 0.5 for v in medidas['caixa_px'][:2])
png = os.path.join(site, 'marca/originais/logo-fundo-azul.png')
W, H = Image.open(png).size

# os estados vêm do laboratório (compacta): Q5 = fim do brilho; Q7 = meio da pausa do clímax
ESTADOS = {'Q5': 1.40, 'Q7': 2.175}
subprocess.run(['node', os.path.join(AQUI, 'fidelidade_05.cjs'), url, os.path.join(RAIZ, 'vetor-provisorio/omega-tech.svg'),
                saida, str(ox), str(oy), str(W), str(H)] + ['%s:%s' % kv for kv in ESTADOS.items()], check=True)

original = cobertura(png) > .5
ler = lambda nome: np.asarray(Image.open(os.path.join(saida, nome)).convert('L')) > 127  # noqa: E731
lab = {q: ler('lab-%s.png' % q) for q in ESTADOS}
vetor = ler('vetor.png')

# área do olho (com folga de 6 px): as letras começam bem à direita dela
ex0, ey0, ex1, ey1 = medidas['olho_caixa_px']
olho = np.zeros_like(original)
olho[int(ey0) - 6:int(ey1) + 7, int(ex0) - 6:int(ex1) + 7] = True
# áreas de MEGA e de TECH (com folga de 6 px), para separar onde está o desvio
def area(caixas):  # noqa: E302
    m = np.zeros_like(original)
    for x0, y0, x1, y1 in caixas:
        m[int(y0) - 6:int(y1) + 7, int(x0) - 6:int(x1) + 7] = True
    return m


mega, tech = area(medidas['mega_caixas']), area(medidas['tech_caixas'])
lx0, ly0, lx1, ly1 = medidas['caixa_px']
recorte_logo = (int(lx0) - 14, int(ly0) - 12, int(lx1) + 14, int(ly1) + 12)
recorte_olho = (int(ex0) - 14, int(ey0) - 12, int(ex1) + 14, int(ey1) + 12)


def compara(a, b, area, nome, recorte):
    a, b = a & area, b & area
    iou = (a & b).sum() / (a | b).sum()
    ea, eb = a ^ ndimage.binary_erosion(a), b ^ ndimage.binary_erosion(b)
    d = ndimage.distance_transform_edt(~ea)[eb]
    img = np.zeros(a.shape + (3,), np.uint8) + np.array([12, 24, 48], np.uint8)
    img[a & b] = (235, 240, 255)
    img[b & ~a] = (255, 0, 200)  # só no laboratório
    img[a & ~b] = (0, 230, 120)  # só na referência
    x0, y0, x1, y1 = recorte
    Image.fromarray(img[y0:y1, x0:x1]).save(os.path.join(saida, nome + '.png'))
    r = {'iou': round(float(iou), 4), 'borda_media_px': round(float(d.mean()), 2),
         'borda_p99_px': round(float(np.percentile(d, 99)), 2), 'borda_max_px': round(float(d.max()), 2)}
    print('%-22s IoU %.4f | borda: média %.2f px, p99 %.2f px, máx %.2f px' % (nome, iou, d.mean(), np.percentile(d, 99), d.max()))
    return r


tudo = np.ones_like(original)
resultado = {
    'olho Q5 × PNG original': compara(original, lab['Q5'], olho, 'dif-olho-png', recorte_olho),
    'olho Q5 × vetor': compara(vetor, lab['Q5'], olho, 'dif-olho-vetor', recorte_olho),
    'lockup Q7 × PNG original': compara(original, lab['Q7'], tudo, 'dif-logo-png', recorte_logo),
    'MEGA Q7 × PNG original': compara(original, lab['Q7'], mega, 'dif-mega-png', recorte_logo),
    'TECH Q7 × PNG original': compara(original, lab['Q7'], tech, 'dif-tech-png', recorte_logo),
    'lockup Q7 × vetor': compara(vetor, lab['Q7'], tudo, 'dif-logo-vetor', recorte_logo),
    'vetor × PNG original': compara(original, vetor, tudo, 'dif-vetor-png', recorte_logo),
}
json.dump(resultado, open(os.path.join(saida, 'fidelidade.json'), 'w'), ensure_ascii=False, indent=1)

# prancha: referência, laboratório e diferença, para o olho e para o lockup
fundo = np.array([0, 140, 255], np.uint8)
def sobre_azul(m, recorte):  # noqa: E302
    x0, y0, x1, y1 = recorte
    img = np.zeros(m.shape + (3,), np.uint8) + fundo
    img[m] = 255
    return img[y0:y1, x0:x1]


Image.fromarray(sobre_azul(original, recorte_logo)).save(os.path.join(saida, 'ref-logo.png'))
Image.fromarray(sobre_azul(lab['Q7'], recorte_logo)).save(os.path.join(saida, 'lab-logo.png'))
fmt = lambda r: 'IoU %s · borda média %s px, máx. %s px' % (('%.4f' % r['iou']).replace('.', ','), str(r['borda_media_px']).replace('.', ','), str(r['borda_max_px']).replace('.', ','))  # noqa: E731
html = '''<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:#0a1a3f;color:#e8efff;font:13px/1.45 "DejaVu Sans Mono",monospace}
.pr{padding:28px 32px;width:1100px} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
.sub{color:#9fb0d0;margin:0 0 18px} figure{margin:0 0 18px} img{display:block;width:100%%;border-radius:6px;image-rendering:pixelated}
figcaption{margin-top:6px} b{color:#fff} .v{color:#00e678} .m{color:#ff4fd8}
.g{display:grid;grid-template-columns:1fr 1fr;gap:16px}</style>
<div class="pr" id="pr"><h1>05 · Fidelidade · laboratório × logo original (escala 1:1)</h1>
<p class="sub">Desenho tirado do palco do laboratório no estado indicado e posto sobre o PNG original (marca/originais/logo-fundo-azul.png).
Na diferença: branco = os dois; <span class="v">verde</span> = só no original; <span class="m">magenta</span> = só no laboratório.</p>
<figure><img src="ref-logo.png"><figcaption><b>Original</b> (PNG)</figcaption></figure>
<figure><img src="lab-logo.png"><figcaption><b>Laboratório, Q7 · clímax</b></figcaption></figure>
<figure><img src="dif-logo-png.png"><figcaption><b>Diferença, lockup</b> · %s<br>MEGA: %s · TECH: %s</figcaption></figure>
<div class="g"><figure><img src="dif-olho-png.png"><figcaption><b>Olho, Q5 · depois do foco</b><br>%s</figcaption></figure>
<figure><img src="dif-logo-vetor.png"><figcaption><b>Laboratório × vetor provisório</b><br>%s</figcaption></figure></div>
<p class="sub">O vetor entra no PNG com +0,5 px nos dois eixos: ele foi medido nos centros dos pixels (ver o código).</p>
</div>''' % (fmt(resultado['lockup Q7 × PNG original']), fmt(resultado['MEGA Q7 × PNG original']), fmt(resultado['TECH Q7 × PNG original']),
             fmt(resultado['olho Q5 × PNG original']), fmt(resultado['lockup Q7 × vetor']))
open(os.path.join(saida, 'prancha.html'), 'w').write(html)
subprocess.run(['node', '-e', '''
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 });
await p.goto('file://%s'); await (await p.$('#pr')).screenshot({ path: '%s' }); await b.close(); })();
''' % (os.path.join(saida, 'prancha.html'), os.path.join(saida, 'prancha.png'))], check=True)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', os.path.join(saida, 'prancha.png'),
                '-c:v', 'libwebp', '-quality', '88', os.path.join(saida, '05-fidelidade.webp')], check=True)
print('ok:', saida)
