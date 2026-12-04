# Sprint 06 · Processos, permissões e diagnóstico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cobertura atual aprovada (RC06-11; substitui metas históricas)

O usuário revisou explicitamente a cobertura educacional: 108 slots planejados, 54 grupos, seis ambientes nativos; 106 casos nativos obrigatórios e exatamente dois slots didáticos legados não executados, Windows PowerShell 5.1 jobs B e stop-process B. Leia esses exemplos sem executar no 5.1; prática nativa de jobs mantida no PowerShell 7. Sem PASS nativo, substituição sintética ou fallback para os dois slots. Linux 18 obrigatórios, macOS 36, Windows 52 mais dois ilustrativos (CMD 18, PS5.1 16, PS7 18). Com todos os obrigatórios aprovados, 52 grupos têm dois PASS nativos e dois grupos um PASS nativo mais um slot ilustrativo, não certificação nativa completa. Toda falha obrigatória, runtime indisponível ou cleanup inseguro bloqueia o gate. Metas anteriores de 108 nativos abaixo são históricas, não requisitos atuais. CI-06.03 é exceção de escopo explicitamente aceita, não defeito PowerShell corrigido; causa não comprovada. Workflow RC06-10 47321314542: 420/420 execuções unitárias, 96 M04, 93 M03; 106/108 casos nativos aprovados, apenas os dois legados falharam. Regressão CR-06.01 passou nos três runners e Codex no HEAD exato d6a2e90 sem novos findings (recibo 7409563981). Comparação histórica permanece descontinuada; regressões de segurança mantidas. Dois novos métodos sintéticos verificam escopo exato, zero launch, falha obrigatória e runtime indisponível; esperados 142 por runner / 426 agregados, 102 M04, 93 M03. Todas as 117 aulas mantidas, apenas seis avisos localizados acrescentados; sem flexibilizar comandos, segurança ou governança. Auditoria final e merge separados.

## Escopo e baseline

Sprint 05 encerrada em 03/12/2026, 24/24 aceitos. FMA-01–15, CR-01–06, CI-04.01–04 e CI-05.01–02 encerrados (27); HOLD operacional macOS superado pela reexecução aprovada. Squash PR #6, assinatura válida, parent único, tree aprovada intacta, branch excluída, Ruleset 28407104 intacto. 30 publicados / 58 planejados, 90 arquivos de aulas, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: somente escopo aprovado: nove IDs M04 existentes, 27 futuros arquivos localizados, 270 seções, 54 grupos/108 casos principais em seis ambientes nativos. Meta 39 publicados / 49 planejados após publicação, não estado atual. Preservar 90 blobs anteriores, manifesto, contrato 0.2.0 e Standard. 18 novos métodos M04 mais um curricular estimam 126 por runner / 378 agregados; contagens reais sujeitas à implementação e revisão. 06B aulas, 06C harness/testes e PR candidato, 06D CI/Codex/auditoria independente, 06E squash autorizado separadamente e encerramento pós-merge pendentes.

Referências normativas: AGENTS, constituição, especificação, contrato 0.2.0, ADRs 0003/0004/0007/0008/0009 e roadmap. Arquitetura Learning Hub v1.17, Curriculum v1.1, Checklist v1.3, README v1.16 e Brand Book v1.13 consultados; sem URLs privadas Drive no repo. Inventário Standard intacto: 36 quizzes 12/12/12, 12 desafios 4/4/4, 24 perguntas técnicas 8/8/8, 8 projetos 3/3/2, 3 mocks 1/1/1 de 30/45/60 min, 75 registros avaliativos mais 8 projetos, 120 operações/14 categorias. 10 módulos, 88 IDs, 264 caminhos reservados. M04 depende M01 e M03; entradas foundational/Junior. Manifesto exato é autoritativo.

[Manifest](../../../curriculum/manifest.json) · [Constitution](../project-foundation/constitution.pt-BR.md) · [Contract](../project-foundation/contracts/README.pt-BR.md) · [Roadmap](../../roadmap.pt-BR.md) · [M03](../environment-configuration/README.pt-BR.md).

## Aulas canônicas e casos planejados

### m04.processes · Inspeção de processos

Identificar processos e seus identificadores

Pré-requisitos: `m01.metadata-links`, `m03.environment-diagnostics`. Caminhos reservados: `modules/m04/processes/README.md`, `modules/m04/processes/README.pt-BR.md`, `modules/m04/processes/README.es.md`.

A: inspecionar somente worker próprio ativo, PID e identidade esperados; B: inspecionar segundo worker próprio independente e distinguir relação pai/filho ou independente com vida limitada. POSIX ps com campos GNU/BSD específicos; CMD tasklist com filtro PID fixo e parsing estruturado; PowerShell Get-Process por Id verificado.

### m04.jobs · Tarefas em primeiro e segundo plano

Distinguir tarefas do shell de processos do SO

Pré-requisitos: `m04.processes`. Caminhos reservados: `modules/m04/jobs/README.md`, `modules/m04/jobs/README.pt-BR.md`, `modules/m04/jobs/README.es.md`.

A: conclusão em primeiro plano limitada; B: tarefa própria em segundo plano com handshake ready/done e espera. Bash/Zsh background e wait; CMD start /wait versus worker separado limitado (sem alegar tabela de jobs CMD); PowerShell Start-Job/Wait-Job/Receive-Job com Remove-Job e limpeza verificada. fg/bg interativo apenas ilustrativo.

### m04.stop-process · Encerramento de processos descartáveis

Encerrar apenas processo criado para prática e verificar término

Pré-requisitos: `m04.jobs`. Caminhos reservados: `modules/m04/stop-process/README.md`, `modules/m04/stop-process/README.pt-BR.md`, `modules/m04/stop-process/README.es.md`.

A: conclusão cooperativa e saída verificada; B: parada controlada de worker próprio ativo, validar identidade imediatamente antes do efeito e comprovar término/reap. POSIX TERM só em filho próprio; CMD taskkill por PID exato verificado, PowerShell Stop-Process ou Stop-Job em objeto próprio. Sem força, árvore recursiva ou PID arbitrário por padrão; caminho inseguro/inviável falha fechado.

### m04.permissions · Permissões e acesso

Comparar permissões Unix e conceitos de acesso Windows

Pré-requisitos: `m04.stop-process`. Caminhos reservados: `modules/m04/permissions/README.md`, `modules/m04/permissions/README.pt-BR.md`, `modules/m04/permissions/README.es.md`.

A: inspecionar arquivo descartável regular e propriedades esperadas de modo/atributo/ACL; B: POSIX alteração reversível de permissão do dono, conferir modo original e restaurado, Windows atributo somente leitura reversível em fixture própria com inspeção de ACL somente leitura. Sem editar ACL Windows ou propriedade. Sintaxe GNU/BSD separada. Atributos não são ACLs; metadado não prova acesso efetivo.

### m04.identity · Identidade e privilégio mínimo

Inspecionar identidade sem exigir elevação administrativa

Pré-requisitos: `m04.permissions`. Caminhos reservados: `modules/m04/identity/README.md`, `modules/m04/identity/README.pt-BR.md`, `modules/m04/identity/README.es.md`.

A: conferir propriedades da identidade atual com identidade esperada obtida privadamente; B: verificar política de não elevação/privilégio mínimo ou relatar contexto elevado real sem fingir o contrário. POSIX id/whoami; CMD whoami; PowerShell identidade Windows. Sem saída bruta de usuário, SID ou grupo; sem impersonação.

### m04.system-info · Informações de sistema e recursos

Inspecionar SO, disco e recursos em modo somente leitura

Pré-requisitos: `m04.identity`. Caminhos reservados: `modules/m04/system-info/README.md`, `modules/m04/system-info/README.pt-BR.md`, `modules/m04/system-info/README.es.md`.

A: inspecionar família/arquitetura do SO, comparar campos semânticos limitados com oráculo do host; B: verificar tamanho de arquivo próprio e relação de capacidade de disco somente leitura, sem valor fixo de espaço livre. POSIX uname/df/du; CMD ver/dir (systeminfo só ilustrativo); PowerShell Get-PSDrive ou consulta de SO verificada. Sem inventário bruto do host.

### m04.network-diagnostics · Diagnóstico básico de rede

Interpretar indicadores locais de rede sem alterar configurações

Pré-requisitos: `m04.system-info`. Caminhos reservados: `modules/m04/network-diagnostics/README.md`, `modules/m04/network-diagnostics/README.pt-BR.md`, `modules/m04/network-diagnostics/README.es.md`.

A: interpretar registros fictícios fixos de rede/interfaces com contraste loopback conhecido; B: endpoint loopback próprio limitado e estado porta/conexão local verificado quando interface nativa viável, senão variante offline aprovada explicitamente e sem alegação de rede real. Linux ip/ss; macOS ifconfig/netstat; CMD ipconfig/netstat; PowerShell Get-NetIPAddress/Get-NetTCPConnection quando disponíveis. Filtrar em memória, sem alvos externos, DNS, scans ou mudanças de configuração.

### m04.error-diagnostics · Diagnóstico de erros

Classificar erros de comando ausente, acesso e caminho

Pré-requisitos: `m04.network-diagnostics`. Caminhos reservados: `modules/m04/error-diagnostics/README.md`, `modules/m04/error-diagnostics/README.pt-BR.md`, `modules/m04/error-diagnostics/README.es.md`.

A: controles de comando ausente fixo e caminho ausente com status/classificação explícitos; B: acesso negado controlado se determinístico sem elevação ou mudança de ACL, senão erro de acesso fictício rotulado separadamente e contraste nativo; comparar status/categoria, não mensagens localizadas. POSIX status/stderr, CMD errorlevel imediato, PS erro terminante/não terminante e exit code nativo. Negação sintética não prova negação do SO.

### m04.troubleshooting · Fluxo de diagnóstico

Usar sequência reproduzível de hipótese, evidência e verificação

Pré-requisitos: `m04.error-diagnostics`. Caminhos reservados: `modules/m04/troubleshooting/README.md`, `modules/m04/troubleshooting/README.pt-BR.md`, `modules/m04/troubleshooting/README.es.md`.

A: reproduzir sintoma fixo de caminho ausente/resolução incorreta, corrigir só fixture/caminho descartável, reconferir marcador exato; B: contraste independente de diagnóstico de acesso/saída, correção mínima e resultado verificado. Registrar hipótese, evidência, causa, correção e verificação; sem alterar máquina.

## Cobertura e evidências

Seis ambientes nativos planejados: Linux Bash 9 grupos/18 casos principais; Windows CMD, Windows PowerShell 5.1 e PowerShell 7 27/54; macOS Bash e Zsh 18/36. Total 54/108, dois casos independentes por aula e ambiente. Cada caso principal é execução fixa de shell com oráculo explícito; launches auxiliares, filhos aninhados, sockets, negativos sintéticos e exemplos interativos contados à parte. Interpretar fixture offline em shell real não é observação real de rede. Registrar SO/versão/executável resolvido, diferenças GNU/BSD, comandos exatos, status e resultados sanitizados. Git Bash, WSL, Windows Terminal, terminal VS Code e job control interativo não verificados; emuladores não são shells. Sem elevação, serviço externo ou Python/Git obrigatórios ao aluno. Métricas M04 planejadas, não atingidas.

## Controles de risco e isolamento

Usar raiz temporária nova por caso independente, diretórios regulares verificados e nomes fixos, criação exclusiva de fixtures, ambiente mínimo explícito e executável absoluto de shell/sistema verificado. Reutilizar princípios M03, não estado mutável; sem execução de Markdown arbitrário, scripts baixados, segredos herdados, perfis/histórico reais, serviços externos, elevação ou Python/Git obrigatórios ao aluno. Inspecionar cada componente por lstat antes de acesso/descida e após execução; rejeitar symlinks, junctions, reparse points, objetos não regulares, inventário inesperado, hard links múltiplos, bytes incorretos e substituição. Verificações pré/pós não são sandbox atômica contra adversário concorrente.

Supervisor: criar somente workers finitos não daemon a partir de comandos fixos; reter Popen/relação de filho direto ou handle estável nativo de processo/job, identidade de criação esperada e handshake privado ready/nonce. Nunca aceitar PID informado pelo aluno, busca por nome, wildcard, PID de sistema, grupo arbitrário ou árvore recursiva. POSIX: manter vínculo de filho direto sem reap até conclusão; distinguir terminado/zumbi e wait/reap, usar identidade de criação quando disponível; não alegar que checagem isolada de PID elimina corrida de reutilização. Windows: validar handle/identidade de criação e vida antes de operação por PID; se não puder vincular identidade à ação com segurança, não emitir parada por PID. Preferir saída cooperativa, depois término controlado só de filho/handle ainda próprio, espera limitada e limpeza em finally; sem escalonamento cego, kill amplo ou repetir sobre identidade alterada. Rastrear cada worker/job aninhado, confirmar nenhum filho próprio vivo, fechar handles e sockets. Limpeza inesperada ou não comprovável é falha, não PASS. Captura limitada e deadlines menores que timeout CI; workers expiram por si mesmo se supervisor falhar. Ensino interativo requer sessão explicitamente descartável, filho finito dedicado e vínculo verificado; sem condições seguras, ler transcrição fictícia, nunca substituir por processos reais.

Permissões: apenas arquivos regulares descartáveis fixos; conferir link count e identidade pré/pós, usar verificação/mutação por descritor quando disponível e rejeitar substituição insegura. Guardar modo/atributo inicial exato, testar modo POSIX reversível só do dono ou atributo Windows somente leitura, restaurar antes de remover; sem chmod recursivo, editar ACL, mudar proprietário/contas, caminhos de sistema ou admin. ACL e acesso efetivo diferem; não alegar negação de acesso em conta privilegiada ou apenas por atributo Windows. Rejeitar alvo inseguro antes do efeito; usar hard link de mesmo conteúdo e sentinela externa em raiz descartável maior para provar ausência de mutação externa. Sem garantia contra trocas adversariais concorrentes.

Rede: registros fictícios offline e, se suportado, bind apenas a 127.0.0.1 ou ::1 numéricos (sem wildcard), porta efêmera do SO, endpoint próprio, conexão limitada e payload exato; verificar endereço vinculado e fechar ambos os lados em finally. Sem DNS externo, sondagem de hostname, scan, ping público, mudanças de firewall ou adaptador. Diagnósticos somente leitura podem expor host: filtrar antes de emitir, sem dumps completos, nomes/SIDs/IPs/PIDs/caminhos/argumentos reais, credenciais ou stderr inesperado bruto. Logs só rótulos fixos, booleanos, contagens, durações e categorias sanitizadas. Falhar fechado em caso nativo obrigatório inseguro/inviável; casos ilustrativos e sintéticos rotulados, sem substituição silenciosa ou skip contado como PASS nativo. Exceção material de cobertura exige aprovação antes do aceite.

## Oráculos e plano de regressão

Para saída fictícia, exigir registros ASCII exatos, LF/CRLF consistente conforme ambiente, newline final, status esperado e stderr (vazio salvo erro controlado explícito); sem trim ou normalização ampla. Para campos variáveis, interpretar só esquema limitado esperado, rejeitar registros extras/ausentes/duplicados e tipos desconhecidos, comparar PID/identidade de criação esperados privados, modo/atributo, tamanho ou tupla socket e relações semânticas (capacidade não negativa, disponível não superior à capacidade), emitir só vereditos sanitizados. Para erros intencionais, conferir categoria discriminante, status fixo exato onde portátil, senão status documentado por plataforma e tipo estruturado, mais sentinela intacta e contraste positivo. Verificar ciclo de vida e restauração pré/pós inclusive invocação falha. START/VERIFIED com rótulo/caso exato, status e duração; VERIFIED só após oráculo e limpeza aprovados. Distinguir processo real observado, interpretação de fixture, negativo simulado, execução de método unitário e contagem de subprocessos filhos.

18 novos métodos M04 provisórios: (1) casos fixos/allowlist de transporte, (2) raiz/inventário/bytes, (3) symlink/junction/reparse, (4) hardlink/sentinela, (5) substituição pré/pós, (6) divergência de vínculo/identidade e reutilização de PID simulada, (7) rejeitar alvo não próprio antes de chamada, (8) conclusão cooperativa, (9) término limitado e reap, (10) limpeza em falha/timeout, (11) limpeza job/filhos, (12) restauração modo/atributo, (13) ACL somente leitura e distinção de acesso, (14) oráculo identidade/campos sistema, (15) endpoint só loopback e limpeza socket, (16) discriminação de erros, (17) streams/forma/sanitização exatos, (18) precondições documentais e paridade de comandos. Incluir positivos e negativos pertinentes, separar asserções nativas de mocks sintéticos; simular chamadas proibidas e afirmar zero invocações; sentinela externa intacta no sucesso/falha. Acrescentar um método curricular com 27 documentos positivos, mutações navegação/seção/objetivo/caminho e rejeição de pré-requisito; preservar teste histórico de colisão de caminho planejado usando próximo módulo ainda planejado em 06B/C, sem excluir o controle. Não reduzir oráculos anteriores. Contagens provisórias; reconciliar código, logs reais, aplicabilidade e subcasos antes dos gates.

Pós-merge: 321 execuções de métodos unitários (107 por runner; 31 M03 cada, 93 agregados), 45/45 etapas, 42 grupos M03/84 comandos/6 filhos, 4 sondagens PowerShell, 88 pares START/VERIFIED; 12 aceites FMA-14/12 filhos, 6 componentes CMD/4 filhos, 11 fixtures batch, 4 observações históricas (legacy herdado 1/2, prior-inline herdado 1/3, reset 2/2 e 3/3), 12 ordens FMA-15, 16 subprocessos Bash documentais, 72 subcasos de bytes CR-05 e 72 estruturais, 15 classificações positivas/90 negativas e 3 controles de sanitização. Cinco métodos de runtime por runner. 202 blobs, 182 Markdown, 90 aulas, 21 documentos M03/210 seções/183 links locais, 69 blobs anteriores preservados. Regressões: seis smokes originais, 17 M00, 48 M01, 42 grupos M02/193 comandos (133 originais preservados), 30 rejeições semânticas reais, 18 cenários nativos hard link/36 escritas adicionais, 9 controles nativos de aspas CMD, 90 controles GNU/BSD, 87 construções CMD, 18 rejeições de transporte, 75 rejeições semânticas sintéticas, 3 controles de aliases de origem.

Workflow 46967226174 tentativa 1: Ubuntu 143771484134 e Windows 143771484509 aprovados; macOS 143771484178 cancelado sem etapas, log 404 BlobNotFound. Tentativa 2: Ubuntu 144288946220 e Windows 144289020618 com logs normalizados idênticos aos originais (672/942 linhas), novo macOS 144288943472 aprovado (807 linhas), todos na main exata. Contar cada runner uma vez. Causa do cancelamento e mecanismo exato histórico do parser CMD não comprovados. Filhos derivados de código fixo e registros pais; subcasos sintéticos derivados do código e métodos agregados aprovados, não telemetria individual. Sem alegar segurança ou compatibilidade universal. Seções candidatas históricas descrevem suas etapas, não findings atuais abertos.

## Plano de implementação e tarefas

06A: somente documentação aprovada, branch feat/processes-permissions da baseline exata; consolidar Sprint 05 e preparar esta especificação, plano, tarefas e matriz. Sem alterar aulas M04, manifesto, código, workflow ou governança. 06B: aprovação separada, materializar exatamente 27 caminhos reservados, dez seções localizadas, linha de idiomas e navegação intramódulo; preservar títulos/objetivos/pré-requisitos exatos, acrescentar acesso M04 nos READMEs do guia somente após materialização; publicar nove entradas atomicamente com arquivos correspondentes e adaptar testes específicos de publicação na etapa autorizada pertinente. 06C: aprovação separada, implementar scripts/m04_smoke.py e tests/test_m04_smoke.py com stdlib Python, acrescentar regressão curricular e exatamente uma etapa fixa M04 ao quality.yml preservando nomes checks, timeouts, pins actions, permissões e etapas anteriores. Se necessário, incluir trio de locales M04 em required_groups do bootstrap com testes, preservando checks; reconciliar escopo antes de editar. PR candidato feat: publish M04 processes and permissions. Inspecionar diff, parent/tree/autoria, rodar testes disponíveis e declarar limites; PR só após implementação autorizada, sem merge. 06D: CI real 3/3, 16 etapas por runner / 48 agregadas planejadas, merge sintético e checks HEAD exatos, Codex HEAD exato, resolver findings, auditoria independente separada 22/22 pré-merge; verde não autoriza merge. 06E: squash explicitamente autorizado com expected HEAD; conferir commit/tree/parent único/assinatura/exclusão branch/proteção, CI real main, preservar evidências, encerrar 24/24. Parar em drift, caso inseguro ou falha inesperada; correções só na branch autorizada. Rollback pré-merge é não promover; após merge, revert exige PR revisado separado, nunca reset main. Sem release, tag, consumidor/registry, outro guia, web, identidade ou infraestrutura.

- [ ] 06A documentar escopo, conferir baseline e registrar commit/tree; sem implementação.
- [ ] 06B materializar aulas e conferir paridade, links e nove transições exatas de status.
- [ ] 06C implementar casos fixos, testes positivos/negativos, etapa CI e PR candidato.
- [ ] 06D inspecionar logs reais, Codex e auditoria independente, corrigir com aprovação.
- [ ] 06E squash explícito e conferir main, encerramento 24/24.

## Critérios de aceite

Todos os critérios pendentes de evidência formal; 01–22 pré-merge, 23–24 somente ciclo de vida.

- [x] AC-06.01 · Encerramento Sprint 05 e baseline exata
- [x] AC-06.02 · Governança intacta
- [x] AC-06.03 · Especificação, plano e tarefas trilíngues
- [x] AC-06.04 · Nove IDs M04 existentes
- [x] AC-06.05 · 27 arquivos de aulas localizados
- [x] AC-06.06 · 90 blobs anteriores preservados
- [x] AC-06.07 · Paridade estrutural e semântica material
- [x] AC-06.08 · Títulos, objetivos, ordem e dependências canônicos
- [x] AC-06.09 · 264 caminhos intactos
- [x] AC-06.10 · Inventário Standard intacto
- [x] AC-06.11 · Contrato 0.2.0 intacto
- [x] AC-06.12 · 39 publicados / 49 planejados somente após materialização
- [x] AC-06.13 · Inspeção e identidade de processos
- [x] AC-06.14 · Jobs e encerramento seguro
- [x] AC-06.15 · Permissões, atributos e ACLs
- [x] AC-06.16 · Identidade e privilégio mínimo
- [x] AC-06.17 · Informações de sistema e diagnóstico local de rede
- [x] AC-06.18 · Classificação de erros e status
- [x] AC-06.19 · Troubleshooting reproduzível
- [x] AC-06.20 · Isolamento, oráculos estritos, cleanup e regressões de segurança
- [x] AC-06.21 · CI real nos três runners e regressões anteriores
- [x] AC-06.22 · Codex no HEAD exato e auditoria final independente
- [x] AC-06.23 · Squash explicitamente autorizado
- [x] AC-06.24 · Validação pós-merge e encerramento

## Candidato 06C / HOLD explícito M04-01

Implementados harness fixo, 18 métodos M04 adicionais e um curricular, uma etapa workflow e grupo de locales bootstrap. Metas permanecem 54 grupos/108 slots principais, 126 métodos por runner/378 agregados, 48 etapas. CMD stop-process B fica deliberadamente HOLD: taskkill recebe PID e esta implementação não vincula operação ao handle retido; sem chamada taskkill, sem PASS sintético. Alternativa proposta para aprovação separada: usar handle de processo Windows próprio retido para término e espera, rotular evidência Windows nativa supervisionada, não evidência taskkill; manter taskkill como ilustração não executável. PowerShell usa objeto job próprio, POSIX TERM usa filho direto não colhido com identidade/prontidão conferidas. CMD background usa filho batch CMD nativo diretamente próprio com pipes privados stdout de prontidão e stdin de conclusão; EOF libera filho se supervisor sair, supervisor vivo impõe deadlines, conclusão e limpeza. Não se alega expiração independente se supervisor travado mantiver pipe de entrada aberto. Parada cooperativa CMD usa worker finito supervisionado separadamente e marcador shell nativo. Nenhum equivale a job control POSIX. HOLD M04-02: observação versão SO CMD não comprova arquitetura; propõe-se aceitar explicitamente caso nativo só de versão ou sonda nativa independente de arquitetura aprovada separadamente. Jobs PowerShell retêm objeto job exato e handle de host vivo obtido do registro ready do job novo; verificam remoção do job e saída host. Em timeout externo anormal não se alega evidência independente de saída do host aninhado; falha fechado. Rede A explicitamente fictícia com leitura shell nativa; B exige observação real listener próprio e troca loopback. Acesso negado B em POSIX não elevado usa descritor próprio, modo 0200 exato, mesma identidade, bytes exatos via pread, PermissionError independente e falha cat nativa, depois restauração exata e leitura positiva nativa. Se leitura não negada, HOLD M04-03. Windows e POSIX elevado mantêm negação fictícia condicional explícita com leitura positiva nativa; sem mudanças ACL ou alegação de negação nativa. Operações nativas registram status sanitizado separadamente. Mudanças materiais de cobertura, inclusive variantes mais estreitas, exigem aceite explícito antes dos gates finais. Harness retorna não zero em HOLD ou caso obrigatório não verificado. Sem resultados alegados antes do CI; merge não autorizado. Prontidão do job PowerShell inclui PID e identidade de criação; comparar ambos antes de aceitar handle do host retido. Observação listener PowerShell usa netstat Windows nesse shell, não certificação Get-NetTCPConnection. Marcadores separados de prontidão/reap e limpeza loopback não inflam contagens principais.

## RC06-01 / candidato de resolução autorizada M04-01 e M04-02

Workflow histórico 47226309013 tentativa 1 no HEAD 8df74d458272d0ea0066c8b78d22562195ac3bf9 e sintético 603e93859856abf8cf5f4734d2e1081496478ed8: 378 execuções de métodos unitários (126 por runner; 54 M04 e 93 M03 agregados), todas aprovadas; Ubuntu job 144681426888 (809 linhas de log) 9 grupos/18 casos PASS, macOS 144681426368 (1003 linhas) 18/36 PASS, Windows 144681426825 (1229 linhas) 17/39, total 44/54 grupos e 93/108 casos, 15 falhas/HOLD. CMD M04-01 e M04-02 foram os dois HOLDs deliberados. PowerShell 5.1 aprovou 5/18 casos, PowerShell 7 aprovou 18/18. Novos findings diagnósticos, não corrigidos neste escopo autorizado: CI-06.01 oito rejeições de registros exatos (processes A/B, jobs A, permissions A/B, error-diagnostics A, troubleshooting A/B); CI-06.02 três rejeições de streams/status nativos (system-info B, network-diagnostics A, error-diagnostics B); CI-06.03 duas rejeições de inventário work (jobs B e stop-process B, status nativo 1). Em CI-06.01/02 o status registrado da operação foi zero. Categorias observadas, não causas raiz comprovadas de encoding, startup, nome de arquivo no inventário ou falha de job. Preservar oráculos estritos e não alterar comandos PowerShell aqui. Ver [tentativa 1](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47226309013/attempts/1).

Alternativa aprovada M04-01: inspecionar worker descartável próprio por CMD tasklist, depois usar handle original CPython Popen/CreateProcess retido no lançamento. Conferir nonce privado, PID, FILETIME de criação e estado nativo não sinalizado; TerminateProcess sobre o mesmo handle com saída fixa 73 (sem lookup/reabertura por PID, sem taskkill). Exigir espera limitada, estado sinalizado, mesma identidade de criação e saída exata 73; fechar handle retido só após saída confirmada, verificar fechamento e cleanup de fixtures. Pedido falho, identidade alterada, saída errada ou timeout é falha, não aceite. Regressões unitárias separam controles sintéticos de identidade/timeout e execução Windows real. Evidência de término nativo Windows supervisionado e inspeção CMD nativa, não certificação taskkill nativo; taskkill segue ilustração não executável nas aulas intactas.

Alternativa aprovada M04-02: manter oráculo CMD ver nativo intacto; consultar arquitetura nativa independentemente via stdlib ctypes GetNativeSystemInfo e IsWow64Process2 no processo de manutenção atual. Conferir códigos reconhecidos e concordância, sem inferência pelo ambiente ou largura de ponteiro Python. Código desconhecido, API indisponível ou divergência (inclusive possíveis diferenças de emulação) falha fechado. Evidência Windows supervisionada de arquitetura, não comando CMD de arquitetura. Três novos métodos unitários: handle nativo/identidade; divergência/timeout e cleanup; mapeamento de arquitetura/consulta nativa. Planejados 21 métodos M04 por runner, 129 totais por runner / 387 agregados, 63 M04 e 93 M03 agregados, 54 grupos/108 slots principais, 48 etapas workflow intactas. Chamadas API nativas e invocações unitárias adicionais não multiplicam slots curriculares. M04-03 intacto: negação POSIX real ou HOLD; variante fictícia condicional Windows/POSIX elevado mantida. Sem alegar novo sucesso antes dos logs. CI-06.01–03 permanecem abertos, sem merge ou auditoria final independente autorizada.

## RC06-02 / candidato de diagnóstico e transporte controlado CI-06.01–03

Workflow 47228755178: 387/387 execuções unitárias, 46/54 grupos M04, 95/108 casos principais. CMD e PowerShell 7 aprovaram 18/18 cada; Windows PowerShell 5.1 aprovou 5/18, com as mesmas oito rejeições de registros exatos, três de streams/status e duas de inventário. M04-01 e M04-02 aprovaram as alternativas nativas supervisionadas; negação condicional M04-03 intacta. Ver comentário 7396926579 do PR #7.

Candidato: usar transporte fixo -Command no estilo M03 somente no Windows PowerShell 5.1 (M03 passou controles nativos estritos no mesmo runner), manter -EncodedCommand no PowerShell 7 e preservar toda a tabela de comandos fixos. Hipótese limitada de transporte, não causa raiz estabelecida; exigir nova evidência nativa. Sem fallback, supressão de streams, flexibilização de oráculos ou mudanças de allowlist de jobs/inventário. Registrar apenas tamanhos limitados dos streams, contagens de quebras de linha/NUL, classe BOM, indícios de marcadores finitos, predicados dos oráculos exatos, contagens de ausentes/extras do inventário e classes finitas de sufixos, e indicadores de falha da operação/cleanup. Marcadores não comprovam semântica; sem streams brutos, caminhos, nomes de arquivos, hashes ou identificadores privados. Falhas de operação e cleanup continuam falhas; sem exclusão automática de arquivos desconhecidos. Quatro novos métodos de regressão são controles sintéticos, não evidência de compatibilidade nativa. Planejados 133 métodos unitários por runner / 399 agregados, 25 M04 por runner / 75 agregados, 54 grupos/108 slots, 48 etapas workflow. Todos os findings CI-06.01–03 permanecem abertos até evidência real e revisão posterior; sem merge ou release.

## RC06-05 / candidato de diagnóstico direcionado CI-06.03

Workflow 47238517718 no HEAD 22b4832fb6ece889cc3f6133d3a082f76d125136: 399/399 execuções unitárias, 75 M04, 52/54 grupos M04, 106/108 casos principais, PS5.1 16/18; CI-06.01 (8/8) e CI-06.02 (3/3) aprovados com transporte fixo -Command. M04-01–03 e gates anteriores aprovados. CI-06.03 permanece aberto: jobs B e stop-process B ambos status 1, stdout vazio, stderr 400 bytes e sete linhas CRLF, sem marcadores anteriores reconhecidos; cada um tem uma entrada inesperada na classe de sufixo other, sem ausentes. Ver comentário 7408643296 do PR #7. A evidência não identifica o erro original nem o tipo da entrada.

Instrumentar somente background/stop-job PS5.1 com marcadores fixos de estágio de falha para criação, prontidão, identidade, espera, recebimento, verificação, parada e cleanup. Emitir em stderr somente ao capturar falha, relançar, preservar resultado nativo, controles existentes de objeto job/handle e deadlines. Registrar somente estágio, categoria de erro, tipo de exceção e classificação do primeiro token de ID de erro em listas finitas; desconhecidos tornam-se other. Python aceita somente marcadores diagnósticos exatos com campos finitos, contagem limitada, sem utilizá-los para aceitar stdout/stderr. Diagnóstico de inventário usa apenas lstat para entradas inesperadas, contagens de tipos finitos e sem extensão; sem travessia, leitura, allowlist ou exclusão de entradas desconhecidas. Sem herança global de ambiente, mudança de comandos de job PS7, fallback ou substituição sintética. Três novos métodos de regressão são controles sintéticos; planejados 136 por runner / 408 agregados, 28 M04 por runner / 84 agregados, 54 grupos / 108 slots principais e 48 etapas workflow intactas. Correção funcional condicionada à nova evidência real; sem alegar causa ou PASS. HOLD, sem auditoria final independente, merge ou release.

## RC06-07 / candidato de comparação readiness e Documents CI-06.03

Workflow 47316921987: 408/408 execuções unitárias, 84 M04, 93 M03, 52/54 grupos, 106/108 slots, PS5.1 16/18. Ambos jobs falhos: status 1, stdout vazio, stderr 476 bytes / oito CRLF, readiness InvalidArgument com kind/id other, um diretório excedente sem extensão. Ver comentário 7408943281 do PR #7. Microsoft documenta localização padrão dos jobs Windows PowerShell 5.1 como HOME/Documents (https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/start-job?view=powershell-5.1); hipótese, não prova do diretório ou erro.

Separar readiness em deadline, primeiro/repetido Receive-Job, contagem, sleep e condição; ampliar classificações finitas de erros de argumento e registrar indícios finitos de estado do job e origem do erro sem identificadores ou caminhos brutos. Parent-cmdlet e child-match são observações, não atribuição definitiva. Predicados de nomes fixos Documents, Microsoft, WindowsPowerShell e PowerShell não expõem nomes desconhecidos nem aceitam entradas extras. Executar duas comparações diagnósticas nativas PS5.1 background em laboratórios novos, baseline e home/Documents privado pré-criado, com identidade de diretório rastreada, mesmo job fixo original e streams/inventário estritos. Registrar resultados fora dos casos principais; sem fallback ou promoção a PASS curricular. Entradas desconhecidas seguem rejeitadas e não são excluídas ou movidas. Casos principais intactos até evidência comparativa real; sem alegar correção funcional. Três métodos sintéticos de regressão adicionados: planejados 139 por runner / 417 agregados, 31 M04 por runner / 93 agregados, 93 M03 agregados, 54 grupos / 108 slots, 48 etapas workflow. HOLD, sem merge ou release.

Uma operação comparativa pode ficar NOT-VERIFIED sem crédito curricular; falha de guard na preparação/cleanup do laboratório bloqueia independentemente o gate do workflow, sem mudar contagens principais.

## RC06-09 / simplificação corretiva CR-06.01

Workflow 47318886048: 417/417 execuções unitárias, 93 M04, 93 M03, 52/54 grupos, 106/108 casos principais. Ambas as comparações nativas HOME/Documents falharam igualmente; pré-criação refutada como correção suficiente. Primeiro Receive-Job PSArgumentException, InvalidArgument, pai/filho Running, predicado fixo Microsoft verdadeiro. CI-06.03 aberto, causa não estabelecida. Ver RC06-09 PR #7 comentário 7409373797. Finding Codex P2 4798772255: catch amplo absorvia falha de cleanup não comprovado. Remover supressão interna; falha de invocação, status, streams exatos ou cleanup do laboratório reprova comparação histórica. Retirar comparação refutada do CI rotineiro; manter função e regressões, sem nova comparação nativa acionada por run(). Sem reduzir 54 grupos/108 casos obrigatórios ou oráculos estritos. Um novo método sintético cobre falha de cleanup direto, resultado nativo não zero, stderr inesperado, ausência de conclusão e resultado positivo. Esperados 140 métodos/runner, 420 agregados, 96 M04, 93 M03. Candidato CR-06.01 pendente CI/Codex; sem alegar saída aninhada efetiva em falhas. CI-06.03 permanece HOLD; simplificação material da cobertura nativa legada exige aprovação explícita. Sem merge ou release.

## Encerramento oficial RC06-16 (substitui todos os registros históricos HOLD e planejados)

Sprint 06 encerrada em 04/12/2026, 24/24 aceitos. Main exata assinada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, branch feature excluída, Ruleset 28407104 intacto. CI pós-merge tentativa 1: 426/426 execuções unitárias (142 por runner; 102 M04, 93 M03), 48/48 etapas; 108 slots planejados, 106/106 nativos obrigatórios, exatamente dois slots ilustrativos Windows PowerShell 5.1 não executados (jobs B e stop-process B), 52 grupos integralmente nativos e dois mistos, zero falhas. CR-06.01 encerrado, CI-06.01–02 PASS, CI-06.03 exceção de cobertura autorizada, não defeito corrigido nem causa comprovada; M04-01–02 PASS, M04-03 PASS condicional. Os 27 findings históricos permanecem encerrados. 117 arquivos de aulas localizadas (90 blobs anteriores idênticos), 39 publicados / 49 planejados, 88 IDs, 264 caminhos, Standard e 0.2.0 intactos. [Encerramento](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoria](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Todos os AC-06.01–24 aceitos sob o escopo proporcional revisado. Registros anteriores são preservados como histórico, não requisitos atuais.
