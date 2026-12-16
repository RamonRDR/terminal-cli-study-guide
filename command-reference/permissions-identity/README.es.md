# Permisos e identidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de inspección de identidad y acceso de solo lectura

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Permisos y acceso](../../modules/m04/permissions/README.es.md) · [Identidad y mínimo privilegio](../../modules/m04/identity/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Consultar usuario actual (m08.permissions-identity.current-user)

Consulte identidad actual localmente; oculte nombres y dominios reales antes de compartir salida.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.current-user.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.current-user.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.current-user.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.current-user.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.current-user.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.current-user.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe`
  - Operandos fijos: `(none)`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar identificador de usuario (m08.permissions-identity.user-id)

Consulte UID numérico efectivo POSIX o SID del usuario Windows; los formatos y modelos de identidad difieren.

Detalles: POSIX id -u informa UID efectivo por defecto; salida de usuario de whoami en Windows describe SID del usuario del token, no UID POSIX numérico.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.user-id.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -u`
  - Operandos fijos: `-u`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.user-id.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -u`
  - Operandos fijos: `-u`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.user-id.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -u`
  - Operandos fijos: `-u`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.user-id.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami /user`
  - Operandos fijos: `/user`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.user-id.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /user`
  - Operandos fijos: `/user`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.user-id.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /user`
  - Operandos fijos: `/user`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar grupos (m08.permissions-identity.group-memberships)

Consulte grupos locales; el listado no es una decisión completa de acceso efectivo.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.group-memberships.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -Gn`
  - Operandos fijos: `-Gn`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.group-memberships.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -Gn`
  - Operandos fijos: `-Gn`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.group-memberships.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id -Gn`
  - Operandos fijos: `-Gn`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.group-memberships.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami /groups`
  - Operandos fijos: `/groups`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.group-memberships.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /groups`
  - Operandos fijos: `/groups`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.group-memberships.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /groups`
  - Operandos fijos: `/groups`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar identidad efectiva (m08.permissions-identity.effective-identity)

Consulte identidad efectiva y atributos del token sin equiparar UID efectivo POSIX a token Windows.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.effective-identity.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id`
  - Operandos fijos: `(none)`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.effective-identity.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id`
  - Operandos fijos: `(none)`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.effective-identity.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `id`
  - Operandos fijos: `(none)`
  - Dependencias: `id` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.effective-identity.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami /all`
  - Operandos fijos: `/all`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.effective-identity.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /all`
  - Operandos fijos: `/all`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.effective-identity.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `whoami.exe /all`
  - Operandos fijos: `/all`
  - Dependencias: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar modo de permisos (m08.permissions-identity.inspect-mode)

Consulte bits de permisos o atributos Windows mostrados de fixture conocida; atributos Windows no son bits POSIX.

Detalles: Alternativas Windows muestran atributos, no bits POSIX; consulte ACL aparte.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.inspect-mode.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -c '%a' note.txt`
  - Operandos fijos: `-c '%a' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-mode.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Lp' note.txt`
  - Operandos fijos: `-f '%Lp' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-mode.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Lp' note.txt`
  - Operandos fijos: `-f '%Lp' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-mode.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `attrib note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `attrib.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-mode.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).Attributes`
  - Operandos fijos: `-LiteralPath note.txt).Attributes`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileAttributes`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-mode.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).Attributes`
  - Operandos fijos: `-LiteralPath note.txt).Attributes`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileAttributes`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar propietario (m08.permissions-identity.inspect-owner)

Consulte propietario de note.txt ficticio; propiedad no equivale a permisos efectivos completos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.inspect-owner.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -c '%U' note.txt`
  - Operandos fijos: `-c '%U' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-owner.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Su' note.txt`
  - Operandos fijos: `-f '%Su' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-owner.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Su' note.txt`
  - Operandos fijos: `-f '%Su' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-owner.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /q note.txt`
  - Operandos fijos: `/q note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-owner.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Acl -LiteralPath note.txt).Owner`
  - Operandos fijos: `-LiteralPath note.txt).Owner`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-owner.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Acl -LiteralPath note.txt).Owner`
  - Operandos fijos: `-LiteralPath note.txt).Owner`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar ACL (m08.permissions-identity.inspect-acl)

Lea ACL solo de la fixture; herramientas y sistema varían, listar no simula acceso.

Detalles: getfacl opcional; no instale solo por el ejemplo.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.inspect-acl.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `getfacl note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `getfacl` · `optional` · Opcional; instalación no requerida
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-acl.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -le note.txt`
  - Operandos fijos: `-le note.txt`
  - Dependencias: `ls` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-acl.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ls -le note.txt`
  - Operandos fijos: `-le note.txt`
  - Dependencias: `ls` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-acl.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `icacls note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `icacls.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-acl.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Acl -LiteralPath note.txt`
  - Operandos fijos: `-LiteralPath note.txt`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileSecurity`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-acl.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Acl -LiteralPath note.txt`
  - Operandos fijos: `-LiteralPath note.txt`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileSecurity`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

### Consultar restricciones de acceso (m08.permissions-identity.inspect-access)

Consulte predicado de lectura o restricciones ACL mostradas del archivo conocido; sin prueba de escritura ni garantía posterior.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Identidad local de solo lectura o note.txt regular propio; nunca cambie ACL, modo o propietario; oculte identidades reales.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.permissions-identity.inspect-access.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -r note.txt`
  - Operandos fijos: `-r note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-access.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -r note.txt`
  - Operandos fijos: `-r note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-access.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `test -r note.txt`
  - Operandos fijos: `-r note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Salida: `status`
  - Resultado / error: Cero indica condición satisfecha; predicado falso es contraste esperado.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-access.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `icacls note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `icacls.exe` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-access.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Acl -LiteralPath note.txt).Access`
  - Operandos fijos: `-LiteralPath note.txt).Access`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileSystemAccessRule`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-access.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Acl -LiteralPath note.txt).Access`
  - Operandos fijos: `-LiteralPath note.txt).Access`
  - Dependencias: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Salida: `object:FileSystemAccessRule`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m04.permissions` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../process-job-control/README.es.md) · [Siguiente](../system-resources/README.es.md)
