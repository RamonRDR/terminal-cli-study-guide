# Histórico de alterações

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## Não publicado

- Atualização do Learning Hub: o bloco do hub no README agora também vincula Software Testing, e o [registro de guias relacionados](../specs/learning-hub-foundation/related-guides.pt-BR.md) cobre esse guia. Aulas, catálogos, tags e releases não mudam.

## 1.1.0

Notas de versão: [v1.1.0](../releases/v1.1.0.pt-BR.md).

- Projetos práticos: sete projetos agora vinculam uma solução de referência completa, nos três idiomas, com um script para Bash e Zsh, um para CMD e um para PowerShell. O Local Application Runner já mostra seus scripts. Os testes unitários executam os arquivos publicados em cada shell disponível na máquina. Instruções, rubricas e aulas não mudam.
- CI: roda só no Ubuntu e no Windows. O job de macOS e a execução semanal foram removidos, porque muitas vezes o GitHub não tinha runner de macOS disponível ([ADR-0009](../adr/0009-repository-governance.pt-BR.md)). O macOS não é mais verificado. As aulas não mudam.
- Atualização do Learning Hub: o bloco do hub no README, gerado pelo sincronizador do hub, agora também vincula HTTP & API e FastAPI, e o [registro de guias relacionados](../specs/learning-hub-foundation/related-guides.pt-BR.md) cobre os dois. O lock de referência do consumidor cita o mesmo conteúdo da v1.0.0 pelo novo ID do commit, porque o histórico foi reescrito em 21/12/2026 para remover metadados pessoais; a árvore e os blobs travados são iguais. Aulas e catálogos não mudam.

- Roadmap: as Sprints 17 e 18 passam a constar como encerradas nos três idiomas, de acordo com os PRs #18 e #19 e com a tag e a Release v1.0.0 publicadas.

- Integração com o Learning Hub: o guia está registrado no Learning Hub; o bloco do hub no README, gerado pelo sincronizador do hub, vincula Python, Git, SQL e Terminal e o novo [registro de guias relacionados](../specs/learning-hub-foundation/related-guides.pt-BR.md). Aulas, catálogos e a tag v1.0.0 não mudam.

- Manutenção: o pin do consumidor offline do Learning Hub passa da Sprint 13 (`d1f8243`) para a release v1.0.0 (`ad01054`), para que o registry possa travar o conteúdo publicado. As ferramentas de referência congeladas são derivadas novamente da v1.0.0 e os limites de conteúdo passam a 4 MiB por arquivo e 32 MiB no total. O conteúdo para estudantes não muda.

## 1.0.0

Primeira versão estável. Notas de versão: [v1.0.0](../releases/v1.0.0.pt-BR.md). A tag e o GitHub Release são criados somente depois que o commit de release for integrado e verificado.

## Histórico de desenvolvimento (antes da 1.0.0)

- Fundação proposta da Sprint 01B: documentação, configuração do repositório e verificações iniciais de qualidade. Sem release ou tag criada.

- Fundação Sprint 01 e M00 Sprint 02 aceitos; contrato 0.2.0 e 24 arquivos de aulas localizados.
- Candidato Sprint 03 acrescenta oito aulas M01 (24 arquivos localizados), casos fixos isolados de filesystem e testes de regressão; sem release ou tag criada.

- Sprint 03 M01 aceita, 24/24; candidato Sprint 04 acrescenta sete aulas M02 (21 arquivos localizados), harness fixo de pipelines/texto e regressões. Sem release/tag.

- Sprint 04 encerrada, 24/24 aceitos. FMA-01–12, CR-01–04 e CI-04.01–04 encerrados. CI pós-merge: 225 execuções unitárias, 42 grupos M02, 193 comandos fixos, 42 steps; zero erros. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).
- Candidato Sprint 05: sete aulas M03, 21 arquivos localizados e regressões fixas isoladas de ambiente; sem release/tag.
- Sprint 05 encerrada em 03/12/2026, 24/24 aceitos. FMA-01–15, CR-01–06, CI-04.01–04 e CI-05.01–02 encerrados (27); HOLD operacional macOS superado pela reexecução aprovada. Squash PR #6, assinatura válida, parent único, tree aprovada intacta, branch excluída, Ruleset 28407104 intacto. 30 publicados / 58 planejados, 90 arquivos de aulas, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).
- Sprint 06A: somente escopo aprovado: nove IDs M04 existentes, 27 futuros arquivos localizados, 270 seções, 54 grupos/108 casos principais em seis ambientes nativos. Meta 39 publicados / 49 planejados após publicação, não estado atual. Preservar 90 blobs anteriores, manifesto, contrato 0.2.0 e Standard. 18 novos métodos M04 mais um curricular estimam 126 por runner / 378 agregados; contagens reais sujeitas à implementação e revisão. 06B aulas, 06C harness/testes e PR candidato, 06D CI/Codex/auditoria independente, 06E squash autorizado separadamente e encerramento pós-merge pendentes.

- Sprint 06 encerrada em 04/12/2026, 24/24 aceitos. Main exata assinada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, branch feature excluída, Ruleset 28407104 intacto. CI pós-merge tentativa 1: 426/426 execuções unitárias (142 por runner; 102 M04, 93 M03), 48/48 etapas; 108 slots planejados, 106/106 nativos obrigatórios, exatamente dois slots ilustrativos Windows PowerShell 5.1 não executados (jobs B e stop-process B), 52 grupos integralmente nativos e dois mistos, zero falhas. CR-06.01 encerrado, CI-06.01–02 PASS, CI-06.03 exceção de cobertura autorizada, não defeito corrigido nem causa comprovada; M04-01–02 PASS, M04-03 PASS condicional. Os 27 findings históricos permanecem encerrados. 117 arquivos de aulas localizadas (90 blobs anteriores idênticos), 39 publicados / 49 planejados, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. [Encerramento](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoria](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

- Sprint 07A: escopo aprovado exclusivamente documental: dez IDs existentes M05, 30 futuros arquivos localizados, 300 seções obrigatórias; 49 publicados / 39 planejados e 147 arquivos de aulas são metas após publicação, não estado atual. Cinco cenários representativos em cada um dos seis ambientes nativos (30 no total); agendamento exclusivamente documental, sem tarefas persistentes. Sem cota artificial de testes unitários. Preservar segurança, findings anteriores, os 117 blobs de aulas, manifesto, Standard e 0.2.0. 07B aulas, 07C testes fixos e uma etapa CI, 07D gates reais/Codex/auditoria independente, 07E squash autorizado separadamente e encerramento pós-merge real. Sem implementação nem release na 07A. [M05](../specs/shell-scripting-automation/README.pt-BR.md).
