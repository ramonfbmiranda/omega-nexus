# Brand Intro Omega Tech — 01 · Direção criativa

**Status:** proposta, aguardando aprovação do usuário · **Data:** 2026-12-14
**Escopo desta etapa:** análise e decisão. Nenhum código, nenhum ativo e nenhuma alteração no site.

Convenções deste documento:

- `ref@2.4s` marca um instante do vídeo de referência (15,8 s no original).
- `◉` nos esquemas indica **a posição** do olho oficial. É um marcador, não um desenho da marca.
- `[depende do ativo]` indica uma premissa que só pode ser confirmada com o SVG oficial (etapa 02).

---

## 0. Insumos inspecionados e lacunas

| Insumo | Situação em 2026-12-14 | Consequência |
|---|---|---|
| Vídeo de referência (Atlas) | 15,8 s · 480×854 · 30 fps · vertical · com áudio. É uma gravação de um notebook exibindo a animação (reel de rede social). | Analisado por frames com FFmpeg: 4 fps no vídeo inteiro e 6–8 fps nos trechos de construção e transição (comandos no Apêndice A). As sobreposições do reel (preço, @ do autor, ícone de rede social) não fazem parte da animação e foram ignoradas. O áudio não foi analisado, porque a intro não terá som automático. |
| Página atual / stack | **Não existe.** O repositório estava vazio: sem commits, sem código e sem branch `main` publicada. | Não há home, roteamento, framework nem convenções para inspecionar. A relação de cada direção com a home está descrita em termos de cabeçalho/hero genéricos e será validada quando o código existir. |
| Materiais de marca | **Nenhum.** Não há SVG do olho, wordmark, manual, tokens de cor, tipografia nem regras de proporção. | As direções são conceitos de coreografia. Tudo que depende da geometria real do olho está marcado `[depende do ativo]`. **Nenhuma versão do olho foi desenhada ou aproximada.** |

**Premissa de trabalho declarada (reversível):** como o olho substitui o "O" no wordmark, presume-se que ele tenha um contorno fechado de proporção próxima à de um "O" e pelo menos um elemento interno (íris/pupila ou espaço negativo central). Se o SVG oficial contrariar isso, a etapa 02 ajusta a direção aprovada sem trocar o conceito, ou volta aqui se o conceito deixar de ser viável.

---

## 1. Observações da referência (somente o que está no vídeo)

Só houve um corte seco (detecção de cena com limiar 0,25): em `ref@13.5s`. Até ali, o vídeo é um plano contínuo encadeado por máscaras e mudanças de escala.

| ID | Tempo | O que acontece | Técnica percebida |
|---|---|---|---|
| R1 | 0,0–0,7 s | Sobre fundo preto-azulado com halo radial suave, surgem pontos de ancoragem; linhas finas (hairline) ligam os pontos e desenham o contorno de um triângulo e de um quadrado. | Traçado de guias (*stroke draw*) a partir de vértices. |
| R2 | 0,75–1,5 s | As formas recebem preenchimento sólido dentro das guias; o quadrado é o último a preencher. As guias desaparecem. | Preenchimento após o traçado; assentamento sem *overshoot*. |
| R3 | 1,6–1,9 s | O símbolo reduz e recua para a esquerda; o wordmark entra à direita por revelação lateral, com leve desfoque de movimento. | Composição símbolo→lockup; máscara horizontal. |
| R4 | 1,9–3,0 s | O lockup fica parado; o halo se dissipa. | Pausa de leitura (~1 s). |
| R5 | 3,0–3,3 s | O lockup é "rasgado" por um desfoque de movimento forte e lançado ao canto superior esquerdo, enquanto o símbolo cresce. | Mudança de escala extrema + *motion blur* (glitch estilizado). |
| R6 | 3,3–4,7 s | O símbolo aparece gigante, cortado pelo quadro, em baixo contraste. Lockup pequeno no canto e microtextos nos cantos inferiores. | Supergráfico: a forma ampliada vira o layout. |
| R7 | 4,7–5,0 s | Um painel claro entra por uma borda inclinada que segue o ângulo da hipotenusa do símbolo. | Máscara diagonal derivada da geometria da marca. |
| R8 | 5,0–6,6 s | Díptico: lockup em positivo (fundo escuro) e em negativo (fundo claro), com o wordmark revelado ao mesmo tempo nos dois painéis. | Variação cromática em painéis. |
| R9 | 6,6–8,6 s | Um terceiro painel, na cor da marca, entra por outro *wipe* diagonal; o wordmark sai e ficam três símbolos (escuro, claro, cor). | Sistema de cor; tríptico. |
| R10 | 8,6–9,3 s | O painel claro se expande até ocupar a tela; o símbolo encolhe e só o wordmark reaparece. | Expansão de painel como transição. |
| R11 | 9,3–10,9 s | Specimen tipográfico: nome da fonte em grande, revelado por máscara; depois a hierarquia *Display / H1 / H2*. | Revelação de texto por máscara. |
| R12 | 10,9–11,2 s | Um padrão invade a tela a partir do canto inferior direito, ao longo de uma diagonal. | Transição por padrão. |
| R13 | 11,2–13,1 s | Grade inclinada de paralelogramos derivados do símbolo; uma onda de cor percorre as células (cor → claro → cor). | Repetição controlada + onda de revelação (*stagger*). |
| R14 | 13,1–13,5 s | Uma célula se abre e revela uma fotografia através da grade. | Máscara com o próprio padrão. |
| R15 | 13,5–15,8 s | Corte seco para mockups (cartão de visita, cubo 3D, palco) e lockup final num palco. | Aplicações / encerramento de case. |

**Leituras gerais**

1. **Tudo nasce de duas formas e de um ângulo.** O triângulo, o quadrado e a diagonal da hipotenusa geram o símbolo, as máscaras de transição (R7, R9, R12) e o padrão (R13). Esse é o princípio mais valioso da peça.
2. **As transições quase nunca são fades.** São escala (R5, R10) ou máscara geométrica (R7, R9, R12, R14), o que cria a sensação de continuidade.
3. **Ritmo:** uma ideia a cada 1–2 s, com uma única pausa longa (R4). A peça é densa porque mostra um sistema de identidade inteiro.
4. **Paleta:** escuro + claro + uma cor. A cor funciona como evento (entrada de painel, onda), não como decoração.
5. **Pontos fracos para o nosso caso:** o *motion blur* rasgado (R5, R13) é próximo de um glitch gratuito; o halo radial (R1–R4) é um clichê de "tech glow"; R11 e R15 mostram textos genéricos e mockups.

**Por que a referência não pode ser seguida como sequência:** ela é a **apresentação de um case de identidade** (≈16 s, vertical, para rede social). Uma intro de site precisa durar poucos segundos, não pode mostrar textos fictícios (*Display Title*, créditos, nome da fonte) e precisa terminar **dentro** da página, não em um mockup.

---

## 2. O que levamos e o que deixamos

| Levamos (a lógica) | Deixamos (a forma) |
|---|---|
| A marca se apresenta por **construção geométrica** antes de aparecer pronta (R1–R2). | O símbolo, o nome, o azul e o halo radial da Atlas. |
| **Uma forma vira o espaço**: ampliação que transforma o símbolo em layout (R5–R6). | O desfoque "rasgado" (R5, R13) e qualquer glitch. |
| **Transições por máscaras derivadas da própria marca** (R7, R9, R12). | A diagonal da Atlas: as nossas máscaras devem vir das curvas do olho `[depende do ativo]`. |
| **Contraste como evento**: inversão positivo/negativo (R8). | Díptico/tríptico em sequência e o sistema de três cores. |
| **A assinatura termina num canto** (R5–R6), o que na web corresponde ao cabeçalho. | Microtextos, specimen tipográfico, mockups, palco 3D, formato vertical e a ordem das cenas. |

---

## 3. Restrições comuns às três direções

- O olho é sempre o "O": `[olho]MEGA`, nunca `[olho]OMEGA`; nenhum "O" tipográfico adicional.
- Nenhum texto além do wordmark (e, na saída, dos textos reais da home).
- Preto, branco e espaço negativo como base; outra cor só se estiver no manual.
- Sem partículas, neon, glitch, halo ou 3D.
- Termina na home real; pulável; com versão para `prefers-reduced-motion`; se falhar, a home aparece sem bloqueio.
- As durações abaixo são **estimativas para orientar o storyboard (etapa 03)**, não metas; serão definidas por teste no laboratório.

---

## 4. Três direções

### D1 · Calibragem — traçado e foco

**Ideia central.** O olho é construído como um instrumento de precisão: um único traço contínuo desenha o contorno, o elemento interno entra levemente fora de escala e "encontra o foco", e o olho, já sólido, ocupa o lugar do O enquanto MEGA se revela a partir dele. Em seguida, o lockup viaja até o cabeçalho.

**Sensação.** Engenharia, exatidão, silêncio. Uma empresa que mede antes de agir.

**Papel do olho.** Objeto sendo construído e calibrado. É o mesmo elemento do primeiro ao último frame (continuidade total).

**Ritmo.** Traço contínuo de velocidade quase constante → micro-ajuste de foco com desaceleração longa → composição curta e limpa → deslocamento ao cabeçalho.

```
K1 traço              K2 foco               K3 lockup             K4 home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│                │    │                │    │                │    │ ◉MEGA      ≡   │
│      ╭──       │    │      (◉)       │    │    ◉MEGA       │    │ ────────────── │
│     ╱          │    │   escala 1.0x  │    │                │    │   hero real    │
│                │    │                │    │                │    │                │
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
 hairline desenha      interno assenta;      MEGA sai de trás     lockup encolhe até
 o contorno real       o olho preenche       do olho (máscara)    o header (Flip)
```

**Transições.** Traçado → preenchimento → máscara horizontal nascendo do olho → transformação espacial até o cabeçalho.

**Relação com a home.** Termina exatamente no logotipo do cabeçalho; a home surge por trás com uma transição discreta. É a saída mais "invisível" das três.

**Duração estimada.** 2,5–3,5 s.

**Riscos.**
- *Genérico:* o *logo reveal* por traçado de SVG é muito comum em templates. A mitigação depende de detalhes autorais (traço único, foco), que são sutis.
- *Impacto:* moderado; comunica precisão, mas impressiona pouco.
- *Proximidade com a referência:* R1–R4 têm a mesma estrutura (traço → preenchimento → lockup).
- *Técnico:* `[depende do ativo]` se o olho for um preenchimento composto sem contorno traçável, será preciso usar máscaras ou derivar o contorno do path oficial, sem redesenhá-lo.

---

### D2 · Abertura — escala e passagem

**Ideia central.** A intro começa **dentro do olho**. A primeira imagem é um fragmento do olho em escala extrema: curvas em preto e branco cortadas pelo quadro, quase abstratas. Uma única "câmera" recua continuamente, e o visitante percebe que estava olhando por dentro da marca. O olho chega ao tamanho do lockup, assenta com precisão e assume o lugar do O em MEGA. No clímax, o espaço interno do olho se abre como uma abertura de lente e **a home é revelada através do olho**, enquanto a assinatura termina no cabeçalho.

**Sensação.** Impacto e curiosidade que se resolvem em clareza: "esta empresa enxerga o detalhe e o todo".

**Papel do olho.** Primeiro é o espaço (cenário), depois o objeto (marca) e por fim a passagem (a janela para o site).

**Ritmo.** Abertura contemplativa (formas grandes deslizando devagar) → recuo que acelera e desacelera em um único gesto → assentamento curto do lockup → abertura rápida e decidida.

```
K1 dentro             K2 recuo              K3 lockup             K4 abertura → home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│████████▓▓      │    │                │    │                │    │ ◉MEGA      ≡   │
│██████╱         │    │     ╭────╮     │    │    ◉MEGA       │    │  ╭──────────╮  │
│████╱      ░░   │    │     │ ◉  │     │    │                │    │  │ hero real│  │
│██╱             │    │     ╰────╯     │    │                │    │  ╰──────────╯  │
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
 curvas do olho        a câmera recua;       olho assenta como O;  o espaço interno do
 a ~30–40×, P&B        o olho se revela      MEGA se revela        olho se expande e
 (supergráfico)        inteiro               (máscara)             mostra a página
```

**Transições.** Uma única escala contínua (sem cortes) → máscara de texto → máscara com a forma interna do olho em tela cheia.

**Relação com a home.** É a mais orgânica das três: a página não aparece *depois* da intro, ela é vista *através* da marca. A metáfora (olho = atenção ao detalhe) reforça a mensagem comercial sem nenhum texto.

**Duração estimada.** 3–4,5 s.

**Riscos.**
- *Genérico:* *zoom-out* revelador é um recurso conhecido ("intro de produtora"). A mitigação é o enquadramento inicial autoral (composição em P&B, sem efeitos) e a abertura final, que é específica da Omega.
- *Leitura:* no primeiro segundo a marca é intencionalmente ilegível. Se esse trecho for longo, confunde; precisa ser curto.
- *Dois finais competindo:* a abertura da lente e a ida do lockup ao cabeçalho podem disputar atenção. A ordem e a sobreposição exata ficam para o storyboard (03) e o *handoff* (08).
- *Técnico:* uma máscara em tela cheia com a forma do olho precisa ter bom desempenho em celular (`clip-path`/`mask` com transform é viável, mas tem de ser medido). Escala de 30–40× em SVG exige atenção à nitidez e ao *subpixel*.
- *Responsivo:* em telas estreitas, o enquadramento inicial precisa de um recorte próprio, sem mudar a coreografia.
- `[depende do ativo]` o olho precisa de uma forma interna fechada (ou de um espaço negativo central) para servir de abertura. Se não houver, o final usa só a saída de D1 e o resto do conceito permanece.

---

### D3 · Sistema — repetição e escolha

**Ideia central.** A marca como sistema. Um olho se replica numa grade modular, uma onda de contraste atravessa a grade invertendo as células entre preto e branco, e as células se apagam em ondas até sobrar um único olho, o escolhido, que vira o O de MEGA. A mensagem: método, escala e precisão de escolha.

**Sensação.** Capacidade, volume, energia. É a mais "tecnológica" das três.

**Papel do olho.** Primeiro uma unidade modular, depois o indivíduo.

**Ritmo.** Pulsado: multiplicação em *stagger* → onda → eliminação → desaceleração no lockup.

```
K1 réplica            K2 onda               K3 escolha            K4 home
┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ◉ ◉ ● ● ● ◉ ◉  │    │                │    │ ◉MEGA      ≡   │
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ◉ ● ● ● ◉ ◉ ◉  │    │    ◉MEGA       │    │ ────────────── │
│ ◉ ◉ ◉ ◉ ◉ ◉ ◉  │    │ ● ● ● ◉ ◉ ◉ ◉  │    │                │    │   hero real    │
└────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
 o olho se replica     inversão P/B          sobra um; MEGA       lockup vai ao
 do centro p/ bordas   percorre a grade      se revela            header (Flip)
```

**Transições.** *Stagger* radial → onda de inversão → eliminação em ondas → Flip.

**Relação com a home.** A saída é igual à de D1; a grade pode deixar um eco momentâneo durante a transição, sem alterar o design da home.

**Duração estimada.** 3,5–5 s.

**Riscos.**
- *Cópia:* é a mais próxima da referência (R13: grade + onda de cor), com risco real de parecer uma adaptação da Atlas.
- *Poluição:* dezenas de olhos na tela contrariam o "minimalista; complexidade na coreografia, não na tela"; o "grid de logos" é um clichê.
- *Leitura:* um olho pequeno repetido perde os detalhes finos `[depende do ativo]`.
- *Técnico:* centenas de elementos animados pedem `<use>` + transform ou canvas; o custo no celular é o maior das três.
- *Usabilidade:* é a mais longa e a que mais se parece com uma "espera".

---

## 5. Comparação

Notas de 1 (fraco) a 5 (forte), atribuídas por julgamento e justificadas acima. Não são medições.

| Critério | D1 Calibragem | D2 Abertura | D3 Sistema |
|---|:-:|:-:|:-:|
| **Identidade:** o olho como protagonista, fiel à marca | 5 | 5 | 3 |
| **Impacto:** a reação "imagine o que fazem por mim" | 3 | 5 | 4 |
| **Originalidade:** distância da referência e dos templates | 2 | 4 | 2 |
| **Viabilidade:** SVG/CSS/GSAP, desempenho, pouco risco | 5 | 4 | 3 |
| **Usabilidade:** brevidade, clareza, saída limpa para a home | 5 | 4 | 3 |
| **Total** | 20 | **22** | 15 |

---

## 6. Recomendação: **D2 · Abertura**, com o assentamento de foco de D1

**Por quê:**

1. **É a única em que a saída faz parte do conceito.** A home é revelada *através* do olho. Isso responde diretamente a "terminar de forma orgânica na página real" e evita a sensação de vídeo separado.
2. **A complexidade fica na coreografia, não na tela.** Há um único elemento (o olho), uma única câmera contínua e duas cores. É minimalista no frame e sofisticada no movimento.
3. **Aproveita a melhor lógica da referência sem copiar a sequência.** Usa o princípio "a forma vira o espaço" (R5–R6) e o de "máscaras derivadas da marca" (R7), mas não usa painéis, grade, specimen ou construção por guias.
4. **A metáfora vende sem texto.** Olho = atenção ao detalhe = "se eles cuidam assim do próprio site…".
5. **Tem um plano B dentro dela.** Se o ativo não permitir a abertura, o final de D1 (Flip ao cabeçalho) substitui só o último gesto, mantendo início e meio.

**O que vem de D1:** no K3, o elemento interno do olho entra levemente fora de escala e assenta (o "foco"). É o detalhe de precisão que dá personalidade ao lockup sem acrescentar efeitos.

**Pontos a decidir nas próximas etapas (não agora):**
- *Etapa 02:* se o SVG oficial tem uma forma interna utilizável como abertura e qual recorte do olho funciona como supergráfico no K1.
- *Etapa 03:* a ordem final entre a abertura e o lockup no cabeçalho, e a comparação entre as versões compacta (~3 s) e expressiva (~4,5 s).
- *Etapa 08:* o *handoff* real com o layout da home.

**Movimento reduzido (para todas as direções):** sem escala nem abertura. O lockup aparece estático por um instante e a home surge com transição de opacidade curta, ou diretamente.

---

## 7. Para avançar (critério da etapa 01)

1. **Aprovar uma direção:** D2 (recomendada), D1, D3 ou uma combinação explícita.
2. **Ativos oficiais (necessários para a etapa 02):** olho e wordmark em SVG, variantes (positivo/negativo, horizontal/vertical, se houver), manual ou regras de proporção e área de proteção, cores e tipografia oficiais.
3. **Site:** o código da home ainda não está no repositório. É preciso informar se ele será trazido para cá (e com qual stack) ou se será criado neste projeto. As etapas 04 e 08 dependem disso.
4. **Referência:** o vídeo da Atlas não foi versionado porque o repositório é público. Confirme se prefere mantê-lo só localmente (padrão atual) ou se quer outro arranjo.

---

## Apêndice A · Reproduzir a análise de frames

Com o vídeo salvo localmente em `docs/brand-intro/reference/atlas.mp4` (pasta ignorada pelo git):

```bash
cd docs/brand-intro/reference
# Visão geral: 4 fps, folhas de 8×2 frames (4 s por folha)
ffmpeg -i atlas.mp4 -vf "fps=4,scale=200:-1,tile=8x2:padding=4:color=gray" sheet_%02d.png
# Detalhe da tela do notebook (construção e lockup, 0–3,6 s, 8 fps)
ffmpeg -ss 0 -t 3.6 -i atlas.mp4 -vf "crop=440:290:20:335,fps=8,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 open.png
# Detalhe de painéis (4,4–9,2 s) e padrão (8,6–13,4 s), 6 fps
ffmpeg -ss 4.4 -t 4.8 -i atlas.mp4 -vf "crop=440:290:20:335,fps=6,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 mid.png
ffmpeg -ss 8.6 -t 4.8 -i atlas.mp4 -vf "crop=440:290:20:335,fps=6,scale=300:-1,tile=6x5:padding=3:color=gray" -frames:v 1 late.png
# Cortes de cena (resultado: só 13,5 s)
ffmpeg -i atlas.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'
```
