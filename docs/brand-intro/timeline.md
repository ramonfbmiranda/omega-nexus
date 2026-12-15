# Brand Intro Omega Tech — 07 · Tipografia, ritmo e timeline final

**Status:** entregue, aguardando aprovação do usuário · **Data:** 2026-12-14

**Escopo desta etapa:**
- as cenas aprovadas (C0–C6) tocadas como uma peça só, medidas quadro a quadro e ajustadas onde disputavam a atenção;
- a revelação do nome, a única tipografia da peça: o wordmark do logo, sem nenhum texto novo;
- a comparação entre a compacta e a expressiva, com uma recomendação de duração;
- o laboratório com reprodução integral, linha do tempo e testes de reinício, seek e reprodução repetida;
- a home e a entrada real não foram alteradas, e o build do site continua igual ao da `main` (§9).

**Decisões recebidas ao aprovar a etapa 06** (resposta "prossiga seguindo recomendações", em 2026-12-14):
- etapa 06 aprovada, com a escala E3 **pela área da tela** como padrão;
- a regra pela largura fica só como opção no laboratório;
- autorização para a etapa 07.

**Onde está o código:** repositório `ramonfbmiranda/omega-site`, branch `claude/charming-turing-ex4qfg`, commit `b9ad305` (sobre o `e66538b` da etapa 06). Nada foi para a `main` nem foi publicado.

**Duas decisões para aprovar:**
1. **O tempo do nome** (§3): ele passa a começar 0,12 s mais tarde na compacta (0,13 s na expressiva), com uma curva que entra mais depressa. O fim, a pausa e a duração não mudam. É o único ajuste no storyboard. Os tempos antigos continuam no laboratório: `/intro-lab?tempos=storyboard`.
2. **A duração** (§6): a recomendação é a **compacta, de 3,3 s**.

**Figuras e vídeos desta etapa:**
- `capturas/07-ritmo.webp`: as trilhas da linha do tempo e o movimento medido em cada quadro, nas duas versões;
- `capturas/07-transicoes.webp`: um quadro em cada começo e fim de trilha da compacta, no desktop e no celular;
- `capturas/07-nome.webp`: o nome, com os tempos do storyboard e com os da etapa 07, nos mesmos instantes;
- `capturas/07-lab-linha-do-tempo.webp`: o laboratório parado no nome, com a linha do tempo;
- `capturas/07-compacta-x-expressiva-desktop.mp4` e `-celular.mp4`: as duas versões lado a lado, em tempo real;
- `capturas/07-nome-desktop.mp4` e `-celular.mp4`: storyboard × etapa 07, de 1,3 a 2,4 s, a 1/4 da velocidade.

Tudo sai do próprio laboratório, quadro a quadro, por `ferramentas/ritmo_07.py` (que chama `ritmo_07.cjs`) e `ferramentas/painel_07.cjs` (§11).

---

## 1. Uma peça só

As cenas já nasceram ligadas: a intro inteira é uma função do tempo (`estado(plano, t)`), com **uma câmera só**, que recua duas vezes e pousa uma vez, sem cortes. Nesta etapa, a pergunta foi outra: em cada instante, há uma coisa só para olhar?

**Linha do tempo final** (segundos; em negrito, o que mudou nesta etapa):

| Trilha | O que se vê | Compacta | Expressiva |
|---|---|---|---|
| palco | só o azul | 0,00–0,15 | 0,00–0,20 |
| corte | a varredura a 46,6° revela o olho em escala extrema | 0,15–0,50 | 0,20–0,75 |
| recuo | a câmera abre de E3 a E2 | 0,25–1,15 | 0,35–1,60 |
| pupila | o foco: a pupila assenta | 0,95–1,35 | 1,30–1,90 |
| brilho | a mordida do brilho | 1,05–1,40 | 1,45–1,95 |
| recuo 2 | a câmera abre de E2 a E1 | 1,40–2,00 | 1,95–2,85 |
| nome | a frente vertical revela MEGA e TECH | **1,62–2,05** | **2,28–2,95** |
| clímax parado | o lockup inteiro, parado | 2,05–2,30 | 2,95–3,45 |
| pouso | o lockup vai para o logo do cabeçalho | 2,30–2,80 | 3,45–4,10 |
| abertura | a abertura chega à linha do hero | 2,60–2,90 | 3,85–4,25 |
| cobre a tela | a abertura revela a home | 2,90–3,30 | 4,37–4,85 |
| **Total** | | **3,30 s** | **4,85 s** |

**Onde está a atenção** (ver `07-transicoes.webp`):
- **0–0,5 s:** a varredura. A câmera já recua por baixo, mas devagar (a curva parte quase parada), e a varredura é a única borda que anda.
- **0,5–0,95 s:** o recuo. O olho aparece inteiro, e nada mais se mexe.
- **0,95–1,4 s:** o foco. A pupila começa a assentar no fim do recuo; com a câmera parada (a partir de 1,15 s), só a pupila e o brilho mudam, numa área pequena.
- **1,4–2,05 s:** o segundo recuo, com o nome. É a única sobreposição de dois movimentos, e é de propósito: o nome "vem junto" com a câmera. Era também onde os dois disputavam a atenção (§3).
- **2,05–2,3 s:** o clímax parado, para ler.
- **2,3–3,3 s:** o pouso e a abertura, a passagem para a home.

**Antecipação, aceleração e desaceleração** saem das curvas, todas sem *overshoot* (`motion-language.md`):
- os recuos partem quase parados e assentam devagar (`camera` e `camera2`). A partida lenta do primeiro é a antecipação: a imagem começa a "respirar" antes de abrir;
- o nome entra depressa e assenta junto com a câmera (§3);
- o foco é só desaceleração (a pupila chega, não sai);
- o pouso acelera e desacelera (power3.inOut), como um gesto de colocar no lugar.

## 2. Ritmo medido

Para medir o ritmo, cada quadro da intro (a 60 por segundo) foi fotografado no laboratório e comparado com o anterior. A fração de pixels que mudam é o movimento que se vê. Um trecho com menos de 0,1% dos pixels mudando conta como **quase parado** (ver `07-ritmo.webp`).

Trechos quase parados (segundos):

| Trecho | Compacta · desktop | Compacta · celular | Expressiva · desktop | Expressiva · celular |
|---|---|---|---|---|
| palco, antes da varredura | 0,00–0,22 | 0,00–0,20 | 0,00–0,32 | 0,00–0,28 |
| meio do corte | — | — | 0,43–0,48 | — |
| foco, entre os recuos | 1,15–1,40 | 1,15–1,40 | 1,60–1,95 | 1,58–1,95 |
| clímax parado | 2,00–2,30 | 2,00–2,30 | 2,83–3,47 | 2,83–3,47 |
| abertura na linha do hero | 2,87–2,90 | 2,85–2,90 | 4,18–4,37 | 4,18–4,37 |
| **Total** | **0,80 s (24%)** | **0,80 s (24%)** | **1,53 s (32%)** | **1,47 s (30%)** |

Os picos de movimento ficam no primeiro recuo, quando o olho inteiro entra no quadro: 17% dos pixels mudam num quadro no desktop e 15% no celular, na compacta (13% e 11% na expressiva). Com os tempos do storyboard, os trechos parados são os mesmos: o ajuste do nome (§3) não muda o ritmo, só o que se vê dentro do segundo recuo.

**O que é pausa e o que seria tempo morto:**
- **O palco (0–0,22 s):** o azul sozinho, antes de a varredura chegar. Fica, por dois motivos: é o "silêncio" antes do primeiro gesto, e é nele que cai o primeiro desenho do palco, que pode levar até ~130 ms num aparelho lento (pendência 7). Se ele travar, trava no azul liso, onde não se vê.
- **O foco (~1,15–1,40 s na compacta):** a câmera já parou e só a pupila e o brilho assentam, numa área pequena da tela. É a "respiração" entre os dois recuos, com o olho inteiro e quieto. O storyboard pediu ~0,4 s para o foco ser lido como gesto.
- **O clímax parado:** o nome inteiro e parado, para ser lido (o storyboard pede pelo menos 0,25 s).
- **A abertura na linha do hero:** na compacta, 2 ou 3 quadros em que a abertura assenta antes de cobrir a tela, o bastante para a forma do hero ser vista. Na expressiva, é a pausa de 0,12 s do storyboard, somada ao assentamento.

Na compacta, não sobra nenhum trecho parado fora desses quatro, e não há tempo morto para cortar sem tirar uma pausa que a narrativa pede. A expressiva tem um quinto trecho: no desktop, a frente da varredura atravessa um trecho azul, sem forma para revelar, e nada muda por 3 quadros (0,43–0,48 s), um pequeno engasgo no meio do corte. Na compacta, é um quadro só (0,317 s), que não se nota; no celular, nenhum.

**Duplicação de efeitos:** cada elemento aparece uma vez, por um recurso só. A varredura revela o olho, o brilho morde a pupila, a frente vertical revela o nome e a abertura revela a home. Nenhum efeito se repete.

**Movimentos que disputavam a atenção:** um só, o nome contra o segundo recuo, corrigido no §3. O pouso e a abertura também se sobrepõem, mas no mesmo sentido: a abertura sai de trás do logo que pousa. Ficam como estão, porque é a ligação com a home real, que é da etapa 08 (§4).

## 3. O nome: o único ajuste no storyboard (decisão para aprovar)

**O problema.** No storyboard, o nome começava 0,10 s depois do segundo recuo (1,50 s na compacta), com a curva power3.inOut. Com o motor real:
- a frente chegava ao M com **88%** do zoom do segundo recuo ainda por fazer na compacta (79% na expressiva). O M aparecia enorme, maior do que vai ficar, enquanto a câmera ainda corria;
- a primeira haste do M ficava **5 quadros** sozinha ao lado do olho na compacta (7,5 na expressiva). O que se lia era "OI", e depois "ON": letras que não existem na marca, numa peça que é sobre o nome.

**O ajuste.** O nome passa a começar logo depois do pico de velocidade do segundo recuo, quando metade do zoom já foi feita:
- compacta: **1,62–2,05 s** (era 1,50–2,05);
- expressiva: **2,28–2,95 s** (era 2,15–2,95);
- curva `cubic-bezier(.3, 0, .2, 1)` no lugar da power3.inOut: entra depressa pela primeira haste do M e assenta devagar, junto com a câmera.

O fim do nome não mudou. A pausa, o pouso, a abertura e as durações ficam iguais.

Os tempos são os mesmos no desktop e no celular. Em cada célula, compacta · expressiva:

| | Storyboard | Etapa 07 |
|---|---|---|
| Pico de velocidade do segundo recuo | 1,614 · 2,272 s | igual |
| A frente chega ao M | 1,538 · 2,206 s | **1,628 · 2,293 s** |
| Zoom do segundo recuo ainda por fazer | 88% · 79% | **52% · 52%** |
| Altura do M quando aparece, no desktop | 329 · 280 px | **178 · 178 px** |
| Altura do M quando aparece, no celular | 139 · 120 px | **80 · 80 px** |
| A primeira haste do M sozinha ao lado do olho ("OI") | 5,1 · 7,5 quadros | **2,0 · 3,3 quadros** |
| Da haste ao vértice do meio do M ("ON") | 3,1 · 4,6 quadros | **1,5 · 2,4 quadros** |
| O nome inteiro (o A completo) | 2,012 · 2,895 s | 2,029 · 2,917 s |
| Clímax parado, com o nome inteiro | 0,29 · 0,56 s | 0,27 · 0,53 s |

Em 2 quadros (33 ms) na compacta, ou 3,3 (55 ms) na expressiva, a haste não chega a ser lida como letra: o que se vê é o M entrando. O nome continua inteiro antes do fim do recuo 2 e com mais de 0,25 s parado, como o storyboard pede.

**Por que não outras saídas:**
- *Começar o nome ainda mais tarde:* com o mesmo fim, a frente ficaria mais rápida e passaria a ser um risco, e não uma revelação. Com o fim mais tarde, o clímax parado encolheria.
- *Revelar o nome por palavra (MEGA inteiro, depois TECH):* seria um segundo recurso, um "aparecer" sem direção, e o storyboard aprovou a frente.
- *Mexer no recuo:* o recuo tem o pico de 15–17% por quadro aprovado; mudar a câmera mexeria em tudo o que vem depois.

**A revelação tipográfica:**
- **Só a marca:** a tipografia da peça é o wordmark do logo, `[olho]MEGA` com TECH embaixo, desenhado pelo vetor da marca (o mesmo do cabeçalho). Não há fonte, slogan nem texto inventado.
- **Máscara de texto:** a frente vertical é um recorte (`clipPath`) que anda da esquerda para a direita, na direção da leitura. Como segue as hastes das letras, cada letra entra como uma peça, sem cunhas: M, E, G, A, com TECH logo atrás.
- **Forma intacta:** a máscara só esconde ou mostra; a letra nunca é deformada, escalada sozinha ou desenhada em partes.

**Figuras:** `07-nome.webp` (quadros a cada 1/30 s) e `07-nome-desktop.mp4` / `07-nome-celular.mp4` (a 1/4 da velocidade).

## 4. Transições

`07-transicoes.webp` mostra um quadro em cada começo e fim de trilha da compacta, no desktop e no celular. Os pontos de contato:
- **palco → corte:** a primeira forma branca entra pela borda da tela, na diagonal da varredura;
- **corte → recuo:** o recuo começa no meio da varredura, ainda lento, e por isso a varredura continua sendo o que se vê;
- **recuo → foco:** a pupila começa a assentar 0,2 s antes de a câmera parar, e o foco já está em andamento quando a câmera para;
- **foco → segundo recuo:** o brilho termina exatamente quando o recuo 2 começa;
- **recuo 2 → nome:** ver o §3;
- **nome → pausa → pouso:** a câmera para em 2,00 s, o nome termina de assentar em 2,05 s e o lockup fica parado até o pouso;
- **pouso → abertura:** a abertura começa quando ainda falta 15–20% do caminho do logo até o cabeçalho. Uma sobreposição de 0,2 s, no mesmo sentido. Fica para a etapa 08 (pendência 8), porque a home real pode mudar a medida do logo e a abertura.

## 5. Contraste, lampejos e som

- **Sem som:** a intro não tem áudio nem vídeo. Nada toca sozinho.
- **Contraste da marca:** branco sobre o azul `#0066FF`, 4,8:1.
- **Lampejos:** a luminância média da tela foi medida em cada quadro. Conta como lampejo um par de variações opostas de pelo menos 0,1, com a ponta escura abaixo de 0,8, como no WCAG 2.3.1, aplicado à tela inteira (mais rigoroso que o critério de área do WCAG).

Na compacta (a expressiva tem as mesmas variações, mais lentas):

| | Desktop | Celular |
|---|---|---|
| Clareia: o olho cresce | +0,39, de 0 a 0,63 s | +0,47, de 0 a 0,55 s |
| Escurece: os recuos e o pouso devolvem o azul | −0,38, até 2,60 s | −0,46, até 2,62 s |
| Clareia: a home aparece | +0,67, até 3,30 s | +0,61, até 3,30 s |
| Lampejos (pares opostos) no pior segundo | 1 | 1 |
| Maior variação de um quadro para o outro | 0,054 | 0,071 |

Luminância relativa média da tela, de 0 (preto) a 1 (branco).

O limite do WCAG é de 3 lampejos por segundo. A tela clareia uma vez (o olho cresce), escurece uma vez (os recuos e o pouso devolvem o azul) e clareia de novo no fim (a home é clara). Cada passagem leva centenas de milissegundos, nunca um salto de um quadro.

## 6. Compacta × expressiva (decisão para aprovar)

São as mesmas cenas, os mesmos estados e o mesmo ajuste do nome; muda só o tempo. Vídeos lado a lado em tempo real: `07-compacta-x-expressiva-desktop.mp4` e `-celular.mp4`.

| | Compacta | Expressiva |
|---|---|---|
| Duração | **3,30 s** | 4,85 s |
| Tela quase parada (desktop · celular) | 0,80 · 0,80 s (24%) | 1,53 · 1,47 s (32% · 30%) |
| Tela em movimento (desktop) | 2,50 s | 3,32 s |
| Pico de movimento: pixels que mudam num quadro (desktop · celular) | 17% · 15% | 13% · 11% |
| Pico de escala do recuo por quadro (storyboard, §5) | 15–17% | 11–12% |
| A frente chega ao M | 1,63 s | 2,29 s |
| O nome inteiro | 2,03 s | 2,92 s |
| Clímax parado com o nome inteiro | 0,27 s | 0,53 s |
| Quadros parados no meio da varredura (desktop) | 1 | 3 |
| Pausa na linha do hero | 2–3 quadros | 0,19 s |

**Recomendação: a compacta, de 3,3 s.**
- A expressiva leva 1,55 s a mais e não mostra nada novo: as mesmas cenas, mais devagar, com 0,73 s a mais de tela quase parada (0,67 s no celular). Na reprodução lado a lado, a compacta chega à home quando a expressiva ainda está no clímax parado.
- O pico de escala da compacta (15–17% por quadro) foi o ponto a verificar desde o storyboard. Nas medidas e nos vídeos, o recuo é um gesto contínuo: o pico dura poucos quadros, entre uma partida e uma chegada lentas, sem quadro parado no meio. Não encontrei motivo para esticar a peça, mas essa leitura é de quem aprova: os vídeos lado a lado estão em tempo real.
- A intro é vista uma vez por sessão, antes do conteúdo; o guia pede impacto sem espera excessiva.

A expressiva continua no laboratório (`?versao=expressiva`) e pode virar a versão de uma ocasião especial, sem mudar o código.

## 7. Acessibilidade

- **O palco não é lido por leitores de tela** (`aria-hidden`): é decoração.
- **O nome da marca é anunciado uma vez só,** pelo logo real do cabeçalho (`alt="Omega Tech"`), que é onde a intro termina.
- **Pular:** o botão "Pular introdução" (teclado e toque) e o Esc. O pulo comprime a abertura em 0,35 s.
- **Movimento reduzido:** o lockup parado e o palco sai por opacidade, em 0,9 s, sem escala nem varredura (storyboard §7). Não mudou nesta etapa.
- **Fica para a etapa 08:** a página por baixo do palco, enquanto ele está na tela, e uma vez por sessão.

## 8. O laboratório

`/intro-lab` (só no `npm run dev` e no build de laboratório; ver `architecture.md`, §4). Figura: `07-lab-linha-do-tempo.webp`.
- **Reprodução integral:** "Tocar" toca do ponto atual até o fim; "Reiniciar" (R) volta ao zero e toca a peça inteira; "Laço" repete sem parar.
- **Linha do tempo:** as trilhas da versão, com um cursor no tempo atual. Liga sozinha a partir de 640 px de largura.
- **Tempos:** "etapa 07 (padrão)" ou "storyboard (etapa 03)", para comparar o nome ao vivo. Também na URL: `&tempos=storyboard`.

## 9. Validação

- **Testes do motor** (`npm test`): 69 passam (5 novos).
  - Em cada versão e tela, o nome entra depois do pico do recuo 2, com metade do zoom por fazer (±5%). A haste do M fica sozinha por no máximo 2,1 quadros (compacta) ou 3,5 (expressiva), e o nome termina antes da pausa. Com os tempos do storyboard, o teste falha.
  - Os tempos do storyboard só mudam o nome, e a duração é a mesma.
- **Testes no navegador** (`npm run lab:testar`, Chromium, 1440×900 e 390×844): 53 verificações passam. Novas, em cada tela:
  - reiniciar no meio volta ao zero e toca a intro inteira;
  - seek durante a reprodução para no ponto, e tocar segue dali até o fim;
  - depois do fim, voltar a um ponto mostra o palco de novo;
  - três reproduções seguidas têm a mesma duração e pedem um quadro por quadro, sem acumular laços de animação; no fim, a home fica livre;
  - em laço, a intro recomeça sozinha; sem laço, termina;
  - `?tempos=storyboard` volta ao nome do storyboard.
- **Ritmo e lampejos:** `ritmo_07.py`, nas três variantes e duas telas (§2, §3, §5).
- **Build do site** comparado com o da `main`: igual ao das etapas 04 a 06 (HTML e CSS idênticos; JS com 3 bytes a mais, `!1` na lista de rotas).

## 10. Limitações

- Testado só no Chromium sem tela, com emulação de celular. Faltam Safari, Firefox e um celular real (pendência 5).
- A medida de movimento conta pixels que mudam; não é um modelo da percepção. Serve para achar trechos parados e picos, não para dar nota à peça.
- Os lampejos foram medidos na tela inteira; o critério de área do WCAG não foi aplicado (a medida é mais rigorosa).
- O pouso e a abertura ficaram como estavam (§4); a ligação com a home real é da etapa 08.
- O vetor continua provisório (pendência 2).

## 11. Como reproduzir

No `omega-site/frontend`, com o laboratório aberto (`npm run dev`):

```sh
# ritmo, nome, lampejos, pranchas e vídeos (uns 7 minutos; precisa de numpy, pillow e ffmpeg com libx264)
# com RITMO_REUSAR=1, reaproveita os quadros já fotografados e refaz só as contas, as pranchas e os vídeos
python <omega-nexus>/docs/brand-intro/ferramentas/ritmo_07.py <omega-site> <saída> http://127.0.0.1:5173

# o laboratório com a linha do tempo, parado no nome
node <omega-nexus>/docs/brand-intro/ferramentas/painel_07.cjs http://127.0.0.1:5173 <saída>/lab.png 1.75
```

**Prévia fora do site** (pendência 9 de `progress.md`): o laboratório em `nexus.omegadevelopment.com.br`, num Worker do Cloudflare separado do site (`omega-nexus-previa`), só de arquivos estáticos, com `noindex` em tudo e a raiz levando a `/intro-lab`. O build e a configuração ficam no branch do laboratório no `omega-site` (privado): `npm run lab:previa` gera `dist-previa/`, e `wrangler.previa.jsonc` publica. Assim o build não sai do repositório privado.

Publicação pelo GitHub (Workers Builds), num Worker `omega-nexus-previa` ligado ao `omega-site`:
- branch: `claude/charming-turing-ex4qfg`; pasta raiz: `frontend`;
- build: `npm run lab:previa`;
- deploy: `npx wrangler@4 deploy --config wrangler.previa.jsonc`;
- domínio: `nexus.omegadevelopment.com.br`, em Settings > Domains & Routes (uma vez).

```sh
# no omega-site/frontend: montar e conferir localmente
npm run lab:previa
npx wrangler@4 dev --config wrangler.previa.jsonc
node <omega-nexus>/docs/brand-intro/ferramentas/previa_07.cjs http://127.0.0.1:8787 /
# depois de publicado
node <omega-nexus>/docs/brand-intro/ferramentas/previa_07.cjs https://nexus.omegadevelopment.com.br /
```

O `previa_07.cjs` confere, no desktop e no celular: o laboratório abre, o logo do cabeçalho carrega e é medido, a página pede para não ser indexada (também no cabeçalho HTTP), a intro toca até o fim, nenhum pedido dá erro e a raiz leva ao laboratório. Para uma subpasta de outro site estático, `ferramentas/montar_previa_07.py <omega-site> <saída>` monta o pacote com os caminhos das imagens ajustados, e o mesmo `previa_07.cjs` (com a subpasta) confere também que a página inicial do site anfitrião não carrega nada dela. Para tirar a prévia do ar: apagar o Worker `omega-nexus-previa` no painel do Cloudflare.

No laboratório:
- `/intro-lab?t=1.7&auto=0` e `/intro-lab?tempos=storyboard&t=1.7&auto=0` mostram o mesmo instante com os dois tempos do nome;
- `/intro-lab?versao=expressiva` toca a expressiva;
- `/intro-lab?velocidade=0.25` toca a 1/4 da velocidade.

## 12. Rollback

- **Só o nome:** em `src/intro/cenas.js`, voltar `nome` a `[1.5, 2.05]` e `[2.15, 2.95]` e acrescentar `curvaNome: 'p3io'` nas duas versões, que é exatamente o que `TEMPOS_STORYBOARD` faz.
- **A etapa inteira:** reverter o commit `b9ad305` no branch do `omega-site`. O laboratório volta ao estado da etapa 06 (`e66538b`). Neste repositório, reverter o commit da etapa 07.
- A `main` e o site publicado não foram tocados.
