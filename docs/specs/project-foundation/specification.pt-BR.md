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

## Encerramento oficial Sprint 07 / escopo Sprint 08A

Sprint 07 ENCERRADA em 04/12/2026, 24/24 aceitos. Main assinada, parent único, squash PR #8, feature excluída, main protegida, Ruleset 28407104 intacto. Pós-merge tentativa 1: 51/51 etapas, 444/444 execuções unitárias (148 por runner, 426 históricas + 18 M05), 30/30 nativos M05, 68 invocações, seis sondas separadas, S4 6/6. M00–M04 preservados; M04 106/106 nativos obrigatórios de 108 planejados, 52 grupos completos e dois mistos; PS5.1 Jobs B e Stop Process B somente ilustrativos, não executados/sem crédito, equivalentes PS7 verificados. Zero falhas obrigatórias/HOLD. CR-06.01 encerrado; CI-06.01–02 PASS; CI-06.03 limitação de cobertura aprovada, não defeito corrigido/causa comprovada; M04-01–02 PASS, M04-03 PASS condicional. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) permanecem encerrados, sem nova auditoria forense. OBS-07.01 aceita como observação editorial não bloqueante; futuras edições de aulas autorizadas separadamente. Agendamento somente documental; CMD em workspace privado com único escritor, sem atomicidade contra concorrência hostil, atime/cache runtime excluídos, filho direto limitado não é sandbox de código hostil.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A escopo aprovado exclusivamente documental: M06 intermediário / Mid-level, pré-requisito M05. Nove IDs canônicos existentes, 27 futuros arquivos localizados, 270 seções ordenadas. Preservar 147 blobs anteriores de aulas, 49 publicados / 39 planejados, 88 IDs, 264 caminhos, Standard, contrato 0.2.0. Metas somente após 08B: 58 publicados / 30 planejados, 174 arquivos de aulas. S1–S4: 24 slots planejados obrigatórios (Ubuntu 4, macOS 8, Windows 12), não executados. S3 ciclo supervisionado pelo harness com verificação nativa do shell; S4 transporte textual nativo, tratamento estruturado PowerShell e oráculo independente Python stdlib. Ferramentas opcionais documentais/manuais; Python/Git opcionais para alunos; sem novas instalações. Preservar 148 métodos unitários históricos por runner e gates anteriores. 08B–08E pendentes de aprovações separadas.

[M06](../developer-tools-professional-cli/README.pt-BR.md).

## Encerramento oficial Sprint 08 / escopo Sprint 09A

Sprint 08 ENCERRADA em 06/12/2026, AC-08.01–24 aceitos, 24/24. PR #9 squash assinado, parent único, tree homologada idêntica, branch feature excluída automaticamente, main protegida e Ruleset 28407104 intactos. Workflow pós-merge 47578859223 tentativa 1 SUCCESS: 462/462 execuções unitárias (154 por runner; 444 históricas + 18 M06), 54/54 etapas, 24/24 slots nativos M06 obrigatórios, 60 invocações e seis sondas. M00–M05 preservados; M04 106/106 obrigatórios de 108 planejados, dois ilustrativos PS5.1 Jobs B e Stop Process B não executados/sem crédito, equivalentes PS7 verificados; M05 30/30, agendamento documental. HOLD operacional RC08-01 superado, causa original do cancelamento macOS indeterminada; sem correção de defeito comprovada. Codex manual e automático PASS no candidato exato, zero findings/threads; auditoria independente 22/22. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) permanecem encerrados; CR-06.01 encerrado, CI-06.01–02 PASS, CI-06.03 limitação aprovada, M04-01–02 PASS, M04-03 PASS condicional. OBS-07.01 e OBS-08.01 aceitas, editoriais, pendentes de consolidação autorizada separadamente; sem edição de aulas aqui. Escritor único privado, sem atomicidade contra concorrência hostil, exclusões atime/cache e filho direto limitado não é sandbox de código hostil. 174 aulas (147 anteriores idênticas), 58 publicados/30 planejados, 88 IDs, 264 caminhos, Standard, contrato 0.2.0 intactos. 9/19 marcos encerrados.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

09A escopo aprovado exclusivamente documental: oito projetos M07 existentes (3 Junior / 3 Mid-level / 2 Senior), 24 futuros arquivos localizados, 240 seções obrigatórias propostas. Atual 58 publicados / 30 planejados e 174 blobs de aulas; meta 66/22 e 24 arquivos de projetos somente após materialização 09B. 40 slots nativos obrigatórios planejados (Ubuntu 8, macOS 12, Windows 20), oito combinações documentais sem crédito nativo, três execuções suplementares P06 Python stdlib contadas separadamente; nenhuma execução M07 ainda. 15 tarefas, 24 critérios pendentes. Validação estrutural específica de projetos planejada na 09B sem mudar contrato/schema 0.2.0; 09C uma etapa CI adicional, sem cota artificial de testes. Preservar gates históricos, Standard, 88 IDs, 264 caminhos, 154 métodos unitários históricos por runner. 09B–09E exigem aprovações separadas.

[M07](../practical-projects/README.pt-BR.md).

## Sprint 09 · CLOSED / Sprint 10A

Sprint 09 CLOSED em 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 squash assinado, parent único, tree aprovada idêntica, branch excluída automaticamente, main protegida e Ruleset 28407104 intacto. CI real pós-merge tentativa 1 SUCCESS: 498/498 unitários (166 por runner), 57/57 etapas, 40/40 slots nativos M07, 170 chamadas, seis sondas shell, 40 registros de evidência; oito combinações documentais sem crédito nativo; três grupos Python separados/nove chamadas/três sondas. M00–M06 preservados, M04 106/106 de 108 planejados com dois PS5.1 ilustrativos, M05 30/30 agendamento documental, M06 24/24. 174 aulas anteriores mais 24 arquivos localizados M07/240 seções = 198, 66 publicados/22 planejados, 88 IDs/264 caminhos, Standard 0.2.0. 27 findings históricos CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; causa interna CMD não isolada; OBS-07.01/OBS-08.01 OPEN não bloqueantes. Todas ressalvas anteriores preservadas; sem revisão de segurança Codex separada. 10/19 marcos aceitos (incluindo discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A só planejamento: 14 categorias M08 existentes/120 IDs de intenção propostos, 42 futuros arquivos localizados, catálogo/schema canônicos independentes, 720 classificações de compatibilidade planejadas, 12 slots nativos complementares propostos compactação/hash (2/4/6). 80 publicados/8 planejados e 240 arquivos curriculares localizados são metas só após 10B; sem materialização M08, código ou CI na 10A. 24 critérios pendentes. 10B–10E com autorizações separadas.

[M08](../command-reference/README.pt-BR.md).
