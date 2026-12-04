# Sprint 06 · Procesos, permisos y diagnóstico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cobertura actual aprobada (RC06-11; sustituye metas históricas)

El usuario revisó explícitamente la cobertura educativa: 108 slots planificados, 54 grupos, seis entornos nativos; 106 casos nativos obligatorios y exactamente dos slots didácticos heredados no ejecutados, Windows PowerShell 5.1 jobs B y stop-process B. Lea esos ejemplos sin ejecutarlos en 5.1; práctica nativa de jobs conservada en PowerShell 7. Sin PASS nativo, sustitución sintética ni fallback para ambos slots. Linux 18 obligatorios, macOS 36, Windows 52 más dos ilustrativos (CMD 18, PS5.1 16, PS7 18). Con todos los obligatorios aprobados, 52 grupos tienen dos PASS nativos y dos grupos un PASS nativo más un slot ilustrativo, no certificación nativa completa. Todo fallo obligatorio, runtime no disponible o limpieza insegura bloquea el gate. Metas anteriores de 108 nativos abajo son históricas, no requisitos actuales. CI-06.03 es excepción de alcance explícitamente aceptada, no defecto PowerShell reparado; causa no comprobada. Workflow RC06-10 47321314542: 420/420 ejecuciones unitarias, 96 M04, 93 M03; 106/108 casos nativos aprobados, solo los dos heredados fallaron. Regresión CR-06.01 pasó en tres runners y Codex en HEAD exacto d6a2e90 sin nuevos findings (recibo 7409563981). Comparación histórica sigue retirada; regresiones de seguridad conservadas. Dos métodos sintéticos nuevos verifican alcance exacto, zero launch, fallo obligatorio y runtime no disponible; esperados 142 por runner / 426 agregados, 102 M04, 93 M03. Todas las 117 lecciones conservadas, solo seis avisos localizados añadidos; sin flexibilizar comandos, seguridad ni gobernanza. Auditoría final y merge separados.

## Alcance y baseline

Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes.

Referencias normativas: AGENTS, constitución, especificación, contrato 0.2.0, ADRs 0003/0004/0007/0008/0009 y hoja de ruta. Arquitectura Learning Hub v1.17, Curriculum v1.1, Checklist v1.3, README v1.16 y Brand Book v1.13 consultados; sin URL privadas Drive en repo. Inventario Standard intacto: 36 quizzes 12/12/12, 12 retos 4/4/4, 24 preguntas técnicas 8/8/8, 8 proyectos 3/3/2, 3 mocks 1/1/1 de 30/45/60 min, 75 registros de evaluación más 8 proyectos, 120 operaciones/14 categorías. 10 módulos, 88 IDs, 264 rutas reservadas. M04 depende M01 y M03; entradas foundational/Junior. Manifiesto exacto autoritativo.

[Manifest](../../../curriculum/manifest.json) · [Constitution](../project-foundation/constitution.es.md) · [Contract](../project-foundation/contracts/README.es.md) · [Roadmap](../../roadmap.es.md) · [M03](../environment-configuration/README.es.md).

## Lecciones canónicas y casos planificados

### m04.processes · Inspección de procesos

Identificar procesos y sus identificadores

Prerrequisitos: `m01.metadata-links`, `m03.environment-diagnostics`. Rutas reservadas: `modules/m04/processes/README.md`, `modules/m04/processes/README.pt-BR.md`, `modules/m04/processes/README.es.md`.

A: inspeccionar solo worker propio activo, PID e identidad esperados; B: inspeccionar segundo worker propio independiente y distinguir relación padre/hijo o independiente con vida limitada. POSIX ps con campos GNU/BSD específicos; CMD tasklist con filtro PID fijo y parsing estructurado; PowerShell Get-Process por Id verificado.

### m04.jobs · Tareas en primer y segundo plano

Distinguir tareas del shell de procesos del SO

Prerrequisitos: `m04.processes`. Rutas reservadas: `modules/m04/jobs/README.md`, `modules/m04/jobs/README.pt-BR.md`, `modules/m04/jobs/README.es.md`.

A: conclusión en primer plano acotada; B: tarea propia en segundo plano con handshake ready/done y espera. Bash/Zsh background y wait; CMD start /wait frente a worker separado acotado (sin afirmar tabla de jobs CMD); PowerShell Start-Job/Wait-Job/Receive-Job con Remove-Job y limpieza verificada. fg/bg interactivo solo ilustrativo.

### m04.stop-process · Finalización de procesos desechables

Finalizar solo un proceso creado para practicar y comprobar su terminación

Prerrequisitos: `m04.jobs`. Rutas reservadas: `modules/m04/stop-process/README.md`, `modules/m04/stop-process/README.pt-BR.md`, `modules/m04/stop-process/README.es.md`.

A: conclusión cooperativa y salida verificada; B: parada controlada de worker propio activo, validar identidad inmediatamente antes del efecto y demostrar término/reap. POSIX TERM solo en hijo propio; CMD taskkill por PID exacto verificado, PowerShell Stop-Process o Stop-Job en objeto propio. Sin fuerza, árbol recursivo ni PID arbitrario por defecto; ruta insegura/inviable falla cerrada.

### m04.permissions · Permisos y acceso

Comparar permisos Unix y conceptos de acceso Windows

Prerrequisitos: `m04.stop-process`. Rutas reservadas: `modules/m04/permissions/README.md`, `modules/m04/permissions/README.pt-BR.md`, `modules/m04/permissions/README.es.md`.

A: inspeccionar archivo desechable regular y propiedades esperadas de modo/atributo/ACL; B: POSIX cambio reversible de permiso del dueño, comprobar modo original y restaurado, Windows atributo de solo lectura reversible en fixture propio con inspección de ACL de solo lectura. Sin editar ACL Windows ni propiedad. Sintaxis GNU/BSD separada. Atributos no son ACL; metadatos no prueban acceso efectivo.

### m04.identity · Identidad y mínimo privilegio

Inspeccionar identidad sin exigir elevación administrativa

Prerrequisitos: `m04.permissions`. Rutas reservadas: `modules/m04/identity/README.md`, `modules/m04/identity/README.pt-BR.md`, `modules/m04/identity/README.es.md`.

A: comprobar propiedades de identidad actual con identidad esperada obtenida privadamente; B: verificar política sin elevación/mínimo privilegio o informar contexto elevado real sin fingir lo contrario. POSIX id/whoami; CMD whoami; PowerShell identidad Windows. Sin salida cruda de usuario, SID o grupo; sin suplantación.

### m04.system-info · Información del sistema y recursos

Inspeccionar SO, disco y recursos en modo de solo lectura

Prerrequisitos: `m04.identity`. Rutas reservadas: `modules/m04/system-info/README.md`, `modules/m04/system-info/README.pt-BR.md`, `modules/m04/system-info/README.es.md`.

A: inspeccionar familia/arquitectura del SO, comparar campos semánticos acotados con oráculo del host; B: verificar tamaño de archivo propio y relación de capacidad de disco solo lectura, sin valor fijo de espacio libre. POSIX uname/df/du; CMD ver/dir (systeminfo solo ilustrativo); PowerShell Get-PSDrive o consulta de SO verificada. Sin inventario crudo del host.

### m04.network-diagnostics · Diagnóstico básico de red

Interpretar indicadores locales de red sin cambiar configuraciones

Prerrequisitos: `m04.system-info`. Rutas reservadas: `modules/m04/network-diagnostics/README.md`, `modules/m04/network-diagnostics/README.pt-BR.md`, `modules/m04/network-diagnostics/README.es.md`.

A: interpretar registros ficticios fijos de red/interfaces con contraste loopback conocido; B: endpoint loopback propio acotado y estado puerto/conexión local verificado cuando interfaz nativa viable, si no variante offline aprobada explícitamente y sin afirmar red real. Linux ip/ss; macOS ifconfig/netstat; CMD ipconfig/netstat; PowerShell Get-NetIPAddress/Get-NetTCPConnection cuando disponibles. Filtrar en memoria, sin objetivos externos, DNS, escaneos ni cambios de configuración.

### m04.error-diagnostics · Diagnóstico de errores

Clasificar errores de comando ausente, acceso y ruta

Prerrequisitos: `m04.network-diagnostics`. Rutas reservadas: `modules/m04/error-diagnostics/README.md`, `modules/m04/error-diagnostics/README.pt-BR.md`, `modules/m04/error-diagnostics/README.es.md`.

A: controles de comando ausente fijo y ruta ausente con estado/clasificación explícitos; B: acceso denegado controlado si determinista sin elevación ni cambio ACL, si no error de acceso ficticio etiquetado aparte y contraste nativo; comparar estado/categoría, no mensajes localizados. POSIX estado/stderr, CMD errorlevel inmediato, PS error terminante/no terminante y exit code nativo. Denegación sintética no prueba denegación del SO.

### m04.troubleshooting · Flujo de diagnóstico

Usar una secuencia reproducible de hipótesis, evidencia y verificación

Prerrequisitos: `m04.error-diagnostics`. Rutas reservadas: `modules/m04/troubleshooting/README.md`, `modules/m04/troubleshooting/README.pt-BR.md`, `modules/m04/troubleshooting/README.es.md`.

A: reproducir síntoma fijo de ruta ausente/resolución incorrecta, corregir solo fixture/ruta desechable, comprobar marcador exacto; B: contraste independiente de diagnóstico de acceso/salida, corrección mínima y resultado verificado. Registrar hipótesis, evidencia, causa, corrección y verificación; sin cambiar máquina.

## Cobertura y evidencias

Seis entornos nativos planificados: Linux Bash 9 grupos/18 casos principales; Windows CMD, Windows PowerShell 5.1 y PowerShell 7 27/54; macOS Bash y Zsh 18/36. Total 54/108, dos casos independientes por lección y entorno. Cada caso principal es ejecución fija de shell con oráculo explícito; lanzamientos auxiliares, hijos anidados, sockets, negativos sintéticos y ejemplos interactivos contados aparte. Interpretar fixture offline en shell real no es observación real de red. Registrar SO/versión/ejecutable resuelto, diferencias GNU/BSD, comandos exactos, estado y resultados sanitizados. Git Bash, WSL, Windows Terminal, terminal VS Code y job control interactivo no verificados; emuladores no son shells. Sin elevación, servicio externo ni Python/Git obligatorios al alumno. Métricas M04 planificadas, no alcanzadas.

## Controles de riesgo y aislamiento

Usar raíz temporal nueva por caso independiente, directorios regulares verificados y nombres fijos, creación exclusiva de fixtures, entorno mínimo explícito y ejecutable absoluto de shell/sistema verificado. Reutilizar principios M03, no estado mutable; sin ejecutar Markdown arbitrario, scripts descargados, secretos heredados, perfiles/historial reales, servicios externos, elevación ni Python/Git obligatorios al alumno. Inspeccionar cada componente con lstat antes de acceso/descenso y después de ejecución; rechazar symlinks, junctions, reparse points, objetos no regulares, inventario inesperado, múltiples hard links, bytes incorrectos y sustitución. Verificaciones previas/posteriores no son sandbox atómica contra adversario concurrente.

Supervisor: crear solo workers finitos no daemon con comandos fijos; retener Popen/relación de hijo directo o handle nativo estable de proceso/job, identidad de creación esperada y handshake privado ready/nonce. Nunca aceptar PID aportado por alumno, búsqueda por nombre, wildcard, PID de sistema, grupo arbitrario ni árbol recursivo. POSIX: mantener vínculo de hijo directo sin reap hasta conclusión; distinguir terminado/zombi y wait/reap, usar identidad de creación cuando exista; no afirmar que comprobación aislada de PID elimina carrera de reutilización. Windows: validar handle/identidad de creación y vida antes de operación por PID; si identidad no puede vincularse con seguridad a la acción, no emitir parada por PID. Preferir salida cooperativa, luego terminación controlada solo de hijo/handle aún propio, espera limitada y limpieza en finally; sin escalada ciega, kill amplio ni repetir sobre identidad cambiada. Rastrear cada worker/job anidado, comprobar ningún hijo propio vivo, cerrar handles y sockets. Limpieza inesperada o no comprobable es fallo, no PASS. Captura limitada y deadlines menores al timeout CI; workers expiran por sí solos si supervisor falla. Enseñanza interactiva requiere sesión explícitamente desechable, hijo finito dedicado y vínculo verificado; sin condiciones seguras, leer transcripción ficticia, nunca sustituir por procesos reales.

Permisos: solo archivos regulares desechables fijos; comprobar link count e identidad previa/posterior, usar verificación/mutación por descriptor cuando exista y rechazar sustitución insegura. Guardar modo/atributo inicial exacto, probar modo POSIX reversible solo del dueño o atributo Windows de solo lectura, restaurar antes de eliminar; sin chmod recursivo, editar ACL, cambiar propiedad/cuentas, rutas de sistema ni admin. ACL y acceso efectivo difieren; no afirmar denegación en cuenta privilegiada o solo por atributo Windows. Rechazar objetivo inseguro antes del efecto; usar hard link del mismo contenido y centinela externo en raíz desechable mayor para demostrar ausencia de mutación externa. Sin garantía contra cambios adversariales concurrentes.

Red: registros ficticios offline y, si soportado, bind solo a 127.0.0.1 o ::1 numéricos (sin wildcard), puerto efímero del SO, endpoint propio, conexión acotada y payload exacto; comprobar dirección vinculada y cerrar ambos lados en finally. Sin DNS externo, sondeo de hostname, escaneo, ping público ni cambios firewall/adaptador. Diagnósticos solo lectura pueden exponer host: filtrar antes de emitir, sin volcados completos, nombres/SIDs/IPs/PIDs/rutas/argumentos reales, credenciales ni stderr inesperado crudo. Logs solo etiquetas fijas, booleanos, recuentos, duraciones y categorías sanitizadas. Fallar cerrado en caso nativo obligatorio inseguro/inviable; casos ilustrativos y sintéticos etiquetados, sin sustitución silenciosa ni skip contado como PASS nativo. Excepción material de cobertura exige aprobación antes de aceptación.

## Oráculos y plan de regresión

Para salida ficticia, exigir registros ASCII exactos, LF/CRLF consistente según entorno, newline final, estado esperado y stderr (vacío salvo error controlado explícito); sin trim ni normalización amplia. Para campos variables, interpretar solo esquema acotado esperado, rechazar registros extra/ausentes/duplicados y tipos desconocidos, comparar PID/identidad de creación privados esperados, modo/atributo, tamaño o tupla socket y relaciones semánticas (capacidad no negativa, disponible no superior a capacidad), emitir solo veredictos sanitizados. Para errores intencionales comprobar categoría discriminante, estado fijo exacto cuando portable, si no estado documentado por plataforma y tipo estructurado, más centinela intacto y contraste positivo. Comprobar ciclo de vida y restauración previa/posterior incluso si falla invocación. START/VERIFIED con etiqueta/caso exacto, estado y duración; VERIFIED solo tras oráculo y limpieza aprobados. Distinguir proceso real observado, interpretación de fixture, negativo simulado, ejecución de método unitario y recuento de subprocesos hijos.

18 nuevos métodos M04 provisionales: (1) casos fijos/allowlist de transporte, (2) raíz/inventario/bytes, (3) symlink/junction/reparse, (4) hardlink/centinela, (5) sustitución previa/posterior, (6) divergencia vínculo/identidad y reutilización de PID simulada, (7) rechazar objetivo no propio antes de llamada, (8) conclusión cooperativa, (9) terminación acotada y reap, (10) limpieza en fallo/timeout, (11) limpieza job/hijos, (12) restauración modo/atributo, (13) ACL solo lectura y distinción de acceso, (14) oráculo identidad/campos sistema, (15) endpoint solo loopback y limpieza socket, (16) discriminación de errores, (17) streams/forma/sanitización exactos, (18) precondiciones documentales y paridad de comandos. Incluir positivos y negativos pertinentes, separar aserciones nativas de mocks sintéticos; simular llamadas prohibidas y afirmar cero invocaciones; centinela externo intacto en éxito/fallo. Añadir un método curricular con 27 documentos positivos, mutaciones navegación/sección/objetivo/ruta y rechazo de prerrequisito; conservar prueba histórica de colisión de ruta planificada usando siguiente módulo aún planificado en 06B/C, sin eliminar control. No reducir oráculos anteriores. Recuentos provisionales; reconciliar código, logs reales, aplicabilidad y subcasos antes de gates.

Post-merge: 321 ejecuciones de métodos unitarios (107 por runner; 31 M03 cada uno, 93 agregados), 45/45 pasos, 42 grupos M03/84 comandos/6 hijos, 4 sondeos PowerShell, 88 pares START/VERIFIED; 12 aceptaciones FMA-14/12 hijos, 6 componentes CMD/4 hijos, 11 fixtures batch, 4 observaciones históricas (legacy heredado 1/2, prior-inline heredado 1/3, reset 2/2 y 3/3), 12 órdenes FMA-15, 16 subprocesos Bash documentales, 72 subcasos de bytes CR-05 y 72 estructurales, 15 clasificaciones positivas/90 negativas y 3 controles de sanitización. Cinco métodos de runtime por runner. 202 blobs, 182 Markdown, 90 lecciones, 21 documentos M03/210 secciones/183 enlaces locales, 69 blobs anteriores preservados. Regresiones: seis smokes originales, 17 M00, 48 M01, 42 grupos M02/193 comandos (133 originales conservados), 30 rechazos semánticos reales, 18 escenarios nativos hard link/36 escrituras adicionales, 9 controles nativos de comillas CMD, 90 controles GNU/BSD, 87 construcciones CMD, 18 rechazos de transporte, 75 rechazos semánticos sintéticos, 3 controles de alias de origen.

Workflow 46967226174 intento 1: Ubuntu 143771484134 y Windows 143771484509 aprobados; macOS 143771484178 cancelado sin pasos, log 404 BlobNotFound. Intento 2: Ubuntu 144288946220 y Windows 144289020618 con logs normalizados idénticos a los originales (672/942 líneas), nuevo macOS 144288943472 aprobado (807 líneas), todos en main exacta. Contar cada runner una vez. Causa de cancelación y mecanismo exacto histórico del parser CMD no probados. Hijos derivados de código fijo y registros padres; subcasos sintéticos del código y métodos agregados aprobados, no telemetría individual. Sin afirmar seguridad o compatibilidad universal. Secciones candidatas históricas describen sus etapas, no findings actuales abiertos.

## Plan de implementación y tareas

06A: solo documentación aprobada, rama feat/processes-permissions desde baseline exacta; consolidar Sprint 05 y preparar esta especificación, plan, tareas y matriz. Sin cambiar lecciones M04, manifiesto, código, workflow ni gobernanza. 06B: aprobación separada, materializar exactamente 27 rutas reservadas, diez secciones localizadas, fila de idiomas y navegación intramódulo; conservar títulos/objetivos/prerrequisitos exactos, añadir acceso M04 en READMEs de guía solo tras materializar; publicar nueve entradas atómicamente con archivos correspondientes y adaptar pruebas específicas de publicación en etapa autorizada pertinente. 06C: aprobación separada, implementar scripts/m04_smoke.py y tests/test_m04_smoke.py con stdlib Python, añadir regresión curricular y exactamente un paso fijo M04 al quality.yml conservando nombres checks, timeouts, pins actions, permisos y pasos anteriores. Si necesario, añadir trío de locales M04 a required_groups del bootstrap con pruebas, conservando checks; reconciliar alcance antes de editar. PR candidato feat: publish M04 processes and permissions. Inspeccionar diff, parent/tree/autoría, ejecutar pruebas disponibles y declarar límites; PR solo tras implementación autorizada, sin merge. 06D: CI real 3/3, 16 pasos por runner / 48 agregados planificados, merge sintético y checks HEAD exactos, Codex HEAD exacto, resolver findings, auditoría independiente separada 22/22 pre-merge; verde no autoriza merge. 06E: squash autorizado explícitamente con expected HEAD; comprobar commit/tree/parent único/firma/eliminación rama/protección, CI real main, conservar evidencias, cerrar 24/24. Parar ante drift, caso inseguro o fallo inesperado; correcciones solo en rama autorizada. Rollback pre-merge es no promover; tras merge revert exige PR revisado separado, nunca reset main. Sin release, etiqueta, consumidor/registry, otra guía, web, identidad ni infraestructura.

- [ ] 06A documentar alcance, comprobar baseline y registrar commit/tree; sin implementación.
- [ ] 06B materializar lecciones y comprobar paridad, enlaces y nueve transiciones exactas de estado.
- [ ] 06C implementar casos fijos, pruebas positivas/negativas, paso CI y PR candidato.
- [ ] 06D inspeccionar logs reales, Codex y auditoría independiente, corregir con aprobación.
- [ ] 06E squash explícito y comprobar main, cierre 24/24.

## Criterios de aceptación

Todos los criterios pendientes de evidencia formal; 01–22 pre-merge, 23–24 solo ciclo de vida.

- [x] AC-06.01 · Cierre Sprint 05 y baseline exacta
- [x] AC-06.02 · Gobernanza intacta
- [x] AC-06.03 · Especificación, plan y tareas trilingües
- [x] AC-06.04 · Nueve IDs M04 existentes
- [x] AC-06.05 · 27 archivos de lecciones localizados
- [x] AC-06.06 · 90 blobs anteriores conservados
- [x] AC-06.07 · Paridad estructural y semántica material
- [x] AC-06.08 · Títulos, objetivos, orden y dependencias canónicos
- [x] AC-06.09 · 264 rutas intactas
- [x] AC-06.10 · Inventario Standard intacto
- [x] AC-06.11 · Contrato 0.2.0 intacto
- [x] AC-06.12 · 39 publicados / 49 planificados solo tras materialización
- [x] AC-06.13 · Inspección e identidad de procesos
- [x] AC-06.14 · Jobs y finalización segura
- [x] AC-06.15 · Permisos, atributos y ACL
- [x] AC-06.16 · Identidad y mínimo privilegio
- [x] AC-06.17 · Información de sistema y diagnóstico local de red
- [x] AC-06.18 · Clasificación de errores y estado
- [x] AC-06.19 · Diagnóstico reproducible
- [x] AC-06.20 · Aislamiento, oráculos estrictos, limpieza y regresiones de seguridad
- [x] AC-06.21 · CI real en tres runners y regresiones anteriores
- [x] AC-06.22 · Codex en HEAD exacto y auditoría final independiente
- [x] AC-06.23 · Squash autorizado explícitamente
- [x] AC-06.24 · Validación posterior y cierre

## Candidato 06C / HOLD explícito M04-01

Implementados harness fijo, 18 métodos M04 adicionales y uno curricular, un paso workflow y grupo de locales bootstrap. Metas siguen 54 grupos/108 slots principales, 126 métodos por runner/378 agregados, 48 pasos. CMD stop-process B queda deliberadamente HOLD: taskkill recibe PID y esta implementación no vincula operación al handle retenido; sin llamada taskkill, sin PASS sintético. Alternativa propuesta para aprobación separada: usar handle de proceso Windows propio retenido para terminar y esperar, etiquetar evidencia Windows nativa supervisada, no evidencia taskkill; mantener taskkill como ilustración no ejecutable. PowerShell usa objeto job propio, POSIX TERM usa hijo directo no recogido con identidad/disponibilidad comprobadas. CMD background usa hijo batch CMD nativo directamente propio con pipes privados stdout de disponibilidad y stdin de conclusión; EOF libera hijo si supervisor sale, supervisor vivo impone deadlines, conclusión y limpieza. No se afirma expiración independiente si supervisor bloqueado mantiene pipe de entrada abierto. Parada cooperativa CMD usa worker finito supervisado separado y marcador shell nativo. Ninguno equivale a job control POSIX. HOLD M04-02: observación versión SO CMD no prueba arquitectura; se propone aceptar explícitamente caso nativo solo de versión o sondeo nativo independiente de arquitectura aprobado aparte. Jobs PowerShell retienen objeto job exacto y handle host vivo obtenido del registro ready del job nuevo; verifican eliminación job y salida host. En timeout externo anormal no se afirma evidencia independiente de salida host anidado; falla cerrado. Red A explícitamente ficticia con lectura shell nativa; B exige observación real listener propio e intercambio loopback. Acceso denegado B en POSIX no elevado usa descriptor propio, modo 0200 exacto, misma identidad, bytes exactos via pread, PermissionError independiente y fallo cat nativo, luego restauración exacta y lectura positiva nativa. Si lectura no denegada, HOLD M04-03. Windows y POSIX elevado conservan negación ficticia condicional explícita con lectura positiva nativa; sin cambios ACL ni afirmación de denegación nativa. Operaciones nativas registran estado sanitizado por separado. Cambios materiales de cobertura, incluidas variantes más estrechas, requieren aceptación explícita antes de gates finales. Harness retorna no cero ante HOLD o caso obligatorio no verificado. Sin resultados afirmados antes de CI; merge no autorizado. Disponibilidad del job PowerShell incluye PID e identidad de creación; comparar ambos antes de aceptar handle host retenido. Observación listener PowerShell usa netstat Windows en ese shell, no certificación Get-NetTCPConnection. Marcadores separados de disponibilidad/reap y limpieza loopback no inflan recuentos principales.

## RC06-01 / candidato de resolución autorizada M04-01 y M04-02

Workflow histórico 47226309013 intento 1 en HEAD 8df74d458272d0ea0066c8b78d22562195ac3bf9 y sintético 603e93859856abf8cf5f4734d2e1081496478ed8: 378 ejecuciones de métodos unitarios (126 por runner; 54 M04 y 93 M03 agregados), todas aprobadas; Ubuntu job 144681426888 (809 líneas de log) 9 grupos/18 casos PASS, macOS 144681426368 (1003 líneas) 18/36 PASS, Windows 144681426825 (1229 líneas) 17/39, total 44/54 grupos y 93/108 casos, 15 fallos/HOLD. CMD M04-01 y M04-02 fueron los dos HOLD deliberados. PowerShell 5.1 aprobó 5/18 casos, PowerShell 7 aprobó 18/18. Nuevos findings diagnósticos, no corregidos en este alcance autorizado: CI-06.01 ocho rechazos de registros exactos (processes A/B, jobs A, permissions A/B, error-diagnostics A, troubleshooting A/B); CI-06.02 tres rechazos de streams/estado nativos (system-info B, network-diagnostics A, error-diagnostics B); CI-06.03 dos rechazos de inventario work (jobs B y stop-process B, estado nativo 1). En CI-06.01/02 el estado registrado de la operación fue cero. Categorías observadas, no causas raíz probadas de encoding, startup, nombre de archivo en inventario o fallo de job. Conservar oráculos estrictos y no cambiar comandos PowerShell aquí. Ver [intento 1](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47226309013/attempts/1).

Alternativa aprobada M04-01: inspeccionar worker desechable propio por CMD tasklist, después usar handle original CPython Popen/CreateProcess retenido al lanzar. Comprobar nonce privado, PID, FILETIME de creación y estado nativo no señalado; TerminateProcess sobre el mismo handle con salida fija 73 (sin búsqueda/reapertura por PID, sin taskkill). Exigir espera acotada, estado señalado, misma identidad de creación y salida exacta 73; cerrar handle retenido solo tras salida confirmada, verificar cierre y limpieza de fixtures. Petición fallida, identidad cambiada, salida incorrecta o timeout es fallo, no aceptación. Regresiones unitarias separan controles sintéticos de identidad/timeout y ejecución Windows real. Evidencia de terminación Windows nativa supervisada e inspección CMD nativa, no certificación taskkill nativo; taskkill sigue ilustración no ejecutable en lecciones intactas.

Alternativa aprobada M04-02: mantener oráculo CMD ver nativo intacto; consultar arquitectura nativa independientemente mediante stdlib ctypes GetNativeSystemInfo e IsWow64Process2 en proceso de mantenimiento actual. Comprobar códigos reconocidos y concordancia, sin inferencia por entorno o ancho de puntero Python. Código desconocido, API no disponible o divergencia (incluidas posibles diferencias de emulación) falla cerrado. Evidencia Windows supervisada de arquitectura, no comando CMD de arquitectura. Tres nuevos métodos unitarios: handle nativo/identidad; divergencia/timeout y limpieza; mapeo arquitectura/consulta nativa. Planificados 21 métodos M04 por runner, 129 totales por runner / 387 agregados, 63 M04 y 93 M03 agregados, 54 grupos/108 slots principales, 48 pasos workflow intactos. Llamadas API nativas e invocaciones unitarias adicionales no multiplican slots curriculares. M04-03 intacto: denegación POSIX real o HOLD; variante ficticia condicional Windows/POSIX elevado conservada. Sin afirmar éxito nuevo antes de logs. CI-06.01–03 siguen abiertos, sin merge ni auditoría final independiente autorizada.

## RC06-02 / candidato de diagnóstico y transporte controlado CI-06.01–03

Workflow 47228755178: 387/387 ejecuciones unitarias, 46/54 grupos M04, 95/108 casos principales. CMD y PowerShell 7 aprobaron 18/18 cada uno; Windows PowerShell 5.1 aprobó 5/18, con los mismos ocho rechazos de registros exactos, tres de streams/estado y dos de inventario. M04-01 y M04-02 aprobaron las alternativas nativas supervisadas; denegación condicional M04-03 intacta. Véase comentario 7396926579 del PR #7.

Candidato: usar transporte fijo -Command al estilo M03 solo en Windows PowerShell 5.1 (M03 aprobó controles nativos estrictos en el mismo runner), mantener -EncodedCommand en PowerShell 7 y conservar toda la tabla de comandos fijos. Hipótesis acotada de transporte, no causa raíz establecida; exigir nueva evidencia nativa. Sin fallback, supresión de streams, flexibilización de oráculos ni cambios de allowlist de jobs/inventario. Registrar solo tamaños acotados de streams, recuentos de saltos de línea/NUL, clase BOM, indicios de marcadores finitos, predicados de oráculos exactos, recuentos de ausentes/extras del inventario y clases finitas de sufijos, e indicadores de fallo de operación/limpieza. Los marcadores no prueban semántica; sin streams crudos, rutas, nombres de archivos, hashes ni identificadores privados. Los fallos de operación y limpieza siguen siendo fallos; sin eliminación automática de archivos desconocidos. Cuatro nuevos métodos de regresión son controles sintéticos, no evidencia de compatibilidad nativa. Planificados 133 métodos unitarios por runner / 399 agregados, 25 M04 por runner / 75 agregados, 54 grupos/108 slots, 48 pasos workflow. Todos los findings CI-06.01–03 siguen abiertos hasta evidencia real y revisión posterior; sin merge ni release.

## RC06-05 / candidato de diagnóstico dirigido CI-06.03

Workflow 47238517718 en HEAD 22b4832fb6ece889cc3f6133d3a082f76d125136: 399/399 ejecuciones unitarias, 75 M04, 52/54 grupos M04, 106/108 casos principales, PS5.1 16/18; CI-06.01 (8/8) y CI-06.02 (3/3) aprobados con transporte fijo -Command. M04-01–03 y gates anteriores aprobados. CI-06.03 sigue abierto: jobs B y stop-process B ambos estado 1, stdout vacío, stderr 400 bytes y siete líneas CRLF, sin marcadores anteriores reconocidos; cada uno tiene una entrada inesperada en la clase de sufijo other, sin ausentes. Véase comentario 7408643296 del PR #7. La evidencia no identifica el error original ni el tipo de entrada.

Instrumentar solo background/stop-job PS5.1 con marcadores fijos de etapa de fallo para creación, disponibilidad, identidad, espera, recepción, verificación, parada y limpieza. Emitir en stderr solo al capturar fallo, relanzar, conservar resultado nativo, controles existentes de objeto job/handle y plazos. Registrar solo etapa, categoría de error, tipo de excepción y clasificación del primer token de ID de error en listas finitas; desconocidos pasan a other. Python acepta solo marcadores diagnósticos exactos con campos finitos, recuento limitado, sin utilizarlos para aceptar stdout/stderr. Diagnóstico de inventario usa solo lstat para entradas inesperadas, recuentos de tipos finitos y sin extensión; sin recorrido, lectura, allowlist ni eliminación de entradas desconocidas. Sin herencia global de entorno, cambio de comandos de job PS7, fallback ni sustitución sintética. Tres nuevos métodos de regresión son controles sintéticos; planificados 136 por runner / 408 agregados, 28 M04 por runner / 84 agregados, 54 grupos / 108 slots principales y 48 pasos workflow intactos. Corrección funcional condicionada a nueva evidencia real; sin afirmar causa o PASS. HOLD, sin auditoría final independiente, merge ni release.

## RC06-07 / candidato de comparación readiness y Documents CI-06.03

Workflow 47316921987: 408/408 ejecuciones unitarias, 84 M04, 93 M03, 52/54 grupos, 106/108 slots, PS5.1 16/18. Ambos jobs fallidos: estado 1, stdout vacío, stderr 476 bytes / ocho CRLF, readiness InvalidArgument con kind/id other, un directorio excedente sin extensión. Véase comentario 7408943281 del PR #7. Microsoft documenta ubicación predeterminada de jobs Windows PowerShell 5.1 como HOME/Documents (https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/start-job?view=powershell-5.1); hipótesis, no prueba del directorio o error.

Separar readiness en deadline, primer/repetido Receive-Job, recuento, sleep y condición; ampliar clasificaciones finitas de errores de argumento y registrar indicios finitos de estado del job y origen del error sin identificadores ni rutas crudos. Parent-cmdlet y child-match son observaciones, no atribución definitiva. Predicados de nombres fijos Documents, Microsoft, WindowsPowerShell y PowerShell no exponen nombres desconocidos ni aceptan entradas extras. Ejecutar dos comparaciones diagnósticas nativas PS5.1 background en laboratorios nuevos, baseline y home/Documents privado precreado, con identidad de directorio rastreada, mismo job fijo original y streams/inventario estrictos. Registrar resultados fuera de casos principales; sin fallback ni promoción a PASS curricular. Entradas desconocidas siguen rechazadas y no se eliminan ni mueven. Casos principales intactos hasta evidencia comparativa real; sin afirmar corrección funcional. Tres métodos sintéticos de regresión añadidos: planificados 139 por runner / 417 agregados, 31 M04 por runner / 93 agregados, 93 M03 agregados, 54 grupos / 108 slots, 48 pasos workflow. HOLD, sin merge ni release.

Una operación comparativa puede quedar NOT-VERIFIED sin crédito curricular; un fallo de guard en preparación/limpieza del laboratorio bloquea de forma independiente el gate del workflow, sin cambiar recuentos principales.

## RC06-09 / simplificación correctiva CR-06.01

Workflow 47318886048: 417/417 ejecuciones unitarias, 93 M04, 93 M03, 52/54 grupos, 106/108 casos principales. Ambas comparaciones nativas HOME/Documents fallaron igual; precreación refutada como corrección suficiente. Primer Receive-Job PSArgumentException, InvalidArgument, padre/hijo Running, predicado fijo Microsoft verdadero. CI-06.03 abierto, causa no establecida. Véase RC06-09 PR #7 comentario 7409373797. Finding Codex P2 4798772255: catch amplio absorbía fallo de limpieza no comprobada. Eliminar supresión interna; fallo de invocación, estado, streams exactos o limpieza del laboratorio reprueba la comparación histórica. Retirar comparación refutada del CI rutinario; conservar función y regresiones, sin nueva comparación nativa desde run(). Sin reducir 54 grupos/108 casos obligatorios ni oráculos estrictos. Un método sintético nuevo cubre fallo de limpieza directa, resultado nativo no cero, stderr inesperado, ausencia de finalización y resultado positivo. Esperados 140 métodos/runner, 420 agregados, 96 M04, 93 M03. Candidato CR-06.01 pendiente CI/Codex; sin afirmar salida anidada real en fallos. CI-06.03 sigue HOLD; simplificación material de cobertura nativa heredada exige aprobación explícita. Sin merge ni release.

## Cierre oficial RC06-16 (sustituye todos los registros históricos HOLD y planificados)

Sprint 06 cerrada el 04/12/2026, 24/24 aceptados. Main exacta firmada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifiesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, rama feature eliminada, Ruleset 28407104 intacto. CI posterior al merge intento 1: 426/426 ejecuciones unitarias (142 por runner; 102 M04, 93 M03), 48/48 pasos; 108 slots planificados, 106/106 nativos obligatorios, exactamente dos slots ilustrativos Windows PowerShell 5.1 no ejecutados (jobs B y stop-process B), 52 grupos íntegramente nativos y dos mixtos, cero fallos. CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 excepción de cobertura autorizada, no defecto reparado ni causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. Los 27 findings históricos permanecen cerrados. 117 archivos de lecciones localizadas (90 blobs anteriores idénticos), 39 publicados / 49 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoría](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Todos los AC-06.01–24 aceptados bajo el alcance proporcional revisado. Los registros anteriores se conservan como historial, no requisitos actuales.
