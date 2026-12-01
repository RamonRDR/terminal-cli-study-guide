# Sprint 05 · Ambiente e configuração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Sprint 04 encerrada, 24/24 aceitos. FMA-01–12, CR-01–04 e CI-04.01–04 encerrados. CI pós-merge: 225 execuções unitárias, 42 grupos M02, 193 comandos fixos, 42 steps; zero erros. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Escopo: sete IDs M03 existentes, 21 aulas localizadas, 210 seções obrigatórias; 30 publicados / 58 planejados; 69 blobs anteriores intactos. Standard e contrato 0.2.0 intactos. 05A especificação, 05B aulas, 05C harness/testes, 05D CI real/Codex/auditoria independente, 05E squash explícito e encerramento pós-merge.

Cobertura fixa: sete grupos por shell nativo, dois subprocessos principais por grupo (14 por shell, 84 no total em 42 grupos), mais um filho aninhado no caso de escopo por shell (seis filhos). Linux Bash; macOS Bash/Zsh; Windows CMD/PowerShell 5.1/PowerShell 7. Compare stdout, stderr e status exatos. Precedência PATH usa dois executáveis controlados e duas ordens; diretório atual não contém executável homônimo. Escopo testa herança real de filho e processo independente novo. Perfis testam ausência de marcador em inicialização limpa e leitura de texto fictício, não execução de perfil real. Aliases/funções testam classificação específica e execução de função; CMD testa interno e executável fictício, não DOSKEY. Histórico testa leitura de texto fictício, não histórico interativo. Diagnóstico compara dois marcadores conhecidos.

Isolamento: ambiente filho mínimo explícito, somente caminho de sistema Windows necessário do host, HOME/ZDOTDIR/USERPROFILE/APPDATA/TEMP temporários, PATH fixo, sem BASH_ENV/ENV, sem segredos herdados ou leitura de perfil pessoal. Shells resolvidos antes da restrição; sem imprimir ambiente do host ou caminhos brutos. Sem configuração persistente, elevação, scripts baixados, rede, execução arbitrária de Markdown ou garantia contra concorrência adversarial. Confira nomes/tipos/bytes exatos e hard link único antes/depois, sem symlinks/junções/reparse points. Falhe fechado em divergência. Arquivos home/cache criados pelo runtime ficam fora do inventário fixo de bytes mas agora sujeitos a conferências FMA-13 de tipo/link e removidos com laboratório. Flags limpas não eliminam todo código de inicialização do sistema. Comportamento interativo, WSL/Git Bash/emuladores e compatibilidade geral não testados. Contagens planejadas, pendentes de CI real.

Inventário de regressões: 11 novos métodos M03 e um curricular; meta histórica inicial de 87 métodos unitários por runner (261 total). Método de transporte Windows retorna sem asserções nativas nos demais SOs. Oráculo de fluxos, ambiente explícito, ordem PATH, entrada inesperada, hard link de conteúdo idêntico, mutação, raiz vazia e rejeição de comando/prefixo cobertos. Métodos agregados não equivalem a casos nativos.

## Critérios de aceite

- [ ] AC-05.01 · Encerramento Sprint 04 e baseline exata
- [ ] AC-05.02 · Governança preservada
- [ ] AC-05.03 · Especificação trilíngue
- [ ] AC-05.04 · Sete aulas canônicas M03
- [ ] AC-05.05 · 21 documentos localizados
- [ ] AC-05.06 · 69 blobs anteriores preservados
- [ ] AC-05.07 · Paridade estrutural e semântica
- [ ] AC-05.08 · Objetivos, IDs e dependências canônicos
- [ ] AC-05.09 · 264 caminhos preservados
- [ ] AC-05.10 · Inventário Standard preservado
- [ ] AC-05.11 · Contrato 0.2.0 preservado
- [ ] AC-05.12 · 30 publicados / 58 planejados
- [ ] AC-05.13 · Variáveis de ambiente
- [ ] AC-05.14 · PATH e resolução de executáveis
- [ ] AC-05.15 · Escopo e herança
- [ ] AC-05.16 · Perfis e inicialização
- [ ] AC-05.17 · Aliases e funções
- [ ] AC-05.18 · Histórico e privacidade
- [ ] AC-05.19 · Diagnóstico de ambiente
- [ ] AC-05.20 · Isolamento, segurança e regressões
- [ ] AC-05.21 · CI real em três runners e regressões anteriores
- [ ] AC-05.22 · Codex no HEAD exato e auditoria independente
- [ ] AC-05.23 · Squash explicitamente autorizado
- [ ] AC-05.24 · Pós-merge e encerramento

## RC05-01 / CR-05

RC05-01 / CR-05: workflow inicial 46690862975 excedeu 20 segundos no primeiro caso Windows PowerShell 5.1. Causa permanece hipótese até evidência nativa. Caminho explícito de módulos do executável resolvido (conferir manifestos Management e Utility fornecidos), redefinir PSModulePath antes dos comandos e filho aninhado, acrescentar apenas System32 após os dois caminhos de fixture no PATH PowerShell, cache de análise no laboratório descartável, desativar telemetria/verificação de atualização do PowerShell. Sem herdar PATH, PSModulePath, perfis/histórico ou valores secretos do host. Duas sondagens fixas de inicialização por versão PowerShell (major do motor e provedor de ambiente; quatro subprocessos principais adicionais no Windows), separadas dos 84 comandos curriculares/6 filhos. Timeout limitado a 40 segundos no PowerShell e 20 nos demais, não é a única correção; START/VERIFIED sanitizados com duração e classe de falha, sem argv/stdout/stderr brutos em erro. CR-05: preservar 12 blobs corretos; regressão de bytes confere comandos fixos e uma barra em cada formato, sondagens Bash fixas nativas 7 positivas/1 negativa apenas no Ubuntu e macOS Bash (16 subprocessos totais, distintos dos curriculares e de inicialização). Sem executar Markdown. Cinco métodos adicionais, meta anterior RC05-01 de 92 métodos por runner / 276 no total (posteriormente aprovada), nem todos nativos em todos SOs. Gates pendentes.

[Microsoft PSModulePath](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_psmodulepath?view=powershell-5.1) · [Microsoft environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.6) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7318080042).

### Candidato de correção FMA-13–15

FMA-13: conferir sete diretórios de runtime e descendentes por lstat/tipo/metadados de links, antes e depois de cada invocação fixa, inclusive falha e último subprocesso. Permitir diretórios comuns gerados pelo runtime e arquivos regulares de link único com conteúdo variável; sem inventário de bytes do runtime. Folhas graváveis explícitas ModuleAnalysisCache e history podem estar ausentes ou ser arquivos regulares de link único, não diretórios, symlinks, junções, reparse points ou aliases hard link. Sem seguir links nem ler conteúdo externo do runtime. Preservar exceção de manifestos de módulos de sistema confiáveis e verificações anteriores das fixtures fixas. Sem garantia contra concorrência adversarial ou sandbox de SO. Testar cache comum/ausente, tipo errado, hard link, symlink POSIX existente/pendente, junção/reparse sintéticos, junção Windows nativa, rejeição pré-lançamento e substituição no primeiro/último passo com sucesso/falha e sentinela externa fictícia.

FMA-14/15: seis famílias de aulas revisadas em EN/PT-BR/ES (18 documentos), mantendo dez seções cada, títulos/IDs/objetivos/navegação originais e spans printf corretos. Pré-condição explícita de sessão/conta de treinamento descartável, home/histórico POSIX temporários, limpeza de marcador nomeado sem ler valor anterior, ausência conferida, filho aninhado versus independente, flags de inicialização apenas ilustrativas sem preparação segura, laboratório PATH manual completo com fixtures fictícias exatas, permissão/extensão, diretório work vazio, duas ordens PATH explícitas, igualdade do caminho selecionado antes da execução e contraste por caminho completo. Sem Python/Git obrigatório ao aluno. Prática interativa Windows requer conta de treinamento descartável; caso contrário atividade textual fictícia segura. Aliases e diagnóstico referenciam laboratório conferido. Sem alegar isolamento de conta pessoal ou certificação de histórico interativo.

Oito métodos unitários adicionais (24 métodos M03, 100 métodos totais por runner / 300 execuções planejadas). Preservados 84 comandos curriculares/42 grupos/6 filhos de escopo, quatro sondagens de inicialização, 16 subprocessos Bash documentais e 12 subcasos de bytes positivos/12 negativos CR-05 por runner. Novos controles nativos FMA-14: um contraste herdado fictício e um controle de limpeza por ambiente (12 subprocessos principais, 12 filhos aninhados explícitos). Nova busca nativa FMA-15: duas ordens por ambiente (12 subprocessos principais); comparar caminhos de candidatos reais com laboratório, não imprimir caminhos brutos. Controles estruturais documentais adicionais: 12 positivos e 12 mutações negativas por runner. Contagens sintéticas/de metadados derivadas do código dos métodos, distintas dos subprocessos nativos. Junção nativa Windows usa criação de junção do SO no laboratório descartável; testes symlink POSIX nativos nesse ambiente, simulações de metadados junção/reparse multiplataforma. Gates e reauditoria independente pendentes. 87/261 e 92/276 são metas históricas de candidatos anteriores, não a meta atual. CI-05.01 e CR-05 permanecem encerrados; FMA-13–15 aguardam evidência. [Audit HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7320048313) · [Quality Gates PASS anterior](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7319820260).

### Candidato de correção RC05-02 / CI-05.02

Workflow 46711628489 tentativa 1: Ubuntu 100/100 métodos aprovados, Windows 99/100 (um erro em test_native_inherited_marker_reset), macOS cancelado com steps nulos e log indisponível (404 BlobNotFound). Workflow fixo já desativa fail-fast; causa do cancelamento não comprovada. Falha anterior atingiu oráculo estrito de registros no primeiro shell Windows (CMD), sem registrar índice, status ou comparações individuais de fluxos. Sem causa raiz comprovada de timeout, quoting ou espaços.

Manter oráculo estrito LF/CRLF e status zero/stderr vazio, isolamento e fixtures anteriores. Corrigir transporte fixo CMD: linha bruta, /d /v:off /s /c explícitos nas duas fronteiras, ramos IF agrupados, sem espaços adjacentes a separadores, verificar registro exato M03_SHARED=child dentro do CMD aninhado e presença/ausência do marcador local. Sem herança indiscriminada ou caminhos/fluxos brutos. Adicionar START por shell/modo/índice, status, correspondência exata stdout, stderr vazio e booleano de diferença apenas de espaço final; comparação de espaços é exclusivamente diagnóstica e nunca normalização de aceite. Preservar dois comandos CMD anteriores exatos e transporte anterior como sondagens observacionais apenas Windows para distinguir casos originais; reportar resultados sem usá-los para aprovar substitutos. Cada caso substituto deve passar oráculo estrito original. Reprodução nativa CMD pendente de novo CI. Sem alterações nas aulas ou workflow nesta correção.

Três métodos adicionais (27 métodos M03, 103 por runner / 309 execuções planejadas): transporte CMD fixo positivo/negativo, diagnóstico/oráculo estrito com sanitização, duas invocações diagnósticas CMD antigas nativas (dois possíveis filhos aninhados; contabilizar resultados reais separadamente, não currículo aceito). Seis variantes negativas de fluxo para cinco labels e um caso de sanitização por runner; controles positivos estritos por label. 100/300 era meta anterior; apenas 200 métodos rodaram no workflow com falha. Preservar 42 grupos/84 comandos curriculares/6 filhos, quatro sondagens PowerShell, 16 subprocessos Bash documentais, 72 subcasos de bytes CR-05, 12 invocações de aceite FMA-14/12 filhos explícitos, 12 consultas FMA-15 e 72 subcasos estruturais. Metas anteriores de regressão inalteradas. FMA-13–15 e CI-05.02 abertos até gates no novo HEAD e reauditoria separada; CR-06 resolvido com evidência 4758993254. [Quality Gates HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7321123662).
