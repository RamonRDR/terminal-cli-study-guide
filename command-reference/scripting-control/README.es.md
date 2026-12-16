# Scripts y flujo de control

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de control de flujo y automatización

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Argumentos y entrada](../../modules/m05/script-arguments/README.es.md) · [Condicionales](../../modules/m05/conditions/README.es.md) · [Bucles e iteración](../../modules/m05/loops/README.es.md) · [Funciones y reutilización](../../modules/m05/functions/README.es.md) · [Gestión de errores](../../modules/m05/error-handling/README.es.md) · [Idempotencia y simulación](../../modules/m05/idempotency/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Ejecutar script fijo (m08.scripting-control.run-fixed-script)

Ejecute script conocido en shell apropiado en espacio desechable; sin script descargado no fiable ni bypass de política.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.scripting-control.run-fixed-script.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.run-fixed-script.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.run-fixed-script.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `zsh ./demo.zsh`
  - Operandos fijos: `./demo.zsh`
  - Dependencias: `zsh` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.run-fixed-script.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmd.exe /d /c demo.cmd`
  - Operandos fijos: `/d /c demo.cmd`
  - Dependencias: `cmd.exe` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.run-fixed-script.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `powershell.exe` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.run-fixed-script.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `pwsh` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Leer argumentos (m08.scripting-control.read-arguments)

Lea primer argumento de script fijo invocado con demo; convenciones posicionales y arrays difieren.

Detalles: Dentro de script invocado con demo, no prompt CMD interactivo.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.read-arguments.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$1"`
  - Operandos fijos: `'%s\n' "$1"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.read-arguments.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$1"`
  - Operandos fijos: `'%s\n' "$1"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.read-arguments.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$1"`
  - Operandos fijos: `'%s\n' "$1"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.read-arguments.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo %~1`
  - Operandos fijos: `%~1`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.read-arguments.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$args[0]`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.read-arguments.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$args[0]`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Consultar estado de salida (m08.scripting-control.inspect-exit-status)

Consulte estado del comando nativo fijo inmediatamente anterior; código nativo PowerShell no equivale al éxito de cmdlet.

Detalles: En CMD, %ERRORLEVEL% muestra el código de salida dinámico solo con command extensions habilitadas y sin variable de entorno llamada ERRORLEVEL; límpiela con set "ERRORLEVEL=" antes del comando observado. En PowerShell, LASTEXITCODE es el código de salida definido por el programa nativo inmediatamente anterior; para cmdlets revise $? y registros de error.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.inspect-exit-status.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$?"`
  - Operandos fijos: `'%s\n' "$?"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.inspect-exit-status.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$?"`
  - Operandos fijos: `'%s\n' "$?"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.inspect-exit-status.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$?"`
  - Operandos fijos: `'%s\n' "$?"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.inspect-exit-status.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo %ERRORLEVEL%`
  - Operandos fijos: `%ERRORLEVEL%`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.inspect-exit-status.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$LASTEXITCODE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.inspect-exit-status.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$LASTEXITCODE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Rama condicional (m08.scripting-control.conditional-branch)

Bifurque por predicado explícito de archivo conocido; distinga ausente de fallo de lectura en flujos reales.

Detalles: CMD IF EXIST incluye directorios; esta fixture los excluye.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.conditional-branch.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fijos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.conditional-branch.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fijos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.conditional-branch.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Operandos fijos: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.conditional-branch.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if exist note.txt (echo READY) else (echo ABSENT)`
  - Operandos fijos: `exist note.txt (echo READY) else (echo ABSENT)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.conditional-branch.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Operandos fijos: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependencias: `Test-Path` · `tool`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.conditional-branch.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Operandos fijos: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependencias: `Test-Path` · `tool`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Iterar valores (m08.scripting-control.iterate-values)

Itere dos valores ficticios fijos en orden; FOR interactivo CMD usa un porcentaje y batch usa dos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Imprime los valores fijos; POSIX y PowerShell asignan la variable de bucle x en el ámbito actual del shell o script desechable. Sin cambios de archivos.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.iterate-values.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fijos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.iterate-values.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fijos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.iterate-values.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Operandos fijos: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.iterate-values.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for %X in (alpha beta) do @echo %X`
  - Operandos fijos: `%X in (alpha beta) do @echo %X`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.iterate-values.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `foreach ($x in 'alpha','beta') { $x }`
  - Operandos fijos: `($x in 'alpha','beta') { $x }`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.iterate-values.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `foreach ($x in 'alpha','beta') { $x }`
  - Operandos fijos: `($x in 'alpha','beta') { $x }`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Definir función o rutina reutilizable (m08.scripting-control.define-function)

Defina e ejecute rutina shell fija reutilizable sin efectos externos; etiquetas CMD son subrutinas de script, no funciones shell.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.scripting-control.define-function.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `report() { printf '%s\n' demo; }; report`
  - Operandos fijos: `{ printf '%s\n' demo; }; report`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.define-function.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `report() { printf '%s\n' demo; }; report`
  - Operandos fijos: `{ printf '%s\n' demo; }; report`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.define-function.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `report() { printf '%s\n' demo; }; report`
  - Operandos fijos: `{ printf '%s\n' demo; }; report`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.define-function.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.define-function.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `function Write-Demo { 'demo' }; Write-Demo`
  - Operandos fijos: `Write-Demo { 'demo' }; Write-Demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.define-function.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `function Write-Demo { 'demo' }; Write-Demo`
  - Operandos fijos: `Write-Demo { 'demo' }; Write-Demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Gestionar fallo (m08.scripting-control.handle-failure)

Gestione salida de hijo controlado o error terminante explícitamente; no suprima fallos inesperados.

Detalles: Ilustración solo de la rama: el marcador FAILED muestra un resultado manejado, no el estado de salida original. Para propagar el fallo, capture el estado exacto inmediatamente y salga con él, verificado por un oracle independiente.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.handle-failure.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fijos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.handle-failure.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fijos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.handle-failure.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Operandos fijos: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.handle-failure.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmd.exe /d /c exit 7 || echo FAILED`
  - Operandos fijos: `/d /c exit 7 || echo FAILED`
  - Dependencias: `cmd.exe`, `builtin` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.handle-failure.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Operandos fijos: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.handle-failure.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Operandos fijos: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

### Proteger simulación y aplicación (m08.scripting-control.dry-run-guard)

Muestre acción planeada sin escribir; aplicar requiere ruta protegida separada, no sustitución ciega.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Scripts demo fijos revisados, argumento ficticio demo y note.txt propio; FOR CMD interactivo salvo argumentos posicionales en batch.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.scripting-control.dry-run-guard.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fijos: `'%s\n' 'Would create fresh.txt'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.dry-run-guard.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fijos: `'%s\n' 'Would create fresh.txt'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.dry-run-guard.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' 'Would create fresh.txt'`
  - Operandos fijos: `'%s\n' 'Would create fresh.txt'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.dry-run-guard.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo Would create fresh.txt`
  - Operandos fijos: `Would create fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.dry-run-guard.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Operandos fijos: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.dry-run-guard.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Operandos fijos: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `script/session` · Salida: `text`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m05.script-arguments` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../archive-integrity/README.es.md) · [Siguiente](../developer-workflows/README.es.md)
