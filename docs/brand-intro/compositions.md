# Brand Intro Omega Tech — 06 · Composições

**Status:** aprovado em 2026-12-14 ("prossiga seguindo recomendações"), com a escala E3 pela área da tela · **Data:** 2026-12-14

**Escopo desta etapa:**
- o desenvolvimento visual das cenas aprovadas, do corte ao clímax (C1 a C4), testado em 11 telas, de 2560×1080 a 360×780;
- nada de painéis, repetição ou padrões: o storyboard aprovado deixou esses recursos de fora (§1);
- C0 (palco), C5 (pouso) e C6 (abertura) não mudaram;
- a home e a entrada real não foram alteradas, e o build do site continua igual ao da `main` (§9).

**Decisões recebidas ao aprovar a etapa 05** (resposta "prossegue conforme recomendações", em 2026-12-14):
- etapa 05 aprovada, com a frente do nome **vertical** como padrão;
- a frente de 31,4° fica só como opção no laboratório;
- autorização para a etapa 06.

**Onde está o código:** repositório `ramonfbmiranda/omega-site`, branch `claude/charming-turing-ex4qfg`, commit `e66538b` (sobre o `2500808` da etapa 05). Nada foi para a `main` nem foi publicado.

**Decisão aprovada:** a escala E3, que define a composição de abertura, passa a ser calculada pela **área da tela**, e não só pela largura (§3). Nas duas telas de referência do storyboard, a diferença fica em ~1%. A regra antiga continua no laboratório, para comparar: `/intro-lab?e3=largura`.

**Figuras desta etapa:**
- `capturas/06-composicoes.webp`: os quadros Q1, Q2, Q3, Q4 e Q7 nas 11 telas, com a regra nova;
- `capturas/06-e3-largura-x-area.webp`: o Q2 nas 11 telas com as duas regras, ao lado da janela, do zoom e do pico de escala.

As pranchas e os números saem de `ferramentas/composicoes_06.py` (que chama `composicoes_06.cjs`). O custo das máscaras sai de `ferramentas/custo_06.cjs`. As ferramentas rodam contra o laboratório aberto (§11).

---

## 1. O que o guia sugere e o que cabe no storyboard aprovado

O guia sugere escalas amplas, recortes, painéis, repetição controlada ou ondas de revelação, "quando fizerem sentido". Também pede o mínimo de variações que a narrativa exige.

| Recurso | Nesta etapa | Por quê |
|---|---|---|
| Escala ampla | **Sim**, é a abertura | Em E3 a tela mostra ~8% do olho, e a marca vira composição abstrata. Já é a espinha da peça (storyboard §1). |
| Recortes | **Sim**, os três da etapa 05 | Corte a 46,6°, frente vertical do nome e brilho. Nenhum recorte novo. |
| Espaço negativo e contraste | **Sim** | O azul do palco é o espaço negativo. A peça usa só duas cores, o azul e o branco da marca. |
| Painéis, repetição, padrões | **Não** | O storyboard aprovado os excluiu ("as cenas C0–C6, sem painéis nem padrões"). Seriam uma segunda linguagem visual e aproximariam a peça da composição em painéis da Atlas. Mudar isso pede um novo storyboard. |
| Ondas de revelação | **Não**, além da varredura do corte | A varredura de C1 já é a onda da peça. Uma segunda onda seria um efeito desconectado. |

A narrativa pede uma composição por cena, e as cenas já estavam aprovadas. A variação que importava era o **enquadramento**: a mesma composição tem de se sustentar em qualquer tela. O trabalho desta etapa se concentrou aí.

## 2. As composições, cena a cena

Cada cena nasce da anterior por uma câmera só, com escala uniforme em torno de um pivô:
- E3 → E2: pivô na fenda;
- E2 → E1: pivô em X2;
- E1 → E0: pivô em X.

As curvas partem e chegam com velocidade zero, e as cenas se sobrepõem como no storyboard:
- o recuo começa durante o corte;
- o brilho começa durante o foco da pupila;
- o nome começa durante o segundo recuo.

Não há corte de montagem: do Q2 ao Q4 são as mesmas formas se afastando.

| Quadro | O que a tela mostra | Branco (11 telas) |
|---|---|---|
| **Q1** · meio do corte (0,33 s) | Quase só azul. A ponta da pálpebra de baixo entra como um triângulo; nas telas largas, também a borda da pupila. | 5–25% |
| **Q2** · fim do corte (0,5 s) | A composição de assinatura, com três formas da marca: a faixa da pálpebra de cima a 46,6°, o pico da pálpebra de baixo e o arco da pupila. Só o ângulo e a curva da marca, ainda sem ler como olho. | 28–56% |
| **Q3** · meio do recuo | O olho se recompõe em volta da fenda, que fica parada; a pupila entra inteira. | 30–49% |
| **Q4** · o olho em E2 | O olho sozinho e inteiro, com espaço negativo em volta. | 13–22% |
| **Q7** · clímax em E1 | O lockup [olho]MEGA TECH no centro; o azul ocupa 95–99% da tela. | 1–5% |

## 3. Escala E3: da largura para a área (decisão aprovada)

**O problema.** No storyboard, o tamanho do olho em E3 dependia só da largura da tela: 3,2 W, ou 6,1 W abaixo de 640 px. A regra foi calibrada em duas telas, 1440×900 e 390×844. Na matriz de 11 telas, o trecho da marca visto em E3 (a "janela") variou 3,2× de área, de 2.433 a 7.689 unidades². Três efeitos apareceram:
- **Tablet em pé (768×1024):** a janela é a maior, com o dobro da área. No Q2, o olho já se lê como olho, com o arco da pupila e as duas pálpebras, e a abertura abstrata se perde. O recuo encolhe para 4,0×.
- **Ultralarga (2560×1080) e celular deitado (844×390):** a janela é a mais baixa. O recuo vai a 9,1× e 8,3×, e o pico de escala por quadro, a 18,5% e 17,7%. O storyboard aprovou um pico de 15–17% (§5, risco 1).
- **O salto em 640 px:** uma tela de 639 px mostrava o olho com 3.898 px; uma de 640 px, com 2.048 px. Quase o dobro, por 1 px de diferença.

**A regra nova.** Em E3, o olho tem **4,1 × √(W·H)** de largura. Com isso, a tela mostra sempre a mesma área da marca, (243,01 / 4,1)² ≈ 3.513 unidades², ~8% do retângulo do olho, em qualquer proporção. O 4,1 reproduz as duas telas aprovadas: o olho fica 1,3% maior no desktop e 1,1% menor no celular. Ali, as composições do storyboard não mudam.

| Tela | Largura (storyboard): janela · zoom · pico · Q2 | Área (etapa 06): janela · zoom · pico · Q2 |
|---|---|---|
| ultralarga 2560×1080 | 76×32 · 9,1× · **18,5%** · 28% | 91×38 · 7,5× · 16,8% · 36% |
| full HD 1920×1080 | 76×43 · 6,8× · 15,9% · 29% | 79×44 · 6,5× · 15,9% · 32% |
| desktop 1440×900 | 76×47 · 6,1× · 15,1% · 31% | 75×47 · 6,2× · 15,1% · 30% |
| notebook 1280×720 | 76×43 · 6,8× · 15,9% · 29% | 79×44 · 6,5× · 15,5% · 32% |
| tablet deitado 1024×768 | 76×57 · 5,1× · 15,4% · 34% | 68×51 · 5,7× · 15,4% · 28% |
| tablet em pé 768×1024 | **76×101** · **4,0×** · 14,9% · **50%** | 51×68 · 5,9× · 14,9% · 38% |
| celular deitado 844×390 | 76×35 · 8,3× · **17,7%** · 28% | 87×40 · 7,2× · 16,4% · 35% |
| celular grande 430×932 | 40×86 · 7,6× · 16,9% · 56% | 40×87 · 7,5× · 16,8% · 56% |
| celular 390×844 | 40×86 · 7,6× · 16,9% · 56% | 40×87 · 7,5× · 16,8% · 56% |
| celular 360×780 | 40×86 · 7,6× · 16,9% · 56% | 40×87 · 7,5× · 16,8% · 56% |
| celular curto 375×667 | 40×71 · 7,6× · 16,9% · 47% | 44×79 · 6,8× · 16,0% · 49% |

Como ler a tabela:
- *janela*: o trecho da marca visto em E3, em unidades do vetor (o olho tem 243×180);
- *zoom*: o recuo de E3 até o olho inteiro (E2);
- *pico*: a maior variação de escala entre dois quadros da compacta, a 60 quadros/s;
- *Q2*: a fração de branco no fim do corte.

**O resultado:**
- o zoom do recuo fica entre 5,7× e 7,5× (antes, 4,0× a 9,1×);
- o pico fica em até 16,8%, dentro do aprovado;
- o salto em 640 px desaparece;
- na prancha `06-e3-largura-x-area`, todas as telas mostram a mesma família de composição: faixa diagonal, pico e arco da pupila;
- o tablet em pé volta a ser abstrato (38% de branco, antes 50%), e a ultralarga mostra o canto do olho em vez de uma fatia fina.

**O custo:** nas telas mais largas que o desktop, a janela fica um pouco mais alta e o Q2 ganha branco (36% na ultralarga, 35% no celular deitado). Continua abaixo do celular em pé.

**Para voltar à regra do storyboard:** trocar `REGRA_E3_PADRAO` para `'largura'` em `src/intro/motor.js`.

## 4. Enquadramentos largos e estreitos: densidade

Fração de branco em cada quadro-chave, com a regra nova (a prancha `06-composicoes` mostra os mesmos quadros):

| Tela | Q1 | Q2 | Q3 | Q4 | Q7 |
|---|---|---|---|---|---|
| ultralarga 2560×1080 | 5% | 36% | 37% | 13% | 1% |
| full HD 1920×1080 | 6% | 32% | 44% | 17% | 1% |
| desktop 1440×900 | 6% | 30% | 46% | 18% | 2% |
| notebook 1280×720 | 6% | 32% | 44% | 17% | 2% |
| tablet deitado 1024×768 | 8% | 28% | 49% | 22% | 2% |
| tablet em pé 768×1024 | 16% | 38% | 44% | 20% | 2% |
| celular deitado 844×390 | 5% | 35% | 40% | 14% | 5% |
| celular grande 430×932 | 25% | 56% | 30% | 13% | 2% |
| celular 390×844 | 25% | 56% | 30% | 13% | 2% |
| celular 360×780 | 25% | 56% | 30% | 13% | 2% |
| celular curto 375×667 | 22% | 49% | 35% | 15% | 2% |

- **O celular em pé é o mais denso no Q2 (56%).** É a composição aprovada no storyboard: a regra antiga também dava 56%. A janela estreita atravessa a faixa da pálpebra de cima, e o branco ali é uma forma grande só, não poluição. Ficou como está.
- **Do Q4 em diante, o azul domina.** O clímax tem 95–99% de espaço negativo. Na ultralarga, o lockup em E1 ocupa 640 px, 25% da largura. É espaço negativo de propósito: a regra de E1, com teto de 640 px, não mudou.

## 5. Estabilidade: lascas e entradas pela borda

Para cada tela, 61 quadros do desenvolvimento (de 0,15 a 1,15 s, a 60 quadros/s). Uma **lasca** é um pedaço branco fino (raio inscrito abaixo de 3 px) ou minúsculo (menos de 0,1% da tela). As lascas foram separadas em dois grupos: as que entram pela borda da tela e as soltas no meio.

- **O primeiro branco** aparece em 0,20–0,22 s em todas as telas.
- **Pela borda:** de 1 a 5 quadros por tela. É uma forma entrando pela borda, como a beira da pupila em x = 1919 no full HD, e no quadro seguinte ela já tem corpo.
- **Soltas:** em no máximo 2 quadros por tela, nunca mais de 2 seguidos (1/30 s). São pontos de antisserrilhado no instante em que a frente de 46,6° passa paralela à borda da pálpebra; não se veem na velocidade real. No tablet em pé, a regra nova zerou as lascas soltas (antes, 2 quadros).
- Nenhuma lasca persiste, e nenhuma forma pisca.

## 6. Contraste e leitura do símbolo

- **Duas cores só:** branco sobre `#0066FF`, contraste 4,83:1. Passa no AA para texto normal (4,5:1) e para gráficos (3:1).
- **O símbolo inteiro** aparece a partir do Q4 em todas as telas. Depois de E2, o olho nunca é cortado.

| | E2: olho | E1: lockup | E1: altura de MEGA | E1: altura de TECH |
|---|---|---|---|---|
| ultralarga e full HD | 904 px | 640 px | 82 px | 25 px |
| desktop 1440×900 | 753 px | 576 px | 73 px | 23 px |
| notebook 1280×720 | 603 px | 512 px | 65 px | 20 px |
| tablets e celular deitado | 326–643 px | 480 px | 61 px | 19 px |
| celulares em pé | 288–344 px | 259–310 px | 33–39 px | 10–12 px |

- **TECH no celular** fica com 10–12 px de altura no clímax. É o dobro do TECH do logo real no cabeçalho (≈5,7 px no celular, 6,4 px no desktop). A leitura no clímax é mais folgada que a do próprio site.

## 7. Custo das máscaras

O guia pede `transform` e `opacity` sempre que possível, e máscaras complexas só onde a qualidade justificar o custo. Situação da intro:
- **A câmera** é um único atributo `transform` (matriz de escala e translação) num grupo SVG.
- **A opacidade** só é usada no movimento reduzido.
- **As três máscaras** (corte, nome e brilho) são `clipPath` simples: dois semiplanos e um retângulo com um furo circular.

Para saber quanto elas custam, `custo_06.cjs` tocou a compacta inteira com a CPU 4× mais lenta, com e sem cada recorte, 3 vezes cada, e leu o rastreamento do Chromium. Medianas por quadro:

| Tela | Variante | JS do quadro | Pintura | Rasterização | Intervalo p50 / p95 |
|---|---|---|---|---|---|
| desktop 1440×900 | com os três recortes | 1,10 ms | 0,54 ms | 2,24 ms | 16,7 / 16,8 ms |
| desktop 1440×900 | sem nenhum recorte | 1,10 ms | 0,46 ms | 2,28 ms | 16,7 / 16,8 ms |
| celular 390×844 (3×) | com os três recortes | 1,12 ms | 0,62 ms | 0,87 ms | 16,7 / 16,8 ms |
| celular 390×844 (3×) | sem nenhum recorte | 1,05 ms | 0,53 ms | 0,79 ms | 16,7 / 16,7 ms |

- **Os três recortes juntos custam ~0,1 ms de pintura por quadro**, perto do ruído da medida. Qualquer técnica alternativa, como recortar as formas no JS a cada quadro, economizaria no máximo isso. Os recortes ficam.
- Os tempos absolutos variam entre rodadas: uma sondagem anterior, com o mesmo método, mediu ~1,6 ms de JS. A diferença com e sem recortes se repetiu nas duas.
- **Quadros longos** (acima de 20 ms) só aparecem no primeiro instante (t ≈ 0–0,03 s): de 33 a 117 ms nesta medida, e até 133 ms no celular numa sondagem anterior, sempre com a CPU 4× mais lenta. É o primeiro desenho do palco, quando a tela ainda é azul lisa (C0): não se vê, mas atrasa a largada. Fica para a etapa 08, que cuida do início e da passagem (pendência 7).

## 8. Quadros-chave e a versão escolhida

**Versão escolhida:** as composições do storyboard aprovado, com a escala E3 pela área da tela.

**Justificativa:**
- é a única variação que a matriz de telas pediu;
- mantém as duas telas de referência como foram aprovadas;
- dá a mesma abertura abstrata em qualquer proporção;
- tira o pico de escala acima do aprovado e o salto em 640 px.

Painéis, padrões e ondas extras ficaram de fora porque o storyboard aprovado os excluiu e porque seriam efeitos sem relação com a narrativa do olho que se abre.

**Quadros-chave registrados:** Q1, Q2, Q3, Q4 e Q7 nas 11 telas (`capturas/06-composicoes.webp`) e o Q2 com as duas regras (`capturas/06-e3-largura-x-area.webp`). Os demais quadros (Q0, Q5, Q6 e Q8 a Q11) não mudaram em relação às etapas 04 e 05.

## 9. Validação

- **`npm test`:** 64 testes passam, 43 deles da intro (2 novos):
  - a regra pela área fica a menos de 1,5% do storyboard no desktop e no celular;
  - a área vista é a mesma em qualquer proporção, sem salto em 640 px.
- **`npm run lab:testar` (Chromium, 1440×900 e 390×844):** 39 verificações passam. As quatro novas leem a câmera do palco no último instante de E3, nas duas telas:
  - com o padrão, a tela mostra 3.513 unidades² da marca;
  - com `?e3=largura`, volta à regra do storyboard.
  - Com o padrão antigo, a primeira falha nas duas telas (3.604 e 3.435 unidades²).
- **Build do site × `main`:** igual ao das etapas 04 e 05:
  - 87 de 89 arquivos idênticos byte a byte;
  - o `index.html` difere só no nome do arquivo com hash;
  - o JS tem os mesmos 3 bytes a mais (`!1,` na lista de rotas).
- **Matriz de telas:** 11 telas × 2 regras, com 7 quadros-chave e 61 quadros do desenvolvimento cada. Duas rodadas deram os mesmos números.

## 10. Limitações

- Testado só no Chromium sem tela. As pranchas foram tiradas em 1× (px CSS); o teste do laboratório cobre o celular em 3×. Faltam Safari, Firefox e um celular real (pendência 5).
- O custo das máscaras foi medido com a CPU emulada 4× mais lenta, não num aparelho fraco de verdade.
- O primeiro quadro longo (§7) não foi tratado aqui: é assunto da etapa 08.
- O vetor continua provisório (pendência 2).

## 11. Como reproduzir

No `omega-site/frontend`, com o laboratório aberto (`npm run dev`):

```sh
# matriz de 11 telas × 2 regras, números e pranchas (uns 5 minutos; precisa de numpy, scipy e pillow)
python <omega-nexus>/docs/brand-intro/ferramentas/composicoes_06.py <omega-site> <saída> http://127.0.0.1:5173

# custo das máscaras e quadros longos (uns 5 minutos)
node <omega-nexus>/docs/brand-intro/ferramentas/custo_06.cjs http://127.0.0.1:5173 <saída>/custo.json
```

No laboratório:
- o seletor "Escala E3" troca a regra ao vivo;
- `/intro-lab?e3=largura&t=0.5&auto=0` abre no Q2 com a regra do storyboard;
- `/intro-lab?t=0.5&auto=0` abre no Q2 com a regra nova.

## 12. Rollback

- **Só a regra E3:** trocar `REGRA_E3_PADRAO` para `'largura'` em `src/intro/motor.js`.
- **A etapa inteira:** reverter o commit `e66538b` no branch do `omega-site`. O laboratório volta ao estado da etapa 05 (`2500808`). Neste repositório, reverter o commit da etapa 06.
- A `main` e o site publicado não foram tocados.
