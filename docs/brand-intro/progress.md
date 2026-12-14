# Brand Intro Omega Tech — Progresso

**Última atualização:** 2026-12-14
**Estado atual:** Etapa 01 entregue como proposta e **aguardando aprovação** da direção criativa. Nada foi implementado.

## Etapas

| # | Etapa | Status | Artefato |
|---|---|---|---|
| 01 | Direção criativa | Proposta entregue; aguardando aprovação (recomendação: D2 · Abertura) | `creative-direction.md` |
| 02 | Geometria e identidade em movimento | Bloqueada: faltam os SVGs e o manual oficiais | `motion-language.md` |
| 03 | Storyboard e timeline | Não iniciada | `storyboard.md` |
| 04 | Arquitetura e laboratório de motion | Bloqueada: não há código do site nem stack definida | `architecture.md` |
| 05 | Formação e revelação do logotipo | Não iniciada | — |
| 06 | Composições, padrões e transformações | Não iniciada | — |
| 07 | Tipografia, ritmo e timeline final | Não iniciada | — |
| 08 | Transição orgânica para a página inicial | Não iniciada | — |
| 09 | Refinamento visual e testes | Não iniciada | `qa.md` |
| 10 | Finalização e possibilidade de reuso | Não iniciada | — |

## Pendências abertas

1. **Aprovação da direção criativa:** D1, D2 ou D3 (ver `creative-direction.md` §5–7).
2. **Ativos oficiais:** olho e wordmark em SVG, variantes, manual (proporções, área de proteção), cores e tipografia.
3. **Código do site:** o repositório não contém a home. É preciso definir se ela será trazida para cá (e com qual stack) ou criada aqui.
4. **Referência:** o vídeo da Atlas fica só localmente em `docs/brand-intro/reference/` (ignorado pelo git, porque o repositório é público), salvo outra decisão do usuário.

## Registro

### 2026-12-14 · Etapa 01 — Direção criativa

- **Decisões:**
  - Contexto mestre salvo em `context.md`.
  - Três direções propostas (D1 Calibragem, D2 Abertura, D3 Sistema); recomendação de D2 com o assentamento de foco de D1.
  - A referência de terceiros não é versionada.
- **Arquivos:** `docs/brand-intro/context.md`, `docs/brand-intro/progress.md`, `docs/brand-intro/creative-direction.md`, `.gitignore` (todos novos).
- **Validação:**
  - Vídeo analisado por frames com FFmpeg (4 fps no total; 6–8 fps nos trechos-chave) e detecção de cortes (um corte, em 13,5 s). Comandos no Apêndice A de `creative-direction.md`.
  - Não houve validação de site: ele não existe no repositório.
- **Inventário do repositório:** vazio antes desta etapa (sem commits, código ou ativos).
- **Limitações:** as direções não puderam ser confrontadas com a geometria real do olho; as premissas estão marcadas `[depende do ativo]`.
- **Próximo passo:** com a direção aprovada e os ativos fornecidos, executar a etapa 02 (`motion-language.md`).

## Rollback

Até aqui, apenas documentação foi adicionada em `docs/brand-intro/` e no `.gitignore`. Para desfazer, basta reverter o commit da etapa 01.
