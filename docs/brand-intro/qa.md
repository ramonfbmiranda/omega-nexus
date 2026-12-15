# Brand Intro Omega Tech — QA

**Situação (2026-12-15):** a entrada na home (etapa 08) passou nos testes automáticos no build real do site, servido como na Cloudflare (`wrangler dev`). A etapa 09 (refinamento e QA) está **em parte** feita: abaixo, separado, o que foi testado e o que não foi.

## 1. Como rodar

No `omega-site`, pasta `frontend/`:

```bash
npm test                 # 76 testes de unidade (motor, relógio, capa)
npm run build
npx wrangler dev         # em outro terminal: serve dist/ como a Cloudflare (porta 8787)
npm run intro:testar     # 120 verificações no navegador (Chromium, Playwright)
npm run lab:testar       # 53 verificações no laboratório
```

O `intro:testar` roda o Chromium com a barra de rolagem à vista. Sem janela, o Chromium a esconde por padrão. Com ela à vista, os testes pegam o pulo de largura que aconteceria num computador com Windows.

## 2. Testado (2026-12-15, commit `479cb2a`)

Telas: computador 1440×900, tablet 768×1024 (dpr 2) e celular 360×800 (dpr 3, toque). As medidas são de um Chromium sem tela, nesta máquina.

| Verificação | Resultado |
|---|---|
| Primeira entrada pela home: toca | ✓ nas 3 telas |
| A home não aparece antes da hora (capa → palco → home, conferido a cada quadro do navegador) | ✓ 0 quadros, nas 3 telas e com a CPU 4× mais lenta |
| Duração | 3,28–3,32 s (timeline: 3,3 s), em 3 rodadas |
| Começo da intro depois do início da navegação | 0,13–0,27 s; 0,48–0,60 s com a CPU 4× mais lenta |
| Fim: palco e capa saem, página interativa, rolagem destravada, a página rola | ✓ em todos os caminhos (fim, pular, reduzido, falha, travado, armazenamento negado, redimensionar, girar) |
| O logo termina onde a home sem intro o põe | ✓ diferença < 0,6 px nas 3 telas, também depois de redimensionar no meio |
| Deslocamento de layout (CLS) | igual ao da home sem intro: 0,0022 no computador, 0 no tablet e no celular |
| Recarregar | não toca de novo |
| `?intro=1` / `?intro=0` | toca de novo / não toca |
| Âncora (`/#…`), entrada por `/servicos`, navegação interna até a home | não toca |
| Movimento reduzido | versão reduzida, 0,88–0,91 s, sem piscar |
| Pular pelo botão (no meio) | a home abre em 0,44–0,46 s |
| Esc | pula |
| Teclado | o primeiro Tab é o "Pular introdução"; Enter pula; depois, o Tab recomeça no "Pular para o conteúdo" |
| Armazenamento negado | toca, e toca de novo ao recarregar (uma vez por carregamento) |
| O JavaScript do site não carrega | a capa sai sozinha em 2,0 s e a home fica à vista e rola |
| Sem JavaScript | nada de capa: a home de sempre |
| Redimensionar no meio (1440×900 → 1024×700) | termina com o logo no lugar novo |
| Girar o celular no meio (360×800 → 800×360) | termina e devolve a página |
| Falha no meio (o logo do cabeçalho some e a tela muda) | a intro sai na hora |
| O navegador para de entregar quadros | o prazo de segurança encerra 5,5 s depois de travar |
| Erros no console | nenhum |
| Desenvolvimento (`npm run dev`, com StrictMode) | toca e sai uma vez, sem erros |
| Build limpo, como o da Cloudflare (`npm ci` + `npm run build` num checkout novo, Node 22) | `dist/` idêntico ao testado; `wrangler deploy --dry-run` lê 114 arquivos e os bindings de sempre |

**Quadros durante a intro:**

| Tela | Quadros por segundo | Pior quadro | Quadros acima de 25 ms |
|---|---|---|---|
| Computador | 59–60 | 37–63 ms | 2–3 |
| Tablet | 59 | 51–58 ms | 1–3 |
| Celular | 60 | 18–19 ms | 0 |
| Celular, CPU 4× mais lenta | 60 | 21–23 ms | 0 |

Os quadros longos caem todos nos primeiros 0,15 s, quando a tela ainda é azul lisa (o palco, buffer da etapa 03): é a página carregando por baixo (imagens e fontes). Não se vê.

**Custo no carregamento** (build da `main` antes × depois):

| | Antes | Depois |
|---|---|---|
| JavaScript (gzip) | 121,7 KB | 129,8 KB (+8,1 KB: motor, marca e entrada) |
| CSS | 96,3 KB | 96,9 KB (+0,6 KB) |
| HTML de cada página | — | +~1 KB (a capa) |
| Fim do carregamento da página (`load`): `?intro=0` × com intro, 3 rodadas por tela | 121–277 ms | 122–216 ms (a diferença é ruído: o que carrega é o mesmo) |

## 3. Não testado

- **Safari e Firefox:** só o Chromium está instalado aqui. A capa usa `scrollbar-gutter` (Safari 18.2+). Em navegador sem suporte, a barra de rolagem não fica reservada durante a capa, mas a intro mede a página depois de tirá-la, então o pouso não erra.
- **Celular e GPU de verdade:** a emulação não mede o desempenho real. A medida de quadros com a CPU 4× mais lenta é uma aproximação.
- **Aba em segundo plano** (abrir o site numa aba nova sem ir até ela): pelo desenho, o relógio não anda sem quadros, e a intro toca quando a aba aparece. O Playwright não simula isso.
- **Leitor de tela de verdade** (VoiceOver, TalkBack, NVDA): o comportamento esperado está em `entrada.md`, §4.
- **Rede lenta de verdade:** o prazo de 2 s da capa foi testado bloqueando o JavaScript, não numa rede 3G.
- **Navegação pelo histórico (voltar e avançar) e cache de páginas (bfcache)** depois de sair no meio da intro.
- **O site publicado:** nada foi publicado ainda.

## 4. Para revisão humana

- Ver a entrada no site publicado, num celular de verdade, com `?intro=1`.
- Conferir o pouso no cabeçalho (PNG × vetor, ~0,3 px; risco 5) e a abertura sobre o hero.
- Decidir se o prazo de 2 s da capa e a política de uma vez por sessão ficam como estão.
