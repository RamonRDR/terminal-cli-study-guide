# Projetos práticos · Sprint 09

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

09A escopo aprovado exclusivamente documental: oito projetos M07 existentes (3 Junior / 3 Mid-level / 2 Senior), 24 futuros arquivos localizados, 240 seções obrigatórias propostas. Atual 58 publicados / 30 planejados e 174 blobs de aulas; meta 66/22 e 24 arquivos de projetos somente após materialização 09B. 40 slots nativos obrigatórios planejados (Ubuntu 8, macOS 12, Windows 20), oito combinações documentais sem crédito nativo, três execuções suplementares P06 Python stdlib contadas separadamente; nenhuma execução M07 ainda. 15 tarefas, 24 critérios pendentes. Validação estrutural específica de projetos planejada na 09B sem mudar contrato/schema 0.2.0; 09C uma etapa CI adicional, sem cota artificial de testes. Preservar gates históricos, Standard, 88 IDs, 264 caminhos, 154 métodos unitários históricos por runner. 09B–09E exigem aprovações separadas.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

Sprint 08 ENCERRADA em 06/12/2026, AC-08.01–24 aceitos, 24/24. PR #9 squash assinado, parent único, tree homologada idêntica, branch feature excluída automaticamente, main protegida e Ruleset 28407104 intactos. Workflow pós-merge 47578859223 tentativa 1 SUCCESS: 462/462 execuções unitárias (154 por runner; 444 históricas + 18 M06), 54/54 etapas, 24/24 slots nativos M06 obrigatórios, 60 invocações e seis sondas. M00–M05 preservados; M04 106/106 obrigatórios de 108 planejados, dois ilustrativos PS5.1 Jobs B e Stop Process B não executados/sem crédito, equivalentes PS7 verificados; M05 30/30, agendamento documental. HOLD operacional RC08-01 superado, causa original do cancelamento macOS indeterminada; sem correção de defeito comprovada. Codex manual e automático PASS no candidato exato, zero findings/threads; auditoria independente 22/22. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) permanecem encerrados; CR-06.01 encerrado, CI-06.01–02 PASS, CI-06.03 limitação aprovada, M04-01–02 PASS, M04-03 PASS condicional. OBS-07.01 e OBS-08.01 aceitas, editoriais, pendentes de consolidação autorizada separadamente; sem edição de aulas aqui. Escritor único privado, sem atomicidade contra concorrência hostil, exclusões atime/cache e filho direto limitado não é sandbox de código hostil. 174 aulas (147 anteriores idênticas), 58 publicados/30 planejados, 88 IDs, 264 caminhos, Standard, contrato 0.2.0 intactos. 9/19 marcos encerrados.

## Escopo canônico

M07 · order 8 · prerequisite M01 · type project · status planned.

### P01 · Construtor de workspace

- ID: `m07.workspace-builder` · order 1 · foundational / junior.
- Objetivo: Construir e verificar uma estrutura descartável de diretórios
- Pré-requisitos: `m00.safe-workspace`, `m01.create-files`.
- EN / PT-BR / ES: `projects/workspace-builder/README.md` · `projects/workspace-builder/README.pt-BR.md` · `projects/workspace-builder/README.es.md`.

Criar input/, output/, logs/ e input/demo report.txt com bytes fixos; inspecionar árvore e conteúdo exatos; repetir sem sobrescrever. Rejeitar destino ocupado ou tipo incorreto, preservando conteúdo anterior.

### P02 · Relatório de inventário de arquivos

- ID: `m07.file-inventory-reporter` · order 2 · foundational / junior.
- Objetivo: Produzir inventário reproduzível de arquivos fictícios
- Pré-requisitos: `m01.listing`, `m01.search-files`.
- EN / PT-BR / ES: `projects/file-inventory-reporter/README.md` · `projects/file-inventory-reporter/README.pt-BR.md` · `projects/file-inventory-reporter/README.es.md`.

Inventariar arquivos regulares fictícios incluindo nome com espaço, caminhos relativos e tamanhos em bytes; relatar ordem/contagens estáveis sem mutar entrada. Rejeitar inventário ausente, inesperado ou incorreto contra conjunto esperado independente.

### P03 · Inspetor de ambiente

- ID: `m07.environment-inspector` · order 3 · foundational / junior.
- Objetivo: Relatar dados selecionados do ambiente sem segredos
- Pré-requisitos: `m03.environment`, `m03.environment-diagnostics`.
- EN / PT-BR / ES: `projects/environment-inspector/README.md` · `projects/environment-inspector/README.pt-BR.md` · `projects/environment-inspector/README.es.md`.

Relatar somente campos fictícios permitidos do ambiente do processo filho; distinguir ausente de presente, preservar estado pai e excluir sentinela fictícia proibida. Nunca enumerar ou registrar todo o ambiente real.

### P04 · Analisador de logs

- ID: `m07.log-analyzer` · order 4 · intermediate / mid-level.
- Objetivo: Resumir logs sintéticos e validar resultados esperados
- Pré-requisitos: `m02.filter-text`, `m02.transform-text`, `m05.logging`.
- EN / PT-BR / ES: `projects/log-analyzer/README.md` · `projects/log-analyzer/README.pt-BR.md` · `projects/log-analyzer/README.es.md`.

Resumir logs sintéticos fixos INFO=2, WARN=1, ERROR=1; verificar contagens ordenadas, entrada intacta e rejeitar registros malformados ou contagens divergentes; documentar gramática estrita, não busca por substring.

### P05 · Utilitário de backup e restauração

- ID: `m07.backup-restore-utility` · order 5 · intermediate / mid-level.
- Objetivo: Fazer backup e restaurar dados fictícios com verificações de integridade
- Pré-requisitos: `m01.copy-move`, `m05.idempotency`.
- EN / PT-BR / ES: `projects/backup-restore-utility/README.md` · `projects/backup-restore-utility/README.pt-BR.md` · `projects/backup-restore-utility/README.es.md`.

Copiar origem fictícia para destinos separados de backup e restauração; comparar inventário e bytes exatos independentemente, preservar origem, rejeitar backup corrompido antes da restauração e recusar destino ocupado; não restaurar sobre dados reais.

### P06 · Executor de aplicação local

- ID: `m07.local-application-runner` · order 6 · intermediate / mid-level.
- Objetivo: Reproduzir execução local com alternativa independente de Python
- Pré-requisitos: `m06.local-app`, `m05.error-handling`.
- EN / PT-BR / ES: `projects/local-application-runner/README.md` · `projects/local-application-runner/README.pt-BR.md` · `projects/local-application-runner/README.es.md`.

Executar aplicação finita exclusivamente em shell com entrada fictícia fixa, verificar saída real e status 0, contrastar saída intencional não zero, preservar workspace e cleanup. Variante opcional Python stdlib em cada SO produz evidência observável equivalente para Junior Python Backend; nunca exigir Python/Git na rota shell. Sem rede, portas ou serviço persistente.

### P07 · Verificação de saúde multiplataforma

- ID: `m07.cross-platform-health-check` · order 7 · advanced / senior.
- Objetivo: Comparar evidências de saúde somente leitura entre ambientes suportados
- Pré-requisitos: `m04.system-info`, `m05.portable-automation`.
- EN / PT-BR / ES: `projects/cross-platform-health-check/README.md` · `projects/cross-platform-health-check/README.pt-BR.md` · `projects/cross-platform-health-check/README.es.md`.

Coletar fatos limitados de SO/shell somente leitura, disponibilidade de ferramenta confiável e leitura fixa no workspace; comparar significado normalizado, não strings idênticas entre plataformas. Rejeitar evidência obrigatória ausente/inválida em vez de declarar saudável; sem scanner de segurança ou mutação real do sistema.

### P08 · Pipeline de automação resiliente

- ID: `m07.resilient-automation-pipeline` · order 8 · advanced / senior.
- Objetivo: Projetar fluxo local repetível com tratamento de falhas e verificação
- Pré-requisitos: `m05.portable-automation`, `m06.professional-practice`.
- EN / PT-BR / ES: `projects/resilient-automation-pipeline/README.md` · `projects/resilient-automation-pipeline/README.pt-BR.md` · `projects/resilient-automation-pipeline/README.es.md`.

Validar entrada fixa, processar, verificar saída em staging, publicar apenas resultado verificado dentro do próprio workspace, repetir sem mudanças e contrastar falha intermediária sem publicação parcial ou mudança da saída válida anterior. Documentar escritor único privado e ausência de alegação de atomicidade contra concorrência hostil.

## Estrutura e publicação

Dez seções localizadas ordenadas não vazias por arquivo; título e linha simples de idiomas antes das seções. Todos os projetos exigem fixtures fictícias, instruções, entregáveis, validação, rubrica e cleanup.

1. Objetivo
2. Pré-requisitos
3. Contexto do projeto
4. Requisitos
5. Ambiente seguro e dados fictícios
6. Etapas de implementação
7. Entregáveis
8. Validação e tratamento de falhas
9. Rubrica e limpeza
10. Navegação

09B: validate_curriculum.py hoje verifica estrutura detalhada das aulas, mas apenas texto não vazio para projetos. Adicionar validação específica de títulos de seção localizados e ordenados, título/objetivo exatos, linha de idiomas, prosa visível significativa, links de pré-requisitos, navegação exata (guia, projeto anterior/próximo publicado no M07), segurança de linhas físicas/caracteres de controle e links locais, reutilizando controles existentes sem enfraquecer aulas ou mudar schema/contrato 0.2.0. Testar idioma ausente, seção/ordem/objetivo/navegação incorretos, prosa invisível, rubrica/evidência obrigatória ausente e projetos válidos; estrutura não certifica qualidade semântica. Revisar paridade material e rubrica real manualmente. Oito arquivos por idioma devem existir antes de transições; alterar somente oito status, guia in-progress. Sem placeholders. Preservar 28 métodos curriculares existentes; ajustar somente expectativas de publicação (incluir M07, 198 entradas localizadas, próximo planejado M08), acrescentar regressões necessárias, sem cota fixa.

## Matriz funcional planejada

P = nativo obrigatório planejado; D = documental, não verificado, sem crédito nativo. Slot é um grupo projeto/ambiente com fases positivas e negativas, não contagem de invocações.

| Project | Linux Bash | macOS Bash | macOS Zsh | CMD | PS 5.1 | PS 7 |
|---|---|---|---|---|---|---|
| P01 | P | P | P | P | P | P |
| P02 | P | D | P | P | D | P |
| P03 | P | P | P | P | P | P |
| P04 | P | D | P | P | D | P |
| P05 | P | D | P | P | D | P |
| P06 | P | P | P | P | P | P |
| P07 | P | D | P | P | D | P |
| P08 | P | P | P | P | P | P |

40 slots obrigatórios planejados (8/12/20), oito combinações documentais; P01/P03/P06/P08 cobrem seis shells pois escrita/escopo/execução/propagação de falha são centrais; P02/P04/P05/P07 usam quatro shells representativos entre SO e famílias texto/objetos. Três execuções suplementares P06 Python stdlib (uma por SO) separadas, nunca incluídas nos 40 slots shell. Registrar invocações, métodos e sondas reais separadamente; 57 etapas CI projetadas após uma etapa nova por runner, não executadas. Evidência obrigatória ausente é HOLD.

## Segurança e evidências

Usar dados fictícios fixos, executáveis resolvidos confiáveis, status explícitos, limites de tempo/saída, laboratório privado descartável, identidade e tipo de arquivos/diretórios, rejeição de symlinks/junctions/reparse points e aliases inseguros, oráculos independentes Python stdlib, saídas/inventário/bytes observados exatos, sentinela externa preservada, cleanup próprio. Reutilizar controles M04/M05/M06 quando adequados, sem novos supervisores, execução arbitrária de Markdown ou código do aluno, instalações, elevação, rede, segredos reais, infraestrutura paga, serviços persistentes ou dependência Git/Python do aluno. Falhar fechado se runtime obrigatório ausente ou evidência inválida; sem skip como PASS. Evidência nativa é operação real do shell, não entregável gerado pelo harness; sintética é fixture/oráculo discriminante; documental e passos manuais sem crédito nativo. Registrar SO, shell/versão, executável resolvido, invocação fixa, status e observações sanitizadas; diferenças GNU/BSD e texto/objetos, sem inferir compatibilidade Git Bash/WSL/editor/emulador. Escopo: checkout confiável, escritor único privado, sem atomicidade concorrente hostil, atime/cache runtime excluídos, filho direto limitado não é sandbox.

## Rubricas

Cada projeto tem âncoras observáveis próprias para correção funcional 35, segurança/isolamento 25, validação/tratamento de falhas 20, reprodutibilidade 15 e documentação 5 (100 total). Crédito integral exige entregável e evidência indicados, parcial somente por verificações demonstradas, zero para evidência ausente. 80–100 aprovado, 60–79 revisão, 0–59 insuficiente; violação crítica de segurança elimina independentemente da nota. Rubrica do aluno não é aceite CI nem correção por IA. Aplicar âncoras funcionais e de qualidade dos contratos P01–P08 acima; detalhar pontuação parcial concreta na 09B.

## Plano e tarefas

- T01 · 09A: Conferir baseline e governança.
- T02 · 09A: Consolidar encerramento Sprint 08.
- T03 · 09A: Especificar M07, matriz, rubricas e aceite.
- T04 · 09B: Materializar nove arquivos Junior.
- T05 · 09B: Materializar nove arquivos Mid-level.
- T06 · 09B: Materializar seis arquivos Senior.
- T07 · 09B: Validar 24 arquivos e alterar oito status somente após materialização.
- T08 · 09C: Implementar oito cenários funcionais representativos.
- T09 · 09C: Implementar regressões discriminantes.
- T10 · 09C: Adicionar uma etapa CI e abrir PR draft.
- T11 · 09D: Conferir Quality Gates reais.
- T12 · 09D: Revisar Codex no HEAD exato e findings autorizados.
- T13 · 09D: Final Pre-Merge Audit independente.
- T14 · 09E: Squash autorizado com HEAD esperado.
- T15 · 09E: Validação pós-merge real e encerramento oficial.

09A: três novas specs M07, três roadmaps e três specs fundamentais somente (nove arquivos). 09B propostos 30 arquivos: 24 projetos canônicos, manifesto, scripts/validate_curriculum.py, tests/test_curriculum.py e três specs M07. 09C propostos sete arquivos: scripts/m07_smoke.py, tests/test_m07_smoke.py, scripts/validate.py, .github/workflows/quality.yml e três specs M07. Sem PR antes de 09C; draft, gates no HEAD exato, auditoria independente, ready/revisão automática se disparada, squash com HEAD esperado, main assinada com tree idêntica, parent único, exclusão automática da branch e logs reais pós-merge. Sem push direto main, bypass, force, release ou próxima sprint sem autorização.

## Critérios de aceite (todos pendentes)

- [ ] AC-09.01: Encerramento Sprint 08 consolidado a partir de RC08-08 e evidência verificada.
- [ ] AC-09.02: Baseline exata e governança preservadas.
- [ ] AC-09.03: Especificação, tarefas, matriz e rubricas trilíngues aprovadas.
- [ ] AC-09.04: Oito IDs canônicos M07 e distribuição 3/3/2 preservados.
- [ ] AC-09.05: 24 arquivos de projetos e 240 seções ordenadas materializados.
- [ ] AC-09.06: 174 blobs de aulas anteriores idênticos.
- [ ] AC-09.07: Paridade estrutural e semântica material EN/PT-BR/ES.
- [ ] AC-09.08: Títulos, objetivos, ordem e pré-requisitos canônicos exatos.
- [ ] AC-09.09: 88 IDs, 264 caminhos, Standard e contrato 0.2.0 preservados.
- [ ] AC-09.10: 66 publicados / 22 planejados somente após materialização.
- [ ] AC-09.11: Oito rubricas completas e validação específica de projetos.
- [ ] AC-09.12: P01 Workspace Builder slots obrigatórios e controles.
- [ ] AC-09.13: P02 File Inventory Reporter slots obrigatórios e controles.
- [ ] AC-09.14: P03 Environment Inspector slots obrigatórios e controles.
- [ ] AC-09.15: P04 Log Analyzer slots obrigatórios e controles.
- [ ] AC-09.16: P05 Backup & Restore Utility slots obrigatórios e controles.
- [ ] AC-09.17: P06 Local Application Runner, rota só shell e evidência Junior Python Backend.
- [ ] AC-09.18: P07 Cross-platform Health Check slots obrigatórios e controles.
- [ ] AC-09.19: P08 Resilient Automation Pipeline slots obrigatórios e controles.
- [ ] AC-09.20: Segurança, isolamento, oráculos independentes, negativos, repetibilidade e cleanup.
- [ ] AC-09.21: CI real nos três runners, matriz M07 obrigatória e gates anteriores preservados.
- [ ] AC-09.22: Codex no HEAD exato e Final Pre-Merge Audit independente.
- [ ] AC-09.23: Squash explicitamente autorizado e verificado.
- [ ] AC-09.24: Validação pós-merge real e encerramento oficial.

Nenhum aceite formal ou execução alegado na 09A. Observações de aulas anteriores seguem abertas para autorização separada. Preservar inventário: 36 quizzes, 12 desafios, 24 perguntas técnicas, oito projetos, três simulados (30/45/60), 75 registros de avaliação mais oito projetos, 120 operações/14 categorias.

## 09B · Evidências da implementação dos projetos

09B candidato (T04–T07): 24 blobs canônicos de projetos materializados e relidos antes das oito transições M07 planned-to-published; 240 seções localizadas ordenadas, 2076 linhas físicas sem linhas vazias finais, 189 ocorrências de links locais resolvidas, 48 ocorrências de blocos de fixtures/código idênticas por grupo de idiomas. Oito rubricas com nove âncoras explícitas de crédito parcial (20+15, 15+10, 10+10, 10+5, 5), faixas 80/60 e segurança eliminatória. Evidências positivas, negativas e de repetição fixas, status explícitos e cleanup próprio documentados; P06 inclui scripts finitos Bash/Zsh, CMD e PowerShell só shell e rota Python stdlib opcional para Junior Python Backend; repetição normal P08 evita escrita em staging. São tarefas de implementação para alunos com orientação operacional por shell, não alegação de execução dos projetos completos ou todas as variantes.

Validador estrutural específico de projetos reutiliza parser controlado das aulas com seções e tipo de diagnóstico parametrizados; comportamento das aulas mantido por transformação exata da fonte. Confere linha exata de pré-requisitos, links locais canônicos rastreados, três linhas visíveis de evidência, âncoras/pontos de rubrica ordenados, faixas e cleanup; avaliação semântica segue manual. Dois métodos curriculares novos (28 históricos mantidos, 30 curriculares no total; expectativas M07, 198 conteúdos localizados, próximo planejado M08; alvos do guia no inventário de testes e leitura UTF-8 de bytes preserva linhas físicas). Verificação Python local isolada do trecho copiado do parser (11923 caracteres, FNV-1a d8f2aa22 comparado ao remoto) com três blobs P01 exatos conferidos por Git SHA-1: seis verificações positivas LF/CRLF e 66 mutações negativas/guia ausente aprovadas. São 72 verificações estruturais direcionadas, não checkout/suíte completa, CI, execução nativa M07 ou certificação de segurança. Gates completos e dois métodos novos devem rodar em 09C/09D. 156 métodos por runner / 468 agregados projetados antes de novas adições 09C, não contagens executadas. 174 blobs de aulas intactos; candidato 66 publicados / 22 planejados, main 58/30; 88 IDs, 264 caminhos, Standard, 0.2.0 intactos. 40 slots shell obrigatórios planejados (8/12/20), oito documentais e três grupos Python suplementares P06 seguem não executados e contados separadamente. AC-09.01–24 pendentes de adjudicação formal. Limites históricos, 27 findings e OBS-07.01/OBS-08.01 preservados. Sem harness/workflow/PR, merge ou release na 09B.

## 09C · Implementação da validação nativa

09C candidato (T08–T10): harness fixo scripts.m07_smoke e testes sintéticos tests/test_m07_smoke.py adicionados. Planejados 40 slots shell nativos obrigatórios (Ubuntu 8, macOS 12, Windows 20), 170 invocações fixas de fases nativas (34/51/85) e seis sondas de versão shell (1/2/3); oito combinações documentais sem crédito nativo. Três grupos suplementares P06 Python stdlib obrigatórios separados (três invocações por SO, nove agregadas, mais três sondas Python); P06 só shell executa independentemente. Tudo planejado, não execuções verificadas. P01 create/repeat/conflict; P02 good/repeat/missing/extra/size; P03 good/repeat/missing com allowlist filho, sentinela proibida excluída e pai intacto; P04 gramática/contagem e contrastes syntax/blank/semantic; P05 copy/repeat/corrupt/occupied com contraste binário de mesmo tamanho; P06 good/repeat/bad saída/status 0/7 exatos e filho direto encerrado e coletado; P07 SO/versão/cwd/ferramenta/leitura nativos e missing; P08 publish/repeat/syntax/duplicate/semantic/fail-absent/fail-prior/conflict. P08 bytes de stage observados por leitura nativa, soma esperada independente e bytes finais exatos; falha status 7 com resultado anterior protegido, sem resíduo, repetição normal sem escrever stage. Lab herdado, runtimes confiáveis, filhos diretos limitados a 10 segundos, snapshot work e sentinela externa; subárvore privada fixa com nomes/tipos esperados explícitos, identidades retidas e verificações independentes de bytes/metadados. Caminhos desconhecidos ou substituições inseguras bloqueiam cleanup automático. Escritor único privado, sem sandbox de código/concorrência hostil; caches runtime e atime excluídos, metadados da raiz excluídos somente em criação/remoção intencional; ausência conferida CMD não atômica. Caminhos Windows P07 assumidos ASCII/UTF-8 como M06; sem log de caminhos brutos. Sete métodos sintéticos novos, 163 métodos por runner / 489 agregados projetados (154 históricos + 2 curriculares 09B + 7 M07), 57 etapas projetadas. Um grupo de idiomas e uma etapa workflow adicionados, checks anteriores intactos. Sem checkout local integral ou execução real nativa/testes na 09C: ambiente não resolveu GitHub; somente conferência estática fonte/tree. Logs reais três runners, Codex e auditoria independente exigidos na 09D; AC-09.01–24 pendentes. Preservar 198 blobs curriculares e manifesto, 27 findings históricos, exceções M04/M05 e OBS-07.01/OBS-08.01.

## RC09-02 · Correção controlada

RC09-02 correção controlada, RC09-01 7482480635: workflow 47819677348 tentativa 1 falhou nos três runners em test_env_and_application_streams (TypeError: argumento err não suportado); 486/489 unitários PASS, 462 históricos e seis curriculares 09B PASS, 18/21 M07 PASS, 24/57 etapas aprovadas, três falhas, 30 puladas, sem evidência nativa M07 dedicada. Codex P1 4825288892, resumo 7481930431, recibo 6221202360; finding pendente de validação independente. Exatamente três chamadas em scripts/m07_smoke.py (linhas originais 724, 823, 895) usam stderr em vez de err; helper histórico M05, status, streams e oráculos intactos. Preservados sete métodos M07, adicionados dois métodos sintéticos independentes para resultados negativos P06 shell em cinco labels/convenções LF-CRLF e suplemento Python com resultados de filhos simulados; sem crédito nativo. Checkout local integral indisponível (falha DNS GitHub). Verificação Python local isolada dos trechos: seis trechos conferidos com FNV-1a remoto (2c5d4b1a, 44214a2b, 1758ee51, 9605960f, 7f3b43e6, a924f4cb), dois novos métodos PASS com infraestrutura de laboratório/runtime substituída por stubs e resultados sintéticos; P03 oito positivos/32 negativos, P06 shell oito positivos/40 negativos, suplemento uma sequência positiva/cinco negativas. Restaurar err separadamente em cada uma das três chamadas reproduziu TypeError. Não equivale a suíte integral ou execução nativa. Projetados 165 métodos por runner / 495 agregados (462 históricos, seis 09B, 27 M07), 57 etapas CI; intactos 40 slots, 170 chamadas nativas, seis sondas shell, oito combinações documentais, três grupos Python/nove chamadas/três sondas. 24 critérios pendentes; exigir CI integral e Codex no HEAD exato antes de adjudicar; sem resolução de thread, merge ou release.

## RC09-03 · Correção controlada do inventário CMD

Adjudicação RC09-02 7484230442: HEAD exato 8b644f799c21c606a7dd2345e1df345bbff355c0, workflow 47824675675 tentativa 1 FAILURE apesar de 495/495 unitários, 55/57 etapas aprovadas, 39/40 slots M07 (8/12/19), 169/170 invocações nativas (34/51/84), seis sondas shell e três grupos suplementares Python separados/nove chamadas/três sondas aprovados. M00–M06 PASS; oito combinações documentais sem crédito nativo. Codex concluído no HEAD exato sem findings (7481930431/7482670799); encerramento técnico restrito CR-09.01/CI-09.01 sustentado pelos caminhos negativos P03/P06 e Python e unitários. CI-09.02 OPEN: CMD P02 extra retornou 0 em vez de 2; size não alcançado. Oráculo independente bloqueou falso sucesso. Mecanismo interno CMD não isolado: validação original misturava parsing de DIR filho, FOR/IF aninhados e EXIT /B dentro do loop. Harness fixo passa a enumerar diretamente fixture ASCII comum protegida com FOR wildcard, observar nome/tamanho por modificadores nativos, contar todas entradas e acumular flag de invalidez; só após iteração rejeita nomes/tamanhos inválidos ou contagem com exit 2. Relatório ordenado ainda deriva de DIR /B /A-D /ON nativo e tamanho observado, nunca linhas esperadas; currículo do aluno intacto. Sem garantia geral para arquivos ocultos ou concorrência hostil; preflight independente, snapshots, oráculo de saída e cleanup intactos. Um novo método sintético cobre cinco fases P02, LF/CRLF, resultados corretos e rejeição de falso sucesso/relatório/status/stream incorretos; sem crédito nativo. Cinco fases CMD dedicadas existentes são regressão nativa, incluindo extra e size. Projetados 166 métodos por runner / 498 agregados; intactos 40 slots, 170 invocações, seis sondas shell, oito combinações documentais, três grupos Python/nove chamadas/três sondas e 57 etapas. Sem checkout integral local (DNS) ou CMD nativo; somente verificação estática de fonte antes de publicar. Exigir CI e Codex novos no HEAD exato; AC-09.01–24 pendentes. Sem auditoria, merge, retirada de draft ou release autorizados.

## Soluções de referência

Depois da Sprint 09, sete projetos receberam uma pasta `solution/`: uma página por idioma e `solution.sh`, `solution.cmd` e `solution.ps1`. O P06 já mostra seus scripts na página do projeto. `tests/test_project_solutions.py` executa os arquivos publicados, à parte dos casos fixos do M07 acima, e não lhes dá crédito de slot nativo. A versão em PowerShell do P07 é só para Windows. O Zsh só roda onde está instalado, e o macOS não é verificado.
