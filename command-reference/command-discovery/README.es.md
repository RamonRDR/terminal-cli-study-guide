# Ayuda y descubrimiento de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de localización de comandos y ayuda

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Ayuda y descubrimiento](../../modules/m00/help-discovery/README.es.md) · [Descubrimiento de herramientas](../../modules/m06/tool-discovery/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Localizar comando (m08.command-discovery.locate-command)

Localice el ejecutable o comando resuelto por el shell; revise el resultado antes de ejecutarlo.

Detalles: Los resultados son candidatos, no prueba de identidad del ejecutable: where.exe en CMD sin calificador PATH también busca en el directorio actual. Para resolución confiable de aplicación use la consulta más restringida de M06.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.locate-command.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v printf`
  - Operandos fijos: `-v printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.locate-command.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v printf`
  - Operandos fijos: `-v printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.locate-command.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v printf`
  - Operandos fijos: `-v printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.locate-command.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `where.exe cmd.exe`
  - Operandos fijos: `cmd.exe`
  - Dependencias: `where.exe` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.locate-command.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location`
  - Operandos fijos: `Get-Location`
  - Dependencias: `Get-Command` · `tool`
  - Entrada: `command-name` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.locate-command.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location`
  - Operandos fijos: `Get-Location`
  - Dependencias: `Get-Command` · `tool`
  - Entrada: `command-name` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Identificar tipo de comando (m08.command-discovery.identify-command-kind)

Distinga builtin, alias, función o ejecutable; no infiera equivalencia por el nombre.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.identify-command-kind.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type printf`
  - Operandos fijos: `printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.identify-command-kind.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type printf`
  - Operandos fijos: `printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.identify-command-kind.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type printf`
  - Operandos fijos: `printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.identify-command-kind.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.identify-command-kind.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location | Select-Object CommandType`
  - Operandos fijos: `Get-Location | Select-Object CommandType`
  - Dependencias: `Get-Command`, `Select-Object` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.identify-command-kind.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location | Select-Object CommandType`
  - Operandos fijos: `Get-Location | Select-Object CommandType`
  - Dependencias: `Get-Command`, `Select-Object` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Listar candidatos de comando (m08.command-discovery.list-command-candidates)

Consulte las coincidencias de un comando; importa el orden de búsqueda.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.list-command-candidates.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type -a printf`
  - Operandos fijos: `-a printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.list-command-candidates.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type -a printf`
  - Operandos fijos: `-a printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.list-command-candidates.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type -a printf`
  - Operandos fijos: `-a printf`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.list-command-candidates.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `where.exe cmd.exe`
  - Operandos fijos: `cmd.exe`
  - Dependencias: `where.exe` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.list-command-candidates.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location -All`
  - Operandos fijos: `Get-Location -All`
  - Dependencias: `Get-Command` · `tool`
  - Entrada: `command-name` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.list-command-candidates.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command Get-Location -All`
  - Operandos fijos: `Get-Location -All`
  - Dependencias: `Get-Command` · `tool`
  - Entrada: `command-name` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Consultar uso (m08.command-discovery.view-usage)

Lea un resumen de uso de la herramienta; las opciones dependen de la herramienta.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.view-usage.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls --help`
  - Operandos fijos: `--help`
  - Dependencias: `ls` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.view-usage.macos-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.view-usage.macos-zsh` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.view-usage.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /?`
  - Operandos fijos: `/?`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.view-usage.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help Get-Location`
  - Operandos fijos: `Get-Location`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.view-usage.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help Get-Location`
  - Operandos fijos: `Get-Location`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Leer ayuda detallada (m08.command-discovery.read-help)

Lea documentación local detallada; puede faltar o estar desactualizada.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.read-help.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man ls`
  - Operandos fijos: `ls`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.read-help.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man ls`
  - Operandos fijos: `ls`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.read-help.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man ls`
  - Operandos fijos: `ls`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.read-help.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `help dir`
  - Operandos fijos: `dir`
  - Dependencias: `help.exe` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.read-help.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help Get-Location -Full`
  - Operandos fijos: `Get-Location -Full`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.read-help.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help Get-Location -Full`
  - Operandos fijos: `Get-Location -Full`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Buscar tema de ayuda (m08.command-discovery.find-help-topic)

Busque un tema en el índice local; no encontrarlo no prueba ausencia del comando.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.find-help-topic.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man -k printf`
  - Operandos fijos: `-k printf`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.find-help-topic.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man -k printf`
  - Operandos fijos: `-k printf`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.find-help-topic.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `man -k printf`
  - Operandos fijos: `-k printf`
  - Dependencias: `man` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.find-help-topic.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `help | findstr /I "copy"`
  - Operandos fijos: `| findstr /I "copy"`
  - Dependencias: `help.exe`, `findstr.exe` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.find-help-topic.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help *Location*`
  - Operandos fijos: `*Location*`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.find-help-topic.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Help *Location*`
  - Operandos fijos: `*Location*`
  - Dependencias: `Get-Help` · `tool`
  - Entrada: `command-name` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Consultar versión del comando (m08.command-discovery.inspect-command-version)

Consulte la versión del shell elegido o la compilación de Windows informada por CMD; no es la versión de todas las herramientas externas.

Detalles: CMD ver informa versión/compilación de Windows, no versión de producto independiente de cmd.exe. Las sondas Bash y Zsh se refieren al ejecutable resuelto; PowerShell informa versión del runtime.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.inspect-command-version.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash --version`
  - Operandos fijos: `--version`
  - Dependencias: `bash` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.inspect-command-version.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash --version`
  - Operandos fijos: `--version`
  - Dependencias: `bash` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.inspect-command-version.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `zsh --version`
  - Operandos fijos: `--version`
  - Dependencias: `zsh` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.inspect-command-version.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ver`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.inspect-command-version.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$PSVersionTable.PSVersion`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.inspect-command-version.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$PSVersionTable.PSVersion`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

### Resolver alias (m08.command-discovery.resolve-alias)

Inspeccione la definición del alias, no una implementación supuesta; puede no existir.

Detalles: doskey /macros en CMD lista todas las macros de la consola actual; ejecútelo solo en una consola nueva y aislada con únicamente macros ficticias verificadas. Las macros DOSKEY sustituyen entrada de consola, no son alias POSIX.

Fixture: Shell local desechable y nombres conocidos; ayuda puede faltar.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.command-discovery.resolve-alias.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `alias ll`
  - Operandos fijos: `ll`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.resolve-alias.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `alias ll`
  - Operandos fijos: `ll`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.resolve-alias.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `alias ll`
  - Operandos fijos: `ll`
  - Dependencias: `builtin` · `shell`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.resolve-alias.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `doskey /macros`
  - Operandos fijos: `/macros`
  - Dependencias: `doskey.exe` · `tool`
  - Entrada: `command-name` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.resolve-alias.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Alias dir`
  - Operandos fijos: `dir`
  - Dependencias: `Get-Alias` · `tool`
  - Entrada: `command-name` · Salida: `object:AliasInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.resolve-alias.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Alias dir`
  - Operandos fijos: `dir`
  - Dependencias: `Get-Alias` · `tool`
  - Entrada: `command-name` · Salida: `object:AliasInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m00.help-discovery` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente](../filesystem-navigation/README.es.md)
