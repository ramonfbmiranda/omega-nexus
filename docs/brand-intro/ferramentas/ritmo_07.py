"""Etapa 07: ritmo da intro, compacta × expressiva e o ajuste do nome, a partir da intro fotografada.

Uso (a partir desta pasta, com o laboratório aberto: "npm run dev" no omega-site/frontend):
    python ritmo_07.py <pasta-do-omega-site> <pasta-de-saida> [url, padrão http://127.0.0.1:5173]

  - fotografa a compacta, a expressiva e a compacta com os tempos do storyboard, no desktop e no
    celular, quadro a quadro a 60 quadros/s (ritmo_07.cjs);
  - mede em cada quadro a fração de pixels que muda e a luminância média da tela; acha os trechos
    quase parados e conta os lampejos (pares de variações opostas de luminância de pelo menos 0,1,
    como no WCAG 2.3.1, medidos na tela inteira);
  - calcula no motor os tempos do nome: quando a frente chega ao M, quanto zoom do segundo recuo
    falta, quantos quadros a primeira haste do M fica sozinha ao lado do olho (o "OI");
  - grava ritmo.json, as pranchas 07-ritmo, 07-transicoes e 07-nome (.webp) e os vídeos
    07-compacta-x-expressiva-{desktop,celular}.mp4 (tempo real) e 07-nome-{desktop,celular}.mp4
    (o nome, storyboard × etapa 07, a 1/4 da velocidade).
Com RITMO_REUSAR=1, reaproveita os quadros já fotografados na pasta de saída (só refaz as contas,
as pranchas e os vídeos). Precisa de node + playwright, ffmpeg (com libx264), numpy e pillow.
"""
import json
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
site, saida = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
url = sys.argv[3] if len(sys.argv) > 3 else 'http://127.0.0.1:5173'
os.makedirs(saida, exist_ok=True)
if not (os.environ.get('RITMO_REUSAR') and os.path.exists(os.path.join(saida, 'info.json'))):
    subprocess.run(['node', os.path.join(AQUI, 'ritmo_07.cjs'), url, saida], check=True)
info = json.load(open(os.path.join(saida, 'info.json')))
CHAVES = list(info)  # variante-tela
VARIANTES = ['compacta', 'expressiva', 'compacta-storyboard']
TELAS = ['desktop', 'celular']
QPS = 60
PARADO = 0.001  # menos de 0,1% dos pixels mudando de um quadro para o outro


def quadro(chave, i):
    return os.path.join(saida, chave, 'q%04d.png' % i)


def luminancia(a):
    c = a.astype(np.float64) / 255
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float((0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]).mean())


def transicoes(lum, lim=0.1):
    """Variações de luminância de pelo menos lim, em sentidos alternados (picos e vales com histerese)."""
    pts = [(0, lum[0])]
    ext_i, ext, sentido = 0, lum[0], 0
    for i, L in enumerate(lum[1:], 1):
        if sentido == 0:
            if abs(L - pts[-1][1]) >= lim:
                sentido, ext_i, ext = (1 if L > pts[-1][1] else -1), i, L
        elif sentido * (L - ext) > 0:
            ext_i, ext = i, L
        elif sentido * (ext - L) >= lim:
            pts.append((ext_i, ext))
            sentido, ext_i, ext = -sentido, i, L
    if sentido:
        pts.append((ext_i, ext))
    # vale para o WCAG quando a ponta escura fica abaixo de 0,8
    return [(a[0], b[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]) if abs(b[1] - a[1]) >= lim and min(a[1], b[1]) < 0.8]


medidas = {}
for chave in CHAVES:
    d = info[chave]
    ant, mud, lum = None, [], []
    for i in range(len(d['ts'])):
        a = np.asarray(Image.open(quadro(chave, i)).convert('RGB')).astype(np.int16)
        lum.append(luminancia(a))
        mud.append(0.0 if ant is None else float((np.abs(a - ant).max(axis=2) > 16).mean()))
        ant = a
    fim = next(i for i, t in enumerate(d['ts']) if t >= d['duracao'])
    parados, ini = [], None
    for i in range(1, fim + 1):
        p = mud[i] < PARADO and i < fim
        if p and ini is None:
            ini = i
        if not p and ini is not None:
            if i - ini >= 2:
                parados.append([round(d['ts'][ini - 1], 3), round(d['ts'][i - 1], 3)])
            ini = None
    tr = transicoes(lum[: fim + 1])
    por_segundo = max([sum(1 for a, _, _ in tr if j <= a < j + QPS) for j in range(fim + 1)] or [0])
    medidas[chave] = {
        'mud': mud, 'lum': lum, 'parados': parados, 'parado_total': round(sum(b - a for a, b in parados), 3),
        'transicoes': [[round(d['ts'][a], 3), round(d['ts'][b], 3), round(dl, 3)] for a, b, dl in tr],
        'lampejos_por_segundo_max': por_segundo // 2,
        'maior_salto_de_luminancia': round(max(abs(b - a) for a, b in zip(lum[:fim], lum[1 : fim + 1])), 3),
        'pico_mud': round(max(mud[: fim + 1]), 3),
    }

# números do motor: o nome em cada variante e tela
script = '''
import { criarPlano, estado, camera } from '%s';
import { temposDe } from '%s';
import { MARCA } from '%s';
const entrada = JSON.parse(process.argv[1]);
const out = {};
for (const [chave, { versao, tempos, medidas }] of Object.entries(entrada)) {
  const T = temposDe(versao, tempos);
  const P = criarPlano(T, medidas);
  const G = P.G;
  const quando = (x) => { for (let t = T.nome[0]; t <= T.nome[1] + 1e-9; t += 1 / 1200) if (estado(P, t).nome > x) return t; return null; };
  let pico = 0, tPico = 0;
  for (let t = T.recuo2[0]; t < T.recuo2[1]; t += 1 / 1200) {
    const v = Math.log(camera(T, G, t).k / camera(T, G, t + 1 / 1200).k);
    if (v > pico) { pico = v; tPico = t; }
  }
  const tM = quando(MARCA.caixasLetras[0][0]);
  const tA = quando(MARCA.caixasLetras[3][2]);
  out[chave] = {
    T, pico_recuo2: tPico, m: tM,
    zoom_restante_no_m: Math.log(camera(T, G, tM).k / G.k1) / Math.log(G.k2 / G.k1),
    oi_quadros: (quando(311.43) - tM) * 60, on_quadros: (quando(375.31) - quando(311.43)) * 60,
    haste_px: camera(T, G, tM).k * (MARCA.caixasLetras[0][3] - MARCA.caixasLetras[0][1]),
    nome_inteiro: tA, climax_parado: T.pausa[1] - tA,
  };
}
console.log(JSON.stringify(out));
''' % tuple(os.path.join(site, 'frontend/src/intro', f) for f in ('motor.js', 'cenas.js', 'marca.js'))
entrada = {k: {'versao': info[k]['versao'], 'tempos': info[k]['tempos'], 'medidas': info[k]['medidas']} for k in CHAVES}
motor = json.loads(subprocess.run(['node', '--input-type=module', '-e', script, json.dumps(entrada)],
                                  check=True, capture_output=True, text=True).stdout)
resultado = {k: {'duracao': info[k]['duracao'], **motor[k], **{c: v for c, v in medidas[k].items() if c not in ('mud', 'lum')}} for k in CHAVES}
json.dump(resultado, open(os.path.join(saida, 'ritmo.json'), 'w'), ensure_ascii=False, indent=1)

print('%-28s %5s | %-30s | %5s | %-24s | %s' % ('variante', 'dur.', 'quase parado (s)', 'total', 'nome: M · zoom · OI · fim', 'lampejos/s · maior ΔL'))
for k in CHAVES:
    r = resultado[k]
    print('%-28s %5.2f | %-30s | %5.2f | %5.3f %3.0f%% %4.1fq %5.3f | %d · %.3f' % (
        k, r['duracao'], ' '.join('%.2f–%.2f' % tuple(p) for p in r['parados']), r['parado_total'],
        r['m'], 100 * r['zoom_restante_no_m'], r['oi_quadros'], r['nome_inteiro'], r['lampejos_por_segundo_max'], r['maior_salto_de_luminancia']))

# ---------- pranchas ----------
v = lambda x, c=2: ('%.*f' % (c, x)).replace('.', ',')  # noqa: E731
FUNDO, TEXTO, FRACO, GRADE = '#0a1a3f', '#e8efff', '#9fb0d0', 'rgba(255,255,255,.08)'
COR = {'desktop': '#338ced', 'celular': '#e76624'}  # validadas no fundo #0a1a3f (dataviz/validate_palette.js)
TRILHA = '#9fc2ff'
css = '''body{margin:0;background:%s;color:%s;font:13px/1.45 "DejaVu Sans Mono",monospace}
.pr{padding:28px 32px;display:inline-block} h1{font:600 15px/1.2 "DejaVu Sans Mono",monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:#9fc2ff}
h2{font:600 13px/1.2 "DejaVu Sans Mono",monospace;margin:22px 0 8px;color:%s} .sub{color:%s;margin:0 0 14px;max-width:1240px}
table{border-collapse:separate;border-spacing:8px 6px;margin-left:-8px} td{vertical-align:top;color:%s;font-size:11px} td b{color:%s}
img{display:block;border-radius:3px;outline:1px solid rgba(255,255,255,.12)}''' % (FUNDO, TEXTO, TEXTO, FRACO, FRACO, TEXTO)
NOMES = {'corte': 'corte', 'recuo': 'recuo', 'pupila': 'pupila', 'brilho': 'brilho', 'recuo2': 'recuo 2', 'nome': 'nome',
         'pausa': 'clímax parado', 'pouso': 'pouso', 'abre': 'abertura', 'expande': 'cobre a tela'}


def prancha(arquivo, corpo, largura=1700):
    caminho = os.path.join(saida, arquivo + '.html')
    open(caminho, 'w').write('<!doctype html><meta charset="utf-8"><style>%s</style><div class="pr" id="pr">%s</div>' % (css, corpo))
    png = os.path.join(saida, arquivo + '.png')
    subprocess.run(['node', '-e', '''
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: %d, height: 900 }, deviceScaleFactor: 2 });
await p.goto('file://%s'); await (await p.$('#pr')).screenshot({ path: '%s' }); await b.close(); })();''' % (largura, caminho, png)], check=True)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', png, '-c:v', 'libwebp', '-quality', '86',
                    os.path.join(saida, arquivo + '.webp')], check=True)


# 07-ritmo: trilhas e movimento por quadro, na mesma escala de tempo para as duas versões
PX_S, ESQ, PLOT_H, Y_MAX = 300, 110, 120, 0.20
largura_svg = ESQ + int(5.0 * PX_S) + 40


def bloco(versao):
    T = resultado['%s-desktop' % versao]['T']
    dur = info['%s-desktop' % versao]['duracao']
    x = lambda t: ESQ + t * PX_S  # noqa: E731
    linhas = [k for k in NOMES if k in T]
    g, y = [], 8
    for k in linhas:
        g.append('<text x="%d" y="%d" fill="%s" font-size="11" text-anchor="end">%s</text>' % (ESQ - 10, y + 9, FRACO, NOMES[k]))
        g.append('<rect x="%d" y="%d" width="%.1f" height="8" fill="rgba(255,255,255,.05)" rx="2"/>' % (ESQ, y + 1, dur * PX_S))
        a, b = T[k]
        g.append('<rect x="%.1f" y="%d" width="%.1f" height="8" fill="%s" rx="2"/>' % (x(a), y + 1, (b - a) * PX_S, TRILHA))
        if k == 'nome' and versao == 'compacta':
            a0, b0 = resultado['compacta-storyboard-desktop']['T']['nome']
            g.append('<rect x="%.1f" y="%d" width="%.1f" height="12" fill="none" stroke="%s" stroke-dasharray="3 3" rx="2"/>' % (x(a0), y - 1, (b0 - a0) * PX_S, TEXTO))
        y += 16
    topo = y + 14
    # faixas quase paradas (desktop) atrás do gráfico
    for a, b in resultado['%s-desktop' % versao]['parados']:
        g.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="rgba(255,255,255,.07)"/>' % (x(a), topo, (b - a) * PX_S, PLOT_H))
    for yv in (0, 0.05, 0.10, 0.15, 0.20):
        yy = topo + PLOT_H - yv / Y_MAX * PLOT_H
        g.append('<line x1="%d" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s"/>' % (ESQ, x(5.0), yy, yy, GRADE))
        g.append('<text x="%d" y="%.1f" fill="%s" font-size="10" text-anchor="end">%d%%</text>' % (ESQ - 10, yy + 3, FRACO, round(100 * yv)))
    for tela in TELAS:
        ch = '%s-%s' % (versao, tela)
        ts, mud = info[ch]['ts'], medidas[ch]['mud']
        pts = ' '.join('%.1f,%.1f' % (x(t), topo + PLOT_H - min(m, Y_MAX) / Y_MAX * PLOT_H) for t, m in zip(ts, mud) if t <= dur and t > 0)
        g.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (pts, COR[tela]))
        # rótulo direto no pico de cada linha: o do desktop à direita, o do celular à esquerda
        i = max(range(len(mud)), key=lambda j: mud[j] if ts[j] <= dur else -1)
        yy = topo + PLOT_H - min(mud[i], Y_MAX) / Y_MAX * PLOT_H
        lado = (x(ts[i]) + 8, 'start') if tela == 'desktop' else (x(ts[i]) - 8, 'end')
        g.append('<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="%s">%s %s%%</text>' % (lado[0], yy + 4, TEXTO, lado[1], tela, v(100 * mud[i], 0)))
    base = topo + PLOT_H
    for t10 in range(0, 51, 5):
        t = t10 / 10
        g.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s"/>' % (x(t), x(t), base, base + 4, FRACO))
        g.append('<text x="%.1f" y="%d" fill="%s" font-size="10" text-anchor="middle">%s</text>' % (x(t), base + 16, FRACO, v(t, 1)))
    g.append('<line x1="%.1f" x2="%.1f" y1="8" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x(dur), x(dur), base, TEXTO))
    g.append('<text x="%.1f" y="%d" fill="%s" font-size="11">fim, %s s</text>' % (x(dur) + 6, base - 4, TEXTO, v(dur)))
    return '<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono">%s</svg>' % (largura_svg, base + 24, ''.join(g))


legenda = ('<p class="sub"><span style="display:inline-block;width:18px;height:8px;background:%s;border-radius:2px"></span> trilha &nbsp; '
           '<span style="display:inline-block;width:18px;height:10px;border:1px dashed %s;border-radius:2px"></span> o nome no storyboard &nbsp; '
           '<span style="display:inline-block;width:18px;height:2px;background:%s;vertical-align:middle"></span> desktop 1440×900 &nbsp; '
           '<span style="display:inline-block;width:18px;height:2px;background:%s;vertical-align:middle"></span> celular 390×844 &nbsp; '
           '<span style="display:inline-block;width:18px;height:10px;background:rgba(255,255,255,.14)"></span> tela quase parada (desktop)</p>') % (TRILHA, TEXTO, COR['desktop'], COR['celular'])
rc, re_ = resultado['compacta-desktop'], resultado['expressiva-desktop']
prancha('07-ritmo', '''<h1>07 · Ritmo · compacta × expressiva</h1>
<p class="sub">Em cima, as trilhas da linha do tempo; embaixo, a fração de pixels que muda de um quadro para o outro, a 60 quadros/s (o movimento que se vê).
Quase parado: menos de 0,1%% dos pixels mudando. A mesma escala de tempo nas duas versões.</p>%s
<h2>compacta · %s s · quase parada %s s</h2>%s
<h2>expressiva · %s s · quase parada %s s</h2>%s''' % (legenda, v(rc['duracao']), v(rc['parado_total']), bloco('compacta'),
                                                      v(re_['duracao']), v(re_['parado_total']), bloco('expressiva')), largura=largura_svg + 80)

# 07-transicoes: um quadro em cada começo e fim de trilha da compacta
T = resultado['compacta-desktop']['T']
pontos = {}
for k in NOMES:
    if k in T:
        pontos.setdefault(round(T[k][0], 3), []).append('%s começa' % NOMES[k])
        pontos.setdefault(round(T[k][1], 3), []).append('%s termina' % NOMES[k])
pontos = sorted(pontos.items())
corpo = ''
for tela, altura in (('desktop', 120), ('celular', 210)):
    ch = 'compacta-%s' % tela
    ts = info[ch]['ts']
    largura = max(150, round(altura * info[ch]['width'] / info[ch]['height']))  # colunas iguais
    celulas = []
    for t, eventos in pontos:
        i = min(range(len(ts)), key=lambda j: abs(ts[j] - t))
        celulas.append('<td style="width:%dpx"><img src="%s" style="height:%dpx"><b>%s s</b><br>%s</td>' % (largura, quadro(ch, i), altura, v(t), '<br>'.join(eventos)))
    por_linha = 8
    linhas = ''.join('<tr>%s</tr>' % ''.join(celulas[j:j + por_linha]) for j in range(0, len(celulas), por_linha))
    corpo += '<h2>%s</h2><table>%s</table>' % ('desktop 1440×900' if tela == 'desktop' else 'celular 390×844', linhas)
prancha('07-transicoes', '''<h1>07 · Pontos de transição · compacta</h1>
<p class="sub">Um quadro em cada começo e fim de trilha da linha do tempo final (etapa 07), do laboratório.</p>%s''' % corpo, largura=1700)

# 07-nome: storyboard × etapa 07, nos mesmos instantes, recortado em volta do olho e do nome
corpo = ''
for tela, altura in (('desktop', 150), ('celular', 150)):
    chaves = {'storyboard (etapa 03)': 'compacta-storyboard-%s' % tela, 'etapa 07': 'compacta-%s' % tela}
    ts = info['compacta-%s' % tela]['ts']
    idx = [i for i, t in enumerate(ts) if 1.5 - 1e-9 <= t <= 1.8 + 1e-9][::2]
    dpr = info['compacta-%s' % tela]['dpr']
    caixa = None
    for ch in chaves.values():  # a menor caixa que contém o branco de todos os quadros
        for i in idx:
            a = np.asarray(Image.open(quadro(ch, i)).convert('RGB'))[..., 0] > 128
            a[int(a.shape[0] * 0.9):, int(a.shape[1] * 0.6):] = False  # sem o botão "Pular introdução"
            ys, xs = np.nonzero(a)
            if len(xs):
                c = [xs.min(), ys.min(), xs.max(), ys.max()]
                caixa = c if caixa is None else [min(caixa[0], c[0]), min(caixa[1], c[1]), max(caixa[2], c[2]), max(caixa[3], c[3])]
    m = 8 * dpr
    caixa = [max(0, caixa[0] - m), max(0, caixa[1] - m), caixa[2] + m, caixa[3] + m]
    pasta = os.path.join(saida, 'nome-%s' % tela)
    os.makedirs(pasta, exist_ok=True)
    linhas = ''
    for rotulo, ch in chaves.items():
        cel = '<td style="vertical-align:middle;white-space:nowrap"><b>%s</b></td>' % rotulo
        for i in idx:
            arq = os.path.join(pasta, '%s-%04d.png' % (rotulo[:5], i))
            Image.open(quadro(ch, i)).crop(caixa).save(arq)
            cel += '<td><img src="%s" style="height:%dpx">%s</td>' % (arq, altura, v(ts[i], 3))
        linhas += '<tr>%s</tr>' % cel
    corpo += '<h2>%s</h2><table>%s</table>' % ('desktop 1440×900' if tela == 'desktop' else 'celular 390×844', linhas)
rs, r7 = resultado['compacta-storyboard-desktop'], resultado['compacta-desktop']
prancha('07-nome', '''<h1>07 · O nome · storyboard × etapa 07</h1>
<p class="sub">Compacta, a cada 2 quadros (1/30 s), de 1,5 a 1,8 s, nos mesmos instantes. No storyboard, a frente chega ao M em %s s, com %s%% do zoom do segundo recuo por fazer,
e a primeira haste do M fica sozinha ao lado do olho por %s quadros. Na etapa 07, chega em %s s (%s%% por fazer, logo depois do pico de velocidade do recuo) e a haste passa em %s quadros.
O nome termina inteiro em %s s e o clímax fica parado %s s (vídeos 07-nome-*.mp4, até 2,4 s).</p>%s''' % (
    v(rs['m'], 3), v(100 * rs['zoom_restante_no_m'], 0), v(rs['oi_quadros'], 1), v(r7['m'], 3), v(100 * r7['zoom_restante_no_m'], 0),
    v(r7['oi_quadros'], 1), v(r7['nome_inteiro'], 3), v(r7['climax_parado'], 2), corpo), largura=2500)

# ---------- vídeos ----------
FONTE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 22)


def video(arquivo, paineis, qps_saida, escala):
    """paineis: [(rótulo, chave, índices)] lado a lado; cada índice é um quadro de 1/60 s."""
    tmp = os.path.join(saida, 'tmp-' + arquivo)
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    n = max(len(ix) for _, _, ix in paineis)
    for j in range(n):
        ims = []
        for rotulo, ch, ix in paineis:
            i = ix[min(j, len(ix) - 1)]
            im = Image.open(quadro(ch, i)).convert('RGB')
            im = im.resize((int(im.width * escala) // 2 * 2, int(im.height * escala) // 2 * 2), Image.LANCZOS)
            ims.append((rotulo, ch, i, im))
        w = sum(im.width for *_, im in ims) + 16 * (len(ims) + 1)
        h = ims[0][3].height + 64
        tela = Image.new('RGB', (w // 2 * 2, h // 2 * 2), FUNDO)
        d = ImageDraw.Draw(tela)
        x = 16
        for rotulo, ch, i, im in ims:
            t = info[ch]['ts'][i]
            d.text((x, 16), '%s   t = %s s' % (rotulo, v(t, 2)), fill=TEXTO, font=FONTE)
            tela.paste(im, (x, 52))
            x += im.width + 16
        tela.save(os.path.join(tmp, '%04d.jpg' % j), quality=92)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(qps_saida), '-i', os.path.join(tmp, '%04d.jpg'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart',
                    os.path.join(saida, arquivo)], check=True)
    shutil.rmtree(tmp)


for tela, escala in (('desktop', 0.5), ('celular', 0.5)):
    pa = [('compacta · %s s' % v(info['compacta-%s' % tela]['duracao']), 'compacta-%s' % tela, list(range(len(info['compacta-%s' % tela]['ts'])))),
          ('expressiva · %s s' % v(info['expressiva-%s' % tela]['duracao']), 'expressiva-%s' % tela, list(range(len(info['expressiva-%s' % tela]['ts']))))]
    video('07-compacta-x-expressiva-%s.mp4' % tela, pa, 60, escala)
    ix = [i for i, t in enumerate(info['compacta-%s' % tela]['ts']) if 1.3 - 1e-9 <= t <= 2.4 + 1e-9]
    video('07-nome-%s.mp4' % tela, [('storyboard', 'compacta-storyboard-%s' % tela, ix), ('etapa 07', 'compacta-%s' % tela, ix)], 15, escala)
print('ok:', saida)
