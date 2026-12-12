# Sprint 14 · Fundação Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `d1f8243e1acb9c6f2630a34e87d372445599c660` · Tree `29a02edd279ab2e7206144dfac0aeb6f593953a3` · Parent `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Ruleset 28407104 · PR #14 MERGED · AC-13.24 7650246463 · AC-13.23 7644872738 · FMA-13.01-R2 7644603669 · CI 48933483400 attempt 1 SUCCESS.

Evidência histórica reutilizada, não reexecutada: 669/669 execuções unitárias (223 por runner), 63/63 etapas, 18 slots M09, 48 chamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, quatro processos/oito expressões; nove projeções Python, 27 rodadas, 108 âncoras, 189 links, 35 fontes/105 caminhos. 24/24 Sprint 13; projeto 14/19 (73,68%). Todos AC abaixo pendentes de evidência, escopo 14A somente candidato.

## 1. Escopo e fontes normativas

14A é exclusivamente documental. O guia público independente MIT permanece canônico; EN primário, paridade PT-BR e ES. Standard já materializado, ainda sem release ou integração externa. Arquitetura e Integração v1.17 (incluindo Assessment Standard v1.0), Curriculum & Learning Paths v1.1, Checklist Mestre v1.3 (gates 01/02, sobretudo 02.03/06/07/09/10/12), constituição e ADRs 0001–0009 regem esta proposta. URLs privadas do Drive não são publicadas. Release posterior, registry/perfil/links recíprocos, autoria de trilhas, website/runtime, identidade visual, apresentação README e administração exigem aprovação própria. Sem infraestrutura paga, Python/Git obrigatórios ao aluno, avaliação IA ou simulador.

Comparação somente leitura: schema 1.0.0 do registry e catalog.py no commit 40e80eecc2463679b5378c6899336bae590762f4 admitem apenas adaptadores python/git; Python precede Git. Terminal não é entrada publicada. Nome terminal-cli para futuro adaptador é proposta, não enum suportado nem mudança aprovada no registry. Manter contratos nativos, tipo reference-category, dificuldade e formatos de avaliação; extensão revisada posterior deve mapeá-los explicitamente (inclusive challenge, não coding-exercise), acrescentar após entradas publicadas e preservar pins existentes. Sem entrada placeholder, CTA ou release inventada. Trilha Junior Python Backend poderá referenciar IDs reais de guia/módulo/entrada e pin aprovado; não criar ou ativar trilha aqui.

Precedentes: releases Python v2.0.0 e Git v1.0.0 usam revisões imutáveis de conteúdo distintas (03e91ff9952f2b02293f16a11260d166eb00ea8a e 03c30438a5490d6c8f9b22dbf457a644658e042f), commits de release e tooling confiável; não copiar schemas cegamente. AC-27 do registry isola aquisição pinada somente leitura e sincronização descartável do QA offline. Esta sprint prepara apenas contrato do guia; sem escritas em outros repositórios.

[Sprint 13 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI push/main 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · [Registry catalog](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/catalog/technologies.json) · [Registry schema](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/schemas/technology-catalog.schema.json) · [Registry AC-27](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/docs/integration-qa-ac27.md) · [Python reference](https://github.com/RamonRDR/python-study-guide/blob/36e13115cac25af90f604a54983f240b5000884e/docs/specs/learning-hub-foundation/handoff.md) · [Git reference](https://github.com/RamonRDR/git-study-guide/blob/706105ee5ef51befd2282a143e7deafd256c61a8/docs/specs/project-foundation/handoff.md)

## 2. Conteúdo canônico e mapeamento do consumidor

Snapshot fonte é o commit assinado de encerramento da Sprint 13, não main flutuante: 10 módulos, 88 entradas (58 aulas, 8 projetos, 14 categorias de referência, 8 entradas de navegação de avaliações), 264 caminhos localizados, 88/0 publicados, 75 registros canônicos (36 quizzes, 12 desafios, 24 perguntas técnicas, 3 mocks) mais 8 projetos, 120 intenções/14 categorias/6 ambientes. Não contar traduções, variantes ou entradas de navegação como atividades adicionais. Preservar ordem explícita base 1 de módulo/entrada, IDs nativos exatos, mapas de locale, pré-requisitos anteriores, dificuldade/recommendedSeniority independentes. Namespace guideId + tipo de entidade + ID estável; navegação deriva da ordem do manifesto, null nas extremidades; preservar caminhos, sourceIds e propriedade (entryId para quiz/desafio/entrevista; parentEntryId e IDs de rodada para mock; categoryId e intentId/variantId para comandos). Não inferir associações nem migrar IDs. Todos os 264 arquivos curriculares e catálogos/schemas existentes permanecem byte-idênticos.

Distribuições Standard Junior/Mid-level/Senior: quizzes 12/12/12, desafios 4/4/4, perguntas 8/8/8, projetos 3/3/2, mocks 1/1/1 (30/45/60 min). Quiz 24 choice, 6 boolean, 6 text exato: reutilizar semântica de grade existente (ID de opção/bool/string aceita de tipo exato; sem coerção, trim, eval ou execução de resposta). Desafios manuais usam rubrica humana nativa e veto crítico; entrevistas C/J/V/S 0–8, mocks 0–24. Preservar soluções públicas, aprofundamentos e feedback humano; sem garantia de respostas ocultas, certificação ou agregação de proficiência. Sem alegar browser-compatible: desafios local_only, campos de evidência documental/nativa mantêm sentido original, entrevistas/mocks local_only/manual/documentary verified=false/nativeCredit=false. Cenários fixos CI não são execução do aluno nem crédito de catálogo. Preservar status/evidência de variantes e classificações do evidence-map sem promoção.

## 3. Lock externo e fronteira de confiança

Propor lockVersion exata 1.0.0, guideId terminal-cli-study-guide, revision e tree (SHA-1 integral de 40 hex minúsculos), objeto versions com manifest 0.2.0, commands/assessments/interviews/mocks cada 1.0.0, objeto blobs com os onze caminhos fixos da tabela abaixo (IDs Git blob exatos). Todos campos obrigatórios, sem extras, duplicatas, números não finitos ou fracionários, versões não suportadas, revisões mistas ou refs abreviadas/simbólicas. JSON UTF-8 estrito; subset documentado Draft 2020-12, não certificação JSON Schema geral. Lock fora do snapshot de conteúdo; fixture de referência versionada não é lock ativo. Lock inicial aponta conteúdo Sprint 13 já aprovado, nunca embute SHA futura do tooling ou release em si. Revisão integral de tooling aprovada pelo mantenedor, revisão de handoff e tag/commit de release são distintas e registradas externamente após gates reais. Sem tag ou lock ativo de site/registry agora.

Confiar em lock e checkout de tooling aprovados independentemente, banco Git local confiável e binário Git resolvido; conferir lock contra pin integral aprovado antes de adoção (lock não confiável autoconsistente não é autorização). Ler objetos brutos por ID integral com replacement objects desabilitados, sem fetch ou protocolos de rede, sem filtros/hooks de checkout ou imports do snapshot, sem executar conteúdo. Validar commit e tree solicitados, identidade recursiva completa de caminho/modo/blob, hashes Git blob e tamanhos brutos; comparar bytes de schemas suportados confiáveis e contratos semânticos exatos, não schemas fornecidos por snapshot não confiável. Identidade Git não equivale a verificação de assinatura; procedência da baseline assinada registrada separadamente. Staging só em diretório novo privado descartável de escritor único, disjunto de fonte/tooling/lock. Rejeitar symlinks, submódulos, modos de arquivo diferentes de 100644, aliases hard-link/reparse points, traversal, colisões case/prefixo, nomes reservados Windows, caracteres de controle/ambíguos e arquivos inesperados; validar caminhos POSIX relativos e pais antes de materializar. Todos arquivos fonte são dados inertes, não allowlist de execução.

| Path | Git blob SHA |
| --- | --- |
| `curriculum/manifest.json` | `8b3e22dce9d3d5719b94bdf35de56c11ee657758` |
| `curriculum/command-catalog.json` | `a76c60380bf19cf6bf9ee4f518081494d71366b5` |
| `curriculum/assessment-catalog.json` | `16735c1a0665f9983ebc54307837da562033df5a` |
| `curriculum/interview-catalog.json` | `e8ad6bd834473102b46eec2039fc425a5f8e9aae` |
| `curriculum/mock-catalog.json` | `617b883336ed645dfdbaaee1564a1962e23e6ebc` |
| `schemas/curriculum-manifest.schema.json` | `c7fa193986d5adf437b2fbb353e78fb5d3084023` |
| `schemas/command-catalog.schema.json` | `f49e46c634880bc25217c736702333e0a7be78a0` |
| `schemas/assessment-catalog.schema.json` | `de14afdbc3c5eb752d4b42e0f02eb13d9536dd7f` |
| `schemas/interview-catalog.schema.json` | `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` |
| `schemas/mock-catalog.schema.json` | `bbd6bf543e1a1cbc852a30aa3bac30c9434ea620` |
| `docs/specs/command-reference/evidence-map.json` | `d996f99f19bc20d016b089cb2b1222539785390a` |

## 4. Importação, validação e rollback

CLI de referência somente leitura proposta: python -m scripts.learning_hub_consumer --repository PATH --lock PATH (executar apenas de tooling aprovado separadamente). Aquisição Git local fora do escopo; sem rede no validador ou CI obrigatório além do checkout existente. Ambiente explícito/binário absoluto confiável, shell=False, desabilitar replacement objects e rede, rejeitar fetch parcial/promisor, limitar tempo e saída antes de alocação, conferir erros e cleanup. Tree baseline observada: 432 blobs regulares, 128 diretórios, 6.083.711 bytes, maior blob 617.794 bytes. Tetos conservadores propostos neste escopo fixo: 1024 arquivos, 16 MiB totais, 2 MiB por blob, 60 segundos por operação Git; justificar batching limitado e deadline total na 14B e testar limites sem alegar isolamento de código hostil. Rejeitar qualquer arquivo extra/ausente/alterado em staging frente ao tree integral, não só onze blobs do lock; comparar inventário fonte antes/depois sem mutá-lo; não depender de filtros de working tree ou índice Git do snapshot exportado. Retornar não zero e razão limitada sanitizada em entrada inválida, sucesso só após validação exata e cleanup seguro. Sem saída persistente, instalação, agendador, execução arbitrária ou deploy.

Reutilizar validadores puros confiáveis: validate_manifest, validate_catalog, validate_gap_adjudication, assessment strict_json/check_node/check_catalog/check_projection, interview/mock check_repository(manifest, tracked, read). Passar inventário verificado em memória/caminhos e bytes brutos; não chamar tracked_regular_files ou git ls-files no staging; adaptar orquestração no novo consumidor, manter validadores/renderers históricos intactos. Conferir cinco pares schema/catálogo e versões, relações nominais, locale/ordem, contagens, status published, projeções byte-exatas (comandos, quizzes/desafios, entrevistas, mocks), evidence map, links e fontes requeridas; usar helpers confiáveis Markdown/caminho quando adequados. Resolver links/assets locais no mesmo pin; não buscar referências externas, não tratar Markdown/HTML como executável. Site futuro possui sanitização, renderização, fallback acessível e progresso local por ID/revisão, nunca requisições GitHub por visitante ou shell servidor. Sem runtime habilitado. Qualidade semântica continua revisão humana separada.

Teste de rollback local/sintético: validar A aprovado, tentar B com lock/snapshot errado/ausente/alterado e comprovar A retido; validar B sintético distinto explicitamente permitido, selecionar B só após PASS, reselecionar A e comprovar identidade bytes/inventário. Sem ativação produção, lock mutável de site ou deploy; modelar seleção como estado local de teste apenas. Testar pin integral real Sprint 13 pelo histórico do checkout existente; exigir objeto presente, nunca fetch no validador; se checkout raso do CI não o contiver, planejar aquisição de histórico limitada em 14C com aprovação explícita, falhar fechado na ausência. Sem alegação de rollback real ou atomicidade sob concorrência hostil.

## 5. Entregáveis e gates das fases

T01–T06 (14A): verificar baseline assinada/encerramento, normas e precedentes somente leitura; definir inventário, fronteira, contrato, plano e critérios; três specs e três roadmaps apenas, um commit inglês, sem PR. T07–T09 (14B): novos schemas/revision-lock.schema.json, tests/fixtures/learning-hub/reference-lock.json, scripts/learning_hub_consumer.py, integration-contract e handoff localizados neste diretório; sem runtime novo ou mutação de currículo/validadores existentes. Contrato/handoff distinguem pin de referência de tooling/release futuros revisados; documentar CLI exata e exemplos apenas como dados. T10–T12 (14C): testes discriminantes tests/test_learning_hub_consumer.py e adaptação mínima necessária do workflow existente se precisar de histórico; sem cota de testes; preservar 223 métodos históricos por runner e 63 etapas existentes, documentar etapa adicional necessária em vez de ocultá-la. Snapshot pinado real, lock/schema/identidade/caminho/tamanho/timeout/relações estritos, arquivos ausentes/extras/alterados, fixtures negativas e repetição/rollback, sem executar snapshot ou mutar fonte. Abrir PR Draft, registro trilíngue, Codex no HEAD exato e ler logs concluídos dos três SOs. T13–T14 (14D): auditoria independente separada e AC-14.01–22, paridade semântica, eficácia dos testes, pin real e evidências, HOLD em findings. T15 (14E): autorização explícita Ready/Codex/squash protegido, main assinada, tree exato, pai, exclusão branch e CI real push/main; AC-14.23–24 só então. Cada fase autorização separada; sem correções/reexecuções automáticas.

## 6. Política de riscos e evidências

Riscos: revisão mista/confusão de confiança → lock externo integral e código confiável independente; ataque de caminho/modo/tamanho → falhar fechado antes de escrever; drift de schema → schemas confiáveis exatos mais semântica; histórico raso incompleto → aquisição controlada explícita ou HOLD; ativação parcial → validar antes de selecionar e rollback sintético; compatibilidade inflada → preservar rótulos documentais e escopo exato; acoplamento → só revisão de adaptador futura. Preservar OBS-12.01/OBS-13.01, OBS-07.01/08.01, exceção de cobertura CI-06.03, dois casos ilustrativos PS5.1, CMD ver/metadados de arquivo em vez de invocação certutil/reconstrução de banners localizados, agendamento documental, sem crédito WSL/Git Bash/emulador, escritor único não sandbox de concorrência hostil, exclusões atime/cache runtime. Zero crédito nativo novo.

## 7. Critérios de aceite

- [ ] AC-14.01 Baseline assinada e encerramento Sprint 13 verificados
- [ ] AC-14.02 Três specs, escopo, fontes e separação de fases
- [ ] AC-14.03 264 caminhos por SHA/modo; subconjuntos históricos 255/252/240
- [ ] AC-14.04 Manifesto 0.2.0 Standard 10/88/264, 88/0, tipos exatos
- [ ] AC-14.05 75 avaliações, 8 projetos, 120 intenções/14 categorias e distribuições
- [ ] AC-14.06 IDs nativos exatos, ordem, locale e associações tipadas; sem mapeamento inventado
- [ ] AC-14.07 Schema lock externo 1.0.0 forma estrita, versões e 11 blobs
- [ ] AC-14.08 Lock referência aponta pin/tree real Sprint 13, não ativo nem autorreferente
- [ ] AC-14.09 Tooling e bytes schema confiáveis independentes, sem executar snapshot
- [ ] AC-14.10 Identidade Git bruta, sem replacement/fetch/filter, falhar fechado em objeto ausente/misto
- [ ] AC-14.11 Tree integral caminhos/modos/hashes, confinamento estrito e rejeição de colisões
- [ ] AC-14.12 Consumo limitado, timeout, saída e diagnósticos sanitizados
- [ ] AC-14.13 Staging isolado inventário exato; ausente/extra/alterado rejeitado; fonte preservada
- [ ] AC-14.14 Validação semântica estrita de manifesto/catálogos/schemas/evidence-map confiáveis
- [ ] AC-14.15 Projeções determinísticas exatas e validação de referências internas
- [ ] AC-14.16 Semântica quiz, rubricas manuais e classificação de execução preservadas
- [ ] AC-14.17 Três contratos e handoffs localizados; distinção release/tooling/conteúdo
- [ ] AC-14.18 Positivo pinado real, negativos discriminantes, repetição e rollback sintético
- [ ] AC-14.19 223 métodos históricos/runner e 63 etapas preservados; evidências nativas e ressalvas
- [ ] AC-14.20 Sem ativação registry/site/runtime/release ou crédito nativo novo; responsabilidades explícitas
- [ ] AC-14.21 CI real concluído três SOs, comparações nominais e testes discriminantes
- [ ] AC-14.22 Codex PASS no HEAD exato e Final Pre-Merge Audit independente
- [ ] AC-14.23 Squash protegido explícito com main assinada, tree/pai exatos e exclusão branch
- [ ] AC-14.24 CI real pós-merge e encerramento oficial trilíngue 24/24
