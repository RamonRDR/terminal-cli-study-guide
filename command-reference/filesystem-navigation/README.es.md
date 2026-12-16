# Sistema de archivos y navegación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de navegación e inspección

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Navegación en directorios](../../modules/m01/navigation/README.es.md) · [Listado de directorios](../../modules/m01/listing/README.es.md) · [Rutas y ubicaciones](../../modules/m01/paths/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Directorio actual (m08.filesystem-navigation.current-directory)

Muestre o consulte el directorio actual; una ubicación PowerShell puede depender del proveedor.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.current-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.current-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.current-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.current-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.current-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-Location` · `tool`
  - Entrada: `path/session` · Salida: `object:PathInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.current-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-Location` · `tool`
  - Entrada: `path/session` · Salida: `object:PathInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Cambiar directorio (m08.filesystem-navigation.change-directory)

Entre en el directorio ficticio demo existente; /d en CMD también cambia la unidad.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.filesystem-navigation.change-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.change-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.change-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.change-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd /d demo`
  - Operandos fijos: `/d demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.change-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.change-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Ir al directorio padre (m08.filesystem-navigation.parent-directory)

Suba un nivel desde un hijo del espacio desechable; compruebe el destino antes.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.filesystem-navigation.parent-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd ..`
  - Operandos fijos: `..`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.parent-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd ..`
  - Operandos fijos: `..`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.parent-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd ..`
  - Operandos fijos: `..`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.parent-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd ..`
  - Operandos fijos: `..`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.parent-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location ..`
  - Operandos fijos: `..`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.parent-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location ..`
  - Operandos fijos: `..`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Ir al directorio personal (m08.filesystem-navigation.home-directory)

Resuelva y entre en un home aislado, no el real; CMD y PowerShell usan sintaxis distintas.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.filesystem-navigation.home-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd "$HOME"`
  - Operandos fijos: `"$HOME"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.home-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd "$HOME"`
  - Operandos fijos: `"$HOME"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.home-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd "$HOME"`
  - Operandos fijos: `"$HOME"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.home-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd /d "%USERPROFILE%"`
  - Operandos fijos: `/d "%USERPROFILE%"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.home-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location -LiteralPath $env:USERPROFILE`
  - Operandos fijos: `-LiteralPath $env:USERPROFILE`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.home-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Location -LiteralPath $env:USERPROFILE`
  - Operandos fijos: `-LiteralPath $env:USERPROFILE`
  - Dependencias: `Set-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Listar directorio (m08.filesystem-navigation.list-directory)

Liste hijos inmediatos de demo; el formato y la inclusión de ocultos varían.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.list-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls demo`
  - Operandos fijos: `demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls demo`
  - Operandos fijos: `demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls demo`
  - Operandos fijos: `demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Listar elementos ocultos (m08.filesystem-navigation.list-hidden)

Incluya elementos ocultos; nombres con punto inicial y atributos Windows son distintos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.list-hidden.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -a demo`
  - Operandos fijos: `-a demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-hidden.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -a demo`
  - Operandos fijos: `-a demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-hidden.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -a demo`
  - Operandos fijos: `-a demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-hidden.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /a demo`
  - Operandos fijos: `/a demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-hidden.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Force`
  - Operandos fijos: `-LiteralPath demo -Force`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-hidden.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Force`
  - Operandos fijos: `-LiteralPath demo -Force`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Listar recursivamente (m08.filesystem-navigation.list-recursive)

Recorra un árbol ficticio normal sin seguir enlaces; controle profundidad y tamaño de salida.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.list-recursive.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -print`
  - Operandos fijos: `demo -print`
  - Dependencias: `find` · `tool`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-recursive.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -print`
  - Operandos fijos: `demo -print`
  - Dependencias: `find` · `tool`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-recursive.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -print`
  - Operandos fijos: `demo -print`
  - Dependencias: `find` · `tool`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-recursive.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /s /b demo`
  - Operandos fijos: `/s /b demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-recursive.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse`
  - Operandos fijos: `-LiteralPath demo -Recurse`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-recursive.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse`
  - Operandos fijos: `-LiteralPath demo -Recurse`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Salida: `object:FileSystemInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Listar detalles (m08.filesystem-navigation.list-details)

Consulte nombres y metadatos mostrados; columnas Windows y POSIX no son intercambiables.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.list-details.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -l demo`
  - Operandos fijos: `-l demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-details.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -l demo`
  - Operandos fijos: `-l demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-details.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -l demo`
  - Operandos fijos: `-l demo`
  - Dependencias: `ls` · `tool`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-details.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir demo`
  - Operandos fijos: `demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-details.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Operandos fijos: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependencias: `Get-ChildItem`, `Select-Object` · `tool`
  - Entrada: `path/session` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-details.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Operandos fijos: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependencias: `Get-ChildItem`, `Select-Object` · `tool`
  - Entrada: `path/session` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Resolver ruta absoluta (m08.filesystem-navigation.absolute-path)

Resuelva un directorio existente a ruta absoluta; rutas léxicas y físicas pueden diferir.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.absolute-path.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(cd demo && pwd -P)`
  - Operandos fijos: `demo && pwd -P)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.absolute-path.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(cd demo && pwd -P)`
  - Operandos fijos: `demo && pwd -P)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.absolute-path.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(cd demo && pwd -P)`
  - Operandos fijos: `demo && pwd -P)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.absolute-path.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for %I in (demo) do @echo %~fI`
  - Operandos fijos: `%I in (demo) do @echo %~fI`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.absolute-path.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Resolve-Path -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Resolve-Path` · `tool`
  - Entrada: `path/session` · Salida: `object:PathInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.absolute-path.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Resolve-Path -LiteralPath demo`
  - Operandos fijos: `-LiteralPath demo`
  - Dependencias: `Resolve-Path` · `tool`
  - Entrada: `path/session` · Salida: `object:PathInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Combinar componentes de ruta (m08.filesystem-navigation.join-path)

Combine componentes fijos de directorio y archivo; unir no prueba existencia ni confinamiento.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.join-path.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s/%s\n' demo note.txt`
  - Operandos fijos: `'%s/%s\n' demo note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.join-path.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s/%s\n' demo note.txt`
  - Operandos fijos: `'%s/%s\n' demo note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.join-path.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s/%s\n' demo note.txt`
  - Operandos fijos: `'%s/%s\n' demo note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.join-path.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo\note.txt`
  - Operandos fijos: `demo\note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.join-path.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Join-Path -Path demo -ChildPath note.txt`
  - Operandos fijos: `-Path demo -ChildPath note.txt`
  - Dependencias: `Join-Path` · `tool`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.join-path.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Join-Path -Path demo -ChildPath note.txt`
  - Operandos fijos: `-Path demo -ChildPath note.txt`
  - Dependencias: `Join-Path` · `tool`
  - Entrada: `path/session` · Salida: `text:path`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Comprobar existencia de ruta (m08.filesystem-navigation.path-exists)

Compruebe existencia de una ruta ficticia regular; existencia no garantiza identidad ni tipo.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.filesystem-navigation.path-exists.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -e demo/note.txt`
  - Operandos fijos: `-e demo/note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.path-exists.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -e demo/note.txt`
  - Operandos fijos: `-e demo/note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.path-exists.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -e demo/note.txt`
  - Operandos fijos: `-e demo/note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.path-exists.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `if exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Operandos fijos: `exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.path-exists.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Test-Path -LiteralPath demo/note.txt`
  - Operandos fijos: `-LiteralPath demo/note.txt`
  - Dependencias: `Test-Path` · `tool`
  - Entrada: `path/session` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.path-exists.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Test-Path -LiteralPath demo/note.txt`
  - Operandos fijos: `-LiteralPath demo/note.txt`
  - Dependencias: `Test-Path` · `tool`
  - Entrada: `path/session` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

### Usar pila de directorios (m08.filesystem-navigation.directory-stack)

Guarde y restaure el directorio en la misma sesión desechable; compruebe ambas transiciones.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Raíz desechable con demo/ sin enlaces y note.txt; home aislado; compruebe cwd y destino.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.filesystem-navigation.directory-stack.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pushd demo && popd`
  - Operandos fijos: `demo && popd`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.directory-stack.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pushd demo && popd`
  - Operandos fijos: `demo && popd`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.directory-stack.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pushd demo && popd`
  - Operandos fijos: `demo && popd`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.directory-stack.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pushd demo && popd`
  - Operandos fijos: `demo && popd`
  - Dependencias: `builtin` · `shell`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.directory-stack.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Operandos fijos: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependencias: `Push-Location`, `Pop-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.directory-stack.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Operandos fijos: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependencias: `Push-Location`, `Pop-Location` · `tool`
  - Entrada: `path/session` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.navigation` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../command-discovery/README.es.md) · [Siguiente](../file-management/README.es.md)
