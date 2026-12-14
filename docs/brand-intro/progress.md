# Brand Intro Omega Tech — Progresso

**Última atualização:** 2026-12-14
**Estado atual:** etapa 01 revisada (v2) com o site e a marca reais e **aguardando aprovação** da direção criativa. Nada foi implementado.

## Etapas

| # | Etapa | Status | Artefato |
|---|---|---|---|
| 01 | Direção criativa | v2 entregue; aguardando aprovação (recomendação: D2 · Abertura) | `creative-direction.md` |
| 02 | Geometria e identidade em movimento | **Bloqueada:** a marca existe só em PNG (falta o vetor ou a autorização para vetorizar) | `motion-language.md` |
| 03 | Storyboard e timeline | Não iniciada | `storyboard.md` |
| 04 | Arquitetura e laboratório de motion | Não iniciada (stack conhecida: React 19 + Vite 8 + Tailwind 4 + React Router 8, com pré-renderização) | `architecture.md` |
| 05 | Formação e revelação do logotipo | Não iniciada | — |
| 06 | Composições, padrões e transformações | Não iniciada | — |
| 07 | Tipografia, ritmo e timeline final | Não iniciada | — |
| 08 | Transição orgânica para a página inicial | Não iniciada | — |
| 09 | Refinamento visual e testes | Não iniciada | `qa.md` |
| 10 | Finalização e possibilidade de reuso | Não iniciada | — |

## Onde está cada coisa

- **Site:** repositório `ramonfbmiranda/omega-site`, pasta `frontend/`. A implementação (etapa 04 em diante) acontece lá.
- **Marca:** `omega-site/marca/`, só em PNG. Os originais sobre fundo azul estão em `marca/originais/`.
- **Documentação da intro:** `omega-nexus/docs/brand-intro/` (este repositório).
- **Referência da Atlas:** só local, em `docs/brand-intro/reference/` (ignorada pelo git, porque o repositório é público).

## Pendências abertas

1. **Aprovação da direção criativa:** D1, D2 ou D3 (`creative-direction.md` §7–9).
2. **Vetor do olho e do logo:** o arquivo original do designer, ou a autorização explícita para vetorizar a partir dos PNG originais como alternativa provisória e reversível.
3. **Azul oficial:** `#0066FF` (token do site e cabeçalho) ou ≈`#008CFF` (fundo dos originais).
4. **Local da documentação:** decidir na etapa 04 se `docs/brand-intro/` vai para o `omega-site`, junto do código.

## Registro

### 2026-12-14 · Etapa 01 v2 — revisão com o omega-site

- **Decisões:**
  - D2 continua recomendada, agora com uma saída concreta: o palco azul vira o cabeçalho, o centro do palco vira a esfera do hero e a abertura pousa na amêndoa do hero.
  - A paleta passou a ser azul Omega + branco (preto não faz parte da marca).
  - A nota de impacto da D1 baixou (3 → 2), porque o site já tem esse movimento no vídeo da Sobre.
- **Arquivos:**
  - `docs/brand-intro/creative-direction.md` (reescrito);
  - `docs/brand-intro/progress.md`;
  - `docs/brand-intro/capturas/home-desktop.webp` e `docs/brand-intro/capturas/home-celular.webp` (novos).
  - O `omega-site` não foi alterado.
- **Validação:**
  - Build do site concluído sem erros (`npm run build`).
  - Home capturada com Playwright em 1440×900 e 390×844, com as caixas do cabeçalho, do logo e do olho do hero medidas.
  - Leitura dos PNG da marca e amostragem das cores.
  - Vídeo da Sobre lido por frames.
- **Limitações:** a geometria do olho foi descrita a partir do PNG, sem medições vetoriais.
- **Próximo passo:** com a direção aprovada e o vetor resolvido, executar a etapa 02.

### 2026-12-14 · Etapa 01 v1 — direção criativa

- **Decisões:**
  - Contexto mestre salvo em `context.md`.
  - Três direções propostas; recomendação da D2.
  - A referência de terceiros não é versionada.
- **Arquivos:** `context.md`, `progress.md`, `creative-direction.md`, `.gitignore`.
- **Validação:** vídeo da Atlas analisado por frames com FFmpeg (um corte, em 13,5 s).

## Rollback

Até aqui, apenas documentação foi adicionada em `docs/brand-intro/` e no `.gitignore` deste repositório. Para desfazer, basta reverter os commits da etapa 01. O `omega-site` não foi tocado.
