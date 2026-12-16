# Procesos y tareas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar inspección de procesos y operaciones controladas de tareas

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Inspección de procesos](../../modules/m04/processes/README.es.md) · [Tareas en primer y segundo plano](../../modules/m04/jobs/README.es.md) · [Finalización de procesos desechables](../../modules/m04/stop-process/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Listar procesos (m08.process-job-control.list-processes)

Consulte procesos locales en solo lectura; oculte nombres e IDs del host en vez de publicarlos.

Detalles: Un listado general muestra otros procesos visibles; es solo referencia. La práctica real inspecciona solo su propio shell de práctica o un hijo finito propio, como en M04; nunca publique metadatos reales ni termine procesos desde esta lista.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.process-job-control.list-processes.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -e -o pid,comm`
  - Operandos fijos: `-e -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-processes.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -e -o pid,comm`
  - Operandos fijos: `-e -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-processes.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -e -o pid,comm`
  - Operandos fijos: `-e -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-processes.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tasklist`
  - Operandos fijos: `(none)`
  - Dependencias: `tasklist.exe` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-processes.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Process | Select-Object Id,ProcessName`
  - Operandos fijos: `| Select-Object Id,ProcessName`
  - Dependencias: `Get-Process`, `Select-Object` · `tool`
  - Entrada: `owned-process/job` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-processes.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Process | Select-Object Id,ProcessName`
  - Operandos fijos: `| Select-Object Id,ProcessName`
  - Dependencias: `Get-Process`, `Select-Object` · `tool`
  - Entrada: `owned-process/job` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Consultar proceso seleccionado (m08.process-job-control.inspect-process)

Consulte solo ID conocido del hijo desechable propio; revalide identidad porque PID puede reutilizarse.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.process-job-control.inspect-process.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -p "$child_pid" -o pid,comm`
  - Operandos fijos: `-p "$child_pid" -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.inspect-process.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -p "$child_pid" -o pid,comm`
  - Operandos fijos: `-p "$child_pid" -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.inspect-process.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ps -p "$child_pid" -o pid,comm`
  - Operandos fijos: `-p "$child_pid" -o pid,comm`
  - Dependencias: `ps` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.inspect-process.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tasklist /FI "PID eq %CHILD_PID%"`
  - Operandos fijos: `/FI "PID eq %CHILD_PID%"`
  - Dependencias: `tasklist.exe` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.inspect-process.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Process -Id $childId`
  - Operandos fijos: `-Id $childId`
  - Dependencias: `Get-Process` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Process`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.inspect-process.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Process -Id $childId`
  - Operandos fijos: `-Id $childId`
  - Dependencias: `Get-Process` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Process`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Iniciar hijo propio (m08.process-job-control.start-child)

Ejecute script fijo conocido síncronamente como hijo con vida limitada y sin datos reales; observe salida por separado.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.process-job-control.start-child.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-child.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-child.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `zsh ./demo.zsh`
  - Operandos fijos: `./demo.zsh`
  - Dependencias: `zsh` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-child.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmd.exe /d /c demo.cmd`
  - Operandos fijos: `/d /c demo.cmd`
  - Dependencias: `cmd.exe` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-child.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `powershell.exe` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-child.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `pwsh` · `tool`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Iniciar tarea en segundo plano (m08.process-job-control.start-background)

Inicie worker fijo de vida corta en sesión desechable, reteniendo identidad del hijo o trabajo para limpieza.

Detalles: La fase histórica específica M04 job-B PS5.1 es solo ilustrativa; sin prueba nativa aquí.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.process-job-control.start-background.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sleep 1 & child_pid=$!`
  - Operandos fijos: `1 & child_pid=$!`
  - Dependencias: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-background.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sleep 1 & child_pid=$!`
  - Operandos fijos: `1 & child_pid=$!`
  - Dependencias: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-background.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sleep 1 & child_pid=$!`
  - Operandos fijos: `1 & child_pid=$!`
  - Dependencias: `sleep`, `builtin` · `tool`
  - Entrada: `owned-process/job` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-background.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-background.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Operandos fijos: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependencias: `Start-Job`, `Start-Sleep` · `tool`
  - Entrada: `owned-process/job` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-background.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Operandos fijos: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependencias: `Start-Job`, `Start-Sleep` · `tool`
  - Entrada: `owned-process/job` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Listar tareas de shell (m08.process-job-control.list-jobs)

Consulte trabajos propios del shell en sesión desechable; procesos del SO y trabajos no son intercambiables.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.process-job-control.list-jobs.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `jobs -l`
  - Operandos fijos: `-l`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-jobs.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `jobs -l`
  - Operandos fijos: `-l`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-jobs.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `jobs -l`
  - Operandos fijos: `-l`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-jobs.windows-cmd` · `unavailable`. Sin recurso directamente correspondiente en el shell; pueden existir flujos externos distintos.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-jobs.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Job`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Job`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-jobs.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Job`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Job`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Esperar hijo propio (m08.process-job-control.wait-child)

Espere hijo o trabajo propio retenido e inspeccione resultado; la fixture debe terminar en tiempo limitado.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.process-job-control.wait-child.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wait "$child_pid"`
  - Operandos fijos: `"$child_pid"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `status`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.wait-child.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wait "$child_pid"`
  - Operandos fijos: `"$child_pid"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `status`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.wait-child.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wait "$child_pid"`
  - Operandos fijos: `"$child_pid"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `owned-process/job` · Salida: `status`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.wait-child.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.wait-child.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Wait-Job -Job $job -Timeout 5`
  - Operandos fijos: `-Job $job -Timeout 5`
  - Dependencias: `Wait-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Job`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.wait-child.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Wait-Job -Job $job -Timeout 5`
  - Operandos fijos: `-Job $job -Timeout 5`
  - Dependencias: `Wait-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object:Job`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Recibir salida de tarea (m08.process-job-control.receive-job-output)

Lea salida del trabajo completado identificado; captura stdout POSIX o CMD exige transporte explícito, no equivalente Receive-Job.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Lee y consume la salida en caché del job; use -Keep para conservarla. La salida puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.process-job-control.receive-job-output.ubuntu-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.receive-job-output.macos-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.receive-job-output.macos-zsh` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.receive-job-output.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.receive-job-output.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Receive-Job -Job $job`
  - Operandos fijos: `-Job $job`
  - Dependencias: `Receive-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.receive-job-output.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Receive-Job -Job $job`
  - Operandos fijos: `-Job $job`
  - Dependencias: `Receive-Job` · `tool`
  - Entrada: `owned-process/job` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

### Detener hijo propio con seguridad (m08.process-job-control.stop-owned-child)

Detenga solo worker desechable propio identificado independientemente con handle retenido y ciclo verificado; nunca detenga PID arbitrario.

Detalles: Evidencia M04 por handle retenido no prueba kill/taskkill/Stop-Process sin guarda; consulte flujo supervisado, sin fragmento ejecutable aquí.

Fixture: Worker propio breve e identidad retenida por harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emiten marcador fijo y terminan.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.process-job-control.stop-owned-child.ubuntu-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.stop-owned-child.macos-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.stop-owned-child.macos-zsh` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.stop-owned-child.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.stop-owned-child.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.stop-owned-child.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.processes` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../environment-config/README.es.md) · [Siguiente](../permissions-identity/README.es.md)
