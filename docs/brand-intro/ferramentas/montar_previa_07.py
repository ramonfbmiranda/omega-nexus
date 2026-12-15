"""Etapa 07: monta a prévia do laboratório, num domínio próprio ou numa subpasta de outro site estático.

Uso:
    python montar_previa_07.py <pasta-do-omega-site> <saida> [subpasta, padrão intro-lab; "/" = domínio próprio]

  - faz o build de laboratório do omega-site com a base /<subpasta>/ (ou /);
  - numa subpasta, troca os caminhos absolutos das imagens (/marca/, /imagens/) pelos da subpasta,
    só no pacote; num domínio próprio, não precisa;
  - deixa só as imagens que a página usa (sem vídeos, equipe, og nem arquivos da raiz do site);
  - acrescenta noindex no index.html (o laboratório também o acrescenta ao abrir);
  - num domínio próprio, grava _headers (noindex em tudo) e _redirects (/ vai para /intro-lab),
    que o Cloudflare (Workers com arquivos estáticos) lê. É o mesmo que o "npm run lab:previa" do
    omega-site faz; o Worker da prévia fica lá, em frontend/wrangler.previa.jsonc.
Numa subpasta, o resultado é <saida>/<subpasta>/, para copiar como está para a raiz do outro site.
Conferir depois com: node previa_07.cjs <url-do-site> [subpasta, ou "/" para o domínio próprio]
"""
import os
import re
import shutil
import subprocess
import sys

site, saida = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
pasta = (sys.argv[3] if len(sys.argv) > 3 else 'intro-lab').strip('/')
destino = os.path.join(saida, pasta) if pasta else saida
base = f'/{pasta}/' if pasta else '/'
subprocess.run(['npx', 'vite', 'build', '--mode', 'lab', '--base', base, '--outDir', destino, '--emptyOutDir'],
               cwd=os.path.join(site, 'frontend'), check=True)

# o que a home do laboratório usa: o resto da pasta public do site fica de fora
for item in ('videos', 'og', '_redirects', 'robots.txt', 'imagens/equipe', 'imagens/marca'):
    caminho = os.path.join(destino, item)
    if os.path.isdir(caminho):
        shutil.rmtree(caminho)
    elif os.path.exists(caminho):
        os.remove(caminho)
FICAM = re.compile(r'alfa/(celular-600|respondendo-800|respondendo-1600)|leadrank/(capa-800|capa-1400|celular-600)'
                   r'|sylvana/(celular-600|desktop-800|desktop-1600)')
projetos = os.path.join(destino, 'imagens', 'projetos')
for raiz, _, arquivos in os.walk(projetos):
    for a in arquivos:
        if not FICAM.search(os.path.relpath(os.path.join(raiz, a), projetos)):
            os.remove(os.path.join(raiz, a))

# caminhos absolutos das imagens no código: /marca/... → /<subpasta>/marca/...
trocas = 0
for raiz, _, arquivos in os.walk(os.path.join(destino, 'assets')) if pasta else ():
    for a in arquivos:
        if a.endswith(('.js', '.css')):
            f = os.path.join(raiz, a)
            texto, n = re.subn(r'([\"\'`(])/(marca|imagens)/', rf'\1/{pasta}/\2/', open(f, encoding='utf-8').read())
            if n:
                open(f, 'w', encoding='utf-8').write(texto)
                trocas += n

indice = os.path.join(destino, 'index.html')
html = open(indice, encoding='utf-8').read()
if 'name="robots"' not in html:
    html = html.replace('<head>', '<head>\n    <meta name="robots" content="noindex, nofollow" />', 1)
    open(indice, 'w', encoding='utf-8').write(html)
if not pasta:
    open(os.path.join(destino, '_headers'), 'w').write('/*\n  X-Robots-Tag: noindex, nofollow\n')
    open(os.path.join(destino, '_redirects'), 'w').write('/ /intro-lab 302\n')
total = sum(os.path.getsize(os.path.join(r, a)) for r, _, fs in os.walk(destino) for a in fs)
print(f'{destino}: {trocas} caminhos trocados, {total / 1e6:.1f} MB')
