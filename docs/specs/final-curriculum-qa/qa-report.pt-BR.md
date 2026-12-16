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

## Checkpoint 2 · continuação cumulativa

HEAD `c6e9ebc24c1d23f1f90bb188ae9ed19f5bbb71c0` · Tree `ecac376857e3bcf82f671a7ffb22e3149c4fa1d6` · Previous matrix `9960b238537da27f8f0572f1ef599b83aebed6f0` · 2026-12-12 · Gate B HOLD.

Lidos os 24 arquivos M04 antes não lidos (oito trios), totalizando 102/264 arquivos e 34/88 trios (38,64%); M00/M01/M04 com cobertura textual integral, não certificação semântica. Restam 162 arquivos/54 trios. Conferidos blob/mode baseline e anterior/índice/próximo localizados nas novas linhas; pré-requisitos correspondem ao manifesto por inspeção, e todos os destinos de links locais foram conferidos em identity, system-info, error-diagnostics e troubleshooting. Associação nativa exata por alegação permanece PENDING. Nenhum PASS semântico final; contagens de comandos, avaliações e projetos inalteradas desde checkpoint 1.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 34/88 | 102/264 | 162 |

### Novos findings (MINOR, abertos)

**QA15-004 · m04.jobs · R1/R3**

Ressalva explícita de só leitura PS5.1 na linha 25 seguida de rótulo imperativo combinado PowerShell 5.1/7 na linha 27. Prática somente PS7; PS5.1 ilustração legada sem crédito nativo. Esclarecer rótulo combinado; preservar segurança/propriedade/timeout e ressalvas CI; sem código ou promoção de cobertura.

- `modules/m04/jobs/README.md:25–27` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:25–27` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:25–27` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`

**QA15-005 · M04 · R3/R4**

Oito aulas M04 recém-lidas descrevem seis ambientes como planejados separadamente, apesar da Sprint 06 encerrada; trechos exatos permanecem corretamente didáticos. Distinguir planejamento histórico de evidência nativa obrigatória representativa concluída, mantendo duas exceções PS5.1 e sem crédito dos trechos exatos. Esclarecer linguagem temporal e linkar encerramento nos oito trios confirmados; inspecionar demais ocorrências antes de aprovar escopo consolidado; sem mudar exemplos ou status de evidência.

- `modules/m04/processes/README.md:19` · `857a241cec0476bd2a5585e82b84a3d8d4aca368`
- `modules/m04/processes/README.pt-BR.md:19` · `877042409e8333b8edfacf08401ae5f125b6942e`
- `modules/m04/processes/README.es.md:19` · `118ecccd8bd60b49b8e1ed91aca45fa8ac33e3b0`
- `modules/m04/jobs/README.md:19` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:19` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:19` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`
- `modules/m04/permissions/README.md:19` · `0ec2a24c3c97708063e742c119166bef75828bcc`
- `modules/m04/permissions/README.pt-BR.md:19` · `f777e6c30844bd9e12cd928edf3fa31645e99614`
- `modules/m04/permissions/README.es.md:19` · `77ed80c5de131b42ea1bc26d95dceabd5923596b`
- `modules/m04/identity/README.md:19` · `ce0676169a1490bd14c827d3cace4fabfab110a8`
- `modules/m04/identity/README.pt-BR.md:19` · `d9e9d1d7538ad8af5a5ea5872adb9962ae565aba`
- `modules/m04/identity/README.es.md:19` · `b5867cf62ef04ac9f8018c97ad9eda791f008c2c`
- `modules/m04/system-info/README.md:19` · `80029a9badaffc851104ae8140fe92523d177514`
- `modules/m04/system-info/README.pt-BR.md:19` · `ea2f5696cd04ad6b875f3083eea5eedb715450f8`
- `modules/m04/system-info/README.es.md:19` · `05e50fee419c89f0f0c7bfea9dc74d5fa09ec4d5`
- `modules/m04/network-diagnostics/README.md:19` · `d4e797f944b6beb146934e8aac36615ead1a32c2`
- `modules/m04/network-diagnostics/README.pt-BR.md:19` · `683f2ea69a91eb0391b08eb94df84d6a07051f8c`
- `modules/m04/network-diagnostics/README.es.md:19` · `cb0e26ebd4eb4856a86291023595d5a14a5e30c5`
- `modules/m04/error-diagnostics/README.md:19` · `e8490897acd2a91be502cf88c97e7cc1e8f77550`
- `modules/m04/error-diagnostics/README.pt-BR.md:19` · `ea44682fed89e5baf2b0d3ea52f316c777ea5cc2`
- `modules/m04/error-diagnostics/README.es.md:19` · `ed49e6da553ed42855c927668a6e5ce672c9a846`
- `modules/m04/troubleshooting/README.md:19` · `00d5c468ce59ad19352764b840bfd5a4ac03f403`
- `modules/m04/troubleshooting/README.pt-BR.md:19` · `2ab06307ad2428f790efa8c25c7d769a576b567e`
- `modules/m04/troubleshooting/README.es.md:19` · `464b00509e5a0f3670ce1efa088e993699eb2066`

Oracle / Oráculo: docs/roadmap.md:47, Sprint 06 closure 7411108247, push/main 47329622119; CI-06.03; 106/106 mandatory of 108, Jobs B and Stop Process B PS5.1 illustration only; PS7 equivalents verified (roadmap:53).

Restam todas as linhas NOT_READ da matriz e dimensões semânticas pendentes, inclusive 120/720 intenções/variantes, 75 avaliações, oito projetos; reconciliar OBS-07.01/08.01/12.01/13.01. CI-06.03 confirmada pelo roadmap linhas 47/53 como exceção autorizada, não reaberta; sem correção histórica ou novo crédito nativo. Sem mudanças curriculares, PR, merge ou reexecução. Gate B HOLD; sem autorização 15C.

## Checkpoint 3 · continuação cumulativa

HEAD `ce8efdf52c8f7be5025402f8c189019574bf7291` · Tree `db7c7dbedb82db5f8e333b5d075978485e5f64cb` · Prior matrix `2826e6248d4d7980ca5cec0c43ddfb5f24daf325` · 2026-12-12 · Gate B HOLD.

27 arquivos antes não lidos (nove trios) inspecionados, total 129/264 arquivos, 43/88 trios (48,86%); M00–M04 com cobertura textual completa, não aceite semântico final. Restam 135 arquivos / 45 trios. Todos os 264 caminhos/blob/modos curriculares coincidem com baseline assinada. Novas linhas contêm nomes de seções, notas semânticas iniciais, inspeção de navegação/pré-requisitos localizados e localizadores de grupos representativos de scripts. Conferência integral de links e associação nativa por alegação pendentes. Encerramento M02 7317290662, 42 grupos/193 comandos fixos; M03 7380125111, 42 grupos/84 comandos/6 filhos aninhados e 12 ordens FMA-15. Sem execução arbitrária ou novo crédito nativo.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 43/88 | 129/264 | 135 |

### Novos findings (MINOR, abertos)

**QA15-006 · m03.path-variable · R2/R3**

Linha 31 ES omite as duas ordens nativas de consulta por ambiente testado; EN/PT distinguem casos fixos de editor manual e caminhos exibidos. Descrição equivalente da evidência delimitada, sem crédito universal ou de trechos manuais. Alinhar somente frase ES sobre evidência com EN/PT; preservar ressalvas manuais e código.

- `modules/m03/path-variable/README.es.md:31–31` · `cbb61aa3a32a18c2a978f671a1f85f89c4d3f455`

Oracle / Oráculo: docs/specs/environment-configuration/README.md:9,52,54,78; 12 FMA-15 native lookup orders; closed Sprint05 7380125111; no reopened FMA.

**QA15-007 · m03.aliases · R1/R4**

Linha 19 exige CMD não interativo conferido como no laboratório PATH; linha 25 apresenta m03-probe.cmd isolado sem reiterar contexto de execução. Manter explícito transporte não interativo conferido já exigido no ponto de execução; sem crédito DOSKEY interativo. Esclarecer linha 25 com referência à execução não interativa conferida, mantendo guarda e intenção; três idiomas.

- `modules/m03/aliases/README.md:19–25` · `948da15aac2a922f00f815a863e964c90c85ff29`
- `modules/m03/aliases/README.pt-BR.md:19–25` · `f31a24d8d909acd69d72e09fb3096946c5a9b5c6`
- `modules/m03/aliases/README.es.md:19–25` · `31f80232df2a0372160e504f3604950f3ba82644`

Oracle / Oráculo: m03.path-variable Examples lines 27/31; docs/specs/environment-configuration/README.md:9,52 (FMA-15); no historical defect reopened.

Estado histórico não bloqueante OBS-07.01/08.01 e OBS-12.01 confirmado no roadmap, disposição de conteúdo pendente; OBS-13.01 pendente. CI-06.03 mantida como limitação autorizada. Nenhum finding histórico reaberto. Permanecem pendentes 120/720 comandos, 75 avaliações e dimensões dos oito projetos, com leituras iniciais inalteradas. Gate B HOLD; sem autorização 15C.

## Checkpoint 4 · continuação cumulativa

HEAD `53738307a0dd3cfb1965a5eda3fdbec7a80485cc` · Tree `14bdaf3edd96d7bd86f429cfaecdd5265824f30c` · Prior matrix `662313eccd1f1108016dbeacbab48da7dc67b72c` · 2026-12-12 · Gate B HOLD.

51 arquivos antes não lidos (17 trios) inspecionados; 180/264 arquivos, 60/88 trios (68,18%); M00–M06 cobertura textual completa, não aceite semântico final. Restam 84 arquivos/28 trios. Todos os 264 caminhos/blob/modos curriculares coincidem com baseline assinada. Localizadores representativos M05 S1–S5 e M06 S1–S4 registrados; 30/30, 68 invocações, seis sondas, S4 6/6; 24/24, 60 invocações, seis sondas respectivamente são históricos, não reexecutados. Agendamento documental; GUI/Git/runtimes opcionais sem promoção. Associação por alegação e links exaustivos pendentes.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 60/88 | 180/264 | 84 |

### Novo finding

**QA15-008 · MAJOR · R2/R3 · CMD status**

Exemplos CMD expandem %ERRORLEVEL% imediatamente, mas não exigem ausência da variável de ambiente homônima nem extensões habilitadas. Em filho descartável confiável que herde ERRORLEVEL, o status exibido pode não representar o comando. Estabelecer precondições do status dinâmico antes da operação observada ou usar mecanismo verificado que discrimine sucesso/falha; não exibir valores herdados anteriores. Autorização separada: esclarecer/limpar somente marcador nomeado no CMD descartável antes da operação, exigir extensões verificadas; regressão positiva/negativa focada apenas se aprovada. Conferir padrão em outros locais antes de consolidar escopo, sem reabrir finding histórico.

- `modules/m06/tool-discovery/README.md:32–34` · `21b67be3377aa8e347ec2c974f8efe4498eaa5f2`
- `modules/m06/tool-discovery/README.pt-BR.md:32–34` · `3fa8c735fb47289e418cd3a39081268591ff0ba8`
- `modules/m06/tool-discovery/README.es.md:32–34` · `db8118bff51026813c0cab249be476f458335ee3`
- `modules/m06/workspace-layout/README.md:34–36` · `50ffcca5985d7fb1b94e4f8a5dbf8e9e1664932b`
- `modules/m06/workspace-layout/README.pt-BR.md:34–36` · `f0fc8019a54785d50af6860b8522516f21c64f37`
- `modules/m06/workspace-layout/README.es.md:34–36` · `e323c49a91993519b2a941bc642d86c48bfe25a9`
- `modules/m06/reproducibility/README.md:30–30` · `7441e5e7dbce82d6fd81a738a824edf9f262e4bf`
- `modules/m06/reproducibility/README.pt-BR.md:30–30` · `52f79f6139377e786f8cfb27770059e5ea7251aa`
- `modules/m06/reproducibility/README.es.md:30–30` · `c91de366ec6b63663d263a081ff0a477f9867193`

Oracle / Oráculo: Microsoft Learn if documentation, https://learn.microsoft.com/windows-server/administration/windows-commands/if (command extensions and ERRORLEVEL shadowing); m03.environment Examples line 19 (child inherits environment); m05.error-handling Examples lines 40–42 (clears ERRORLEVEL before call). Source inspection only, no native reproduction.

OBS históricas reconciliadas, permanecem abertas para consolidação separadamente autorizada: OBS-07.01 (7416346426), cinco trios M05 confirmados com linguagem futura; OBS-08.01 (7427145409), seis trios M06, QA15-002 é subconjunto local-app; OBS-12.01 (7637830586), concordância de gênero TM07 PT-BR, registro canônico 14, projeção linha 351; OBS-13.01 (7643751257), MI-S01-R3 dois runners bem-sucedidos versus concluídos, registro canônico 2 rodada 2, três projeções linha 63. Caminhos/blobs/localizadores e escopo mínimo na matriz. Leituras direcionadas M09 não contam como integrais. Nenhum finding histórico reaberto. CI-06.03 mantida. Restam 120/720 comandos, 75 avaliações, oito projetos e dimensões semânticas pendentes; Gate B HOLD, sem 15C.

## Checkpoint 5 · continuação cumulativa

HEAD `afce7bb5f269a8acc6f958ad667943d1efc80ae3` · Tree `e488d5ca876cb315d6434056c06e97240003cf31` · Prior matrix `9fd5a015415d4f6398b5f4f1ff62203a15fde188` · 2026-12-12 · Gate B HOLD.

21 arquivos antes não lidos (sete trios) inspecionados; 201/264 arquivos, 67/88 trios (76,14%), M00–M07 cobertura textual integral. Oito projetos lidos; 240 seções, 189 ocorrências de links locais resolvidas, 24 verificações de pré-requisitos localizados, 216 itens de rubrica e 24 somas 100. Asserções representativas P01–P08 localizadas em m07_smoke.py; encerramento 7485729636/run 47843765700: 40/40 slots, 170 chamadas, seis sondas, oito combinações documentais, P06 três grupos Python/nove chamadas/três sondas separados. Sem nova execução ou certificação do aluno.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 8/8 | 24/24 | 0 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 67/88 | 201/264 | 63 |

QA15-003 consolidado nos oito projetos (linhas 23–25 de cada locale), mais P06 linha 46; mesmo MINOR, não sete novos findings. Preservar limites manuais/documentais.

QA15-008 MAJOR ampliado: exemplos de expansão percentual em M00 exit-status, M02 filter-text, M04 jobs/stop-process/error-diagnostics e variante CMD explícita M08, além dos três trios M06 anteriores (nove trios/27 arquivos). Triagem direcionada de 88 caminhos EN, linhas localizadas relevantes e registros canônicos. Orientações P06 e CJ01/CM01/TJ05 identificadas separadamente; resultado CMD compartilhado em 93 variantes é revisão de texto comum, não 93 defeitos. M05 error-handling limpa marcador; sem reprodução nativa.

- `modules/m00/exit-status/README.pt-BR.md:19–19`
- `modules/m02/filter-text/README.pt-BR.md:51–51`
- `modules/m04/jobs/README.pt-BR.md:23–23`
- `modules/m04/stop-process/README.pt-BR.md:23–23`
- `modules/m04/error-diagnostics/README.pt-BR.md:23–23`
- `command-reference/scripting-control/README.pt-BR.md:162–168`

### Novo QA15-009 MINOR

As duas variantes documentais PowerShell leem LASTEXITCODE nativo Int32, mas texto de resultado ps herdado descreve sucesso/erros de cmdlet, ErrorAction Stop e Booleano falso, não interpretação de status nativo. Intenção/explicação distinguem corretamente. Resultado específico do comando nativo fixo imediatamente anterior e código definido pelo programa; distinguir $? de cmdlet separadamente. Esclarecer resultado canônico destas duas variantes sem enfraquecer orientação geral de cmdlets nem alterar status documental. Avaliar impacto de schema/renderização antes de alteração autorizada separadamente.

`command-reference/scripting-control/README.pt-BR.md:169–181` · `a27f1c8396ded1c60337ef7e6ae19149e77f9d7f` · `curriculum/command-catalog.json /records/106/variants/4,5` · `/outcomeDescriptions/ps`.

63 arquivos/21 trios não lidos (M08 42, M09 21). Duas intenções canônicas/12 variantes lidas inicialmente, segundo bloco de três projeções direcionado; três campos de avaliações inspecionados, sem aceite integral adicional. Oito projetos com leitura/associação de fases, aceite semântico final pendente; sem associação completa por alegação nem triagem exaustiva de todos locales. Quatro OBS e CI-06.03 preservadas. Todos 264 SHA/modos curriculares coincidem com baseline. Gate B HOLD, sem 15C.

## Checkpoint 6 · confronto canônico do Command Reference

HEAD `2e10cd0367c44085e6ac91b526e568e4176688e6` · Tree `0bf570e36972dcc2dd01b21aee80cd8cc2ce55db` · Prior matrix `ddefa95e28958816c67813a0e2e60a70a664bfbf` · 2026-12-12 · Gate B HOLD.

42 projeções M08 comparadas: reconstrução e confronto integral das seções geradas Operações a partir dos campos canônicos localizados e campos de variantes, ignorando whitespace final; quatro cabeçalhos, objetivos, escopo, destinos de links locais e links vizinhos esperados conferidos. Sem divergência de operação, 453 ocorrências de links locais resolvidas. Catálogo 120 intenções, 720 variantes únicas, Evidence Map 720/720 correspondências de identidade/ambiente/sintaxe/status/crédito; 720 exemplo=sintaxe e efeito correspondentes; todas as fontes existem. Status: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Campos históricos de comando/run/job/commit/oráculo/decisão correspondem em 24/24, 20 do run 48083642831 e quatro do 48214033410. Sem releitura de logs ou execução, sem novo crédito.

| Category | Intents | Variants | Projections | Local links |
| --- | ---: | ---: | ---: | ---: |
| m08.command-discovery | 8 | 48 | 3/3 | 27 |
| m08.filesystem-navigation | 12 | 72 | 3/3 | 33 |
| m08.file-management | 10 | 60 | 3/3 | 33 |
| m08.file-search | 8 | 48 | 3/3 | 30 |
| m08.text-processing | 10 | 60 | 3/3 | 36 |
| m08.streams-pipelines | 8 | 48 | 3/3 | 33 |
| m08.environment-config | 8 | 48 | 3/3 | 36 |
| m08.process-job-control | 8 | 48 | 3/3 | 33 |
| m08.permissions-identity | 8 | 48 | 3/3 | 30 |
| m08.system-resources | 8 | 48 | 3/3 | 27 |
| m08.network | 8 | 48 | 3/3 | 27 |
| m08.archive-integrity | 8 | 48 | 3/3 | 27 |
| m08.scripting-control | 8 | 48 | 3/3 | 42 |
| m08.developer-workflows | 8 | 48 | 3/3 | 39 |
| Total | 120 | 720 | 42/42 | 453 |

QA15-008: 93 consumidores de resultado CMD compartilhado, variante explícita registro 106/3 já identificada. QA15-009: 206 consumidores de resultado PS compartilhado, variantes explícitas 106/4 e 106/5 confirmadas; nenhum total representa quantidade de defeitos. Preservar descrições corretamente delimitadas. QA15-010 e QA15-011 são MINOR de precisão condicional/documental.

### QA15-010 · MINOR · R1/R2

CMD set CLI_DEMO e set CLI_ consultam prefixos, não uma allowlist de nomes exatos. Fixture fictícia isolada identifica duas variáveis, mas não exclui explicitamente outros nomes correspondentes; read-env pede distinguir ausente de vazio sem explicitar a limitação do exercício CMD. Lacuna condicional, sem evidência de vazamento real.

Exigir conjunto fictício exclusivo de prefixos previamente verificado (ou leitura exata protegida), manter proibição de dados reais e distinguir limitação CMD ausente/vazio.

Esclarecer duas variantes CMD e precondições da fixture na fonte canônica; manter documentary/none; regenerar três projeções somente após autorização separada. Sem inspeção de ambiente real.

Oracle: Microsoft Learn set command, https://learn.microsoft.com/windows-server/administration/windows-commands/set_1 (prefix listing and set NAME= removal); M03 environment child inheritance; P03 explicit allowlist, fixed fictional fixture and CMD missing/empty distinction.

`command-reference/environment-config/README.pt-BR.md:52–58` · `0e8dfc8f0d2747155b251537dd8e922479ce5154`

`command-reference/environment-config/README.pt-BR.md:217–223`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/56/variants/3`, `/records/59/variants/3`.

### QA15-011 · MINOR · R2/R3

As seis variantes opcionais git status --short são rotuladas somente leitura, mas git status pode atualizar e gravar metadados cache do índice por padrão. Repositório descartável isolado e restrição sem rede permanecem; nenhuma mutação observada nesta auditoria.

Distinguir inspeção de working tree/conteúdo staged de refresh opcional de metadados do índice; não prometer ausência de escrita byte a byte.

Esclarecer efeito e cautela canônicos apenas desta intenção; avaliar invocação no-optional-locks separadamente se necessária, sem alegação absoluta de não escrita; preservar optional/documentary/none e regenerar projeções só com autorização.

Oracle: Git official documentation https://git-scm.com/docs/git-status (BACKGROUND REFRESH) and https://git-scm.com/docs/git (--no-optional-locks); source canonical effectCode read/sideEffects read, fixed isolated repo. No execution.

`command-reference/developer-workflows/README.pt-BR.md:184–237` · `e9b6c81716bb7f138bf3eb864cce20b3e1152abe`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/115/effectCode`, `/records/115/effect`, `/records/115/caution`, `/records/115/variants`.

Cobertura deliberadamente separada: 201/264 FULL_TEXT_READ (67 trios, M00–M07 e quiz M09 anterior); 42/264 FULL_PROJECTION_COMPARED (14 trios M08); 243/264 lidos ou comparados (81/88); 21/264 (sete trios M09) ainda sem leitura ou comparação integral. unreadFiles legado=63 significa não FULL_TEXT_READ. Equivalência exata das projeções geradas não é paridade semântica independente. Resumos canônicos revisados, sem aceite semântico final. 75 registros de avaliação, disposição final de oito projetos, aceite semântico/evidência individual e revisão semântica localizada completa pendentes. Gate B HOLD; sem 15C. Quatro OBS e CI-06.03 preservadas.

## Checkpoint 7 · confronto canônico das avaliações

HEAD `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Tree `245d7a6ebc43a9babd5d4159943f6159972034a4` · Parent `2e10cd0367c44085e6ac91b526e568e4176688e6` · Matriz anterior `fb799780d610509bc426b8af0b4ef5c79d1363dd` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid, tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 ativo, zero atores de bypass, usuário atual never, somente squash. Três especificações 15A consultadas; 264 SHA/modos curriculares continuam iguais à baseline.

Reconstrução do texto integral das 24 páginas M09 em JavaScript somente leitura a partir de manifesto, catálogos e regras inspecionadas dos renderizadores fixados; 24/24 coincidências textuais exatas (21 novas, três páginas Junior previamente lidas). 681 ocorrências de links locais nas projeções coincidentes, 173 ocorrências de fontes canônicas (61 IDs distintos), 519 destinos de fontes localizados, nenhum ausente. Propriedade/fontes/caminhos na matriz correspondem 75/75. Sem execução de validador/teste do repositório, exemplo ou execução nativa.

| Grupo | Registros | Páginas exatas | Conferências |
| --- | ---: | ---: | --- |
| Quiz | 36 | 9/9 | 12/12/12; 24 escolha, 6 Boolean, 6 texto exato; 36 respostas tipadas |
| Desafio | 12 | 3/3 | 4/4/4; 12 rubricas totalizam 100 com veto crítico; 18 slots nativos planejados, 54 documentais, zero crédito nativo |
| Técnica | 24 | 3/3 | 8/8/8; quatro âncoras C/J/V/S por item |
| Mock | 3 | 9/9 | Agendas 30/45/60 min com somas exatas, nove rodadas com quatro âncoras cada |
| Total | 75 | 24/24 | 27 técnica/mock local_only/manual/documental/não verificado/zero crédito |

Catálogos: assessment `16735c1a0665f9983ebc54307837da562033df5a`, interview `e8ad6bd834473102b46eec2039fc425a5f8e9aae`, mock `617b883336ed645dfdbaaee1564a1962e23e6ebc`. Matriz registra ponteiros JSON canônicos e blob/âncora de registro por idioma. Revisados resumos EN de enunciados/respostas/soluções e contextos de risco selecionados: status versus streams, ressalvas CMD CJ01/CM01/TJ05, PS nativo versus cmdlet, JSON/CSV tipado, oráculos independentes de bytes/digest, ciclo de vida próprio, repetição sem escrita e limites de crédito histórico. Nenhum novo finding confirmado nesta passagem delimitada; QA15-001–011 permanecem abertos (um MAJOR QA15-008, dez MINOR); contagem conversacional anterior de 11 MINOR estava incorreta, sem mudança de severidade. Quatro OBS e CI-06.03 preservadas; nenhum novo defeito de expansão direta estabelecido em M09.

Cobertura: 201/264 FULL_TEXT_READ (67 trios), 63/264 somente FULL_PROJECTION_COMPARED (21 trios), 264/264 lidos ou comparados (88/88); unreadFiles legado=63 significa não FULL_TEXT_READ. Igualdade exata de projeção gerada não equivale a paridade semântica independente. Aceite semântico final permanece zero; todos os 75 registros de avaliação, 120/720 registros de comandos, oito projetos e 88 pareceres de entradas requerem adjudicação semântica/evidência individual; sem releitura de logs históricos ou novo crédito nativo. Gate B HOLD; sem 15C.

## Checkpoint 8 · Adjudicação semântica individual das avaliações

HEAD `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Tree `bba41b2731909f69a5aa43f1c4dc82beca0b334f` · Parent `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Prior matrix `e7869345a6dd5f1b283a70ee0be020779b655f01` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0 · current user never.

75 registros canônicos individuais e nove rodadas examinados; enunciados, soluções/respostas, distratores ou rubricas/âncoras, erros e aprofundamentos EN/PT-BR/ES revisados conforme aplicável. Reutilizadas projeções exatas, propriedade e links do checkpoint7. Trechos pertinentes EN das fontes e âncora TS06, não releitura independente de todos os idiomas das fontes. Cada registro na matriz contém justificativa individual, ponteiro JSON canônico, blobs/âncoras localizados e caminhos/blobs/linhas de fontes. Pré-requisitos do proprietário e distinção dificuldade/senioridade preservados; parecer final por entrada pendente.

| Categoria | Revisados | PASS | HOLD | PENDING |
| --- | ---: | ---: | ---: | ---: |
| Quiz | 36 | 34 | 2 | 0 |
| Desafio | 12 | 10 | 0 | 2 |
| Entrevista técnica | 24 | 24 | 0 | 0 |
| Mock | 3 | 3 | 0 | 0 |
| Total | 75 | 71 | 2 | 2 |

QA15-012 MINOR: gabarito A de QJ03 está correto, mas explicação diz executável em vez de nome de comando; fonte command-anatomy:15 distingue aliases/built-ins. Canônico /records/2/explanation, quiz Junior linha 175 EN/PT-BR/ES. Manter A. QA15-013 MAJOR: QS06 alternativa C omite pedido cooperativo no ciclo supervisionado completo; enunciado ambíguo com conclusão natural finita e explicação afirma verificar fases. Fonte local-app:15,19,44,60 e contrastes TS01/MI-S01-R2. Canônico /records/29/prompt, /options/2/text, /explanation; quiz Senior linhas 90–95,185–187 EN/PT-BR/ES. Esclarecer escopo e pedido contemporâneo apenas quando exigido. Sem alegar falha em runtime. Preservados QA15-001–011, quatro OBS e CI-06.03. Totais dois MAJOR, onze MINOR.

QA15-008: CJ01 e CM01 permanecem PENDING porque orientação de ERRORLEVEL imediato não especifica mecanismo de captura e precondições. TJ05 é PASS conceitual, exige contexto correto de expansão; ressalva preservada, sem novo defeito direto de expansão percentual. Fonte histórica smoke linhas 137–150 habilita extensões, desabilita expansão atrasada e limpa ERRORLEVEL antes das operações fixas; sem reabrir evidência histórica. QA15-009: $? de cmdlet em CJ01 versus LASTEXITCODE nativo em CM01 e distinção em TJ05 corretos; finding M08 preservado. Digests fixos cat/car CS01 coincidem com constantes e assertions independentes do smoke (22–23,233–240,324–336); PASS de conteúdo, planejado/não verificado/zero crédito permanece. Nove rodadas de mock com PASS individual candidato; zero novo crédito nativo.

71 PASS candidatos de conteúdo individual da avaliação, não aceite final independente das entradas curriculares, projetos, alegações nativas ou Gate B. 2 HOLD e 2 PENDING; 88 pareceres de entradas, 120/720 registros de comandos, oito projetos e revisão independente dos idiomas das fontes/evidência por alegação continuam pendentes. 264/264 lidos ou comparados preservados, 201 FULL_TEXT_READ + 63 FULL_PROJECTION_COMPARED. Sem execução/reexecução de exemplo, validador do repositório, teste ou job histórico; sem releitura de logs históricos. Gate B HOLD; sem 15C.

## Checkpoint 9 · Adjudicação semântica de comandos, bloco 1

HEAD `335ccbac3642ae78582293d24ebde6dae51f8747` · Tree `791e103c6580a95d36ef04752faa323e4105a966` · Parent `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Prior matrix `3caba8a3c6b0fc555e7413c93e1a9370b4553156` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid; tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 active, bypass 0, current user never.

Revisadas individualmente 32/120 intenções e 192/720 variantes, command-discovery (8), filesystem-navigation (12), archive-integrity (8) e registros 56,59,106,115. Campos intenção, explicação, título, fixture, efeito e cautela EN/PT-BR/ES lidos; cada variante contém justificativa específica, ponteiro e âncora de projeção fixada. Trechos EN pertinentes e documentação oficial; outras fontes nominais herdadas, não relidas independentemente. Sem reconstrução estrutural, exemplos, validadores, execução nativa ou releitura de logs históricos.

Intents: 17 PASS / 6 HOLD / 9 PENDING. Variants: 153 PASS / 18 HOLD / 21 PENDING.

| Category | Reviewed intents | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.command-discovery | 8 | 4/1/3 | 43/1/4 |
| m08.filesystem-navigation | 12 | 10/0/2 | 65/0/7 |
| m08.environment-config | 2 | 0/2/0 | 8/4/0 |
| m08.archive-integrity | 8 | 3/1/4 | 34/4/10 |
| m08.scripting-control | 1 | 0/1/0 | 3/3/0 |
| m08.developer-workflows | 1 | 0/1/0 | 0/6/0 |

QA15-014 MINOR: doskey /macros lista todas as macros do console; shell novo sozinho não garante aliases só fictícios; exigir console isolado ou tratamento documental sem listagem. QA15-015 MINOR: termo compactado/comprimido PT-BR/ES do registro 96 contradiz quatro variantes TAR -cf sem compressão; corrigir só título/intenção/efeito localizados, sem alterar sintaxe/evidência. QA15-010 ampliado no registro 56 para distinção vazia/ausente por versão PowerShell 5.1/7, sem duplicata. QA15-008 HOLD 106/3; QA15-009 HOLD 106/4–5; QA15-011 HOLD 115 seis variantes. 93 resultados CMD/206 PS compartilhados continuam contagens de ressalva, não defeitos separados. QA15-001–013, quatro OBS e CI-06.03 preservados; totais 2 MAJOR, 13 MINOR.

24/24 variantes nativas herdadas com escopo examinado: 20 de 48083642831 e 4 de 48214033410. HOLD de tradução TAR não invalida resultado A1 histórico exato. CMD cálculo/verificação usa chamada digest compartilhada e comparação independente, não exit de divergência; PS abc/abd literal sem avaliação ausente. Preservados 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Placeholders não verificados e transições/resolução não resolvidas PENDING. Restam 88 intenções/528 variantes sem revisão individual; pareceres das avaliações e pendências projetos/entradas preservados. Gate B HOLD, sem 15C.

## Checkpoint 10 · Adjudicação semântica de comandos, bloco 2

HEAD `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Tree `2250a0b7b5ab9db5ee4b63671bf97235a15fe172` · Parent `335ccbac3642ae78582293d24ebde6dae51f8747` · Prior matrix `f551f7078fe8a12a422ff65435ad06c922431cd5` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 36/120 · 216/720 (records 20–55). Intenções: 16 PASS / 3 HOLD / 17 PENDING. Variantes: 166 PASS / 9 HOLD / 41 PENDING.

| Categoria | Examinadas | Intenções PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.file-management | 10 | 7/2/1 | 49/7/4 |
| m08.file-search | 8 | 2/1/5 | 29/2/17 |
| m08.text-processing | 10 | 5/0/5 | 55/0/5 |
| m08.streams-pipelines | 8 | 2/0/6 | 33/0/15 |

Cumulativo candidato: 68/120 · 408/720. Intenções: 33 PASS / 9 HOLD / 26 PENDING. Variantes: 319 PASS / 27 HOLD / 62 PENDING. Restantes: 52/120 · 312/720.

### Findings e disposição proposta

#### QA15-016 · MINOR · R2

Bytes fictícios anteriores sem encoding compatível e newline final explícitos; append pode juntar registro anterior. Exigir encoding compatível e arquivo vazio ou newline nativo final antes de afirmar novo registro.

Oracle: m02.redirection:15,25,29; m02.encoding:15,25; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/23` · variants 0–5.

#### QA15-017 · MINOR · R2

XCOPY /E /I omite ocultos/de sistema sem /H; árvore sem links não os exclui. Delimitar fixture a itens comuns visíveis não de sistema; comparar membros, diretórios vazios e bytes.

Oracle: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/xcopy (/h)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/25` · variants 3.

#### QA15-018 · MINOR · R2

BSD find -mtime -1 arredonda idades positivas para cima a períodos de 24 horas; arquivos recentes podem ficar fora. Especificar predicado temporal BSD e contraste controlado; sem alegar equivalência GNU/BSD.

Oracle: https://man.freebsd.org/cgi/man.cgi?apropos=0&arch=default&format=html&manpath=macOS+27.0&query=find&sektion=1 (-mtime)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/34` · variants 1–2.

2 MAJOR · 16 MINOR · 0 BLOCKER.

### Escopo e limitações

Campos canônicos EN/PT-BR/ES, 216 variantes fixas, 12 projeções fixadas e trechos direcionados de 12 aulas-fonte EN; comparação exata checkpoint6 reutilizada. PASS candidato não é homologação nativa nem aceite independente Gate B. Preservados 205 documentary e 11 unverified; sem execução, validadores, testes, releitura de logs históricos ou crédito novo. Preservados os 15 findings anteriores, quatro OBS, CI-06.03, disposições de avaliações/projetos e evidências históricas. Sem correção curricular ou 15C.

## Checkpoint 11 · Adjudicação semântica de comandos, bloco 3

HEAD `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Tree `3af018ecd23c190f8654939a521330b3c693b229` · Parent `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Prior matrix `ae564d3bc55846fe1d32426a0e8c105457bea5eb` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 30/120 · 180/720 (57,58,60–87). Intenções: 9 PASS / 3 HOLD / 18 PENDING. Variantes: 113 PASS / 11 HOLD / 56 PENDING.

| Categoria | Examinadas | Intenções PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.environment-config | 6 | 2/1/3 | 23/3/10 |
| m08.process-job-control | 8 | 0/2/6 | 12/8/28 |
| m08.permissions-identity | 8 | 6/0/2 | 44/0/4 |
| m08.system-resources | 8 | 1/0/7 | 34/0/14 |

Cumulativo candidato: 98/120 · 588/720. Intenções: 42 PASS / 12 HOLD / 44 PENDING. Variantes: 432 PASS / 38 HOLD / 118 PENDING. Restantes: 22/120 · 132/720.

### QA15-019 · MINOR · R1/R2

PATH herdado vazio cria componente de busca vazio final, contrariando exclusão do diretório atual. Exigir PATH confiável não vazio, sem entradas vazias/relativas, ou lista delimitada separadamente.

Oracle: m03.path-variable:15,19,23,25,41; https://manpages.ubuntu.com/manpages/trusty/man1/bash.1.html (PATH null component); analogous Zsh colon-list syntax.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/61` · variants 0–2.

### QA15-020 · MINOR · R1/R2

Listagem geral inclui outros processos visíveis; M04 vinculado restringe inspeção prática a shell de treino ou filho finito próprio. Redação não limita coleta. Distinguir listagem documental ou delimitar alvos próprios isolados.

Oracle: m04.processes:15,19,23,33,37,41; canonical fixed commands; no observed disclosure.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/64` · variants 0–5.

### QA15-021 · MINOR · R2/R3

Receive-Job sem Keep consome saída em cache, contrariando efeito somente leitura. Descrever consumo e retenção com Keep; preservar identidade do job concluído e limpeza.

Oracle: m04.jobs:27,31,39; https://learn.microsoft.com/en-gb/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-5.1 ; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-7.6

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/70` · variants 4–5.

2 MAJOR · 19 MINOR · 0 BLOCKER.

### Escopo e limitações

Campos canônicos EN/PT-BR/ES e 180 variantes lidos; trechos direcionados de dez aulas-fonte EN fixadas; projeções exatas e âncoras do checkpoint6 reutilizadas, sem aceite independente das fontes traduzidas. 164 documentary, 14 unverified, 2 unavailable inalterados. Ilustração histórica job-B PS5.1 preservada; 24 escopos nativos inalterados. Identidade durante ciclo de vida do PID, isolamento de perfil/histórico, timeout/limpeza, compatibilidade de runtime e unidades pendentes onde indicado. Sem execução, validador, testes, releitura de logs, crédito novo, mudanças curriculares ou 15C. Preservados os 18 findings anteriores.

## Checkpoint 12 · Adjudicação semântica de comandos, bloco 4

HEAD `0b3eb7e013ef1537b84f64b1ac033c572fbddd1c` · Tree `923cfa2e0341bfc7ea4fdfe0bce850cce8537bb5` · Parent `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Prior matrix `138b1120cd68770e74d6f6ad21a01d808d16a8f3` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 22/120 · 132/720 (88–95,104,105,107–114,116–119). Intenções: 0 PASS / 8 HOLD / 14 PENDING. Variantes: 15 PASS / 42 HOLD / 75 PENDING.

| Categoria | Examinadas | Intenções PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.network | 8 | 0/5/3 | 0/29/19 |
| m08.scripting-control | 7 | 0/1/6 | 9/6/27 |
| m08.developer-workflows | 7 | 0/2/5 | 6/7/29 |

Cumulativo candidato: 120/120 · 720/720. Intenções: 42 PASS / 20 HOLD / 58 PENDING. Variantes: 447 PASS / 80 HOLD / 193 PENDING.

### QA15-022 · MINOR · R1/R2

Inventários locais gerais são documentais, mas M08 permite inspeção local somente leitura enquanto M04 vinculado restringe estas atividades a registros fictícios e proíbe inventários reais não filtrados. Explicitar referência apenas frente a diagnóstico delimitado autorizado separadamente; sem divulgação observada.

Oracle: m04.network-diagnostics:15,21,23,25,29,37; canonical records 88–91,94.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 88–91,94 · 29 variants.

### QA15-023 · MINOR · R2/R3

Ramos de falha emitem FAILED sem reter ou propagar explicitamente status original. M05 exige preservar evidência de falha. Rotular exemplo apenas de desvio e distinguir resultado tratado de status propagado; oráculo exato se ensinar propagação.

Oracle: m05.error-handling:15,21,26–32; fixed record 110.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 110 · 6 variants.

### QA15-024 · MINOR · R1/R2

Diff desabilita diff externo/textconv mas não pager configurado; M06 desabilita pager explicitamente e fixture diz sem helpers externos. Alinhar no-pager ou configuração verificada explícita; preservar status opcional e não alegar ausência universal de escrita.

Oracle: m06.git-cli-context:19,27,36,40; https://git-scm.com/docs/git ; https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 116 · 6 variants.

### QA15-025 · MINOR · R2

CMD ver informa versão do SO Windows, não versão independente do executável do shell. Rotular metadado substituto do SO e verificar executável/versão separadamente se necessário.

Oracle: m06.reproducibility:15; m04.system-info:25; https://learn.microsoft.com/windows-server/administration/windows-commands/ver

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 119 · 1 variants.

2 MAJOR · 23 MINOR · 0 BLOCKER.

### Escopo e limitações

Campos canônicos EN/PT-BR/ES e 132 variantes lidos; trechos direcionados de 13 aulas-fonte EN fixadas; projeções exatas e âncoras checkpoint6 reutilizadas, sem aceite independente das fontes traduzidas. Preservados 119 documentary e 13 unverified, 21 findings anteriores, quatro OBS, CI-06.03 e 24 escopos nativos históricos. Sem execução, validador, testes, releitura de logs, crédito novo, mudanças curriculares ou 15C.

### Dimensões residuais antes do Gate B

88 disposições finais por entrada e oito projetos permanecem pendentes; quatro avaliações (2 HOLD, 2 PENDING); 20 HOLD e 58 PENDING intenções, 80 HOLD e 193 PENDING variantes. Todos 120/720 individualmente examinados, porém 63 páginas somente comparadas por projeção; paridade semântica, progressão de pré-requisitos, navegação/terminologia, reconciliação das fontes localizadas e evidências por alegação, e localizadores exatos e disposições propostas dos findings ainda exigem consolidação. Sem dispensa implícita de alegações materiais desconhecidas; Gate B HOLD. Revisão final independente pertence à etapa autorizada separadamente.

## Checkpoint 13 · Projetos e avaliações residuais

Disposições candidatas apenas. Ler a matriz imutável do checkpoint 12 junto ao [delta do checkpoint 13](qa-checkpoint-13.json); o delta substitui somente os estados de revisão selecionados. Confirmadas 24 correspondências caminho/blob/modo de projetos e 12 ocorrências de projeção de avaliações. Reutilizados trios lidos, projeções exatas e asserções históricas fixas; revisão pontual EN, não nova auditoria independente de idiomas.

Oito projetos: HOLD (cronologia QA15-003, já expandida a 24 páginas; P06 também captura CMD condicional QA15-008; P07 relacionado a QA15-025, sem novo contraste nativo). Quatro avaliações residuais: QJ03 HOLD QA15-012; QS06 HOLD QA15-013; CJ01 e CM01 passam de PENDING a HOLD QA15-008. Totais efetivos: projetos 0 PASS / 8 HOLD / 0 PENDING; avaliações 71 PASS / 4 HOLD / 0 PENDING. Nenhum finding novo; 2 MAJOR, 23 MINOR, 0 BLOCKER.

Gate B HOLD. Restam comandos 20 HOLD/58 PENDING, variantes 80 HOLD/193 PENDING, 88 disposições de entradas, 63 páginas somente projetadas e consolidação de findings. HOLDs dos projetos e avaliações não resolvidos. Sem execução nova, crédito nativo, alteração curricular ou 15C.

## Checkpoint 14 · Reconciliação residual M08

Ler base imutável e delta 13 com [delta do checkpoint 14](qa-checkpoint-14.json). As 78 intenções e 273 variantes residuais receberam disposição candidata. Confirmados 42 caminhos de projeções e 42 fontes vinculadas; catálogo/mapa de evidência intactos. 121 variantes PENDING passam a PASS candidato (53 limitações não executáveis explícitas e 68 ilustrações documentais), 8 a HOLD; 64 permanecem PENDING. Preservados 447 PASS anteriores de variantes e 42 PASS de intenções.

Totais efetivos: 74 PASS / 24 HOLD / 22 PENDING intenções; 568 PASS / 88 HOLD / 64 PENDING variantes. Novo QA15-026 MINOR cobre registros 0/113, 4 variantes Windows de busca (candidatos versus resolução confiável). QA15-017 vinculado a duas variantes PowerShell de cópia de árvore; QA15-001/004 a duas variantes PS5.1 de jobs. 26 findings abertos: 2 MAJOR, 24 MINOR, 0 BLOCKER. Sem mudança de crédito nativo.

Gate B HOLD. PENDING restantes exigem oráculos pontuais de fontes/fixtures/status, especialmente visibilidade, semântica CMD, metadados de plataforma, limites resolver/loopback, argumentos/loops/predicados e layout. Restam 88 disposições de entradas, 63 páginas somente projetadas, oito projetos HOLD, quatro avaliações HOLD, consolidação e revisão independente. Sem correções ou workflows.

## Checkpoint 14B · Disposições candidatas residuais finais M08

22 intenções PENDING mais três intenções HOLD com variantes residuais, todas as 64 variantes adjudicadas: 27 PASS candidato e 37 HOLD; 0 PENDING. M08 efetivo: 83 PASS / 37 HOLD / 0 PENDING intenções e 595 PASS / 125 HOLD / 0 PENDING variantes. Todas as variantes anteriormente adjudicadas preservadas.

Ler base, deltas 13 e 14, depois [14B](qa-checkpoint-14b.json). QA15-027 visibilidade/membros de busca, QA15-028 expansão de variável herdada CMD, QA15-029 ressalva OSVersion legado, QA15-030 efeito de variável de loop na sessão; todos MINOR. Ampliados QA15-019 PATH Windows, QA15-014 histórico DOSKEY e QA15-022 limite offline/live. 30 findings abertos: 2 MAJOR, 28 MINOR, 0 BLOCKER. Documentação Microsoft e trechos de fontes fixadas distinguem exemplos documentais de evidência nativa.

Gate B HOLD. Sem execução ou crédito novo. Restam disposições finais de entradas, paridade de idiomas das fontes, navegação, pré-requisitos, consolidação dos findings e revisão independente; HOLD de projetos/avaliações intactos. Sem correções ou workflows.


## Checkpoint 15 · Adjudicação parcial de entradas e reconciliação da matriz

Source `5ace4f89db5952ff89f9d6bae3508cce14169f6e` · tree `77735cfa0a14aec8665b0fff20b2276899a3653f` · [qa-checkpoint-15.json](qa-checkpoint-15.json).

Matriz imutável e suplementos 13/14/14B reconciliados por ID; 264/264 correspondências de caminho/blob/modo nas trees atual e baseline assinada; 10 módulos, 88 entradas, 11 relações de módulos e 87 de entradas confrontadas nominalmente com o manifesto fixado. Seis blobs originais e Ruleset 28407104 preservados. Estados efetivos: intenções 83 PASS/37 HOLD; variantes 595 PASS/125 HOLD; avaliações 71 PASS/4 HOLD; projetos 8 HOLD. Classificações originais: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Zero crédito novo.

Revisão integral localizada de m00.terminal-concepts (PASS candidato) e m09.quiz-junior (HOLD QA15-012, dimensões das fontes referenciadas pendentes); seis páginas, 72 ocorrências de links locais, nenhum destino ausente. Fontes representativas M00 e encerramento anterior distinguidos dos exemplos literais; sem releitura de logs. Três páginas Junior antes comparadas por projeção lidas; restam 60. Entradas candidatas 1 PASS/1 HOLD/86 PENDING. Os 30 findings originais indexados com registros e proveniência (2 MAJOR, 28 MINOR, 0 BLOCKER); consolidação final de escopo exato/dependências pendente; nenhum finding novo ou waiver. Três especificações lidas; títulos e seções residuais dos relatórios inspecionados, sem aceite integral independente dos relatórios.

Gate B HOLD. Restam 86 disposições, 60 páginas de projeção, revisão residual de alegações/fontes, grafo semântico/navegação, consolidação exata de findings e dimensões pendentes. Preservar HOLD anteriores, ressalvas e 15D independente. Sem alterações curriculares, execução, CI, PR ou 15C.

## Checkpoint 15B residual — candidato parcial (2026-12-15)

Origem `68745c86609e5c208b3ee8e3391a57803392491d`, tree `968bc5f536b0dd97dba99d759aa95393a4168bd9`; checkpoint 15 imutável. Gate B **HOLD**. 264 caminhos/blobs/modos reconciliados; 11 relações de módulos, 87 de entradas e estados anteriores preservados. Entradas: 7 PASS, 39 HOLD, 42 PENDING. Locales: 21/117/126. M00: seis novos PASS documentais candidatos e status de saída HOLD QA15-008; 141 ocorrências adicionais de links locais, zero destinos ausentes. M08: 42 revisões de prosa localizada distinta com projeções exatas anteriores, não leituras integrais independentes. M09: 15 páginas de projeção lidas integralmente e seis examinadas por seções; quiz Junior anterior já era FULL_TEXT_READ, portanto das 63 projeções históricas restam 48 leituras integrais independentes, sem contar aquele trio como projeção. 30 findings anteriores normalizados com localizadores fixados; extensão QA15-015 na terminologia da categoria; novo QA15-031 MINOR na resposta-modelo localizada do simulado (total 2 MAJOR, 29 MINOR). Cronologia OBS-07.01/08.01 reconfirmada sem reabertura. Alegações por fonte/idioma, pré-requisitos semânticos, âncoras, leituras restantes e escopo mínimo de correção pendentes. Zero crédito nativo novo, sem testes ou alterações curriculares. Consulte `qa-checkpoint-15b.json`.

Esclarecimento de localizador histórico: oráculo M05 loops de QA15-030 continha referência de blob malformada de 36 caracteres. Caminho fixado e texto nas linhas 15, 19, 21, 54, 58 conferidos; blob correto `74374a91f6a8ea6ac998ccad77bbb11be11c174d`. Ledger original preservado; sem divergência curricular ou novo finding curricular.

## Checkpoint 15C residual (Sprint 15B) - 2026-12-15

HEAD fonte `82eef19e73a5a8527aff58ad5b04704f77b071a2`, tree `8b99cad972ab335518c5cf118de955e4bd280df7`; checkpoint 15B imutável. 34 aulas antes PENDING agora PASS candidato pela reutilização da leitura trilíngue integral fixada, revisão direcionada em EN, links localizados e delimitação das evidências representativas/documentais. Acumulado: 41 PASS candidatos, 39 HOLD, 8 PENDING; 123/117/24 disposições por idioma. 2184 ocorrências acumuladas de links locais; zero ausentes no escopo examinado. Todas as 48 projeções residuais recuperadas e confrontadas, mas leitura semântica integral independente ainda pendente (48); nenhum novo crédito de leitura integral independente. Cruzamento de identidades fonte/idioma: 120 intenções, 720 variantes, 75 avaliações, nove rodadas de simulados e 87 relações de pré-requisitos. 31 escopos candidatos de findings indexados, consolidação final pendente; preservados 2 MAJOR e 29 MINOR, extensão QA15-015, QA15-031 e localizador esclarecido QA15-030. Registros anteriores, HOLD dos projetos, OBS/CI históricos e zero crédito nativo novo preservados. Gate B HOLD; sem candidato separado de aceite ou autorização da Sprint 15C de correções. Revisão independente da Sprint 15D preservada.

## Checkpoint 15D residual (Sprint 15B, não Sprint 15D independente)

Disposição candidata parcial: quatro categorias M08 (navegação no sistema de arquivos, processamento de texto, fluxos/pipelines e permissões/identidade) e Quiz Mid-level PASS; simulado Senior HOLD por extensão candidata de QA15-031 (terminologia do código de saída versus status do payload tipado); simulado Junior e perguntas técnicas permanecem PENDING. Acumulado: 46 PASS candidatos, 40 HOLD, 2 PENDING (138/120/6 idiomas). Das 48 projeções residuais, 12 tiveram revisão de conteúdo integral, sendo uma leitura bruta integral independente estrita e 11 apresentações indexadas sem perda; 47 ainda requerem leitura bruta integral independente estrita, incluindo 36 ainda sem revisão de conteúdo integral. Nove releituras brutas M09 já creditadas não acrescentam crédito residual. Reconciliação direcionada das fontes nos três idiomas para quatro categorias e 12 questões Mid-level registrada; revisão global por alegação, pré-requisitos semânticos e âncoras incompleta. Preservados os 31 findings (2 MAJOR, 29 MINOR), escopos QA15-015/030/031 e OBS/CI; consolidação final não concluída. Linguagem de planejamento em M05 script-basics é observação não adjudicada. Disposições de registros, 264 correspondências caminho/blob/modo curriculares, 88 trios, 120 intenções, 720 variantes, 75 avaliações, oito projetos, 2184 ocorrências anteriores de links locais e 87/11 relações nominais preservados. Zero crédito nativo novo; sem alterações curriculares, testes, acionamento de CI, PR, merge, repin, release ou integração. Gate B HOLD; sem candidato de aceite ou início das Sprints 15C, 15D independente ou 15E.

[Evidence supplement](qa-checkpoint-15d.json).

## Checkpoint 15E residual (Sprint 15B, não Sprint 15E de encerramento)

Adjudicação candidata das 88/88 entradas: simulado Junior PASS após confronto direcionado das fontes das três rodadas nos três idiomas; Perguntas Técnicas HOLD (24 questões lidas nos três idiomas, rótulo de referência derivado do QA15-015 e revisão por alegação incompleta). Acumulado 47 PASS candidatos, 41 HOLD, 0 PENDING (141/123/0 por idioma). Nove novas leituras brutas integrais independentes (Perguntas Técnicas, Rede, Arquivos e Integridade, três idiomas); restam 38, sendo 27 ainda sem revisão integral e 11 indexadas anteriormente, sem dupla contagem. Trio Junior relido sem novo crédito. Preservados 31 findings (2 MAJOR, 29 MINOR); identidades dos localizadores efetivos e JSON pointers revalidados mecanicamente, não consolidação semântica final. Preservados/reconferidos QA15-015 terminologia/rótulo derivado, QA15-022 privacidade, QA15-030 localizador corrigido e extensão candidata QA15-031 Senior. Script-basics L19 já corresponde à OBS-07.01 histórica não bloqueante (PR #8 comentário 7416346426; encerramento 7418108931), sem duplicação. Reconciliação global de alegações/fontes, relações/âncoras e consolidação final dos findings incompletas; zero crédito nativo novo. Disposições de registros, contagens e evidências anteriores preservadas. Gate B HOLD, sem candidato de aceite ou início de sprint posterior.

[Evidence supplement](qa-checkpoint-15e.json).

## Execução por escopo PE-01: cobertura integral de leitura bruta

Concluídas as 38 leituras brutas independentes residuais (27 sem revisão integral anterior e 11 indexadas anteriormente), totalizando 264/264 arquivos e 88/88 trios na dimensão de leitura estrita, sem dupla contagem. Mantidas as 88 disposições candidatas (47 PASS/41 HOLD), 120 intenções, 720 variantes, 75 avaliações e oito projetos. Os 31 findings permanecem abertos (2 MAJOR, 29 MINOR). QA15-015 também afeta o rótulo derivado da referência de arquivos em CS01 (PT/ES linha 327); sem novo finding ou crédito nativo. A reconciliação global de alegações/fontes por idioma, pré-requisitos semânticos, âncoras e consolidação final dos escopos não está certificada. Gate B HOLD; sem candidato de aceite ou Sprint 15C. [Evidência consolidada da execução por escopo](qa-scope-execution.json).

## PE-01 · Consolidação candidata cumulativa T07–T10

Reutilizadas as 264/264 leituras integrais independentes e 88/88 trios por identidade imutável, sem novo crédito de leitura. A reconciliação canônica/de fontes registra 120 intenções (83 PASS/37 HOLD), 720 variantes (595/125), 75 avaliações (71/4), nove rodadas e oito projetos HOLD; mantidas as disposições candidatas de 47 entradas PASS/41 HOLD. As 87 relações de entradas e 11 de módulos possuem justificativas de progressão e evidência localizada exata de pré-requisitos. Status históricos preservados: 643 documentais, 51 não verificados, 2 indisponíveis, 24 nativos verificados; zero crédito nativo novo.

Extração de navegação em 15 lotes limitados: 264 páginas, 2.862 ocorrências de links locais, 792 links de idioma, 261 links localizados de pré-requisitos, 264 links para o guia, 462 de 468 links vizinhos esperados; zero destinos locais existentes quebrados ou destinos em idioma incorreto. Não há hyperlinks locais com fragmentos nas páginas examinadas. Cabeçalhos de registros: 360 operações, 216 avaliações não simuladas, 27 rodadas de simulados; nove associações página/registro-pai de simulados, não âncoras GitHub. QA15-032 registra seis links de avanço ausentes em duas transições M09 nos três idiomas. QA15-033 registra estado planejado desatualizado de M05–M09 e ausência de entradas de módulos nos três índices, apesar das 88 entradas publicadas no manifesto. v1.0.0 permanece meta de release.

Preservados os 31 IDs originais; adicionados QA15-032 (MINOR) e QA15-033 (MAJOR): 33 IDs rastreados, 3 MAJOR, 30 MINOR, 0 BLOCKER. QA15-002 vinculado à OBS-08.01 histórica, não contado como novo defeito independente; QA15-005 inclui nove trios M04, QA15-015 inclui oito ocorrências derivadas de rótulo de arquivos PT/ES em QS07, QS11, CS01 e TS02, e QA15-031 preserva ambos os escopos Mid/Senior R1. Texto PT de CM02 é consistente com A seguido de B no contexto; sem novo finding. Preservadas 75 páginas de localizadores direcionados e 167/167 verificações herdadas de JSON pointers. Nenhuma correção executada; escopos mínimos são propostas para autorização separada.

**Disposição: consolidação candidata T07–T10 entregue; Gate B HOLD.** Raciocínio semântico candidato individual acumulado, leituras localizadas e vínculos exatos de fontes não equivalem a uma nova certificação independente por alegação/idioma. Permanecem abertos QA15-008, QA15-013 e QA15-033 MAJOR. Sem aceite final de AC, alteração curricular/código/catálogo/renderizador, testes, acionamento de CI, PR, merge, repin, release, integração ou início de sprint posterior.

- [Ledger de navegação](qa-navigation-ledger.json)
- [Findings consolidados](qa-findings-consolidated.json)
- [Reconciliação semântica cumulativa](qa-semantic-reconciliation.json)
- [Registro de consolidação candidata](qa-final-consolidation.json)
