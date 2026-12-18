# Brand Intro PragmaSoft — no mesmo motor (laboratório)

**Data:** 2026-12-18 · **Estado:** versão 2 no laboratório do `omega-site` (`/intro-lab/pragmasoft`), à espera da avaliação do usuário. Não está em nenhum site.

## 1. Pedido e decisões

- **Pedido:** "a versão do SITE faz uma pra PragmaSoft também só que com uns 3/4 segundos".
- **Referência:** o usuário mandou o endereço (`pragmasoft.com.br`). A sessão não alcança esse site, e ele recusou liberar o acesso. Em vez disso, mandou duas capturas de tela: a home no celular e um recorte do logo. Disse: "usa isso de referência, o resto é ctg".
- **Etapa 10 do guia:** ela pedia só os pontos de extensão para a PragmaSoft, "sem construir sua animação antes de ter seus ativos e requisitos". O pedido do usuário passa na frente disso. A animação foi feita com um vetor provisório, traçado da captura, e fica no laboratório até haver o vetor oficial e um lugar onde ela vai rodar.
- **Versão 1** (3,45 s): o logo pousava no cabeçalho da home e o palco recolhia para dentro dele.
- **Avaliação da versão 1:** "preciso que seja um pouco mais desenvolvida, com animação mais fluida. Nao foca especificamente na home do site pra pensar em como vai fazer, por 2 motivos: 1. talvez seja reutilizada em outros produtos da PragmaSoft 2. esta bem pouco fluida, preciso de mais efeitos, algo que traga um pouco mais de visibilidade. So o que gostei aí foi a formação do \"P\"".
- **Versão 2** (3,86 s, esta):
  - fica a formação do "P", agora com as facetas virando em perspectiva;
  - o resto foi refeito: faixas na entrada e na saída, giro, pulso, halo, letras uma a uma, reflexo e a câmera sempre em movimento;
  - não depende de nada da página: só do tamanho da tela;
  - o pulo leva 0,5 s, e o movimento reduzido, 0,9 s.

## 2. O que é motor e o que é marca (etapa 10, em parte)

O ciclo de vida saiu do palco da Omega para um palco genérico (`src/intro/Palco.jsx`). Ele cuida de:
- relógio e medida da página;
- travar a rolagem;
- pular (botão e Esc);
- falha no meio, mudança de tamanho e limpeza.

Cada marca entra com um objeto de cinco partes:

| Parte | O que faz |
|---|---|
| `medir(raiz)` | mede o que a marca precisa; a PragmaSoft só usa o tamanho da tela, e a Omega mede o logo do cabeçalho e o olho do hero. Se falta um alvo, lança um erro, e o palco trata como falha. |
| `planejar(config, medidas)` | monta o plano: tempos da versão (ou do pulo) e enquadramentos; devolve também a duração |
| `quadro(plano, t, els)` | escreve os atributos do quadro t no SVG e devolve `{ estado, visivel, opacidade, semPular }` |
| `observar()` | elementos da página que, mudando de tamanho, pedem nova medida (a PragmaSoft não tem nenhum) |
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
| **Medidas** | unidades = px da captura (1080 px de largura); o lockup tem 362,6 × 63,6. |
| **Fresta entre facetas** | um traço da mesma cor (0,3 unidade) em volta de cada faceta fecha a linha clara que a suavização das bordas deixava entre elas. |
| **Fidelidade** | perto do logo da captura, mas não idêntico: a captura tem 63 px de altura e compressão JPEG. **Trocar pelo vetor oficial quando houver.** |

## 4. Coreografia (versão 2)

**Cores:**
- **faixas:** as três da marca, tiradas do símbolo: escuro `#1E2A1F`, verde `#41A146` e verde-claro `#71B845`;
- **palco:** claro, com um degradê radial do branco no centro a `#E8EEE5` nas bordas.

As faixas são retas "/", a inclinação da dobra do P. Elas varrem a tela do canto de cima, à esquerda, ao de baixo, à direita.

| Trilha | Tempo (s) | O que acontece |
|---|---|---|
| abertura | 0,04 – 0,74 | a tela começa escura; três frentes passam, a 0,07 s uma da outra, e deixam faixas escura, verde e verde-claro antes do palco |
| haste | 0,42 – 0,72 | a haste de baixo sobe da ponta |
| haste de cima | 0,6 – 0,95 | vira em perspectiva em volta da aresta que divide com a de baixo |
| dobra | 0,74 – 1,1 | idem, em volta da aresta de baixo |
| arco | 0,86 – 1,32 | varre o bojo do P no sentido horário |
| fecho | 1,12 – 1,48 | vira em volta da aresta que divide com o arco |
| giro | 0,42 – 1,5 | o símbolo vai de −14° e 88% do tamanho até o lugar, em volta do próprio centro |
| pulso | 1,42 – 1,85 | o P fechado cresce 4% e volta; o halo verde acende atrás dele e fica fraco |
| aproxima | 0,4 – 1,85 | a câmera começa 15% mais perto e recua |
| recuo | 1,55 – 2,4 | símbolo → lockup, zoom em volta do ponto que fica parado na tela |
| nome | 1,85 – 2,71 | as 10 letras sobem uma a uma (18 unidades, 0,5 s cada), aparecem e passam um pouco do lugar |
| reflexo | 2,55 – 3,1 | uma faixa de luz inclinada atravessa o lockup |
| deriva | 2,3 – 3,86 | a câmera avança 4%, devagar, até o fim |
| saída | 3,1 – 3,86 | quatro frentes: faixas verde-claro, verde e escura, e atrás delas, a página |

**As viradas:**
- cada faceta gira de 90° (de lado) a 0° (no lugar), passa até ~−5° e volta;
- em perspectiva, com distância focal de 70 unidades: o lado solto vem na direção de quem olha e cresce;
- de lado, a faceta escurece; perto de 25°, pega um brilho de luz.

**Enquadramentos:**
- **símbolo:** no centro, com lado = mín(50% da largura, 40% da altura);
- **lockup:** no centro, com mín(78% da largura, 620 px) de largura e no máximo 20% da altura.

**A câmera nunca para:** os três movimentos (aproxima, recuo e deriva) se sobrepõem. Nos vídeos, o único quadro igual ao anterior é o último.

**Pular:** o lockup inteiro e a saída em 0,5 s. O botão "Pular" some quando a saída começa.

**Movimento reduzido:** o lockup parado no palco claro por 0,6 s; depois o palco some em 0,3 s.

## 5. A página de baixo

A intro não mede nada da página: a saída revela o que estiver por baixo, seja o site ou outro produto.

No laboratório, a página de baixo é uma **referência** montada da captura do celular, para mostrar a saída: cabeçalho, hero, números e o começo de "Somos PragmaSoft". O que não é do site real:
- a foto do hero virou um degradê verde;
- as fontes dos textos são as que o `omega-site` já tem (Plus Jakarta Sans e Inter);
- o layout largo (desktop) é um palpite.

**Numa integração:** a capa no HTML, que cobre a página antes do primeiro quadro, seria o escuro `#1E2A1F`, a cor do primeiro quadro da intro.

## 6. Como ver

No `omega-site/frontend`, branch `claude/charming-turing-ex4qfg`:
- `npm run dev` e abrir `/intro-lab/pragmasoft`;
- ou `npm run lab:build` e `npm run lab:preview`, e trocar o endereço para `/intro-lab/pragmasoft`.

O painel tem:
- tocar e pausar, quadro a quadro, pular e a barra de tempo;
- os quadros-chave Q0–Q8;
- versão padrão ou reduzida, velocidade e laço.

**Parâmetros:** `?versao=padrao|reduzida`, `&t=1.2`, `&velocidade=0.25`, `&laco=1`, `&auto=0`, `&painel=0`.

## 7. Validação (versão 2, 2026-12-18)

| Verificação | Resultado |
|---|---|
| `npm test` | 96 testes passam, 20 deles da PragmaSoft. Cobrem: tempos e frentes; câmera em três telas (começo, lockup no centro, fim), sem saltos a 600 q/s e com o símbolo sempre dentro da tela antes da saída; formação sem nada antes da hora e completa no fim; as viradas passam do lugar e voltam; a perspectiva com a aresta parada; o arco inteiro na varredura; letras em ordem; reflexo só na trilha; faixas que nunca se cruzam; pulo; movimento reduzido; primeiro e último quadro. |
| Tempo real no navegador (Chromium, desktop 1440×900 e celular 412×915) | toca inteira em 3,80–3,84 s, a 59–60 q/s, com pior quadro de 20 ms. No fim, o palco some e a rolagem volta. O botão "Pular" e o Esc encerram. Movimento reduzido: 0,9 s. Sem erros no console. |
| Celular com o processador 4× mais lento | 60 q/s, pior quadro de 24 ms, nenhum acima de 25 ms. Escrever um quadro custa 0,2 ms na mediana e 2,2 ms no p95. |
| Vídeos quadro a quadro (60 q/s, desktop e celular) | nenhum quadro parado antes do fim. As maiores diferenças entre quadros são as faixas passando. |
| Omega | esta versão só mexeu em arquivos da PragmaSoft. A separação do palco foi testada na versão 1: `lab:testar` e `intro:testar` (120 verificações), tudo certo. |
| Build do site | não tem nada da PragmaSoft: nem a rota, nem a marca, nem o CSS. |

## 8. O que falta para ir a um site ou produto

1. **A avaliação do usuário** sobre a versão 2 (vídeos de celular e desktop enviados em 2026-12-18).
2. **O vetor oficial** do logo (SVG). Ele substitui `pragmasoft/marca.js`. A coreografia usa as facetas pelo nome: com outro desenho das facetas, as viradas precisam de revisão.
3. **Onde vai rodar:** o código do `pragmasoft.com.br` ou dos produtos, para levar a entrada (uma vez por sessão, a capa no HTML, o pulo). A entrada da Omega é o modelo (`entrada.md`), mas ainda está presa à Omega (§2).

## Rollback

- **No `omega-site`:** três commits no branch, fora da `main`:
  - `92c3a26`: o palco genérico (a Omega igual);
  - `cb22dc4`: a PragmaSoft versão 1;
  - `10fd7bd`: a PragmaSoft versão 2.

  Para voltar à versão 1, `git revert 10fd7bd`. Para tirar a PragmaSoft, reverter também `cb22dc4`. Para voltar a separação, reverter também `92c3a26`.
- **Neste repositório:** apagar este arquivo e as linhas de 2026-12-18 em `progress.md` e em `architecture.md`.
