# Brand Intro Omega Tech — 02 · Geometria e identidade em movimento

**Status:** proposta, aguardando aprovação do usuário · **Data:** 2026-12-14
**Escopo desta etapa:**
- inventário da marca;
- vetor provisório (autorizado);
- anatomia e técnicas;
- gramática de movimento;
- riscos.

Nada foi alterado no `omega-site` e a intro não foi implementada.

**Decisões recebidas ao aprovar a etapa 01** (resposta "sim, prossegue", em 2026-12-14):
- **D2 · Abertura aprovada.**
- **Vetorização provisória autorizada.** O usuário não enviou arquivo original, e a resposta foi lida como autorização para a opção (b): redesenhar em vetor a partir dos PNG, como provisório. Se a leitura estiver errada, basta descartar `vetor-provisorio/`; nada mais depende dele.
- **Cor:** sem resposta. Hipótese de trabalho reversível: **`#0066FF`**, o azul do cabeçalho com que a intro precisa casar.

Figuras desta etapa:
- `capturas/02-anatomia.webp`: partes, ângulos, focos e os dois olhos;
- `capturas/02-proporcoes.webp`: o logo com as guias medidas;
- `capturas/02-enquadramentos.webp`: candidatos à escala extrema e checagem de suavidade a ~14×;
- `vetor-provisorio/validacao/*.png`: sobreposição do vetor com o PNG.

---

## 1. Inventário

### 1.1 Ativos de marca existentes (`omega-site`)

| Arquivo | O que é | Tamanho | Onde o site usa |
|---|---|---|---|
| `marca/originais/olho-fundo-azul.png` | olho avulso, fundo ≈ `#008CFF` | 1254×1254 | — (é a fonte do `olho-branco.png`) |
| `marca/originais/logo-fundo-azul.png` | `[olho]MEGA` + TECH, fundo ≈ `#0287FE` | 1678×937 | — (é a fonte do `omega-branco.png`) |
| `marca/olho-branco.png`, `olho-azul.png` | olho avulso recortado (branco / `#0066FF`) | 240×177 | esfera "Órbita" do hero; também na Sobre, em Serviços, no Perfil e nos blocos |
| `marca/omega-branco.png`, `omega-azul.png` | logo recortado (branco / `#0066FF`) | 720×158 | cabeçalho (164×36 px no desktop, 146×32 no celular), rodapé e Perfil |
| `marca/avatar/*` | avatares do e-mail | 1000×1000 | fora do site |
| `public/videos/marca/omega-abertura.mp4` | vídeo da Sobre (olho → MEGA → TECH) | 848×478, 10 s | Sobre |

Os arquivos de `frontend/public/marca/` são idênticos aos de `marca/` (mesmo MD5).

Conferi por sobreposição, com escala livre:
- `olho-branco.png` **é o olho avulso** (IoU 0,992, escala uniforme);
- `omega-branco.png` **é o logo original**, mas **cerca de 1% achatado na vertical** (IoU 0,963; razão de escala vertical/horizontal 0,990).

**Não existem:** arquivo vetorial (SVG, AI, PDF ou Figma), manual de marca, área de proteção, tamanho mínimo, lista de variantes aprovadas nem definição da cor oficial.

### 1.2 Cores

| Cor | Onde | Papel na intro |
|---|---|---|
| `#0066FF` (`--color-omega`) | cabeçalho, fundo do site, PNG do site | **palco** (hipótese de trabalho) |
| `#FFFFFF` | formas da marca | **formas** |
| ≈ `#008CFF` / `#0287FE` | fundo dos PNG originais | não usada até a cor oficial ser definida |
| ciano, violeta, tinta, gelo… | tokens da interface do site | **fora da intro**: não são marca |

As variantes oficiais na prática são **branco sobre azul** e **azul sobre branco** (os dois PNG). A intro só usa essas duas combinações.

### 1.3 Tipografia

- **O wordmark é desenho, não fonte.**
  - MEGA tem letras geométricas de traço reto e espesso: M com diagonais de ±40°, E com pontas chanfradas a ±63°, G com os cantos esquerdos arredondados e A sem barra ("Λ") com pernas a ±60°.
  - TECH é uma sans geométrica fina, com espaçamento muito aberto.
- Nenhuma fonte do site (Lexend, Plus Jakarta Sans) recompõe o logo. A intro não usa texto além do logo.

### 1.4 Proporções medidas (não oficiais)

Medidas no vetor provisório, que reproduz o PNG original. Unidade **H** = altura de MEGA (130,1 px no original).

| Medida | Valor |
|---|---|
| Logo inteiro | 7,87 H × 1,69 H |
| Olho | 1,868 H × 1,384 H (1,35 : 1) |
| Olho ultrapassa MEGA | 0,127 H acima do topo e 0,256 H abaixo da base; centro 0,065 H abaixo do centro de MEGA |
| Vãos (pelas caixas) | olho→M 0,274 H · M→E 0,284 H · E→G 0,069 H · G→A 0,227 H |
| TECH | altura 0,30 H · 0,254 H abaixo de MEGA · vãos entre letras 0,70–0,74 H · começa sob o terço direito do M e termina sob o início do A |
| Pupila (olho do logo) | centro em 52,3% × 48,6% da caixa do olho · elipse com largura = 26,7% do olho, **8% mais larga que alta** |
| Brilho (olho do logo) | círculo de raio 0,61 × semieixo horizontal da pupila (rx), centro a 1,28 rx, **na direção de 31°** |
| Ângulos do olho do logo | **fenda 46,6°** · **entalhe 31,4°** (corte superior) **e 37,9°** (corte inferior) |

O vão E→G é pequeno nas caixas porque as pontas do E são chanfradas; visualmente ele é maior.

### 1.5 Aplicações atuais na home

- **Cabeçalho:** logo PNG 164×36 em (152, 23) no desktop e 146×32 em (20, 20) no celular, sobre `#0066FF`.
- **Hero:** olho avulso (PNG) dentro da esfera azul, centralizado num contorno em amêndoa que é desenho do site, não da marca.
- Medidas completas em `creative-direction.md` §2.

---

## 2. Vetor provisório

**Arquivos** (`docs/brand-intro/vetor-provisorio/`), todos com `<desc>` "PROVISÓRIO" e a origem:

| Arquivo | Fonte | viewBox | Estrutura |
|---|---|---|---|
| `omega-tech.svg` | `logo-fundo-azul.png` | `0 0 1023.27 219.61` | `g#olho` (`#palpebra-superior`, `#palpebra-inferior`, `#pupila`) · `g#mega` (`#mega-m`, `#mega-e`, `#mega-g`, `#mega-a`) · `g#tech` (`#tech-t`, `#tech-e`, `#tech-c`, `#tech-h`) |
| `olho.svg` | `olho-fundo-azul.png` | `0 0 736.41 540.58` | `#palpebra-superior`, `#palpebra-inferior`, `#pupila` |
| `construcao-olho-logo.svg` | olho do logo | `0 0 243.01 180` | as mesmas pálpebras; `#pupila-elipse` + `#brilho` (máscara), separados para animar; `#abertura` (construção); `#pontos-focais` |
| `medidas.json` | — | — | cantos, ângulos, elipse e círculo da pupila, caixas das letras |

Detalhes de construção:
- Cada parte é **um único path fechado**, com `fill="currentColor"`. A cor vem do CSS, e o mesmo arquivo serve para branco sobre azul e azul sobre branco.
- O logo inteiro tem 3,3 KB; o olho, 1,5 KB.

**Método** (`ferramentas/vetorizar_marca.py`, reproduzível):
1. Contorno com precisão subpixel do canal vermelho (nível 0,5).
2. Cantos detectados pela mudança de direção e refinados pela interseção das tangentes.
3. Trechos retos viram retas exatas; os demais viram Béziers cúbicas com tolerância de 0,5 px.
4. A pupila é ajustada como elipse e o brilho como círculo.

**Único ajuste além do traçado:** as duas pálpebras, que no PNG se tocam num ponto, foram unidas no mesmo ponto do X do entalhe. O vetor as deixava com folgas de 0,42 px (logo) e 0,16 px (avulso), que a 30× viram uma fresta visível.

**Fidelidade** (vetor renderizado nas coordenadas do PNG e comparado com a cobertura do PNG):

| Peça | IoU | Desvio de borda: média | p99 | máx. |
|---|---|---|---|---|
| Olho avulso (em 1254 px) | 0,9895 | 0,54 px | 1,41 px | 1,41 px |
| Logo completo (em 1678 px) | 0,9625 | 0,52 px | 1,41 px | 3,16 px |

- O IoU do logo é menor porque as letras são pequenas e a borda pesa mais na conta. Nas imagens de diferença sobram só franjas de 1 px ao longo das bordas, sem desvio de forma.
- A checagem a ~14× (prancha C) não mostra ondulações nas curvas nem frestas no X.

**Limitações:**
- O olho do logo vem de uma fonte com 243 px de largura, e TECH de letras com 39 px de altura (a parte menos confiável).
- Este vetor **substitui o PNG só dentro da intro** e não é a marca oficial. Quando o arquivo original aparecer, ele entra no lugar, e a intro, que usa os mesmos ids, continua funcionando.

---

## 3. Os dois olhos: decisão necessária

A marca tem **dois desenhos de olho** (IoU 0,90 entre eles na mesma caixa; ver prancha A):

| | Olho do logo (`[olho]MEGA`) | Olho avulso |
|---|---|---|
| Onde está | cabeçalho, rodapé e Perfil | esfera do hero, Sobre, Serviços, Perfil e blocos |
| Pupila | menor e mais alta, 8% mais larga que alta | maior, 3% mais larga que alta |
| Brilho | raio 0,61 rx | raio 0,53 rx |
| Fenda | 46,6° | 42,2° |
| Entalhe | 31,4° / 37,9° | 34,9° / 36,1° |

**Proposta (não altera a marca):**
- **a intro usa somente o olho do logo.** Ele é o protagonista e termina como o O de MEGA no cabeçalho, sem troca de desenho no caminho;
- **o olho avulso fica onde já está** (esfera do hero) e não é animado pela intro;
- não há morphing entre os dois nem os dois na mesma cena contínua.

Na D2, a esfera do hero aparece como parte da página revelada, não como continuação do olho da intro, que segue para o cabeçalho. Por isso não há conflito.

---

## 4. Anatomia e técnicas possíveis

Os nomes são os ids do `construcao-olho-logo.svg`. A técnica final é escolhida no laboratório (etapa 04/05).

**`#palpebra-superior`**
- **Geometria real:** faixa em crescente; ponta aguda à esquerda (lado da fenda); corte reto a 31,4° no entalhe.
- **Permite:** revelar ao longo da faixa; recortar; escala uniforme.
- **Técnica provável:** máscara com traço que percorre a linha média da faixa (`stroke-dashoffset` *dentro de uma máscara*); ou `clip-path` que varre.
- **Não fazer:**
  - terminar como contorno (outline);
  - entortar a faixa;
  - arredondar a ponta.

**`#palpebra-inferior`**
- **Geometria real:** faixa em crescente; corte reto a 46,6° na fenda; corte a 37,9° no entalhe.
- **Permite:** o mesmo da superior.
- **Técnica provável:** a mesma; as duas convergem para o X.
- **Não fazer:** o mesmo da superior.

**`#pupila-elipse`**
- **Geometria real:** elipse de 32,5 × 30,2.
- **Permite:** "foco": escala concêntrica levemente acima de 1 que assenta em 1.
- **Técnica provável:** `transform: scale()` com `transform-box: fill-box` e origem no centro.
- **Não fazer:**
  - escala não uniforme (a elipse já é levemente oval: distorcer acentua);
  - deslocar a pupila do lugar no estado final.

**`#brilho`**
- **Geometria real:** círculo subtraído da pupila, a 31°.
- **Permite:** entrar por último, quando "o olho ganha vida".
- **Técnica provável:** o círculo da máscara cresce de 0 ao raio a partir do próprio centro.
- **Não fazer:** mudar a posição ou o raio final.

**`#abertura`** (construção)
- **Geometria real:** amêndoa formada pelas bordas internas, fechada na boca da fenda.
- **Permite:** janela para a home: cresce a partir de F-pupila até cobrir a tela.
- **Técnica provável:** máscara (SVG `mask` ou `clip-path`) com escala. Pode receber morphing até o contorno em amêndoa do hero, a **única** forma que pode sofrer morphing, porque não é marca.
- **Não fazer:** exibir a abertura como desenho.

**`g#mega`**
- **Geometria real:** 4 letras de retas.
- **Permite:** revelar da esquerda para a direita, a partir do entalhe (o entalhe "aponta" para MEGA).
- **Técnica provável:** máscara retangular que se abre; *stagger* por letra só na máscara.
- **Não fazer:** mover, girar ou escalar letras isoladas.

**`g#tech`**
- **Geometria real:** 4 letras finas, espaçadas.
- **Permite:** entrar depois de MEGA, na mesma direção.
- **Técnica provável:** máscara; opacidade só no modo de movimento reduzido.
- **Não fazer:** mudar o espaçamento.

**Logo inteiro**
- **Geometria real:** `g#olho` + `g#mega` + `g#tech`.
- **Permite:** viajar até o cabeçalho.
- **Técnica provável:** Flip (GSAP) ou transformação equivalente, com escala uniforme.
- **Não fazer:** terminar fora do pixel; troca visível para o PNG.

**Por que não fazer morphing da marca:** as partes já são separáveis e cada uma tem uma revelação natural. O morphing só deformaria a marca no meio do caminho, que é exatamente o que o guia proíbe. Fica restrito à máscara da abertura.

---

## 5. Gramática de movimento

### 5.1 Princípios

1. **Uma câmera, um objeto.**
   - O olho do logo é um único objeto do começo ao fim.
   - A "câmera" é uma transformação do grupo inteiro: escala uniforme + translação. Nunca rotação, inclinação, perspectiva ou escala desigual.
2. **Tudo nasce da própria geometria.**
   - Pálpebras se revelam ao longo da faixa, da fenda para o entalhe, convergindo no X.
   - A pupila entra em foco a partir do próprio centro, e o brilho cresce do próprio centro, por último.
   - MEGA sai do entalhe, da esquerda para a direita; TECH segue a mesma direção.
3. **O espaço negativo é ativo.** O azul é o palco e o branco é forma. Dois vazios fazem as passagens:
   - a **abertura**, a janela para a página;
   - a **fenda**, o corte diagonal das transições.
4. **Ângulos só da marca.** Qualquer corte, varredura ou máscara inclinada usa a fenda (46,6°) ou o entalhe (31,4° / 37,9°). Nunca um ângulo arbitrário, e nunca a diagonal da Atlas.
5. **Focos de câmera fixos.** A escala sempre se ancora num destes pontos:
   - **F-fenda:** boca da fenda;
   - **F-entalhe:** o X;
   - **F-pupila:** centro da pupila;
   - **F-brilho:** centro do brilho.
6. **Escalas nomeadas:**
   - **E0:** logo no cabeçalho, 164 px de largura;
   - **E1:** logo no centro da tela;
   - **E2:** olho ocupando 60–70% da altura da tela;
   - **E3:** escala extrema, com o olho entre 2,5× e 6× a largura da tela (prancha C).
7. **Volta ao logo sempre exata.**
   - Toda sequência termina na geometria exata do lockup, com o grupo alinhado ao pixel e sem transformações residuais.
   - A passagem entre escalas é contínua (um gesto), nunca um corte.
8. **Ritmo em três tempos: preparação → movimento → assentamento.**
   - A preparação é uma imobilidade curta ou uma deriva lenta, não um "recuo de desenho animado".
   - O movimento principal usa aceleração e desaceleração fortes (famílias *power3/expo in-out*).
   - O assentamento usa desaceleração longa (*power3/power4 out*).
   - **Sem overshoot, back ou elastic**: a marca é precisa, não elástica.
   - Valores e durações ficam para o storyboard (03) e a timeline (07).

### 5.2 Invariantes (nunca mudam)

- A forma de cada peça: sem deformação, escala desigual, rotação, perspectiva, arredondamento de pontas ou contorno no estado final.
- As posições relativas no olho (pupila, brilho a 31°) e no lockup (as proporções do §1.4).
- **O olho é sempre o O:** MEGA nunca aparece sem o olho à esquerda. Nenhum glifo "O" é desenhado. O nome acessível "Omega Tech" vai em `aria-label`/`<title>`, sem efeito visual.
- O lockup final inclui TECH.
- As cores: branco sobre `#0066FF` ou `#0066FF` sobre branco. Sem gradientes, brilhos ou sombras na marca.
- O olho da intro é sempre o do logo.

### 5.3 Variáveis (o que pode mudar)

- A câmera: escala uniforme, translação e enquadramento, ancorados nos focos.
- O progresso, a direção (nos ângulos da marca) e a ordem das máscaras de revelação.
- O tamanho da abertura e o morphing da abertura até o contorno do hero.
- Tempo, sobreposição e curvas de aceleração de cada entrada.
- A opacidade, só no modo de movimento reduzido e em elementos que não são marca.
- O fundo: palco azul ↔ hero branco, pela abertura.

### 5.4 Enquadramento inicial da D2 (K1)

São três candidatos (prancha C), que o storyboard escolhe:
- **F-fenda:** a diagonal da fenda contra a ponta arredondada da pálpebra. É o detalhe mais exclusivo da Omega e dá direção ao recuo. **Preferência inicial.**
- **F-entalhe:** um X simétrico e forte, que aponta para onde MEGA vai nascer. É a alternativa.
- **F-pupila + brilho:** é reconhecível cedo demais e entrega o "olho" no primeiro quadro.

No celular (9:16), os mesmos focos funcionam com cerca de 1,9× mais escala.

---

## 6. Ativos faltantes e pendências

1. **Arquivo vetorial original** (substitui `vetor-provisorio/`).
2. **Manual ou regras:** área de proteção, tamanho mínimo, variantes aprovadas e **cor oficial**. Até lá, vale `#0066FF`.
3. **Confirmar a regra do §3:** a intro usa só o olho do logo.
4. **Cabeçalho em SVG (etapa 08, precisa de autorização).** Para o *handoff* não ter salto, o logo do cabeçalho deveria ser o mesmo SVG da intro. Hoje é um PNG 1% achatado. A troca é visualmente equivalente e mais nítida, e resolve o item 3 do backlog do site, mas altera um arquivo da home.

---

## 7. Riscos geométricos

| # | Risco | Impacto | Mitigação |
|---|---|---|---|
| 1 | O vetor é provisório e pode diferir do original | baixo na escala do logo; desconhecido em escala extrema | erro médio de 0,5 px na fonte; trocar pelo original quando existir; o script é reproduzível |
| 2 | Olho do logo vem de uma fonte de 243 px; o ajuste tem inflexões sutis em 3 trechos (desenho ou ruído do PNG?) | ondulação visível em E3 | checado a ~14× sem ondulação aparente; reconferir em E3 real no laboratório (05) |
| 3 | TECH vem de letras com 39 px de altura | imprecisão se TECH for ampliado | TECH só aparece em E1/E0, nunca em escala extrema |
| 4 | Dois desenhos de olho | troca perceptível se misturados | regra do §3 |
| 5 | Pontas agudas (ponta da pálpebra, X do entalhe, cúspides do brilho) viram "agulhas" em E3 | serrilhado ou fresta | preenchimento sem *stroke*; X unido num ponto só; conferir a renderização em E3 |
| 6 | Pupila levemente oval | distorção acentuada por escala desigual | só escala uniforme (invariante) |
| 7 | PNG do cabeçalho ~1% achatado | "pulo" de ~0,3 px ao trocar o SVG da intro pelo PNG | cabeçalho em SVG (pendência 4) ou terminar a transição no próprio SVG |
| 8 | Nitidez × desempenho em escala extrema: uma camada composta escalada pode borrar; transformar dentro do SVG re-rasteriza a cada quadro | borrão ou queda de quadros | medir as duas opções no laboratório (04) |
| 9 | Máscaras SVG com região padrão (achado nesta etapa): em `userSpaceOnUse`, a região padrão é relativa à *janela de visualização*, e cortou a pupila em enquadramentos recortados | partes sumindo em E3 | região explícita na máscara (já corrigido em `construcao-olho-logo.svg`); regra para a etapa 04 |
| 10 | Cor do palco ≠ cor oficial | retrabalho de cor | a cor é uma variável única; trocar não mexe na coreografia |

---

## 8. Critério de aprovação: verificação

- **Coerente com os ativos oficiais:** sim. Todo o sistema deriva das peças e dos ângulos medidos do logo, e nenhuma forma nova foi criada além da abertura, marcada como construção.
- **Tecnicamente viável:** sim. São SVG simples (um path por peça) e técnicas de máscara, escala e Flip disponíveis no navegador. Os riscos de nitidez e desempenho em E3 vão para o laboratório.
- **Nenhuma alteração indevida na marca:** nenhuma no `omega-site`. O vetor é um traçado validado contra o PNG; o único ajuste foi unir no mesmo ponto as pálpebras que já se tocam no X.

**Para aprovar:**
1. o vetor provisório como base de trabalho;
2. a regra dos dois olhos (§3);
3. os invariantes e as variáveis (§5);
4. o `#0066FF` como azul de trabalho.

---

## Apêndice · Reproduzir

Requer Python 3 com `numpy scipy scikit-image pillow`, e Node com Playwright (já presente no ambiente de nuvem).

```bash
cd docs/brand-intro
python ferramentas/vetorizar_marca.py ../../../omega-site vetor-provisorio --validar   # caminho do omega-site
mkdir -p /tmp/pranchas && cd /tmp/pranchas
python <repo>/docs/brand-intro/ferramentas/pranchas_02.py && node <repo>/docs/brand-intro/ferramentas/tirar_pranchas.cjs
```

O script `vetorizar_marca.py` grava os SVG, o `medidas.json` e as imagens de `validacao/`, e imprime o IoU e o desvio de borda. O `pranchas_02.py` gera as três pranchas (HTML), e o `tirar_pranchas.cjs` as fotografa em DPR 2.
