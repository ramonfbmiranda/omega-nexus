# Brand Intro Omega Tech — 08 · Entrada no site

**Status:** integrada à home e na `main` do `omega-site` (commit `479cb2a`, 2026-12-15), a pedido do usuário ("pode jogar direto no omega-site e botar no ar"). Ainda não foi publicada: a publicação é manual (`docs/deploy.md` no `omega-site`), e esta sessão não alcança o Cloudflare.

A intro é a da etapa 07, sem mudança de cena nem de tempo: a compacta, de 3,3 s, ou a reduzida, de 0,9 s, com movimento reduzido. Esta etapa só a liga à home real.

## 1. Quando toca

| Situação | Toca? |
|---|---|
| Primeira entrada pela home (`/`) na sessão | sim |
| Recarregar, voltar à home pelo menu, outra aba na mesma sessão | não (`sessionStorage`, chave `omega-intro`) |
| Entrada por outra página (`/servicos`, um projeto…) | não, nem depois, ao navegar até a home |
| Home com âncora (`/#faq`) | não: a pessoa veio para um ponto da página |
| `?intro=1` | sim, sempre (para ver de novo) |
| `?intro=0` | não |
| Armazenamento negado (modo privado restrito) | sim, uma vez por carregamento |
| Sem JavaScript | não: a home abre como sempre |
| Build com `VITE_INTRO=0` | nunca: nem a capa nem a intro entram no HTML |

A sessão é marcada quando a intro começa, não quando termina: recarregar no meio não repete.

## 2. Como funciona

```
HTML (pré-render) ─ capa no <head> ─ página carrega por baixo ─ React acorda ─ intro assume ─ toca ─ home
```

1. **A capa** (`src/intro/capa.js`). O `vite.config.js` põe um `<style>` e um `<script>` logo depois do `<meta charset>` de todas as páginas. O script decide, antes do primeiro desenho, se a intro toca (tabela acima). Se toca, marca `<html data-intro="capa">`, e o estilo cobre a tela com o azul do palco (`#0066FF`), sem rolagem.
   - O espaço da barra de rolagem fica reservado (`scrollbar-gutter: stable`): a largura da página não muda quando a intro assume.
   - **Prazo:** se o JavaScript do site não assumir a capa em 2 s (não carregou, deu erro), ela sai sozinha e a home aparece sem intro.
2. **A página carrega por baixo, de verdade.** O HTML já vem desenhado (pré-render), as imagens e fontes carregam, e o React acorda (hidratação) como sempre. A intro não troca nem atrasa o carregamento.
3. **A intro assume** (`src/intro/IntroEntrada.jsx`, montada no `Layout`).
   - Marca a sessão, põe a página no topo e cria a caixa do palco antes da raiz do React.
   - O palco tira a capa logo antes de medir a página e desenha o primeiro quadro, o mesmo azul, na mesma passada: nada pisca.
   - A raiz do React fica `inert` enquanto a intro cobre a tela.
4. **Toca** a timeline aprovada. O pouso mede o logo do cabeçalho e a abertura mede o hero na página real (etapas 05 e 06). Uma mudança de tamanho, como girar o celular, mede de novo.
5. **Devolve a home.** No fim, ao pular ou numa falha, o palco e a caixa saem, a página volta a ser interativa e a rolagem volta. O foco recomeça no topo: o próximo Tab é o "Pular para o conteúdo".

**Sem duplicação da marca:** durante a intro, o logo de verdade está embaixo do palco. No fim, o logo do palco está exatamente sobre ele (medido na página), e o palco sai. O logo do cabeçalho não foi trocado nem escondido.

## 3. Estados

| Estado | O que a pessoa vê | O que garante a saída |
|---|---|---|
| Capa | azul liso | a intro assume, ou o prazo de 2 s tira a capa |
| Tocando | a intro | o fim da timeline (3,3 s) |
| Pular (botão "Pular introdução", Esc ou Enter no botão) | o logo vai para o cabeçalho e a abertura toca comprimida (0,35 s) | o fim do plano de pulo |
| Movimento reduzido | o lockup parado (0,6 s) e a saída por opacidade (0,3 s) | o fim da versão reduzida |
| Falha (o alvo some, um quadro não desenha) | a home, na hora | o palco esconde a si mesmo e avisa a entrada |
| Quadros travados (o navegador para de desenhar) | a intro parada | um prazo de segurança, contado só com a aba à vista: com 1,5 s além da duração, pula; 1 s depois, sai de vez |
| Aba em segundo plano | nada (o navegador não desenha) | a intro espera e toca quando a aba aparece (pelo desenho do relógio; não testado, `qa.md`) |

## 4. Acessibilidade

- **Pular:** o botão "Pular introdução" é o primeiro do Tab e tem contraste AA sobre o azul. Esc também pula.
- **Movimento reduzido:** a versão reduzida, sem escala nem varredura.
- **Leitores de tela:** o palco é `aria-hidden`, e a página por baixo fica `inert` só durante a intro. No fim, tudo volta.
- **Foco:** a intro não rouba o foco. Ao sair, o foco recomeça no topo da página.
- **Sem JavaScript, ou com o JavaScript falhando:** a home de sempre (com o prazo de 2 s, no segundo caso).
- **Sem som e sem lampejos** acima do limite do WCAG (etapa 07).

## 5. Ligar, desligar e ver de novo

- **Desligar:** `VITE_INTRO=0 npm run build` e publicar. A capa sai do HTML e a intro sai do JavaScript. Ficam só ~1,5 KB (gzip) dos desenhos da marca, que o empacotador não consegue separar.
- **Ver de novo:** `/?intro=1`.
- **Testar:** `npm run build`, `npx wrangler dev` e `npm run intro:testar` (`qa.md`).

## 6. Arquivos no `omega-site`

- **Novos:**
  - `frontend/src/intro/capa.js` e `capa.test.js`;
  - `frontend/src/intro/IntroEntrada.jsx`;
  - `frontend/scripts/intro-entrada.mjs` (`npm run intro:testar`);
  - `frontend/.node-version` (Node 22, para o build no Cloudflare).
- **Alterados:**
  - `frontend/src/componentes/Layout.jsx`: uma linha monta a `IntroEntrada`;
  - `frontend/vite.config.js`: o plugin da capa;
  - `frontend/src/intro/PalcoIntro.jsx`: `antesDeMedir` e o tratamento de falha no meio;
  - `frontend/src/intro/relogio.js`: não pede quadro depois de cancelado;
  - `frontend/src/intro/motor.test.js`: um teste novo;
  - comentários em `frontend/src/index.css` e `intro.css`;
  - `frontend/package.json`: o script `intro:testar`;
  - `docs/deploy.md`: a publicação pelo GitHub e a chave da intro.
- **Não mudou:** o design da home, o cabeçalho, o hero e as outras páginas. O laboratório continua só no desenvolvimento.

## 7. Decisões

- **Capa no HTML** em vez de esperar o React. O site chega pré-renderizado, então sem capa a home apareceria e sumiria antes da intro.
- **Prazo de 2 s para a capa**, contra os 3,3 s da intro: depois disso, em rede lenta, é melhor ver a home do que esperar.
- **Uma vez por sessão** (`sessionStorage`), não para sempre (`localStorage`). Quem volta outro dia vê de novo, e quem navega no site não vê duas vezes.
- **Âncora e outras páginas não tocam:** a intro é a porta da home, não um pedágio para quem chega por um link.
- **Pouso e abertura sem mudança:** a sobreposição de 0,2 s (pendência 8 da etapa 07) já acontecia sobre a home real no laboratório. O usuário viu a intro inteira nos vídeos de 2026-12-15 e pediu para publicar como está.
- **Cabeçalho em PNG mantido:** trocar por SVG alteraria a home. A diferença no pouso é de ~0,3 px (risco 5).

## Rollback

- **Desligar sem mexer no código:** build com `VITE_INTRO=0` (§5).
- **Desfazer a etapa 08:** reverter `479cb2a` na `main` do `omega-site`. A home volta a ser a de antes, e o laboratório continua.
- **Desfazer tudo:** reverter também os commits das etapas 04 a 07 e o da prévia (`101d367`, `2500808`, `e66538b`, `b9ad305`, `c7b5b62`). Nenhum deles muda o site publicado sozinho.
