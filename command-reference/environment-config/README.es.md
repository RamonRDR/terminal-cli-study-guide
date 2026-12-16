# Entorno y configuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de entorno y configuración

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Variables de entorno](../../modules/m03/environment/README.es.md) · [PATH y resolución](../../modules/m03/path-variable/README.es.md) · [Perfiles e inicio](../../modules/m03/profiles/README.es.md) · [Historial y privacidad](../../modules/m03/shell-history/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Leer variable de entorno (m08.environment-config.read-env)

Lea solo variable ficticia CLI_DEMO en hijo desechable; distinga ausente de vacía.

Detalles: set CLI_DEMO en CMD es consulta por prefijo, no comprobación de nombre exacto: verifique antes que solo existen las variables ficticias CLI_ en el hijo aislado. CMD no conserva variables vacías, así que ausente y vacía no se distinguen allí.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.environment-config.read-env.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.read-env.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.read-env.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.read-env.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `set CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.read-env.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:CLI_DEMO`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.read-env.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:CLI_DEMO`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Definir entorno de sesión (m08.environment-config.set-session-env)

Defina CLI_DEMO en proceso desechable e hijos, nunca valor persistente de usuario o máquina.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.environment-config.set-session-env.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export CLI_DEMO=demo`
  - Operandos fijos: `CLI_DEMO=demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.set-session-env.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export CLI_DEMO=demo`
  - Operandos fijos: `CLI_DEMO=demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.set-session-env.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export CLI_DEMO=demo`
  - Operandos fijos: `CLI_DEMO=demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.set-session-env.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `set "CLI_DEMO=demo"`
  - Operandos fijos: `"CLI_DEMO=demo"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.set-session-env.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:CLI_DEMO = 'demo'`
  - Operandos fijos: `= 'demo'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.set-session-env.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:CLI_DEMO = 'demo'`
  - Operandos fijos: `= 'demo'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Eliminar variable de sesión (m08.environment-config.unset-session-env)

Elimine solo variable ficticia de sesión desechable; confirme ausencia después.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.environment-config.unset-session-env.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `unset CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.unset-session-env.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `unset CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.unset-session-env.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `unset CLI_DEMO`
  - Operandos fijos: `CLI_DEMO`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.unset-session-env.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `set "CLI_DEMO="`
  - Operandos fijos: `"CLI_DEMO="`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.unset-session-env.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Operandos fijos: `-LiteralPath Env:CLI_DEMO`
  - Dependencias: `Remove-Item` · `tool`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.unset-session-env.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Operandos fijos: `-LiteralPath Env:CLI_DEMO`
  - Dependencias: `Remove-Item` · `tool`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Listar variables con seguridad (m08.environment-config.list-env)

Liste solo valores ficticios conocidos; no vuelque entorno real con secretos.

Detalles: set CLI_ en CMD lista toda variable cuyo nombre empieza por CLI_; ejecútelo solo tras verificar que el hijo aislado contiene únicamente CLI_DEMO y CLI_MODE ficticias.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.environment-config.list-env.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO CLI_MODE`
  - Operandos fijos: `CLI_DEMO CLI_MODE`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.list-env.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO CLI_MODE`
  - Operandos fijos: `CLI_DEMO CLI_MODE`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.list-env.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printenv CLI_DEMO CLI_MODE`
  - Operandos fijos: `CLI_DEMO CLI_MODE`
  - Dependencias: `printenv` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.list-env.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `set CLI_`
  - Operandos fijos: `CLI_`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.list-env.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Operandos fijos: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `session-environment` · Salida: `object:DictionaryEntry`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.list-env.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Operandos fijos: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `session-environment` · Salida: `object:DictionaryEntry`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Inspeccionar PATH (m08.environment-config.inspect-path)

Consulte PATH localmente sin publicar rutas reales; delimitadores POSIX y Windows difieren.

Detalles: echo %PATH% en CMD requiere un valor definido sin caracteres especiales; si PATH está indefinido o vacío, echo informa el modo echo en lugar de un valor.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.environment-config.inspect-path.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$PATH"`
  - Operandos fijos: `'%s\n' "$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-path.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$PATH"`
  - Operandos fijos: `'%s\n' "$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-path.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$PATH"`
  - Operandos fijos: `'%s\n' "$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-path.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo %PATH%`
  - Operandos fijos: `%PATH%`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-path.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PATH -split ';'`
  - Operandos fijos: `-split ';'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-path.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PATH -split ';'`
  - Operandos fijos: `-split ';'`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Anteponer al PATH del hijo aislado (m08.environment-config.prepend-child-path)

Anteponer ruta absoluta verificada de tools vacío y confiable solo en hijo desechable; nunca añadir directorio actual o ejecutables desconocidos.

Detalles: Verifique antes que el PATH heredado no está vacío y no tiene entradas vacías o relativas; un PATH vacío deja un componente vacío final que busca en el directorio actual.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Cambia solo la sesión desechable.

Seguridad: Use shell desechable separado con home y entorno aislados. Compruebe destinos y cierre sesión.

- **ubuntu-bash** · `m08.environment-config.prepend-child-path.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export PATH="$PWD/tools:$PATH"`
  - Operandos fijos: `PATH="$PWD/tools:$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.prepend-child-path.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export PATH="$PWD/tools:$PATH"`
  - Operandos fijos: `PATH="$PWD/tools:$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.prepend-child-path.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `export PATH="$PWD/tools:$PATH"`
  - Operandos fijos: `PATH="$PWD/tools:$PATH"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.prepend-child-path.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `set "PATH=%CD%\tools;%PATH%"`
  - Operandos fijos: `"PATH=%CD%\tools;%PATH%"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.prepend-child-path.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Operandos fijos: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependencias: `Join-Path` · `tool`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.prepend-child-path.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Operandos fijos: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependencias: `Join-Path` · `tool`
  - Entrada: `session-environment` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Consultar ubicación del perfil (m08.environment-config.inspect-profile)

Consulte solo ruta esperada del perfil aislado; no ejecute ni edite archivo real de inicio.

Detalles: Solo rutas esperadas de ejemplo, no prueba del archivo cargado.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.environment-config.inspect-profile.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$HOME/.bashrc"`
  - Operandos fijos: `'%s\n' "$HOME/.bashrc"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-profile.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$HOME/.bashrc"`
  - Operandos fijos: `'%s\n' "$HOME/.bashrc"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-profile.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' "$HOME/.zshrc"`
  - Operandos fijos: `'%s\n' "$HOME/.zshrc"`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-profile.windows-cmd` · `unavailable`. Sin recurso directamente correspondiente en el shell; pueden existir flujos externos distintos.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-profile.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$PROFILE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-profile.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$PROFILE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

### Consultar historial ficticio (m08.environment-config.inspect-history)

Consulte sesión aislada con solo comandos ficticios; sin modificación persistente ni divulgación de historial real.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Hijo aislado con CLI_DEMO=demo y CLI_MODE=test ficticios; tools vacío confiable, sin perfiles/historial reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.environment-config.inspect-history.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `history`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-history.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `history`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-history.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `history`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-history.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `doskey /history`
  - Operandos fijos: `/history`
  - Dependencias: `doskey.exe` · `tool`
  - Entrada: `session-environment` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-history.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-History`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-History` · `tool`
  - Entrada: `session-environment` · Salida: `object:HistoryInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-history.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-History`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-History` · `tool`
  - Entrada: `session-environment` · Salida: `object:HistoryInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m03.environment` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../streams-pipelines/README.es.md) · [Siguiente](../process-job-control/README.es.md)
