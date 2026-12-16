# Archivado e integridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operaciones de archivado, compresión y verificación de integridad

## Alcance

Una entrada por intención lógica. Solo operandos ficticios fijos. Tipos de salida describen forma prevista, no resultados capturados. Codificación, locale, errores y objetos difieren. No se infiere compatibilidad nativa por nombre.

Lecciones y proyectos relacionados (solo consulta): [Utilidad de copia y restauración](../../projects/backup-restore-utility/README.es.md)

[Catálogo canónico](../../curriculum/command-catalog.json) · [Especificación técnica](../../docs/specs/command-reference/README.es.md)

## Operaciones

### Crear archivo TAR o ZIP (m08.archive-integrity.create-archive)

Cree archivo TAR o ZIP del árbol demo pequeño normal sin enlaces en ruta ausente; empaquetar no implica compresión, y TAR y ZIP son formatos distintos.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo de paquete o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar.exe -cf demo.tar demo`
  - Operandos fijos: `-cf demo.tar demo`
  - Dependencias: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Operandos fijos: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependencias: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Operandos fijos: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependencias: `Compress-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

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
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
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

Efecto: Escribe archivo de paquete o restaurado acotado.

Seguridad: Solo archivo pequeño propio y lista exacta de miembros. Rechace traversal, rutas absolutas, enlaces, junctions y destinos ocupados antes de extraer. Limite tamaño y compare bytes independientemente.

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `tar.exe -xf demo.tar -C fresh`
  - Operandos fijos: `-xf demo.tar -C fresh`
  - Dependencias: `tar.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Operandos fijos: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependencias: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Operandos fijos: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependencias: `Expand-Archive` · `tool`
  - Entrada: `fixture-path` · Salida: `state`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

### Comprimir archivo individual (m08.archive-integrity.compress-file)

Comprima un archivo regular propio sin eliminar origen; formato gzip, no archivo de directorio.

Detalles: Solo operandos fijos mostrados en alcance; consulte ayuda para otras opciones.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Escribe archivo de paquete o restaurado acotado.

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

Efecto: Escribe archivo de paquete o restaurado acotado.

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

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `sha256sum note.txt`
  - Operandos fijos: `note.txt`
  - Dependencias: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `shasum -a 256 note.txt`
  - Operandos fijos: `-a 256 note.txt`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `shasum -a 256 note.txt`
  - Operandos fijos: `-a 256 note.txt`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `certutil -hashfile note.txt SHA256`
  - Operandos fijos: `-hashfile note.txt SHA256`
  - Dependencias: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 639); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:String`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 641); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

### Verificar SHA-256 esperado (m08.archive-integrity.verify-sha256)

Compare digest calculado con SHA-256 esperado independiente de bytes abc exactos; el esperado no procede del propio destino.

Detalles: CMD emite digest para comparación independiente, no estado de diferencia; PowerShell devuelve booleano, no estado nativo.

Fixture: note.txt bytes ASCII abc exactos (sin salto); copy.txt idéntico o cambiado independientemente; demo/ archivos normales visibles. expected.sha256: digest fijo ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, dos espacios, note.txt y LF. Salidas ausentes; fresh de extracción precreado vacío y verificado.

Efecto: Leer u observar solamente; la salida local puede ser sensible.

Seguridad: Use fixture desechable o inspección local de solo lectura; oculte datos del host. Compruebe herramienta, versión y salida.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `sha256sum -c expected.sha256`
  - Operandos fijos: `-c expected.sha256`
  - Dependencias: `sha256sum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `shasum -a 256 -c expected.sha256`
  - Operandos fijos: `-a 256 -c expected.sha256`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `shasum -a 256 -c expected.sha256`
  - Operandos fijos: `-a 256 -c expected.sha256`
  - Dependencias: `shasum` · `tool`
  - Entrada: `fixture-path` · Salida: `text`
  - Resultado / error: Revise estado de salida inmediato; consulte resultados no cero específicos.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `certutil -hashfile note.txt SHA256`
  - Operandos fijos: `-hashfile note.txt SHA256`
  - Dependencias: `certutil.exe` · `tool`
  - Entrada: `fixture-path` · Salida: `text:digest`
  - Resultado / error: Revise ERRORLEVEL inmediato cuando se documente y salida/estado real; sin contrato universal para builtins CMD. %ERRORLEVEL% requiere command extensions y ninguna variable llamada ERRORLEVEL (límpiela con set "ERRORLEVEL=" antes).
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup; independent comparison, shared digest calls`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 639); abd=False (System.Boolean, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `native-verified`. Requiere evidencia nativa real exacta.
  - Invocación fija: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Operandos fijos: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencias: `Get-FileHash` · `tool`
  - Entrada: `fixture-path` · Salida: `object:Boolean`
  - Resultado / error: Revise éxito y registros de error; ErrorAction Stop si aplica. Booleano falso puede ser válido, no código de salida.
  - Evidencia: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 641); abd=False (System.Boolean, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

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
