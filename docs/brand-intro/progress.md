# Brand Intro Omega Tech — Progresso

**Última atualização:** 2026-12-14
**Estado atual:** etapas 01 a 06 aprovadas; etapa 07 (ritmo e timeline final) entregue e **aguardando aprovação**, com duas decisões a confirmar: o ajuste do tempo do nome e a duração (compacta, 3,3 s, recomendada). O laboratório está no `omega-site`, só no branch `claude/charming-turing-ex4qfg`; a home, a `main` e o site publicado não mudaram. A pedido do usuário, a integração na home (etapa 08) fica para depois: antes, a intro vai ser conferida numa prévia em `nexus.omegadevelopment.com.br`, um Worker do Cloudflare só para isso, que está pronta e testada mas ainda não publicada (pendência 9).

## Etapas

| # | Etapa | Status | Artefato |
|---|---|---|---|
| 01 | Direção criativa | **Aprovada:** D2 · Abertura (2026-12-14) | `creative-direction.md` |
| 02 | Geometria e identidade em movimento | **Aprovada** (2026-12-14) | `motion-language.md`, `vetor-provisorio/`, `ferramentas/` |
| 03 | Storyboard e timeline | **Aprovada:** compacta (3,3 s) como ponto de partida (2026-12-14) | `storyboard.md`, `capturas/03-*` |
| 04 | Arquitetura e laboratório de motion | **Aprovada** (2026-12-14) | `architecture.md`, `capturas/04-*`; código em `omega-site/frontend/src/intro/` |
| 05 | Formação e revelação do logotipo | **Aprovada:** frente do nome vertical (2026-12-14) | `logo-formation.md`, `capturas/05-*`; código em `omega-site/frontend/src/intro/` |
| 06 | Composições, padrões e transformações | **Aprovada:** E3 pela área da tela (2026-12-14) | `compositions.md`, `capturas/06-*`; código em `omega-site/frontend/src/intro/` |
| 07 | Tipografia, ritmo e timeline final | Entregue; aguardando aprovação | `timeline.md`, `capturas/07-*`; código em `omega-site/frontend/src/intro/` |
| 08 | Transição orgânica para a página inicial | Não iniciada | — |
| 09 | Refinamento visual e testes | Não iniciada | `qa.md` |
| 10 | Finalização e possibilidade de reuso | Não iniciada | — |

## Onde está cada coisa

- **Site:** repositório `ramonfbmiranda/omega-site` (privado), pasta `frontend/`. A implementação acontece lá, no branch `claude/charming-turing-ex4qfg`: motor e palco em `src/intro/`, laboratório em `/intro-lab` (só no desenvolvimento e no build de laboratório).
- **Marca:** `omega-site/marca/`, só em PNG. Os originais sobre fundo azul estão em `marca/originais/`.
- **Documentação da intro:** `omega-nexus/docs/brand-intro/` (este repositório).
- **Referência da Atlas:** só local, em `docs/brand-intro/reference/` (ignorada pelo git, porque o repositório é público).

## Pendências abertas

1. **Aprovação da etapa 07** (`timeline.md`): o novo tempo do nome (§3) e a duração. A recomendação é a compacta, de 3,3 s (§6). Os tempos do storyboard continuam no laboratório (`?tempos=storyboard`), e voltar a eles é trocar os tempos e a curva do nome em `cenas.js` (`timeline.md`, §12).
2. **Arquivo vetorial original** da marca: quando existir, substitui `vetor-provisorio/` sem mudar a coreografia (os ids são os mesmos). É o que resolve o desvio que sobra nas quinas de TECH (até 4 px no tamanho da fonte; ver `logo-formation.md`, §5).
3. **Azul oficial:** `#0066FF` foi aprovado como azul de trabalho (etapa 02), mas a cor oficial segue sem manual; a alternativa é ≈`#008CFF` (fundo dos originais). Trocar é uma variável única.
4. **Cabeçalho em SVG** (etapa 08): precisa de autorização, porque altera um arquivo da home.
5. **Teste num celular de verdade:** o laboratório só foi testado no Chromium sem tela. Abrir o `lab:preview -- --host` num celular ajuda a medir o risco 2 do storyboard (desempenho da abertura) e a ver a formação na tela real.
6. **Juntar o branch do `omega-site`:** nada foi para a `main`. Juntar só com autorização (o laboratório não aparece no site publicado, mas o código passa a estar na `main`).
7. **Primeiro quadro longo** (etapa 08): o primeiro desenho do palco leva até ~130 ms com a CPU 4× mais lenta. A tela ainda é azul lisa, então não se vê, mas atrasa a largada (`compositions.md`, §7).
8. **Pouso e abertura se sobrepõem** (etapa 08): a abertura começa quando ainda falta 15–20% do caminho do logo até o cabeçalho. Não disputa a atenção no laboratório, mas é a ligação com a home real e vai ser revista lá (`timeline.md`, §4).
9. **Prévia em `nexus.omegadevelopment.com.br`** (pedidos do usuário em 2026-12-15: conferir a intro fora do `omega-site` antes de levá-la à home; primeiro no domínio do site da Sylvana, depois num subdomínio próprio no Cloudflare). Um Worker separado do site, `omega-nexus-previa`, só de arquivos estáticos: a raiz leva a `/intro-lab` e tudo sai com `noindex`. O build (`npm run lab:previa`) e a configuração (`wrangler.previa.jsonc`) estão no branch do laboratório no `omega-site` (`c7b5b62`). Foi testado localmente com o `wrangler dev` e num build limpo, como o do Cloudflare. Esta sessão não alcança a API do Cloudflare, então a publicação vai pelo GitHub: falta criar no painel do Cloudflare o Worker ligado ao `omega-site` (Workers Builds) e ligar o domínio (`timeline.md`, §11). O build não vai para o `omega-nexus`, que é público. A tentativa no domínio da Sylvana não publicou nada: o push foi recusado por falta de acesso ao repositório dela, e o site dela não mudou.

## Registro

### 2026-12-14 · Etapa 07 — tipografia, ritmo e timeline final

- **Decisões recebidas:** etapa 06 aprovada ("prossiga seguindo recomendações"), com a escala E3 pela área da tela como padrão; a regra pela largura fica só como opção no laboratório.
- **Decisões tomadas nesta etapa** (propostas, aguardando aprovação):
  - **O nome começa mais tarde** (1,62 s na compacta, 2,28 s na expressiva; eram 1,50 e 2,15), com a curva `cubic-bezier(.3, 0, .2, 1)`. No storyboard, na compacta, o M aparecia com 88% do zoom do segundo recuo por fazer, e a primeira haste dele ficava 5 quadros sozinha ao lado do olho, lida como "OI". Agora chega com ~52% por fazer, e a haste passa em 2 quadros. O fim, a pausa e a duração não mudam. É o único ajuste no storyboard, e os tempos antigos continuam no laboratório (`?tempos=storyboard`).
  - **As pausas ficam:** o palco (buffer do primeiro quadro), o foco entre os dois recuos, o clímax parado e o assentamento na linha do hero. Fora delas, a compacta não tem tempo morto.
  - **Duração: a compacta, de 3,3 s.** A expressiva leva 1,55 s a mais, com 0,73 s a mais de tela quase parada, e não mostra nada novo.
  - A tipografia é só o wordmark do logo, revelado pela frente vertical (uma máscara), sem texto novo. A intro não tem som, e a medida de lampejos fica abaixo do limite do WCAG.
  - O pouso e a abertura se sobrepõem 0,2 s; ficam para a etapa 08 (pendência 8).
- **Arquivos no `omega-site`** (branch `claude/charming-turing-ex4qfg`, commit `b9ad305`):
  - alterados: `frontend/src/intro/cenas.js` (tempos do nome, `TEMPOS_STORYBOARD`, `temposDe`), `motor.js` (curva `nome`), `motor.test.js` (5 testes novos), `PalcoIntro.jsx` (prop `tempos`), `lab.css` (linha do tempo), `frontend/src/paginas/IntroLab.jsx` (seletor "Tempos", linha do tempo, `&tempos=`) e `frontend/scripts/intro-lab.mjs` (reinício, seek, reprodução repetida, laço e tempos).
- **Arquivos neste repositório:**
  - `docs/brand-intro/timeline.md` (novo);
  - `docs/brand-intro/ferramentas/ritmo_07.py`, `ritmo_07.cjs` e `painel_07.cjs` (novos);
  - `docs/brand-intro/capturas/07-ritmo.webp`, `07-transicoes.webp`, `07-nome.webp`, `07-lab-linha-do-tempo.webp`, `07-compacta-x-expressiva-desktop.mp4`, `07-compacta-x-expressiva-celular.mp4`, `07-nome-desktop.mp4` e `07-nome-celular.mp4` (novos);
  - `docs/brand-intro/storyboard.md` (nota na C4 e na linha do tempo), `architecture.md` (seletor "Tempos", linha do tempo, `&tempos=`), `compositions.md` (status aprovado) e `progress.md`.
- **Validação:**
  - `npm test`: 69 testes passam (5 novos). O teste novo do nome falha com os tempos do storyboard.
  - `npm run lab:testar`: 53 verificações passam, com reinício, seek, três reproduções seguidas (um pedido de quadro por quadro), laço e `?tempos=storyboard`.
  - Ritmo e lampejos medidos quadro a quadro nas três variantes e duas telas (`ritmo_07.py`).
  - Build do site comparado com o da `main`: igual ao das etapas 04 a 06.
- **Limitações:**
  - só Chromium sem tela;
  - a medida de movimento conta pixels, não modela a percepção;
  - o pouso e a abertura não foram revistos (etapa 08).
- **Próximo passo:** com a etapa 07 aprovada (e a duração decidida), a etapa 08: transição orgânica para a página inicial. É a primeira que altera a home, então precisa de autorização.

### 2026-12-14 · Etapa 06 — composições

- **Decisões recebidas:** etapa 05 aprovada ("prossegue conforme recomendações"), com a frente do nome vertical como padrão; a de 31,4° fica só como opção no laboratório.
- **Decisões tomadas nesta etapa** (aprovadas em 2026-12-14):
  - Sem painéis, repetição, padrões ou ondas extras: o storyboard aprovado os excluiu. O desenvolvimento ficou em escala ampla, recortes, espaço negativo e contraste, dentro das cenas aprovadas.
  - **Escala E3 pela área da tela:** o olho com 4,1 × √(W·H) de largura, de modo que a tela mostra sempre ~3.513 unidades² da marca. Nas duas telas do storyboard, muda 1%. Em 11 telas, a regra antiga variava 3× a área vista: o tablet em pé lia o olho já no corte, a ultralarga fazia um recuo de 9,1× com pico de 18,5% por quadro, e havia um salto de quase 2× em 640 px. A regra antiga continua no laboratório.
  - Os recortes (`clipPath`) ficam: juntos, custam ~0,1 ms de pintura por quadro.
  - Densidade do celular em pé (56% de branco no Q2) mantida: é a composição aprovada.
- **Arquivos no `omega-site`** (branch `claude/charming-turing-ex4qfg`, commit `e66538b`):
  - alterados: `frontend/src/intro/motor.js` (`REGRAS_E3`, `REGRA_E3_PADRAO`, opção `regraE3`), `motor.test.js` (2 testes novos), `PalcoIntro.jsx` (prop `regraE3`), `frontend/src/paginas/IntroLab.jsx` (seletor "Escala E3" e `&e3=`) e `frontend/scripts/intro-lab.mjs` (2 verificações novas por tela).
- **Arquivos neste repositório:**
  - `docs/brand-intro/compositions.md` (novo);
  - `docs/brand-intro/ferramentas/composicoes_06.py`, `composicoes_06.cjs` e `custo_06.cjs` (novos);
  - `docs/brand-intro/capturas/06-composicoes.webp` e `06-e3-largura-x-area.webp` (novos);
  - `docs/brand-intro/storyboard.md` (nota na tabela de escalas e no §6), `architecture.md` (seletor e parâmetro `e3`) e `progress.md`.
- **Validação:**
  - Matriz de 11 telas × 2 regras, com 7 quadros-chave e 61 quadros do desenvolvimento cada: nenhuma lasca persiste, e as soltas duram no máximo 2 quadros seguidos.
  - Pico de escala por quadro em até 16,8% com a regra nova, dentro dos 15–17% aprovados.
  - `npm test`: 64 testes passam (2 novos).
  - `npm run lab:testar`: 39 verificações passam. A nova verificação do padrão falha com a regra antiga.
  - Build do site comparado com o da `main`: igual ao das etapas 04 e 05.
- **Limitações:**
  - só Chromium sem tela;
  - CPU lenta emulada, não um aparelho fraco de verdade;
  - o primeiro quadro longo fica para a etapa 08.
- **Próximo passo:** com a etapa 06 aprovada (e a regra de E3 decidida), a etapa 07: tipografia, ritmo e timeline final.

### 2026-12-14 · Etapa 05 — formação e revelação do logotipo

- **Decisões recebidas:** etapa 04 aprovada ("pode seguir conforme recomendações"): arquitetura, laboratório e a documentação mantida neste repositório (era a pendência 5, resolvida).
- **Decisões tomadas nesta etapa** (aprovadas em 2026-12-14):
  - Técnica: recortes (`clipPath`) e escala uniforme sobre as formas preenchidas do vetor. `stroke-dashoffset` foi descartado (não há traços na marca) e morphing também (deformaria a marca).
  - Brilho sem tempo morto: o círculo só existe a partir do início do brilho e surge 1 unidade antes de encostar na pupila. A mordida passa de 1,145 s para 1,094 s.
  - **Frente do nome vertical** no lugar da de 31,4°. A de 31,4° mostrava a quina de cima do M solta ao lado do olho por ~0,15 s. A comparação estava prevista no storyboard (risco 7), e a de 31,4° continua no laboratório.
  - A frente do nome parte 1 unidade antes do M: parada na borda dele, deixava uma linha fraca de 1 px ao lado do olho.
  - Alinhamento pela caixa, não pelo centro de massa. O cabeçalho do pouso também é alinhado pela caixa, e um ajuste óptico viraria um deslize lateral.
- **Arquivos no `omega-site`** (branch `claude/charming-turing-ex4qfg`, commit `2500808`):
  - alterados: `frontend/src/intro/motor.js`, `motor.test.js`, `cenas.js` (comentário), `PalcoIntro.jsx` (frente padrão), `frontend/src/paginas/IntroLab.jsx` (frente padrão no painel) e `frontend/scripts/intro-lab.mjs` (dois testes novos).
- **Arquivos neste repositório:**
  - `docs/brand-intro/logo-formation.md` (novo);
  - `docs/brand-intro/ferramentas/formacao_05.cjs`, `fidelidade_05.py` e `fidelidade_05.cjs` (novos);
  - `docs/brand-intro/capturas/05-formacao-desktop.webp`, `05-formacao-celular.webp`, `05-foco-pupila.webp`, `05-frente-nome-desktop.webp`, `05-frente-nome-celular.webp`, `05-fidelidade.webp`, `05-formacao-lenta-desktop.mp4` e `05-formacao-lenta-celular.mp4` (novos);
  - `docs/brand-intro/storyboard.md` (nota na C4 e no risco 7), `architecture.md` (status aprovado; frente padrão no painel) e `progress.md`.
- **Validação:**
  - Fidelidade em escala 1:1 sobre o PNG original:
    - olho IoU 0,989 e lockup IoU 0,985, com desvio de borda médio de 0,2 px;
    - laboratório × vetor: IoU 0,9998;
    - o desvio que sobra é do vetor provisório, nas quinas de TECH.
  - A etapa 02 registrou o lockup com IoU 0,962 por meio pixel de convenção: o vetor foi medido nos centros dos pixels.
  - `npm test`: 62 testes passam (5 novos).
  - `npm run lab:testar`: 35 verificações passam. As quatro novas conferem que nada do nome nem do brilho aparece antes da hora; cada uma falha com o comportamento antigo.
  - Build do site comparado com o da `main`: igual ao da etapa 04 (HTML e CSS idênticos; JS com 3 bytes a mais).
- **Limitações:**
  - vetor provisório;
  - só Chromium sem tela;
  - pouso e abertura não revisados nesta etapa.
- **Próximo passo:** com a etapa 05 aprovada (e a frente do nome decidida), a etapa 06: composições, padrões e transformações.

### 2026-12-14 · Etapa 04 — arquitetura e laboratório de motion

- **Decisões recebidas:** etapa 03 aprovada ("prossegue conforme recomendação"): storyboard, compacta (3,3 s) como ponto de partida e autorização para criar o laboratório no `omega-site`, numa rota separada.
- **Decisões tomadas nesta etapa** (aprovadas em 2026-12-14):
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
- **Decisões tomadas nesta etapa** (aprovadas em 2026-12-14):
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
- **Decisões tomadas nesta etapa** (aprovadas em 2026-12-14):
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

- **Neste repositório:** só documentação, ferramentas, o vetor provisório, capturas e animáticos em `docs/brand-intro/`, além do `.gitignore`. Para desfazer, basta reverter os commits das etapas 01 a 07.
- **No `omega-site`:**
  - o laboratório está só no branch `claude/charming-turing-ex4qfg`, em quatro commits (`101d367` da etapa 04, `2500808` da etapa 05, `e66538b` da etapa 06 e `b9ad305` da etapa 07);
  - para voltar só a frente do nome à de 31,4°, basta trocar `FRENTE_PADRAO` em `src/intro/motor.js`;
  - para voltar só a escala E3 à regra do storyboard, basta trocar `REGRA_E3_PADRAO` para `'largura'` no mesmo arquivo;
  - para voltar só o nome aos tempos do storyboard, basta usar em `src/intro/cenas.js` os valores de `TEMPOS_STORYBOARD` (`timeline.md`, §12);
  - para desfazer, basta não juntar o branch ou apagá-lo;
  - a `main` e o site publicado não foram tocados.
- **`marca.js`:** é gerado a partir de `vetor-provisorio/` por `ferramentas/exportar_marca.cjs`. Trocar o vetor é rodar o exportador de novo.
