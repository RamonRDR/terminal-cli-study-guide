# Sprint 15B · Checkpoint parcial 1 de QA semântico

[English](qa-report.md) · [Português](qa-report.pt-BR.md) · [Español](qa-report.es.md) · [QA ledger](qa-matrix.json) · [Specification](README.pt-BR.md)

Audit HEAD `37e943ed0fa999314226dd96e5cf208bfa52df61` · Tree `672a115c9a9e899091d707ecc9c1c883913d069a` · Signed main `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 active / zero bypass. 2026-12-12. Gate B HOLD.

## Cobertura

Checkpoint parcial, NÃO aprovação do Gate B. Textos integrais de 78/264 arquivos (26/88 trios, 29,55%) inspecionados nesta rodada; 186 arquivos/62 trios não lidos. Nenhum PASS semântico final atribuído, pois reconciliação de fontes/compatibilidade por alegação ainda incompleta. M00/M01 cobertura textual completa, não certificação final. Inventariados 88/264 registros caminho/blob/modo, 120/720 comandos/variantes, 75 avaliações, oito projetos, 11/87 relações ordenadas. Doze quizzes Junior, enunciados/gabaritos/explicações nos três idiomas e respostas tipadas conferidas (B,D,A,C,D,B,A,C,false,true,7,command -v printf); algumas páginas-fonte pendentes. Uma intenção/seis variantes e registro CJ01 inspecionados no catálogo separadamente, projeções pendentes. Sem auditoria completa das páginas M08 ou demais avaliações. Três observações menores, nenhum major/blocker estabelecido no recorte lido; restante desconhecido é HOLD, não auditoria limpa.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 1/9 | 3/27 | 24 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 26/88 | 78/264 | 186 |

## Findings iniciais

### QA15-001 · MINOR · m04.stop-process

Seção: Exemplos; EN/PT-BR/ES. Observado: Rótulo prática de job próprio PowerShell 5.1/7 vem após instrução explícita de somente ler em 5.1. Esperado: Prática PS7 inequívoca; 5.1 somente ilustração. Oráculo: docs/roadmap.md Sprint 06 closure; CI-06.03; 106/106 required of 108; two PS5.1 illustrations. Proposta mínima: Alinhar rótulo à ressalva existente; sem mudar código/crédito.

- `modules/m04/stop-process/README.md` · `e832e60c45eca8fc99c4680cdd8706afb7e09408`
- `modules/m04/stop-process/README.pt-BR.md` · `743b9dbbf9c82ad983f49bce4c8c041e1b10ed2f`
- `modules/m04/stop-process/README.es.md` · `5418df10c7924c4f9d9eb504e8fac17b48300b66`

Status: OPEN_PENDING_DISPOSITION.

### QA15-002 · MINOR · m06.local-app

Seção: Resultados esperados / Atividade guiada; EN/PT-BR/ES. Observado: S3 descrito como futuro/planejado apesar da Sprint 08 encerrada. Esperado: Separar exemplo do aluno de harness S3 representativo já homologado, sem alegar execução dos trechos. Oráculo: docs/roadmap.md Sprint 08 closure; PR #9; push/main 47578859223; 24/24 M06 slots; docs/specs/developer-tools-professional-cli/README.md S3. Proposta mínima: Atualizar apenas linguagem temporal e referência de evidência; reconciliar OBS-08.01 na revisão consolidada; sem reabrir finding histórico.

- `modules/m06/local-app/README.md` · `93b8a29d71c7055d8bb51bbc25fdc090d0fbae8a`
- `modules/m06/local-app/README.pt-BR.md` · `c210426119b5d01927d6fe710e394a884810349a`
- `modules/m06/local-app/README.es.md` · `b43f70c06b93dc37faee7de517381c8c161324b3`

Status: OPEN_PENDING_DISPOSITION.

### QA15-003 · MINOR · m07.backup-restore-utility

Seção: Requisitos; EN/PT-BR/ES. Observado: Linguagem de planejamento 09B/evidência futura 09C permanece; quatro slots nativos P05 rotulados planejados. Esperado: Separar planejamento histórico de CI representativo homologado; manter prática manual e duas combinações documentais. Oráculo: docs/specs/practical-projects/README.md P05; Sprint 09 closure 7485729636; workflow 47843765700; 40/40 required native project slots. Proposta mínima: Esclarecer tempo/estado e referenciar evidência; não promover exemplos manuais/documentais. Auditar demais projetos antes de consolidar escopo.

- `projects/backup-restore-utility/README.md` · `090b4589a3b10cc7ae9643f110c0ff0149a88b9d`
- `projects/backup-restore-utility/README.pt-BR.md` · `e44205f8b68b01643e5d779c4da67f76217b1104`
- `projects/backup-restore-utility/README.es.md` · `0cda4a0a072aec8ddd1c9ffac0072bd393320131`

Status: OPEN_PENDING_DISPOSITION.

## Evidência reutilizada (não reexecutada)

Sprint14 closure 7658837715, FMA R4 7658487704, RC14-07 7657727106, push/main 49017621626 attempt 1 SUCCESS, jobs 150771381315/150771381034/150771381374, 840/840 and 63/63; 264 curricular SHA/mode, 11 blobs, five pairs, 36 historical scripts/tests; reference pin 432/128/6083711, exact projections, A-B-A, independent reader, 390 schema-only, 27 contextual/51 prior/27 title/36 nested/45 entity negatives, 48 nested extractions, 36 targets/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help; M09 18/48/18/6/6, M08 12/52, 800 PS, 38 Desktop, 4 processes/8 expressions; seven resolved threads. OBS-07.01/08.01/12.01/13.01; CI-06.03; two PS5.1 illustrations; CMD ver/file metadata; scheduling documentary; no WSL/Git Bash/emulator credit; local_only/manual/documentary/unverified, single writer, atime/cache exclusion, synthetic rollback, cooperative deadline, bounded reference grammar.

## Pendências e fronteira de autorização

Concluir 62 trios restantes na 15B, priorizando R1, mapear todas alegações a evidência exata ou estado documental; reconciliar 120/720 e 75 registros com projeções localizadas e IDs fonte, adjudicar OBS anteriores sem reabrir findings fechados. Atualizar matriz cumulativamente, preservar observações e atribuir IDs estáveis a novos findings. Sem 15C até cobertura completa e disposição consolidada aprovada. Sem execução arbitrária ou repetir CI. Sem mudanças curriculares, lock, scripts, specs, roadmap ou externas neste checkpoint. Revisão parcial do assistente, não aceite humano independente.
