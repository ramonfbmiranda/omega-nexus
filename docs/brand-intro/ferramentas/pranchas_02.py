# Gera as pranchas da etapa 02 (HTML) a partir de ../vetor-provisorio. Uso: python pranchas_02.py && node tirar_pranchas.cjs
# Saída: prancha_A.html (anatomia), prancha_B.html (proporções), prancha_C.html (enquadramentos) na pasta atual.
import json, re, sys, numpy as np
import os
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vetor-provisorio') + '/'
AZUL = '#0066FF'; ROSA = '#ff2d8a'; FUNDO = '#0a1a3f'
cons = open(V+'construcao-olho-logo.svg').read(); logo = open(V+'omega-tech.svg').read(); avulso = open(V+'olho.svg').read()
med = json.load(open(V+'medidas.json'))
def corpo(svg): return re.search(r'</desc>\n(.*)</svg>', svg, re.S).group(1)
import itertools
_n = itertools.count()
def svg(svgtxt, vb, w, h, extra='', cor='#fff', par='xMidYMid meet', fundo=None):
    k = next(_n); svgtxt = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}-{k}"', svgtxt); svgtxt = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}-{k})', svgtxt)
    bg = f'<rect x="-5000" y="-5000" width="20000" height="20000" fill="{fundo}"/>' if fundo else ''
    return f'<svg viewBox="{vb}" width="{w}" height="{h}" preserveAspectRatio="{par}" style="display:block;color:{cor}" fill="currentColor">{bg}{corpo(svgtxt)}{extra}</svg>'
fp = {k: tuple(map(float, re.search(rf'id="f-{k}" cx="([^"]+)" cy="([^"]+)"', cons).groups())) for k in ['pupila', 'brilho', 'entalhe', 'fenda']}
CSS = f'''<style>body{{margin:0;background:{FUNDO};color:#e8efff;font:13px/1.45 ui-monospace,"JetBrains Mono",monospace}}
.pr{{padding:28px 32px;width:1536px}} h1{{font:600 15px/1.2 ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;margin:0 0 18px;color:#9fc2ff}}
.row{{display:flex;gap:24px;align-items:flex-start}} .cap{{color:#9fb0d0;margin-top:8px;max-width:100%}} .pn{{position:relative;background:{AZUL};border-radius:6px;overflow:hidden}}
.lb{{position:absolute;color:#fff;font-size:12px;white-space:nowrap;background:rgba(10,26,63,.88);padding:2px 7px;border-radius:4px}} .lb b{{color:#ffd1e6;font-weight:600}}
.dot{{position:absolute;width:7px;height:7px;border-radius:50%;background:{ROSA};transform:translate(-50%,-50%);box-shadow:0 0 0 2px #fff}} .k{{color:#ffd1e6}}</style>'''
# ---------------- prancha A: anatomia + dois olhos
W, H = 243.01, 180; esc = 3.4; pad = 60
pw, ph = int(W*esc+2*pad), int(H*esc+2*pad)
def P(x, y): return (pad + x*esc, pad + y*esc)
labels = [
  ('pálpebra superior', 70, 8, 'lb'), ('pálpebra inferior', 70, 168, 'lb'),
  ('pupila: elipse 32,5 × 30,2 (8% mais larga)', 84, 124, 'lb'), ('brilho: círculo r 19,7 (0,61 rx), centro a 31°', 132, 34, 'lb'),
  ('fenda <b>46,6°</b>', 2, 104, 'lb'), ('entalhe <b>31,4°</b> / <b>37,9°</b>', 186, 112, 'lb'), ('abertura (construção, não é marca)', 52, 60, 'lb')]
html_lbl = ''.join(f'<div class="lb" style="left:{P(x,y)[0]:.0f}px;top:{P(x,y)[1]:.0f}px">{t}</div>' for t, x, y, _ in labels)
html_dot = ''.join(f'<div class="dot" style="left:{P(*fp[k])[0]:.0f}px;top:{P(*fp[k])[1]:.0f}px"></div><div class="lb" style="left:{P(*fp[k])[0]+8:.0f}px;top:{P(*fp[k])[1]+4:.0f}px"><span class=k>F-{k}</span></div>' for k in fp)
anat = f'<div class="pn" style="width:{pw}px;height:{ph}px"><div style="position:absolute;left:{pad}px;top:{pad}px">{svg(cons, f"0 0 {W} {H}", int(W*esc), int(H*esc))}</div>{html_lbl}{html_dot}</div>'
# dois olhos normalizados na mesma caixa (contornos)
aw, ah = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', avulso).groups())
olho_logo = re.search(r'<g id="olho">(.*?)</g>', logo, re.S).group(1)
s2 = 1.55; bw, bh = int(W*s2), int(H*s2)
dois = (f'<div class="pn" style="width:{bw+40}px;height:{bh+40}px;background:#0b2a66"><svg viewBox="0 0 {W} {H}" width="{bw}" height="{bh}" style="position:absolute;left:20px;top:20px;overflow:visible">'
        f'<g transform="scale({W/aw} {H/ah})" fill="{ROSA}" fill-opacity=".55">{corpo(avulso)}</g>'
        f'<g fill="#fff" fill-opacity=".55">{olho_logo}</g></svg></div>'
        f'<div class="cap" style="width:{bw+40}px"><span style="color:#fff">■ olho do logo</span> × <span style="color:{ROSA}">■ olho avulso</span> (mesma caixa). IoU 0,90: no logo a pupila é menor e mais alta, o brilho é maior, a fenda é mais inclinada (46,6° × 42,2°) e o entalhe muda (31,4°/37,9° × 34,9°/36,1°).</div>')
pA = f'<div class="pr"><h1>02 · Anatomia do olho do logo (vetor provisório)</h1><div class="row"><div>{anat}<div class="cap">Unidades: px do PNG original do logo (olho = 243 × 180). Pontos rosa: focos de câmera. Linha rosa: abertura derivada (máscara), fechada na boca da fenda.</div></div><div><h1 style="margin-top:4px">Os dois olhos oficiais</h1>{dois}</div></div></div>'
# ---------------- prancha B: logo e proporções
LW, LH = 1023.27, 219.61; e3 = 1.32; pd = 70
lw, lh = int(LW*e3+2*pd), int(LH*e3+2*pd+30)
lg = med['logo']; ox, oy = lg['caixa_px'][:2]; Hm = lg['altura_mega']
mc = [[b[0]-ox, b[1]-oy, b[2]-ox, b[3]-oy] for b in lg['mega_caixas']]; tc = [[b[0]-ox, b[1]-oy, b[2]-ox, b[3]-oy] for b in lg['tech_caixas']]
top_m, base_m = np.mean([b[1] for b in mc]), np.mean([b[3] for b in mc]); top_t, base_t = np.mean([b[1] for b in tc]), np.mean([b[3] for b in tc])
def Y(y): return pd + y*e3
def X(x): return pd + x*e3
guias = ''.join(f'<div style="position:absolute;left:0;right:0;top:{Y(y):.1f}px;border-top:1px dashed rgba(255,209,230,.8)"></div><div class="lb" style="right:8px;top:{Y(y)-16:.0f}px">{t}</div>'
               for y, t in [(0, 'topo do olho (+12,7% H acima de MEGA)'), (top_m, 'topo de MEGA'), (base_m, 'base de MEGA · H = 130'), (180, 'base do olho (25,6% H abaixo)'), (top_t, ''), (base_t, 'TECH: altura 30,3% H, vão 25,4% H')])
vert = ''.join(f'<div style="position:absolute;top:0;bottom:0;left:{X(x):.1f}px;border-left:1px dashed rgba(255,209,230,.6)"></div>' for x in [243.01, mc[0][0], tc[0][0], tc[3][2]])
vaos = [round(mc[0][0]-243.01, 1)] + [round(mc[i+1][0]-mc[i][2], 1) for i in range(3)]
pB = (f'<div class="pr"><h1>02 · [olho]MEGA + TECH: proporções medidas (vetor provisório)</h1><div class="pn" style="width:{lw}px;height:{lh}px">'
      f'<div style="position:absolute;left:{pd}px;top:{pd}px">{svg(logo, f"0 0 {LW} {LH}", int(LW*e3), int(LH*e3))}</div>{guias}{vert}</div>'
      f'<div class="cap">Medidas em unidades do PNG (H = altura de MEGA = 130,1). Olho = 1,384 H de altura, centro 8,4 abaixo do centro de MEGA. '
      f'Vãos olho→M, M→E, E→G, G→A = {", ".join(str(v).replace(".", ",") for v in vaos)} (o E→G é pequeno porque as pontas do E são chanfradas). '
      f'TECH começa sob o M (x {tc[0][0]:.0f}) e termina sob o A (x {tc[3][2]:.0f}); letras com espaçamento largo (vãos ≈ 92–96). '
      f'Ângulos das letras: M ±40°, E ±63° (pontas), A ±60°, G com cantos arredondados à esquerda.</div></div>')
# ---------------- prancha C: enquadramentos em escala extrema
def janela(cx, cy, k, ar, dx=0, dy=0):
    w = W/k; h = w/ar; return f'{cx - w/2 + dx*w:.3f} {cy - h/2 + dy*h:.3f} {w:.3f} {h:.3f}'
quadros = [('F-fenda', fp['fenda'], 3.2, -0.05, 0.05), ('F-entalhe', fp['entalhe'], 3.2, -0.15, 0), ('F-pupila + brilho', ((fp['pupila'][0]+fp['brilho'][0])/2, (fp['pupila'][1]+fp['brilho'][1])/2), 2.6, 0, 0)]
cel = ''
for nome, (cx, cy), k, dx, dy in quadros:
    a = f'<div class="pn" style="width:448px;height:252px">{svg(cons.replace(ROSA, "transparent").replace("#ff2d8a", "transparent"), janela(cx, cy, k, 16/9, dx, dy), 448, 252, par="xMidYMid slice")}</div>'
    b = f'<div class="pn" style="width:142px;height:252px">{svg(cons.replace("#ff2d8a", "transparent"), janela(cx, cy, k*1.9, 9/16, dx, dy), 142, 252, par="xMidYMid slice")}</div>'
    cel += f'<div><div class="row" style="gap:10px">{a}{b}</div><div class="cap">{nome}: olho ≈ {k:.1f}× a largura da tela (desktop) · ≈ {k*1.9:.1f}× (celular)</div></div>'
# suavidade a 14x: borda externa da pálpebra superior e borda interna da inferior
suav = ''
for nome, (cx, cy) in [('borda externa superior', (120, 2)), ('borda interna inferior', (126, 145)), ('X do entalhe', fp['entalhe'])]:
    suav += f'<div><div class="pn" style="width:448px;height:180px">{svg(cons.replace("#ff2d8a", "transparent"), janela(cx, cy, 14, 448/180), 448, 180, par="xMidYMid slice")}</div><div class="cap">{nome} a ~14×</div></div>'
pC = f'<div class="pr"><h1>02 · Enquadramentos candidatos para a escala extrema (D2 · K1)</h1><div class="row" style="flex-wrap:wrap;gap:22px">{cel}</div><h1 style="margin-top:26px">Checagem de suavidade do vetor (escala ~14×)</h1><div class="row" style="gap:22px">{suav}</div></div>'
for nome, corpo_ in [('A', pA), ('B', pB), ('C', pC)]:
    open(f'prancha_{nome}.html', 'w').write(f'<!doctype html><meta charset="utf-8">{CSS}{corpo_}')
print('ok')
