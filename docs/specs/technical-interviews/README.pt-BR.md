# Sprint 12 · Perguntas de entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Escopo e baseline

12A é apenas especificação. Standard segue aprovado (24 perguntas técnicas abertas, oito por senioridade recomendada; sem correção automática). O manifesto normativo reserva UMA entrada `m09.technical-questions` com TRÊS páginas localizadas, não nove. Cada página terá três seções ordenadas de senioridade, totalizando nove seções localizadas, 72 ocorrências e 24 registros canônicos. Não criar entradas nem arquivos por nível. As três entradas e nove caminhos de mocks ficam reservados à Sprint 13. Os 24 critérios aguardam evidência final.

Fontes consultadas: ADRs 0001–0009, contratos de fundação 0.2.0, specs M00–M08, especificação Sprint 11 e manifesto exato; Arquitetura Learning Hub v1.17, Curriculum & Learning Paths v1.1 e Checklist Mestre v1.3 (internos, sem links privados).

Main `6edbf85703e6a05c0c773ef5c874984b39cec933` · tree `ba14c474f6c1e9d3af204861623cae0fce1885d5` · parent `5909566b81e7db2a74569259e88e76c1feb6ebc8` · Ruleset 28407104 · [Sprint 11 / PR #12](https://github.com/RamonRDR/terminal-cli-study-guide/pull/12#issuecomment-7633595905) · [CI push/main](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48866084130).

Atual: 10 módulos/88 IDs/264 caminhos, 84 publicados/4 planejados, 252 arquivos curriculares, 240 M00–M08 e 12 páginas M09 anteriores. Preservar 48 avaliações (36/12), oito projetos, 54 células documentais e 18 planned-native no catálogo sem promoção automática. Meta apenas após 12B: 85 publicados/3 planejados, 255 arquivos, 72 avaliações materializadas (48+24), meta final 75 com Sprint 13. Manifesto 0.2.0 e Standard intactos; três mocks ausentes.

`interviews/questions/README.md` · `interviews/questions/README.pt-BR.md` · `interviews/questions/README.es.md`

## Inventário nominal

TJ/TM/TS são novos IDs de registros de avaliação (não IDs do manifesto); ordem global 1–24, oito por nível. Dificuldade é campo independente (`foundational`, `intermediate`, `advanced`). São objetivos e esboços de respostas-modelo, não perguntas publicadas. Cada linha define conteúdo técnico exigido, erro discriminante e aprofundamento; 12B expandirá em enunciado autossuficiente, resposta-modelo e âncoras de avaliação específicas. Aprofundamentos não contam novos registros.

### Junior

| ID | Dificuldade | IDs fonte | Objetivo observável | Âncoras de resposta-modelo | Erro comum | Aprofundamento |
|---|---|---|---|---|---|---|
| TJ01 | foundational | `m00.terminal-concepts`; `m00.shell-selection` | Explicar qual camada interpreta um comando na janela do terminal | Terminal gerencia interação; shell interpreta e inicia; SO fornece serviços de processos e arquivos | Inferir shell pelo título da janela | Como identificar o interpretador real e sua versão? |
| TJ02 | intermediate | `m00.command-anatomy`; `m00.quoting-escaping` | Explicar como preservar um argumento literal com espaços | Nomear interpretador; separar parsing do shell dos argumentos do programa; verificar argumento recebido, não aparência do comando | Presumir regras universais de aspas | O que muda quando outro shell transporta o argumento? |
| TJ03 | foundational | `m01.paths`; `m01.navigation` | Explicar por que um caminho relativo funciona em uma sessão e não em outra | Resolver a partir do diretório de trabalho real; distinguir caminhos absolutos e convenções da plataforma; inspecionar alvo antes de efeitos | Presumir que diretório do script é sempre cwd | Como reproduzir sem mover arquivos pessoais? |
| TJ04 | foundational | `m01.copy-move`; `m01.delete-safely`; `m01.metadata-links` | Explicar plano seguro para destino inesperado em workspace descartável | Inspecionar alvo literal e tipo; rejeitar links, exterior à raiz e destinos ocupados; preservar original e verificar resultado antes do cleanup | Usar remoção recursiva para limpar alvo inesperado | E se o alvo for diretório em vez de arquivo regular? |
| TJ05 | foundational | `m00.exit-status`; `m02.streams` | Explicar por que mensagem de sucesso não basta | Separar stdout, stderr e status de saída; capturar status real na fronteira correta; verificar saída ou estado esperado independentemente | Tratar mensagem de sucesso ou stderr vazio como prova | Como diagnosticar status não zero esperado? |
| TJ06 | foundational | `m03.environment`; `m03.shell-history` | Explicar como relatar marcador de configuração ausente sem expor segredos | Usar allowlist fictícia de nomes; distinguir ausente de vazio; relatar apenas fatos sanitizados permitidos, sem dumps de ambiente/histórico | Copiar todas variáveis de ambiente para chamado | O que registrar se marcador estiver ausente? |
| TJ07 | foundational | `m04.permissions`; `m04.identity` | Explicar como abordar erro de acesso negado | Identificar usuário real e alvo; inspecionar modelo de permissão pertinente sem mudanças; escolher solução autorizada de menor privilégio ou parar | Executar como administrador por padrão | Por que atributo Windows não é ACL nem modo Unix? |
| TJ08 | intermediate | `m00.help-discovery`; `m06.tool-discovery`; `m08.command-discovery` | Explicar descoberta versus identidade confiável de ferramenta | Identificar shell real e tipo de comando; descobrir caminho candidato e versão; estabelecer identidade confiável independentemente ou parar na ambiguidade | Presumir que nome ou versão igual prova confiança | Que evidência falta quando ferramenta é alias? |

### Mid-level

| ID | Dificuldade | IDs fonte | Objetivo observável | Âncoras de resposta-modelo | Erro comum | Aprofundamento |
|---|---|---|---|---|---|---|
| TM01 | intermediate | `m02.pipelines`; `m02.filter-text`; `m08.streams-pipelines` | Diagnosticar pipeline que muda entre shells de texto e objetos | Identificar tipos de produtor e consumidor; escolher propriedade explícita ou predicado textual literal; verificar contagem e contratos de status/streams | Tratar exibição formatada como dados estruturados | Como detectar falso match causado por substring? |
| TM02 | intermediate | `m02.encoding`; `m02.read-text` | Diagnosticar dois arquivos visualmente iguais com bytes diferentes | Inspecionar encoding explícito e BOM; separar registros lógicos de LF/CRLF e quebra final; comparar bytes quando integridade de bytes for requisito | Normalizar silenciosamente antes de verificar integridade | Quando normalização é escolha explícita válida de transporte? |
| TM03 | intermediate | `m03.path-variable`; `m03.aliases`; `m06.tool-discovery` | Diagnosticar executável incorreto selecionado pelo nome | Identificar precedência incluindo aliases/funções; comparar candidato resolvido com identidade esperada independente; isolar mudança em filho e conferir sem editar PATH global | Antepor diretório desconhecido globalmente | Como caminho totalmente qualificado muda o diagnóstico? |
| TM04 | foundational | `m03.variable-scope`; `m03.environment-diagnostics` | Explicar ambiente pai e filho com marcador fictício | Filho herda ambiente exportado na criação; mudanças locais do filho não atualizam pai automaticamente; comparar marcador permitido no pai e em filho independente | Presumir toda variável exportada ou filho alterando pai | Como uma sessão independente seria diferente? |
| TM05 | intermediate | `m05.script-arguments`; `m05.conditions` | Projetar contrato de rejeição de argumentos antes de efeitos | Validar quantidade, valores literais e escopo do alvo; escolher resultado/status inválido explícito antes de efeitos; dar casos fictícios válido e inválido | Avaliar argumento não confiável como código shell | Como rejeitar argumentos extras ou caminho ausente? |
| TM06 | intermediate | `m05.error-handling`; `m05.functions`; `m04.error-diagnostics` | Diagnosticar falha mascarada em automação de várias etapas | Capturar cada resultado obrigatório antes de outra operação sobrescrever status; parar ou tratar explicitamente pré-requisito falho; preservar falha original e verificar cleanup separadamente | Relatar cleanup final bem-sucedido como sucesso geral | Qual seria resultado se cleanup também falhar? |
| TM07 | intermediate | `m05.logging`; `m06.reproducibility` | Projetar relatório de falha útil e sanitizado | Registrar cenário, interpretador/versão e etapa pretendida; capturar status e saída relevante sanitizada limitada; registrar esperado/observado independente e plano de repetição | Registrar credenciais reais, ambiente completo ou saída ilimitada | Que informação basta para reproduzir sem dados pessoais? |
| TM08 | advanced | `m06.structured-data`; `m02.transform-text`; `m07.log-analyzer` | Comparar contratos JSON e CSV para relatório com delimitadores entre aspas | Usar parsing estruturado adequado ou interpretação em papel; distinguir valores numéricos/textuais e aspas/encoding; rejeitar registros malformados ou ambíguos com campos esperados independentes | Dividir toda linha CSV por vírgula ou comparar só exibição | Como distinguir número 2 de string 2 em JSON? |

### Senior

| ID | Dificuldade | IDs fonte | Objetivo observável | Âncoras de resposta-modelo | Erro comum | Aprofundamento |
|---|---|---|---|---|---|---|
| TS01 | advanced | `m04.stop-process`; `m06.local-app`; `m07.local-application-runner` | Revisar ciclo de vida fictício de serviço local supervisionado | Reter identidade de filho finito próprio; distinguir iniciado de pronto com evidência limitada explícita de prontidão; solicitar parada segura e verificar saída real e cleanup próprio | Encerrar processo por nome ou PID antigo | Qual decisão se prontidão expirar ou identidade mudar? |
| TS02 | advanced | `m08.archive-integrity`; `m07.backup-restore-utility` | Revisar evidência de integridade de backup além de hash bem-sucedido | Comparar digest real e inventário com bytes/registros esperados independentes; distinguir cálculo bem-sucedido de equivalência semântica; rejeitar alvo alterado/ausente e preservar dados válidos anteriores | Tratar mesmo tamanho ou status zero como prova de integridade | Como arquivos de mesmo tamanho divergem apesar de saídas de ferramenta bem-sucedidas? |
| TS03 | advanced | `m05.idempotency`; `m07.resilient-automation-pipeline` | Projetar política de publicação fail-closed para escritor único privado | Validar entrada e saída em staging independentemente; publicar apenas alvo ausente autorizado ou repetição sem escrita verificada; em falha/conflito preservar resultado anterior e relatar cleanup limitado sem alegar atomicidade contra concorrência hostil | Sobrescrever alvo existente após validação parcial | E se alvo inesperado surgir entre planejamento e publicação? |
| TS04 | intermediate | `m04.network-diagnostics`; `m07.cross-platform-health-check` | Avaliar evidência fictícia loopback versus conectividade externa | Comparar SO/shell/versão, endpoint pretendido e evidência exata de payload/leitura independentemente; distinguir prontidão local de acesso externo; manter conclusões sem suporte em HOLD sem sondar rede | Inferir internet de loopback bem-sucedido | E se payload coincide mas identidade da plataforma diverge? |
| TS05 | advanced | `m05.portable-automation`; `m08.scripting-control`; `m02.pipelines` | Defender contrato de intenção portátil sem sintaxe idêntica | Definir entrada/saída/status semânticos invariantes; mapear transporte de argumentos/streams por shell incluindo limites GNU/BSD e PS 5.1/7; exigir evidência de ambiente exato por variante alegada | Equiparar aliases, flags ou rótulos de runner a comportamento portátil | Quando variante deve permanecer documental ou não verificada? |
| TS06 | advanced | `m06.reproducibility`; `m06.professional-practice`; `m08.developer-workflows` | Auditar resultado CI multiplataforma alegado | Vincular prova a commit/tree, SO/shell/versão real e comando; distinguir unitário/sintético, cenário nativo e registros reutilizados; verificar contraste negativo, estado e repetição sem transferir crédito | Contar casos pulados ou check verde alheio como evidência nativa | E se runner for cancelado antes de atribuição ou job for reutilizado? |
| TS07 | intermediate | `m05.scheduling`; `m05.logging`; `m05.idempotency` | Defender política de agendamento em cenário somente documental | Definir ambiente não interativo, timing e relato limitado de falha; rejeitar sobreposição ou exigir serialização segura explícita; preservar estado anterior e verificar resultados sem instalar tarefa | Presumir profiles interativos ou criar jobs persistentes | Como relatar sobreposição e conclusão falha? |
| TS08 | advanced | `m01.metadata-links`; `m04.identity`; `m06.professional-practice`; `m07.workspace-builder` | Revisar fronteira de segurança proposta para automação | Definir workspace fictício próprio e entradas confiáveis; rejeitar alias, reparse/link, exterior à raiz, alvo inesperado e privilégios desnecessários antes de efeitos; limitar e verificar estado/cleanup reais e parar explicitamente na ambiguidade | Alegar que contenção textual de caminho ou timeout cria sandbox de segurança | O que exigiria projeto de segurança separado para escritores concorrentes hostis? |

## Contrato planejado de registro, publicação e revisão

Catálogo independente `curriculum/interview-catalog.json` e schema independente `schemas/interview-catalog.schema.json` versão 1.0.0 propostos para 12B, separados do catálogo/schema congelados de 48 registros. Raiz guideId/profile/locales/schemaVersion e registros ordenados; cada registro id, entryId=`m09.technical-questions`, order, kind=`technical-interview`, format=`open`, difficulty/recommendedSeniority independentes, title/objective/prompt/modelAnswer/commonErrors/followUp/evaluationAnchors localizados, sourceIds publicados ordenados, execution=`local_only`, assessment=`manual`, evidence=`documentary`, verified=false/nativeCredit=false. Campos localizados não vazios en/pt-BR/es, commonErrors pelo menos um e evaluationAnchors quatro dimensões rotuladas; inventário exato ordenado, JSON UTF-8 estrito, rejeitar duplicatas/não finitos, sem campos extras, subset de schema documentado. Sem grader de string exata ou execução de resposta de aluno. Aceitar raciocínio equivalente correto. Projeção determinística UTF-8 com título, links EN/PT-BR/ES, objetivos/pré-requisitos manifesto, instruções, três cabeçalhos de senioridade e 24 IDs ordenados com enunciado, resposta-modelo, critérios, erros, aprofundamento, links fonte, limites de evidência e navegação final; sem HTML bruto, placeholders ocultos, caminhos inseguros ou links privados. Links no idioma exato, fontes publicadas, sem ciclos. Apenas um status do manifesto poderá mudar na 12B; sem mudança de schema/versão. Pin `MANIFEST_BLOB` e expectativas curriculares afetadas exigirão evolução controlada na publicação; não repinar catálogo/schema antigos nem alterar projeções anteriores. Reutilizar strict_json, check_node, verificações locale/path/grafo/projeção e stdlib por pequenos adaptadores revisados quando adequado, sem duplicar validador geral. Preservar 206 métodos históricos por runner; novos métodos justificados por discriminação, sem cotas. Preferir etapas CI existentes; no máximo uma etapa explícita adicional se necessária. Sem ampliar harness ou dependência externa.

## Rubrica humana e matriz de evidência

Por item pontuar quatro dimensões 0/1/2: C correção técnica (três âncoras-modelo); J justificativa e trade-off (justificar escolha e contrastar erro); V verificação/limites (evidência esperada versus observada independente adequada e escopo); S segurança e comunicação clara (menor privilégio, sem alegações sem suporte, parada segura). Cada dimensão: 0 ausente/incorreta, 1 parcial correta, 2 completa sustentada; 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente. Recomendação criticamente insegura, exposição de credencial, execução arbitrária ou fabricação de evidência nativa sobrescreve pontuação para insuficiente. Aprofundamento mede profundidade, não pontuação obrigatória adicional. Relatar por item e por nível 0–64, sem promessa de contratação/certificação; sem correção IA. Na 12B especificar quatro âncoras por item ligadas à resposta-modelo, erro, evidência e segurança. Junior explica fundamentos, Mid-level diagnostica e justifica, Senior revisa trade-offs e limites; dificuldade independente.

| Nível | Registros | Documental/manual | Novos slots nativos | Crédito nativo |
|---|---:|---:|---:|---:|
| Junior | 8 | 8 | 0 | 0 |
| Mid-level | 8 | 8 | 0 | 0 |
| Senior | 8 | 8 | 0 | 0 |
| Total | 24 | 24 | 0 | 0 |

Todas perguntas podem ser respondidas offline. Quando rastro útil, fornecer campos fictícios esperados/observados explícitos, distinguir ausência de vazio, incluir contraponto negativo e decisão de repetição; não rotular execução real. Evidência M00–M09 existente pode ser referenciada com escopo e limites exatos, sem transferência. Sem novas sondas shell/ferramenta ou cenários. Sem exposição de credenciais/dados reais, admin, instalação, mudança global, rede real, agendamento persistente, remoção ampla, execução arbitrária de aluno/Markdown/catálogo, simulador ou entrevistador IA. Ilustração opcional do aluno só em workspace local descartável com dados fictícios, interpretador confiável e entradas próprias; Git/Python não obrigatórios ao aluno. Escritor único privado, sem garantia concorrência hostil ou sandbox de segurança. Preservar ressalva CMD `ver` e metadado, dois casos ilustrativos PS5.1, agendamento M05 documental, CI-06.03 limitação aprovada, OBS-07.01/08.01 não bloqueantes, sem crédito WSL/Git Bash/emulador.

## Tarefas e gates

- 12A T01–T06: baseline/encerramento e contratos; reconciliar inventário exato; definir 24 IDs/objetivos; âncoras-modelo/erro/aprofundamento; rubrica/evidência/plano de validação; só três specs e três roadmaps, um commit feature. Sem publicação curricular ou alegação de CI novo.
- 12B T07–T09 autorização separada: elaborar banco/schema canônico e projeções; reconciliar somente status technical-questions e pin/expectativas afetadas; verificar conteúdo exato, links fonte, blobs históricos e semântica.
- 12C T10–T12 autorização separada: estender validação reutilizável com controles discriminantes positivos/negativos de ID/ordem/contagem, campos ausentes/extras/duplicados, locale incorreto, referência/status, limites/veto rubrica, crédito indevido, drift de projeção, caminhos inseguros e ausência de correção/execução automática; PR Draft candidato e CI real três runners. Reutilizar 206 métodos históricos por runner, 618 total, 63 etapas, 18 slots M09, 48 chamadas, 18 guardas, seis shell/seis registros hash, 800 contrastes PS, 38 Desktop, quatro processos/oito expressões; sem alegar novos resultados antes dos logs.
- 12D T13–T14 autorização separada: ler gates reais/Codex HEAD exato e auditoria semântica independente AC01–22; só correções autorizadas; evitar reexecução redundante.
- 12E T15 autorização separada: squash protegido com guarda e validação real push/main AC23/24; encerramento oficial 13/19 só após evidência. Sem release, integração, administração ou implementação Sprint 13.

## Critérios de aceite

- [ ] AC-12.01 · Encerramento anterior e baseline assinada protegida exata
- [ ] AC-12.02 · Especificação trilíngue, escopo e inventário 24 IDs aprovados
- [ ] AC-12.03 · Exatamente 24 perguntas abertas distintas, 8/8/8
- [ ] AC-12.04 · Uma entrada existente e três páginas reservadas; nove seções de nível
- [ ] AC-12.05 · Somente transição autorizada de status; 85/3, 255 arquivos, schema 0.2.0
- [ ] AC-12.06 · 252 blobs curriculares prévios e 48 avaliações intactos
- [ ] AC-12.07 · IDs/ordem estáveis e dificuldade/senioridade independentes
- [ ] AC-12.08 · Fontes publicadas, links de locale exato, pré-requisitos e ausência de ciclos
- [ ] AC-12.09 · Schema/catálogo de entrevista independentes estritos, pins e sem drift anterior
- [ ] AC-12.10 · Paridade semântica real de enunciados, respostas, erros, rubrica e aprofundamentos
- [ ] AC-12.11 · Páginas determinísticas exatas, conteúdo significativo e navegação
- [ ] AC-12.12 · Enunciados autossuficientes inequívocos e respostas-modelo corretas independentemente
- [ ] AC-12.13 · Erros plausíveis e um aprofundamento discriminante por registro
- [ ] AC-12.14 · Âncoras humanas C/J/V/S, limites e veto crítico; sem correção automática
- [ ] AC-12.15 · Raciocínio fundamental Junior e escolhas seguras
- [ ] AC-12.16 · Diagnóstico Mid-level e decisões práticas
- [ ] AC-12.17 · Raciocínio Senior de trade-off, evidência e limites
- [ ] AC-12.18 · 24 registros documentais/manuais, rastros hipotéticos explícitos, zero novos slots/crédito nativo
- [ ] AC-12.19 · Classificações nativas/documentais e ressalvas históricas mantidas
- [ ] AC-12.20 · Segurança, privacidade, local-only e nenhuma execução de respostas
- [ ] AC-12.21 · Gates históricos e regressões negativas focadas; logs reais exatos três runners
- [ ] AC-12.22 · Codex HEAD exato, threads e auditoria final independente separada
- [ ] AC-12.23 · Squash autorizado com guarda, main assinada/tree idêntica/parent único/exclusão/proteção
- [ ] AC-12.24 · Gates reais push/main e encerramento oficial 24/24

## 12B · Implementation candidate

12B materializa 24 registros discursivos 8/8/8, com enunciados, respostas-modelo, erros comuns, aprofundamentos e quatro âncoras humanas específicas C/J/V/S localizados completos. Três páginas reservadas exatas, nove seções de nível e 72 ocorrências localizadas; 52 IDs fonte publicados distintos (conceitos canônicos EN inspecionados, 156 caminhos de locale conferidos). 24 documentais/manuais, zero slots nativos/crédito novo. Rubrica 0/1/2 por dimensão, 0–8, 7–8 satisfatório/5–6 revisar/0–4 insuficiente e veto crítico. Catálogo/schema independente 1.0.0; renderer somente leitura reutiliza helpers de caminho confiável/JSON estrito. Manifesto muda exatamente um status; 85/3, 255 arquivos, 72 avaliações materializadas. 252 blobs curriculares e catálogo/schema/projeções anteriores intactos. Validador anterior altera apenas pin manifesto e contagem 84→85; testes curriculares atualizam entrada/contagem e escolhem mock ainda planejado para colisão; métodos preservados. Checagens estruturais/subset schema e tokens de código localizados em memória, sem execução Python/CI integral ou auditoria semântica final independente alegada; 12C–12E pendentes. Sem PR, merge, release ou Sprint 13.

Catalog `d1d5b1cf76328591801b3fe105acdc059729c21a` · Schema `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` · Renderer `ca7c372c58ef2b67e7f54c0aa268bd36376fecd9` · Manifest `e51a3c2ae548bd2e3ddbfe71d490dc73fa92b3d1`.
