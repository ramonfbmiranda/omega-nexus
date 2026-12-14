# Brand Intro Omega Tech — 01 · Direção criativa

**Status:** aprovada em 2026-12-14 (D2 · Abertura, com o foco da pupila da D1) · **Data:** 2026-12-14
**Escopo desta etapa:** análise e decisão. Nenhum código, nenhum ativo e nenhuma alteração no site.

**Histórico:**
- v1: escrita sem acesso ao site nem à marca.
- v2: revisada com o repositório `omega-site` (commit `5293f08`, de 2026-12-13): ativos de marca em `marca/` e home real.

Convenções deste documento:

- `ref@2.4s` marca um instante do vídeo de referência da Atlas (15,8 s no original).
- `◉` nos esquemas indica **a posição** do olho oficial. É um marcador, não um desenho da marca.
- `[depende do vetor]` indica algo que só pode ser fixado com o olho e o logo em vetor (etapa 02).

---

## 0. Insumos inspecionados

| Insumo | O que foi encontrado | Consequência |
|---|---|---|
| **Vídeo de referência (Atlas)** | 15,8 s · 480×854 · 30 fps · vertical · com áudio. É uma gravação de um notebook exibindo a animação (reel de rede social). | Analisado por frames com FFmpeg: 4 fps no vídeo inteiro e 6–8 fps nos trechos-chave (Apêndice A). As sobreposições do reel foram ignoradas. O áudio não foi analisado, porque a intro não terá som. |
| **Site (`omega-site/frontend`)** | React 19 + Vite 8 + Tailwind 4 + React Router 8. Cada página é pré-renderizada em HTML no build e depois hidratada. Publicado no Cloudflare. **Não há biblioteca de animação**: o movimento usa CSS, SVG nativo e os hooks de `src/lib/movimento.js`, que já respeitam "reduzir movimento". | A home foi inspecionada num build local (`npm run build` + `vite preview`), em 1440×900 e 390×844 (§2 e Apêndice B). |
| **Marca (`omega-site/marca/`)** | **Só PNG**: olho e logo em branco e em azul (240×177 e 720×158), os originais sobre fundo azul (olho 1254×1254, logo 1678×937) e avatares. **Não há SVG, arquivo-fonte (AI/Figma) nem manual.** O próprio backlog do site registra isso (item 3, "Logo em SVG"). | Não existe geometria vetorial oficial para animar. Esse é o bloqueio da etapa 02 (§8). |
| **Cores** | O token `--color-omega` vale `#0066FF` e é usado no cabeçalho, no fundo do site e nos PNG do site. Os originais em `marca/originais/` têm fundo ≈ `#008CFF`. | São dois azuis oficiais na prática. A intro precisa casar exatamente com o cabeçalho, o que favorece `#0066FF` (decisão na etapa 02). |
| **Tipografia** | O site usa Lexend nos títulos e Plus Jakarta Sans no texto. O wordmark é um desenho próprio (letras geométricas de traço reto), não uma fonte do site. | O wordmark só pode entrar como desenho; não pode ser recomposto com uma fonte. |
| **Animação de marca existente** | A home não tem intro. A página Sobre exibe um vídeo de 10 s (`public/videos/marca/omega-abertura.mp4`): o olho aparece sozinho (0–1,5 s), desliza à esquerda, MEGA entra por uma cortina com desfoque (2–3 s), TECH surge por fade (3,5–4,5 s) e a imagem fica parada até 10 s. | É o "olho → wordmark" mais básico. A nova intro precisa ir além disso, não repetir esse vídeo em código. |

---

## 1. A marca real: o que a geometria permite

Observado no PNG original de 1254 px (`marca/originais/olho-fundo-azul.png`). É uma leitura visual, não uma medição.

- **Pálpebra superior:** faixa espessa em crescente que termina em **ponta** à esquerda.
- **Pálpebra inferior:** faixa espessa em crescente que começa à esquerda com um **corte diagonal**.
- **Lado direito:** as bordas internas das duas faixas se cruzam em X, e as pontas externas são cortadas em ângulo, formando um entalhe em "<".
- **Pupila:** círculo com uma "mordida" circular no alto à direita (o brilho).
- **Abertura interna:** amêndoa vazia, na cor do fundo.

Implicações:

- **O olho tem quatro partes:** pálpebra superior, pálpebra inferior, pupila com brilho e abertura em amêndoa (espaço negativo).
- **Dois ângulos são próprios da Omega:** a **fenda diagonal** à esquerda, entre a ponta superior e o corte da inferior, e o **entalhe em X** à direita. São o equivalente autoral à diagonal da Atlas e servem de base para máscaras e cortes. Assim não precisamos importar ângulos da referência.
- **As pálpebras são faixas preenchidas, não contornos.** "Desenhar" o olho exige uma máscara que percorra cada faixa `[depende do vetor]`.
- **A abertura em amêndoa existe.** Por isso a passagem "através do olho" (D2) é viável no conceito.
- **O logo é `[olho]MEGA` com TECH espaçado embaixo.** TECH faz parte do logo oficial; mantê-lo não é inventar texto.
- **Escala:** o maior PNG do olho tem 1254 px, e o wordmark tem ≈1030 px dentro do original de 1678 px. Qualquer ampliação acima disso, ou o "dentro do olho" da D2, fica borrada sem vetor `[depende do vetor]`.

---

## 2. A home real (primeira dobra)

Capturas: `capturas/home-desktop.webp` (1440×900) e `capturas/home-celular.webp` (390×844).

| Elemento | Desktop 1440×900 | Celular 390×844 |
|---|---|---|
| Cabeçalho fixo azul `#0066FF` | 81 px de altura | 72 px |
| Logo branco no cabeçalho (`omega-branco.png`) | 164×36 px em (152, 23) | 146×32 px em (20, 20) |
| Contorno de olho do hero (SVG em amêndoa) | 559×312 px em (440, 112) | 289×161 px em (51, 101) |
| Olho dentro da esfera azul do hero (`olho-branco.png`) | 80×59 px em (680, 238) | 47×34 px em (172, 164) |

O hero tem fundo branco que esmaece para o gelo. Ao centro há um **grande contorno de olho em amêndoa**, com uma bolinha que percorre a linha. No meio dele fica a **"Órbita"**: uma esfera azul com o olho branco, que acompanha o mouse, cercada de anéis que giram. Abaixo vêm o rótulo "Tecnologia sob medida", o H1 "Enxergamos o futuro do seu negócio. E construímos ele.", o texto, dois botões e duas garantias.

**A home já é um olho.** O conceito do site ("enxergamos") e a composição do hero (amêndoa + pupila azul) são a ponte natural para a intro. A intro não usará nenhuma frase do hero: seria texto fora do wordmark, e esses textos pertencem à home.

---

## 3. Observações da referência (somente o que está no vídeo da Atlas)

Só houve um corte seco (detecção de cena com limiar 0,25): em `ref@13.5s`. Até ali, o vídeo é um plano contínuo encadeado por máscaras e mudanças de escala.

| ID | Tempo | O que acontece | Técnica percebida |
|---|---|---|---|
| R1 | 0,0–0,7 s | Sobre fundo escuro com halo radial, surgem pontos de ancoragem; linhas finas desenham o contorno de um triângulo e de um quadrado. | Traçado de guias a partir de vértices. |
| R2 | 0,75–1,5 s | As formas recebem preenchimento dentro das guias; o quadrado é o último. As guias somem. | Preenchimento após o traçado; assentamento sem *overshoot*. |
| R3 | 1,6–1,9 s | O símbolo reduz e recua; o wordmark entra à direita por revelação lateral, com leve desfoque de movimento. | Composição símbolo→lockup; máscara horizontal. |
| R4 | 1,9–3,0 s | O lockup fica parado; o halo se dissipa. | Pausa de leitura (~1 s). |
| R5 | 3,0–3,3 s | O lockup é "rasgado" por desfoque forte e lançado ao canto, enquanto o símbolo cresce. | Escala extrema + *motion blur* (glitch estilizado). |
| R6 | 3,3–4,7 s | O símbolo aparece gigante, cortado pelo quadro; lockup pequeno no canto e microtextos. | Supergráfico: a forma ampliada vira o layout. |
| R7 | 4,7–5,0 s | Um painel claro entra por uma borda inclinada no ângulo do símbolo. | Máscara diagonal derivada da marca. |
| R8 | 5,0–6,6 s | Díptico com o lockup em positivo e em negativo. | Variação cromática em painéis. |
| R9 | 6,6–8,6 s | Um terceiro painel, na cor da marca, entra por outro *wipe* diagonal; ficam três símbolos. | Sistema de cor; tríptico. |
| R10 | 8,6–9,3 s | O painel claro se expande até ocupar a tela; o wordmark reaparece. | Expansão de painel. |
| R11 | 9,3–10,9 s | Specimen tipográfico (nome da fonte, hierarquia *Display/H1/H2*). | Revelação de texto por máscara. |
| R12 | 10,9–11,2 s | Um padrão invade a tela pela diagonal do canto inferior direito. | Transição por padrão. |
| R13 | 11,2–13,1 s | Grade inclinada de paralelogramos derivados do símbolo; uma onda de cor percorre as células. | Repetição + onda (*stagger*). |
| R14 | 13,1–13,5 s | Uma célula se abre e revela uma foto através da grade. | Máscara com o padrão. |
| R15 | 13,5–15,8 s | Corte seco para mockups (cartão, cubo 3D, palco) e lockup final. | Aplicações / encerramento de case. |

**Leituras gerais:**
1. Tudo nasce de duas formas e de um ângulo (símbolo, máscaras e padrão).
2. As transições são escala ou máscara geométrica, quase nunca fade.
3. Há uma ideia a cada 1–2 s, com uma única pausa longa.
4. A cor funciona como evento, não como decoração.
5. Pontos fracos para nós: o glitch/desfoque (R5, R13), o halo (R1–R4), os textos genéricos (R11) e os mockups (R15).

**Por que não seguir a sequência:** ela apresenta um **case de identidade** de ≈16 s para rede social. Uma intro de site precisa ser curta, não pode ter textos fictícios e precisa terminar **dentro** da página.

---

## 4. O que levamos e o que deixamos

| Levamos (a lógica) | Deixamos (a forma) |
|---|---|
| A marca se apresenta por **construção** antes de aparecer pronta (R1–R2). | O símbolo, o nome, o azul-claro e o halo da Atlas. |
| **Uma forma vira o espaço**: ampliação que transforma o símbolo em layout (R5–R6). | O desfoque "rasgado" e qualquer glitch. |
| **Máscaras derivadas da própria marca** (R7, R9, R12). Na Omega, elas vêm da **fenda diagonal** e do **entalhe** do olho. | A diagonal da Atlas. |
| **Contraste como evento** (R8): o par azul/branco da Omega. | Díptico/tríptico e o sistema de três cores. |
| **A assinatura termina num canto** (R5–R6), o que na web é o cabeçalho. | Microtextos, specimen, mockups, 3D, formato vertical e a ordem das cenas. |

---

## 5. Restrições comuns às três direções

- O olho é sempre o "O": `[olho]MEGA` + TECH, nunca `[olho]OMEGA`; nenhum "O" tipográfico adicional.
- Nenhum texto além do logo.
- **Azul Omega e branco** como base: é o par do logo, do cabeçalho e dos originais. Preto não faz parte da marca e não será usado. Sem brilhos, gradientes cônicos ou halos na intro, mesmo que o hero os use.
- Sem partículas, neon, glitch ou 3D.
- Termina na home real; pulável; com versão para movimento reduzido. Sem JavaScript ou em caso de falha, a home pré-renderizada aparece normalmente.
- As durações são **estimativas para orientar o storyboard (etapa 03)**, não metas.

---

## 6. Três direções

### D1 · Calibragem — construção e foco

**Ideia central.** O olho é construído como um instrumento de precisão:
1. Uma máscara percorre cada pálpebra, que se forma como um gesto contínuo, a superior até a ponta e a inferior até o corte.
2. A pupila entra levemente fora de escala e "encontra o foco"; o brilho (a mordida) assenta por último.
3. O olho se posiciona como O, MEGA e TECH se revelam a partir dele, e o logo viaja até o cabeçalho.

**Sensação.** Engenharia, exatidão, silêncio.
**Papel do olho.** Objeto construído e calibrado; é o mesmo elemento do primeiro ao último frame.
**Ritmo.** Gesto contínuo → foco com desaceleração longa → composição curta → deslocamento ao cabeçalho.

```
K1 pálpebras          K2 foco               K3 logo               K4 home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│ azul           │    │                │    │                │    │▓◉MEGA▓▓▓▓▓▓▓▓▓▓│ ← cabeçalho
│     ╭━━━       │    │     (◉)        │    │    ◉MEGA       │    │      ╭─●─╮     │
│    ╱  ━━╯      │    │   assenta 1.0  │    │     TECH       │    │      ╰───╯     │ ← hero
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
```

**Relação com a home.** O logo pousa no cabeçalho e o palco azul se recolhe até virar a barra do cabeçalho, revelando o hero.
**Duração estimada.** 2,5–3,5 s.
**Riscos.**
- **Repete o que já existe:** na prática, é o vídeo da Sobre (olho → MEGA → TECH) refeito em código. O ganho de percepção é baixo.
- *Genérico:* a construção do logo por traço/máscara é muito comum em templates.
- *Proximidade com a referência:* tem a mesma estrutura de R1–R4.
- *Técnico:* a máscara ao longo das faixas exige o vetor `[depende do vetor]`.

---

### D2 · Abertura — escala e passagem

**Ideia central.** A intro começa **dentro do olho** e termina com a home vista **através dele**.
1. A primeira imagem é um trecho do olho em escala extrema: a curva branca de uma pálpebra atravessa a tela azul e a **fenda diagonal** corta o quadro. O resultado é quase abstrato e já é da Omega.
2. Uma única "câmera" recua, e o visitante percebe que estava olhando a marca por dentro.
3. O olho chega ao tamanho do logo e a pupila assenta (o foco da D1).
4. MEGA e TECH completam o logo.
5. O logo sobe para o cabeçalho, e o palco azul **se abre a partir do centro do olho do hero**, numa abertura em amêndoa que cresce. A esfera azul do hero é o último pedaço do palco: ela fica no lugar, como pupila. A borda da abertura passa pelo contorno em amêndoa do hero, que se acende nesse instante.

**Sensação.** Impacto e curiosidade que se resolvem em clareza: "esta empresa enxerga o detalhe e o todo". É a mesma ideia do H1 da home, dita sem palavras.
**Papel do olho.** Primeiro é o espaço (cenário), depois o objeto (marca) e por fim a passagem (a home).
**Ritmo.** Abertura contemplativa → recuo que acelera e desacelera num só gesto → assentamento curto → abertura rápida e decidida.

```
K1 dentro             K2 recuo              K3 logo               K4 abertura → home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│████▓▓ azul     │    │                │    │                │    │▓◉MEGA▓▓▓▓▓▓▓▓▓▓│ ← o logo pousa
│██╱  ━━━━━━━━   │    │    ╭━━━━━╮     │    │    ◉MEGA       │    │  ╭────────╮    │   no cabeçalho
│╱   fenda  ━━━━ │    │    ╰━ ◉ ━╯     │    │     TECH       │    │  │   ●    │    │ ← o azul se abre
│   ━━━━━━━━━    │    │                │    │                │    │  ╰────────╯    │   em amêndoa; sobra
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘   a esfera do hero
 pálpebra e fenda      a câmera recua;       a pupila assenta;     (= pupila)
 em escala extrema     o olho se revela      MEGA+TECH entram
```

**Transições.** Uma escala contínua (sem cortes) → revelação do wordmark por máscara → Flip do logo até o cabeçalho → máscara em amêndoa em tela cheia.
**Relação com a home.** É a mais orgânica das três:
- o azul do palco vira o azul do cabeçalho;
- o centro do palco vira a esfera do hero;
- a borda da abertura vira o contorno em amêndoa do hero.

Não há um corte entre a "intro" e a "página": a home é o último estado da intro.
**Duração estimada.** 3–4,5 s.
**Riscos.**
- *Genérico:* o *zoom-out* revelador é um recurso conhecido. A mitigação é o enquadramento inicial na fenda (exclusivo da Omega) e a abertura que pousa no hero, que só funciona neste site.
- *Leitura:* no primeiro segundo a marca é ilegível de propósito; esse trecho precisa ser curto.
- *Dois movimentos no final:* o logo indo ao cabeçalho e a abertura podem disputar atenção. A proposta é encadear em vez de sobrepor (logo primeiro, abertura logo depois), a validar no storyboard (03) e no *handoff* (08).
- *Vetor:* a escala extrema é impossível com PNG `[depende do vetor]`.
- *Desempenho:* uma máscara em tela cheia com transform precisa ser medida no celular.
- *Coordenação com o hero:* a bolinha, os anéis e o olho que segue o mouse precisam começar no ponto certo quando a abertura termina, sem pulo.
- *Pré-renderização:* o palco só pode existir quando o JavaScript estiver ativo, para a home nunca ficar coberta sem ele.

---

### D3 · Sistema — repetição e escolha

**Ideia central.**
1. O olho se replica numa grade modular.
2. Uma onda de contraste atravessa a grade, invertendo as células entre azul e branco.
3. As células se apagam em ondas até sobrar um olho, que vira o O de MEGA e segue para o cabeçalho.

**Sensação.** Capacidade, volume, energia.
**Papel do olho.** Primeiro uma unidade modular, depois o indivíduo.

```
K1 réplica            K2 onda               K3 escolha            K4 home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ◉ ◉ ● ● ● ◉ ◉  │    │                │    │▓◉MEGA▓▓▓▓▓▓▓▓▓▓│
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ◉ ● ● ● ◉ ◉ ◉  │    │    ◉MEGA       │    │      ╭─●─╮     │
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ● ● ● ◉ ◉ ◉ ◉  │    │     TECH       │    │      ╰───╯     │
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
```

**Relação com a home.** A saída é igual à da D1.
**Duração estimada.** 3,5–5 s.
**Riscos.**
- *Cópia:* é a mais próxima da referência (R13).
- *Poluição:* dezenas de olhos contrariam o minimalismo. Logo depois, o hero mostra um olho com anéis, e a grade compete com ele.
- *Leitura:* a mordida da pupila e a fenda somem em olhos pequenos.
- *Custo:* é a direção mais pesada no celular e a mais longa.

---

## 7. Comparação

Notas de 1 (fraco) a 5 (forte), atribuídas por julgamento e justificadas acima. Não são medições. A v2 baixou a nota de impacto da D1 (3 → 2), porque o site já tem esse movimento em vídeo.

| Critério | D1 Calibragem | D2 Abertura | D3 Sistema |
|---|:-:|:-:|:-:|
| **Identidade:** o olho como protagonista, fiel à marca | 5 | 5 | 3 |
| **Impacto:** a reação "imagine o que fazem por mim" | 2 | 5 | 4 |
| **Originalidade:** distância da referência, dos templates e do vídeo atual | 2 | 4 | 2 |
| **Viabilidade:** SVG/CSS/GSAP, desempenho, pouco risco (todas dependem do vetor) | 5 | 4 | 3 |
| **Usabilidade:** brevidade, clareza, saída limpa para a home | 5 | 4 | 3 |
| **Total** | 19 | **22** | 15 |

---

## 8. Recomendação: **D2 · Abertura**, com o foco da pupila da D1

**Por quê:**
1. **A saída faz parte do conceito, e agora com alvos reais:**
   - o azul do palco vira o cabeçalho;
   - o centro do palco vira a esfera do hero;
   - a abertura pousa na amêndoa que o hero já desenha.
2. **Conta a mesma história da home** ("Enxergamos o futuro do seu negócio") sem usar uma palavra dela.
3. **Minimalista no quadro, sofisticada no movimento:** um elemento, duas cores e uma câmera contínua.
4. **Usa ângulos da própria Omega** (fenda e entalhe), e não a diagonal, os painéis ou a grade da Atlas.
5. **Não repete o vídeo da Sobre.** Ele mostra olho → MEGA → TECH; a D2 usa esse momento só como meio, não como clímax.
6. **Tem um plano B dentro dela:** se a abertura não tiver desempenho no celular, o recolhimento do palco até o cabeçalho (saída da D1) substitui só o último gesto.

**Pontos a decidir nas próximas etapas (não agora):**
- *Etapa 02:*
  - o vetor e a cor exata (`#0066FF` × ≈`#008CFF`);
  - qual trecho do olho vira o enquadramento inicial (pálpebra + fenda ou entalhe).
- *Etapa 03:*
  - a ordem e a sobreposição entre o logo e a abertura;
  - a versão compacta (~3 s) × a expressiva (~4,5 s).
- *Etapa 08:* a coordenação com as animações do hero, a pré-renderização e o histórico de navegação.

**Movimento reduzido:** sem escala nem abertura. O logo aparece por um instante sobre o azul e a home surge com uma transição de opacidade curta, ou diretamente.

---

## 9. Para avançar (critério da etapa 01)

1. **Aprovar uma direção:** D2 (recomendada), D1, D3 ou uma combinação explícita.
2. **Vetor do olho e do logo (bloqueia a etapa 02).** O guia proíbe criar uma versão definitiva por aproximação. Opções:
   - **(a)** o arquivo original (AI, SVG, PDF ou Figma) de quem desenhou a marca, que é o melhor caminho; ou
   - **(b)** a autorização explícita para vetorizar a partir dos PNG originais (olho de 1254 px e logo de 1678 px). Seria uma alternativa reversível, marcada como provisória até chegar o original, e validada por sobreposição com o PNG. Também resolveria o item 3 do backlog do site.

   Sem (a) nem (b), a etapa 02 consegue inventariar e propor a gramática de movimento, mas não fixar a geometria.
3. **Cor:** confirmar o azul oficial, `#0066FF` (site) ou ≈`#008CFF` (originais).

---

## Apêndice A · Reproduzir a análise do vídeo da Atlas

Com o vídeo salvo localmente em `docs/brand-intro/reference/atlas.mp4` (pasta ignorada pelo git):

```bash
cd docs/brand-intro/reference
ffmpeg -i atlas.mp4 -vf "fps=4,scale=200:-1,tile=8x2:padding=4:color=gray" sheet_%02d.png
ffmpeg -ss 0 -t 3.6 -i atlas.mp4 -vf "crop=440:290:20:335,fps=8,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 open.png
ffmpeg -ss 4.4 -t 4.8 -i atlas.mp4 -vf "crop=440:290:20:335,fps=6,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 mid.png
ffmpeg -ss 8.6 -t 4.8 -i atlas.mp4 -vf "crop=440:290:20:335,fps=6,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 late.png
ffmpeg -i atlas.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'
```

## Apêndice B · Capturas e medidas da home

No `omega-site/frontend`: `npm ci && npm run build && npx vite preview --port 4173`. Em seguida, um script do Playwright abre `http://localhost:4173/` em 1440×900 e 390×844, com `reducedMotion: 'reduce'` para obter um quadro estável. Ele salva as capturas e lê com `getBoundingClientRect()` as caixas de `header`, `header img`, `#topo svg` e `#topo img` (tabela do §2).

O vídeo da Sobre foi lido com `ffmpeg -i public/videos/marca/omega-abertura.mp4 -vf "fps=2,scale=280:-1,tile=5x4" -frames:v 1 abertura.png`.
