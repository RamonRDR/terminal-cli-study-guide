# Búsqueda y metadatos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de búsqueda e inspección de metadatos

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Búsqueda de archivos](../../modules/m01/search-files/README.es.md) · [Metadatos y enlaces](../../modules/m01/metadata-links/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Buscar por nombre (m08.file-search.find-by-name)

Busque en árbol demo delimitado el nombre literal note.txt; sin enlaces en la fixture.

Detalles: Limite el fixture a entradas comunes, visibles y no de sistema con miembros exactos conocidos; comodines y reglas de mayúsculas de CMD pueden coincidir con nombres cortos o con otra capitalización, así que compare con la lista conocida.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.find-by-name.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name note.txt`
  - Operandos fijos: `demo -type f -name note.txt`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-name.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name note.txt`
  - Operandos fijos: `demo -type f -name note.txt`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-name.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name note.txt`
  - Operandos fijos: `demo -type f -name note.txt`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-name.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /s /b /a-d demo\note.txt`
  - Operandos fijos: `/s /b /a-d demo\note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-name.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Operandos fijos: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependencias: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-name.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Operandos fijos: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependencias: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Buscar por extensión (m08.file-search.find-by-extension)

Seleccione archivos regulares con extensión txt; reglas de mayúsculas varían por shell y sistema.

Detalles: Limite el fixture a entradas comunes, visibles y no de sistema con miembros exactos conocidos; comodines y reglas de mayúsculas de CMD pueden coincidir con nombres cortos o con otra capitalización, así que compare con la lista conocida.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.find-by-extension.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name '*.txt'`
  - Operandos fijos: `demo -type f -name '*.txt'`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-extension.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name '*.txt'`
  - Operandos fijos: `demo -type f -name '*.txt'`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-extension.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -name '*.txt'`
  - Operandos fijos: `demo -type f -name '*.txt'`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-extension.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /s /b /a-d demo\*.txt`
  - Operandos fijos: `/s /b /a-d demo\*.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-extension.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Operandos fijos: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-extension.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Operandos fijos: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Buscar por tipo (m08.file-search.find-by-type)

Seleccione archivos regulares en lugar de directorios; fixture ordinaria, enlaces excluidos en preflight.

Detalles: Limite el fixture a entradas comunes, visibles y no de sistema con miembros exactos conocidos; comodines y reglas de mayúsculas de CMD pueden coincidir con nombres cortos o con otra capitalización, así que compare con la lista conocida.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.find-by-type.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f`
  - Operandos fijos: `demo -type f`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-type.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f`
  - Operandos fijos: `demo -type f`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-type.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f`
  - Operandos fijos: `demo -type f`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-type.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `dir /s /b /a-d demo`
  - Operandos fijos: `/s /b /a-d demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-type.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Operandos fijos: `-LiteralPath demo -File -Recurse`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-type.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Operandos fijos: `-LiteralPath demo -File -Recurse`
  - Dependencias: `Get-ChildItem` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Buscar por tamaño (m08.file-search.find-by-size)

Encuentre archivos normales mayores de tres bytes; use bytes en vez de bloques redondeados.

Detalles: Limite el fixture a entradas comunes, visibles y no de sistema con miembros exactos conocidos; comodines y reglas de mayúsculas de CMD pueden coincidir con nombres cortos o con otra capitalización, así que compare con la lista conocida.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.find-by-size.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -size +3c`
  - Operandos fijos: `demo -type f -size +3c`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-size.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -size +3c`
  - Operandos fijos: `demo -type f -size +3c`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-size.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -size +3c`
  - Operandos fijos: `demo -type f -size +3c`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-size.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-size.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Operandos fijos: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependencias: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-size.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Operandos fijos: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependencias: `Get-ChildItem`, `Where-Object` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Buscar por modificación (m08.file-search.find-by-modification)

Encuentre archivos modificados en ventana del último día de la herramienta; importan redondeo y reloj.

Detalles: find -mtime -1 de BSD redondea la antigüedad hacia arriba en periodos completos de 24 horas, así que un archivo reciente puede quedar excluido; GNU y BSD no son equivalentes. Contraste con marcas de tiempo controladas y considere el límite del calendario local.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.find-by-modification.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -mtime -1`
  - Operandos fijos: `demo -type f -mtime -1`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-modification.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -mtime -1`
  - Operandos fijos: `demo -type f -mtime -1`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-modification.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find demo -type f -mtime -1`
  - Operandos fijos: `demo -type f -mtime -1`
  - Dependencias: `find` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-modification.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-modification.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Operandos fijos: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependencias: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-modification.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Operandos fijos: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependencias: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Entrada: `fixture-path` · Salida: `object:FileInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Consultar tamaño (m08.file-search.inspect-file-size)

Consulte tamaño lógico en bytes de note.txt, no bloques asignados.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.inspect-file-size.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -c '%s' note.txt`
  - Operandos fijos: `-c '%s' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-file-size.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%z' note.txt`
  - Operandos fijos: `-f '%z' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-file-size.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%z' note.txt`
  - Operandos fijos: `-f '%z' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-file-size.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for %I in (note.txt) do @echo %~zI`
  - Operandos fijos: `%I in (note.txt) do @echo %~zI`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-file-size.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).Length`
  - Operandos fijos: `-LiteralPath note.txt).Length`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Int64`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-file-size.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).Length`
  - Operandos fijos: `-LiteralPath note.txt).Length`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Int64`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Consultar fechas y horas (m08.file-search.inspect-timestamps)

Consulte modificación; campos GNU y BSD stat difieren y creación no es universal.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.inspect-timestamps.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -c '%y' note.txt`
  - Operandos fijos: `-c '%y' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-timestamps.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Sm' note.txt`
  - Operandos fijos: `-f '%Sm' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-timestamps.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `stat -f '%Sm' note.txt`
  - Operandos fijos: `-f '%Sm' note.txt`
  - Dependencias: `stat` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-timestamps.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for %I in (note.txt) do @echo %~tI`
  - Operandos fijos: `%I in (note.txt) do @echo %~tI`
  - Dependencias: `builtin` · `shell`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-timestamps.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Operandos fijos: `-LiteralPath note.txt).LastWriteTime`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:DateTime`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-timestamps.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Operandos fijos: `-LiteralPath note.txt).LastWriteTime`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object:DateTime`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

### Consultar destino de enlace (m08.file-search.inspect-link-target)

Inspeccione enlace simbólico desechable demo-link precreado sin abrir destino; propiedades varían.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Árbol demo/ pequeño normal con tamaños y fechas conocidos. Solo inspección de enlace usa demo-link precreado, nunca siga destino.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.file-search.inspect-link-target.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `readlink demo-link`
  - Operandos fijos: `demo-link`
  - Dependencias: `readlink` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-link-target.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `readlink demo-link`
  - Operandos fijos: `demo-link`
  - Dependencias: `readlink` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-link-target.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `readlink demo-link`
  - Operandos fijos: `demo-link`
  - Dependencias: `readlink` · `tool`
  - Entrada: `fixture-path` · Salida: `text:path`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-link-target.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-link-target.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath demo-link).Target`
  - Operandos fijos: `-LiteralPath demo-link).Target`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-link-target.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Item -LiteralPath demo-link).Target`
  - Operandos fijos: `-LiteralPath demo-link).Target`
  - Dependencias: `Get-Item` · `tool`
  - Entrada: `fixture-path` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m01.search-files` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../file-management/README.es.md) · [Siguiente](../text-processing/README.es.md)
