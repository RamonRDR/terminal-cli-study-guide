# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, público MIT, ID `terminal-cli-study-guide`. O aluno poderá configurar terminal, navegar arquivos, processar texto, gerir ambientes e diagnosticar erros, escrever scripts seguros e reproduzir a execução local de uma aplicação. Windows CMD, Windows PowerShell 5.1, PowerShell 7, Bash, Zsh, Git Bash, WSL, Windows Terminal e terminal do VS Code estão no escopo. Diferenciar SO, shell, CLI, console e emulador; comparar sintaxe, parâmetros, efeitos, aliases, saídas (objetos ou texto), quoting, caminhos, encoding e exit codes; GNU e BSD quando pertinente. Nunca equiparar aliases nem alegar compatibilidade não testada. Exemplos descartáveis, sem credenciais reais nem elevação obrigatória. Sem simulador web, shell no servidor, correção ou entrevista por IA, serviço pago, Python/Git obrigatório ou alteração de outros guias.

Arquitetura: Markdown localizado é a fonte didática; manifesto estruturado (Sprint 01D) descreverá IDs, ordem, objetivos e pré-requisitos. Catálogo JSON canônico (120 operações lógicas em 14 categorias), bancos de avaliações, schemas e validadores evoluem nas respectivas sprints. Consumidor confiável independente, versões exatas e lock externo na Sprint 14; rejeitar caminhos inseguros, conteúdo ausente/extra/modificado, chaves JSON duplicadas, symlinks/submódulos, versões não suportadas, IDs inválidos e referências quebradas. Nunca executar código do snapshot; usar staging, validar, ativar apenas pins aprovados; manter pin anterior e testar rollback. Prática local; marcar compatibilidade não verificada e distinguir evidência por shell/versão/SO.

Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2), 3 simulados (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. 75 registros de avaliação mais 8 projetos; idiomas e variantes de shell não multiplicam contagens. Dificuldade e senioridade recomendada são distintas.

## Currículo planejado

- M00 Primeiros passos e fundamentos: 8
- M01 Sistema de arquivos e navegação: 8
- M02 Pipelines, redirecionamento e texto: 7
- M03 Ambiente e configuração: 7
- M04 Processos, permissões e diagnóstico: 9
- M05 Scripts de shell e automação: 10
- M06 Ferramentas de desenvolvimento e CLI profissional: 9
- M07 Projetos práticos: 8
- M08 Referência de comandos: 14
- M09 Prática e entrevistas técnicas: 8

Total: 88 entradas planejadas, não concluídas.

## Projetos práticos

- Junior: Workspace Builder
- Junior: File Inventory Reporter
- Junior: Environment Inspector
- Mid-level: Log Analyzer
- Mid-level: Backup & Restore Utility
- Mid-level: Local Application Runner
- Senior: Cross-platform Health Check
- Senior: Resilient Automation Pipeline

Local Application Runner terá alternativa independente de Python e evidência para a trilha Junior Python Backend. Todos os projetos exigem dados fictícios, instruções, validação e rubrica.

## Candidato da Sprint 01D

Registro histórico (naquele estágio; superado pelo encerramento da Sprint 01 abaixo).

O manifesto planejado, schema e validação estão implementados no candidato; nenhum conteúdo didático está publicado. Contratos preliminares exigem gates do PR antes do aceite. [Contratos](contracts/README.pt-BR.md).

## Encerramento Sprint 01 / Sprint 02

Sprint 01 e 01D encerradas, 24/24 aceitos. Três runners aprovados, 22 testes e 16 fixtures cada, seis smoke tests fixos, zero erros. FMA-01–04 e CR-01 encerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Snapshot histórico de publicação Sprint 02; substituído apenas nas contagens de publicação pelo candidato Sprint 03 abaixo.

Contrato 0.2.0 (candidato Sprint 02): status do guia planned para zero entradas publicadas, in-progress para publicação parcial, published para todas; status das entradas planned ou published. Published exige arquivos UTF-8 exatos, rastreados, regulares e não vazios nos três idiomas; aulas exigem seções localizadas ordenadas, objetivos correspondentes e navegação. Caminhos planned permanecem ausentes, inclusive colisões sem distinção de maiúsculas. Pré-requisitos das entradas publicadas devem estar publicados. IDs, caminhos, dependências e inventário Standard preservados. Published significa disponibilidade no repositório, não release. Apenas M00 materializado aqui. Paridade semântica e correção de exemplos exigem revisão.

## Encerramento Sprint 02 / candidato Sprint 03

Sprint 02 encerrada, 24/24 aceitos. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprovada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Três runners pós-merge aprovados, 108 execuções de testes unitários, 54 fixtures negativas, 1440 mutações FMA-05, 468 subcasos negativos e 54 positivos FMA-07, seis smoke tests de shell e 17 casos fixos M00. Contagens de subcasos derivadas do código e métodos agregados aprovados. FMA-01–07 e CR-01–02 encerrados. [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 e M01 materializados (16 entradas, 48 arquivos de aulas), 72 entradas planejadas. Contrato 0.2.0 aceito na Sprint 02 permanece normativo; sem mudar versão. Gates e encerramento Sprint 03 pendentes.

## Encerramento Sprint 03 / candidato Sprint 04

Sprint 03 encerrada, 24/24 aceitos, FMA-01–09 e CR-01–02 encerrados. CI pós-merge: 171 execuções unitárias, 48 casos M01, 39 steps. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Candidato Sprint 04: sete aulas M02, 21 arquivos localizados, 23 entradas publicadas e 65 planejadas. Contrato 0.2.0 e Standard intactos; gates pendentes. [M02](../pipelines-redirection-text/README.pt-BR.md).

## Encerramento Sprint 04 / candidato Sprint 05

Sprint 04 encerrada, 24/24 aceitos. FMA-01–12, CR-01–04 e CI-04.01–04 encerrados. CI pós-merge: 225 execuções unitárias, 42 grupos M02, 193 comandos fixos, 42 steps; zero erros. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Escopo: sete IDs M03 existentes, 21 aulas localizadas, 210 seções obrigatórias; 30 publicados / 58 planejados; 69 blobs anteriores intactos. Standard e contrato 0.2.0 intactos. 05A especificação, 05B aulas, 05C harness/testes, 05D CI real/Codex/auditoria independente, 05E squash explícito e encerramento pós-merge. [M03](../environment-configuration/README.pt-BR.md).

## Encerramento oficial Sprint 05 / escopo Sprint 06A

Sprint 05 encerrada em 03/12/2026, 24/24 aceitos. FMA-01–15, CR-01–06, CI-04.01–04 e CI-05.01–02 encerrados (27); HOLD operacional macOS superado pela reexecução aprovada. Squash PR #6, assinatura válida, parent único, tree aprovada intacta, branch excluída, Ruleset 28407104 intacto. 30 publicados / 58 planejados, 90 arquivos de aulas, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: somente escopo aprovado: nove IDs M04 existentes, 27 futuros arquivos localizados, 270 seções, 54 grupos/108 casos principais em seis ambientes nativos. Meta 39 publicados / 49 planejados após publicação, não estado atual. Preservar 90 blobs anteriores, manifesto, contrato 0.2.0 e Standard. 18 novos métodos M04 mais um curricular estimam 126 por runner / 378 agregados; contagens reais sujeitas à implementação e revisão. 06B aulas, 06C harness/testes e PR candidato, 06D CI/Codex/auditoria independente, 06E squash autorizado separadamente e encerramento pós-merge pendentes.

[M04](../processes-permissions/README.pt-BR.md).

## Encerramento oficial Sprint 06 / escopo Sprint 07A

Sprint 06 encerrada em 04/12/2026, 24/24 aceitos. Main exata assinada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, branch feature excluída, Ruleset 28407104 intacto. CI pós-merge tentativa 1: 426/426 execuções unitárias (142 por runner; 102 M04, 93 M03), 48/48 etapas; 108 slots planejados, 106/106 nativos obrigatórios, exatamente dois slots ilustrativos Windows PowerShell 5.1 não executados (jobs B e stop-process B), 52 grupos integralmente nativos e dois mistos, zero falhas. CR-06.01 encerrado, CI-06.01–02 PASS, CI-06.03 exceção de cobertura autorizada, não defeito corrigido nem causa comprovada; M04-01–02 PASS, M04-03 PASS condicional. Os 27 findings históricos permanecem encerrados. 117 arquivos de aulas localizadas (90 blobs anteriores idênticos), 39 publicados / 49 planejados, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. [Encerramento](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoria](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A: escopo aprovado exclusivamente documental: dez IDs existentes M05, 30 futuros arquivos localizados, 300 seções obrigatórias; 49 publicados / 39 planejados e 147 arquivos de aulas são metas após publicação, não estado atual. Cinco cenários representativos em cada um dos seis ambientes nativos (30 no total); agendamento exclusivamente documental, sem tarefas persistentes. Sem cota artificial de testes unitários. Preservar segurança, findings anteriores, os 117 blobs de aulas, manifesto, Standard e 0.2.0. 07B aulas, 07C testes fixos e uma etapa CI, 07D gates reais/Codex/auditoria independente, 07E squash autorizado separadamente e encerramento pós-merge real. Sem implementação nem release na 07A. [M05](../shell-scripting-automation/README.pt-BR.md).
