# Flujos de desarrollo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de desarrollo local y diagnóstico

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Descubrimiento de herramientas](../../modules/m06/tool-discovery/README.es.md) · [Ciclo de aplicación local](../../modules/m06/local-app/README.es.md) · [Contexto de la CLI de Git](../../modules/m06/git-cli-context/README.es.md) · [Datos estructurados en la CLI](../../modules/m06/structured-data/README.es.md) · [Flujos CLI reproducibles](../../modules/m06/reproducibility/README.es.md) · [Ejecutor de aplicación local](../../projects/local-application-runner/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Consultar estructura del workspace (m08.developer-workflows.inspect-workspace)

Consulte espacio ficticio pequeño antes de comando dev; compruebe cwd y estructura esperada por separado.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.inspect-workspace.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; ls demo`
  - Operandos fijos: `ls demo`
  - Dependencias: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-workspace.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; ls demo`
  - Operandos fijos: `ls demo`
  - Dependencias: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-workspace.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; ls demo`
  - Operandos fijos: `ls demo`
  - Dependencias: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-workspace.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd & dir demo`
  - Operandos fijos: `& dir demo`
  - Dependencias: `builtin` · `shell`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-workspace.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Operandos fijos: `Get-ChildItem -LiteralPath demo`
  - Dependencias: `Get-Location`, `Get-ChildItem` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-workspace.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Operandos fijos: `Get-ChildItem -LiteralPath demo`
  - Dependencias: `Get-Location`, `Get-ChildItem` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Descubrir runtime opcional (m08.developer-workflows.discover-runtime)

Descubra runtime Python local opcional sin instalar; presencia o versión no prueba compatibilidad de aplicación.

Detalles: Solo descubrimiento de candidatos: where.exe en CMD también busca en el directorio actual y Get-Command en PowerShell sin -CommandType Application puede coincidir con otros tipos de comando. Use la consulta confiable de M06 antes de ejecutar algo.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.discover-runtime.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v python3`
  - Operandos fijos: `-v python3`
  - Dependencias: `builtin` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.discover-runtime.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v python3`
  - Operandos fijos: `-v python3`
  - Dependencias: `builtin` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.discover-runtime.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `command -v python3`
  - Operandos fijos: `-v python3`
  - Dependencias: `builtin` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.discover-runtime.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `where.exe python.exe`
  - Operandos fijos: `python.exe`
  - Dependencias: `where.exe` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.discover-runtime.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command python -ErrorAction Stop`
  - Operandos fijos: `python -ErrorAction Stop`
  - Dependencias: `Get-Command` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.discover-runtime.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Command python -ErrorAction Stop`
  - Operandos fijos: `python -ErrorAction Stop`
  - Dependencias: `Get-Command` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `object:CommandInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Ejecutar aplicación local (m08.developer-workflows.run-local-app)

Ejecute aplicación local ficticia fija tras revisar contenido; Python es opcional y puede usarse fixture solo shell.

Detalles: Variante principal solo shell; suplemento Python opcional documentado en M07 P06, sin requisito Python.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Ejecuta o controla hijo propio acotado.

Seguridad: Use worker fijo ficticio revisado, retenga identidad/handle, limite tiempo y salida, confirme salida y limpieza. Nunca detenga por PID arbitrario.

- **ubuntu-bash** · `m08.developer-workflows.run-local-app.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.run-local-app.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `bash ./demo.sh`
  - Operandos fijos: `./demo.sh`
  - Dependencias: `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.run-local-app.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `zsh ./demo.zsh`
  - Operandos fijos: `./demo.zsh`
  - Dependencias: `zsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.run-local-app.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmd.exe /d /c demo.cmd`
  - Operandos fijos: `/d /c demo.cmd`
  - Dependencias: `cmd.exe` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.run-local-app.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `powershell.exe` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.run-local-app.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fijos: `-NoProfile -File .\demo.ps1`
  - Dependencias: `pwsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar estado Git (m08.developer-workflows.inspect-git-status)

Consulte repositorio Git local desechable sin red; Git es opcional, no requisito del alumno.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Inspecciona estado del working tree y del stage; Git puede actualizar metadatos en caché del índice, así que no hay garantía de ausencia de escritura. La salida puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-status.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-status.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-status.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-status.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-status.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-status.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git status --short`
  - Operandos fijos: `status --short`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar diff Git (m08.developer-workflows.inspect-git-diff)

Consulte cambio no staged de archivo ficticio rastreado en repositorio desechable; sin driver diff externo.

Detalles: Diff externo y textconv están deshabilitados, pero un pager configurado no; ejecute con git --no-pager o verifique que no hay pager ni otro helper externo configurado, como en M06.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-diff.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-diff.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-diff.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-diff.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-diff.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-diff.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fijos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencias: `git` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise LASTEXITCODE inmediato de ejecutable nativo; salida textual no es registro de error PowerShell.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar datos JSON (m08.developer-workflows.inspect-json)

Consulte campo estructurado count de objeto JSON ficticio válido pequeño; coincidencia textual no es parser JSON.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.inspect-json.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fijos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencias: `python3` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-json.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fijos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencias: `python3` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-json.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fijos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencias: `python3` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-json.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `python -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fijos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencias: `python` · `optional` · Opcional; instalación no requerida
  - Entrada: `workspace/structured-fixture` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-json.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Operandos fijos: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependencias: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-json.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Operandos fijos: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependencias: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar datos CSV (m08.developer-workflows.inspect-csv)

Consulte campos nombrados de CSV ficticio con coma entre comillas; dividir por coma no es parser CSV.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.inspect-csv.ubuntu-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-csv.macos-bash` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-csv.macos-zsh` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-csv.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-csv.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Import-Csv -LiteralPath demo.csv`
  - Operandos fijos: `-LiteralPath demo.csv`
  - Dependencias: `Import-Csv` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object:PSCustomObject`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-csv.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Import-Csv -LiteralPath demo.csv`
  - Operandos fijos: `-LiteralPath demo.csv`
  - Dependencias: `Import-Csv` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object:PSCustomObject`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

### Registrar contexto de reproducibilidad (m08.developer-workflows.record-reproducibility)

Registre directorio actual y versión del shell localmente; oculte rutas personales y registre versiones exactas de herramientas externas por separado.

Detalles: ver en CMD informa la versión del sistema operativo Windows, no una versión independiente del ejecutable del shell; registre la identidad del ejecutable confiable por separado si hace falta.

Fixture: Espacio demo/ desechable; app fija emite demo, demo.json objeto count=2, demo.csv name,count con coma entre comillas en nombre. Git opcional solo repo aislado sin helpers externos/red; Python opcional.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.developer-workflows.record-reproducibility.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; bash --version`
  - Operandos fijos: `bash --version`
  - Dependencias: `builtin`, `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.record-reproducibility.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; bash --version`
  - Operandos fijos: `bash --version`
  - Dependencias: `builtin`, `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.record-reproducibility.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `pwd; zsh --version`
  - Operandos fijos: `zsh --version`
  - Dependencias: `builtin`, `zsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.record-reproducibility.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cd & ver`
  - Operandos fijos: `& ver`
  - Dependencias: `builtin` · `shell`
  - Entrada: `workspace/structured-fixture` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.record-reproducibility.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location; $PSVersionTable.PSVersion`
  - Operandos fijos: `$PSVersionTable.PSVersion`
  - Dependencias: `Get-Location` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.record-reproducibility.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Location; $PSVersionTable.PSVersion`
  - Operandos fijos: `$PSVersionTable.PSVersion`
  - Dependencias: `Get-Location` · `tool`
  - Entrada: `workspace/structured-fixture` · Salida: `object`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m06.tool-discovery` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../scripting-control/README.es.md)
