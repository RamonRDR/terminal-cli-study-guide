# Procesamiento de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de selección, conteo y transformación de texto

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Lectura de texto](../../modules/m02/read-text/README.es.md) · [Filtrado de texto](../../modules/m02/filter-text/README.es.md) · [Ordenación y transformación](../../modules/m02/transform-text/README.es.md) · [Codificación y finales de línea](../../modules/m02/encoding/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Leer texto (m08.text-processing.read-text)

Lea note.txt ficticio ASCII; interpretar texto no equivale a comparar bytes exactos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.read-text.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cat note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `cat` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.read-text.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cat note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `cat` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.read-text.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cat note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `cat` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.read-text.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `type note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `builtin` · `shell`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.read-text.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt`
  - Operandos fijos: `-LiteralPath note.txt`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.read-text.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt`
  - Operandos fijos: `-LiteralPath note.txt`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Leer primeras líneas (m08.text-processing.first-lines)

Lea como máximo las primeras dos líneas de la fixture textual, preservando el orden.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.first-lines.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `head -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `head` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.first-lines.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `head -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `head` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.first-lines.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `head -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `head` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.first-lines.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.first-lines.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Operandos fijos: `-LiteralPath note.txt -TotalCount 2`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.first-lines.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Operandos fijos: `-LiteralPath note.txt -TotalCount 2`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Leer últimas líneas (m08.text-processing.last-lines)

Lea como máximo las últimas dos líneas de fixture regular, no un registro en vivo.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.last-lines.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tail -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `tail` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.last-lines.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tail -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `tail` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.last-lines.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tail -n 2 note.txt`
  - Operandos fijos: `-n 2 note.txt`
  - Dependencias: `tail` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.last-lines.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.last-lines.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt -Tail 2`
  - Operandos fijos: `-LiteralPath note.txt -Tail 2`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.last-lines.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt -Tail 2`
  - Operandos fijos: `-LiteralPath note.txt -Tail 2`
  - Dependencias: `Get-Content` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Buscar texto literal (m08.text-processing.match-literal)

Seleccione líneas con literal demo; distinga ausencia de coincidencia de error de lectura.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.match-literal.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep -F demo note.txt`
  - Operandos fijos: `-F demo note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-literal.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep -F demo note.txt`
  - Operandos fijos: `-F demo note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-literal.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep -F demo note.txt`
  - Operandos fijos: `-F demo note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-literal.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `findstr /L /C:"demo" note.txt`
  - Operandos fijos: `/L /C:"demo" note.txt`
  - Dependencias: `findstr.exe` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-literal.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Operandos fijos: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependencias: `Select-String` · `tool`
  - Entrada: `text-file` · Salida: `object:MatchInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-literal.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Operandos fijos: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependencias: `Select-String` · `tool`
  - Entrada: `text-file` · Salida: `object:MatchInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Buscar patrón (m08.text-processing.match-pattern)

Busque líneas que empiezan por demo; dialectos regex difieren, el ancla no implica equivalencia general.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.match-pattern.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep '^demo' note.txt`
  - Operandos fijos: `'^demo' note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-pattern.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep '^demo' note.txt`
  - Operandos fijos: `'^demo' note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-pattern.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `grep '^demo' note.txt`
  - Operandos fijos: `'^demo' note.txt`
  - Dependencias: `grep` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-pattern.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `findstr /R /B /C:"demo" note.txt`
  - Operandos fijos: `/R /B /C:"demo" note.txt`
  - Dependencias: `findstr.exe` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Distinga coincidencia, ausencia y fallo de lectura/sintaxis; compruebe estados específicos y registros.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-pattern.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Operandos fijos: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependencias: `Select-String` · `tool`
  - Entrada: `text-file` · Salida: `object:MatchInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-pattern.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Operandos fijos: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependencias: `Select-String` · `tool`
  - Entrada: `text-file` · Salida: `object:MatchInfo`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Contar líneas (m08.text-processing.count-lines)

Cuente registros en fixture ASCII con salto final; wc cuenta saltos, PowerShell cuenta registros.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.count-lines.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-file` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.count-lines.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-file` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.count-lines.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `wc -l < note.txt`
  - Operandos fijos: `-l < note.txt`
  - Dependencias: `wc` · `tool`
  - Entrada: `text-file` · Salida: `text:number`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.count-lines.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `find /v /c "" < note.txt`
  - Operandos fijos: `/v /c "" < note.txt`
  - Dependencias: `find.exe` · `tool`
  - Entrada: `text-file` · Salida: `text:number`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.count-lines.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Operandos fijos: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependencias: `Get-Content`, `Measure-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.count-lines.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Operandos fijos: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependencias: `Get-Content`, `Measure-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:Int32`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Ordenar líneas (m08.text-processing.sort-lines)

Ordene líneas ASCII ficticias; configuración regional y mayúsculas difieren, no suponga igual ordenación.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.sort-lines.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort note.txt`
  - Operandos fijos: `sort note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.sort-lines.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort note.txt`
  - Operandos fijos: `sort note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.sort-lines.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort note.txt`
  - Operandos fijos: `sort note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.sort-lines.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sort < note.txt`
  - Operandos fijos: `< note.txt`
  - Dependencias: `sort.exe` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.sort-lines.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Operandos fijos: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependencias: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.sort-lines.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Operandos fijos: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependencias: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Seleccionar líneas únicas (m08.text-processing.unique-lines)

Seleccione líneas distintas tras ordenar fixture ordinaria; uniq solo une duplicados adyacentes.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.unique-lines.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort -u note.txt`
  - Operandos fijos: `sort -u note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.unique-lines.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort -u note.txt`
  - Operandos fijos: `sort -u note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.unique-lines.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `LC_ALL=C sort -u note.txt`
  - Operandos fijos: `sort -u note.txt`
  - Dependencias: `sort` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.unique-lines.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.unique-lines.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Operandos fijos: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependencias: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.unique-lines.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Operandos fijos: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependencias: `Get-Content`, `Sort-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Reemplazar texto (m08.text-processing.replace-text)

Muestre copia transformada reemplazando demo por sample; no edite origen in situ.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.replace-text.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sed 's/demo/sample/g' note.txt`
  - Operandos fijos: `'s/demo/sample/g' note.txt`
  - Dependencias: `sed` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.replace-text.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sed 's/demo/sample/g' note.txt`
  - Operandos fijos: `'s/demo/sample/g' note.txt`
  - Dependencias: `sed` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.replace-text.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `sed 's/demo/sample/g' note.txt`
  - Operandos fijos: `'s/demo/sample/g' note.txt`
  - Dependencias: `sed` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.replace-text.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.replace-text.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Operandos fijos: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependencias: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.replace-text.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Operandos fijos: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependencias: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

### Seleccionar campos (m08.text-processing.select-fields)

Extraiga el primer campo de registros ficticios delimitados por pipe; esto no es parser CSV.

Detalles: CMD FOR /F omite líneas vacías y agrupa delimitadores; fixture sin campos vacíos.

Fixture: note.txt ASCII líneas demo, beta, demo, todas con salto; records.txt líneas A|2 y B|3, sin campos vacíos. Use LF/CRLF según entorno.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.text-processing.select-fields.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cut -d '|' -f 1 records.txt`
  - Operandos fijos: `-d '|' -f 1 records.txt`
  - Dependencias: `cut` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.select-fields.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cut -d '|' -f 1 records.txt`
  - Operandos fijos: `-d '|' -f 1 records.txt`
  - Dependencias: `cut` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.select-fields.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cut -d '|' -f 1 records.txt`
  - Operandos fijos: `-d '|' -f 1 records.txt`
  - Dependencias: `cut` · `tool`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.select-fields.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `for /f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Operandos fijos: `/f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Dependencias: `builtin` · `shell`
  - Entrada: `text-file` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.select-fields.windows-powershell-5.1` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Operandos fijos: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependencias: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.select-fields.windows-powershell-7` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Operandos fijos: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependencias: `Get-Content`, `ForEach-Object` · `tool`
  - Entrada: `text-file` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m02.read-text` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../file-search/README.es.md) · [Siguiente](../streams-pipelines/README.es.md)
