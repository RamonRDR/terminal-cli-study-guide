# Gestión de archivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones seguras de creación, copia, movimiento y eliminación

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Creación de archivos y directorios](../../modules/m01/create-files/README.es.md) · [Copia y movimiento](../../modules/m01/copy-move/README.es.md) · [Eliminación segura](../../modules/m01/delete-safely/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Crear directorio (m08.file-management.create-directory)

Cree un hijo vacío fresh; el padre debe ser el espacio verificado y el hijo debe estar ausente.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.create-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mkdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `mkdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mkdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `mkdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mkdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `mkdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mkdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType Directory -Path fresh`
  - Operandos fijos: `-ItemType Directory -Path fresh`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:DirectoryInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType Directory -Path fresh`
  - Operandos fijos: `-ItemType Directory -Path fresh`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:DirectoryInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Crear archivo (m08.file-management.create-file)

Cree fresh.txt vacío solo tras comprobar ausencia; touch puede cambiar una marca de tiempo existente.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.create-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `touch fresh.txt`
  - Operandos fijos: `fresh.txt`
  - Dependencias: `touch` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `touch fresh.txt`
  - Operandos fijos: `fresh.txt`
  - Dependencias: `touch` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `touch fresh.txt`
  - Operandos fijos: `fresh.txt`
  - Dependencias: `touch` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type nul > fresh.txt`
  - Operandos fijos: `nul > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType File -Path fresh.txt`
  - Operandos fijos: `-ItemType File -Path fresh.txt`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `New-Item -ItemType File -Path fresh.txt`
  - Operandos fijos: `-ItemType File -Path fresh.txt`
  - Dependencias: `New-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Escribir archivo (m08.file-management.write-file)

Escriba el literal demo en una nueva salida propia; la redirección trunca un destino existente.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.write-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.write-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.write-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo > fresh.txt`
  - Operandos fijos: `'%s\n' demo > fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.write-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo>fresh.txt`
  - Operandos fijos: `demo>fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.write-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Operandos fijos: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependencias: `Set-Content` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.write-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Operandos fijos: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependencias: `Set-Content` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Anexar contenido (m08.file-management.append-file)

Anexe un registro ficticio a archivo regular propio; compruebe bytes previos y codificación.

Detalles: Anexe un registro nuevo solo a un archivo vacío o cuyos bytes previos usen codificación compatible y terminen con salto de línea nativo; si no, el texto se une al último registro.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.append-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.append-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.append-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `printf '%s\n' demo >> note.txt`
  - Operandos fijos: `'%s\n' demo >> note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.append-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `echo demo>>note.txt`
  - Operandos fijos: `demo>>note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.append-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Operandos fijos: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependencias: `Add-Content` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.append-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Operandos fijos: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependencias: `Add-Content` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Copiar archivo (m08.file-management.copy-file)

Copie origen regular note.txt a destino ausente fresh.txt; compruebe bytes exactos después.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.copy-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `copy /b note.txt fresh.txt`
  - Operandos fijos: `/b note.txt fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fijos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencias: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fijos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencias: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Copiar directorio (m08.file-management.copy-directory)

Copie árbol demo pequeño sin enlaces a directorio fresh ausente; compruebe árbol y bytes independientemente.

Detalles: XCOPY /E /I omite archivos ocultos y de sistema sin /H; limite el fixture a entradas comunes visibles y no de sistema y compare miembros, directorios vacíos y bytes.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.copy-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp -R demo fresh`
  - Operandos fijos: `-R demo fresh`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp -R demo fresh`
  - Operandos fijos: `-R demo fresh`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cp -R demo fresh`
  - Operandos fijos: `-R demo fresh`
  - Dependencias: `cp` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `xcopy demo fresh /E /I`
  - Operandos fijos: `demo fresh /E /I`
  - Dependencias: `xcopy.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-directory.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Operandos fijos: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependencias: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-directory.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Operandos fijos: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependencias: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Mover archivo (m08.file-management.move-file)

Mueva note.txt regular propio a fresh.txt ausente dentro del mismo espacio; compruebe ambas rutas.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.move-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.move-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.move-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.move-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `move note.txt fresh.txt`
  - Operandos fijos: `note.txt fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.move-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fijos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencias: `Move-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.move-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fijos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencias: `Move-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Renombrar elemento (m08.file-management.rename-entry)

Renombre archivo regular propio en su directorio actual; el nuevo nombre debe estar libre.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Crea o cambia rutas propias de la fixture.

Seguridad: Compruebe raíz confiable, padre y destino exacto; rechace enlaces, junctions y destinos nuevos ocupados. Anexe solo a regular propio. Compare estado previo y limpie.

- **ubuntu-bash** · `m08.file-management.rename-entry.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt renamed.txt`
  - Operandos fijos: `note.txt renamed.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.rename-entry.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt renamed.txt`
  - Operandos fijos: `note.txt renamed.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.rename-entry.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `mv note.txt renamed.txt`
  - Operandos fijos: `note.txt renamed.txt`
  - Dependencias: `mv` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.rename-entry.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `ren note.txt renamed.txt`
  - Operandos fijos: `note.txt renamed.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.rename-entry.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Operandos fijos: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependencias: `Rename-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.rename-entry.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Operandos fijos: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependencias: `Rename-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Eliminar archivo con seguridad (m08.file-management.remove-file)

Elimine solo fresh.txt regular desechable tras comprobar identidad y tipo; sin comodín ni borrado recursivo.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Elimina exactamente la fixture propia comprobada.

Seguridad: Ilustrativo hasta comprobar independientemente archivo regular propio o directorio vacío. Rechace enlaces, junctions, comodines y fuerza recursiva. Conserve centinela externo.

- **ubuntu-bash** · `m08.file-management.remove-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rm -i fresh.txt`
  - Operandos fijos: `-i fresh.txt`
  - Dependencias: `rm` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rm -i fresh.txt`
  - Operandos fijos: `-i fresh.txt`
  - Dependencias: `rm` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rm -i fresh.txt`
  - Operandos fijos: `-i fresh.txt`
  - Dependencias: `rm` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-file.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `del /p fresh.txt`
  - Operandos fijos: `/p fresh.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-file.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Operandos fijos: `-LiteralPath fresh.txt -Confirm`
  - Dependencias: `Remove-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-file.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Operandos fijos: `-LiteralPath fresh.txt -Confirm`
  - Dependencias: `Remove-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

### Eliminar directorio vacío (m08.file-management.remove-empty-directory)

Elimine solo directorio fresh vacío verificado sin enlace; nunca sustituya por opción recursiva forzada.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt propio con bytes ficticios y demo/ sin enlaces. Destinos fresh o renamed ausentes salvo fixture existente de anexado/borrado.

Efecto: Elimina exactamente la fixture propia comprobada.

Seguridad: Ilustrativo hasta comprobar independientemente archivo regular propio o directorio vacío. Rechace enlaces, junctions, comodines y fuerza recursiva. Conserve centinela externo.

- **ubuntu-bash** · `m08.file-management.remove-empty-directory.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rmdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `rmdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-empty-directory.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rmdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `rmdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-empty-directory.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rmdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `rmdir` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-empty-directory.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `rmdir fresh`
  - Operandos fijos: `fresh`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-empty-directory.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-empty-directory.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m01.create-files` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../filesystem-navigation/README.es.md) · [Siguiente](../file-search/README.es.md)
