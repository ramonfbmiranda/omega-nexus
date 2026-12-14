# Brand Intro Omega Tech — Progresso

**Última atualização:** 2026-12-14
**Estado atual:** etapas 01 a 03 aprovadas; etapa 04 (arquitetura e laboratório) entregue e **aguardando aprovação**. O laboratório está no `omega-site`, só no branch `claude/charming-turing-ex4qfg`; a home, a `main` e o site publicado não mudaram.

## Etapas

| # | Etapa | Status | Artefato |
|---|---|---|---|
| 01 | Direção criativa | **Aprovada:** D2 · Abertura (2026-12-14) | `creative-direction.md` |
| 02 | Geometria e identidade em movimento | **Aprovada** (2026-12-14) | `motion-language.md`, `vetor-provisorio/`, `ferramentas/` |
| 03 | Storyboard e timeline | **Aprovada:** compacta (3,3 s) como ponto de partida (2026-12-14) | `storyboard.md`, `capturas/03-*` |
| 04 | Arquitetura e laboratório de motion | Entregue; aguardando aprovação | `architecture.md`, `capturas/04-*`; código em `omega-site/frontend/src/intro/` |
| 05 | Formação e revelação do logotipo | Não iniciada | — |
| 06 | Composições, padrões e transformações | Não iniciada | — |
| 07 | Tipografia, ritmo e timeline final | Não iniciada | — |
| 08 | Transição orgânica para a página inicial | Não iniciada | — |
| 09 | Refinamento visual e testes | Não iniciada | `qa.md` |
| 10 | Finalização e possibilidade de reuso | Não iniciada | — |

## Onde está cada coisa

- **Site:** repositório `ramonfbmiranda/omega-site` (privado), pasta `frontend/`. A implementação acontece lá, no branch `claude/charming-turing-ex4qfg`: motor e palco em `src/intro/`, laboratório em `/intro-lab` (só no desenvolvimento e no build de laboratório).
- **Marca:** `omega-site/marca/`, só em PNG. Os originais sobre fundo azul estão em `marca/originais/`.
- **Documentação da intro:** `omega-nexus/docs/brand-intro/` (este repositório).
- **Referência da Atlas:** só local, em `docs/brand-intro/reference/` (ignorada pelo git, porque o repositório é público).

## Pendências abertas

1. **Aprovação da etapa 04** (`architecture.md`): motor próprio sem GSAP, estrutura em `src/intro/`, laboratório em `/intro-lab` e a proteção contra exposição em produção.
2. **Arquivo vetorial original** da marca: quando existir, substitui `vetor-provisorio/` sem mudar a coreografia (os ids são os mesmos).
3. **Azul oficial:** `#0066FF` foi aprovado como azul de trabalho (etapa 02), mas a cor oficial segue sem manual; a alternativa é ≈`#008CFF` (fundo dos originais). Trocar é uma variável única.
4. **Cabeçalho em SVG** (etapa 08): precisa de autorização, porque altera um arquivo da home.
5. **Local da documentação:** a sugestão é manter `docs/brand-intro/` aqui enquanto a intro estiver no laboratório; o código do site aponta para cá.
6. **Teste num celular de verdade:** o laboratório só foi testado no Chromium sem tela. Abrir o `lab:preview -- --host` num celular antes da etapa 05 ajuda a medir o risco 2 do storyboard (desempenho da abertura).
7. **Juntar o branch do `omega-site`:** nada foi para a `main`. Juntar só com autorização (o laboratório não aparece no site publicado, mas o código passa a estar na `main`).

## Registro

### 2026-12-14 · Etapa 04 — arquitetura e laboratório de motion

- **Decisões recebidas:** etapa 03 aprovada ("prossegue conforme recomendação"): storyboard, compacta (3,3 s) como ponto de partida e autorização para criar o laboratório no `omega-site`, numa rota separada.
- **Decisões tomadas nesta etapa** (propostas, aguardando aprovação):
  - Motor próprio, sem GSAP. GSAP 3.15.1 foi conferido (licença gratuita, Flip e CustomEase no pacote; ~42 KB com gzip), mas o movimento já é uma função pura do tempo. Como `estado(t)`, ele é determinístico, testável no Node e cabe em ~8 KB com gzip, com o vetor da marca.
  - O papel do Flip fica com a câmera: o pouso mede o logo real do cabeçalho e calcula o pivô.
  - SVG com `clipPath` (mais barato que `mask`) para a varredura, a frente do nome e o brilho.
  - Separação: ativos (`marca.js`), cenas e tempos (`cenas.js`), motor puro (`motor.js`), desenho (`desenho.js`), relógio (`relogio.js`) e palco (`PalcoIntro.jsx`).
  - Laboratório em `/intro-lab`, só no `npm run dev` e no build de laboratório (`--mode lab`). O CSS da intro fica fora do Tailwind, para o build do site não mudar.
  - O botão "Pular introdução" ganhou fundo azul (sumia sobre o branco do olho no celular).
- **Arquivos no `omega-site`** (branch `claude/charming-turing-ex4qfg`, commit `101d367`):
  - novos: `frontend/src/intro/` (`marca.js`, `cenas.js`, `motor.js`, `desenho.js`, `relogio.js`, `PalcoIntro.jsx`, `intro.css`, `lab.css`, `motor.test.js`), `frontend/src/paginas/IntroLab.jsx`, `frontend/scripts/intro-lab.mjs`;
  - alterados: `frontend/src/App.jsx` (rota condicional), `frontend/src/index.css` (`@source not`), `frontend/package.json` (scripts `lab`, `lab:build`, `lab:preview`, `lab:testar`), `.gitignore` (`dist-lab/`).
- **Arquivos neste repositório:**
  - `docs/brand-intro/architecture.md` (novo);
  - `docs/brand-intro/ferramentas/exportar_marca.cjs` e `capturar_lab_04.cjs` (novos);
  - `docs/brand-intro/capturas/04-lab-quadros-desktop.webp`, `04-lab-quadros-celular.webp`, `04-lab-painel.webp`, `04-lab-compacta-desktop.mp4`, `04-lab-compacta-celular.mp4` (novos);
  - `docs/brand-intro/storyboard.md` (status: aprovado) e `progress.md`.
- **Validação:**
  - `npm test`: 57 testes passam (36 novos). Escalas, pivôs, cobertura da abertura e picos de velocidade (15,1% / 16,9% / 10,7% / 12,0%) iguais aos do storyboard.
  - `npm run lab:testar` (Chromium, 1440×900 e 390×844): todos os testes passam, rodado várias vezes:
    - quadros-chave determinísticos;
    - reprodução no tempo;
    - pausa, velocidade, cenas, pular pelo botão e pelo Esc;
    - fim com a rolagem de volta e limpeza ao sair;
    - movimento reduzido e tela baixa sem o olho do hero.
  - Custo por quadro: 0,05–0,15 ms, com a CPU normal e 4× mais lenta.
  - Build do site comparado com o da `main`: HTML e CSS idênticos; JS com 3 bytes a mais (`!1` na lista de rotas, ignorado pelo React). O build de laboratório roda servido pelo `lab:preview`.
- **Limitações:**
  - Testado só no Chromium sem tela, com emulação de celular. Faltam Safari, Firefox e um celular real.
  - A home continua animando por baixo do palco.
  - Acessibilidade da página por baixo, uma vez por sessão e flag de ativação ficam para a etapa 08.
- **Próximo passo:** com a etapa 04 aprovada, a etapa 05 (formação e revelação do logotipo), no laboratório.

### 2026-12-14 · Etapa 03 — storyboard e timeline

- **Decisões recebidas:** etapa 02 aprovada ("prossegue"): vetor provisório como base, só o olho do logo, invariantes e variáveis, `#0066FF`.
- **Decisões tomadas nesta etapa** (propostas, aguardando aprovação):
  - Sete cenas: C0 palco, C1 corte, C2 recuo, C3 foco, C4 nome (clímax), C5 pouso, C6 abertura. Painéis e padrões ficaram de fora.
  - O foco da pupila passou para E2 (o olho sozinho e grande), porque no tamanho do logo a pupila tem ~37 px e o foco seria invisível. É o único ajuste no conceito da D2.
  - Toda mudança de escala é uma câmera só, com escala uniforme em torno de um pivô; os dois recuos pivotam praticamente na fenda.
  - Frentes de revelação nos ângulos da marca: a varredura inicial é paralela à fenda (46,6°); a do nome, ao corte superior do entalhe (31,4°). A frente em X e a vertical foram testadas e descartadas.
  - Duas versões com os mesmos estados: compacta (3,3 s, recomendada para começar o laboratório) e expressiva (4,85 s).
- **Arquivos:**
  - `docs/brand-intro/storyboard.md` (novo);
  - `docs/brand-intro/capturas/03-quadros-desktop.webp`, `03-quadros-celular.webp`, `03-timeline.webp` (novos);
  - `docs/brand-intro/capturas/03-animatico-compacta-desktop.mp4`, `03-animatico-expressiva-desktop.mp4`, `03-animatico-compacta-celular.mp4` (novos; animáticos de esboço, não a animação final);
  - `docs/brand-intro/ferramentas/storyboard_03.cjs` e `storyboard_03_motor.js` (novos);
  - `docs/brand-intro/progress.md`.
  - O `omega-site` não foi alterado.
- **Validação:**
  - Quadros-chave renderizados do vetor provisório no Chromium, em 1440×900 e 390×844, com a abertura sobre as capturas reais da home.
  - Animáticos conferidos por folhas de contato (um quadro a cada 3 ou 4): sem saltos nem quadros vazios fora do C0.
  - Velocidades medidas no motor: pico do recuo de 15–17% de escala por quadro na compacta e 11–12% na expressiva, a 60 quadros/s.
  - O gerador foi rodado de novo e reproduziu pranchas, linha do tempo e animáticos byte a byte.
- **Limitações:**
  - O animático usa a home como captura parada e não mede desempenho.
  - Tempos e curvas são iniciais e vão ser validados no laboratório (etapa 04).
- **Próximo passo:** com a etapa 03 aprovada, a etapa 04 (arquitetura e laboratório de motion, no `omega-site`, que precisa de autorização para ser alterado).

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

- **Neste repositório:** só documentação, ferramentas, o vetor provisório, capturas e animáticos em `docs/brand-intro/`, além do `.gitignore`. Para desfazer, basta reverter os commits das etapas 01 a 04.
- **No `omega-site`:**
  - o laboratório está só no branch `claude/charming-turing-ex4qfg`, num commit;
  - para desfazer, basta não juntar o branch ou apagá-lo;
  - a `main` e o site publicado não foram tocados.
- **`marca.js`:** é gerado a partir de `vetor-provisorio/` por `ferramentas/exportar_marca.cjs`. Trocar o vetor é rodar o exportador de novo.
