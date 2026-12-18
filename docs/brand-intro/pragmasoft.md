# Brand Intro PragmaSoft — no mesmo motor (laboratório)

**Data:** 2026-12-18 · **Estado:** no laboratório do `omega-site` (`/intro-lab/pragmasoft`), à espera da avaliação do usuário. Não está em nenhum site.

## 1. Pedido e decisões

- **Pedido:** "a versão do SITE faz uma pra PragmaSoft também só que com uns 3/4 segundos".
- **Referência:** o usuário mandou o endereço (`pragmasoft.com.br`). A sessão não alcança esse site, e ele recusou liberar o acesso. Em vez disso, mandou duas capturas de tela: a home no celular e um recorte do logo. Disse: "usa isso de referência, o resto é ctg".
- **Etapa 10 do guia:** ela pedia só os pontos de extensão para a PragmaSoft, "sem construir sua animação antes de ter seus ativos e requisitos". O pedido do usuário passa na frente disso. Com ele, a animação foi feita com um vetor provisório, traçado da captura, e fica no laboratório até haver o vetor oficial e o site onde ela vai rodar.
- **Duração:** 3,45 s (a da Omega tem 3,3 s). O pulo leva 0,45 s e o movimento reduzido, 0,9 s.

## 2. O que é motor e o que é marca (etapa 10, em parte)

O ciclo de vida saiu do palco da Omega para um palco genérico (`src/intro/Palco.jsx`). Ele cuida de:
- relógio e medida da página;
- travar a rolagem;
- pular (botão e Esc);
- falha no meio, mudança de tamanho e limpeza.

Cada marca entra com um objeto de cinco partes:

| Parte | O que faz |
|---|---|
| `medir(raiz)` | mede os alvos na página (o logo do cabeçalho etc.); lança um erro se falta o alvo, e o palco trata como falha |
| `planejar(config, medidas)` | monta o plano: tempos da versão (ou do pulo), escalas e pivôs; devolve também a duração |
| `quadro(plano, t, els)` | escreve os atributos do quadro t no SVG e devolve `{ estado, visivel, opacidade, semPular }` |
| `observar()` | elementos da página que, mudando de tamanho, pedem nova medida |
| `desenho({ r, id })` | o conteúdo do SVG; `r('nome')` guarda o elemento e `id('nome')` dá um id único |

Opcional: `classe`, que troca as cores do botão "Pular" por variáveis CSS.

Mais duas peças compartilhadas:
- **`src/intro/curvas.js`:** curvas e interpolações sem marca (bezier, lerp, interpolação em log, progresso num intervalo, duração);
- **`src/intro/relogio.js`:** sem mudança.

**O que ficou com cada marca:** ativos, tempos, câmera, desenho e a página de destino.
- **Omega:** `PalcoIntro.jsx` (o adaptador), `marca.js`, `cenas.js`, `motor.js` e `desenho.js`.
- **PragmaSoft:** os mesmos papéis em `src/intro/pragmasoft/`.

**Ainda da Omega, para reusar depois:**
- a entrada no site: `IntroEntrada.jsx`, a capa no HTML, uma vez por sessão e o vigia;
- o laboratório completo.

Levar isso para outra marca é o resto da etapa 10.

## 3. A marca provisória

| | |
|---|---|
| **Símbolo** | o "P" dobrado, traçado em 5 facetas retas: haste de baixo, haste de cima, dobra (escura), arco (degradê) e fecho. As cores e as paradas do degradê foram medidas na captura. |
| **Nome** | Manrope 700, convertido em caminhos. É a fonte que melhor encaixou nas letras da captura, entre as candidatas do Google Fonts (Inter 700 veio em segundo). "Pragma" em `#293036`, "Soft" em `#57A936`. |
| **Medidas** | unidades = px da captura (1080 px de largura); o lockup tem 362,6 × 63,6. No celular, o logo tem 24 px de altura num cabeçalho de 55 px, cor `#F4F6F3`. |
| **Fresta entre facetas** | um traço da mesma cor (0,3 unidade) em volta de cada faceta fecha a linha clara que a suavização das bordas deixava entre elas. |
| **Fidelidade** | perto do logo da captura, mas não idêntico: a captura tem 63 px de altura e compressão JPEG. **Trocar pelo vetor oficial quando houver.** |

## 4. Coreografia

O fundo do palco é a cor do cabeçalho do site. O símbolo se monta como uma fita que se dobra em "P", e no fim o palco recolhe para dentro do cabeçalho.

| Trilha | Tempo (s) | O que acontece |
|---|---|---|
| palco | 0 – 0,12 | só o fundo |
| haste de baixo | 0,12 – 0,42 | sobe da ponta, com a frente perpendicular ao eixo da haste |
| haste de cima | 0,32 – 0,58 | vira em volta da aresta que divide com a de baixo (dobra de papel, com sombra que some) |
| dobra | 0,48 – 0,74 | vira para cima em volta da aresta de baixo |
| arco | 0,62 – 1,06 | varre o bojo do P no sentido horário |
| fecho | 0,96 – 1,22 | vira em volta da aresta que divide com o arco |
| deriva | 0,12 – 1,15 | a câmera começa 8% mais perto e assenta no símbolo |
| recuo | 1,15 – 1,8 | símbolo (E2) → lockup (E1), zoom em volta do ponto que fica parado |
| nome | 1,32 – 1,95 | sai de trás do símbolo: anda 14 unidades e uma frente a 45° ("/", a inclinação da dobra) o revela |
| pausa | 1,95 – 2,3 | o lockup parado |
| pouso | 2,3 – 2,85 | E1 → E0, o logo do cabeçalho |
| recolhe | 2,62 – 3,25 | a borda de baixo do palco sobe até a do cabeçalho; a direita vai na frente; o botão "Pular" sai |
| some | 3,25 – 3,45 | o palco, já do tamanho do cabeçalho, some, e o menu aparece |

**Enquadramentos:**
- **E2:** o símbolo no centro, com lado = mín(50% da largura, 36% da altura);
- **E1:** o lockup no centro, com mín(82% da largura, 640 px) de largura e no máximo 20% da altura;
- **E0:** o logo do cabeçalho, medido na página.

**Pular:** o logo já no cabeçalho, e o palco recolhe e some em 0,45 s.

**Movimento reduzido:** o lockup parado em E1 por 0,6 s; depois o palco some em 0,3 s.

## 5. A página de baixo

Não há site da PragmaSoft nesta sessão. O laboratório usa uma **página de referência**, montada da captura do celular:
- cabeçalho com o logo e o menu;
- hero com os textos e os botões da captura;
- os números e o começo de "Somos PragmaSoft".

O que não é do site real:
- a foto do hero virou um degradê verde;
- as fontes dos textos são as que o `omega-site` já tem (Plus Jakarta Sans e Inter);
- o layout largo (desktop) é um palpite.

A intro não depende dessa página. Ela mede dois alvos marcados com atributos:
- o logo do cabeçalho (`data-logo-pragmasoft`), que precisa ser o lockup inteiro, na proporção do vetor;
- o cabeçalho (`data-cabecalho-pragmasoft`).

## 6. Como ver

No `omega-site/frontend`, branch `claude/charming-turing-ex4qfg`:
- `npm run dev` e abrir `/intro-lab/pragmasoft`;
- ou `npm run lab:build` e `npm run lab:preview`, e trocar o endereço para `/intro-lab/pragmasoft`.

O painel tem:
- tocar e pausar, quadro a quadro, pular e a barra de tempo;
- os quadros-chave Q0–Q9;
- versão padrão ou reduzida, velocidade e laço.

**Parâmetros:** `?versao=padrao|reduzida`, `&t=1.2`, `&velocidade=0.25`, `&laco=1`, `&auto=0`, `&painel=0`.

## 7. Validação (2026-12-18)

| Verificação | Resultado |
|---|---|
| `npm test` | 90 testes passam, 14 deles novos da PragmaSoft. Cobrem: tempos; câmera nos três enquadramentos e sem saltos a 600 q/s; montagem sem nada antes da hora; o arco inteiro na varredura; o nome escondido no começo, inteiro no fim e nunca sobre o símbolo; saída até a borda do cabeçalho; pulo; movimento reduzido; recorte e virada. |
| Tempo real no navegador (Chromium, desktop 1440×900 e celular 412×915) | toca inteira em 3,42–3,44 s, a 60 q/s, com pior quadro de 19 ms. No fim, o palco some e a rolagem volta. O botão "Pular" e o Esc encerram. Movimento reduzido: 0,9 s. Sem erros no console. |
| Vídeos quadro a quadro (60 q/s) | sem salto entre quadros: a maior diferença é a borda do palco subindo. Entre o último quadro com palco e a página, no cabeçalho, a diferença máxima é de 4 em 255. |
| Omega depois da separação | `lab:testar`: tudo certo. `intro:testar` no build real (`wrangler dev`): 120 verificações, tudo certo. Com a intro, o JS principal da Omega passou de 129,4 para 129,7 KB comprimido (+0,27 KB, do palco genérico). |
| Build do site | não tem nada da PragmaSoft: nem a rota, nem a marca, nem o CSS. |

## 8. O que falta para ir a um site

1. **A avaliação do usuário** (vídeos de celular e desktop enviados em 2026-12-18).
2. **O vetor oficial** do logo (SVG). Ele substitui `pragmasoft/marca.js`. A coreografia usa as facetas pelo nome: com outro desenho das facetas, as dobras precisam de revisão.
3. **Onde vai rodar:** o código ou o repositório do `pragmasoft.com.br`, para:
   - marcar o logo e o cabeçalho;
   - levar a entrada uma vez por sessão;
   - pôr a capa no HTML, com a cor do cabeçalho.

   A entrada da Omega é o modelo (`entrada.md`), mas ainda está presa à Omega (§2).
4. **Conferir no site real:** a altura do cabeçalho no desktop e o que mais ele tem (menu, botões). O palco recolhe até a borda de baixo do cabeçalho medido e some por cima do que estiver nele.

## Rollback

- **No `omega-site`:** dois commits no branch, fora da `main`:
  - `92c3a26`: o palco genérico (a Omega igual);
  - `cb22dc4`: a PragmaSoft no laboratório.

  Para tirar só a PragmaSoft, `git revert cb22dc4`. Para voltar também a separação, `git revert 92c3a26`.
- **Neste repositório:** apagar este arquivo e as linhas de 2026-12-18 em `progress.md` e em `architecture.md`.
