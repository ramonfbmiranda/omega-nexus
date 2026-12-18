# Brand Intro Omega Tech — 04 · Arquitetura e laboratório de motion

**Status:** aprovado em 2026-12-14 ("pode seguir conforme recomendações") · **Data:** 2026-12-14
**Escopo desta etapa:**
- arquitetura da intro e um laboratório isolado no `omega-site`, na rota `/intro-lab`;
- a rota só existe no `npm run dev` e no build de laboratório;
- a home e a entrada real não foram alteradas, e o build do site continua igual ao da `main` (§5).

**Decisões recebidas ao aprovar a etapa 03** (resposta "prossegue conforme recomendação", em 2026-12-14):
- storyboard aprovado (cenas C0–C6, foco da pupila em E2, frentes nos ângulos da marca);
- versão compacta (3,3 s) como ponto de partida;
- autorização para criar o laboratório no `omega-site`, numa rota separada que não mexe na home.

**Onde está o código:** repositório `ramonfbmiranda/omega-site` (privado), branch `claude/charming-turing-ex4qfg` (commit `101d367`), pasta `frontend/`. Nada foi para a `main` nem foi publicado.

**Figuras e vídeos desta etapa:**
- `capturas/04-lab-quadros-desktop.webp` e `capturas/04-lab-quadros-celular.webp`: os 12 quadros-chave fotografados no laboratório, com o palco por cima da home real;
- `capturas/04-lab-compacta-desktop.mp4` e `capturas/04-lab-compacta-celular.mp4`: a compacta a 60 quadros/s, montada quadro a quadro pelo laboratório (a home fica parada por baixo);
- `capturas/04-lab-painel.webp`: o painel de controle.

Saem de `ferramentas/capturar_lab_04.cjs`, rodando contra o laboratório aberto.

O laboratório já toca a sequência inteira do storyboard, com os mesmos estados, tempos e curvas aprovados. É a base em que as etapas 05 a 07 vão trabalhar cena por cena: formação do logo, composições e ritmo.

---

## 1. O que foi inspecionado

| Ponto | O que o `omega-site` usa | Consequência para a intro |
|---|---|---|
| Base | React 19.3, Vite 8.4 (Rolldown), Tailwind 4.3 | componente React; CSS próprio da intro (§5) |
| Rotas | React Router 8, `<Routes>` em `App.jsx`, todas dentro do `Layout` (cabeçalho, rodapé, WhatsApp) | o laboratório é uma rota do `Layout`, com o cabeçalho real, que é o alvo do pouso |
| Renderização | build pré-renderiza cada página em HTML (`entry-server.jsx`, `scripts/prerender.mjs`, lista em `dados/paginas.js`); no navegador, `hydrateRoot` se o HTML veio pronto, `createRoot` no `npm run dev`; `StrictMode` ligado | o laboratório não entra na lista do pré-render; o componente aguenta a montagem dupla do `StrictMode` |
| Animação | nenhuma biblioteca; CSS e um hook de `prefers-reduced-motion` (`lib/movimento.js`) | sem dependência nova (§2) |
| Testes | vitest 5 (`npm test`, ambiente `node`), 21 testes | motor puro, testável no Node |
| Publicação | manual: `npm run build` e `npx wrangler deploy` (Cloudflare, pasta `dist/`). Um push não publica nada | o build de laboratório vai para outra pasta (`dist-lab/`) |
| Convenções | nomes e comentários em português, commits convencionais em português, sem lint configurado | seguidas |

Alvos medidos na home:
- logo do cabeçalho: `<img src="/marca/omega-branco.png">`, 720×158 px, com o desenho na caixa (3, 3)–(718, 156);
- olho do hero: `#topo svg[viewBox="0 0 860 480"]`, escondido quando sobra menos de 90 px para ele.

## 2. Decisão: motor próprio, sem GSAP

O guia sugere GSAP "se compatível" e pede para confirmar os plugins antes de depender deles.

**GSAP foi conferido:**
- versão 3.15.1, licença gratuita, com Flip e CustomEase no pacote npm;
- tamanhos com gzip: núcleo 28,4 KB, Flip 9,7 KB e CustomEase 3,7 KB.

**A escolha foi não usar.** O movimento do storyboard já é uma função do tempo:
- câmera com escala logarítmica em volta de pivôs fixos;
- duas frentes de revelação que andam em linha reta;
- uma abertura que cresce.

Escrita como função pura, `estado(t)`, ela é determinística: ir a qualquer ponto é só calcular. Também é testável no Node e cabe em ~8 KB com gzip, já com o vetor da marca. Com GSAP, os *tweens* só embrulhariam a mesma matemática, por mais ~40 KB.

O papel do Flip (medir o primeiro e o último estado e animar entre eles) está na câmera:
- o pouso mede o logo real do cabeçalho com `getBoundingClientRect`;
- o motor calcula o pivô que leva o lockup até lá numa escala uniforme.

**Se as etapas 05–07 pedirem uma linha do tempo mais complexa,** um *tween* do GSAP pode dirigir o `t` do motor (`gsap.to(relogio, { t })`) sem mudar o resto.

**Desenho:** SVG.
- A câmera é um `transform` de matriz num grupo.
- A varredura, a frente do nome e o brilho usam `clipPath`. O storyboard usava `mask`, mas `clipPath` tem borda binária e não compõe luminância, o que é mais barato (risco 2 do storyboard).
- A abertura é um furo no palco com `fill-rule="evenodd"`.

## 3. Estrutura

```
omega-site/frontend/
  src/intro/
    marca.js        ativos: o vetor provisório (caminhos, pupila, brilho, focos, ângulos, caixas das letras),
                    as cores e a caixa do desenho no PNG do cabeçalho. Gerado, não se edita à mão.
    cenas.js        tempos das versões (compacta, expressiva, reduzida, pulo), cenas C0–C6 e quadros Q0–Q11
    motor.js        puro, sem DOM: regras de escala, geometria e pivôs, câmera, percurso da varredura,
                    frente do nome e estado(plano, t)
    desenho.js      puro: do estado para os atributos do SVG
    relogio.js      relógio de quadros (requestAnimationFrame): tocar, pausar, ir, reiniciar,
                    velocidade, laço, cancelar, destruir
    PalcoIntro.jsx  o palco: SVG fixo por cima da página; mede os alvos, aplica os atributos a cada
                    quadro, trava a rolagem, mede de novo quando a tela muda, Esc e "Pular introdução"
    intro.css       estilo do palco e do botão "Pular introdução"
    lab.css         estilo do painel do laboratório
    motor.test.js   36 testes do motor, do desenho e do relógio
  src/paginas/IntroLab.jsx   a página do laboratório: a home real, o palco e o painel
  scripts/intro-lab.mjs      testes no navegador (Playwright)
  src/App.jsx                rota /intro-lab, só no desenvolvimento e no build de laboratório
  src/index.css              o Tailwind deixa de procurar classes em src/intro e no laboratório
  package.json               scripts lab, lab:build, lab:preview, lab:testar
.gitignore                   dist-lab/
```

**Desde 2026-12-18 (etapa 10, em parte):**
- o ciclo de vida do palco está em `Palco.jsx`, sem marca;
- `PalcoIntro.jsx` é só o adaptador da Omega (medir, planejar, quadro, observar, desenho);
- as curvas genéricas estão em `curvas.js`;
- a PragmaSoft usa o mesmo palco, em `src/intro/pragmasoft/`, com o laboratório em `/intro-lab/pragmasoft`.

Ver `pragmasoft.md`, §2.

**Caminho de um quadro:**

```
página real ──medirPagina──▶ medidas ──criarPlano(versão, opções)──▶ plano
relógio ──t──▶ estado(plano, t) ──atributos──▶ setAttribute no SVG
```

O plano é calculado uma vez por versão e tela, em ~1 ms:
- escalas E0–E3;
- pivôs dos três zooms;
- percurso da varredura e do nome;
- escala que cobre a tela.

A cada quadro, o React não renderiza: o palco escreve seis atributos direto no SVG, em ~0,05–0,15 ms (§8).

**A marca vem do `omega-nexus`.** `ferramentas/exportar_marca.cjs` lê `vetor-provisorio/` e escreve `marca.js`:

```
node docs/brand-intro/ferramentas/exportar_marca.cjs <omega-site>/frontend/src/intro/marca.js
```

Quando o vetor original existir, basta trocar o vetor e rodar de novo: os nomes não mudam.

## 4. Como rodar

```
cd omega-site/frontend
npm install
npm run dev              # e abra http://localhost:5173/intro-lab  (ou "npm run lab", que já abre)
npm test                 # testes do motor e do relógio, com os do site
npm run lab:testar       # testes no navegador; sobe o servidor sozinho
npm run lab:testar -- --capturas pasta   # e salva os 12 quadros-chave, desktop e celular
npm run lab:build        # build de laboratório em dist-lab/ (não é o do site)
npm run lab:preview -- --host            # serve o dist-lab na rede local, para abrir no celular
```

O `lab:testar` usa o Playwright, que não é dependência do site: se não estiver na máquina, `npm i -D playwright && npx playwright install chromium`.

**Painel:**

| Controle | Atalho | O que faz |
|---|---|---|
| Tocar / Pausar | Espaço | toca e pausa |
| Reiniciar | R | volta ao zero e toca |
| ◀ 1 / 1 ▶ | ← / → (Shift: 0,1 s) | um quadro (1/60 s) para trás ou para frente |
| Pular | Esc ou o botão "Pular introdução" | o mesmo pulo da intro real (§6) |
| Barra | — | vai a qualquer ponto |
| Cena C0–C6 | — | vai ao começo da cena |
| Quadro Q0–Q11 | — | vai a um quadro-chave do storyboard |
| Versão | — | compacta, expressiva ou reduzida (movimento reduzido) |
| Frente do nome | — | reta (padrão desde a etapa 05) ou barra a 31,4° (comparação do risco 7 do storyboard; ver `logo-formation.md`) |
| Escala E3 | — | área da tela (padrão desde a etapa 06) ou largura (a regra do storyboard; ver `compositions.md`) |
| Tempos | — | os da etapa 07 (padrão) ou os do storyboard, que só mudam o nome (ver `timeline.md`) |
| Linha do tempo | — | mostra as trilhas da versão, com um cursor no tempo atual (ligada a partir de 640 px de largura) |
| Velocidade | — | 0,1× a 2× (risco 1: ver o pico de perto) |
| Laço | — | toca sem parar |
| Esconder | H | esconde o painel |

**Mostradores:** tempo, cena atual, estado do relógio e quadros por segundo, com o pior intervalo do último segundo.

**Parâmetros na URL:**
- `?versao=expressiva`;
- `&t=1.2` (abre parado nesse ponto, para inspecionar um quadro sem tocar);
- `&velocidade=0.25`;
- `&frente=barra` (a frente de 31,4°);
- `&e3=largura` (a escala E3 do storyboard);
- `&tempos=storyboard` (o nome com os tempos e a curva do storyboard);
- `&laco=1`;
- `&auto=0` (não toca sozinho);
- `&painel=0`.

**Nos testes,** a página expõe `window.__introLab`: `ir`, `tocar`, `pausar`, `quadros()`, `cenas()`, `trilhas()` (os intervalos das trilhas), `t`, `duracao`, `estado` e `medidas`, além dos seletores do painel (`versao`, `frente`, `e3`, `tempos`, `velocidade`, `laco`, `painel`).

**Capturas da documentação,** com o laboratório aberto:

```
node docs/brand-intro/ferramentas/capturar_lab_04.cjs <saída> http://localhost:5173
```

## 5. Proteção contra exposição em produção

> **Desde a etapa 08** (`entrada.md`), o motor, a marca e o palco entram no pacote do site, porque a intro toca na home. O laboratório continua fora: o que segue abaixo vale para ele. A comparação com a `main` desta seção é da etapa 04; o custo da entrada está em `qa.md`.

- **A rota só existe no desenvolvimento e no build de laboratório.**
  - A condição `import.meta.env.DEV || import.meta.env.MODE === 'lab'` é constante na compilação.
  - No build do site ela é falsa, e o laboratório, o motor e a marca nem entram no pacote: não há arquivo novo em `dist/`.
  - No site publicado, `/intro-lab` é uma rota que não existe.
- **O CSS da intro fica fora do Tailwind.**
  - O Tailwind 4 procura classes em todos os arquivos do projeto, então as do laboratório iriam parar no CSS do site.
  - Por isso, `index.css` exclui `src/intro` e `IntroLab.jsx` (`@source not`), e o palco e o painel usam CSS próprio, que só carrega com o laboratório.
- **Conferência contra a `main`:** o build do site foi feito nos dois lados e comparado.
  - HTML das páginas (fora o nome do arquivo JS) e CSS: idênticos.
  - JS: mais 3 bytes, um `!1` na lista de rotas, que o React ignora (121.370 → 121.373 bytes com gzip).
- **Fora do pré-render e do sitemap:** a rota não está em `dados/paginas.js`.
- **Contra indexação:** a página do laboratório põe `noindex, nofollow` enquanto está aberta.
- **Fora da publicação:** o build de laboratório vai para `dist-lab/` (ignorado pelo git), e a publicação só usa `dist/`.

## 6. Ciclo de vida, estados e limpeza

**Relógio:**
- estados: `parado` → `tocando` ⇄ `pausado` → `concluido`, e `cancelado` a partir de qualquer um;
- o quadro só depende de `t`: pausar, ir a um ponto e mudar a velocidade são exatos;
- um intervalo longo, como uma aba escondida, avança no máximo 0,1 s.

**Palco (`PalcoIntro`):**

| Momento | O que acontece |
|---|---|
| Montagem | trava a rolagem (a largura da barra vira margem, para o cabeçalho não andar), mede os alvos, monta o plano e desenha `t = 0` antes da primeira pintura; toca se `iniciar="tocar"` (padrão) |
| A tela muda (girar, redimensionar, fonte carregada) | mede de novo e redesenha no mesmo `t` |
| Fim | o palco some, a rolagem volta e `aoFim` é chamado |
| Pular (botão ou Esc) | troca para o plano "pulo": o logo já no cabeçalho e a abertura em 0,35 s (storyboard §7) |
| Falha | sem o logo do cabeçalho na página, o palco sai na hora e `aoErro` é chamado: a página fica como está |
| Desmontagem | para o relógio, desliga os observadores e as teclas e devolve a rolagem |

**Movimento reduzido:** a versão `reduzida` (lockup parado por 0,6 s e saída por opacidade em 0,3 s) já existe. O laboratório a escolhe sozinho quando o sistema pede movimento reduzido.

**Na entrada real** (etapa 08, `entrada.md`):
- quando a intro roda: uma vez por sessão, com a chave `VITE_INTRO`;
- capa no HTML antes do JavaScript, com prazo de 2 s;
- `inert` na página por baixo e devolução do foco;
- `antesDeMedir` (a capa sai logo antes da medida) e falha no meio do desenho encerrando o palco.

## 7. Telas

As regras de escala do storyboard (§2 e §6) estão em `ESCALAS`, em `motor.js`:
- abaixo de 640 px de largura valem as do celular, no mesmo ponto em que o logo do cabeçalho muda de tamanho;
- em telas largas, o lockup para em 640 px;
- em paisagem, E2 passa a ser limitado pela altura.

**Os alvos são medidos na página real, a cada montagem ou mudança de tela:** o logo do cabeçalho e a amêndoa do hero.

**Sem o olho do hero** (tela baixa), a abertura sai do centro da área do hero, com a proporção da amêndoa. É uma reserva provisória; a decisão fica para a etapa 08.

## 8. Validação

| Verificação | Resultado |
|---|---|
| `npm test` | 57 testes passam (36 novos + 21 do site) |
| Escalas e pivôs | k3 18,96 · k2 3,10 · k1 0,563 · k0 0,159; fenda parada em (444, 441) durante o 1º recuo; abertura cobre a tela com 5,41× / 8,62×. Iguais ao storyboard |
| Pico de velocidade a 60 quadros/s | compacta 15,1% (desktop) / 16,9% (celular); expressiva 10,7% / 12,0%. Iguais ao storyboard |
| Cada zoom | pivô parado (erro < 10⁻⁶ px); chegada exata em E2, E1 e E0; escala só diminui; sem salto entre os trechos |
| `npm run lab:testar`, desktop 1440×900 e celular 390×844 | **todos passam:** alvos medidos; os 12 quadros-chave determinísticos (o mesmo `t` dá o mesmo SVG, venha de onde vier, e a mesma imagem); toca em 3,35–3,38 s; no fim o palco some e a rolagem volta; pausa; 0,25×; seletor de cenas; pular pelo botão e pelo Esc; ao sair da página não sobra nada; sem erros no console |
| Movimento reduzido | abre na versão reduzida e termina em 0,9 s |
| Tela baixa (900×330) | sem o olho do hero, a abertura usa a reserva e termina sem erros |
| Custo por quadro (estado + atributos + aplicar) | 0,05–0,15 ms no Chromium sem tela, com a CPU normal e 4× mais lenta; 60 quadros/s nos dois casos |
| Build do site | sem erros; idêntico ao da `main` (§5) |
| Build de laboratório | sem erros; o laboratório inteiro (com o painel) é um pacote à parte de 24,6 KB (10,1 KB com gzip) e roda servido pelo `lab:preview` |

**Corrigido durante a etapa:**
- **O botão "Pular introdução" sumia no celular.** Era branco sobre o branco do olho em escala extrema (Q1–Q3). Agora tem fundo do azul do palco: some sobre o azul e continua legível sobre o branco. O texto é branco cheio, com contraste de 4,8:1 (AA), e o foco tem anel branco com borda azul.
- **Medição com o palco escondido.** No fim, o observador de tamanho media o palco escondido (0×0) e gerava `NaN`. Agora só mede com o palco visível.
- **Tocar sozinho e velocidade.** No `StrictMode` (montagem dupla), "tocar sozinho" e a velocidade iam para o relógio descartado. Passaram a ser propriedades do próprio palco.

## 9. Diferenças em relação ao storyboard

Tempos, cenas, curvas e enquadramentos são os aprovados. Mudou só a implementação:
- **Varredura do corte:** o percurso é calculado exatamente, pelo recorte dos polígonos da marca pela tela, e não por amostragem numa grade. O começo é medido com a câmera do início do corte e o fim, com a do fim. O resultado continua sendo o primeiro e o último branco, com a mesma folga de 4%.
- **`clipPath` no lugar de `mask`** (§2).
- **Fundo azul no botão "Pular introdução"** (§8).
- **Ponto de troca desktop/celular** definido em 640 px, e a reserva da abertura sem o olho do hero (§7).

## 10. Limitações e pendências

- **Só o Chromium foi testado,** sem tela, com emulação de celular. Faltam:
  - Safari e Firefox;
  - um celular de verdade;
  - medição de quadros com GPU real (o risco 2 do storyboard continua aberto).
  
  É a etapa 09, mas vale abrir o `lab:preview -- --host` num celular antes.
- **A home continua animando por baixo do palco:** anéis, bolinha e brilho do hero (risco 4).
- **O PNG do cabeçalho difere do vetor em ~0,3 px** no pouso (risco 5).
- **Leitores de tela continuam vendo a página por baixo do palco:** o palco é `aria-hidden` e o botão de pular é acessível por teclado. O resto é da etapa 08.
- **Onde fica a documentação:** a sugestão é manter `docs/brand-intro/` no `omega-nexus` enquanto a intro estiver no laboratório. O código no `omega-site` aponta para cá.
- **Playwright:** é usado pelo `lab:testar`, mas não foi adicionado como dependência do site.

## Rollback

**No `omega-site`:**
- tudo está no branch `claude/charming-turing-ex4qfg`, num commit por etapa (lista em `progress.md`, Rollback), e a `main` não foi tocada;
- para desfazer, basta não juntar o branch ou apagá-lo;
- se já tiver sido juntado, reverta os commits.

Os arquivos alterados são `.gitignore`, `frontend/package.json`, `frontend/src/App.jsx` e `frontend/src/index.css`. O resto é novo: `src/intro/`, `src/paginas/IntroLab.jsx` e `scripts/intro-lab.mjs`.

**No `omega-nexus`:** reverter o commit da etapa 04.
