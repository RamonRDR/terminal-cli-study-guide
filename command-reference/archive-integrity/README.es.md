# Archivos comprimidos e integridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de compresión y verificación de integridad

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Utilidad de copia y restauración](../../projects/backup-restore-utility/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Crear archivo comprimido (m08.archive-integrity.create-archive)

Cree archivo comprimido de árbol demo pequeño normal sin enlaces en ruta ausente; TAR y ZIP son formatos distintos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo comprimido o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar.exe -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Operandos fijos: `-Path demo -DestinationPath demo.zip`
  - Dependencias: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Operandos fijos: `-Path demo -DestinationPath demo.zip`
  - Dependencias: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Listar miembros del archivo (m08.archive-integrity.list-archive)

Consulte nombres de miembros de archivo propio conocido sin extraer; listar no valida extracción segura.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.archive-integrity.list-archive.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tar -tf demo.tar`
  - Operandos fijos: `-tf demo.tar`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.list-archive.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tar -tf demo.tar`
  - Operandos fijos: `-tf demo.tar`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.list-archive.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tar -tf demo.tar`
  - Operandos fijos: `-tf demo.tar`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.list-archive.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `tar.exe -tf demo.tar`
  - Operandos fijos: `-tf demo.tar`
  - Dependencias: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.list-archive.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.list-archive.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Extraer archivo confiable (m08.archive-integrity.extract-archive)

Extraiga solo archivo propio verificado en fresh nuevo vacío confinado tras comprobar cada miembro contra traversal, enlaces y lista permitida exacta.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo comprimido o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `tar.exe -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Operandos fijos: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependencias: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Operandos fijos: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependencias: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Comprimir archivo individual (m08.archive-integrity.compress-file)

Comprima un archivo regular propio sin eliminar origen; formato gzip, no archivo de directorio.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo comprimido o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.compress-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -c note.txt > fresh.gz`
  - Operandos fijos: `-c note.txt > fresh.gz`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compress-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -c note.txt > fresh.gz`
  - Operandos fijos: `-c note.txt > fresh.gz`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compress-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -c note.txt > fresh.gz`
  - Operandos fijos: `-c note.txt > fresh.gz`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compress-file.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compress-file.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compress-file.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Descomprimir archivo individual (m08.archive-integrity.decompress-file)

Decodifique solo gzip pequeño propio conocido a archivo propio nuevo; compruebe bytes exactos y tamaño acotado.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo comprimido o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.decompress-file.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -dc fresh.gz > restored.txt`
  - Operandos fijos: `-dc fresh.gz > restored.txt`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.decompress-file.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -dc fresh.gz > restored.txt`
  - Operandos fijos: `-dc fresh.gz > restored.txt`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.decompress-file.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `gzip -dc fresh.gz > restored.txt`
  - Operandos fijos: `-dc fresh.gz > restored.txt`
  - Dependencias: `gzip` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.decompress-file.windows-cmd` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.decompress-file.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.decompress-file.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Calcular SHA-256 (m08.archive-integrity.compute-sha256)

Calcule SHA-256 de note.txt con bytes exactos abc sin salto; interprete digest, no texto localizado alrededor.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `sha256sum note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `shasum -a 256 note.txt`
  - Operandos fijos: `-a 256 note.txt`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `shasum -a 256 note.txt`
  - Operandos fijos: `-a 256 note.txt`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `certutil -hashfile note.txt SHA256`
  - Operandos fijos: `-hashfile note.txt SHA256`
  - Dependencias: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Verificar SHA-256 esperado (m08.archive-integrity.verify-sha256)

Compare digest calculado con SHA-256 esperado independiente de bytes abc exactos; el esperado no procede del propio destino.

Detalles: CMD emite digest para comparación independiente, no estado de diferencia; PowerShell devuelve booleano, no estado nativo.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `sha256sum -c expected.sha256`
  - Operandos fijos: `-c expected.sha256`
  - Dependencias: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `shasum -a 256 -c expected.sha256`
  - Operandos fijos: `-a 256 -c expected.sha256`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `shasum -a 256 -c expected.sha256`
  - Operandos fijos: `-a 256 -c expected.sha256`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `certutil -hashfile note.txt SHA256`
  - Operandos fijos: `-hashfile note.txt SHA256`
  - Dependencias: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `planned-native`. Cobertura complementaria obligatoria A1/A2 prevista; aún sin crédito nativo.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

### Comparar bytes de archivos (m08.archive-integrity.compare-bytes)

Compare dos fixtures regulares pequeñas byte a byte; diferencia y fallo de lectura son resultados distintos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.archive-integrity.compare-bytes.ubuntu-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmp note.txt copy.txt`
  - Operandos fijos: `note.txt copy.txt`
  - Dependencias: `cmp` · `tool`
  - Entrada: `fixture-path` · Salida: `status`
  - Resultado / error: Distinga igualdad, diferencia y fallo de lectura; compruebe estado específico, no solo ausencia de texto.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compare-bytes.macos-bash` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmp note.txt copy.txt`
  - Operandos fijos: `note.txt copy.txt`
  - Dependencias: `cmp` · `tool`
  - Entrada: `fixture-path` · Salida: `status`
  - Resultado / error: Distinga igualdad, diferencia y fallo de lectura; compruebe estado específico, no solo ausencia de texto.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compare-bytes.macos-zsh` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `cmp note.txt copy.txt`
  - Operandos fijos: `note.txt copy.txt`
  - Dependencias: `cmp` · `tool`
  - Entrada: `fixture-path` · Salida: `status`
  - Resultado / error: Distinga igualdad, diferencia y fallo de lectura; compruebe estado específico, no solo ausencia de texto.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compare-bytes.windows-cmd` · `documentary`. Sintaxis ilustrativa; sin crédito nativo.
  - Invocación fija: `fc /b note.txt copy.txt`
  - Operandos fijos: `/b note.txt copy.txt`
  - Dependencias: `fc.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Distinga igualdad, diferencia y fallo de lectura; compruebe estado específico, no solo ausencia de texto.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compare-bytes.windows-powershell-5.1` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compare-bytes.windows-powershell-7` · `unverified`. Sin variante exacta segura especificada; no inferir soporte ni imposibilidad.
  - Invocación fija: No especificada; no ejecute.
  - Evidencia: `none` · `m07.backup-restore-utility` · `lookup-only`

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior](../network/README.es.md) · [Siguiente](../scripting-control/README.es.md)
