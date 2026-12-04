# Sprint 07 · Scripts de shell e automação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: Sprint 07A aprovada, somente documentação. 07B–07E exigem aprovação separada. Ainda não há implementação nem evidência nativa M05.

## Escopo e baseline

Main `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · Tree `a8639a31b0054a44041f83edc32489161844f8d4` · Manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c` · [RC06-16](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Preservar 10 módulos, 88 IDs, 264 caminhos reservados, 117 blobs de aulas existentes, 39 publicados / 49 planejados, Standard e contrato 0.2.0. M05 tem 10 aulas intermediárias existentes (senioridade recomendada mid-level), pré-requisitos M02/M03/M04. Entregar 30 arquivos localizados e 300 seções ordenadas somente na 07B; meta 49 publicados / 39 planejados e 147 arquivos de aulas. Sem novos IDs, mudanças de dependências, avaliações, projetos, release, integração com site ou infraestrutura.

[Manifest](../../../curriculum/manifest.json) · [Roadmap](../../roadmap.pt-BR.md) · [Contract 0.2.0](../project-foundation/contracts/README.pt-BR.md) · [Constitution](../project-foundation/constitution.pt-BR.md) · [M04](../processes-permissions/README.pt-BR.md).

## Currículo canônico

| ID | Título | Objetivo | Pré-requisitos |
|---|---|---|---|
| `m05.script-basics` | Estrutura de scripts | Reconhecer pontos de entrada e requisitos do interpretador | `m02.encoding`, `m03.environment-diagnostics`, `m04.troubleshooting` |
| `m05.script-arguments` | Argumentos e entrada | Validar argumentos de scripts e tratar entradas ausentes | `m05.script-basics` |
| `m05.conditions` | Condicionais | Expressar decisões com condições explícitas e verificações de status | `m05.script-arguments` |
| `m05.loops` | Laços e iteração | Iterar sobre registros descartáveis com comportamento previsível | `m05.conditions` |
| `m05.functions` | Funções e reutilização | Organizar lógica reutilizável com entradas e resultados explícitos | `m05.loops` |
| `m05.error-handling` | Tratamento de erros | Tratar falhas sem mascarar status de saída | `m05.functions` |
| `m05.logging` | Logs e observabilidade | Registrar eventos úteis sem dados sensíveis | `m05.error-handling` |
| `m05.idempotency` | Idempotência e simulação | Projetar operações repetíveis e prever efeitos | `m05.logging` |
| `m05.scheduling` | Conceitos de agendamento | Comparar modelos de agendamento sem instalar tarefas persistentes | `m05.idempotency` |
| `m05.portable-automation` | Automação portável | Separar intenção lógica de implementação por shell e testar premissas | `m05.scheduling` |

## Cobertura representativa

Cinco cenários funcionais fixos por ambiente: Bash Linux, Bash macOS, Zsh macOS, Windows CMD, Windows PowerShell 5.1, PowerShell 7. Total 30 slots nativos planejados: Ubuntu 5, macOS 10, Windows 15. Todos os 30 obrigatórios no plano aprovado; um cenário pode ter várias invocações positivas/negativas limitadas, não slots curriculares extras. Registrar execuções reais, evidências e falhas separadamente. Não multiplicar contagens por idioma ou testes sintéticos. Runtime indisponível, cleanup inseguro ou falha de oráculo obrigatório bloqueia o gate. Exceção material de escopo exige autorização explícita e documentação, nunca skip silencioso ou substituição.

- S1 · Estrutura e argumentos (script-basics, script-arguments): interpretador confiável explícito e script fixo; argumento válido gera resultado esperado, argumento obrigatório ausente falha com saída não zero esperada e mensagem limitada.
- S2 · Controle de fluxo (conditions, loops, functions): registros descartáveis finitos; condição explícita, iteração limitada e função reutilizável ou subrotina CMD produzem resultado exato, incluindo ramo contrastante.
- S3 · Erros e logs (error-handling, logging): falha benigna deliberada permanece não zero; registros fixos de evento/categoria não expõem segredo, ambiente bruto, caminho privado ou identificador. Demonstrar sucesso normal separadamente; distinguir exit code nativo de falha de cmdlet.
- S4 · Idempotência e dry run (idempotency): fixture privada, simulação mantém estado intacto; primeira operação real cria ou atualiza somente fixture aprovada, segunda produz mesmo estado pretendido sem mutação adicional. Conferir bytes/inventário e cleanup; rejeitar alvos inesperados.
- S5 · Portabilidade (portable-automation): mesma pequena tarefa lógica e resultado esperado em implementações próprias de cada shell, incluindo argumento fixo com espaços e premissas explícitas de quoting, encoding e status; sem sintaxe universal ou equivalência por alias.

Agendamento (m05.scheduling) somente documental: comparar conceitos de cron, launchd e Agendador de Tarefas do Windows, horários, ambiente, logs, sobreposição e falhas com agendas fictícias. Sem executar comandos de agendamento, tarefas persistentes, serviços em segundo plano ou armazenamento de credenciais; sem homologação nativa.

## Segurança e limites de execução

Usar apenas Python biblioteca padrão para QA dos mantenedores, scripts/argv fixos e interpretadores confiáveis verificados, tempo/saída limitados, status explícitos e saída/estado de fixture esperados. Reusar controles existentes adequados, diretórios descartáveis novos e privados, nomes fixos e entradas fictícias; sem strings arbitrárias de shell ou eval, extração/execução de Markdown, rede externa, segredos reais, elevação, mudanças de política de execução, configuração de sistema ou exclusão ampla. Verificar fixture regular própria e confinamento; rejeitar links/reparse points, entradas inesperadas ou substituição antes de mutar; cleanup apenas de artefatos próprios conhecidos, falhar de forma fechada em estado incerto. Evitar novo supervisor de processos ou framework diagnóstico salvo risco/evidência material e escopo aprovado separadamente. Subrotina CMD, função POSIX e função PowerShell são mecanismos distintos; sem alegar compatibilidade sem prova. Ensinar precondições locais e alternativas seguras; Git Bash/WSL/emuladores não certificados.

## Plano de implementação e tarefas

- 07A / T01–T03: conferir baseline e governança, consolidar encerramento Sprint 06 nos três idiomas, registrar esta especificação, plano, tarefas e critérios. Apenas documentação; sem editar aulas, manifesto, testes, scripts ou workflow.
- 07B / T04–T06: após aprovação, escrever 10 aulas EN e equivalentes PT-BR/ES, 30 arquivos com 10 seções ordenadas não vazias cada; verificar links locais, títulos/objetivos canônicos, exemplos e segurança. Somente após todos os arquivos existirem, alterar exatamente os dez registros M05 para published; adaptar expectativas documentais existentes apenas se autorizado separadamente.
- 07C / T07–T09: após aprovação, implementar cinco cenários fixos em cada um dos seis ambientes e regressões unitárias mínimas discriminantes, incluindo entrada negativa, status de falha, ausência de mutação e guardas de cleanup. Preservar gates anteriores; adicionar uma etapa M05 ao CI e regressão curricular/localização conforme necessário. Sem cota artificial de unitários ou subprocessos; registrar contagens reais. Abrir PR candidato draft apenas no escopo autorizado.
- 07D / T10–T12: ler logs reais dos três runners, conferir HEAD/tree exatos, Codex Review, corrigir findings materiais somente com aprovação, Final Pre-Merge Audit separada AC-07.01–22. Evitar ciclos diagnósticos especulativos; reconsiderar mudança material de cobertura apenas com autorização explícita.
- 07E / T13–T14: autorizar squash separadamente com expected HEAD após auditoria; validar tree real da main, parent único, assinatura, exclusão da branch, ruleset e CI pós-merge; registrar encerramento 24/24 somente com evidências.

## Critérios de aceite

- [ ] AC-07.01 · Encerramento Sprint 06 consolidado com evidências reais
- [ ] AC-07.02 · Baseline exata e governança preservadas
- [ ] AC-07.03 · Especificação, plano e tarefas trilíngues aprovados
- [ ] AC-07.04 · Dez IDs canônicos M05 existentes preservados
- [ ] AC-07.05 · 30 arquivos de aulas localizados presentes
- [ ] AC-07.06 · 117 blobs de aulas anteriores idênticos
- [ ] AC-07.07 · Paridade estrutural e semântica material EN/PT-BR/ES
- [ ] AC-07.08 · Títulos, objetivos, ordem e pré-requisitos canônicos
- [ ] AC-07.09 · 264 caminhos reservados preservados
- [ ] AC-07.10 · Inventário Standard intacto
- [ ] AC-07.11 · Contrato 0.2.0 intacto
- [ ] AC-07.12 · 49 publicados / 39 planejados somente após materialização
- [ ] AC-07.13 · Estrutura de scripts e argumentos demonstrados por S1
- [ ] AC-07.14 · Condicionais, laços finitos e reutilização demonstrados por S2
- [ ] AC-07.15 · Status de falha preservado por S3
- [ ] AC-07.16 · Logs sanitizados demonstrados por S3
- [ ] AC-07.17 · Idempotência e dry run sem mutação demonstrados por S4
- [ ] AC-07.18 · Agendamento somente documental, sem tarefas persistentes
- [ ] AC-07.19 · Intenção portável específica por shell demonstrada por S5
- [ ] AC-07.20 · Segurança, oráculos representativos estritos, cleanup e regressões negativas
- [ ] AC-07.21 · CI real nos três runners, 30 cenários nativos obrigatórios e regressões anteriores
- [ ] AC-07.22 · Codex no HEAD exato e auditoria final independente
- [ ] AC-07.23 · Squash explicitamente autorizado
- [ ] AC-07.24 · Validação pós-merge real e encerramento oficial

## Evidências e governança

Todos os critérios permanecem pendentes até adjudicação nos gates respectivos. Registrar versão real do shell, cenário fixo e status/resultado esperado; distinguir revisão de fonte, métodos sintéticos e execução nativa real. Manter os 142 métodos unitários históricos por runner e gates nativos anteriores; não alegar contagens futuras como realizadas. Ruleset 28407104, checks obrigatórios estritos, histórico linear, sem bypass, sem push direto na main, somente squash, resolução de threads, sem auto-merge. Conventional Commits em inglês. Sem release ou próxima sprint sem autorização separada.

## Candidato Sprint 07B–07C (RC07-01; substitui status de implementação pendente da 07A)

07B materializou 30 arquivos localizados M05 com 300 seções ordenadas, 294 ocorrências de links locais e 81 ocorrências de blocos de código; os 117 blobs de aulas anteriores ficaram idênticos. Apenas dez status M05 no manifesto mudaram para published (49 publicados / 39 planejados, 147 arquivos de aulas); três expectativas curriculares existentes foram ajustadas sem acrescentar métodos. 07C acrescenta um harness fixo M05, seis métodos sintéticos de regressão, grupo de localização M05 e uma etapa de workflow. Nenhuma mudança de aula, manifesto, harness M00–M04 ou método de teste anterior na 07C. Reusar resolução confiável de runtime, laboratório privado, checagem exata de fixtures e execução limitada de filho direto do M04; sem novo supervisor de processos. Materializar scripts ASCII fixos (CMD CRLF, POSIX LF, arquivo de script PowerShell; sem alterar política); domínio fixo de entradas, sem executar Markdown. S1 válido/ausente, S2 registros finitos com ramo contrastante e função/subrotina, S3 sucesso/falha com streams separados exatos e distinção explícita entre falha nativa e erro terminante no PowerShell, S4 criação real se ausente de result.txt própria, checagens de dry run e repetição (bytes, identidade, inventário, tamanho e metadados de escrita; atime e cache de runtime excluídos), S5 argumento fixo entre aspas e entrada ausente. S4 rejeita alvo desconhecido/conflitante antes do launch; noclobber POSIX e CreateNew PowerShell acrescentam proteção, CMD depende de ausência conferida e laboratório novo privado com único escritor, não atômico contra mudanças concorrentes hostis. Fixture usa ready mais LF (CMD CRLF); fixture nativa representativa, não execução do exemplo manual da aula. Sondas de versão separadas das contagens principais; agendamento permanece só documental. Esperado pela fonte: 30 slots obrigatórios (5/10/15), 68 invocações de cenário (11/22/35) mais seis sondas de versão, 148 métodos por runner / 444 agregados (142 históricos mais seis M05 por runner), 51 etapas de workflow. Contagens planejadas, não evidência PASS. Sem alegar execução local ou nativa de testes nesta etapa. Falha obrigatória de runtime, stream, fixture, cleanup ou outra bloqueia gate. Sem exceção de cobertura ou mudança de política. Findings anteriores permanecem encerrados sob baseline preservada e sujeitos aos gates reais de regressão. PR draft, CI/Codex no HEAD exato e auditoria independente exigidos antes de squash autorizado separadamente.
