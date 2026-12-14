"""Vetorização PROVISÓRIA da marca Omega Tech a partir dos PNG originais do omega-site.

Uso (a partir desta pasta):
    python vetorizar_marca.py <pasta-do-omega-site> <pasta-de-saida>

Gera em <pasta-de-saida>:
    olho.svg                  olho avulso (de marca/originais/olho-fundo-azul.png)
    omega-tech.svg            logo [olho]MEGA + TECH (de marca/originais/logo-fundo-azul.png)
    construcao-olho-logo.svg  olho do logo em partes animáveis + abertura derivada + pontos focais
    medidas.json              cantos, ângulos e proporções medidos
e imprime as métricas de fidelidade quando chamado com --validar (precisa de node + playwright).

Método: contorno subpixel (canal R, nível 0,5) -> cantos (mudança de direção) refinados pela
interseção das tangentes -> trechos retos viram retas, os demais viram Béziers cúbicas
(Schneider, tolerância em px do PNG). A pupila é ajustada como elipse e o brilho como círculo.
Nada é redesenhado: os únicos ajustes são (a) unir no mesmo ponto as duas pálpebras no X do
entalhe, que no PNG se tocam, e (b) arredondar para 2 casas.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from skimage import measure
from skimage.measure import CircleModel

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bezier import bez, fit  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- leitura e contornos
def cobertura(png):
    im = np.asarray(Image.open(png).convert('RGB')).astype(float)
    fundo = np.median(im[:40, :40, 0])
    return np.clip((im[..., 0] - fundo) / (255 - fundo), 0, 1)


def reamostrar(c, passo=1.0):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    t = np.arange(0, d[-1], passo)
    return np.c_[np.interp(t, d, c[:, 1]), np.interp(t, d, c[:, 0])]  # x, y


def cantos(P, limiar, w, vao):
    n = len(P)
    v1 = P - np.roll(P, w, 0)
    v2 = np.roll(P, -w, 0) - P
    ang = np.degrees(np.arctan2(v1[:, 0] * v2[:, 1] - v1[:, 1] * v2[:, 0], (v1 * v2).sum(1)))
    escolhidos = []
    for i in np.argsort(-abs(ang)):
        if abs(ang[i]) < limiar:
            break
        if all(min(abs(i - j), n - abs(i - j)) > vao for j in escolhidos):
            escolhidos.append(i)
    return sorted(escolhidos)


def reta_svd(S):
    c = S.mean(0)
    _, _, vt = np.linalg.svd(S - c)
    return c, vt[0]


def refinar_canto(P, i, w=8, g=2):
    n = len(P)
    A = P[[(i - k) % n for k in range(g, g + w)]]
    B = P[[(i + k) % n for k in range(g, g + w)]]
    (ca, da), (cb, db) = reta_svd(A), reta_svd(B)
    try:
        s = np.linalg.solve(np.array([da, -db]).T, cb - ca)
        q = ca + s[0] * da
        return q if np.hypot(*(q - P[i])) < 4 else P[i]
    except np.linalg.LinAlgError:
        return P[i]


def erro_reta(S):
    p, q = S[0], S[-1]
    d = (q - p) / np.hypot(*(q - p))
    return abs((S - p) @ np.array([-d[1], d[0]])).max()


def tangente(A):
    _, d = reta_svd(A)
    return d if d @ (A[-1] - A[0]) > 0 else -d


def vetorizar(cov, caixa, tol=0.5, w=4, limiar=45, vao=8, sigma=1.2, reta=0.6, minimo=20):
    """Devolve as peças (contornos) dentro de caixa=(x0,y0,x1,y1), em coordenadas do PNG."""
    x0, y0, x1, y1 = caixa
    sub = np.pad(cov[y0:y1, x0:x1], 2)
    pecas = []
    for c in measure.find_contours(sub, 0.5):
        P = reamostrar(c) + [x0 - 2, y0 - 2]
        if len(P) < minimo:
            continue
        if np.hypot(*(P[0] - P[-1])) < 2:
            P = P[:-1]
        n = len(P)
        idx = cantos(P, limiar, w, vao)
        caixa_p = [P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()]
        if not idx:
            Q = np.c_[gaussian_filter1d(P[:, 0], sigma, mode='wrap'), gaussian_filter1d(P[:, 1], sigma, mode='wrap')]
            Q = np.r_[Q, Q[:1]]
            k = 8
            segs = [('C', [b.tolist() for b in fit(Q, tangente(Q[:k]), -tangente(Q[-k:]), tol)])]
            pecas.append({'segs': segs, 'cantos': [], 'caixa': caixa_p})
            continue
        cps = {i: refinar_canto(P, i, 8, max(2, w // 2)) for i in idx}
        segs = []
        for k, i in enumerate(idx):
            j = idx[(k + 1) % len(idx)]
            ids = list(range(i, j + 1)) if j > i else list(range(i, n)) + list(range(0, j + 1))
            R = P[ids][3:-3]
            if len(R) > 6:
                R = np.c_[gaussian_filter1d(R[:, 0], sigma, mode='nearest'), gaussian_filter1d(R[:, 1], sigma, mode='nearest')]
            S = np.r_[[cps[i]], R, [cps[j]]]
            if len(S) < 6 or erro_reta(S) < reta:
                segs.append(('L', [S[0].tolist(), S[-1].tolist()]))
            else:
                kk = min(10, len(S) // 3)
                segs.append(('C', [b.tolist() for b in fit(S, tangente(S[:kk]), -tangente(S[-kk:]), tol)]))
        pecas.append({'segs': segs, 'cantos': [cps[i].tolist() for i in idx], 'caixa': caixa_p})
    return pecas


# ---------------------------------------------------------------- pupila: elipse + círculo
def elipse_fitzgibbon(S):
    x, y = S[:, 0], S[:, 1]
    mx, my = x.mean(), y.mean()
    s = max(x.std(), y.std())
    x, y = (x - mx) / s, (y - my) / s
    D1 = np.c_[x * x, x * y, y * y]
    D2 = np.c_[x, y, np.ones_like(x)]
    S1, S2, S3 = D1.T @ D1, D1.T @ D2, D2.T @ D2
    T = -np.linalg.inv(S3) @ S2.T
    M = S1 + S2 @ T
    M = np.array([M[2] / 2, -M[1], M[0] / 2])
    _, v = np.linalg.eig(M)
    v = np.real(v)
    a1 = v[:, np.argmax(4 * v[0] * v[2] - v[1] ** 2 > 0)]
    A, B, C, D, E, F = np.r_[a1, T @ a1]
    A, B, C, D, E, F = (A / s ** 2, B / s ** 2, C / s ** 2,
                        D / s - 2 * A * mx / s ** 2 - B * my / s ** 2,
                        E / s - 2 * C * my / s ** 2 - B * mx / s ** 2,
                        F + (A * mx ** 2 + B * mx * my + C * my ** 2) / s ** 2 - (D * mx + E * my) / s)
    den = B * B - 4 * A * C
    x0, y0 = (2 * C * D - B * E) / den, (2 * A * E - B * D) / den
    num = 2 * (A * E * E + C * D * D - B * D * E + den * F)
    r = np.sqrt((A - C) ** 2 + B * B)
    a = -np.sqrt(num * (A + C + r)) / den
    b = -np.sqrt(num * (A + C - r)) / den
    th = np.degrees(0.5 * np.arctan2(-B, C - A))
    # devolve (cx, cy, rx, ry, rot) com rx no eixo ~horizontal
    return x0, y0, b, a, th + 90


def ajustar_pupila(cov, caixa, cantos_pupila):
    x0, y0, x1, y1 = caixa
    c = max(measure.find_contours(cov[y0:y1, x0:x1], 0.5), key=len)
    P = np.c_[c[:, 1] + x0, c[:, 0] + y0]
    B1, B2 = map(np.array, cantos_pupila)
    i1, i2 = np.argmin(np.hypot(*(P - B1).T)), np.argmin(np.hypot(*(P - B2).T))
    a, b = sorted((i1, i2))
    A, Bv = P[a:b + 1], np.r_[P[b:], P[:a + 1]]
    arco_m, arco_e = (A, Bv) if len(A) < len(Bv) else (Bv, A)
    ex, ey, rx, ry, rot = elipse_fitzgibbon(arco_e[3:-3])
    rot = ((rot + 90) % 180) - 90
    cm = CircleModel.from_estimate(arco_m[3:-3])
    (bx, by), br = cm.center, cm.radius
    t = np.radians(rot)
    u = np.linspace(0, 2 * np.pi, 200000)
    E = np.array([ex + rx * np.cos(u) * np.cos(t) - ry * np.sin(u) * np.sin(t),
                  ey + rx * np.cos(u) * np.sin(t) + ry * np.sin(u) * np.cos(t)])
    f = np.hypot(E[0] - bx, E[1] - by) - br
    X = sorted([E[:, i].tolist() for i in np.where(np.diff(np.sign(f)) != 0)[0]], key=lambda p: -p[1])
    return {'elipse': [ex, ey, rx, ry, rot], 'brilho': [bx, by, br], 'intersecoes': X}


# ---------------------------------------------------------------- olho: papéis e ajustes
def separar_olho(pecas):
    sup = [p for p in pecas if len(p['cantos']) == 3][0]
    inf = [p for p in pecas if len(p['cantos']) == 4][0]
    pup = [p for p in pecas if len(p['cantos']) == 2][0]
    return sup, inf, pup


def unir_x(sup, inf):
    """As pálpebras se tocam num ponto só (o X do entalhe): usa a média dos dois cantos vetorizados."""
    cs = np.array(sup['cantos'])
    ci = np.array(inf['cantos'])
    a = int(np.argmin([min(np.hypot(*(ci - p).T)) for p in cs]))
    b = int(np.argmin(np.hypot(*(ci - cs[a]).T)))
    m = ((cs[a] + ci[b]) / 2).tolist()
    for peca, alvo in ((sup, cs[a]), (inf, ci[b])):
        for _, s in peca['segs']:
            pts = s if isinstance(s[0][0], float) else [q for c in s for q in c]
            for q in pts:
                if np.hypot(q[0] - alvo[0], q[1] - alvo[1]) < 1e-6:
                    q[0], q[1] = m
        peca['cantos'] = [m if np.hypot(*(np.array(c) - alvo)) < 1e-6 else c for c in peca['cantos']]
    return m, float(np.hypot(*(cs[a] - ci[b])))


# ---------------------------------------------------------------- SVG
def fmt(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def d_peca(p, dx=0.0, dy=0.0):
    t0, s0 = p['segs'][0]
    ini = s0[0] if t0 == 'L' else s0[0][0]
    d = ['M%s %s' % (fmt(ini[0] + dx), fmt(ini[1] + dy))]
    for t, s in p['segs']:
        if t == 'L':
            d.append('L%s %s' % (fmt(s[1][0] + dx), fmt(s[1][1] + dy)))
        else:
            for c in s:
                d.append('C' + ' '.join(fmt(v) for v in (c[1][0] + dx, c[1][1] + dy, c[2][0] + dx,
                                                          c[2][1] + dy, c[3][0] + dx, c[3][1] + dy)))
    return ''.join(d) + 'Z'


def d_pupila(pu, dx=0.0, dy=0.0, com_brilho=True):
    ex, ey, rx, ry, rot = pu['elipse']
    bx, by, br = pu['brilho']
    (x1, y1), (x2, y2) = pu['intersecoes']  # de baixo, de cima
    if not com_brilho:
        return ('M%s %s' % (fmt(ex - rx + dx), fmt(ey + dy)) +
                'a%s %s %s 1 0 %s 0' % (fmt(rx), fmt(ry), fmt(rot), fmt(2 * rx)) +
                'a%s %s %s 1 0 %s 0Z' % (fmt(rx), fmt(ry), fmt(rot), fmt(-2 * rx)))
    return ('M%s %s' % (fmt(x1 + dx), fmt(y1 + dy)) +
            'A%s %s %s 1 1 %s %s' % (fmt(rx), fmt(ry), fmt(rot), fmt(x2 + dx), fmt(y2 + dy)) +
            'A%s %s 0 0 0 %s %s' % (fmt(br), fmt(br), fmt(x1 + dx), fmt(y1 + dy)) + 'Z')


def amostrar(p, n=40):
    pts = []
    for t, s in p['segs']:
        if t == 'L':
            pts += [s[0], s[1]]
        else:
            for c in s:
                pts += bez(np.array(c), np.linspace(0, 1, n)).tolist()
    return np.array(pts)


def abertura_derivada(sup, inf):
    """Amêndoa interna do olho (construção, NÃO é parte da marca): bordas internas das duas
    pálpebras, fechada na boca da fenda pelo segmento mais curto entre elas."""
    x_pt = np.array([c for c in sup['cantos'] if c in inf['cantos']][0])
    ci = np.array(inf['cantos'])
    corte = ci[np.argmin(ci[:, 0])]               # canto mais à esquerda da inferior
    boca = ci[np.argsort(ci[:, 0])[1]]             # o outro canto do corte da fenda (alto)
    Pi = amostrar(inf)
    Ps = amostrar(sup)
    # borda interna inferior: de 'boca' até o X, pelo caminho que não passa pelo canto do corte
    def trecho(P, a, b, evita):
        ia, ib = np.argmin(np.hypot(*(P - a).T)), np.argmin(np.hypot(*(P - b).T))
        lo, hi = sorted((ia, ib))
        A, B = P[lo:hi + 1], np.r_[P[hi:], P[:lo + 1]]
        dA = np.min(np.hypot(*(A - evita).T))
        T = B if dA < 1 else A
        return T if np.hypot(*(T[0] - a)) < np.hypot(*(T[-1] - a)) else T[::-1]
    inf_int = trecho(Pi, boca, x_pt, corte)
    ponta = np.array([c for c in sup['cantos'] if c not in inf['cantos']])
    ponta = ponta[np.argmin(ponta[:, 0])]
    sup_int = trecho(Ps, x_pt, ponta, np.array([ponta[0], ponta[1] - 1e9]))
    # a borda interna superior é a que fica mais perto da pupila (y maior)
    alt = trecho(Ps, x_pt, ponta, sup_int[len(sup_int) // 2])
    sup_int = sup_int if sup_int[:, 1].mean() > alt[:, 1].mean() else alt
    q = int(np.argmin(np.hypot(*(sup_int - boca).T)))
    poly = np.r_[inf_int, sup_int[1:q + 1]]
    return poly, boca, sup_int[q], x_pt


def svg_doc(viewbox, corpo, titulo, desc):
    x0, y0, W, H = viewbox
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s %s %s %s" fill="currentColor" role="img" aria-labelledby="t">\n'
            '  <title id="t">%s</title>\n  <desc>%s</desc>\n%s\n</svg>\n' % (fmt(x0), fmt(y0), fmt(W), fmt(H), titulo, desc, corpo))


def caixa_de(pecas):
    b = np.array([p['caixa'] for p in pecas])
    x0, y0 = np.floor(b[:, 0].min() * 100) / 100, np.floor(b[:, 1].min() * 100) / 100
    x1, y1 = np.ceil(b[:, 2].max() * 100) / 100, np.ceil(b[:, 3].max() * 100) / 100
    return x0, y0, x1, y1


DESC = ('PROVISÓRIO: vetorizado em 2026-12-14 a partir de omega-site/%s (PNG) para a Brand Intro, '
        'com autorização do dono da marca. Substituir pelo arquivo original assim que existir. '
        'Unidades = pixels do PNG de origem, com a origem no canto da forma.')


def angulo(a, b):
    v = np.subtract(b, a)
    return float((np.degrees(np.arctan2(-v[1], v[0])) + 180) % 180)


def main():
    site, saida = sys.argv[1], sys.argv[2]
    os.makedirs(saida, exist_ok=True)
    medidas = {}

    # ---------- olho avulso
    cov = cobertura(os.path.join(site, 'marca/originais/olho-fundo-azul.png'))
    pecas = vetorizar(cov, (200, 300, 1050, 950), tol=0.5, w=6, limiar=20, vao=15, sigma=1.5)
    sup, inf, pup = separar_olho(pecas)
    xo, dist_o = unir_x(sup, inf)
    pu = ajustar_pupila(cov, (500, 490, 760, 735), pup['cantos'])
    x0, y0, x1, y1 = caixa_de([sup, inf])
    corpo = ('  <path id="palpebra-superior" d="%s"/>\n  <path id="palpebra-inferior" d="%s"/>\n  <path id="pupila" d="%s"/>'
             % (d_peca(sup, -x0, -y0), d_peca(inf, -x0, -y0), d_pupila(pu, -x0, -y0)))
    open(os.path.join(saida, 'olho.svg'), 'w').write(
        svg_doc((0, 0, x1 - x0, y1 - y0), corpo, 'Olho da Omega', DESC % 'marca/originais/olho-fundo-azul.png'))
    medidas['olho_avulso'] = {'caixa_px': [x0, y0, x1, y1], 'x_unido_desvio_px': dist_o, 'pupila': pu,
                              'retas': [(angulo(*s), s) for p in (sup, inf) for t, s in p['segs'] if t == 'L']}
    validacao_olho = (sup, inf, pu)

    # ---------- logo
    cov = cobertura(os.path.join(site, 'marca/originais/logo-fundo-azul.png'))
    olho = vetorizar(cov, (325, 335, 600, 540), tol=0.5, w=4, limiar=45, vao=8, sigma=1.2)
    lsup, linf, lpup = separar_olho(olho)
    xl, dist_l = unir_x(lsup, linf)
    lpu = ajustar_pupila(cov, (425, 395, 510, 470), lpup['cantos'])
    mega = sorted(vetorizar(cov, (600, 340, 1390, 505), limiar=22), key=lambda p: p['caixa'][0])
    tech = sorted(vetorizar(cov, (770, 512, 1230, 578), w=2, limiar=30, vao=3, sigma=0.8, reta=1.0),
                  key=lambda p: p['caixa'][0])
    assert len(mega) == 4 and len(tech) == 4, (len(mega), len(tech))
    x0, y0, x1, y1 = caixa_de([lsup, linf] + mega + tech)
    dx, dy = -x0, -y0
    linhas = ['  <g id="olho">',
              '    <path id="palpebra-superior" d="%s"/>' % d_peca(lsup, dx, dy),
              '    <path id="palpebra-inferior" d="%s"/>' % d_peca(linf, dx, dy),
              '    <path id="pupila" d="%s"/>' % d_pupila(lpu, dx, dy), '  </g>', '  <g id="mega">']
    linhas += ['    <path id="mega-%s" d="%s"/>' % (n, d_peca(p, dx, dy)) for n, p in zip('mega', mega)]
    linhas += ['  </g>', '  <g id="tech">']
    linhas += ['    <path id="tech-%s" d="%s"/>' % (n, d_peca(p, dx, dy)) for n, p in zip('tech', tech)]
    linhas += ['  </g>']
    open(os.path.join(saida, 'omega-tech.svg'), 'w').write(
        svg_doc((0, 0, x1 - x0, y1 - y0), '\n'.join(linhas), 'Omega Tech', DESC % 'marca/originais/logo-fundo-azul.png'))

    # ---------- construção do olho do logo (partes animáveis)
    ox0, oy0, ox1, oy1 = caixa_de([lsup, linf])
    ex, ey, rx, ry, rot = lpu['elipse']
    bx, by, br = lpu['brilho']
    ab, boca, q, xpt = abertura_derivada(lsup, linf)
    d_ab = 'M' + 'L'.join('%s %s' % (fmt(p[0] - ox0), fmt(p[1] - oy0)) for p in ab[::2]) + 'Z'
    cx_f = (boca + q) / 2
    corpo = '\n'.join([
        '  <!-- partes da marca (iguais às do omega-tech.svg) -->',
        '  <path id="palpebra-superior" d="%s"/>' % d_peca(lsup, -ox0, -oy0),
        '  <path id="palpebra-inferior" d="%s"/>' % d_peca(linf, -ox0, -oy0),
        '  <!-- pupila separada do brilho, para animar cada um -->',
        '  <defs><mask id="sem-brilho" maskUnits="userSpaceOnUse" x="-1000" y="-1000" width="3000" height="3000"><rect x="-1000" y="-1000" width="3000" height="3000" fill="#fff"/>'
        '<circle id="brilho" cx="%s" cy="%s" r="%s" fill="#000"/></mask></defs>' % (fmt(bx - ox0), fmt(by - oy0), fmt(br)),
        '  <g mask="url(#sem-brilho)"><ellipse id="pupila-elipse" cx="%s" cy="%s" rx="%s" ry="%s" transform="rotate(%s %s %s)"/></g>'
        % (fmt(ex - ox0), fmt(ey - oy0), fmt(rx), fmt(ry), fmt(rot), fmt(ex - ox0), fmt(ey - oy0)),
        '  <!-- construção (não é marca): abertura em amêndoa, fechada na boca da fenda -->',
        '  <path id="abertura" d="%s" fill="none" stroke="#ff2d8a" stroke-width=".6" vector-effect="non-scaling-stroke"/>' % d_ab,
        '  <g id="pontos-focais" fill="#ff2d8a">',
        '    <circle id="f-pupila" cx="%s" cy="%s" r="1.2"/>' % (fmt(ex - ox0), fmt(ey - oy0)),
        '    <circle id="f-brilho" cx="%s" cy="%s" r="1.2"/>' % (fmt(bx - ox0), fmt(by - oy0)),
        '    <circle id="f-entalhe" cx="%s" cy="%s" r="1.2"/>' % (fmt(xpt[0] - ox0), fmt(xpt[1] - oy0)),
        '    <circle id="f-fenda" cx="%s" cy="%s" r="1.2"/>' % (fmt(cx_f[0] - ox0), fmt(cx_f[1] - oy0)),
        '  </g>'])
    open(os.path.join(saida, 'construcao-olho-logo.svg'), 'w').write(
        svg_doc((0, 0, ox1 - ox0, oy1 - oy0), corpo, 'Olho do logo: partes e construção',
                DESC % 'marca/originais/logo-fundo-azul.png'))

    # ---------- medidas
    cap = [p['caixa'] for p in mega]
    tc = [p['caixa'] for p in tech]
    H = float(np.mean([b[3] - b[1] for b in cap]))
    medidas['logo'] = {
        'caixa_px': [x0, y0, x1, y1], 'x_unido_desvio_px': dist_l, 'pupila': lpu,
        'olho_caixa_px': [ox0, oy0, ox1, oy1],
        'retas_olho': [(angulo(*s), s) for p in (lsup, linf) for t, s in p['segs'] if t == 'L'],
        'altura_mega': H, 'altura_tech': float(np.mean([b[3] - b[1] for b in tc])),
        'mega_caixas': cap, 'tech_caixas': tc,
        'angulos_mega': {n: sorted({round(angulo(*s)) for t, s in p['segs'] if t == 'L'}) for n, p in zip('MEGA', mega)},
    }
    json.dump(medidas, open(os.path.join(saida, 'medidas.json'), 'w'), indent=1, default=float)

    if '--validar' in sys.argv:
        validar(site, saida, validacao_olho, (lsup, linf, lpu, mega, tech))


def validar(site, saida, olho, logo):
    """Renderiza os vetores nas coordenadas dos PNG e compara a cobertura (IoU e desvio de borda)."""
    from scipy import ndimage
    pasta = os.path.join(saida, 'validacao')
    os.makedirs(pasta, exist_ok=True)

    def compara(png, partes, W, H, nome, recorte):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
               '<rect width="%d" height="%d" fill="#000"/><g fill="#fff">%s</g></svg>'
               % (W, H, W, H, W, H, ''.join('<path d="%s"/>' % d for d in partes)))
        tmp = os.path.join(pasta, '_tmp.svg')
        open(tmp, 'w').write(svg)
        subprocess.run(['node', os.path.join(AQUI, 'render.cjs'), tmp, str(W), str(H), tmp + '.png'], check=True)
        a = cobertura(png) > .5
        b = np.asarray(Image.open(tmp + '.png').convert('L')) > 127
        os.remove(tmp)
        os.remove(tmp + '.png')
        iou = (a & b).sum() / (a | b).sum()
        ea, eb = a ^ ndimage.binary_erosion(a), b ^ ndimage.binary_erosion(b)
        d = ndimage.distance_transform_edt(~ea)[eb]
        img = np.zeros(a.shape + (3,), np.uint8) + np.array([12, 24, 48], np.uint8)
        img[a & b] = (235, 240, 255)
        img[b & ~a] = (255, 0, 200)
        img[a & ~b] = (0, 230, 120)
        x0, y0, x1, y1 = recorte
        Image.fromarray(img[y0:y1, x0:x1]).save(os.path.join(pasta, nome + '.png'))
        print('%-10s IoU %.4f | borda: média %.2f px, p99 %.2f px, máx %.2f px' % (nome, iou, d.mean(), np.percentile(d, 99), d.max()))

    sup, inf, pu = olho
    compara(os.path.join(site, 'marca/originais/olho-fundo-azul.png'), [d_peca(sup), d_peca(inf), d_pupila(pu)],
            1254, 1254, 'olho', (230, 320, 1015, 905))
    lsup, linf, lpu, mega, tech = logo
    compara(os.path.join(site, 'marca/originais/logo-fundo-azul.png'),
            [d_peca(lsup), d_peca(linf), d_pupila(lpu)] + [d_peca(p) for p in mega + tech],
            1678, 937, 'logo', (325, 335, 1380, 580))


if __name__ == '__main__':
    main()
