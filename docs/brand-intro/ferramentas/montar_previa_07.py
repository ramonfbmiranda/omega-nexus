"""Etapa 07: monta a prévia do laboratório para uma subpasta de outro site estático (GitHub Pages).

Uso:
    python montar_previa_07.py <pasta-do-omega-site> <saida> [subpasta, padrão intro-lab]

  - faz o build de laboratório do omega-site com a base /<subpasta>/;
  - troca os caminhos absolutos das imagens (/marca/, /imagens/) pelos da subpasta, só no pacote;
  - deixa só as imagens que a página usa (sem vídeos, equipe, og nem arquivos da raiz do site);
  - acrescenta noindex no index.html (o laboratório também o acrescenta ao abrir).
O resultado, <saida>/<subpasta>/, é copiado como está para a raiz do outro site.
Conferir depois com: node previa_07.cjs <url-do-site> <subpasta>
"""
import os
import re
import shutil
import subprocess
import sys

site, saida = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
pasta = sys.argv[3] if len(sys.argv) > 3 else 'intro-lab'
destino = os.path.join(saida, pasta)
shutil.rmtree(destino, ignore_errors=True)
subprocess.run(['npx', 'vite', 'build', '--mode', 'lab', '--base', f'/{pasta}/', '--outDir', destino, '--emptyOutDir'],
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
for raiz, _, arquivos in os.walk(os.path.join(destino, 'assets')):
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
total = sum(os.path.getsize(os.path.join(r, a)) for r, _, fs in os.walk(destino) for a in fs)
print(f'{destino}: {trocas} caminhos trocados, {total / 1e6:.1f} MB')
