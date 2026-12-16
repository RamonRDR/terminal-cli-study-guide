# Flujos y pipelines

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar redirección y pipelines sin asumir tipos de salida equivalentes

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Flujos de entrada y salida](../../modules/m02/streams/README.es.md) · [Redirección](../../modules/m02/redirection/README.es.md) · [Pipelines y objetos](../../modules/m02/pipelines/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Escribir en salida estándar (m08.streams-pipelines.write-stdout)

Emita marcador fijo en salida estándar; salida de éxito PowerShell es flujo de objetos antes de conversión nativa.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.streams-pipelines.write-stdout.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo`
  - Operandos fijos: `'%s\n' demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stdout.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo`
  - Operandos fijos: `'%s\n' demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stdout.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo`
  - Operandos fijos: `'%s\n' demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stdout.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stdout.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo'`
  - Operandos fijos: `'demo'`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stdout.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo'`
  - Operandos fijos: `'demo'`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Escribir en salida de error (m08.streams-pipelines.write-stderr)

Emita diagnóstico ficticio; registros de error PowerShell no equivalen a bytes stderr nativos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.streams-pipelines.write-stderr.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo-error >&2`
  - Operandos fijos: `'%s\n' demo-error >&2`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text:stderr`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stderr.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo-error >&2`
  - Operandos fijos: `'%s\n' demo-error >&2`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text:stderr`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stderr.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo-error >&2`
  - Operandos fijos: `'%s\n' demo-error >&2`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text:stderr`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stderr.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo-error 1>&2`
  - Operandos fijos: `demo-error 1>&2`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `text:stderr`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stderr.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Error 'demo-error'`
  - Operandos fijos: `'demo-error'`
  - Dependencias: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `object:ErrorRecord`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stderr.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Error 'demo-error'`
  - Operandos fijos: `'demo-error'`
  - Dependencias: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `object:ErrorRecord`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Redirigir salida estándar (m08.streams-pipelines.redirect-stdout)

Redirija marcador fijo a archivo propio nuevo; puede truncar y la codificación difiere.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stdout.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stdout.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stdout.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stdout.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo>fresh.txt`
  - Operandos fijos: `demo>fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stdout.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' > fresh.txt`
  - Operandos fijos: `'demo' > fresh.txt`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stdout.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' > fresh.txt`
  - Operandos fijos: `'demo' > fresh.txt`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Anexar salida estándar (m08.streams-pipelines.append-stdout)

Anexe salida de éxito a archivo propio verificado; compruebe codificación previa antes de mezclar flujos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.streams-pipelines.append-stdout.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.append-stdout.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.append-stdout.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.append-stdout.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo>>note.txt`
  - Operandos fijos: `demo>>note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.append-stdout.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' >> note.txt`
  - Operandos fijos: `'demo' >> note.txt`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.append-stdout.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' >> note.txt`
  - Operandos fijos: `'demo' >> note.txt`
  - Dependencias: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Redirigir salida de error (m08.streams-pipelines.redirect-stderr)

Capture diagnóstico fijo en archivo nuevo; PowerShell formatea registros de error en vez de conservar bytes nativos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stderr.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fijos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stderr.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fijos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stderr.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fijos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stderr.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(echo demo-error 1>&2) 2>fresh.txt`
  - Operandos fijos: `demo-error 1>&2) 2>fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stderr.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Error 'demo-error' 2> fresh.txt`
  - Operandos fijos: `'demo-error' 2> fresh.txt`
  - Dependencias: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stderr.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Error 'demo-error' 2> fresh.txt`
  - Operandos fijos: `'demo-error' 2> fresh.txt`
  - Dependencias: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Combinar flujos (m08.streams-pipelines.merge-streams)

Combine flujos de éxito y diagnóstico en archivo propio nuevo; orden y tipo dependen del entorno.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.streams-pipelines.merge-streams.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fijos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.merge-streams.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fijos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.merge-streams.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fijos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.merge-streams.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(echo demo & echo error 1>&2) >fresh.txt 2>&1`
  - Operandos fijos: `demo & echo error 1>&2) >fresh.txt 2>&1`
  - Dependencias: `builtin` · `shell`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.merge-streams.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Operandos fijos: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependencias: `Write-Output`, `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.merge-streams.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Operandos fijos: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependencias: `Write-Output`, `Write-Error` · `tool`
  - Entrada: `literal-marker` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Encadenar salida (m08.streams-pipelines.pipe-output)

Encadene salida fija a consumidor; compruebe ambas etapas y distinga texto de objetos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.streams-pipelines.pipe-output.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo | grep -F demo`
  - Operandos fijos: `'%s\n' demo | grep -F demo`
  - Dependencias: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.pipe-output.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo | grep -F demo`
  - Operandos fijos: `'%s\n' demo | grep -F demo`
  - Dependencias: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.pipe-output.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo | grep -F demo`
  - Operandos fijos: `'%s\n' demo | grep -F demo`
  - Dependencias: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.pipe-output.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo|findstr /L demo`
  - Operandos fijos: `demo|findstr /L demo`
  - Dependencias: `builtin`, `findstr.exe` · `tool`
  - Entrada: `text-stream` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.pipe-output.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Operandos fijos: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependencias: `Write-Output`, `Where-Object` · `tool`
  - Entrada: `objects` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.pipe-output.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Operandos fijos: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependencias: `Write-Output`, `Where-Object` · `tool`
  - Entrada: `objects` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

### Proporcionar entrada estándar (m08.streams-pipelines.provide-stdin)

Proporcione contenido fijo a consumidor que lee stdin; entrada de objetos PowerShell es otro mecanismo.

Detalles: Entrada PowerShell no equivale al stdin POSIX portátil; sin variante exacta afirmada.

Fixture: Marcadores ficticios demo/error; note.txt regular con líneas conocidas y fresh.txt ausente salvo destino propio de anexado. Compare bytes solo bajo codificación definida.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.streams-pipelines.provide-stdin.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-stream` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.provide-stdin.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-stream` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.provide-stdin.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-stream` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.provide-stdin.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find /v /c "" < note.txt`
  - Operandos fijos: `/v /c "" < note.txt`
  - Dependencias: `find.exe` · `tool`
  - Entrada: `text-stream` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.provide-stdin.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.provide-stdin.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.streams` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../text-processing/README.es.md) · [Siguiente](../environment-config/README.es.md)
