# Sprint 08 · Ferramentas de desenvolvimento e CLI profissional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Escopo

Sprint 07 ENCERRADA em 04/12/2026, 24/24 aceitos. Main assinada, parent único, squash PR #8, feature excluída, main protegida, Ruleset 28407104 intacto. Pós-merge tentativa 1: 51/51 etapas, 444/444 execuções unitárias (148 por runner, 426 históricas + 18 M05), 30/30 nativos M05, 68 invocações, seis sondas separadas, S4 6/6. M00–M04 preservados; M04 106/106 nativos obrigatórios de 108 planejados, 52 grupos completos e dois mistos; PS5.1 Jobs B e Stop Process B somente ilustrativos, não executados/sem crédito, equivalentes PS7 verificados. Zero falhas obrigatórias/HOLD. CR-06.01 encerrado; CI-06.01–02 PASS; CI-06.03 limitação de cobertura aprovada, não defeito corrigido/causa comprovada; M04-01–02 PASS, M04-03 PASS condicional. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) permanecem encerrados, sem nova auditoria forense. OBS-07.01 aceita como observação editorial não bloqueante; futuras edições de aulas autorizadas separadamente. Agendamento somente documental; CMD em workspace privado com único escritor, sem atomicidade contra concorrência hostil, atime/cache runtime excluídos, filho direto limitado não é sandbox de código hostil.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A escopo aprovado exclusivamente documental: M06 intermediário / Mid-level, pré-requisito M05. Nove IDs canônicos existentes, 27 futuros arquivos localizados, 270 seções ordenadas. Preservar 147 blobs anteriores de aulas, 49 publicados / 39 planejados, 88 IDs, 264 caminhos, Standard, contrato 0.2.0. Metas somente após 08B: 58 publicados / 30 planejados, 174 arquivos de aulas. S1–S4: 24 slots planejados obrigatórios (Ubuntu 4, macOS 8, Windows 12), não executados. S3 ciclo supervisionado pelo harness com verificação nativa do shell; S4 transporte textual nativo, tratamento estruturado PowerShell e oráculo independente Python stdlib. Ferramentas opcionais documentais/manuais; Python/Git opcionais para alunos; sem novas instalações. Preservar 148 métodos unitários históricos por runner e gates anteriores. 08B–08E pendentes de aprovações separadas.

## Aulas canônicas

| ID | Título | Objetivo | Pré-requisito | Foco | Cobertura |
|---|---|---|---|---|---|
| `m06.tool-discovery` | Descoberta de ferramentas | Identificar versões instaladas e requisitos de execução | `m05.portable-automation` | Resolução confiável, PATH, aliases, versões e ausência | S1 |
| `m06.workspace-layout` | Organização do workspace | Organizar um workspace local reproduzível | `m06.tool-discovery` | Workspace privado, caminhos relativos e fixtures fictícias | S2 |
| `m06.editor-terminal` | Terminal integrado ao editor | Identificar perfil e diretório do terminal integrado | `m06.workspace-layout` | Perfil do editor, cwd e inspeção manual GUI | S2 + DOC |
| `m06.git-cli-context` | Contexto da CLI do Git | Reconhecer comandos opcionais de fluxo Git e referenciar o guia Git independente | `m06.editor-terminal` | Git local opcional status/diff e guia Git independente | DOC |
| `m06.runtime-cli` | Contexto de CLI de runtimes | Identificar pontos de entrada de runtimes e execução dependente de versão | `m06.git-cli-context` | Pontos de entrada e argumentos Python/Node.js opcionais | S1 + DOC |
| `m06.local-app` | Ciclo de aplicação local | Planejar iniciar, verificar e encerrar uma aplicação local descartável | `m06.runtime-cli` | Preparar, iniciar, prontidão, encerramento cooperativo, cleanup; alternativa ao aluno sem Python | S3 + QA |
| `m06.structured-data` | Dados estruturados na CLI | Reconhecer diferenças no tratamento de JSON e CSV entre shells | `m06.local-app` | JSON/CSV, delimitadores entre aspas, encoding, texto versus objetos | S4 |
| `m06.reproducibility` | Fluxos CLI reproduzíveis | Registrar entradas, versões, saídas e etapas repetíveis | `m06.structured-data` | Registrar entradas sanitizadas, versões, saídas/status e repetir | S4 |
| `m06.professional-practice` | Práticas profissionais de CLI | Revisar fluxo local quanto a segurança, clareza e verificação | `m06.reproducibility` | Revisar segurança, menor privilégio, clareza e verificação | S1–S4 + DOC |

Dez seções ordenadas não vazias: Objetivo, Pré-requisitos, Conceitos, Exemplos, Resultados esperados, Erros comuns, Segurança, Atividade guiada, Resumo, Navegação. Objetivos/títulos localizados exatos, pré-requisitos, linhas isoladas locale/navegação, sem placeholders ou links para aulas ausentes.

## Ferramentas e limites

Um shell disponível para prática do aluno. Python stdlib obrigatório apenas para QA do mantenedor; Git já usado no CI, opcional ao aluno e documental no M06. VS Code, Windows Terminal, Node.js, npm, jq opcionais manuais/documentais; sem dependência CI adicional. Git Bash/WSL e emuladores não verificados; Docker, deployment e infraestrutura paga fora do escopo. Referenciar Git Study Guide independente, sem duplicar currículo. Ferramenta opcional ausente: alternativa manual/somente leitura, sem crédito de cobertura.

## Cobertura representativa

- S1 · Tool discovery: resolver ferramenta fixa conhecida em PATH controlado e comparar com identidade de executável confiável; detectar nome fictício fixo ausente. Status explícito; nunca iniciar ferramenta desconhecida. Sondas de versão separadas. Runtimes opcionais sem homologação nativa.

- S2 · Workspace context: fixtures privadas conhecidas, nome com espaços, identidade cwd, leitura relativa e arquivo ausente. Conteúdo/status exatos, inventário intacto; sem homologação GUI.

- S3 · Local application lifecycle: reutilizar Worker e laboratory M04 adequados. Harness inicia filho direto próprio, confirma identidade/prontidão, encerramento cooperativo, saída efetiva/status, timeout e cleanup. Shell nativo verifica prontidão/estado fixos e resultado, com contraste não pronto ou encerrado conforme adequado. Distinguir harness de observações nativas; sem seis supervisores nativos independentes, servidor HTTP, porta de escuta ou serviço persistente.

- S4 · Structured and reproducible workflow: JSON/CSV fictícios fixos com espaços e delimitadores entre aspas. Bash/Zsh/CMD transporte textual nativo; PowerShell 5.1/7 tratamento estruturado nativo. Oráculo semântico independente Python stdlib verifica registros pretendidos, resultado/status exatos, repetibilidade, entradas/inventário intactos. Controle discriminante de registro malformado/incorreto na camada parser/oráculo adequada. Sem alegar parsing completo Bash/CMD ou rejeição idêntica.

| Ambiente | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Linux Bash | P | P | P | P |
| macOS Bash | P | P | P | P |
| macOS Zsh | P | P | P | P |
| Windows CMD | P | P | P | P |
| Windows PowerShell 5.1 | P | P | P | P |
| PowerShell 7 | P | P | P | P |

## Segurança e riscos

Reutilizar shell_runtime, verified_executable, laboratory/Lab, environment, bounded, Worker e cases adequados sem alterar harnesses históricos. Scripts/argv fixos, executáveis confiáveis, workspace privado, entradas fictícias, tempo/saída limitados, status e resultado exatos; verificar propriedade, contenção, identidade e inventário, rejeitar links/reparse points, alvos inesperados e substituições. Cleanup falha fechado. Sem comandos arbitrários/eval, execução Markdown, rede externa, downloads/instalações, elevação, mudanças de política, configurações pessoais, segredos reais, exclusão ampla ou tarefas persistentes. Logs sanitizados; filho direto limitado não é sandbox de código hostil. Runtime obrigatório ausente, oráculo ou cleanup falho bloqueia gate, sem skip/substituição silenciosa. Riscos: sombreamento de ferramenta, colisões, filho órfão, dados malformados, falsa compatibilidade, exposição, expansão de escopo. Usar controles existentes e testes negativos discriminantes mínimos; sem cota artificial ou supervisor novo.

## Plano de implementação e tarefas

- 08A / T01–T03: verificar baseline/governança; consolidar Sprint 07; registrar spec, plano, tarefas e critérios trilíngues. Somente nove docs aprovados; sem aulas, manifesto, scripts, testes, workflow ou PR.

- 08B / T04–T06: autorizar separadamente nove aulas EN, equivalentes PT-BR/ES, verificar links, paridade semântica, segurança e template; após existirem as 27 atualizar somente nove status M06 e expectativas curriculares existentes necessárias; preservar 147 blobs anteriores.

- 08C / T07–T09: autorizar separadamente quatro cenários, regressões sintéticas mínimas, grupo locales e uma etapa workflow; scripts/m06_smoke.py, tests/test_m06_smoke.py, scripts/validate.py, .github/workflows/quality.yml conforme necessário; PR draft. Preservar 148 métodos históricos/runner, gates anteriores. 54 etapas CI previstas, não evidência.

- 08D / T10–T12: logs reais três runners, HEAD/tree exatos, Codex, corrigir findings materiais somente com autorização, Final Pre-Merge Audit independente AC-08.01–22. Parar ciclos diagnósticos especulativos; exceções de cobertura exigem aprovação.

- 08E / T13–T14: autorizar separadamente squash com expected HEAD, conferir revisão automática se acionada; verificar main assinada, tree exata, parent único, branch excluída, ruleset, CI pós-merge real; autorizar separadamente encerramento trilíngue 24/24.

## Critérios de aceite

- [ ] AC-08.01 · Encerramento Sprint 07 consolidado com evidência real
- [ ] AC-08.02 · Baseline/governança exatas preservadas
- [ ] AC-08.03 · Spec, plano e tarefas trilíngues aprovados
- [ ] AC-08.04 · Nove IDs M06 preservados
- [ ] AC-08.05 · 27 arquivos localizados e 270 seções materializados
- [ ] AC-08.06 · 147 blobs anteriores de aulas idênticos
- [ ] AC-08.07 · Paridade estrutural e semântica material EN/PT-BR/ES
- [ ] AC-08.08 · Títulos, objetivos, ordem, pré-requisitos canônicos
- [ ] AC-08.09 · 264 caminhos reservados preservados
- [ ] AC-08.10 · Inventário Standard inalterado
- [ ] AC-08.11 · Contrato 0.2.0 inalterado
- [ ] AC-08.12 · 58 publicados / 30 planejados somente após materialização
- [ ] AC-08.13 · S1 descoberta e tratamento de ausência
- [ ] AC-08.14 · S2 workspace, caminhos e contexto
- [ ] AC-08.15 · Editor e Git documentais, sem homologação indevida
- [ ] AC-08.16 · Runtimes opcionais e requisitos de execução claros
- [ ] AC-08.17 · S3 ciclo supervisionado, verificação nativa e saída efetiva
- [ ] AC-08.18 · S4 transporte e interpretação conforme cobertura declarada
- [ ] AC-08.19 · S4 repetibilidade e preservação do estado esperado
- [ ] AC-08.20 · Segurança, limites, cleanup e regressões negativas discriminantes
- [ ] AC-08.21 · CI real três runners, 24 slots obrigatórios e gates históricos
- [ ] AC-08.22 · Codex HEAD exato e auditoria final independente
- [ ] AC-08.23 · Squash autorizado explicitamente e verificado
- [ ] AC-08.24 · Validação pós-merge real e encerramento oficial

## Evidências e governança

Todos os critérios pendentes dos respectivos gates. P = slot obrigatório planejado; DOC = documental/manual; QA = evidência harness. Registrar SO/shell/versão, operação fixa, status, oráculo e cleanup reais; separar observações nativas, supervisão harness, testes sintéticos e evidências documentais; sem multiplicação por idioma ou PASS futuro. Ruleset 28407104, checks estritos, histórico linear, threads resolvidas, sem bypass/push direto main, somente squash, auto-merge desligado, exclusão automática feature. Conventional Commits inglês. Sem release ou próxima sprint sem aprovação.

Inventário Standard: quizzes 12/12/12, desafios 4/4/4, perguntas técnicas 8/8/8, projetos 3/3/2, simulados 1/1/1 (30/45/60 min), 75 registros de avaliação, 120 operações de referência, 14 categorias.

[Roadmap](../../roadmap.pt-BR.md) · [Constituição](../project-foundation/constitution.pt-BR.md) · [Contrato](../project-foundation/contracts/README.pt-BR.md) · [M05](../shell-scripting-automation/README.pt-BR.md).

## Candidato de conteúdo Sprint 08B (substitui status de conteúdo pendente da 08A)

08B materializa todas as nove aulas canônicas M06: 27 arquivos localizados, 270 seções ordenadas não vazias, 264 ocorrências de links locais e três referências externas ao Git Study Guide independente, 75 ocorrências de blocos de código/dados (25 por locale, idênticos por aula), 1698 linhas de aulas. Os 147 blobs anteriores são preservados; somente nove status M06 passam a published após todos arquivos existirem na árvore preparada. Candidato: 58 publicados / 30 planejados, 174 arquivos de aulas, 88 IDs, 264 caminhos, Standard, schema 0.2.0. Três expectativas de publicação existentes em tests/test_curriculum.py adaptadas (conjunto de módulos publicados, 174 caminhos, colisão planejada movida a M07); todos os métodos históricos e controles negativos mantidos. Checks estáticos de blobs Git preparados: títulos, objetivos, seções ordenadas, prosa não vazia, links locale/pré-requisito/navegação, linhas físicas e paridade de exemplos cercados; nenhum alvo local ausente. Sentidos didáticos EN/PT-BR/ES revisados durante autoria. Exemplos e atividades manuais/documentais, não evidência nativa executada. Git, Python e runtimes opcionais continuam opcionais ao aluno; exemplo foreground de ciclo independente de Python não é execução S3 pelo harness. Limites de evidência S3/S4 intactos. Sem alterações de harness, workflow, aulas anteriores, README ou scripts QA. 148 métodos históricos por runner preservados no código; sem alegar novo CI, execução unitária local ou nativa. 24 slots nativos S1–S4 obrigatórios pendentes 08C/08D; 24 AC pendentes de adjudicação apropriada. Sem PR, merge, release ou implementação 08C nesta etapa.

## Candidato funcional Sprint 08C

S1–S4 fixos implementados em scripts/m06_smoke.py e seis métodos sintéticos discriminantes em tests/test_m06_smoke.py; adicionados uma etapa CI M06 e um grupo de locales. Observações nativas obrigatórias planejadas: 24 slots (4 Ubuntu, 8 macOS, 12 Windows), dez invocações de fases nativas por shell (60 planejadas), seis sondas de versão separadas. S1 resolução fixa comparada ao executável confiável, busca ausente com status explícito; S2 identidade cwd real, leitura relativa com espaço no nome, leitura ausente falha, inventário intacto; S3 observações nativas ausente/pronto dos bytes de prontidão próprios, início, identidade, saída cooperativa 0 e reap supervisionados pelo Worker M04 retido, não seis supervisores nativos. S4 duas leituras boas idênticas, contraste sintaticamente válido com count incorreto, transporte textual exato Bash/Zsh/CMD ou campos tipados PowerShell, oráculo independente Python stdlib JSON/CSV rejeita contraste semântico; sem alegar rejeição universal de parser. Scripts fixos, Lab privado, tempo/saída limitados, streams/status exatos, snapshot work exclui atime/cache runtime; sem serviço externo ou nova instalação. Git/editor/ferramentas opcionais documentais, Python/Git opcionais para alunos. Sem alegar execução pela implementação; CI e Codex pendentes de conferência. 148 métodos históricos por runner mantidos; seis novos implicam 154 por runner / 462 agregados previstos, não resultados reais. Todos 174 blobs de aulas e manifesto intactos; candidato 58 publicados / 30 planejados, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. AC pendentes de adjudicação, sem merge ou release.
