# Scripts e fluxo de controle

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de controle de fluxo e automação

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Argumentos e entrada](../../modules/m05/script-arguments/README.pt-BR.md) · [Condicionais](../../modules/m05/conditions/README.pt-BR.md) · [Laços e iteração](../../modules/m05/loops/README.pt-BR.md) · [Funções e reutilização](../../modules/m05/functions/README.pt-BR.md) · [Tratamento de erros](../../modules/m05/error-handling/README.pt-BR.md) · [Idempotência e simulação](../../modules/m05/idempotency/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Executar script fixo (m08.scripting-control.run-fixed-script)

Execute script conhecido no shell apropriado no workspace descartável; sem script baixado não confiável ou bypass de política.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.scripting-control.run-fixed-script.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.run-fixed-script.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.run-fixed-script.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `zsh ./demo.zsh`
  - Operandos fixos: `./demo.zsh`
  - Dependências: `zsh` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.run-fixed-script.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmd.exe /d /c demo.cmd`
  - Operandos fixos: `/d /c demo.cmd`
  - Dependências: `cmd.exe` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.run-fixed-script.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `powershell.exe` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.run-fixed-script.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `pwsh` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Ler argumentos (m08.scripting-control.read-arguments)

Leia primeiro argumento de script fixo invocado com demo; convenções posicionais e arrays diferem.

Detalhes: Dentro de script invocado com demo, não prompt CMD interativo.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.read-arguments.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$1"`
  - Operandos fixos: `'%s\n' "$1"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.read-arguments.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$1"`
  - Operandos fixos: `'%s\n' "$1"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.read-arguments.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$1"`
  - Operandos fixos: `'%s\n' "$1"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.read-arguments.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo %~1`
  - Operandos fixos: `%~1`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.read-arguments.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$args[0]`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.read-arguments.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$args[0]`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Consultar código de saída (m08.scripting-control.inspect-exit-status)

Consulte status do comando nativo fixo imediatamente anterior; exit code nativo PowerShell não equivale ao sucesso de cmdlet.

Detalhes: No CMD, %ERRORLEVEL% mostra o código de saída dinâmico somente com command extensions habilitadas e sem variável de ambiente chamada ERRORLEVEL; limpe-a com set "ERRORLEVEL=" antes do comando observado. No PowerShell, LASTEXITCODE é o código de saída definido pelo programa nativo imediatamente anterior; para cmdlets confira $? e registros de erro.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.inspect-exit-status.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$?"`
  - Operandos fixos: `'%s\n' "$?"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.inspect-exit-status.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$?"`
  - Operandos fixos: `'%s\n' "$?"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.inspect-exit-status.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$?"`
  - Operandos fixos: `'%s\n' "$?"`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.inspect-exit-status.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo %ERRORLEVEL%`
  - Operandos fixos: `%ERRORLEVEL%`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.inspect-exit-status.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$LASTEXITCODE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.inspect-exit-status.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$LASTEXITCODE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Desvio condicional (m08.scripting-control.conditional-branch)

Desvie por predicado explícito de arquivo conhecido; diferencie ausente de falha de leitura em fluxos reais.

Detalhes: CMD IF EXIST inclui diretórios; esta fixture os exclui.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.conditional-branch.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fixos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.conditional-branch.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fixos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.conditional-branch.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fixos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.conditional-branch.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if exist note.txt (echo READY) else (echo ABSENT)`
  - Operandos fixos: `exist note.txt (echo READY) else (echo ABSENT)`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.conditional-branch.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Operandos fixos: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependências: `Test-Path` · `tool`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.conditional-branch.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Operandos fixos: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependências: `Test-Path` · `tool`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Iterar valores (m08.scripting-control.iterate-values)

Itere dois valores fictícios fixos na ordem; FOR interativo CMD usa um percentual e batch usa dois.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Imprime os valores fixos; POSIX e PowerShell atribuem a variável de laço x no escopo atual do shell ou script descartável. Sem alteração de arquivos.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.iterate-values.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fixos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.iterate-values.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fixos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.iterate-values.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fixos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.iterate-values.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for %X in (alpha beta) do @echo %X`
  - Operandos fixos: `%X in (alpha beta) do @echo %X`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.iterate-values.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `foreach ($x in 'alpha','beta') { $x }`
  - Operandos fixos: `($x in 'alpha','beta') { $x }`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.iterate-values.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `foreach ($x in 'alpha','beta') { $x }`
  - Operandos fixos: `($x in 'alpha','beta') { $x }`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Definir função ou rotina reutilizável (m08.scripting-control.define-function)

Defina e invoque rotina shell fixa reutilizável sem efeitos externos; labels CMD são sub-rotinas de script, não funções shell.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.scripting-control.define-function.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `report() { printf '%s\n' demo; }; report`
  - Operandos fixos: `{ printf '%s\n' demo; }; report`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.define-function.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `report() { printf '%s\n' demo; }; report`
  - Operandos fixos: `{ printf '%s\n' demo; }; report`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.define-function.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `report() { printf '%s\n' demo; }; report`
  - Operandos fixos: `{ printf '%s\n' demo; }; report`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.define-function.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.define-function.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `function Write-Demo { 'demo' }; Write-Demo`
  - Operandos fixos: `Write-Demo { 'demo' }; Write-Demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.define-function.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `function Write-Demo { 'demo' }; Write-Demo`
  - Operandos fixos: `Write-Demo { 'demo' }; Write-Demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Tratar falha (m08.scripting-control.handle-failure)

Trate exit de filho controlado ou erro terminante explicitamente; não suprima falhas inesperadas.

Detalhes: Ilustração apenas do desvio: o marcador FAILED mostra resultado tratado, não o código de saída original. Para propagar a falha, capture o status exato imediatamente e saia com ele, conferido por oracle independente.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.handle-failure.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fixos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.handle-failure.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fixos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.handle-failure.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fixos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.handle-failure.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmd.exe /d /c exit 7 || echo FAILED`
  - Operandos fixos: `/d /c exit 7 || echo FAILED`
  - Dependências: `cmd.exe`, `builtin` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.handle-failure.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Operandos fixos: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.handle-failure.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Operandos fixos: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

### Proteger simulação e aplicação (m08.scripting-control.dry-run-guard)

Exiba ação planejada sem escrever; aplicar exige caminho guardado separado, não substituição cega de comando.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Scripts demo fixos revisados, argumento fictício demo e note.txt próprio; FOR CMD interativo salvo argumentos posicionais em batch.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.scripting-control.dry-run-guard.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fixos: `'%s\n' 'Would create fresh.txt'`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.dry-run-guard.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fixos: `'%s\n' 'Would create fresh.txt'`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.dry-run-guard.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fixos: `'%s\n' 'Would create fresh.txt'`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.dry-run-guard.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo Would create fresh.txt`
  - Operandos fixos: `Would create fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.dry-run-guard.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Operandos fixos: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependências: `New-Item` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.dry-run-guard.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Operandos fixos: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependências: `New-Item` · `tool`
  - Entrada: `script/session` · Saída: `text`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m05.script-arguments` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../archive-integrity/README.pt-BR.md) · [Próximo](../developer-workflows/README.pt-BR.md)
