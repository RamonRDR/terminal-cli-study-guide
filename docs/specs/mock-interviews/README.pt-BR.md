# Sprint 13A: Especificação de Mock Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Escopo e baseline

13A é somente especificação: nenhuma página mock, catálogo, schema, renderer, validador, teste ou manifesto alterado. Standard aprovado no ADR 0006 e manifesto 0.2.0; aplicam-se Arquitetura Learning Hub v1.17, Assessment Standard v1.0, Curriculum & Learning Paths v1.1, Master Checklist v1.3 (30/11/2026), constitution, ADRs 0001–0009 e specs anteriores. Não publicar links privados do Drive. Contratos canônicos prevalecem. Todos AC pendentes de evidência efetiva.

Main `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Tree `c92990170254745c7d8f5fe978f6655f90e2b5b1` · Parent `6edbf85703e6a05c0c773ef5c874984b39cec933` · Ruleset 28407104 · [Sprint 12 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/13#issuecomment-7641303436) · [push/main 48912028957](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48912028957) · attempt 1 SUCCESS · 24/24 · 13/19.

## Inventário e caminhos reservados

Baseline: 10 módulos, 88 IDs, 264 caminhos, 85 publicados/3 planejados, 255 arquivos curriculares, 72 avaliações materializadas (36 quizzes + 12 desafios + 24 perguntas) e 8 projetos separados. Preservar 255 por SHA/modo, incluindo 252 anteriores à Sprint 12 e 240 M00–M08; catálogos, schemas e projeções históricos intactos. Somente 13B pode publicar três entradas mock e mudar status global in-progress para published: 88/0, 264 arquivos, 75 avaliações e 8 projetos. Nenhum outro campo, pré-requisito, ID, caminho ou versão muda. Published significa disponibilidade no repo, não release ou integração.

- `MI-J01` · `m09.mock-junior` · junior · foundational · 30 min · Pré-requisito: `m09.quiz-junior`
  - `interviews/mocks/junior/README.md`
  - `interviews/mocks/junior/README.pt-BR.md`
  - `interviews/mocks/junior/README.es.md`
- `MI-M01` · `m09.mock-mid` · mid-level · intermediate · 45 min · Pré-requisito: `m09.quiz-mid`
  - `interviews/mocks/mid/README.md`
  - `interviews/mocks/mid/README.pt-BR.md`
  - `interviews/mocks/mid/README.es.md`
- `MI-S01` · `m09.mock-senior` · senior · advanced · 60 min · Pré-requisito: `m09.quiz-senior`
  - `interviews/mocks/senior/README.md`
  - `interviews/mocks/senior/README.pt-BR.md`
  - `interviews/mocks/senior/README.es.md`

## Procedimento e contrato de página

Um mock canônico por nível, três rodadas por mock (nove IDs de rodada, não nove avaliações adicionais), nove páginas localizadas, 27 ocorrências localizadas de rodada. Agenda inclui abertura, três rodadas pontuadas e encerramento; aprofundamentos dentro dos minutos da rodada, sem tempo extra. Candidato escolhe solo ou entrevistador humano, lê cenário e enunciado antes da resposta, registra hipóteses, evidências e decisões em papel, depois consulta respostas públicas. Entrevistador apresenta mesmo enunciado, reserva solução até resposta, faz aprofundamento limitado, pontua independentemente e registra evidência; para no limite e marca dimensões não respondidas 0. Esclarecimentos não revelam respostas nem mudam fatos. Sem promessa de resposta oculta. Feedback: uma força demonstrada, uma lacuna com evidência da rodada/âncora, uma melhoria concreta ligada a fonte publicada e plano de repetição. Sem certificação ou garantia de emprego.

Instruções; Cenário; Agenda; Rodadas Técnicas; Aprofundamentos; Respostas-modelo; Erros Comuns; Avaliação Humana; Feedback; Referências e Navegação.

## Inventário nominal de sessões e rodadas

### MI-J01 · 30 min

Cenário: Primeiro chamado de suporte de CLI local fictícia; explicar decisões, não comandos decorados.

Abertura 3 min; MI-J01-R1 7 min; MI-J01-R2 8 min; MI-J01-R3 8 min; Encerramento 4 min.

#### MI-J01-R1 · Fundamentos de terminal e shell · 7 min

Fontes: `m00.terminal-concepts`, `m00.command-anatomy`, `m00.quoting-escaping`, `m00.exit-status`.

Enunciado: Em chamado fictício, a mesma janela de terminal abre Bash e PowerShell. O caminho pretendido é report draft.txt; uma invocação o divide em dois argumentos. Explique terminal, shell, CLI e SO, como preservar um argumento e o que o status de saída comprova.

Resposta-modelo planejada: Distinguir interface, interpretador, CLI do programa e SO; escolher quoting para o shell indicado, preservar argumento literal único, conferir status real e saída esperada independentemente. Status zero sozinho não prova o relatório.

Erro comum: Presumir que a marca do terminal define sintaxe ou dividir caminho com espaço.

Aprofundamento e decisão esperada: Se o relatório estiver vazio e status for 0, qual checagem falta? Esperar conferência de conteúdo/tamanho, não sucesso presumido.

- C: Distingue os quatro papéis e um argumento.
- J: Justifica quoting específico do shell.
- V: Exige status e conteúdo esperado.
- S: Usa apenas valores fictícios e explicita incerteza.

#### MI-J01-R2 · Decisões seguras de arquivos · 8 min

Fontes: `m01.paths`, `m01.copy-move`, `m01.metadata-links`, `m01.delete-safely`, `m00.safe-workspace`.

Enunciado: Workspace descartável tem input.txt, backup.txt ausente e sentinela externa. A tarefa fictícia é copiar, não mover. Descreva preflight, resultado esperado e decisão se backup.txt virar diretório.

Resposta-modelo planejada: Resolver e confinar origem/destino, rejeitar links e tipos incorretos, preservar bytes da origem, copiar só no workspace próprio e comparar bytes do destino e sentinela independentemente. Conflito com diretório é HOLD, não cópia recursiva.

Erro comum: Sobrescrever ou excluir alvo inesperado para concluir.

Aprofundamento e decisão esperada: Se bytes da origem coincidirem mas sentinela mudar, aceitar? Esperar HOLD e relato da violação de estado.

- C: Escolhe cópia e preserva origem.
- J: Justifica tipo e confinamento.
- V: Compara bytes e sentinela independentemente.
- S: Para diante de alvo inesperado; sem exclusão.

#### MI-J01-R3 · Diagnóstico de falha local · 8 min

Fontes: `m03.path-variable`, `m03.environment-diagnostics`, `m04.error-diagnostics`, `m06.tool-discovery`.

Enunciado: Aplicação fictícia funciona no terminal comum mas no editor aparece comando não encontrado. Executável pretendido está no diretório próprio tools; sem instalação ou admin. Explique diagnóstico somente leitura e próximo passo seguro.

Resposta-modelo planejada: Identificar shell, diretório atual e executável resolvido, comparar PATH pertinente e contexto de profile com valores permitidos, conferir caminho confiável e usar ajuste de sessão ou caminho explícito; não presumir shells idênticos nem editar configuração global.

Erro comum: Despejar todo ambiente ou instalar ferramenta desconhecida globalmente.

Aprofundamento e decisão esperada: Se duas ferramentas têm mesmo nome, o que comprova identidade? Esperar caminho confiável resolvido e versão, não só nome.

- C: Identifica shell, local e resolução.
- J: Justifica ajuste restrito em vez de instalação global.
- V: Confere identidade resolvida e resultado.
- S: Minimiza dados coletados e privilégios.

### MI-M01 · 45 min

Cenário: Investigar automação fictícia inconsistente entre ambientes; distinguir causa de evidência.

Abertura 5 min; MI-M01-R1 10 min; MI-M01-R2 12 min; MI-M01-R3 13 min; Encerramento 5 min.

#### MI-M01-R1 · Streams e encoding · 10 min

Fontes: `m02.streams`, `m02.pipelines`, `m02.encoding`, `m02.filter-text`.

Enunciado: Produtor fictício emite registros UTF-8 A e B em stdout, aviso em stderr e status 7. Consumidor Windows espera texto e pipeline PowerShell pode carregar objetos. Projete diagnóstico sem publicar relatório inválido.

Resposta-modelo planejada: Capturar streams separados, preservar código de saída do produtor, declarar encoding e fronteira objeto-texto, comparar registros e bytes esperados ou normalização declarada; código de saída 7 bloqueia publicação mesmo com registros aparentemente corretos.

Erro comum: Misturar stderr aos dados ou confiar apenas no último comando.

Aprofundamento e decisão esperada: Se status for 0 mas faltar registro B, esperar checagem independente de conteúdo e HOLD.

- C: Separa streams, status e representações.
- J: Justifica encoding/transporte explícito.
- V: Confere registros esperados e status real.
- S: Bloqueia publicação inválida e sanitiza avisos.

#### MI-M01-R2 · Diagnóstico reproduzível de ambiente · 12 min

Fontes: `m03.path-variable`, `m03.profiles`, `m03.environment-diagnostics`, `m04.permissions`, `m06.reproducibility`.

Enunciado: Execução fictícia A resolve ferramenta confiável versão 2 e tem sucesso; B resolve outra versão 1 por PATH distinto e falha com acesso negado. Separe identidade, permissões e contexto de inicialização; planeje contrastes controlados.

Resposta-modelo planejada: Registrar caminhos resolvidos, versão, shell, diretório de trabalho, contexto PATH permitido e fatos de acesso; variar um fator em sessão descartável; comparar resultado esperado e status real; não concluir causa de permissões só pelo texto nem elevar privilégios.

Erro comum: Alterar PATH e permissões juntos e afirmar causa.

Aprofundamento e decisão esperada: Se versão 2 confiável ainda falhar após corrigir resolução, esperar investigação separada de acesso e causa não resolvida.

- C: Separa hipóteses de identidade, acesso e profile.
- J: Escolhe contrastes de um fator.
- V: Registra evidência sem inventar causalidade.
- S: Usa menor privilégio e dados permitidos.

#### MI-M01-R3 · Automação resiliente · 13 min

Fontes: `m05.error-handling`, `m05.logging`, `m05.idempotency`, `m05.portable-automation`, `m07.backup-restore-utility`.

Enunciado: Wrapper fictício prepara relatório em workspace próprio. Validação tem 0, publicação falha com 4, cleanup falha com 9; há relatório válido anterior e sentinela externa. Projete tratamento limitado e repetição.

Resposta-modelo planejada: Preservar status 4 primário e registrar 9 separadamente com diagnóstico sanitizado limitado; manter saída válida anterior, evitar cleanup inseguro, verificar caminhos próprios e sentinela, bloquear retry até comprovar propriedade e causa transitória, documentar repetição sem mudanças indevidas.

Erro comum: Retornar só status de cleanup ou excluir diretório pai indiscriminadamente.

Aprofundamento e decisão esperada: Se publicação tiver sucesso e só cleanup falhar, esperar falha de cleanup separada e não alegar sucesso total.

- C: Preserva falha primária e saída válida.
- J: Justifica retry limitado e cleanup separado.
- V: Confere repetição, estado e sentinela independente.
- S: Rejeita cleanup inseguro e divulgação.

### MI-S01 · 60 min

Cenário: Revisar arquitetura fictícia de automação portável e evidências antes de publicar; explicar trade-offs e decisões limitadas.

Abertura 5 min; MI-S01-R1 15 min; MI-S01-R2 15 min; MI-S01-R3 20 min; Encerramento 5 min.

#### MI-S01-R1 · Arquitetura portável · 15 min

Fontes: `m05.portable-automation`, `m06.structured-data`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m08.developer-workflows`.

Enunciado: Relatório fictício multiplataforma deve retornar registro estável {status, count} de Bash, CMD e PowerShell. A produz texto count 2; B produz objeto count 2; C produz texto count 2 mas código de saída 6. Projete fronteira de adaptadores e aceite.

Resposta-modelo planejada: Definir contrato tipado, adaptador por shell e conversão explícita, código de saída e streams separados do payload; A/B só aceitos com schema, valores esperados e sucesso real, C rejeitado. Comparar oráculo independente, erro e repetição por ambiente indicado; justificar portabilidade versus recursos nativos.

Erro comum: Tratar exibição igual como saída tipada equivalente e sucesso.

Aprofundamento e decisão esperada: Se count chegar como string '2', esperar rejeição ou conversão declarada com política testada, nunca coerção implícita.

- C: Define contrato tipado e fronteiras por shell.
- J: Justifica adaptadores e trade-offs.
- V: Distingue status, payload e oráculo.
- S: Evita falsa equivalência e execução insegura.

#### MI-S01-R2 · Ciclo de vida e resiliência limitada · 15 min

Fontes: `m04.processes`, `m04.stop-process`, `m05.scheduling`, `m05.idempotency`, `m06.local-app`, `m07.resilient-automation-pipeline`.

Enunciado: Supervisor fictício retém handle do filho, observa marcador READY e saída real; faltam prova de pedido cooperativo e cleanup. Disparo 09:00 foi perdido, outro sobrepõe execução ativa, e falha transitória posterior retorna 7. Projete aceite e política de agendamento.

Resposta-modelo planejada: HOLD no ciclo incompleto até comprovar pedido ao filho retido antes da saída e cleanup próprio/sentinela; nunca inferir pedido pela saída. Definir fuso, ambiente permitido e identidade não interativa. Exemplo: registrar e pular disparo perdido/sobreposição; um retry após 10 minutos apenas se transitório, próprio, entrada válida e sem execução ativa; pular gatilhos durante retry, parar se inseguro ou falhar, preservar saída válida. Outras políticas finitas justificadas aceitas; só documental.

Erro comum: Inferir parada cooperativa pela saída ou permitir retries concorrentes ilimitados.

Aprofundamento e decisão esperada: Se identidade retida mudar antes do pedido, esperar HOLD, sem encerramento por nome e com evidência separada.

- C: Separa fases do ciclo e gatilho/ação.
- J: Justifica política finita de perda/sobreposição/retry.
- V: Exige identidade, pedido, saída e cleanup.
- S: Sem job persistente ou ação sobre processo alheio.

#### MI-S01-R3 · Evidências e decisões de entrega · 20 min

Fontes: `m06.professional-practice`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m07.resilient-automation-pipeline`, `m09.technical-questions`.

Enunciado: Tree candidato fictício T tem Ubuntu e Windows concluídos com sucesso; macOS cancelado. Sucesso macOS anterior pertence ao tree U e revisão sem findings é de U. Decida o que pode ser alegado, como justificar reutilização e quais gates faltam antes de publicação protegida.

Resposta-modelo planejada: T possui só dois runners concluídos; cancelado não é PASS. Evidência U pode ser citada historicamente, nunca nova execução; equivalência restrita exige proveniência imutável, entradas relevantes, ambiente e reutilização autorizada, sem substituir checks obrigatórios de T. HOLD até gates de T, revisão, auditoria independente e autorização; conferir squash assinado, tree, parent e push/main real. Sem bypass ou publicação real no exercício.

Erro comum: Contar evidência reutilizada como nova execução ou enfraquecer checks.

Aprofundamento e decisão esperada: Se toda CI de T passar mas houver finding semântico novo, esperar HOLD e correção autorizada separadamente, não merge imediato.

- C: Classifica corretamente evidência T/U.
- J: Justifica reutilização restrita e trade-offs de governança.
- V: Exige checks exatos, auditoria e evidência pós-merge.
- S: Rejeita bypass, alegação prematura e operações reais.


## Rubrica humana

C = correção técnica; J = justificativa/trade-offs; V = verificação/limites; S = segurança e comunicação. Para cada âncora específica abaixo: 0 ausente, materialmente errada ou contradita; 1 parcialmente correta com lacuna material; 2 completa, justificada pela evidência fictícia declarada. Aceitar respostas tecnicamente equivalentes justificadas; não premiar só sintaxe decorada. Três rodadas × quatro dimensões × 0/1/2: 0–8 por rodada, 0–24 por sessão. 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Proposta criticamente insegura (escrita fora da raiz, ação destrutiva alheia, divulgação, elevação obrigatória, job persistente, ação sobre processo alheio, bypass ou evidência fabricada) sobrepõe pontuação para insuficiente; registrar motivo e alternativa segura, manter escore bruto. Sem correção automática; apenas aritmética. Abertura/encerramento sem pontuação separada.

## Contrato de máquina planejado

13B: curriculum/mock-catalog.json e schemas/mock-catalog.schema.json independentes versão 1.0.0, scripts/render_mocks.py de projeção byte-exata somente leitura. Raiz schemaVersion/profile/locales/records; registro id, parentEntryId, order, difficulty, recommendedSeniority, durationMinutes, title/objective/scenario/instructions/feedback localizados, openingMinutes, closingMinutes, três rodadas ordenadas, campos execução/evidência. Rodada id, order, minutes, sourceIds, title/prompt/modelAnswer/commonError/followUp/expectedFollowUp localizados ou resposta equivalente completa em followUp, evaluationAnchors C/J/V/S. Política explícita de rubrica (escores, limites, faixas, veto), sem campos executáveis. Campos en/pt-BR/es exatos, ordem estável, inteiros tipados (não booleanos), não vazios, sem chaves duplicadas ou números não finitos, somente subset schema suportado; sem campos extras. Três registros execution=local_only, assessment=manual, evidence=documentary, verified=false, nativeCredit=false. Derivar caminhos apenas do manifesto, IDs fonte resolvem para entradas publicadas e arquivos regulares rastreados no mesmo idioma. Projeção determinística UTF-8 LF somente leitura; navegação e referências localizadas exatas, enunciados antes das respostas, sem HTML bruto ou links privados, sem execução de respostas. Só 13B pode mudar pin/contagem do manifesto no validador anterior e expectativa de status reservado 85/3→88/0 e status global; preservar controles anteriores. Testes curriculares retêm nomes dos 214 métodos, atualizam expectativas e substituem colisão de caminho planejado inexistente no inventário real por fixture sintética planejada discriminante. Preservar pins catálogo/schema/renderer anteriores e 72 registros reais. Sem novo harness ou dependência externa.

## Validação e evidência

13C: reutilizar strict_json, check_node, locale_fields, tracked_regular_files e gate M09 existente; validar independentemente IDs nominais, ordem, agendas exatas, fontes, âncoras e evidência da spec; rejeitar campos ausentes/extras/duplicados, não finitos/UTF-8 inválido, tipo/locale/ordem incorretos, soma de duração, rubrica/veto/crédito inválido, caminhos inseguros/ausentes, status incorreto, referências, drift e âncoras ausentes. Usar mínimos testes positivos/negativos discriminantes; sem quota artificial, sem novo harness, preferir 63 etapas existentes (no máximo uma etapa explícita justificada se necessária e autorizada separadamente). 214 métodos históricos por runner, 642 execuções, 63 etapas, 18 slots M09, 48 chamadas, 18 guardas, 6 sondas shell e 6 hash, 800 contrastes PS via asserções de 400 por engine, 38 Desktop, 4 processos e 8 expressões são baseline, não novos resultados. Contagem nova depende de implementação. Sem execução de Markdown, respostas, simulador, AI grader/interviewer, serviço pago, Python/Git obrigatório ou código arbitrário no servidor. Traços fictícios não são testes nativos. Separar execução, rubrica do aluno e aceite do repo.

## Riscos e ressalvas históricas

Preservar todas ressalvas e findings encerrados; em especial CMD ver/metadados, sem invocação de versão certutil ou reconstrução independente de banners localizados; dois slots PS5.1 ilustrativos não executados; agendamento M05 documental; CI-06.03 limitação aprovada; OBS-07.01/08.01 e OBS-12.01 não bloqueantes; sem crédito WSL/Git Bash/emulador, workspace privado single-writer não é sandbox de concorrência hostil. Sem alegação universal de compatibilidade/segurança. Riscos: falsa equivalência, reutilização contada como execução, escore/tempo inválido, caminhos inseguros, dumps privados, drift de tradução e transição enfraquecendo testes antigos; mitigar com checagem nominal, auditoria humana, traços fictícios limitados e identidade histórica exata. Sem release ou integração; Sprint 14 separada.

## Tarefas e fases controladas

T01 conferir baseline/encerramento/normas; T02 reconciliar inventário/caminhos; T03 definir IDs, cenários e rodadas; T04 agenda/rubrica/veto/feedback; T05 contrato, riscos, testes, AC; T06 somente três specs e três roadmaps em feat/mock-interviews, um commit inglês. 13B T07–T09 autorização separada: materializar catálogo/schema/renderer independente, nove páginas, mudanças exatas de status, preservar conteúdo anterior; sem PR. 13C T10–T12 autorização separada: validador e regressões focadas, PR Draft, CI/Codex reais. 13D T13–T14 autorização separada: logs concluídos e auditoria semântica independente AC01–22, só correções autorizadas. 13E T15 autorização separada: Codex pós-Ready, squash protegido, main assinada idêntica, exclusão da branch e push/main real, AC23/24. Progresso permanece 13/19; 14/19 só após encerramento real.

## Critérios de aceite

- [ ] AC-13.01 · Baseline assinada e encerramento oficial Sprint 12
- [ ] AC-13.02 · Três especificações equivalentes e inventário Standard
- [ ] AC-13.03 · Três mocks canônicos, 1/1/1
- [ ] AC-13.04 · Nove caminhos reservados exatos e três entradas existentes
- [ ] AC-13.05 · Somente transições autorizadas de publicação; manifesto 0.2.0
- [ ] AC-13.06 · 255 caminhos curriculares por SHA/modo e 72 registros anteriores preservados
- [ ] AC-13.07 · IDs estáveis, ordem, dificuldade e senioridade independentes
- [ ] AC-13.08 · Fontes publicadas exatas, links localizados e pré-requisitos
- [ ] AC-13.09 · Catálogo/schema independente 1.0.0 e validação estrita
- [ ] AC-13.10 · Paridade semântica humana nos três idiomas
- [ ] AC-13.11 · Projeções determinísticas byte-exatas e navegação
- [ ] AC-13.12 · Cenários autossuficientes e instruções completas candidato/entrevistador
- [ ] AC-13.13 · Agendas exatas 30/45/60 e três rodadas técnicas cada
- [ ] AC-13.14 · Respostas-modelo completas, erros plausíveis e aprofundamentos discriminantes
- [ ] AC-13.15 · Rubrica humana C/J/V/S, 0–24, feedback e veto crítico
- [ ] AC-13.16 · Fundamentos Junior e diagnóstico Mid-level
- [ ] AC-13.17 · Arquitetura Senior, trade-offs e decisões de evidência
- [ ] AC-13.18 · Três registros documentais/manuais local_only; sem novo crédito nativo
- [ ] AC-13.19 · Harnesses, métodos e ressalvas históricos preservados
- [ ] AC-13.20 · Segurança, privacidade, documental local e sem execução arbitrária
- [ ] AC-13.21 · Logs reais dos três runners e regressões discriminantes
- [ ] AC-13.22 · Codex no HEAD exato, threads resolvidas e auditoria independente
- [ ] AC-13.23 · Squash protegido autorizado, main assinada, tree idêntico e parent único
- [ ] AC-13.24 · Gates reais push/main e encerramento oficial 24/24
