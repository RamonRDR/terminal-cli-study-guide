# Sprint 15 · QA curricular final

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `5efb1615bc86330c8740594371e025d20c4ded6d` · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Parent `d1f8243e1acb9c6f2630a34e87d372445599c660` · Ruleset 28407104 · PR #15 MERGED · [Closure 7658837715](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658837715) · [AC-14.23 7658542331](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658542331) · [FMA R4 7658487704](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658487704) · [RC14-07 7657727106](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7657727106) · [push/main 49017621626](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49017621626) attempt 1 SUCCESS.

## 1. Escopo e fontes normativas

15A é somente candidata de planejamento. EN primário, paridade semântica PT-BR e ES, guia MIT independente, perfil Standard. 15/19 encerradas (78,95%); Sprint 15 não aceita. Sem mudanças curriculares, testes, PR, release ou integração em 15A. Fontes normativas consultadas por título/versão; URLs privadas do Drive excluídas.

Architecture & Integration v1.17; Learning Hub Assessment Standard v1.0; Curriculum & Learning Paths v1.1; Master Checklist v1.3 (01, 02, 05; AC-FIN-01/02/05); constitution CONST-01–12; ADR 0001–0009; Sprint 14 integration contract and handoff.

[Constitution](../project-foundation/constitution.pt-BR.md) · [ADRs](../../adr/README.pt-BR.md) · [Roadmap](../../roadmap.pt-BR.md) · [Contract](../learning-hub-foundation/integration-contract.pt-BR.md) · [Handoff](../learning-hub-foundation/handoff.pt-BR.md).

## 2. Inventário e evidências herdadas

Inventário de planejamento observado no manifesto/tree e catálogos: 88 IDs únicos, 264 caminhos exatos distintos, todos publicados; 87 relações anteriores de entradas, 11 de módulos; 120 intenções/720 variantes, 75 avaliações e oito projetos. Inspeção de uma entrada EN por módulo e dos títulos de seções da primeira aula PT-BR/ES para planejar a revisão; não é auditoria semântica dos 264 arquivos. Distribuições Junior/Mid-level/Senior: quiz 12/12/12, desafio 4/4/4, pergunta 8/8/8, projeto 3/3/2, mock 1/1/1 (30/45/60).

| ID | Módulo | IDs | Caminhos | Pré-requisitos |
| --- | --- | ---: | ---: | --- |
| M00 | Primeiros passos e fundamentos | 8 | 24 | — |
| M01 | Sistema de arquivos e navegação | 8 | 24 | M00 |
| M02 | Pipelines, redirecionamento e texto | 7 | 21 | M01 |
| M03 | Ambiente e configuração | 7 | 21 | M00 |
| M04 | Processos, permissões e diagnóstico | 9 | 27 | M01, M03 |
| M05 | Scripts de shell e automação | 10 | 30 | M02, M03, M04 |
| M06 | Ferramentas de desenvolvimento e CLI profissional | 9 | 27 | M05 |
| M07 | Projetos práticos | 8 | 24 | M01 |
| M08 | Referência de comandos | 14 | 42 | — |
| M09 | Prática e entrevistas técnicas | 8 | 24 | M00 |
| Total | | 88 | 264 | 11 |

Evidência histórica reutilizada, não reexecutada: 840/840 (223 historical + 57 Sprint14 per runner, 669 + 171 aggregate), 63/63; Ubuntu 150771381315, macOS 150771381034, Windows 150771381374. 264/264 curricular SHA/mode, 11 pinned blobs, 5 catalog/schema pairs, 36 historical scripts/tests. Reference pin 432/128/6083711; 390 schema-only, 27 contextual, 51 prior, 27 title, 36 nested and 45 entity negatives; 48 nested extractions, 36 entity target entries/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help, exact projections, independent reader, synthetic A-B-A. M08 12/52; M09 18/48/18/6/6; 800 PS, 38 Desktop, 4 processes/8 expressions. Seven Sprint14 threads resolved.

## 3. Matriz rastreável

Gerar matriz rastreável em leitura a partir do manifesto exato, não um segundo catálogo canônico. 88 linhas por moduleId/entryId, com tipo/ordem/pré-requisitos/objetivo e caminho+blob+modo EN/PT-BR/ES, seção/linha ou âncora estável, paridade semântica, terminologia, intenção/segurança dos exemplos, destinos de navegação, IDs de evidência, estado, finding, responsável/data e ressalvas. Cada um dos 264 arquivos recebe leitura e parecer semântico; distinguir PASS mecânico herdado de PASS semântico humano. Expandir linhas relacionadas para 120 intenções (720 variantes com estado/evidência próprios), 75 avaliações e oito projetos; registrar sourceIds, entryId/parentEntryId, IDs de rodadas, rubrica/resposta, proprietário da projeção e ocorrência por idioma. Deduplicar IDs canônicos, não obrigações por idioma. Exemplo m00.terminal-concepts: caminhos derivados do manifesto, três conjuntos de seções (Objective/Objetivo, Prerequisites/Pré-requisitos/Prerrequisitos, Concepts/Conceitos/Conceptos, Exemplos, Resultados esperados, Erros comuns, Segurança, Atividade guiada, Resumo, Navegação); títulos observados são evidência estrutural apenas, estado semântico PENDING. Para M07 usar estrutura de projeto; M08 operações/variantes; M09 estrutura específica de avaliação, sem impor seções de aula. Estado PENDING/PASS/HOLD/N/A justificado (N/A só em dimensão inaplicável, nunca para esconder página não lida); localizar artefato/blob e evidência por decisão.

## 4. Revisão baseada em riscos

Priorizar R1 segurança e correção técnica (operações destrutivas, caminhos/links, quoting, encoding, propriedade de processo, permissões, credenciais); R2 paridade semântica e pedagogia (equivalências enganosas, pré-requisitos, saídas, explicações, rubricas, dificuldade versus senioridade); R3 divergência de evidência (projeções geradas, fontes de referências/avaliações, alegações reais de shell/versão); R4 navegação/terminologia/coerência editorial. Revisar todas as linhas; prioridade muda sequência, não cobertura. Usar fonte canônica e documentação independente de plataforma quando alegação técnica material incerta; links externos não certificados quanto à disponibilidade. Comparar intenção, argumentos/quoting/status, saídas esperadas e falhas; nunca executar exemplos arbitrários nem exigir administrador. Seis ambientes nativos: Ubuntu Bash, macOS Bash/Zsh, Windows CMD/Windows PowerShell 5.1/PowerShell 7. Windows Terminal é emulador; Git Bash/WSL não testados pelos rótulos. Preservar CI-06.03 e dois slots ilustrativos PS5.1, alternativas CMD ver/metadados, agendamento documental, ferramentas opcionais, OBS-07.01/08.01/12.01/13.01, local_only/manual/documentary/unverified sem promoção de crédito nativo; único escritor, exclusões atime/cache, rollback sintético, deadline cooperativo e gramática limitada. Sem garantia exaustiva de compatibilidade ou sanitização. PASS histórico não prova semântica universal.

## 5. Tarefas e gates por fase

T01–T06 / 15A: conferir baseline, normas, inventário, riscos, matriz e AC; somente seis arquivos documentais em branch dedicada, commit inglês, sem PR. T07–T10 / 15B: revisão semântica em leitura de todos os 264 arquivos e registros relacionados, autorizada separadamente; produzir matriz/relatório QA localizado na branch somente se autorizado; sem correções. Gate B exige cobertura e todos findings com ID, severidade, caminho/linha, esperado/observado, evidência, idiomas/registros afetados e escopo mínimo sugerido; alegação material incerta HOLD. T11–T14 / 15C: aprovar separadamente findings consolidados e arquivos exatos antes de mudar currículo; se nenhum, candidato só de evidência. Por padrão preservar todos paths/blobs curriculares, catálogo/schema/lock/scripts históricos; exceção necessária exige SHA/modo antigo/novo, razão, paridade, dependências fonte canônica/projeção, oráculo independente e regressão positiva/negativa focada, com aceite explícito. Nunca editar pin histórico ou mover tags; novo pin canônico de release exige autorização posterior. Testes novos apenas para risco material descoberto, sem cota artificial. PR Draft com matriz, diff e evidências; validadores/checks existentes em leitura, projeções regeneradas só de fonte alterada autorizada; sem edição manual de projeção gerada. T15–T18 / 15D: logs reais três runners e Codex no HEAD exato, adjudicar threads após prova, FMA independente; HOLD em falha/divergência/finding aberto, sem retry automático. T19–T21 / 15E: Ready se necessário com autorização separada (conferir Codex disparado), squash guardado, main assinada/tree/pai único, proteção e exclusão da branch; CI real push/main, fechamento 24/24. Preservar Sprints16–18, registry, outros guias, website, produção, administração, orçamento, releases/tags. Sem serviço pago ou IA/runtime. Reutilizar evidência intacta por SHA e identidade exata CI; não reabrir findings históricos sem evidência nova. Zero crédito nativo novo. Distinguir resultados históricos, planejados, efetivamente executados e parecer humano; sem N/A em gates obrigatórios.

## 6. Oráculos e findings

Oráculos: manifesto/tree e catálogo/schema canônico para contagens estruturais, validadores/renderers confiáveis existentes para projeções determinísticas e propriedade exata, mapa de evidência e assertions de métodos fixados com logs reais para crédito nativo/subcasos, documentação de plataforma e revisor independente para semântica. Positivos exigem destinos/saídas válidos reais e negativos rejeição pelo motivo exato, não só não zero. Findings QA15-NNN: BLOCKER (inseguro/incorreto ou gate obrigatório quebrado), MAJOR (lacuna material semântica/paridade), MINOR (editorial não material), OBS (limitação aceita somente com justificativa); BLOCKER/MAJOR HOLD até correção comprovada, MINOR requer disposição, sem waiver implícito. Preservar sete threads fechadas. Entrega 15B é relatório candidato, não PASS final de AC; 15D revisa independentemente cobertura/evidência antes do aceite.

## 7. Critérios de aceite

Todos os 24 critérios aguardam evidências por fase; 15A não os marca aceitos.

| AC | Evidência exigida | Estado |
| --- | --- | --- |
| AC-15.01 | Baseline assinada, encerramento e governança protegida verificados; sem divergência. | PENDING |
| AC-15.02 | Normas vigentes, paridade da especificação e escopo autorizado; registro de conflitos de fontes/versões. | PENDING |
| AC-15.03 | 10 módulos, 88 IDs publicados únicos, 264 caminhos exatos, sem ausências/extras ou planejados; registro SHA/modo. | PENDING |
| AC-15.04 | Matriz completa: 88 linhas de entrada × 3 idiomas; cada caminho/seção com localização e estado; nenhuma linha sem avaliação. | PENDING |
| AC-15.05 | 58 aulas: 174 arquivos localizados, dez seções obrigatórias em ordem e objetivos/resultados significativos. | PENDING |
| AC-15.06 | 8 projetos: 24 arquivos; requisitos, fixtures seguras, entregáveis, falhas, rubrica e limpeza alinhados. | PENDING |
| AC-15.07 | 11 relações de módulos e 87 de entradas válidas e anteriores; progressão e pré-requisitos autossuficientes revisados semanticamente. | PENDING |
| AC-15.08 | Sentido EN/PT-BR/ES, terminologia, tokens de código, ressalvas e intenção didática alinhados; sem tradução literal forçada. | PENDING |
| AC-15.09 | Anterior/índice/próximo, idiomas e referências cruzadas correspondem aos IDs/idioma, extremos corretos e destino/âncora local. | PENDING |
| AC-15.10 | Exemplos ensinam intenção, sintaxe, saída e status reais; revisão semântica de todos, mapear casos representativos comprovados, sem execução arbitrária. | PENDING |
| AC-15.11 | Segurança/menor privilégio: dados fictícios, workspace/processo próprio descartável, quoting, caminhos, limpeza e alertas destrutivos. | PENDING |
| AC-15.12 | Matriz de compatibilidade: cada alegação material mapeada a shell/SO/versão/estado/evidência; ilustrativo/não verificado nunca promovido. | PENDING |
| AC-15.13 | 120 intenções, 14 categorias, 720 variantes, 42 páginas; revisar efeitos, ressalvas, fontes e estados; projeções exatas. | PENDING |
| AC-15.14 | 36 quizzes: 12/12/12, 24 escolha/6 booleanos/6 texto, respostas tipadas corretas, explicações, distratores e fontes alinhadas. | PENDING |
| AC-15.15 | 12 desafios 4/4/4 e 8 projetos 3/3/2; objetivos, rubricas humanas, veto crítico, dificuldade distinta de senioridade; sem alegação de runtime. | PENDING |
| AC-15.16 | 24 perguntas 8/8/8: enunciados autossuficientes, respostas-modelo, erros, aprofundamento e C/J/V/S 0–8 ancorados aos objetivos. | PENDING |
| AC-15.17 | 3 mocks 1/1/1, 30/45/60 min, três rodadas cada, tempos coerentes, C/J/V/S 0–24 e veto crítico; manual/documental. | PENDING |
| AC-15.18 | 75 registros canônicos e 8 projetos, todos IDs fonte/propriedade/idiomas/versões e 24 páginas de avaliação reconciliados; cinco schemas e projeções. | PENDING |
| AC-15.19 | Lock de referência e fronteira do consumidor confiável preservados; sem repin/ativação ou crédito/execução nova; evidência de pin e A-B-A mantida. | PENDING |
| AC-15.20 | Registro completo de findings, OBS e ressalvas; bloqueantes resolvidos e retestados ou HOLD; sem exceção silenciosa. | PENDING |
| AC-15.21 | CI do PR candidato exato nos três runners; preservar 840 métodos baseline/63 etapas; acréscimos justificados, logs reais e evidência nativa. | PENDING |
| AC-15.22 | Codex no HEAD exato, threads adjudicadas, auditoria final independente da matriz, diff autorizado, oráculos e ressalvas. | PENDING |
| AC-15.23 | Squash protegido autorizado separadamente, main assinada, tree exata, pai único baseline, exclusão da branch e ruleset intacto. | PENDING |
| AC-15.24 | Logs reais push/main, evidência completa e encerramento trilíngue 24/24; sem release ou ativação externa. | PENDING |
