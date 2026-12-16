# Diagnóstico de red

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar diagnóstico básico de red local de solo lectura

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Diagnóstico básico de red](../../modules/m04/network-diagnostics/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Consultar direcciones locales (m08.network.local-addresses)

Consulte direcciones de interfaces locales sin consultas externas; no publique IPs reales.

Detalles: Los inventarios locales generales son solo referencia en M08; el diagnóstico real sigue la actividad acotada de M04 con registros ficticios. Sin contacto externo, sin publicar inventarios reales, sin crédito nativo.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.local-addresses.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ip address show`
  - Operandos fijos: `address show`
  - Dependencias: `ip` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-addresses.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ifconfig`
  - Operandos fijos: `(none)`
  - Dependencias: `ifconfig` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-addresses.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ifconfig`
  - Operandos fijos: `(none)`
  - Dependencias: `ifconfig` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-addresses.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ipconfig`
  - Operandos fijos: `(none)`
  - Dependencias: `ipconfig.exe` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-addresses.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetIPAddress`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetIPAddress` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-addresses.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetIPAddress`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetIPAddress` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar estado de interfaces (m08.network.interface-state)

Consulte estado de interfaces localmente; sin habilitar, deshabilitar ni configurar.

Detalles: Los inventarios locales generales son solo referencia en M08; el diagnóstico real sigue la actividad acotada de M04 con registros ficticios. Sin contacto externo, sin publicar inventarios reales, sin crédito nativo.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.interface-state.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ip link show`
  - Operandos fijos: `link show`
  - Dependencias: `ip` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.interface-state.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ifconfig`
  - Operandos fijos: `(none)`
  - Dependencias: `ifconfig` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.interface-state.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ifconfig`
  - Operandos fijos: `(none)`
  - Dependencias: `ifconfig` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.interface-state.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `netsh interface show interface`
  - Operandos fijos: `interface show interface`
  - Dependencias: `netsh.exe` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.interface-state.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetAdapter`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetAdapter` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.interface-state.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetAdapter`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetAdapter` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar rutas locales (m08.network.local-routes)

Lea rutas locales sin añadir ni eliminar rutas; oculte topología real.

Detalles: Los inventarios locales generales son solo referencia en M08; el diagnóstico real sigue la actividad acotada de M04 con registros ficticios. Sin contacto externo, sin publicar inventarios reales, sin crédito nativo.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.local-routes.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ip route show`
  - Operandos fijos: `route show`
  - Dependencias: `ip` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-routes.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `netstat -rn`
  - Operandos fijos: `-rn`
  - Dependencias: `netstat` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-routes.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `netstat -rn`
  - Operandos fijos: `-rn`
  - Dependencias: `netstat` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-routes.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `route print`
  - Operandos fijos: `print`
  - Dependencias: `route.exe` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-routes.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetRoute`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetRoute` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-routes.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetRoute`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-NetRoute` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar configuración DNS (m08.network.dns-config)

Consulte configuración local del resolvedor, sin consultar DNS externo; configuración real puede ser sensible.

Detalles: Los inventarios locales generales son solo referencia en M08; el diagnóstico real sigue la actividad acotada de M04 con registros ficticios. Sin contacto externo, sin publicar inventarios reales, sin crédito nativo.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.dns-config.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cat /etc/resolv.conf`
  - Operandos fijos: `/etc/resolv.conf`
  - Dependencias: `cat` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.dns-config.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `scutil --dns`
  - Operandos fijos: `--dns`
  - Dependencias: `scutil` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.dns-config.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `scutil --dns`
  - Operandos fijos: `--dns`
  - Dependencias: `scutil` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.dns-config.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ipconfig /all`
  - Operandos fijos: `/all`
  - Dependencias: `ipconfig.exe` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.dns-config.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-DnsClientServerAddress`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-DnsClientServerAddress` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.dns-config.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-DnsClientServerAddress`
  - Operandos fijos: `(none)`
  - Dependencias: `Get-DnsClientServerAddress` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Resolver nombre local (m08.network.resolve-local-name)

Resuelva solo localhost de fixture si preflight garantiza resolución local; no consulte dominios arbitrarios.

Detalles: Compruebe resolución local de localhost antes; si no, mantenga documental.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.resolve-local-name.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `getent hosts localhost`
  - Operandos fijos: `hosts localhost`
  - Dependencias: `getent` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.resolve-local-name.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dscacheutil -q host -a name localhost`
  - Operandos fijos: `-q host -a name localhost`
  - Dependencias: `dscacheutil` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.resolve-local-name.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dscacheutil -q host -a name localhost`
  - Operandos fijos: `-q host -a name localhost`
  - Dependencias: `dscacheutil` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.resolve-local-name.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.resolve-local-name.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Net.Dns]::GetHostAddresses('localhost')`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-network` · Salida: `object:IPAddress`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.resolve-local-name.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `[Net.Dns]::GetHostAddresses('localhost')`
  - Operandos fijos: `(none)`
  - Dependencias: `dotnet` · `tool`
  - Entrada: `local-network` · Salida: `object:IPAddress`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Comprobar alcance de loopback (m08.network.loopback-reachability)

Envíe una sola sonda acotada al loopback IPv4 numérico; política ICMP puede impedir respuesta.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.loopback-reachability.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ping -c 1 -W 1 127.0.0.1`
  - Operandos fijos: `-c 1 -W 1 127.0.0.1`
  - Dependencias: `ping` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.loopback-reachability.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ping -c 1 -W 1000 127.0.0.1`
  - Operandos fijos: `-c 1 -W 1000 127.0.0.1`
  - Dependencias: `ping` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.loopback-reachability.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ping -c 1 -W 1000 127.0.0.1`
  - Operandos fijos: `-c 1 -W 1000 127.0.0.1`
  - Dependencias: `ping` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.loopback-reachability.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ping -n 1 -w 1000 127.0.0.1`
  - Operandos fijos: `-n 1 -w 1000 127.0.0.1`
  - Dependencias: `ping.exe` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.loopback-reachability.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Test-Connection -ComputerName 127.0.0.1 -Count 1`
  - Operandos fijos: `-ComputerName 127.0.0.1 -Count 1`
  - Dependencias: `Test-Connection` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.loopback-reachability.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Test-Connection -TargetName 127.0.0.1 -Count 1`
  - Operandos fijos: `-TargetName 127.0.0.1 -Count 1`
  - Dependencias: `Test-Connection` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Listar servicios locales en escucha (m08.network.list-listeners)

Consulte solo endpoints locales en escucha; sin escanear otras máquinas y oculte direcciones y procesos reales.

Detalles: Filtro textual macOS no es inventario estructurado exhaustivo de listeners.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Los inventarios locales generales son solo referencia en M08; el diagnóstico real sigue la actividad acotada de M04 con registros ficticios. Sin contacto externo, sin publicar inventarios reales, sin crédito nativo.

- **ubuntu-bash** · `m08.network.list-listeners.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ss -ltn`
  - Operandos fijos: `-ltn`
  - Dependencias: `ss` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.list-listeners.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `netstat -an -p tcp | grep LISTEN`
  - Operandos fijos: `-an -p tcp | grep LISTEN`
  - Dependencias: `netstat`, `grep` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.list-listeners.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `netstat -an -p tcp | grep LISTEN`
  - Operandos fijos: `-an -p tcp | grep LISTEN`
  - Dependencias: `netstat`, `grep` · `tool`
  - Entrada: `local-network` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.list-listeners.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.list-listeners.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetTCPConnection -State Listen`
  - Operandos fijos: `-State Listen`
  - Dependencias: `Get-NetTCPConnection` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.list-listeners.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-NetTCPConnection -State Listen`
  - Operandos fijos: `-State Listen`
  - Dependencias: `Get-NetTCPConnection` · `tool`
  - Entrada: `local-network` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

### Comprobar puerto loopback propio (m08.network.check-owned-port)

Observe listener loopback conocido propio del harness desechable; puerto fijo de fixture aislada, no destino de escaneo.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Diagnóstico local de solo lectura; loopback numérico solo para sonda activa, timeout externo; sin DNS externo, escaneo ni configuración.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.network.check-owned-port.ubuntu-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.check-owned-port.macos-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.check-owned-port.macos-zsh` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.check-owned-port.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.check-owned-port.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.check-owned-port.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m04.network-diagnostics` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../system-resources/README.es.md) · [Siguiente](../archive-integrity/README.es.md)
