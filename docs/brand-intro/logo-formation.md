# Brand Intro Omega Tech — 05 · Formação e revelação do logotipo

**Status:** entregue, aguardando aprovação do usuário · **Data:** 2026-12-14

**Escopo desta etapa:**
- a formação do olho oficial e a passagem do símbolo para o lockup, nas cenas C1 a C4 (corte, recuo, foco, nome e clímax), no laboratório;
- C0 (palco), C5 (pouso) e C6 (abertura) não mudaram;
- a home e a entrada real não foram alteradas, e o build do site continua igual ao da `main` (§7).

**Decisões recebidas ao aprovar a etapa 04** (resposta "pode seguir conforme recomendações", em 2026-12-14):
- arquitetura e laboratório aprovados: motor próprio sem GSAP, código em `src/intro/` e laboratório em `/intro-lab`;
- a documentação continua aqui, em `omega-nexus/docs/brand-intro/` (era a pendência 5);
- autorização para a etapa 05.

**Onde está o código:** repositório `ramonfbmiranda/omega-site`, branch `claude/charming-turing-ex4qfg`, commit `2500808` (sobre o `101d367` da etapa 04). Nada foi para a `main` nem foi publicado.

**Uma decisão para aprovar:** a frente que revela o nome deixou de ser a de 31,4° do storyboard e passou a ser **vertical** (§4.2). A de 31,4° continua no laboratório, para comparar: `/intro-lab?frente=barra`.

**Figuras e vídeos desta etapa:**
- `capturas/05-formacao-desktop.webp` e `capturas/05-formacao-celular.webp`: 16 quadros, do corte ao clímax;
- `capturas/05-foco-pupila.webp`: o foco da pupila e o brilho, de perto (C3);
- `capturas/05-frente-nome-desktop.webp` e `capturas/05-frente-nome-celular.webp`: frente vertical × frente de 31,4°, a cada 1/40 s;
- `capturas/05-fidelidade.webp`: o olho e o lockup do laboratório sobre o PNG original, em escala 1:1;
- `capturas/05-formacao-lenta-desktop.mp4` e `capturas/05-formacao-lenta-celular.mp4`: de 0 a 2,3 s, a 1/4 da velocidade (9,2 s de vídeo).

As capturas saem de `ferramentas/formacao_05.cjs` e a fidelidade de `ferramentas/fidelidade_05.py` (que chama `fidelidade_05.cjs`). As duas rodam contra o laboratório aberto (§9).

---

## 1. A estrutura do SVG e a técnica escolhida

O vetor (`vetor-provisorio/omega-tech.svg`, exportado para `omega-site/frontend/src/intro/marca.js`) só tem formas preenchidas. Não há traços:

| Parte | No vetor |
|---|---|
| Pálpebras de cima e de baixo | dois caminhos fechados, com as retas da fenda (46,6°) e do entalhe (31,4° e 37,9°) |
| Pupila | elipse de 32,5 × 30,15, girada −0,85°, menos o círculo do brilho (raio 19,74) |
| MEGA e TECH | oito caminhos fechados. Não há O: o olho ocupa o lugar dele |

As técnicas que o guia sugere, avaliadas contra essa estrutura:

| Técnica | Usada? | Por quê |
|---|---|---|
| `stroke-dashoffset` | não | Não há traços. Desenhar um contorno criaria uma linha que não existe na marca, e as pálpebras têm espessura variável. |
| Morphing | não | Deformaria a marca nos quadros intermediários. A linguagem de movimento (etapa 02, §5) só permite morphing na máscara da abertura. |
| `mask` | não | O recorte da marca é binário, e `clipPath` faz o mesmo com menos custo. |
| `clipPath` | sim | Três recortes: a varredura do corte (semiplano a 46,6°), a frente do nome (semiplano vertical) e o brilho (retângulo menos círculo, com `clip-rule: evenodd`). |
| Transformações | sim | Duas: a câmera (escala uniforme e translação, num grupo só) e a pupila (escala em volta do próprio centro, de 1,1× a 1×). |

Com isso, cada quadro mostra só pedaços das formas reais, nas proporções reais. Nenhuma forma é desenhada à mão nem substituída por texto, e nenhum O aparece em momento algum: o olho já está inteiro quando o M começa a surgir à direita dele.

## 2. Cena a cena: preparação, movimento principal e assentamento

Tempos da versão compacta. A expressiva usa as mesmas curvas com tempos maiores (ver `storyboard.md`).

Todas as curvas são monótonas e ficam entre 0 e 1: não há *overshoot*, *back* nem elasticidade. Isso foi medido em 1.000 pontos de cada curva, e os testes do motor conferem que a câmera nunca volta.

| Cena | Trilha | Curva | Preparação | Movimento principal | Assentamento |
|---|---|---|---|---|---|
| C1 corte | 0,15–0,50 s | power2.inOut | a frente começa devagar: 8% do caminho em 20% do tempo | pico de velocidade no meio | os últimos 20% do tempo cobrem 8% do caminho; a frente a 46,6° "entrega" a borda da pálpebra, que tem o mesmo ângulo |
| C2 recuo | 0,25–1,15 s | câmera `cubic-bezier(.7, 0, .18, 1)`, na escala logarítmica | deriva: 4% do zoom em 20% do tempo | pico aos 45% do tempo: 15,1% de escala por quadro no desktop e 16,9% no celular | 97% do zoom já feito aos 80% do tempo; o olho chega devagar em E2 |
| C3 foco | pupila 0,95–1,35 s; brilho 1,05–1,40 s | power3.out; power2.out | o próprio assentamento do recuo: o foco começa com o olho quase parado | a pupila vai de 1,1× a 1× e o brilho morde a pupila | as duas curvas terminam com velocidade zero |
| C4 nome e clímax | recuo 1,40–2,00 s; nome 1,50–2,05 s; pausa 2,05–2,30 s | câmera `cubic-bezier(.5, 0, .2, 1)`; power3.inOut | o recuo parte do repouso, e o nome só começa 0,10 s depois | o nome passa pelo lockup enquanto a câmera recua | o clímax fica parado por 0,25 s antes do pouso |

## 3. O que foi conferido nos estados intermediários

- **Corte e recuo (C1, C2):** nas pranchas e no vídeo lento, as formas entram sem saltos. A câmera é uma escala uniforme em torno da fenda, então a fenda fica parada na tela enquanto o olho muda de tamanho. Os pivôs e as chegadas são os da etapa 04, cobertos por testes.
- **Pupila e pálpebras (C3):**
  - a pupila nunca toca as pálpebras;
  - a menor distância entre elas é de 21,6 unidades com a pupila a 1,1× e de 24,6 a 1×;
  - para comparar, a pupila tem 32,5 de raio.
- **Brilho (C3):** tinha tempo morto. Foi corrigido (§4.1).
- **Nome (C4):** a frente de 31,4° solta uma cunha ao lado do olho, e a frente parada no início deixava uma linha fraca. A cunha levou à troca de frente (§4.2) e a linha foi corrigida (§4.3).
- **Letras fora da tela:** nenhuma parte já revelada de uma letra fica fora da tela durante o nome. Isso vale nas duas frentes, nas duas versões e nas duas telas (medido a 60 quadros/s).
- **Clímax (Q7):** o lockup inteiro cabe com folga. Tem 576 px no desktop (40% da largura) e 281 px no celular (72%), centralizado.

## 4. Ajustes feitos

### 4.1 Brilho sem tempo morto

- **O que se via:** o círculo do brilho cresce do próprio centro, que fica fora da pupila (a 41,5 unidades do centro dela). Por isso, de 1,05 s até 1,145 s ele crescia sem tocar a pupila: 27% do intervalo eram tempo morto.
- **Agora:**
  - o círculo não existe antes do início do brilho;
  - no início, ele surge com o raio em que fica a 1 unidade de encostar na pupila no tamanho de foco (1,1×, o maior que ela tem), e cresce até o raio real;
  - a mordida aparece em 1,094 s (13% do intervalo), e não mais em 1,145 s (27%). Na expressiva, em 1,512 s, e não mais em 1,585 s.
- **O que não mudou:** a forma final, a curva (power2.out) e o crescimento a partir do próprio centro (storyboard, C3). O trecho cortado era invisível.
- **Por que a folga:** a primeira versão do ajuste deixava o círculo encostado na pupila desde o começo. Com isso, a suavização da borda do recorte marcava a pupila entre 0,7 s e 0,95 s, com diferença de até 51/255 em até 180 px. O teste novo do navegador pegou o problema (§7), e a versão final, com a folga, já foi conferida.
- **Prancha:** `capturas/05-foco-pupila.webp`.

### 4.2 Frente do nome vertical (decisão para aprovar)

O storyboard escolheu uma frente paralela ao corte de cima do entalhe (31,4°). Ele deixou a comparação com a vertical como risco 7 ("pode parecer itálico"), para o laboratório. A comparação, quadro a quadro (`capturas/05-frente-nome-*.webp`), mostrou:

- **Frente de 31,4°:**
  - o primeiro pedaço que aparece é a quina de cima do M, sozinha ao lado do olho: uma cunha (como "▸") que cresce por ~0,15 s (de 1,55 a 1,70 s na compacta) antes de virar haste;
  - é o mesmo efeito de "botão de play" que fez o storyboard descartar a frente em X;
  - depois, todas as letras aparecem cortadas na diagonal, o que lê como itálico, e TECH surge em lascas.
- **Frente vertical:**
  - o M entra pela haste, que engrossa da esquerda para a direita;
  - cada letra aparece inteira na altura e é cortada só na largura, como uma escrita;
  - TECH vem letra a letra, logo abaixo.

A vertical tem relação com a marca: é a direção das hastes de M, E, T e H, as linhas dominantes do nome.

A troca é uma constante (`FRENTE_PADRAO` em `motor.js`). Se a de 31,4° for preferida, basta voltar a constante. A frente do corte (C1, a 46,6°) não muda: ela coincide com a borda da pálpebra e é a que liga a revelação ao desenho do olho.

### 4.3 Folga no início da frente do nome

- **O que se via:** antes de o nome começar, a frente vertical ficava parada exatamente na borda esquerda do M. A suavização das duas bordas coincidentes deixava uma linha fraca de 1 px ao lado do olho durante o recuo e o foco (diferença de até 57/255 em até 430 px). Com a frente de 31,4° o efeito era mínimo: um ponto de 1 px.
- **Agora:** a frente começa 1 unidade da marca antes da primeira letra, o que dá de ~1 a ~19 px na tela, conforme a escala. Com a curva power3.inOut, isso atrasa a primeira mudança visível em ~0,04 s, sem tempo morto perceptível.

## 5. Fidelidade geométrica

Medido em escala 1:1 sobre o PNG original (`omega-site/marca/originais/logo-fundo-azul.png`). O desenho foi tirado do palco do laboratório no estado indicado, sem a câmera (`capturas/05-fidelidade.webp`):

| Comparação | IoU | Desvio de borda (média / p99 / máx.) |
|---|---|---|
| Olho, Q5 (depois do foco) × PNG | 0,9887 | 0,20 / 1,00 / 1,00 px |
| Lockup, Q7 (clímax) × PNG | 0,9852 | 0,21 / 1,41 / 4,00 px |
| — só MEGA | 0,9889 | 0,16 / 1,00 / 1,41 px |
| — só TECH | 0,8968 | 0,40 / 3,00 / 4,00 px |
| Lockup, Q7 × vetor provisório | 0,9998 | 0,00 / 0,00 / 1,00 px |
| Olho, Q5 × vetor provisório | 0,9993 | 0,01 / 1,00 / 1,00 px |

O que os números dizem:

- **O laboratório desenha exatamente o vetor** (IoU 0,9998). Pupila, brilho e recortes terminam na posição certa, sem deformação.
- **O desvio que sobra é do vetor provisório, não da animação:**
  - fica concentrado nas quinas de TECH (braço do T, ponta do E, cantos do H);
  - no PNG, essas letras têm 39 px de altura e borda borrada, e o IoU baixo de TECH vem do traço fino, em que 1 px de borda pesa muito;
  - o desvio máximo de 4 px da fonte vira ≤ 2,3 px na tela no clímax do desktop, ≤ 1,1 px no do celular e ~0,6 px no cabeçalho.
  - Com o vetor original da marca (pendência 2), isso desaparece.
- **Meio pixel:**
  - o vetor provisório foi medido com contornos que passam pelos centros dos pixels, então ele entra no PNG com +0,5 px nos dois eixos;
  - sem essa correção, a comparação mostra um desvio fixo de 0,5 px para cima e para a esquerda, e o lockup cai para IoU 0,962;
  - foi esse número que a etapa 02 registrou; o valor certo é 0,985;
  - a correção só afeta a comparação com o PNG: dentro da intro o vetor é usado sempre do mesmo jeito.

## 6. Alinhamento óptico, proporções e nitidez

- **Alinhamento óptico:**
  - o lockup é centralizado pela caixa, não pelo centro de massa;
  - o centro de massa da área branca fica em (474,7; 88,5), contra (511,6; 109,8) do centro da caixa: centralizar pela massa moveria o lockup 20,8 px para a direita e 12,0 px para baixo no desktop (10,1 e 5,8 px no celular);
  - mantive a caixa por três motivos:
    - na vertical, a massa um pouco acima do centro já coincide com o centro óptico, que fica um pouco acima do geométrico;
    - na horizontal, as duas pontas afinam (a fenda aberta do olho e o triângulo do A) e se equilibram;
    - o cabeçalho, para onde o lockup voa no pouso, também é alinhado pela caixa: um ajuste óptico no clímax viraria um deslize lateral no pouso.
- **Proporções:** só existe escala uniforme. O lockup não muda de proporção em nenhum quadro, e a pupila só muda de tamanho, em volta do próprio centro.
- **Nitidez:**
  - a câmera é um atributo `transform` num grupo SVG, não uma camada CSS, então o navegador redesenha o vetor a cada quadro;
  - não há bitmap ampliado nem borrão no repouso;
  - nos quadros de escala extrema (0,3–0,5 s), as curvas das pálpebras aparecem lisas.
- **Máscaras:** os três recortes agora têm folga contra as bordas coincidentes (§4.1, §4.3; o corte já tinha 4% da tela). Um teste confere isso no navegador.

## 7. Validação

- **`npm test`:** 62 testes passam, 41 deles da intro (5 novos):
  - o brilho não existe antes da hora e começa a morder nos primeiros 15% do intervalo;
  - as duas frentes do nome começam antes da primeira letra e terminam depois da última;
  - a frente padrão é vertical e a de 31,4° tem o ângulo do entalhe.
- **`npm run lab:testar` (Chromium, 1440×900 e 390×844):** 35 verificações passam. As quatro novas comparam a tela com e sem o elemento, em 7 tempos antes do nome e 6 antes do brilho, nas duas telas:
  - antes de o nome começar, nenhum pixel das letras aparece;
  - antes de o brilho começar, a pupila fica inteira.
  - Cada uma foi conferida contra o comportamento antigo: as duas falham sem a correção. O teste de tempo de reprodução passou a tocar sempre do zero.
- **Build do site × `main`:** HTML e CSS idênticos; o JS segue com os mesmos 3 bytes a mais da etapa 04 (`!1,` na lista de rotas). O build de laboratório gera o pedaço `IntroLab` com 24,9 KB (10,2 KB com gzip).
- **Fidelidade:** §5. **Estados intermediários:** §3 e as pranchas.

## 8. Limitações

- O vetor é provisório: as quinas de TECH ficam até 4 px fora no tamanho da fonte (§5).
- Testado só no Chromium sem tela, com emulação de celular. Faltam Safari, Firefox e um celular real (pendência 6).
- Do início do brilho até a mordida (~45 ms), a borda da pupila varia até 7/255 por causa do recorte com furo. Não se vê.
- O pouso (C5) e a abertura (C6) não foram revisados aqui. Ficam para as etapas 07 e 08.

## 9. Como reproduzir

No `omega-site/frontend`, com o laboratório aberto (`npm run dev`):

```sh
# capturas da formação, foco e frentes do nome (uns 2 minutos)
node <omega-nexus>/docs/brand-intro/ferramentas/formacao_05.cjs <saída> http://127.0.0.1:5173

# fidelidade ao PNG original (precisa de numpy, scipy, scikit-image e pillow)
python <omega-nexus>/docs/brand-intro/ferramentas/fidelidade_05.py <omega-site> <saída> http://127.0.0.1:5173
```

No laboratório:
- `/intro-lab?velocidade=0.25` mostra a formação devagar;
- `/intro-lab?t=1.6&auto=0` para no começo do nome;
- `&frente=barra` troca para a frente de 31,4°.

## 10. Rollback

- **Só a frente do nome:** trocar `FRENTE_PADRAO` para `'barra'` em `src/intro/motor.js`.
- **A etapa inteira:** reverter o commit `2500808` no branch do `omega-site`. O laboratório volta ao estado da etapa 04 (`101d367`). Neste repositório, reverter o commit da etapa 05.
- A `main` e o site publicado não foram tocados.
