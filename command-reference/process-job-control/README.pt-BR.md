# Processos e tarefas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar inspeção de processos e operações controladas de tarefas

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Inspeção de processos](../../modules/m04/processes/README.pt-BR.md) · [Tarefas em primeiro e segundo plano](../../modules/m04/jobs/README.pt-BR.md) · [Encerramento de processos descartáveis](../../modules/m04/stop-process/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Listar processos (m08.process-job-control.list-processes)

Consulte processos locais somente leitura; oculte nomes e IDs do host em vez de publicá-los.

Detalhes: Listagem geral mostra outros processos visíveis; é apenas referência. Prática real inspeciona só o próprio shell de treino ou filho finito próprio, como no M04; nunca publique metadados reais nem encerre a partir desta lista.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.process-job-control.list-processes.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -e -o pid,comm`
  - Operandos fixos: `-e -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-processes.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -e -o pid,comm`
  - Operandos fixos: `-e -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-processes.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -e -o pid,comm`
  - Operandos fixos: `-e -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-processes.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tasklist`
  - Operandos fixos: `(none)`
  - Dependências: `tasklist.exe` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-processes.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Process | Select-Object Id,ProcessName`
  - Operandos fixos: `| Select-Object Id,ProcessName`
  - Dependências: `Get-Process`, `Select-Object` · `tool`
  - Entrada: `owned-process/job` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-processes.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Process | Select-Object Id,ProcessName`
  - Operandos fixos: `| Select-Object Id,ProcessName`
  - Dependências: `Get-Process`, `Select-Object` · `tool`
  - Entrada: `owned-process/job` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Consultar processo selecionado (m08.process-job-control.inspect-process)

Consulte apenas ID conhecido do filho descartável próprio; revalide identidade pois PID pode ser reutilizado.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.process-job-control.inspect-process.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -p "$child_pid" -o pid,comm`
  - Operandos fixos: `-p "$child_pid" -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.inspect-process.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -p "$child_pid" -o pid,comm`
  - Operandos fixos: `-p "$child_pid" -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.inspect-process.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ps -p "$child_pid" -o pid,comm`
  - Operandos fixos: `-p "$child_pid" -o pid,comm`
  - Dependências: `ps` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.inspect-process.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `tasklist /FI "PID eq %CHILD_PID%"`
  - Operandos fixos: `/FI "PID eq %CHILD_PID%"`
  - Dependências: `tasklist.exe` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.inspect-process.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Process -Id $childId`
  - Operandos fixos: `-Id $childId`
  - Dependências: `Get-Process` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Process`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.inspect-process.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Process -Id $childId`
  - Operandos fixos: `-Id $childId`
  - Dependências: `Get-Process` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Process`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Iniciar filho próprio (m08.process-job-control.start-child)

Execute script fixo conhecido sincronicamente como filho com vida limitada e sem dados reais; observe saída separadamente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.process-job-control.start-child.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-child.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-child.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `zsh ./demo.zsh`
  - Operandos fixos: `./demo.zsh`
  - Dependências: `zsh` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-child.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmd.exe /d /c demo.cmd`
  - Operandos fixos: `/d /c demo.cmd`
  - Dependências: `cmd.exe` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-child.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `powershell.exe` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-child.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `pwsh` · `tool`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Iniciar tarefa em segundo plano (m08.process-job-control.start-background)

Inicie worker fixo de vida curta em sessão descartável, retendo identidade do filho ou job para limpeza.

Detalhes: A fase histórica específica M04 job-B PS5.1 é apenas ilustrativa; sem prova nativa aqui.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.process-job-control.start-background.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sleep 1 & child_pid=$!`
  - Operandos fixos: `1 & child_pid=$!`
  - Dependências: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-background.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sleep 1 & child_pid=$!`
  - Operandos fixos: `1 & child_pid=$!`
  - Dependências: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-background.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sleep 1 & child_pid=$!`
  - Operandos fixos: `1 & child_pid=$!`
  - Dependências: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-background.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-background.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Operandos fixos: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependências: `Start-Job`, `Start-Sleep` · `tool`
  - Entrada: `owned-process/job` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-background.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Operandos fixos: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependências: `Start-Job`, `Start-Sleep` · `tool`
  - Entrada: `owned-process/job` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Listar tarefas do shell (m08.process-job-control.list-jobs)

Consulte jobs próprios do shell na sessão descartável; processos do SO e jobs não são intercambiáveis.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.process-job-control.list-jobs.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `jobs -l`
  - Operandos fixos: `-l`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-jobs.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `jobs -l`
  - Operandos fixos: `-l`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-jobs.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `jobs -l`
  - Operandos fixos: `-l`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-jobs.windows-cmd` · `unavailable`. Sem recurso diretamente correspondente no shell; fluxos externos distintos podem existir.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-jobs.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Job`
  - Operandos fixos: `(none)`
  - Dependências: `Get-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Job`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-jobs.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Job`
  - Operandos fixos: `(none)`
  - Dependências: `Get-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Job`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Aguardar filho próprio (m08.process-job-control.wait-child)

Aguarde filho ou job próprio retido e inspecione resultado; a fixture deve terminar em tempo limitado.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.process-job-control.wait-child.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wait "$child_pid"`
  - Operandos fixos: `"$child_pid"`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `status`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.wait-child.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wait "$child_pid"`
  - Operandos fixos: `"$child_pid"`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `status`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.wait-child.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wait "$child_pid"`
  - Operandos fixos: `"$child_pid"`
  - Dependências: `builtin` · `shell`
  - Entrada: `owned-process/job` · Saída: `status`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.wait-child.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.wait-child.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Wait-Job -Job $job -Timeout 5`
  - Operandos fixos: `-Job $job -Timeout 5`
  - Dependências: `Wait-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Job`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.wait-child.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Wait-Job -Job $job -Timeout 5`
  - Operandos fixos: `-Job $job -Timeout 5`
  - Dependências: `Wait-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object:Job`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Receber saída da tarefa (m08.process-job-control.receive-job-output)

Leia saída do job concluído identificado; captura stdout POSIX ou CMD exige transporte explícito, não equivalente Receive-Job.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Lê e consome a saída em cache do job; use -Keep para mantê-la. Saída pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.process-job-control.receive-job-output.ubuntu-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.receive-job-output.macos-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.receive-job-output.macos-zsh` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.receive-job-output.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.receive-job-output.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Receive-Job -Job $job`
  - Operandos fixos: `-Job $job`
  - Dependências: `Receive-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.receive-job-output.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Receive-Job -Job $job`
  - Operandos fixos: `-Job $job`
  - Dependências: `Receive-Job` · `tool`
  - Entrada: `owned-process/job` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.processes` · `lookup-only`

### Encerrar filho próprio com segurança (m08.process-job-control.stop-owned-child)

Encerre apenas worker descartável próprio identificado independentemente com handle retido e ciclo de vida verificado; nunca encerre PID arbitrário.

Detalhes: Evidência M04 por handle retido não prova kill/taskkill/Stop-Process sem guarda; consulte fluxo supervisionado, sem snippet executável aqui.

Fixture: Worker próprio breve e identidade retida fornecida pelo harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emitem marcador fixo e terminam.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.process-job-control.stop-owned-child.ubuntu-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.stop-owned-child.macos-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.stop-owned-child.macos-zsh` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.stop-owned-child.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.stop-owned-child.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.stop-owned-child.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.processes` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../environment-config/README.pt-BR.md) · [Próximo](../permissions-identity/README.pt-BR.md)
