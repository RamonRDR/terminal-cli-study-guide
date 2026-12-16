# Sistema y recursos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de inspección de sistema y recursos

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Información del sistema y recursos](../../modules/m04/system-info/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Consultar versión del SO (m08.system-resources.os-version)

Lea información local de versión del sistema; versiones del núcleo y distribución son distintas.

Detalles: Windows PowerShell 5.1 lee OSVersion mediante .NET Framework heredado, que puede informar una versión de compatibilidad; es metadato informado por el runtime, no un oracle independiente del SO.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.os-version.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cat /etc/os-release`
  - Operandos fijos: `/etc/os-release`
  - Dependencias: `cat` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.os-version.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sw_vers`
  - Operandos fijos: `(none)`
  - Dependencias: `sw_vers` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.os-version.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sw_vers`
  - Operandos fijos: `(none)`
  - Dependencias: `sw_vers` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.os-version.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ver`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.os-version.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::OSVersion.Version`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.os-version.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::OSVersion.Version`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar versión del kernel (m08.system-resources.kernel-version)

Consulte núcleo o build del SO informado; no equipare metadatos Windows a release de núcleo POSIX.

Detalles: Windows PowerShell 5.1 lee OSVersion mediante .NET Framework heredado, que puede informar una versión de compatibilidad; trátelo como metadato informado por el runtime.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.kernel-version.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -r`
  - Operandos fijos: `-r`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.kernel-version.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -r`
  - Operandos fijos: `-r`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.kernel-version.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -r`
  - Operandos fijos: `-r`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.kernel-version.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ver`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.kernel-version.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::OSVersion.Version`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.kernel-version.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::OSVersion.Version`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Version`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar arquitectura (m08.system-resources.architecture)

Consulte la arquitectura informada por el entorno seleccionado; arquitectura de máquina, SO y proceso pueden diferir bajo emulación o capas de compatibilidad.

Detalles: El valor de entorno PROCESSOR_ARCHITECTURE en Windows es metadato del entorno del proceso, no prueba independiente de arquitectura nativa del host. Consulte M04 para el oráculo nativo supervisado separado.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.architecture.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -m`
  - Operandos fijos: `-m`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.architecture.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -m`
  - Operandos fijos: `-m`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.architecture.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uname -m`
  - Operandos fijos: `-m`
  - Dependencias: `uname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.architecture.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo %PROCESSOR_ARCHITECTURE%`
  - Operandos fijos: `%PROCESSOR_ARCHITECTURE%`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.architecture.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PROCESSOR_ARCHITECTURE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.architecture.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `$env:PROCESSOR_ARCHITECTURE`
  - Operandos fijos: `(none)`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar nombre del host (m08.system-resources.hostname)

Lea nombre local del host sin enviar petición de red; trate identificadores reales como privados.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.hostname.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `hostname`
  - Operandos fijos: `(none)`
  - Dependencias: `hostname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.hostname.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `hostname`
  - Operandos fijos: `(none)`
  - Dependencias: `hostname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.hostname.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `hostname`
  - Operandos fijos: `(none)`
  - Dependencias: `hostname` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.hostname.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `hostname`
  - Operandos fijos: `(none)`
  - Dependencias: `hostname.exe` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.hostname.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::MachineName`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.hostname.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::MachineName`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar CPU (m08.system-resources.cpu-info)

Consulte CPU local; cantidad de procesadores lógicos no es necesariamente núcleos físicos.

Detalles: El recuento es de procesadores lógicos visibles para este proceso; puede variar con la versión del SO, grupos de procesadores, afinidad y valores heredados del entorno como NUMBER_OF_PROCESSORS.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.cpu-info.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `getconf _NPROCESSORS_ONLN`
  - Operandos fijos: `_NPROCESSORS_ONLN`
  - Dependencias: `getconf` · `tool`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.cpu-info.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sysctl -n hw.logicalcpu`
  - Operandos fijos: `-n hw.logicalcpu`
  - Dependencias: `sysctl` · `tool`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.cpu-info.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sysctl -n hw.logicalcpu`
  - Operandos fijos: `-n hw.logicalcpu`
  - Dependencias: `sysctl` · `tool`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.cpu-info.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo %NUMBER_OF_PROCESSORS%`
  - Operandos fijos: `%NUMBER_OF_PROCESSORS%`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.cpu-info.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::ProcessorCount`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.cpu-info.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Environment]::ProcessorCount`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-system` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar memoria (m08.system-resources.memory-info)

Consulte información local de memoria; libre, disponible y total no son intercambiables.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.memory-info.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `free -b`
  - Operandos fijos: `-b`
  - Dependencias: `free` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.memory-info.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sysctl -n hw.memsize`
  - Operandos fijos: `-n hw.memsize`
  - Dependencias: `sysctl` · `tool`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.memory-info.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sysctl -n hw.memsize`
  - Operandos fijos: `-n hw.memsize`
  - Dependencias: `sysctl` · `tool`
  - Entrada: `local-system` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.memory-info.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.memory-info.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Operandos fijos: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependencias: `Get-CimInstance`, `Select-Object` · `tool`
  - Entrada: `local-system` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.memory-info.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Operandos fijos: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependencias: `Get-CimInstance`, `Select-Object` · `tool`
  - Entrada: `local-system` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar espacio en disco (m08.system-resources.disk-space)

Consulte espacio libre del volumen del espacio desechable actual; unidades y propiedades de proveedor difieren.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.disk-space.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `df -k .`
  - Operandos fijos: `-k .`
  - Dependencias: `df` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.disk-space.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `df -k .`
  - Operandos fijos: `-k .`
  - Dependencias: `df` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.disk-space.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `df -k .`
  - Operandos fijos: `-k .`
  - Dependencias: `df` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.disk-space.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir .`
  - Operandos fijos: `.`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.disk-space.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-PSDrive -Name $PWD.Drive.Name`
  - Operandos fijos: `-Name $PWD.Drive.Name`
  - Dependencias: `Get-PSDrive` · `tool`
  - Entrada: `local-system` · Salida: `object:PSDriveInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.disk-space.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-PSDrive -Name $PWD.Drive.Name`
  - Operandos fijos: `-Name $PWD.Drive.Name`
  - Dependencias: `Get-PSDrive` · `tool`
  - Entrada: `local-system` · Salida: `object:PSDriveInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

### Consultar tiempo de actividad (m08.system-resources.uptime)

Consulte tiempo de actividad u hora de arranque local; medidas relacionadas, no campos idénticos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Información local de solo lectura; consulte volumen del espacio desechable, oculte detalles reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.system-resources.uptime.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uptime`
  - Operandos fijos: `(none)`
  - Dependencias: `uptime` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.uptime.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uptime`
  - Operandos fijos: `(none)`
  - Dependencias: `uptime` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.uptime.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `uptime`
  - Operandos fijos: `(none)`
  - Dependencias: `uptime` · `tool`
  - Entrada: `local-system` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.uptime.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.uptime.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Operandos fijos: `Win32_OperatingSystem).LastBootUpTime`
  - Dependencias: `Get-CimInstance` · `tool`
  - Entrada: `local-system` · Salida: `object:DateTime`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.uptime.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Operandos fijos: `Win32_OperatingSystem).LastBootUpTime`
  - Dependencias: `Get-CimInstance` · `tool`
  - Entrada: `local-system` · Salida: `object:DateTime`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.system-info` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../permissions-identity/README.es.md) · [Siguiente](../network/README.es.md)
