# Brand Intro Omega Tech — Contexto mestre

> Fonte: "Omega Tech / Guia de implementação — Brand Intro" (documento fornecido pelo usuário em 2026-12-14). Texto transcrito sem alterações. Ler antes de cada etapa, junto com `progress.md` e os artefatos anteriores.

Estamos construindo uma experiência de entrada cinematográfica para o site da Omega Tech, inteiramente em código. Antes de conhecer os serviços, o visitante deve perceber competência técnica, sofisticação, precisão, confiança e atenção aos detalhes. A reação desejada é: “Se a empresa desenvolve o próprio site com esse nível de cuidado, imagine o que pode desenvolver para o meu negócio.” A introdução é uma demonstração comercial silenciosa, não uma tela de carregamento.

A referência é o vídeo de branding da Atlas fornecido no projeto: construção geométrica do símbolo, revelação do logotipo, ampliação de formas, composições em painéis, variações cromáticas, tipografia e padrões repetidos. Use a lógica do movimento como inspiração, não copie sua marca, cores, textos, mockups ou sequência literalmente. Transforme a identidade da Omega em um sistema visual em movimento.

A estética deve ser autoral, minimalista e premium. O olho oficial da Omega é o protagonista e substitui a letra O no wordmark: [olho]MEGA, nunca [olho]OMEGA. Use exclusivamente ativos, proporções, tipografia e cores oficiais; privilegie preto, branco e espaço negativo quando coerentes com o manual. A complexidade deve estar na coreografia, não na poluição visual. Evite clichês de tecnologia, partículas aleatórias, neon, glitch gratuito, efeitos genéricos e textos inventados.

A animação deve ser feita no navegador, sem vídeo ou GIF pré-renderizado. Preserve a stack existente; considere GSAP, SVG e CSS antes de soluções 3D. A experiência deve terminar de forma orgânica na página real, ser breve, responsiva, acessível, pulável e não bloquear a navegação em caso de falha. A duração e a coreografia serão definidas por testes, não impostas antecipadamente. Considere reuso futuro na PragmaSoft sem antecipar sua identidade ou duplicar a animação.

Em cada etapa, leia este arquivo, o estado em docs/brand-intro/progress.md e os artefatos anteriores. Trabalhe apenas no escopo solicitado, examine o código real e não invente ativos. Registre decisões, arquivos alterados, validação visual/técnica, pendências e próximo passo. Pare no critério de aprovação; não avance nem publique sem autorização. Se faltar algo essencial, sinalize e use somente alternativas reversíveis explicitamente identificadas.

---

## Nota operacional sobre a referência

O repositório é público. O vídeo da Atlas (material de terceiros) e os frames extraídos **não são versionados**: guarde-os localmente em `docs/brand-intro/reference/` (ignorado pelo `.gitignore`). A análise com marcações de tempo fica em `creative-direction.md`, que dispensa o vídeo para as próximas etapas.
