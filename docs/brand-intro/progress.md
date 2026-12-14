# Brand Intro Omega Tech — Progresso

**Última atualização:** 2026-12-14
**Estado atual:** etapa 01 aprovada (D2 · Abertura); etapa 02 entregue e **aguardando aprovação**. Nada foi implementado e o `omega-site` não foi alterado.

## Etapas

| # | Etapa | Status | Artefato |
|---|---|---|---|
| 01 | Direção criativa | **Aprovada:** D2 · Abertura (2026-12-14) | `creative-direction.md` |
| 02 | Geometria e identidade em movimento | Entregue; aguardando aprovação | `motion-language.md`, `vetor-provisorio/`, `ferramentas/` |
| 03 | Storyboard e timeline | Não iniciada | `storyboard.md` |
| 04 | Arquitetura e laboratório de motion | Não iniciada (stack conhecida: React 19 + Vite 8 + Tailwind 4 + React Router 8, com pré-renderização) | `architecture.md` |
| 05 | Formação e revelação do logotipo | Não iniciada | — |
| 06 | Composições, padrões e transformações | Não iniciada | — |
| 07 | Tipografia, ritmo e timeline final | Não iniciada | — |
| 08 | Transição orgânica para a página inicial | Não iniciada | — |
| 09 | Refinamento visual e testes | Não iniciada | `qa.md` |
| 10 | Finalização e possibilidade de reuso | Não iniciada | — |

## Onde está cada coisa

- **Site:** repositório `ramonfbmiranda/omega-site`, pasta `frontend/`. A implementação (etapa 04 em diante) acontece lá.
- **Marca:** `omega-site/marca/`, só em PNG. Os originais sobre fundo azul estão em `marca/originais/`.
- **Documentação da intro:** `omega-nexus/docs/brand-intro/` (este repositório).
- **Referência da Atlas:** só local, em `docs/brand-intro/reference/` (ignorada pelo git, porque o repositório é público).

## Pendências abertas

1. **Aprovação da etapa 02** (`motion-language.md` §8): o vetor provisório como base de trabalho, a regra dos dois olhos (§3), os invariantes e as variáveis (§5) e o `#0066FF` como azul de trabalho.
2. **Arquivo vetorial original** da marca: quando existir, substitui `vetor-provisorio/` sem mudar a coreografia (os ids são os mesmos).
3. **Azul oficial:** sem resposta. Hipótese de trabalho reversível: `#0066FF` (token do site e cabeçalho); a alternativa é ≈`#008CFF` (fundo dos originais).
4. **Cabeçalho em SVG** (etapa 08): precisa de autorização, porque altera um arquivo da home.
5. **Local da documentação:** decidir na etapa 04 se `docs/brand-intro/` vai para o `omega-site`, junto do código.

## Registro

### 2026-12-14 · Etapa 02 — geometria e identidade em movimento

- **Decisões recebidas** (resposta "sim, prossegue" à etapa 01):
  - D2 · Abertura aprovada.
  - Lida como autorização para vetorizar a partir dos PNG, como provisório e reversível.
  - Cor sem resposta: `#0066FF` adotado como hipótese de trabalho.
- **Decisões tomadas nesta etapa** (propostas, aguardando aprovação):
  - A marca tem **dois desenhos de olho** (IoU 0,90 entre eles): o do logo e o avulso. Proposta: a intro usa só o olho do logo, porque é ele que termina no cabeçalho.
  - Gramática de movimento: só escala uniforme; quatro pontos focais (fenda, entalhe, pupila, brilho); níveis de escala E0–E3; só ângulos da própria marca; sem *overshoot*; *morph* só na máscara de abertura, nunca na marca.
  - Enquadramento inicial preferido: F-fenda; alternativa: F-entalhe.
- **Arquivos:**
  - `docs/brand-intro/motion-language.md` (novo);
  - `docs/brand-intro/vetor-provisorio/`: `omega-tech.svg`, `olho.svg`, `construcao-olho-logo.svg`, `medidas.json`, `validacao/olho.png`, `validacao/logo.png` (novos, gerados);
  - `docs/brand-intro/ferramentas/`: `vetorizar_marca.py`, `bezier.py`, `render.cjs`, `pranchas_02.py`, `tirar_pranchas.cjs` (novos);
  - `docs/brand-intro/capturas/02-anatomia.webp`, `02-proporcoes.webp`, `02-enquadramentos.webp` (novos);
  - `.gitignore` (ignora `__pycache__/`);
  - `docs/brand-intro/progress.md`.
  - O `omega-site` não foi alterado.
- **Validação:**
  - Vetor renderizado no Chromium e comparado com o PNG: olho avulso IoU 0,9895 (desvio de borda médio 0,54 px, máx. 1,41 px); logo completo IoU 0,9625 (médio 0,52 px, máx. 3,16 px). Nas imagens de diferença sobram só franjas de 1 px.
  - Checagem visual a ~14×: curvas sem ondulação e X do entalhe sem fresta.
  - O script de vetorização e o das pranchas foram rodados de novo e reproduzem os mesmos arquivos.
  - Uso de cada PNG da marca no site conferido por busca no código.
- **Corrigido durante a etapa:** a máscara do brilho cortava a pupila em enquadramentos recortados (região padrão de máscara em `userSpaceOnUse`). A máscara agora tem região explícita, e a regra vai para a etapa 04.
- **Limitações:**
  - O vetor é provisório e não substitui a marca oficial.
  - O olho do logo vem de uma fonte de 243 px de largura e TECH de letras com 39 px de altura.
  - Nitidez e desempenho em escala extrema só serão medidos no laboratório (etapa 04).
- **Próximo passo:** com a etapa 02 aprovada, a etapa 03 (storyboard e timeline).

### 2026-12-14 · Etapa 01 v2 — revisão com o omega-site

- **Decisões:**
  - D2 continua recomendada, agora com uma saída concreta: o palco azul vira o cabeçalho, o centro do palco vira a esfera do hero e a abertura pousa na amêndoa do hero.
  - A paleta passou a ser azul Omega + branco (preto não faz parte da marca).
  - A nota de impacto da D1 baixou (3 → 2), porque o site já tem esse movimento no vídeo da Sobre.
- **Arquivos:**
  - `docs/brand-intro/creative-direction.md` (reescrito);
  - `docs/brand-intro/progress.md`;
  - `docs/brand-intro/capturas/home-desktop.webp` e `docs/brand-intro/capturas/home-celular.webp` (novos).
  - O `omega-site` não foi alterado.
- **Validação:**
  - Build do site concluído sem erros (`npm run build`).
  - Home capturada com Playwright em 1440×900 e 390×844, com as caixas do cabeçalho, do logo e do olho do hero medidas.
  - Leitura dos PNG da marca e amostragem das cores.
  - Vídeo da Sobre lido por frames.
- **Limitações:** a geometria do olho foi descrita a partir do PNG, sem medições vetoriais.
- **Próximo passo:** com a direção aprovada e o vetor resolvido, executar a etapa 02.

### 2026-12-14 · Etapa 01 v1 — direção criativa

- **Decisões:**
  - Contexto mestre salvo em `context.md`.
  - Três direções propostas; recomendação da D2.
  - A referência de terceiros não é versionada.
- **Arquivos:** `context.md`, `progress.md`, `creative-direction.md`, `.gitignore`.
- **Validação:** vídeo da Atlas analisado por frames com FFmpeg (um corte, em 13,5 s).

## Rollback

Até aqui, apenas documentação, ferramentas e o vetor provisório foram adicionados em `docs/brand-intro/`, além do `.gitignore` deste repositório. Para desfazer, basta reverter os commits das etapas 01 e 02; para descartar só o vetor, apague `vetor-provisorio/` (nada fora da documentação depende dele). O `omega-site` não foi tocado.
