# Brand Intro Omega Tech — 03 · Storyboard e timeline

**Status:** aprovado em 2026-12-14 (versão compacta como ponto de partida) · **Data:** 2026-12-14
**Escopo desta etapa:** narrativa, cenas, tempos, versões compacta e expressiva, desktop, celular, movimento reduzido e critérios de aprovação. Nada foi integrado à home e o `omega-site` não foi alterado.

**Decisões recebidas ao aprovar a etapa 02** (resposta "prossegue", em 2026-12-14):
- o vetor provisório é a base de trabalho;
- a intro usa só o olho do logo;
- valem os invariantes e as variáveis de `motion-language.md` §5;
- `#0066FF` é o azul de trabalho.

**Figuras e animáticos desta etapa:**
- `capturas/03-quadros-desktop.webp` e `capturas/03-quadros-celular.webp`: 12 quadros-chave (Q0–Q11), gerados do vetor provisório;
- `capturas/03-timeline.webp`: linha do tempo das duas versões no mesmo eixo;
- `capturas/03-animatico-compacta-desktop.mp4`, `03-animatico-expressiva-desktop.mp4` e `03-animatico-compacta-celular.mp4`: **animáticos de esboço** (30 quadros/s). Servem para julgar história, ritmo e enquadramento. **Não são a animação final**: não têm acabamento e mostram a home como uma captura parada.

Quadros e animáticos saem de `ferramentas/storyboard_03.cjs`, que usa o motor `ferramentas/storyboard_03_motor.js` (tempos, câmera e máscaras). Os números deste documento foram medidos nele.

---

## 1. A história

> Começamos **dentro** do olho da Omega. A câmera recua até o olho nos encarar e ganhar foco; o nome sai do próprio olho; o logo vai para o seu lugar no cabeçalho, e o olho se abre para a home.

| Ato | Cenas | O que o visitante entende, sem explicação |
|---|---|---|
| **Início** | C0 palco · C1 corte | "Formas brancas e precisas sobre o azul." É abstrato de propósito, e já são formas da marca. |
| **Desenvolvimento** | C2 recuo · C3 foco | "É um olho… e ele está olhando para mim." O olho fica inteiro no quadro em 0,74 s (compacta, desktop). |
| **Clímax** | C4 nome | "É a Omega Tech." O lockup completo e **parado**: o único instante de imobilidade total. |
| **Passagem** | C5 pouso · C6 abertura | "O logo foi para o lugar dele, e o site se abriu por um olho." O último estado da intro é a própria home. |

Os quadros Q2 → Q5 → Q7 → Q9 contam a história sozinhos (prancha `03-quadros-*`).

### O que entrou e o que ficou de fora

O guia pede que formação, revelação, escala, painéis/padrões e saída só entrem se servirem ao conceito:

| Recurso | Entrou? | Onde e por quê |
|---|---|---|
| Formação geométrica | Sim, mínima | C1 (a varredura no ângulo da fenda) e C3 (o foco da pupila). É o olho se "fazendo", sem desenhar contornos. |
| Revelação da marca | Sim | C4: o nome sai do entalhe. |
| Escala | Sim: é a espinha da peça | C2, C4 e C5 são a mesma câmera em escalas diferentes. |
| Painéis, repetição, padrões | **Não** | Seria uma segunda linguagem visual (território da D3, não aprovada), aproximaria da composição em painéis da Atlas e transformaria a peça em colagem. |
| Saída orgânica | Sim | C5 e C6 usam o cabeçalho e a amêndoa do hero reais. |
| Texto, som, flashes | Não | Só o wordmark. Sem áudio, sem lampejos. |

---

## 2. Como o movimento é construído

**Escalas** (definidas em `motion-language.md` §5.1, agora com valores):

| | Desktop 1440×900 | Celular 390×844 | Regra |
|---|---|---|---|
| **E3** dentro do olho | olho com 4.608 px (3,2× a largura da tela) | olho com 2.379 px (6,1×) | enquadrado na fenda |
| **E2** o olho sozinho | olho com 753 px | olho com 312 px | o menor entre 80% da largura e 62% da altura; pupila no centro da tela |
| **E1** o logo no centro | lockup com 576 px | lockup com 281 px | desktop: 40% da largura, entre 480 e 640 px; celular: 72% |
| **E0** o logo no cabeçalho | 163 px (o desenho do PNG de 164×36) | 145 px (PNG de 146×32) | posição e tamanho do logo real |

**Revisto na etapa 06 (aprovado):** E3 passou a ser calculado pela área da tela (olho com 4,1 × √(W·H) de largura). Nas duas telas acima, o olho muda 1% (4.668 e 2.352 px); em outras proporções, a janela da marca deixa de variar 3×. Ver `compositions.md`, §3.

**Toda mudança de escala é uma câmera só**, com escala uniforme em torno de um ponto fixo (pivô):
- **C2, E3 → E2:** o pivô é a fenda. Ela fica parada na tela (em 444, 441 no desktop) e tudo se afasta dela.
- **C4, E2 → E1:** o pivô cai praticamente na fenda de novo: a 4 unidades do vetor dela no desktop e a 16 no celular (o olho tem 243 de largura). Os dois recuos parecem um só gesto, em dois tempos, com o foco no meio.
- **C5, E1 → E0:** o pivô fica fora da tela, acima e à esquerda. Por isso o logo viaja em **linha reta** até o cabeçalho, diminuindo.
- **C6:** a abertura cresce a partir do centro da esfera do hero.

A escala é interpolada em **logaritmo** para que a velocidade percebida seja constante (uma escala linear parece acelerar no fim de um recuo).

**As frentes de revelação são bordas da marca em movimento:**
- **C1:** a frente é paralela ao corte da fenda (**46,6°**). Quando passa pela borda de 46,6° da pálpebra inferior, as duas coincidem, e a frente "entrega" a forma.
- **C4:** a frente é paralela ao corte superior do entalhe (**31,4°**). Como ela se inclina para a direita, o topo das letras aparece antes e TECH, que está mais abaixo, vem naturalmente depois de MEGA. O atraso sai do próprio ângulo.

---

## 3. Cenas

Tempos no formato **compacta / expressiva**. Os pontos focais são os da `motion-language.md` §5.1.

### C0 · Palco

- **Enquadramento:** tela cheia em `#0066FF`.
- **Estado inicial → final:** azul liso → azul liso.
- **Elementos:** o palco, uma camada fixa sobre a home.
- **Técnica:** o palco já está na primeira pintura (decidido na etapa 04/08: classe no `<html>` antes da hidratação). A linha do tempo só começa quando o SVG está pronto. Se não ficar pronto a tempo, a intro é cancelada (etapa 08).
- **Duração:** 0,15 / 0,20 s.
- **Sobreposição e easing:** nenhuma.
- **Ponto focal:** nenhum.
- **Ligação com a próxima:** é o mesmo azul do cabeçalho, onde a intro termina. A primeira forma branca aparece em 0,19 / 0,26 s.

### C1 · Corte (Q1, Q2)

- **Enquadramento:** E3, com a fenda a 31% da largura no desktop e a 21% no celular.
- **Estado inicial → final:** azul → composição abstrata: a ponta da pálpebra inferior (um pico com o corte de 46,6°), a pálpebra superior na diagonal e, no desktop, a borda da pupila entrando pela direita.
- **Elementos:** pálpebras e pupila.
- **Técnica:**
  - máscara de semiplano com a borda a 46,6°, vinda do canto de baixo à direita;
  - o percurso começa no primeiro branco e termina no último, sem tempo morto.
  - O sentido contrário foi testado e deixava uma faixa solta no meio do caminho.
- **Duração:** 0,35 / 0,55 s.
- **Sobreposição:** a câmera (C2) começa a derivar na segunda metade.
- **Easing:** power2.inOut.
- **Ponto focal:** F-fenda.
- **Ligação com a próxima:** quando a varredura termina, a imagem já está se afastando. Ela nunca para.

### C2 · Recuo (Q3, Q4)

- **Enquadramento:** E3 → E2.
- **Estado inicial → final:** trecho do olho → o olho inteiro, grande, com a pupila no centro.
- **Elementos:**
  - o grupo do olho;
  - a pupila está em escala 1,10 e ainda sem brilho.
- **Técnica:**
  - transformação do grupo (escala uniforme + translação), com pivô na fenda;
  - zoom de 6,1× no desktop e 7,6× no celular.
- **Duração:** 0,90 / 1,25 s.
- **Sobreposição:** começa 0,10 / 0,15 s depois de C1; C3 entra nos últimos 0,20 / 0,30 s.
- **Easing:** `cubic-bezier(.70, 0, .18, 1)`. Começa como deriva, acelera e assenta devagar.
- **Ponto focal:** F-fenda → o olho inteiro.
- **Ligação com a próxima:** a câmera assenta enquanto a pupila começa a focar.

### C3 · Foco (Q4 → Q5)

- **Enquadramento:** E2 parado.
- **Estado inicial → final:**
  - a pupila passa de 1,10 para 1,00;
  - o brilho cresce de 0 até o raio real.
- **Elementos:** pupila e brilho.
- **Técnica:**
  - escala concêntrica na pupila (`transform-box: fill-box`, origem no centro);
  - raio do círculo da máscara do brilho, crescendo a partir do próprio centro, a 31°.
- **Duração:** pupila 0,40 / 0,60 s; brilho 0,35 / 0,50 s, começando 0,10 / 0,15 s depois.
- **Easing:** power3.out (pupila) e power2.out (brilho).
- **Ponto focal:** F-pupila → F-brilho.
- **Ligação com a próxima:** só com o olho completo a câmera volta a recuar.

**Por que o foco acontece em E2 e não no tamanho do logo**, como a D2 previa: o primeiro quadro gerado mostrou que, em E1, a pupila tem cerca de 37 px no desktop (18 px no celular). A mudança de foco seria de 3 a 4 px, invisível. Em E2 ela tem cerca de 200 px no desktop e 83 px no celular. É o único ajuste de conceito desta etapa.

### C4 · Nome · clímax (Q6, Q7)

- **Enquadramento:** E2 → E1, com o lockup centralizado.
- **Estado inicial → final:** o olho sozinho → `[olho]MEGA` + TECH completos e parados.
- **Elementos:** o grupo inteiro; máscara sobre MEGA e TECH.
- **Técnica:**
  - segundo recuo, com pivô praticamente na fenda (zoom de 5,5× no desktop e 4,7× no celular);
  - ao mesmo tempo, uma máscara de semiplano com a borda a 31,4°, ancorada na altura do entalhe, anda para a direita e revela MEGA letra a letra, com TECH logo atrás.
- **Duração:**
  - recuo 0,60 / 0,90 s;
  - nome 0,55 / 0,80 s, começando 0,10 / 0,20 s depois do recuo;
  - clímax parado: 0,25 / 0,50 s.
- **Easing:** recuo `cubic-bezier(.5, 0, .2, 1)`; nome power3.inOut.
- **Ponto focal:** entalhe → MEGA → lockup.
- **Ligação com a próxima:** depois da pausa, o lockup inteiro parte para o cabeçalho.

**Alternativas testadas para a frente do nome:**
- *X do entalhe*, com as duas retas: cortava as hastes das letras em pontas de seta ("▸"), com cara de botão de *play*.
- *Vertical:* limpa, mas sem relação com a marca.

Ficou a de 31,4°. As outras ficam como opção no laboratório.

**Revisto na etapa 05 (aprovado):** no laboratório, a de 31,4° mostrou a quina de cima do M solta ao lado do olho por ~0,15 s, uma cunha como a da frente em X. A vertical, que segue as hastes das letras, passou a ser o padrão; a de 31,4° ficou como opção. Ver `logo-formation.md`, §4.2.

**Revisto na etapa 07 (aguardando aprovação):** o nome passou a começar em 1,62 / 2,28 s (era 1,50 / 2,15), com a curva `cubic-bezier(.3, 0, .2, 1)` no lugar da power3.inOut; o fim continua em 2,05 / 2,95 s. Com os tempos acima, na compacta, o M aparecia com 88% do zoom do segundo recuo por fazer, enorme, e a primeira haste dele ficava 5 quadros sozinha ao lado do olho, lida como "OI" (7,5 quadros na expressiva). Agora o M chega logo depois do pico de velocidade do recuo, com metade do zoom por fazer, e a haste passa em 2 quadros (3,3 na expressiva). Os tempos do storyboard continuam no laboratório (`?tempos=storyboard`). Ver `timeline.md`, §3.

### C5 · Pouso (Q8)

- **Enquadramento:** E1 → E0.
- **Estado inicial → final:** o lockup no centro → posição e tamanho exatos do logo do cabeçalho: 164×36 em (152, 23) no desktop e 146×32 em (20, 20) no celular.
- **Elementos:** o grupo inteiro.
- **Técnica:**
  - escala uniforme em torno de um pivô fora da tela, o que dá uma trajetória reta;
  - na implementação, o destino é medido no logo real (Flip ou equivalente, etapa 04/08).
- **Duração:** 0,50 / 0,65 s, com redução de 3,5× no desktop e 1,9× no celular.
- **Sobreposição:** a abertura (C6) começa nos últimos 0,20 / 0,25 s.
- **Easing:** power3.inOut, com a escala em logaritmo.
- **Ponto focal:** lockup → cabeçalho.
- **Ligação com a próxima:** quando a abertura começa, o logo já está no canto e a abertura no centro, então os dois movimentos não disputam o mesmo lugar.

### C6 · Abertura · passagem (Q9, Q10, Q11)

- **Enquadramento:** palco azul com o logo já no cabeçalho.
- **Estado inicial → final:** azul → a home inteira.
- **Elementos:** um furo no palco com o mesmo desenho da amêndoa do hero (as mesmas curvas quadráticas), centrado na esfera do hero: em (720, 268) no desktop e (196, 182) no celular.
- **Técnica (máscara: `path` com `evenodd` ou `clip-path`), em duas fases:**
  1. **Abre** de 0 até a **linha interna do hero**, a linha por onde corre a bolinha (0,779 da amêndoa externa). Nesse instante, a borda da abertura coincide com o desenho do hero. Na expressiva, esse quadro segura 0,12 s (Q9: o site visto através do olho).
  2. **Cobre** a tela, acelerando: a amêndoa vai a 5,4× no desktop e 8,6× no celular.
     - No alto, a curva revela o cabeçalho, que tem o mesmo azul do palco, sem salto.
     - O azul sobra nos cantos de baixo e some por último.
- **Duração:** 0,30 + 0,40 s na compacta; 0,40 + 0,12 + 0,48 s na expressiva.
- **Easing:** power3.out até a linha; power2.in até cobrir.
- **Ponto focal:** a esfera do hero → a página.
- **Fim:**
  - o palco e o logo da intro saem da página;
  - o logo real do cabeçalho já está embaixo, no mesmo lugar;
  - a esfera do hero e o seu olho avulso aparecem no lugar deles, sem animação da intro (regra dos dois olhos).

---

## 4. Linha do tempo

Segundos desde o início. Figura: `capturas/03-timeline.webp`.

| Faixa | Compacta | Expressiva |
|---|---|---|
| C0 palco | 0,00–0,15 | 0,00–0,20 |
| C1 corte | 0,15–0,50 | 0,20–0,75 |
| C2 recuo E3 → E2 | 0,25–1,15 | 0,35–1,60 |
| C3 pupila | 0,95–1,35 | 1,30–1,90 |
| C3 brilho | 1,05–1,40 | 1,45–1,95 |
| C4 recuo E2 → E1 | 1,40–2,00 | 1,95–2,85 |
| C4 nome | 1,50–2,05 · **1,62–2,05** desde a etapa 07 | 2,15–2,95 · **2,28–2,95** desde a etapa 07 |
| clímax parado | 2,05–2,30 | 2,95–3,45 |
| C5 pouso E1 → E0 | 2,30–2,80 | 3,45–4,10 |
| C6 abre até o hero | 2,60–2,90 | 3,85–4,25 |
| C6 segura na linha do hero | — | 4,25–4,37 |
| C6 cobre a tela | 2,90–3,30 | 4,37–4,85 |
| **Total** | **3,30 s** | **4,85 s** |

---

## 5. Compacta × expressiva

São as mesmas cenas e os mesmos estados (os quadros Q0–Q11 valem para as duas); muda só o tempo.

| | Compacta | Expressiva |
|---|---|---|
| Duração | 3,30 s | 4,85 s |
| O olho fica inteiro no quadro | 0,74 s (desktop) · 0,87 s (celular) | 1,03 s · 1,21 s |
| O nome fica completo | 2,05 s | 2,95 s |
| Clímax parado | 0,25 s | 0,50 s |
| Segura na linha do hero | não | 0,12 s |
| Pico do recuo (variação de escala por quadro, a 60 quadros/s) | 15% (desktop) · 17% (celular) | 11% · 12% |

**Recomendação: começar o laboratório pela compacta (3,3 s)** como candidata para a home, mantendo a expressiva para a comparação da etapa 07. Motivos:
- a intro é vista uma vez por sessão e deve parecer uma peça, não uma espera;
- o guia pede uma duração inicial curta;
- a expressiva só acrescenta duas pausas, sem nenhuma informação nova.

**O ponto a verificar na compacta é o pico de 15–17% de escala por quadro.** Se o recuo parecer um salto e não um gesto, o laboratório pode esticar a linha do tempo inteira (`timeScale`) para algo perto de 3,8 s sem mudar nenhum estado.

**Justificativa dos tempos:**
- Os recuos são os trechos mais longos porque atravessam 6× e 5,5× de escala; com menos tempo, o pico por quadro passaria de 17%.
- O foco precisa de ~0,4 s para ser notado como gesto.
- O nome precisa ficar inteiro e parado por pelo menos 0,25 s. A leitura já começa durante a revelação e continua durante o pouso, então a pausa curta basta.
- A abertura precisa de ~0,7 s para ser lida como abertura, e não como um corte.

---

## 6. Desktop, celular e telas atípicas

- **Escalas proporcionais à tela**, pelas regras do §2. Em telas largas, o lockup em E1 para em 640 px.
- **Celular:**
  - E3 é mais fechado (6,1× a largura), para o quadro inicial continuar abstrato numa tela estreita (desde a etapa 06, isso sai da regra pela área, sem degrau em 640 px);
  - E2 é limitado pela largura (80%);
  - o pouso é curto (1,9×), porque o logo do celular já é grande em relação à tela.
- **Paisagem e telas baixas:** E2 passa a ser limitado pela altura (62%). Quando a tela é tão baixa que o olho do hero some (o hero o esconde quando o espaço dele fica abaixo de 90 px), a abertura não tem alvo. A proposta é abri-la no centro do hero com a proporção da amêndoa, decisão da etapa 08.
- **Medidas reais:** os alvos (logo do cabeçalho e amêndoa do hero) são medidos no layout real na hora (`getBoundingClientRect`), não fixados em pixels.
- **Mudança de tamanho durante a intro:** recalcular os alvos ou pular para o fim (etapa 08).

---

## 7. Movimento reduzido, pular e falhas (premissas para a etapa 08)

- **Movimento reduzido:**
  - o palco aparece com o lockup completo em E1, parado, por 0,6 s;
  - depois, o palco e o logo saem por opacidade em 0,3 s, num total de 0,9 s;
  - não há escala, varredura nem abertura.
  - A alternativa é não mostrar intro nenhuma. A escolha fica para a 08.
- **Pular:**
  - um botão "Pular introdução" acessível desde o primeiro quadro (discreto, branco, no canto de baixo), mais a tecla Esc;
  - ao pular, a intro vai para o estado final de C5 (logo no cabeçalho) e toca a abertura comprimida em 0,35 s, para a saída continuar orgânica.
- **Falha:**
  - se o SVG ou a linha do tempo não começarem em cerca de 1 s, o palco sai na hora;
  - sem JavaScript, o palco não existe.
- **Frequência:** uma vez por sessão (etapa 08).

---

## 8. Riscos e pontos para o laboratório

| # | Risco | Mitigação ou teste |
|---|---|---|
| 1 | Pico de velocidade da compacta (15–17% de escala por quadro) | ver no laboratório a 60 quadros/s; se parecer salto, `timeScale` até ~3,8 s |
| 2 | Abertura em tela cheia com máscara, no celular | medir quadros por segundo no laboratório; plano B: clip-path com polígono aproximado, ou um recolhimento do palco até o cabeçalho, como na D1 |
| 3 | Na abertura, a esfera e o olho avulso do hero aparecem enquanto o logo pousa: dois desenhos de olho na tela | é o estado normal da home (cabeçalho + hero); não há *morphing* nem continuidade sugerida entre eles |
| 4 | As animações do hero (bolinha, anéis, brilho) continuam rodando sob o palco | a bolinha está num ponto qualquer quando a abertura passa; aceitável. Coordenar só se incomodar (etapa 08) |
| 5 | O logo pousa sobre o PNG do cabeçalho, ~1% achatado | diferença de ~0,3 px; cabeçalho em SVG, se autorizado na etapa 08 |
| 6 | O primeiro branco só aparece em 0,19 / 0,26 s | se parecer carregamento, encurtar o C0 |
| 7 | A frente de 31,4° pode parecer "itálico" | comparar com a vertical no laboratório (feito na etapa 05: `logo-formation.md`, §4.2) |
| 8 | O animático usa a home como captura parada e não mede desempenho | o laboratório (04) roda no navegador, com a página real |

---

## 9. Critério de aprovação

O guia pede: narrativa compreensível sem explicação, tempo justificável, clímax definido e saída coerente com a home.

- **Narrativa compreensível sem explicação:** são quatro leituras sucessivas (§1). Os quadros Q2 → Q5 → Q7 → Q9 contam a história sem legenda.
- **Tempo justificável:** 3,3 s na compacta e 4,85 s na expressiva, com a justificativa de cada trecho e as velocidades medidas (§5).
- **Clímax definido:** C4, o lockup completo e parado (Q7), o único instante sem movimento.
- **Saída coerente com a home:**
  - o azul do palco é o do cabeçalho;
  - o logo pousa exatamente sobre o logo real;
  - a abertura tem o desenho da amêndoa do hero e passa pela linha dele;
  - nenhum texto novo é criado.

**Para aprovar:**
1. as cenas C0–C6, sem painéis nem padrões;
2. o foco da pupila em E2 (o olho sozinho e grande), em vez de no tamanho do logo;
3. as frentes de revelação nos ângulos da fenda (46,6°) e do entalhe (31,4°);
4. a compacta (3,3 s) como ponto de partida do laboratório, com a expressiva (4,85 s) para comparação;
5. as premissas de movimento reduzido, pular e falha (§7), que serão detalhadas na etapa 08.

---

## Apêndice · Reproduzir

Requer Node com Playwright e ffmpeg (com libwebp e libx264), ambos presentes no ambiente de nuvem.

```bash
cd docs/brand-intro
node ferramentas/storyboard_03.cjs /tmp/sb03 --animatico
```

O script grava em `/tmp/sb03`:
- os quadros (`quadros/*.png`);
- as pranchas `03-quadros-*.webp`;
- a linha do tempo `03-timeline.webp`;
- com `--animatico`, os três vídeos `03-animatico-*.mp4`.

Os tempos ficam em `VERSOES`, no começo de `storyboard_03_motor.js`, e as opções testadas (sentido da varredura e forma da frente do nome) em `OPCOES`.
