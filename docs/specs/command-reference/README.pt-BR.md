# M08 · Referência de comandos: especificação Sprint 10

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo exclusivamente de planejamento; publicação e execução exigem autorização separada.

## Escopo e baseline imutável

Sprint 09 CLOSED em 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 squash assinado, parent único, tree aprovada idêntica, branch excluída automaticamente, main protegida e Ruleset 28407104 intacto. CI real pós-merge tentativa 1 SUCCESS: 498/498 unitários (166 por runner), 57/57 etapas, 40/40 slots nativos M07, 170 chamadas, seis sondas shell, 40 registros de evidência; oito combinações documentais sem crédito nativo; três grupos Python separados/nove chamadas/três sondas. M00–M06 preservados, M04 106/106 de 108 planejados com dois PS5.1 ilustrativos, M05 30/30 agendamento documental, M06 24/24. 174 aulas anteriores mais 24 arquivos localizados M07/240 seções = 198, 66 publicados/22 planejados, 88 IDs/264 caminhos, Standard 0.2.0. 27 findings históricos CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; causa interna CMD não isolada; OBS-07.01/OBS-08.01 OPEN não bloqueantes. Todas ressalvas anteriores preservadas; sem revisão de segurança Codex separada. 10/19 marcos aceitos (incluindo discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A só planejamento: 14 categorias M08 existentes/120 IDs de intenção propostos, 42 futuros arquivos localizados, catálogo/schema canônicos independentes, 720 classificações de compatibilidade planejadas, 12 slots nativos complementares propostos compactação/hash (2/4/6). 80 publicados/8 planejados e 240 arquivos curriculares localizados são metas só após 10B; sem materialização M08, código ou CI na 10A. 24 critérios pendentes. 10B–10E com autorizações separadas.

## Inventário canônico de IDs estáveis propostos

O manifesto fixa as 14 categorias e quantidades; os IDs de intenção abaixo são propostos para aprovação 10A, não registros publicados ou comandos. Uma intenção conta uma vez independentemente de variantes ou idiomas. ID estável = m08.<categoria>.<operação>. IDs de navegação existentes intactos.

### Ajuda e descoberta de comandos (8)

`m08.command-discovery` · M00 help-discovery; M06 S1

1. `m08.command-discovery.locate-command` · Localizar comando
2. `m08.command-discovery.identify-command-kind` · Identificar tipo de comando
3. `m08.command-discovery.list-command-candidates` · Listar candidatos de comando
4. `m08.command-discovery.view-usage` · Consultar uso
5. `m08.command-discovery.read-help` · Ler ajuda detalhada
6. `m08.command-discovery.find-help-topic` · Buscar tópico de ajuda
7. `m08.command-discovery.inspect-command-version` · Consultar versão do comando
8. `m08.command-discovery.resolve-alias` · Resolver alias

### Sistema de arquivos e navegação (12)

`m08.filesystem-navigation` · M01 paths/navigation/listing; M06 S2; M07 P01/P07

1. `m08.filesystem-navigation.current-directory` · Diretório atual
2. `m08.filesystem-navigation.change-directory` · Mudar diretório
3. `m08.filesystem-navigation.parent-directory` · Ir ao diretório pai
4. `m08.filesystem-navigation.home-directory` · Ir ao diretório pessoal
5. `m08.filesystem-navigation.list-directory` · Listar diretório
6. `m08.filesystem-navigation.list-hidden` · Listar itens ocultos
7. `m08.filesystem-navigation.list-recursive` · Listar recursivamente
8. `m08.filesystem-navigation.list-details` · Listar detalhes
9. `m08.filesystem-navigation.absolute-path` · Resolver caminho absoluto
10. `m08.filesystem-navigation.join-path` · Combinar componentes do caminho
11. `m08.filesystem-navigation.path-exists` · Verificar existência de caminho
12. `m08.filesystem-navigation.directory-stack` · Usar pilha de diretórios

### Gerenciamento de arquivos (10)

`m08.file-management` · M01 create-files/copy-move/delete-safely; M07 P01/P05

1. `m08.file-management.create-directory` · Criar diretório
2. `m08.file-management.create-file` · Criar arquivo
3. `m08.file-management.write-file` · Escrever arquivo
4. `m08.file-management.append-file` · Acrescentar conteúdo
5. `m08.file-management.copy-file` · Copiar arquivo
6. `m08.file-management.copy-directory` · Copiar diretório
7. `m08.file-management.move-file` · Mover arquivo
8. `m08.file-management.rename-entry` · Renomear item
9. `m08.file-management.remove-file` · Remover arquivo com segurança
10. `m08.file-management.remove-empty-directory` · Remover diretório vazio

### Busca e metadados (8)

`m08.file-search` · M01 search-files/metadata-links; M07 P02

1. `m08.file-search.find-by-name` · Buscar por nome
2. `m08.file-search.find-by-extension` · Buscar por extensão
3. `m08.file-search.find-by-type` · Buscar por tipo
4. `m08.file-search.find-by-size` · Buscar por tamanho
5. `m08.file-search.find-by-modification` · Buscar por modificação
6. `m08.file-search.inspect-file-size` · Consultar tamanho
7. `m08.file-search.inspect-timestamps` · Consultar datas e horários
8. `m08.file-search.inspect-link-target` · Consultar destino de link

### Processamento de texto (10)

`m08.text-processing` · M02 read-text/filter-text/transform-text/encoding; M07 P04

1. `m08.text-processing.read-text` · Ler texto
2. `m08.text-processing.first-lines` · Ler primeiras linhas
3. `m08.text-processing.last-lines` · Ler últimas linhas
4. `m08.text-processing.match-literal` · Buscar texto literal
5. `m08.text-processing.match-pattern` · Buscar padrão
6. `m08.text-processing.count-lines` · Contar linhas
7. `m08.text-processing.sort-lines` · Ordenar linhas
8. `m08.text-processing.unique-lines` · Selecionar linhas únicas
9. `m08.text-processing.replace-text` · Substituir texto
10. `m08.text-processing.select-fields` · Selecionar campos

### Fluxos e pipelines (8)

`m08.streams-pipelines` · M02 streams/redirection/pipelines; M07 P06/P08

1. `m08.streams-pipelines.write-stdout` · Escrever na saída padrão
2. `m08.streams-pipelines.write-stderr` · Escrever na saída de erro
3. `m08.streams-pipelines.redirect-stdout` · Redirecionar saída padrão
4. `m08.streams-pipelines.append-stdout` · Acrescentar saída padrão
5. `m08.streams-pipelines.redirect-stderr` · Redirecionar saída de erro
6. `m08.streams-pipelines.merge-streams` · Combinar fluxos
7. `m08.streams-pipelines.pipe-output` · Encadear saída
8. `m08.streams-pipelines.provide-stdin` · Fornecer entrada padrão

### Ambiente e configuração (8)

`m08.environment-config` · M03 environment/PATH/scope/profiles/aliases/history; M07 P03

1. `m08.environment-config.read-env` · Ler variável de ambiente
2. `m08.environment-config.set-session-env` · Definir ambiente da sessão
3. `m08.environment-config.unset-session-env` · Remover variável da sessão
4. `m08.environment-config.list-env` · Listar variáveis com segurança
5. `m08.environment-config.inspect-path` · Inspecionar PATH
6. `m08.environment-config.prepend-child-path` · Adicionar ao PATH do filho isolado
7. `m08.environment-config.inspect-profile` · Consultar local do perfil
8. `m08.environment-config.inspect-history` · Consultar histórico fictício

### Processos e tarefas (8)

`m08.process-job-control` · M04 processes/jobs/stop-process; M06 S3; M07 P06

1. `m08.process-job-control.list-processes` · Listar processos
2. `m08.process-job-control.inspect-process` · Consultar processo selecionado
3. `m08.process-job-control.start-child` · Iniciar filho próprio
4. `m08.process-job-control.start-background` · Iniciar tarefa em segundo plano
5. `m08.process-job-control.list-jobs` · Listar tarefas do shell
6. `m08.process-job-control.wait-child` · Aguardar filho próprio
7. `m08.process-job-control.receive-job-output` · Receber saída da tarefa
8. `m08.process-job-control.stop-owned-child` · Encerrar filho próprio com segurança

### Permissões e identidade (8)

`m08.permissions-identity` · M04 permissions/identity; M01 metadata-links

1. `m08.permissions-identity.current-user` · Consultar usuário atual
2. `m08.permissions-identity.user-id` · Consultar identificador do usuário
3. `m08.permissions-identity.group-memberships` · Consultar grupos
4. `m08.permissions-identity.effective-identity` · Consultar identidade efetiva
5. `m08.permissions-identity.inspect-mode` · Consultar modo de permissões
6. `m08.permissions-identity.inspect-owner` · Consultar proprietário
7. `m08.permissions-identity.inspect-acl` · Consultar ACL
8. `m08.permissions-identity.inspect-access` · Consultar restrições de acesso

### Sistema e recursos (8)

`m08.system-resources` · M04 system-info; M07 P07

1. `m08.system-resources.os-version` · Consultar versão do SO
2. `m08.system-resources.kernel-version` · Consultar versão do kernel
3. `m08.system-resources.architecture` · Consultar arquitetura
4. `m08.system-resources.hostname` · Consultar nome do host
5. `m08.system-resources.cpu-info` · Consultar CPU
6. `m08.system-resources.memory-info` · Consultar memória
7. `m08.system-resources.disk-space` · Consultar espaço em disco
8. `m08.system-resources.uptime` · Consultar tempo de atividade

### Diagnóstico de rede (8)

`m08.network` · M04 network-diagnostics; local read-only

1. `m08.network.local-addresses` · Consultar endereços locais
2. `m08.network.interface-state` · Consultar estado de interfaces
3. `m08.network.local-routes` · Consultar rotas locais
4. `m08.network.dns-config` · Consultar configuração DNS
5. `m08.network.resolve-local-name` · Resolver nome local
6. `m08.network.loopback-reachability` · Verificar alcance de loopback
7. `m08.network.list-listeners` · Listar serviços locais em escuta
8. `m08.network.check-owned-port` · Verificar porta loopback própria

### Arquivos compactados e integridade (8)

`m08.archive-integrity` · M07 P05 binary oracle (not archive/hash evidence); proposed A1/A2

1. `m08.archive-integrity.create-archive` · Criar arquivo compactado
2. `m08.archive-integrity.list-archive` · Listar membros do arquivo
3. `m08.archive-integrity.extract-archive` · Extrair arquivo confiável
4. `m08.archive-integrity.compress-file` · Compactar arquivo individual
5. `m08.archive-integrity.decompress-file` · Descompactar arquivo individual
6. `m08.archive-integrity.compute-sha256` · Calcular SHA-256
7. `m08.archive-integrity.verify-sha256` · Verificar SHA-256 esperado
8. `m08.archive-integrity.compare-bytes` · Comparar bytes de arquivos

### Scripts e fluxo de controle (8)

`m08.scripting-control` · M05 S1-S5; M07 P08

1. `m08.scripting-control.run-fixed-script` · Executar script fixo
2. `m08.scripting-control.read-arguments` · Ler argumentos
3. `m08.scripting-control.inspect-exit-status` · Consultar código de saída
4. `m08.scripting-control.conditional-branch` · Desvio condicional
5. `m08.scripting-control.iterate-values` · Iterar valores
6. `m08.scripting-control.define-function` · Definir função ou rotina reutilizável
7. `m08.scripting-control.handle-failure` · Tratar falha
8. `m08.scripting-control.dry-run-guard` · Proteger simulação e aplicação

### Fluxos de desenvolvimento (8)

`m08.developer-workflows` · M06 S1-S4; M07 P06/P07/P08; optional Git/Python/editor

1. `m08.developer-workflows.inspect-workspace` · Consultar estrutura do workspace
2. `m08.developer-workflows.discover-runtime` · Descobrir runtime opcional
3. `m08.developer-workflows.run-local-app` · Executar aplicação local
4. `m08.developer-workflows.inspect-git-status` · Consultar estado Git
5. `m08.developer-workflows.inspect-git-diff` · Consultar diff Git
6. `m08.developer-workflows.inspect-json` · Consultar dados JSON
7. `m08.developer-workflows.inspect-csv` · Consultar dados CSV
8. `m08.developer-workflows.record-reproducibility` · Registrar contexto de reprodutibilidade

## Arquitetura e contrato do registro

Inventário estruturado canônico: proposta `curriculum/command-catalog.json` e `schemas/command-catalog.schema.json` independente (schema catálogo 1.0.0 proposto, sem mudar manifesto 0.2.0). Exatamente 120 registros ordenados, categoryId/order/intentId, título, intenção, explicação, efeito e cautela en/pt-BR/es; por variante ID do ambiente, sintaxe, parâmetros, dependências, tipo de entrada/saída, semântica de status/erro, exemplo/fixture, efeitos colaterais e evidência. IDs de variante únicos; seis células por operação (720 classificações, não testes), variantes opcionais separadas. Não confundir semântica de saída/erro. JSON inventário estruturado; Markdown localizado fonte/visão didática. Cada um dos 42 arquivos reservados tem título exato, links de idiomas, objetivos, cabeçalhos com IDs estáveis na ordem canônica, descrição visível, sintaxe/parâmetros/saída/erros/efeitos/segurança/evidência e navegação no mesmo idioma. Projeção determinística dos campos compartilhados e comparação com Markdown; revisão semântica humana. Sem prosa oculta, caminhos inseguros ou publicação extra não rastreada. Sem novos IDs de navegação; só 14 status após validar os 42 arquivos e catálogo; 80 publicados/8 planejados e 240 arquivos curriculares localizados são metas futuras. M09 ausente.

## Compatibilidade e evidências

Seis ambientes exatos: Ubuntu Bash (GNU); macOS Bash e Zsh (BSD); Windows CMD, Windows PowerShell 5.1, PowerShell 7. Variantes separadas para ferramentas/versões, flags, encoding, código de saída vs registros de erro e texto vs objetos. Estados: native-verified (prova real correspondente), documentary (explicado sem execução), unverified (sem evidência suficiente), unavailable (aplicabilidade e motivo documentados), planned-native (só preflight; não pode restar em caso obrigatório no fechamento). Opcionais/dependências explícitos, sem inferir execução. Cada célula tem justificativa, fonte e escopo; native-verified exige SO/shell/versão/ferramenta resolvida, comando/fase fixa, fixture, resultado/status observado, oráculo e job/commit CI. Reutilizar M00–M07 só com correspondência semântica, sintática, parâmetros e ambiente exatos, linkar evidência baseline e execução real do candidato; mapa por categoria é pista, não prova. Alias, rótulo runner, sonda de versão ou emulação Python não substituem prova. Git Bash/WSL/emuladores e opcionais documentais/não verificados sem prova exata; sem garantia universal.

## Segurança e cobertura complementar representativa

Sem execução arbitrária de Markdown/JSON, instalação, admin, segredos, arquivos reais, rede externa, alteração persistente de ambiente/perfil/histórico ou exemplo destrutivo em alvo real. argv fixo confiável, fixture fictícia isolada, pré-condições explícitas, rejeitar travessia/link/junction/destino ocupado, subprocesso limitado, cleanup e oráculo independente; ocultar saídas sensíveis. Permissões/identidade e rede somente leitura, loopback local e processo filho próprio. CMD taskkill ilustrativo pela limitação anterior; PS5.1 jobs/stop ilustrativos e agendamento documental. Escritor único privado, sem atomicidade concorrência hostil ou sandbox hostil; atime/cache excluídos e limite de saída amostrado. Arquivos compactados apenas próprios gerados no workspace descartável; impedir travessia/link, preflight antes de extrair. A1 roundtrip de compactação (criar/extrair, nomes/bytes exatos por oráculo, destino ocupado rejeitado antes de escrita, origem ausente negativo, origem/sentinela intactas) e A2 SHA-256 (bytes conhecidos, digest exato, mudança de mesmo tamanho rejeitada, ausente negativo, cleanup) são grupos complementares obrigatórios propostos, seis ambientes cada, 12 slots planejados (Ubuntu 2/macOS 4/Windows 6). POSIX tar GNU/BSD, CMD tar.exe do sistema, PS 5.1/7 Compress-Archive/Expand-Archive com fixtures comuns visíveis; SHA-256 GNU sha256sum, macOS shasum, CMD certutil hashfile local, PS Get-FileHash. Resolver e confirmar disponibilidade exata em 10C, sem instalar; indisponível/inseguro HOLD para cobertura revisada explicitamente, sem sucesso fabricado. Formatos/ferramentas distintos; listar/compactar variantes não cobertas automaticamente. Digest e bytes por oráculo Python stdlib independente, não substituto nativo. M07 P05 cópia binária não prova compactação/hash. Sem cota artificial; lacuna material adicional exige proposta de cobertura, sem downgrade silencioso.

## Tarefas e critérios de aceite

- T01 · 10A verificar baseline e registrar fechamento Sprint 09; especificar inventário, schema e compatibilidade, aprovar escopo.
- T02 · 10B materializar 42 Markdown e catálogo/schema canônicos; validador estrito de categoria e catálogo com parser/stdlib existente; fixtures positivas e negativas discriminantes; só 14 status manifesto; preservar 166 métodos existentes por runner, adaptar apenas expectativas de publicação.
- T03 · 10C mapear evidência exata anterior, implementar A1/A2 fixos e testes discriminantes; no máximo uma etapa dedicada CI se necessária; registrar grupo de idiomas da spec no bootstrap; PR draft, sem ampliar escopo sem revisão.
- T04 · 10D logs reais dos três runners e Codex HEAD exato; tratar findings com autorização; auditoria final independente AC01–22.
- T05 · 10E autorização squash separada com HEAD esperado, ready/Codex automático se disparado, main assinada com tree idêntica, parent único, exclusão branch, governança; validação pós-merge real e encerramento separados.

- [ ] AC-10.01: Encerramento oficial Sprint 09 verificado.
- [ ] AC-10.02: Baseline exata, assinatura e governança preservadas.
- [ ] AC-10.03: Spec trilíngue e 120 IDs propostos aprovados.
- [ ] AC-10.04: 14 categorias/contagens/ordem canônicas intactas.
- [ ] AC-10.05: 42 arquivos localizados rastreados regulares completos.
- [ ] AC-10.06: 198 blobs curriculares anteriores intactos.
- [ ] AC-10.07: 120 registros únicos, alocação e ordem exatas.
- [ ] AC-10.08: Schema catálogo independente do manifesto 0.2.0, parse estrito.
- [ ] AC-10.09: Paridade idiomas, títulos, objetivos, caminhos e navegação.
- [ ] AC-10.10: 80 publicados/8 planejados; só 14 mudanças de status.
- [ ] AC-10.11: Campos estruturados e 720 células classificadas, sem falsa equivalência.
- [ ] AC-10.12: Proveniência de evidência exata e alegações correspondentes.
- [ ] AC-10.13: Distinções GNU/BSD e texto/objeto/versão/encoding/erro.
- [ ] AC-10.14: Segurança, menor privilégio, exemplos descartáveis.
- [ ] AC-10.15: A1 compactação resultados nativos e oráculo independente.
- [ ] AC-10.16: A2 digest resultados nativos e oráculo independente.
- [ ] AC-10.17: Documental/não verificado/indisponível/opcional justificados sem crédito nativo.
- [ ] AC-10.18: Validador rejeita registros malformados/ausentes/duplicados/fora de ordem/inseguros.
- [ ] AC-10.19: Testes positivos/negativos discriminantes e métodos históricos preservados.
- [ ] AC-10.20: Gates M00–M07 e findings/exceções preservados.
- [ ] AC-10.21: CI real três runners e slots obrigatórios PASS.
- [ ] AC-10.22: Codex HEAD exato e auditoria final independente.
- [ ] AC-10.23: Squash autorizado e verificado.
- [ ] AC-10.24: Validação pós-merge real e encerramento oficial.

## Governança e exclusões

AC-10.01–24 OPEN para adjudicação formal. Sem publicação, runtime, testes ou CI executados em 10A. Preservar 27 findings históricos CLOSED, CR-06.01/CR-09.01/CI-09.01/CI-09.02 CLOSED, CI-06.01–02 PASS, CI-06.03 exceção aprovada de cobertura, M04-01–02 PASS/M04-03 PASS condicional, OBS-07.01/OBS-08.01 OPEN; mecanismo CMD original não isolado. Sem alegar revisão de segurança separada. Sem alteração M09/outros guias/site/Hub/release. Sem PR até implementação autorizada; sem push direto main, bypass, force ou auto-merge.

## Registro de implementação da Sprint 10B

Especificação 10A aprovada pelo mantenedor. Materialização candidata: 120 IDs de intenção aprovados, 14 categorias, 42 páginas localizadas, 360 apresentações de operações e 2.160 de variantes. Schema do catálogo 1.0.0 independente do contrato 0.2.0 do manifesto. Exatamente 14 status M08 passam a published; candidato 80/8, main permanece 66/22. Sem alteração dos 198 arquivos curriculares anteriores. Classificação: 643 documentais, 51 não verificados, 2 indisponíveis (recurso direto do shell), 24 planejados nativos e 0 verificados nativos; referências lookup-only não são evidência nativa. A1/A2 reservados à 10C (12 slots planejados).

Verificações estruturais do conteúdo real preparado: schema e inventário canônico, transição exata do manifesto, 42 páginas e 453 links internos, projeção determinística, 20 mutações negativas do catálogo rejeitadas. Compilação Python e projeção amostral da primeira operação real nos três idiomas aprovadas; quatro novos métodos passaram em fixture sintética isolada usando o novo validador e schema. Checkout completo bloqueado por resolução DNS do GitHub; sem alegação de suíte integral ou execução nativa. 166 métodos históricos por runner e 498 execuções aceitas preservados como baseline; 170 métodos por runner e 510 execuções são projeções. Revisão semântica/nativa pendente. Adjudicação formal AC-10.01–24 permanece aberta.

Preservados 27 findings históricos encerrados, CR-09.01, CI-09.01/02 encerrados, OBS-07.01/08.01 abertos e exceções históricas, inclusive causa interna CMD não isolada. Sem PR, CI, merge, release ou execução A1/A2 nesta etapa. 10C exige autorização explícita, mapeamento exato das evidências, casos nativos fixos e PR draft com CI; 10D adjudica independentemente.

- Catalog: `0a112c1f60c28f87f747e2e6809408a95ab845d5`
- Schema: `f49e46c634880bc25217c736702333e0a7be78a0`
- Manifest: `0b1179ffce69dd4ee86651de425f193afb46fdaa`
- Validator: `ad7ca30ddc6c159fb72a2a6c5ac3a610d21b2a45`
- Curriculum validator: `0e7be711fdd88abcdb8c23f889b1b04d5d4b6610`
- Curriculum tests: `ed45f82482a7293b94523ddc48628140cc1b85e2`
- Catalog tests: `3ec9355b4c44b6b30149e0bc9e09f7d8ec35702d`

## Registro de implementação da Sprint 10C

Implementação autorizada exclusivamente; AC-10.01–24 abertos para adjudicação independente. Baseline main 2d37762c6d74112c6d29246b352d16b4594b3d04, parent 10B 8eeb4b277e3c82a254b968c0ab57c64082e85609, Ruleset 28407104, encerramento Sprint 09 7485729636. Leitura dos três logs históricos reais (1.035 linhas Ubuntu; 1.342 macOS; 1.740 Windows) e fontes fixas M00–M07. [Mapa de evidências](evidence-map.json): 720 células, 615 referências relacionadas, 22 pistas lexicais, seis correspondências candidatas exatas com fonte/fase/oráculo/coordenada do log, 53 sem variante exata, 24 planejadas. Sem transferência de crédito nativo. Seis candidatas: CMD cd, POSIX id -u (três), CMD ver para versão SO, Ubuntu ss -ltn. Reexecução candidata, ferramenta/runtime exatos e escopo semântico ainda exigem revisão. Demais referências não alegadas como correspondências exatas. Três refinamentos semânticos localizados: build Windows via CMD vs versão independente do shell, UID efetivo POSIX vs SID Windows, arquitetura do ambiente Windows vs host nativo verificado independentemente. Nove páginas M08 atualizadas, outras 33 intactas; mesmos 120 IDs/720 células/statuses, sem novas entradas de navegação.

Harness fixo A1/A2: 12 slots obrigatórios (2 Ubuntu/4 macOS/6 Windows); 52 chamadas de cenários (9/18/25), seis sondas shell e 12 sondas de ferramenta/módulo planejadas. A1 create/extract/occupied/missing-source por ambiente; fases negativas nativas guardadas rejeitam antes de escrever, não são alegadas como erros dos gravadores TAR/ZIP. Inspeção independente limitada de nomes/tipos/tamanhos/bytes exatos dos membros TAR/ZIP; sem extração Python, arquivo externo ou rede. Arquivos próprios gerados, workspace privado fixo, identidades retidas, origem e sentinela preservadas, bytes restaurados exatos e cleanup guardado. A2 POSIX/PS digest-good, verify-good, digest-changed, verify-changed, missing; CMD digest-good, digest-changed, missing e comparação independente do digest (não exit de divergência nativa do certutil). Logs de observações nativas, digest real e SHA-256 do script exato; digest esperado fixo e oráculo stdlib independente, contraste abc/abd de mesmo tamanho. Windows certutil recurso de versão do próprio binário e fingerprint; disponibilidade de ferramentas/módulos e execução Windows/macOS pendentes CI. Sem instalação ou downgrade; indisponibilidade ou falha obrigatória HOLD. Sem garantia para arquivo hostil arbitrário ou concorrência hostil, atime/cache excluídos; saída limitada amostrada.

Evidência local real: trecho exato dos oráculos extraído do harness (6.539 caracteres ASCII, FNV-1a 9acbc571; controle de identidade, não hash de segurança), trecho compilado, 27 controles positivos, 68 contrastes sintéticos rejeitados e sete chamadas suplementares GNU contra os oráculos exatos. Checkout completo falhou por resolução DNS; compilação integral do candidato e suíte unitária integral não executadas localmente. Sete métodos unittest novos implementados, não alegados PASS; 166 históricos + quatro 10B + sete 10C = 177 métodos/runner e 531 execuções projetadas, 60 etapas CI projetadas. Conferência estrutural das nove páginas alteradas contra projeção determinística, mapa 720 células e schema: zero erros. CI nativo e Codex Review pendentes de adjudicação independente 10D. Sem alegar equivalência semântica/runtime integral. Preservar 198 blobs curriculares anteriores, 42 arquivos M08, 88 IDs/264 caminhos, 80 publicados/8 planejados no candidato, Standard 0.2.0, 27 findings históricos encerrados, CR-09.01/CI-09.01/CI-09.02 encerrados, OBS-07.01/08.01 abertos e todas exceções de cobertura anteriores. Sem merge, release, Sprint 11 ou retirada draft.

- Catalog: `063951f0f5e21d11541ed78ef3d9430f5481c949`
- Evidence map: `718b2906b56f9e665b604e7cdfbc89ba5c14ab8c`
- Native harness: `b0fcf21a53ac9fac85a5fbe7e2e63fce8253c541`
- Tests: `92572614709334229ddf5c476373da51c5bafb03`
- Workflow: `3b0778cb499ba3fcdcdd474db844ff595ee69622`
- Bootstrap: `5d055e3894d8af9a1437dda28177a4161d0a3a65`
