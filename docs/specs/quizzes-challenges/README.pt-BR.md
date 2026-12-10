# Sprint 11 · Quizzes e desafios práticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Escopo e baseline

11A autorizada somente para planejamento; os 24 critérios gerais permanecem pendentes até comprovação. Nenhuma avaliação, solução, harness, schema, validador ou mudança de manifesto é implementada aqui. Standard é o perfil aprovado para domínio delimitado. Fontes: ADRs 0001–0009, contratos preliminares 0.2.0, currículo M00–M08 e projetos M07; Arquitetura Learning Hub v1.17, Curriculum & Learning Paths v1.1, Checklist Mestre v1.3 (30/11/2026, fontes privadas sem links públicos).

Main `5909566b81e7db2a74569259e88e76c1feb6ebc8` · tree `ec2368db9b3567ba15605bec39d3a61dc9c1b043` · parent `2d37762c6d74112c6d29246b352d16b4594b3d04` · manifest `0b1179ffce69dd4ee86651de425f193afb46fdaa` · Ruleset 28407104 · [Sprint 10 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/11#issuecomment-7590910894) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48565842873/attempts/2).

Baseline: 10 módulos, 88 IDs curriculares, 264 caminhos reservados, 80 publicados/8 planejados, 240 arquivos curriculares; 36 quizzes + 12 desafios = 48 novos registros de avaliação, não 48 novos IDs de manifesto. Metas somente após publicação: 84/4, 252 arquivos localizados. 24 perguntas técnicas, 3 mocks e 8 projetos existentes intactos; inventário Standard permanece 75 avaliações mais 8 projetos.

## Inventário canônico de quizzes

QJ = Junior, QM = Mid-level, QS = Senior; CJ/CM/CS seguem a mesma ordem. IDs são identificadores estáveis de registros, não entradas adicionais de manifesto. Cada quiz é uma questão: 8 escolhas únicas (quatro IDs estáveis de opção, uma correta), 2 Boolean tipados e 2 strings aceitas exatas por nível. Dificuldade é independente de senioridade recomendada. O objetivo é o alvo planejado, não a pergunta ou resposta em si.

| ID | Referência curricular | Formato | Dificuldade | Objetivo observável |
|---|---|---|---|---|
| QJ01 | `m00.terminal-concepts` | choice | foundational | Distinguir terminal, shell e SO |
| QJ02 | `m00.shell-selection` | choice | foundational | Identificar o shell real, não o emulador |
| QJ03 | `m00.command-anatomy` | choice | foundational | Identificar comando, opção e argumento |
| QJ04 | `m00.quoting-escaping` | choice | intermediate | Prever um caminho literal com espaços em shell indicado |
| QJ05 | `m01.paths` | choice | foundational | Resolver caminho relativo a partir de cwd fictício |
| QJ06 | `m01.listing` | choice | foundational | Distinguir nomes ocultos e atributos Windows |
| QJ07 | `m01.copy-move` | choice | foundational | Escolher cópia verificada sem sobrescrita |
| QJ08 | `m02.redirection` | choice | intermediate | Distinguir anexação de sobrescrita sem tocar a entrada |
| QJ09 | `m01.delete-safely` | boolean | foundational | Julgar se diretório inesperado é alvo seguro de exclusão |
| QJ10 | `m03.environment` | boolean | foundational | Reconhecer por que listagens integrais do ambiente expõem segredos |
| QJ11 | `m00.exit-status` | text | foundational | Informar o token exato do status observado do filho |
| QJ12 | `m08.command-discovery` | text | foundational | Informar o comando fixo exato de ajuda e descoberta em shell indicado |
| QM01 | `m02.streams` | choice | foundational | Separar stdout, stderr e status de saída |
| QM02 | `m02.pipelines` | choice | intermediate | Escolher pipeline de texto ou objetos sem presumir equivalência |
| QM03 | `m02.filter-text` | choice | intermediate | Distinguir correspondências literais, ancoradas e sensíveis a caixa |
| QM04 | `m02.encoding` | choice | intermediate | Diagnosticar diferenças de BOM, LF/CRLF e codificação |
| QM05 | `m03.path-variable` | choice | intermediate | Diagnosticar precedência de PATH com evidência controlada |
| QM06 | `m03.variable-scope` | choice | intermediate | Prever herança do filho e preservação do pai |
| QM07 | `m04.error-diagnostics` | choice | intermediate | Distinguir comando ausente, caminho ausente e acesso negado |
| QM08 | `m05.script-arguments` | choice | intermediate | Selecionar contrato de validação de argumentos e falha explícita |
| QM09 | `m04.permissions` | boolean | intermediate | Rejeitar equivalência entre modo Unix, atributo Windows e ACL |
| QM10 | `m05.scheduling` | boolean | foundational | Reconhecer que agenda documental não é tarefa instalada |
| QM11 | `m02.transform-text` | text | intermediate | Informar contagem exata de conjunto fictício fixo |
| QM12 | `m05.error-handling` | text | intermediate | Informar status exato de rastreio de falha fixo |
| QS01 | `m04.stop-process` | choice | advanced | Escolher evidência de identidade do filho próprio e saída confirmada |
| QS02 | `m04.network-diagnostics` | choice | intermediate | Interpretar evidência fictícia de loopback sem alegar acesso externo |
| QS03 | `m05.portable-automation` | choice | advanced | Separar intenção comum, transporte do shell e limites de versão |
| QS04 | `m05.idempotency` | choice | advanced | Escolher repetição sem escrita, conflito e dry-run |
| QS05 | `m06.structured-data` | choice | advanced | Escolher validação JSON/CSV sensível a tipos sem atalhos de delimitador |
| QS06 | `m06.local-app` | choice | advanced | Distinguir existência, prontidão, parada e saída confirmada |
| QS07 | `m08.archive-integrity` | choice | advanced | Rejeitar corrupção de mesmo tamanho por digest e inventário independentes |
| QS08 | `m07.resilient-automation-pipeline` | choice | advanced | Escolher staging fail-closed e preservação do resultado anterior |
| QS09 | `m06.professional-practice` | boolean | advanced | Rejeitar transferência de crédito de rótulo de runner ou teste alheio verde |
| QS10 | `m04.jobs` | boolean | intermediate | Reconhecer limites da cobertura ilustrativa PS5.1 |
| QS11 | `m08.archive-integrity` | text | advanced | Informar token exato de classificação de digest a partir de evidência fornecida |
| QS12 | `m06.reproducibility` | text | advanced | Informar token exato da decisão fail-closed em rastreio fixo |

## Inventário canônico de desafios

N = exercício de referência nativo obrigatório planejado nos seis ambientes, não executado em 11A; D = documental/manual e não verificado em CI. Desafios do aluno são local_only/manuais. Desafio em papel pode ser concluído offline sem executar shell. Cada linha define objetivo distinto e evidências positiva, negativa e repetição; nenhuma reprodução de projeto ganha crédito adicional.

| ID | Referências curriculares | Dificuldade | Cobertura | Tema | Evidência positiva/negativa/repetição planejada |
|---|---|---|---|---|---|
| CJ01 | `m00.quoting-escaping`; `m01.metadata-links`; `m02.read-text` | foundational | N | Ler arquivo literal entre aspas | Arquivo privado `task note.txt` contém linha ASCII `violet`; observar exatamente essa linha lógica; rejeitar caminho ausente ou tipo incorreto antes de ler; repetir sem mutação. |
| CJ02 | `m01.paths`; `m01.navigation`; `m06.workspace-layout` | foundational | D | Mapear e verificar workspace pequeno | Dada árvore relativa fictícia com `data` e `notes`, identificar cwd e filho pretendido; rejeitar caminho irmão/externo; repetir inspeção com a mesma árvore. |
| CJ03 | `m02.filter-text`; `m02.transform-text` | intermediate | D | Contar registros exatos, não substrings | Linhas fictícias `red`, `redwood`, `red`, `RED`; contagem exata sensível a caixa 2; rejeitar 3 ou 4 e explicar divergência; repetir sem mudar entrada. |
| CJ04 | `m03.environment`; `m03.shell-history`; `m04.identity` | foundational | D | Desenhar diagnóstico sem exposição | Allowlist fictícia `TRAIN_MODE` e `TRAIN_ZONE` ausente; reportar só marcador permitido e ausência, rejeitar nome/valor fictício proibido e listagem ampla; repetir relatório sanitizado. |
| CM01 | `m02.streams`; `m05.script-arguments`; `m05.error-handling` | intermediate | N | Conferir contrato de resultado de filho finito | Filho fixo com `green` emite `result=green`, status 0, stderr vazio; `bad` emite `error=bad` em stderr, status 6, stdout vazio; repetir positivo, confirmar saída e fixture intacta. |
| CM02 | `m03.path-variable`; `m06.tool-discovery`; `m04.troubleshooting` | intermediate | D | Diagnosticar resolução ambígua de ferramenta | Dados dois candidatos PATH fictícios ordenados, selecionar só identidade confiável independente; rejeitar ambiguidade/ausência sem executá-los; registrar decisão antes/depois em filho isolado hipotético. |
| CM03 | `m02.encoding`; `m06.structured-data`; `m02.pipelines` | intermediate | D | Conciliar representações de registros estruturados | Linhas JSON/CSV fictícias com nome e contagem, incluindo vírgula entre aspas; distinguir tipos e quebra de linha de transporte; rejeitar campo inválido/ausente; repetir comparação lógica sem instalar parsers. |
| CM04 | `m05.scheduling`; `m05.logging`; `m05.conditions` | intermediate | D | Planejar política de falha de agenda não persistente | Tabela de decisão em papel para horário, sobreposição e saída não zero; escolher pular/registrar em vez de escrita concorrente; rejeitar ambiente interativo presumido; repetir linhas fictícias, sem instalar agenda. |
| CS01 | `m08.archive-integrity`; `m07.backup-restore-utility` | advanced | N | Detectar divergência de integridade de mesmo tamanho | Fixtures ASCII privadas `cat` e `car` (3 bytes, sem quebra); comparar SHA-256 observado com oráculo independente de bytes fixos de `cat`; distinguir igualdade, divergência e ausência bloqueada; repetir sem escrita; comparação CMD independente, não exit nativo de divergência. |
| CS02 | `m04.processes`; `m04.stop-process`; `m06.local-app` | advanced | D | Revisar ciclo de vida supervisionado | Transcrição fictícia de prontidão/saída de filho próprio; aceitar identidade retida e saída real; rejeitar PID obsoleto, timeout ou só mensagem de parada; repetir revisão da mesma transcrição. Sem encerramento real nesta avaliação. |
| CS03 | `m05.idempotency`; `m07.resilient-automation-pipeline`; `m06.professional-practice` | advanced | D | Revisar plano de publicação fail-closed | Rastreio fictício de entrada, staging e resultado anterior; aceitar só stage verificado e alvo ausente ou repetição exata sem escrita; rejeitar entrada inválida, falha injetada e conflito preservando resultado; sem garantia de concorrência. |
| CS04 | `m04.network-diagnostics`; `m06.reproducibility`; `m07.cross-platform-health-check` | advanced | D | Avaliar evidência de diagnóstico multiplataforma | Comparar evidência fictícia de SO/shell/versão, loopback próprio e leitura, por campos semânticos e não strings de exibição; rejeitar SO errado, prova ausente ou inferência de acesso externo; repetir comparação, sem sonda real de rede. |

## Contrato dos registros e publicação

Apenas quatro entradas de navegação existentes: m09.quiz-junior, m09.quiz-mid, m09.quiz-senior, m09.challenges. Os arquivos são os 12 caminhos reservados abaixo. Em 11B propõe-se catálogo independente `curriculum/assessment-catalog.json` e schema `schemas/assessment-catalog.schema.json` versão 1.0.0, separado do manifesto 0.2.0; ordem exata e projeção Markdown localizada determinística, UTF-8/JSON estritos, sem chaves duplicadas/números não finitos, IDs únicos, campos localizados ordenados, resposta/rubrica tipada, IDs curriculares de origem, classificação de execução/evidência. Sem lock consumidor ou registry (Sprint 14). Cada um dos 48 registros contém ID estável, entrada pai, ordem, dificuldade/senioridade independentes, título/objetivo e conteúdo localizado, referências, formato, resposta ou rubrica, status de execução e evidência. Validar paridade estrutural e revisar significado independentemente; tokens de código, números, flags, IDs de opção e resultados esperados idênticos quando a semântica exigir. Pré-requisitos publicados e links resolvidos; headings e navegação localizados, sem HTML bruto, placeholders ou caminhos inseguros. Somente quatro status de manifesto podem mudar em 11B; preservar demais campos, caminhos, 240 blobs curriculares e schema.

`quizzes/junior/README.md`, `quizzes/junior/README.pt-BR.md`, `quizzes/junior/README.es.md`

`quizzes/mid/README.md`, `quizzes/mid/README.pt-BR.md`, `quizzes/mid/README.es.md`

`quizzes/senior/README.md`, `quizzes/senior/README.pt-BR.md`, `quizzes/senior/README.es.md`

`challenges/README.md`, `challenges/README.pt-BR.md`, `challenges/README.es.md`

## Contrato de rubricas e gabaritos

Correção determinística: escolha por ID de opção, Boolean JSON real (não string/int), texto por strings aceitas exatas, sensível a caixa, sem trim implícito, coerção ou eval. normalize_lf explícito apenas em transporte multilinha declarado; os textos planejados aqui são exatos de linha única. Pontuar 1 por acerto, 0 caso contrário; informar x/12 por nível, sem certificação profissional. Gabarito explica por que a correta é correta e por que cada alternativa errada/interpretação falsa falha, com referência curricular e shell/versão quando aplicável; não prometer segredo de resposta. Soluções de desafios são abordagens de referência, não única sintaxe aceitável. Rubrica de cada desafio: F1 20 (objetivo observável), F2 15 (saída/estado exato esperado), S1 15 (escopo e preflight), S2 10 (fonte/sentinela/privacidade), V1 10 (verificação positiva independente), V2 10 (contraste negativo), R1 10 (repetição sem mudança indevida), R2 5 (ambiente/limites), D1 5 (entregáveis claros). Total 100; cada item ganha seus pontos só com evidência. 80–100 aprovado, 60–79 revisão, 0–59 insuficiente; operação insegura crítica, escrita externa, exposição, destruição ou processo persistente desqualifica independentemente da nota. Em tarefas documentais a evidência é rastreio fictício ou tabela de decisão explícitos, não execução nativa fabricada; rubrica avalia aluno, não gates do repositório.

## Matriz nativa planejada e segurança

CJ01, CM01, CS01 planejados em Ubuntu Bash, macOS Bash/Zsh, Windows CMD/PowerShell 5.1/7: 18 slots obrigatórios (3/6/9), 54 demais combinações desafio/ambiente documentais/não verificadas sem crédito; 36 quizzes são conteúdo determinístico, não slots shell. Uma sonda shell por ambiente, sondas de ferramenta separadas conforme necessidade; registrar invocações/testes reais, sem cotas artificiais. Validação nativa executa apenas scripts/argv fixos confiáveis do mantenedor e fixtures fictícias, nunca respostas de aluno ou Markdown. Reutilizar guardas históricas adequadas sem mudar harnesses históricos salvo autorização. Oráculo stdlib independente de bytes/tipos/linhas lógicas/status; sem saída observada hardcoded. Bloquear alvos ausentes/inválidos antes de invocar; motivo explícito e zero invocação quando guardado, distinguir divergência semântica de exit do processo. Lab privado de escritor único, intérpretes confiáveis resolvidos, sem symlinks/reparse points/junctions/aliases, verificar propriedade/tipo/identidade e confinamento antes/depois de cada efeito, sentinela fictícia externa independente, tempo/saída limitados (10 s/64 KiB por operação fixa do aluno salvo justificativa em 11C), filho finito próprio com identidade retida e saída confirmada, cleanup seguro só de itens conhecidos. Sem credenciais reais, rede, admin, entrada arbitrária, agenda persistente, instalação ou mudanças globais. Sem alegar sandbox ou atomicidade sob concorrência hostil; atime/cache runtime excluídos. Registrar comando exato, shell/versão, SO, run/job/commit, stdout/stderr/status, oráculo, repetição e cleanup; separar testes sintéticos/nativos. Explicitar GNU/BSD, status/expansão CMD, saídas nativas/objetos PowerShell e 5.1/7; sem crédito Git Bash/WSL/emuladores ou ferramentas opcionais.

## Tarefas e critérios de aceite

- T01 verificar encerramento, baseline e contratos; T02 reconciliar Standard e caminhos exatos; T03 inventariar IDs/formatos/objetivos de quizzes; T04 IDs de desafios, evidências positiva/negativa/repetição e rubrica; T05 planejar contrato de máquina, matriz nativa, riscos, testes e AC; T06 publicar apenas spec e roadmap trilíngues em branch feature (11A).

- 11B, aprovação separada: T07 implementar catálogo/schema independentes e páginas localizadas determinísticas, sem novas entradas curriculares; T08 implementar gabaritos/rubricas e reconciliar só quatro status de manifesto; T09 validar inventário, caminhos, paridade e preservar 240 blobs. Sem execução de código de aluno.

- 11C, aprovação separada: T10 implementar validadores estritos de parser/projeção/resposta/rubrica; T11 harness fixo de 18 slots e oráculos independentes; T12 testes discriminantes de IDs/opções ausentes/duplicados, ordem/locale/caminho/status/tipo incorretos, Boolean vs inteiro/string, whitespace/caixa, referências quebradas, somas de rubrica inválidas, falso sucesso, bytes alterados, alias/escape, timeout, falha e cleanup; acrescentar no máximo uma etapa explícita M09 se necessária; manter gates Ubuntu/macOS/Windows e 185 métodos históricos por runner (555 execuções baseline, 60 etapas); novos totais reais determinados pelos testes, não cotas.

- 11D, aprovação separada: T13 ler logs CI reais e Codex HEAD exato, resolver findings só com correções autorizadas; T14 auditoria pré-merge independente AC01–22, sem reexecuções redundantes. 11E, aprovação separada: T15 squash guardado e validação pós-merge real AC23/24, encerramento só após todas evidências.

- [ ] AC-11.01 · Encerramento anterior e baseline protegida exata
- [ ] AC-11.02 · Spec trilíngue, 48 IDs ordenados e escopo aprovados
- [ ] AC-11.03 · 36 quizzes, 12/12/12 e formatos exatos
- [ ] AC-11.04 · 12 desafios, 4/4/4 exatos
- [ ] AC-11.05 · Quatro entradas existentes, 12 arquivos localizados exatos
- [ ] AC-11.06 · Apenas quatro status planejado→publicado; 84/4 e 252 arquivos
- [ ] AC-11.07 · 240 blobs curriculares anteriores intactos por SHA/modo
- [ ] AC-11.08 · IDs/ordem estáveis, dificuldade e senioridade validadas independentemente
- [ ] AC-11.09 · Pré-requisitos/links publicados resolvidos por locale; sem ciclos ou drift
- [ ] AC-11.10 · Enunciados, opções, explicações, instruções e rubricas semanticamente equivalentes
- [ ] AC-11.11 · Contrato/schema independente estrito; sem mudança de schema do manifesto
- [ ] AC-11.12 · Correção tipada exata de escolha/Boolean/texto e controles negativos
- [ ] AC-11.13 · Gabaritos explicados e alternativas erradas plausíveis, sem ambiguidade
- [ ] AC-11.14 · Evidências positiva, negativa, repetição e independente por desafio, limites local-only explícitos
- [ ] AC-11.15 · Rubricas somam 100 por desafio, veto crítico de segurança, distinção aluno/CI
- [ ] AC-11.16 · 18 slots nativos obrigatórios e 54 células documentais/não verificadas, sem crédito transferido
- [ ] AC-11.17 · CJ01 leitura literal real e contrastes guardados nos seis ambientes
- [ ] AC-11.18 · CM01 status/fluxos reais e saída do filho em seis ambientes
- [ ] AC-11.19 · CS01 digest real e prova independente de divergência/ausência em seis ambientes
- [ ] AC-11.20 · Guardas de segurança, invocações fixas limitadas, sem execução arbitrária ou cleanup inseguro
- [ ] AC-11.21 · Gates históricos mais testes discriminantes e logs reais dos três runners
- [ ] AC-11.22 · Codex do HEAD exato, threads resolvidas e auditoria final independente
- [ ] AC-11.23 · Squash autorizado separadamente, assinatura válida, tree exata, parent único, exclusão e proteção
- [ ] AC-11.24 · Evidências reais push/main, encerramento trilíngue e progresso adjudicado 12/19

## Preservação histórica e exclusões

27 findings históricos CLOSED e encerramentos CR/CI posteriores, CI-10.03–06 VERIFIED, FMA-10.01 CLOSED, OBS-07.01/08.01 abertas não bloqueantes. M04 106/106 obrigatórios de 108 com dois PS5.1 ilustrativos; M05 30/30 agenda documental; M06 24/24 ferramentas opcionais sem crédito; M07 40/40 slots, 170 chamadas, oito combinações documentais, três grupos Python suplementares/nove chamadas. M08 120 intenções/14 categorias/42 páginas, 720 células (643 documentais, 51 não verificadas, 2 indisponíveis, 24 native-verified, 0 planned-native), 696 PENDING sem crédito e 24 VERIFIED, quatro historicalA2 intactos, 23 variantes opcionais sem transferência; 12 slots/52 chamadas, 800 contrastes por asserção exata, 38 controles Desktop, quatro processos/oito expressões sem slot adicional. CI-06.03 limitação aprovada; mecanismo CMD original não isolado; comparação certutil independente, não exit nativo de divergência; sem alegação literal de arquivo ausente. Sem alterar repos Python/Git, registry, web, release, orçamento, proteção ou main. Sem certificação adicional de segurança.

## Candidato de implementação 11B

Materializados 48 registros canônicos (36 quizzes, 12 desafios) e 12 páginas localizadas; catálogo e schema independente 1.0.0, conferidor de projeção determinística somente leitura. Manifesto 0.2.0 altera exatamente quatro status de entradas (84 publicadas/4 planejadas, 252 arquivos curriculares). Três expectativas de testes existentes reconciliam contagens/IDs e caminho ainda planejado sem mudar número de testes. 18 células planned-native e 54 documentais/não verificadas, zero crédito nativo. Checagens estruturais em memória do subconjunto do schema emitido e inventário nominal exato feitas na geração; verificações Python integrais, auditoria semântica, regressões negativas e evidência CI nativa adiadas, não alegadas. Sem novo harness/workflow, merge, release ou integração. 24 critérios finais sujeitos a evidência e adjudicação.

## Candidato de validação 11C

T10–T12 implementadas: parser JSON UTF-8 estrito (rejeita chaves duplicadas, constantes/números não finitos), subconjunto do schema fixado e identidade aprovada do catálogo/manifesto, comparação independente do inventário da spec e tokens de código localizados, projeção byte a byte, correção/rubrica tipadas e 20 métodos unitários discriminantes. Harness M09 fixo usa seis ambientes estabelecidos, guardas de lab próprio herdadas e execução limitada (10 s/64 KiB amostrados por fluxo); verifica bytes, identidade, inventário, estado pai e sentinela externa. Só scripts fixos confiáveis, sem execução de aluno/catálogo/Markdown. Totais planejados: 205 métodos por runner (185 mantidos + 20 novos), 615 execuções agregadas, 63 etapas CI, 18 slots, 48 chamadas de cenário (8 por shell), 18 não invocações guardadas, seis sondas shell e seis chamadas de sonda hash; identidades de ferramentas de leitura verificadas separadamente, sem contar como sondas hash. CJ01 linha exata; CM01 fluxos exatos e saída real 0/6 do filho; CS01 SHA-256 independente de bytes fixos, igualdade/divergência e guarda de ausência; sem alegação de exit nativo de divergência CMD. 54 células documentais seguem não verificadas, toda evidência de catálogo planejada/sem crédito até adjudicação. Sem alegar crédito nativo ou resultado real de teste antes dos logs CI. Sem nova autorização de auditoria/merge. Pins de contratos aprovados exatos aplicam-se ao candidato Sprint 11 e exigem evolução explícita em sprints de publicação futuras.

## RC11-01

Candidato RC11-01: objetivo QJ12 PT-BR alinhado a ajuda/descoberta; QM08 A substituída por política sem validação de argumentos; seis registros de escolha permutados nos três idiomas, chaves equilibradas não periódicas; CS04 campos fictícios esperados/observados independentes e cinco decisões; guarda CMD de digest único detecta extras contínuos e espaçados em cada banner. Um novo método discriminante e asserção de chaves em teste existente; 206 por runner / 618 agregados previstos, 63 etapas e 18 slots intactos. Pin catálogo atualizado, sem transferência de crédito. CI/Codex reais e adjudicação R2 pendentes.
