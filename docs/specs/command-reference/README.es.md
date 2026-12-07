# M08 · Referencia de comandos: especificación Sprint 10

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance exclusivo de planificación; publicación y ejecución requieren autorización separada.

## Alcance y baseline inmutable

Sprint 09 CLOSED el 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 squash firmado, padre único, tree aprobada idéntica, rama eliminada automáticamente, main protegida y Ruleset 28407104 intacto. CI real posterior intento 1 SUCCESS: 498/498 unitarias (166 por runner), 57/57 pasos, 40/40 slots nativos M07, 170 llamadas, seis sondas shell, 40 registros de evidencia; ocho combinaciones documentales sin crédito nativo; tres grupos Python separados/nueve llamadas/tres sondas. M00–M06 conservados, M04 106/106 de 108 planificados con dos PS5.1 ilustrativos, M05 30/30 programación documental, M06 24/24. 174 lecciones anteriores más 24 archivos localizados M07/240 secciones = 198, 66 publicados/22 planificados, 88 IDs/264 rutas, Standard 0.2.0. 27 hallazgos históricos CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; causa interna CMD no aislada; OBS-07.01/OBS-08.01 OPEN no bloqueantes. Todas limitaciones previas conservadas; sin revisión de seguridad Codex separada. 10/19 hitos aceptados (incluyendo discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A solo planificación: 14 categorías M08 existentes/120 IDs de intención propuestos, 42 futuros archivos localizados, catálogo/schema canónicos independientes, 720 clasificaciones de compatibilidad planificadas, 12 slots nativos complementarios propuestos compresión/hash (2/4/6). 80 publicados/8 planificados y 240 archivos curriculares localizados son metas solo tras 10B; sin materialización M08, código o CI en 10A. 24 criterios pendientes. 10B–10E con autorizaciones separadas.

## Inventario canónico de IDs estables propuestos

El manifiesto fija las 14 categorías y cantidades; los IDs de intención siguientes se proponen para aprobación 10A, no son registros publicados ni comandos. Una intención cuenta una vez sin importar variantes o idiomas. ID estable = m08.<categoría>.<operación>. IDs de navegación existentes intactos.

### Ayuda y descubrimiento de comandos (8)

`m08.command-discovery` · M00 help-discovery; M06 S1

1. `m08.command-discovery.locate-command` · Localizar comando
2. `m08.command-discovery.identify-command-kind` · Identificar tipo de comando
3. `m08.command-discovery.list-command-candidates` · Listar candidatos de comando
4. `m08.command-discovery.view-usage` · Consultar uso
5. `m08.command-discovery.read-help` · Leer ayuda detallada
6. `m08.command-discovery.find-help-topic` · Buscar tema de ayuda
7. `m08.command-discovery.inspect-command-version` · Consultar versión del comando
8. `m08.command-discovery.resolve-alias` · Resolver alias

### Sistema de archivos y navegación (12)

`m08.filesystem-navigation` · M01 paths/navigation/listing; M06 S2; M07 P01/P07

1. `m08.filesystem-navigation.current-directory` · Directorio actual
2. `m08.filesystem-navigation.change-directory` · Cambiar directorio
3. `m08.filesystem-navigation.parent-directory` · Ir al directorio padre
4. `m08.filesystem-navigation.home-directory` · Ir al directorio personal
5. `m08.filesystem-navigation.list-directory` · Listar directorio
6. `m08.filesystem-navigation.list-hidden` · Listar elementos ocultos
7. `m08.filesystem-navigation.list-recursive` · Listar recursivamente
8. `m08.filesystem-navigation.list-details` · Listar detalles
9. `m08.filesystem-navigation.absolute-path` · Resolver ruta absoluta
10. `m08.filesystem-navigation.join-path` · Combinar componentes de ruta
11. `m08.filesystem-navigation.path-exists` · Comprobar existencia de ruta
12. `m08.filesystem-navigation.directory-stack` · Usar pila de directorios

### Gestión de archivos (10)

`m08.file-management` · M01 create-files/copy-move/delete-safely; M07 P01/P05

1. `m08.file-management.create-directory` · Crear directorio
2. `m08.file-management.create-file` · Crear archivo
3. `m08.file-management.write-file` · Escribir archivo
4. `m08.file-management.append-file` · Anexar contenido
5. `m08.file-management.copy-file` · Copiar archivo
6. `m08.file-management.copy-directory` · Copiar directorio
7. `m08.file-management.move-file` · Mover archivo
8. `m08.file-management.rename-entry` · Renombrar elemento
9. `m08.file-management.remove-file` · Eliminar archivo con seguridad
10. `m08.file-management.remove-empty-directory` · Eliminar directorio vacío

### Búsqueda y metadatos (8)

`m08.file-search` · M01 search-files/metadata-links; M07 P02

1. `m08.file-search.find-by-name` · Buscar por nombre
2. `m08.file-search.find-by-extension` · Buscar por extensión
3. `m08.file-search.find-by-type` · Buscar por tipo
4. `m08.file-search.find-by-size` · Buscar por tamaño
5. `m08.file-search.find-by-modification` · Buscar por modificación
6. `m08.file-search.inspect-file-size` · Consultar tamaño
7. `m08.file-search.inspect-timestamps` · Consultar fechas y horas
8. `m08.file-search.inspect-link-target` · Consultar destino de enlace

### Procesamiento de texto (10)

`m08.text-processing` · M02 read-text/filter-text/transform-text/encoding; M07 P04

1. `m08.text-processing.read-text` · Leer texto
2. `m08.text-processing.first-lines` · Leer primeras líneas
3. `m08.text-processing.last-lines` · Leer últimas líneas
4. `m08.text-processing.match-literal` · Buscar texto literal
5. `m08.text-processing.match-pattern` · Buscar patrón
6. `m08.text-processing.count-lines` · Contar líneas
7. `m08.text-processing.sort-lines` · Ordenar líneas
8. `m08.text-processing.unique-lines` · Seleccionar líneas únicas
9. `m08.text-processing.replace-text` · Reemplazar texto
10. `m08.text-processing.select-fields` · Seleccionar campos

### Flujos y pipelines (8)

`m08.streams-pipelines` · M02 streams/redirection/pipelines; M07 P06/P08

1. `m08.streams-pipelines.write-stdout` · Escribir en salida estándar
2. `m08.streams-pipelines.write-stderr` · Escribir en salida de error
3. `m08.streams-pipelines.redirect-stdout` · Redirigir salida estándar
4. `m08.streams-pipelines.append-stdout` · Anexar salida estándar
5. `m08.streams-pipelines.redirect-stderr` · Redirigir salida de error
6. `m08.streams-pipelines.merge-streams` · Combinar flujos
7. `m08.streams-pipelines.pipe-output` · Encadenar salida
8. `m08.streams-pipelines.provide-stdin` · Proporcionar entrada estándar

### Entorno y configuración (8)

`m08.environment-config` · M03 environment/PATH/scope/profiles/aliases/history; M07 P03

1. `m08.environment-config.read-env` · Leer variable de entorno
2. `m08.environment-config.set-session-env` · Definir entorno de sesión
3. `m08.environment-config.unset-session-env` · Eliminar variable de sesión
4. `m08.environment-config.list-env` · Listar variables con seguridad
5. `m08.environment-config.inspect-path` · Inspeccionar PATH
6. `m08.environment-config.prepend-child-path` · Anteponer al PATH del hijo aislado
7. `m08.environment-config.inspect-profile` · Consultar ubicación del perfil
8. `m08.environment-config.inspect-history` · Consultar historial ficticio

### Procesos y tareas (8)

`m08.process-job-control` · M04 processes/jobs/stop-process; M06 S3; M07 P06

1. `m08.process-job-control.list-processes` · Listar procesos
2. `m08.process-job-control.inspect-process` · Consultar proceso seleccionado
3. `m08.process-job-control.start-child` · Iniciar hijo propio
4. `m08.process-job-control.start-background` · Iniciar tarea en segundo plano
5. `m08.process-job-control.list-jobs` · Listar tareas de shell
6. `m08.process-job-control.wait-child` · Esperar hijo propio
7. `m08.process-job-control.receive-job-output` · Recibir salida de tarea
8. `m08.process-job-control.stop-owned-child` · Detener hijo propio con seguridad

### Permisos e identidad (8)

`m08.permissions-identity` · M04 permissions/identity; M01 metadata-links

1. `m08.permissions-identity.current-user` · Consultar usuario actual
2. `m08.permissions-identity.user-id` · Consultar identificador de usuario
3. `m08.permissions-identity.group-memberships` · Consultar grupos
4. `m08.permissions-identity.effective-identity` · Consultar identidad efectiva
5. `m08.permissions-identity.inspect-mode` · Consultar modo de permisos
6. `m08.permissions-identity.inspect-owner` · Consultar propietario
7. `m08.permissions-identity.inspect-acl` · Consultar ACL
8. `m08.permissions-identity.inspect-access` · Consultar restricciones de acceso

### Sistema y recursos (8)

`m08.system-resources` · M04 system-info; M07 P07

1. `m08.system-resources.os-version` · Consultar versión del SO
2. `m08.system-resources.kernel-version` · Consultar versión del kernel
3. `m08.system-resources.architecture` · Consultar arquitectura
4. `m08.system-resources.hostname` · Consultar nombre del host
5. `m08.system-resources.cpu-info` · Consultar CPU
6. `m08.system-resources.memory-info` · Consultar memoria
7. `m08.system-resources.disk-space` · Consultar espacio en disco
8. `m08.system-resources.uptime` · Consultar tiempo de actividad

### Diagnóstico de red (8)

`m08.network` · M04 network-diagnostics; local read-only

1. `m08.network.local-addresses` · Consultar direcciones locales
2. `m08.network.interface-state` · Consultar estado de interfaces
3. `m08.network.local-routes` · Consultar rutas locales
4. `m08.network.dns-config` · Consultar configuración DNS
5. `m08.network.resolve-local-name` · Resolver nombre local
6. `m08.network.loopback-reachability` · Comprobar alcance de loopback
7. `m08.network.list-listeners` · Listar servicios locales en escucha
8. `m08.network.check-owned-port` · Comprobar puerto loopback propio

### Archivos comprimidos e integridad (8)

`m08.archive-integrity` · M07 P05 binary oracle (not archive/hash evidence); proposed A1/A2

1. `m08.archive-integrity.create-archive` · Crear archivo comprimido
2. `m08.archive-integrity.list-archive` · Listar miembros del archivo
3. `m08.archive-integrity.extract-archive` · Extraer archivo confiable
4. `m08.archive-integrity.compress-file` · Comprimir archivo individual
5. `m08.archive-integrity.decompress-file` · Descomprimir archivo individual
6. `m08.archive-integrity.compute-sha256` · Calcular SHA-256
7. `m08.archive-integrity.verify-sha256` · Verificar SHA-256 esperado
8. `m08.archive-integrity.compare-bytes` · Comparar bytes de archivos

### Scripts y flujo de control (8)

`m08.scripting-control` · M05 S1-S5; M07 P08

1. `m08.scripting-control.run-fixed-script` · Ejecutar script fijo
2. `m08.scripting-control.read-arguments` · Leer argumentos
3. `m08.scripting-control.inspect-exit-status` · Consultar estado de salida
4. `m08.scripting-control.conditional-branch` · Rama condicional
5. `m08.scripting-control.iterate-values` · Iterar valores
6. `m08.scripting-control.define-function` · Definir función o rutina reutilizable
7. `m08.scripting-control.handle-failure` · Gestionar fallo
8. `m08.scripting-control.dry-run-guard` · Proteger simulación y aplicación

### Flujos de desarrollo (8)

`m08.developer-workflows` · M06 S1-S4; M07 P06/P07/P08; optional Git/Python/editor

1. `m08.developer-workflows.inspect-workspace` · Consultar estructura del workspace
2. `m08.developer-workflows.discover-runtime` · Descubrir runtime opcional
3. `m08.developer-workflows.run-local-app` · Ejecutar aplicación local
4. `m08.developer-workflows.inspect-git-status` · Consultar estado Git
5. `m08.developer-workflows.inspect-git-diff` · Consultar diff Git
6. `m08.developer-workflows.inspect-json` · Consultar datos JSON
7. `m08.developer-workflows.inspect-csv` · Consultar datos CSV
8. `m08.developer-workflows.record-reproducibility` · Registrar contexto de reproducibilidad

## Arquitectura y contrato de registro

Inventario estructurado canónico: propuesta `curriculum/command-catalog.json` y `schemas/command-catalog.schema.json` independiente (schema catálogo 1.0.0 propuesto, sin cambiar manifiesto 0.2.0). Exactamente 120 registros ordenados, categoryId/order/intentId, título, intención, explicación, efecto y cautela en/pt-BR/es; por variante ID del entorno, sintaxis, parámetros, dependencias, tipo de entrada/salida, semántica de estado/error, ejemplo/fixture, efectos secundarios y evidencia. IDs de variante únicos; seis celdas por operación (720 clasificaciones, no pruebas), variantes opcionales separadas. No confundir semántica de salida/error. JSON inventario estructurado; Markdown localizado fuente/vista didáctica. Cada uno de los 42 archivos reservados tiene título exacto, enlaces de idiomas, objetivos, encabezados con IDs estables en orden canónico, descripción visible, sintaxis/parámetros/salida/errores/efectos/seguridad/evidencia y navegación en el mismo idioma. Proyección determinista de campos compartidos y comparación con Markdown; revisión semántica humana. Sin prosa oculta, rutas inseguras o publicación extra no rastreada. Sin nuevos IDs de navegación; solo 14 estados después de validar 42 archivos y catálogo; 80 publicados/8 planificados y 240 archivos curriculares localizados son metas futuras. M09 ausente.

## Compatibilidad y evidencia

Seis entornos exactos: Ubuntu Bash (GNU); macOS Bash y Zsh (BSD); Windows CMD, Windows PowerShell 5.1, PowerShell 7. Variantes separadas para herramientas/versiones, flags, codificación, código de salida vs registros de error y texto vs objetos. Estados: native-verified (prueba real correspondiente), documentary (explicado sin ejecutar), unverified (sin evidencia suficiente), unavailable (aplicabilidad y razón documentadas), planned-native (solo preflight; no debe quedar en caso obligatorio al cierre). Opcionales/dependencias explícitos, sin inferir ejecución. Cada celda tiene razón, fuente y alcance; native-verified exige SO/shell/versión/herramienta resuelta, comando/fase fija, fixture, resultado/estado observado, oráculo y job/commit CI. Reutilizar M00–M07 solo con correspondencia semántica, sintáctica, parámetros y entorno exactos, enlazar evidencia baseline y ejecución real del candidato; mapa por categoría es pista, no prueba. Alias, etiqueta runner, sonda de versión o emulación Python no sustituyen prueba. Git Bash/WSL/emuladores y opcionales documentales/no verificados sin prueba exacta; sin garantía universal.

## Seguridad y cobertura complementaria representativa

Sin ejecución arbitraria de Markdown/JSON, instalación, admin, secretos, archivos reales, red externa, modificación persistente de entorno/perfil/historial o ejemplo destructivo en destino real. argv fijo confiable, fixture ficticia aislada, precondiciones explícitas, rechazar traversal/enlace/junction/destino ocupado, subproceso acotado, limpieza y oráculo independiente; ocultar salidas sensibles. Permisos/identidad y red solo lectura, loopback local y proceso hijo propio. CMD taskkill ilustrativo por limitación previa; PS5.1 jobs/stop ilustrativos y programación documental. Escritor único privado, sin atomicidad de concurrencia hostil ni sandbox hostil; atime/caché excluidos y límite de salida muestreado. Archivos comprimidos solo propios generados en espacio desechable; impedir traversal/enlaces, preflight antes de extraer. A1 roundtrip de compresión (crear/extraer, nombres/bytes exactos por oráculo, destino ocupado rechazado antes de escribir, origen ausente negativo, origen/centinela intactos) y A2 SHA-256 (bytes conocidos, digest exacto, cambio de mismo tamaño rechazado, ausente negativo, limpieza) son grupos complementarios obligatorios propuestos, seis entornos cada uno, 12 slots planificados (Ubuntu 2/macOS 4/Windows 6). POSIX tar GNU/BSD, CMD tar.exe del sistema, PS 5.1/7 Compress-Archive/Expand-Archive con fixtures ordinarias visibles; SHA-256 GNU sha256sum, macOS shasum, CMD certutil hashfile local, PS Get-FileHash. Resolver y confirmar disponibilidad exacta en 10C, sin instalar; no disponible/inseguro HOLD para cobertura revisada explícitamente, sin éxito fabricado. Formatos/herramientas distintos; listar/comprimir variantes no cubiertas automáticamente. Digest y bytes por oráculo Python stdlib independiente, no sustituto nativo. M07 P05 copia binaria no prueba compresión/hash. Sin cuota artificial; brecha material adicional exige propuesta de cobertura, sin downgrade silencioso.

## Tareas y criterios de aceptación

- T01 · 10A verificar baseline y registrar cierre Sprint 09; especificar inventario, schema y compatibilidad, aprobar alcance.
- T02 · 10B materializar 42 Markdown y catálogo/schema canónicos; validador estricto de categoría y catálogo con parser/stdlib existente; fixtures positivas y negativas discriminantes; solo 14 estados manifiesto; conservar 166 métodos por runner, adaptar únicamente expectativas de publicación.
- T03 · 10C mapear evidencia exacta anterior, implementar A1/A2 fijos y pruebas discriminantes; como máximo un paso CI dedicado si necesario; registrar grupo de idiomas de spec en bootstrap; PR draft, sin ampliar alcance sin revisión.
- T04 · 10D logs reales de tres runners y Codex HEAD exacto; resolver hallazgos con autorización; auditoría final independiente AC01–22.
- T05 · 10E autorización squash separada con HEAD esperado, ready/Codex automático si se activa, main firmada con tree idéntica, padre único, borrado rama, gobernanza; validación posterior real y cierre separados.

- [ ] AC-10.01: Cierre oficial Sprint 09 verificado.
- [ ] AC-10.02: Baseline exacta, firma y gobernanza conservadas.
- [ ] AC-10.03: Spec trilingüe y 120 IDs propuestos aprobados.
- [ ] AC-10.04: 14 categorías/cantidades/orden canónicos intactos.
- [ ] AC-10.05: 42 archivos localizados rastreados regulares completos.
- [ ] AC-10.06: 198 blobs curriculares anteriores intactos.
- [ ] AC-10.07: 120 registros únicos, asignación y orden exactos.
- [ ] AC-10.08: Schema catálogo independiente de manifiesto 0.2.0, parse estricto.
- [ ] AC-10.09: Paridad idiomas, títulos, objetivos, rutas y navegación.
- [ ] AC-10.10: 80 publicados/8 planificados; solo 14 cambios de estado.
- [ ] AC-10.11: Campos estructurados y 720 celdas clasificadas, sin falsa equivalencia.
- [ ] AC-10.12: Procedencia exacta de evidencia y afirmaciones correspondientes.
- [ ] AC-10.13: Distinciones GNU/BSD y texto/objeto/versión/codificación/error.
- [ ] AC-10.14: Seguridad, mínimo privilegio, ejemplos desechables.
- [ ] AC-10.15: A1 compresión resultados nativos y oráculo independiente.
- [ ] AC-10.16: A2 digest resultados nativos y oráculo independiente.
- [ ] AC-10.17: Documental/no verificado/no disponible/opcional justificados sin crédito nativo.
- [ ] AC-10.18: Validador rechaza registros malformados/ausentes/duplicados/fuera de orden/inseguros.
- [ ] AC-10.19: Pruebas positivas/negativas discriminantes y métodos históricos conservados.
- [ ] AC-10.20: Gates M00–M07 y hallazgos/excepciones conservados.
- [ ] AC-10.21: CI real tres runners y slots obligatorios PASS.
- [ ] AC-10.22: Codex HEAD exacto y auditoría final independiente.
- [ ] AC-10.23: Squash autorizado y verificado.
- [ ] AC-10.24: Validación posterior real y cierre oficial.

## Gobernanza y exclusiones

AC-10.01–24 OPEN para adjudicación formal. Sin publicación, runtime, pruebas o CI ejecutados en 10A. Conservar 27 hallazgos históricos CLOSED, CR-06.01/CR-09.01/CI-09.01/CI-09.02 CLOSED, CI-06.01–02 PASS, CI-06.03 excepción aprobada de cobertura, M04-01–02 PASS/M04-03 PASS condicional, OBS-07.01/OBS-08.01 OPEN; mecanismo CMD original no aislado. Sin afirmar revisión de seguridad separada. Sin cambio M09/otros guías/sitio/Hub/release. Sin PR hasta implementación autorizada; sin push directo main, bypass, force ni auto-merge.

## Registro de implementación de Sprint 10B

Especificación 10A aprobada por el mantenedor. Materialización candidata: 120 IDs de intención aprobados, 14 categorías, 42 páginas localizadas, 360 presentaciones de operaciones y 2.160 de variantes. Schema del catálogo 1.0.0 independiente del contrato 0.2.0 del manifiesto. Exactamente 14 estados M08 pasan a published; candidato 80/8, main permanece 66/22. Sin cambios en los 198 archivos curriculares anteriores. Clasificación: 643 documentales, 51 no verificados, 2 no disponibles (función directa del shell), 24 nativos planificados y 0 nativos verificados; referencias lookup-only no constituyen evidencia nativa. A1/A2 reservados a 10C (12 slots planificados).

Comprobaciones estructurales del contenido real preparado: schema e inventario canónico, transición exacta del manifiesto, 42 páginas y 453 enlaces internos, proyección determinista, 20 mutaciones negativas del catálogo rechazadas. Compilación Python y proyección muestral de la primera operación real en tres idiomas aprobadas; cuatro métodos nuevos pasaron en fixture sintética aislada usando el nuevo validador y schema. Checkout completo bloqueado por resolución DNS de GitHub; no se afirma ejecución integral ni nativa. 166 métodos históricos por runner y 498 ejecuciones aceptadas conservados como baseline; 170 métodos por runner y 510 ejecuciones son proyecciones. Revisión semántica/nativa pendiente. Adjudicación formal AC-10.01–24 abierta.

Se conservan 27 findings históricos cerrados, CR-09.01, CI-09.01/02 cerrados, OBS-07.01/08.01 abiertos y excepciones históricas, incluida causa interna CMD no aislada. Sin PR, CI, merge, release ni ejecución A1/A2. 10C exige autorización explícita, mapeo exacto de evidencias, casos nativos fijos y PR draft con CI; 10D adjudica independientemente.

- Catalog: `0a112c1f60c28f87f747e2e6809408a95ab845d5`
- Schema: `f49e46c634880bc25217c736702333e0a7be78a0`
- Manifest: `0b1179ffce69dd4ee86651de425f193afb46fdaa`
- Validator: `ad7ca30ddc6c159fb72a2a6c5ac3a610d21b2a45`
- Curriculum validator: `0e7be711fdd88abcdb8c23f889b1b04d5d4b6610`
- Curriculum tests: `ed45f82482a7293b94523ddc48628140cc1b85e2`
- Catalog tests: `3ec9355b4c44b6b30149e0bc9e09f7d8ec35702d`

## Registro de implementación de Sprint 10C

Solo implementación autorizada; AC-10.01–24 abiertos para adjudicación independiente. Baseline main 2d37762c6d74112c6d29246b352d16b4594b3d04, padre 10B 8eeb4b277e3c82a254b968c0ab57c64082e85609, Ruleset 28407104, cierre Sprint 09 7485729636. Lectura de tres logs históricos reales (1.035 líneas Ubuntu; 1.342 macOS; 1.740 Windows) y fuentes fijas M00–M07. [Mapa de evidencias](evidence-map.json): 720 celdas, 615 referencias relacionadas, 22 pistas léxicas, seis coincidencias candidatas exactas con fuente/fase/oráculo/coordenada del log, 53 sin variante exacta, 24 planificadas. Sin transferencia de crédito nativo. Seis candidatas: CMD cd, POSIX id -u (tres), CMD ver para versión SO, Ubuntu ss -ltn. Reejecución candidata, herramienta/runtime exactos y alcance semántico aún requieren revisión. Otras referencias no se afirman como coincidencias exactas. Tres mejoras semánticas localizadas: compilación Windows por CMD vs versión independiente de shell, UID efectivo POSIX vs SID Windows, arquitectura del entorno Windows vs host nativo comprobado independientemente. Nueve páginas M08 actualizadas, otras 33 intactas; mismos 120 IDs/720 celdas/estados, sin nuevas entradas de navegación.

Harness fijo A1/A2: 12 slots obligatorios (2 Ubuntu/4 macOS/6 Windows); 52 llamadas de escenarios (9/18/25), seis sondas shell y 12 sondas de herramienta/módulo planificadas. A1 create/extract/occupied/missing-source por entorno; fases negativas nativas protegidas rechazan antes de escribir, no se afirman errores de escritores TAR/ZIP. Inspección independiente acotada de nombres/tipos/tamaños/bytes exactos de miembros TAR/ZIP; sin extracción Python, archivo externo o red. Archivos propios generados, espacio privado fijo, identidades retenidas, origen y centinela conservados, bytes restaurados exactos y limpieza protegida. A2 POSIX/PS digest-good, verify-good, digest-changed, verify-changed, missing; CMD digest-good, digest-changed, missing y comparación independiente del digest (no estado de divergencia nativa de certutil). Logs de observaciones nativas, digest real y SHA-256 de script exacto; digest esperado fijo y oráculo stdlib independiente, contraste abc/abd de igual tamaño. Windows certutil recurso de versión del binario y fingerprint; disponibilidad de herramientas/módulos y ejecución Windows/macOS pendientes CI. Sin instalación ni downgrade; indisponibilidad o fallo obligatorio HOLD. Sin garantía para archivo hostil arbitrario o concurrencia hostil, atime/cache excluidos; salida acotada muestreada.

Evidencia local real: fragmento exacto de oráculos extraído del harness (6.539 caracteres ASCII, FNV-1a 9acbc571; control de identidad, no hash de seguridad), fragmento compilado, 27 controles positivos, 68 contrastes sintéticos rechazados y siete llamadas suplementarias GNU contra oráculos exactos. Checkout completo falló por resolución DNS; compilación integral candidata y suite unitaria integral no ejecutadas localmente. Siete métodos unittest nuevos implementados, no afirmados PASS; 166 históricos + cuatro 10B + siete 10C = 177 métodos/runner y 531 ejecuciones proyectadas, 60 pasos CI proyectados. Comprobación estructural de nueve páginas cambiadas contra proyección determinista, mapa 720 celdas y schema: cero errores. CI nativo y Codex Review pendientes de adjudicación independiente 10D. Sin afirmar equivalencia semántica/runtime integral. Conservar 198 blobs curriculares previos, 42 archivos M08, 88 IDs/264 rutas, 80 publicados/8 planificados en candidato, Standard 0.2.0, 27 findings históricos cerrados, CR-09.01/CI-09.01/CI-09.02 cerrados, OBS-07.01/08.01 abiertos y todas excepciones previas. Sin merge, release, Sprint 11 o retirada draft.

- Catalog: `063951f0f5e21d11541ed78ef3d9430f5481c949`
- Evidence map: `718b2906b56f9e665b604e7cdfbc89ba5c14ab8c`
- Native harness: `b0fcf21a53ac9fac85a5fbe7e2e63fce8253c541`
- Tests: `92572614709334229ddf5c476373da51c5bafb03`
- Workflow: `3b0778cb499ba3fcdcdd474db844ff595ee69622`
- Bootstrap: `5d055e3894d8af9a1437dda28177a4161d0a3a65`
