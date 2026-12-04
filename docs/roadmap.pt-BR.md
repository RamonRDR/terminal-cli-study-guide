# Roadmap v1.0.0

[English](roadmap.md) · [Português](roadmap.pt-BR.md) · [Español](roadmap.es.md)

- 00 · Descoberta e planejamento: aprovada
- 01 · Fundação e governança: encerrada
- 02 · Primeiros passos: encerrada
- 03 · Arquivos e navegação: encerrada
- 04 · Pipelines e texto: encerrada
- 05 · Ambiente e configuração: encerrada
- 06 · Processos e permissões: planejada
- 07 · Scripts e automação: planejada
- 08 · CLI profissional: planejada
- 09 · Projetos práticos: planejada
- 10 · Referência de comandos: planejada
- 11 · Quizzes e desafios: planejada
- 12 · Entrevistas técnicas: planejada
- 13 · Simulados: planejada
- 14 · Fundação Learning Hub: planejada
- 15 · QA curricular final: planejada
- 16 · Identidade visual: planejada
- 17 · README e apresentação: planejada
- 18 · Release final v1.0.0: planejada

Integração após release exige aprovação separada.

Sprint 01 e 01D encerradas, 24/24 aceitos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Sprint 02 encerrada, 24/24 aceitos. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprovada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Três runners pós-merge aprovados, 108 execuções de testes unitários, 54 fixtures negativas, 1440 mutações FMA-05, 468 subcasos negativos e 54 positivos FMA-07, seis smoke tests de shell e 17 casos fixos M00. Contagens de subcasos derivadas do código e métodos agregados aprovados. FMA-01–07 e CR-01–02 encerrados. [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

[Especificação Sprint 03](specs/filesystem-navigation/README.pt-BR.md).

Sprint 03 encerrada, 24/24 aceitos; 171 execuções unitárias, 48 casos M01, 39 steps, FMA-01–09 e CR-01–02 encerrados. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

[Especificação Sprint 04](specs/pipelines-redirection-text/README.pt-BR.md).

Sprint 04 encerrada, 24/24 aceitos. FMA-01–12, CR-01–04 e CI-04.01–04 encerrados. CI pós-merge: 225 execuções unitárias, 42 grupos M02, 193 comandos fixos, 42 steps; zero erros. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

[Sprint 05 · Variáveis de ambiente](specs/environment-configuration/README.pt-BR.md).

Sprint 05 encerrada em 03/12/2026, 24/24 aceitos. FMA-01–15, CR-01–06, CI-04.01–04 e CI-05.01–02 encerrados (27); HOLD operacional macOS superado pela reexecução aprovada. Squash PR #6, assinatura válida, parent único, tree aprovada intacta, branch excluída, Ruleset 28407104 intacto. 30 publicados / 58 planejados, 90 arquivos de aulas, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: somente escopo aprovado: nove IDs M04 existentes, 27 futuros arquivos localizados, 270 seções, 54 grupos/108 casos principais em seis ambientes nativos. Meta 39 publicados / 49 planejados após publicação, não estado atual. Preservar 90 blobs anteriores, manifesto, contrato 0.2.0 e Standard. 18 novos métodos M04 mais um curricular estimam 126 por runner / 378 agregados; contagens reais sujeitas à implementação e revisão. 06B aulas, 06C harness/testes e PR candidato, 06D CI/Codex/auditoria independente, 06E squash autorizado separadamente e encerramento pós-merge pendentes. [M04](specs/processes-permissions/README.pt-BR.md).
