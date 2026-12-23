# Proyectos prácticos · Sprint 09

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

09A alcance aprobado exclusivamente documental: ocho proyectos M07 existentes (3 Junior / 3 Mid-level / 2 Senior), 24 futuros archivos localizados, 240 secciones obligatorias propuestas. Actual 58 publicados / 30 planificados y 174 blobs de lecciones; meta 66/22 y 24 archivos de proyectos solo tras materialización 09B. 40 slots nativos obligatorios planificados (Ubuntu 8, macOS 12, Windows 20), ocho combinaciones documentales sin crédito nativo, tres ejecuciones suplementarias P06 Python stdlib contadas por separado; ninguna ejecución M07 aún. 15 tareas, 24 criterios pendientes. Validación estructural específica de proyectos prevista en 09B sin cambiar contrato/schema 0.2.0; 09C un paso CI adicional, sin cuota artificial de pruebas. Conservar gates históricos, Standard, 88 IDs, 264 rutas, 154 métodos unitarios históricos por runner. 09B–09E requieren aprobaciones separadas.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

Sprint 08 CERRADA el 06/12/2026, AC-08.01–24 aceptados, 24/24. PR #9 squash firmado, parent único, tree aprobada idéntica, rama feature eliminada automáticamente, main protegida y Ruleset 28407104 intactos. Workflow posterior 47578859223 intento 1 SUCCESS: 462/462 ejecuciones unitarias (154 por runner; 444 históricas + 18 M06), 54/54 pasos, 24/24 slots nativos M06 obligatorios, 60 invocaciones y seis sondas. M00–M05 conservados; M04 106/106 obligatorios de 108 planificados, dos ilustrativos PS5.1 Jobs B y Stop Process B no ejecutados/sin crédito, equivalentes PS7 verificados; M05 30/30, programación documental. HOLD operativo RC08-01 superado, causa original de cancelación macOS indeterminada; sin corrección de defecto demostrada. Codex manual y automático PASS en candidato exacto, cero findings/threads; auditoría independiente 22/22. 27 hallazgos históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados; CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 limitación aprobada, M04-01–02 PASS, M04-03 PASS condicional. OBS-07.01 y OBS-08.01 aceptadas, editoriales, pendientes de consolidación autorizada por separado; sin editar lecciones aquí. Escritor único privado, sin atomicidad frente a concurrencia hostil, exclusiones atime/caché e hijo directo acotado no es sandbox de código hostil. 174 lecciones (147 anteriores idénticas), 58 publicados/30 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0 intactos. 9/19 hitos cerrados.

## Alcance canónico

M07 · order 8 · prerequisite M01 · type project · status planned.

### P01 · Constructor de espacio de trabajo

- ID: `m07.workspace-builder` · order 1 · foundational / junior.
- Objetivo: Construir y verificar una estructura desechable de directorios
- Prerrequisitos: `m00.safe-workspace`, `m01.create-files`.
- EN / PT-BR / ES: `projects/workspace-builder/README.md` · `projects/workspace-builder/README.pt-BR.md` · `projects/workspace-builder/README.es.md`.

Crear input/, output/, logs/ e input/demo report.txt con bytes fijos; inspeccionar árbol y contenido exactos; repetir sin sobrescribir. Rechazar destino ocupado o tipo incorrecto, preservando contenido previo.

### P02 · Informe de inventario de archivos

- ID: `m07.file-inventory-reporter` · order 2 · foundational / junior.
- Objetivo: Producir un inventario reproducible de archivos ficticios
- Prerrequisitos: `m01.listing`, `m01.search-files`.
- EN / PT-BR / ES: `projects/file-inventory-reporter/README.md` · `projects/file-inventory-reporter/README.pt-BR.md` · `projects/file-inventory-reporter/README.es.md`.

Inventariar archivos regulares ficticios incluyendo nombre con espacio, rutas relativas y tamaños en bytes; informar orden/recuentos estables sin mutar entrada. Rechazar inventario ausente, inesperado o incorrecto frente a conjunto esperado independiente.

### P03 · Inspector de entorno

- ID: `m07.environment-inspector` · order 3 · foundational / junior.
- Objetivo: Informar datos seleccionados del entorno sin secretos
- Prerrequisitos: `m03.environment`, `m03.environment-diagnostics`.
- EN / PT-BR / ES: `projects/environment-inspector/README.md` · `projects/environment-inspector/README.pt-BR.md` · `projects/environment-inspector/README.es.md`.

Informar solo campos ficticios permitidos del entorno del proceso hijo; distinguir ausente de presente, preservar estado padre y excluir centinela ficticia prohibida. Nunca enumerar ni registrar todo el entorno real.

### P04 · Analizador de registros

- ID: `m07.log-analyzer` · order 4 · intermediate / mid-level.
- Objetivo: Resumir registros sintéticos y validar resultados esperados
- Prerrequisitos: `m02.filter-text`, `m02.transform-text`, `m05.logging`.
- EN / PT-BR / ES: `projects/log-analyzer/README.md` · `projects/log-analyzer/README.pt-BR.md` · `projects/log-analyzer/README.es.md`.

Resumir registros sintéticos fijos INFO=2, WARN=1, ERROR=1; verificar recuentos ordenados, entrada intacta y rechazar registros malformados o recuentos divergentes; documentar gramática estricta, no búsqueda por subcadena.

### P05 · Utilidad de copia y restauración

- ID: `m07.backup-restore-utility` · order 5 · intermediate / mid-level.
- Objetivo: Copiar y restaurar datos ficticios con comprobaciones de integridad
- Prerrequisitos: `m01.copy-move`, `m05.idempotency`.
- EN / PT-BR / ES: `projects/backup-restore-utility/README.md` · `projects/backup-restore-utility/README.pt-BR.md` · `projects/backup-restore-utility/README.es.md`.

Copiar origen ficticio a destinos separados de copia y restauración; comparar inventario y bytes exactos independientemente, preservar origen, rechazar copia corrupta antes de restaurar y rechazar destino ocupado; no restaurar sobre datos reales.

### P06 · Ejecutor de aplicación local

- ID: `m07.local-application-runner` · order 6 · intermediate / mid-level.
- Objetivo: Reproducir ejecución local con alternativa independiente de Python
- Prerrequisitos: `m06.local-app`, `m05.error-handling`.
- EN / PT-BR / ES: `projects/local-application-runner/README.md` · `projects/local-application-runner/README.pt-BR.md` · `projects/local-application-runner/README.es.md`.

Ejecutar aplicación finita solo con shell y entrada ficticia fija, verificar salida real y estado 0, contrastar salida intencional no cero, preservar espacio y limpieza. Variante opcional Python stdlib en cada SO produce evidencia observable equivalente para Junior Python Backend; nunca exigir Python/Git en la ruta shell. Sin red, puertos ni servicio persistente.

### P07 · Comprobación de salud multiplataforma

- ID: `m07.cross-platform-health-check` · order 7 · advanced / senior.
- Objetivo: Comparar evidencias de salud de solo lectura entre entornos soportados
- Prerrequisitos: `m04.system-info`, `m05.portable-automation`.
- EN / PT-BR / ES: `projects/cross-platform-health-check/README.md` · `projects/cross-platform-health-check/README.pt-BR.md` · `projects/cross-platform-health-check/README.es.md`.

Recoger hechos acotados de SO/shell solo lectura, disponibilidad de herramienta confiable y lectura fija en espacio; comparar significado normalizado, no cadenas idénticas entre plataformas. Rechazar evidencia obligatoria ausente/inválida en vez de declarar saludable; sin escáner de seguridad ni mutación real del sistema.

### P08 · Pipeline de automatización resiliente

- ID: `m07.resilient-automation-pipeline` · order 8 · advanced / senior.
- Objetivo: Diseñar un flujo local repetible con gestión de fallos y verificación
- Prerrequisitos: `m05.portable-automation`, `m06.professional-practice`.
- EN / PT-BR / ES: `projects/resilient-automation-pipeline/README.md` · `projects/resilient-automation-pipeline/README.pt-BR.md` · `projects/resilient-automation-pipeline/README.es.md`.

Validar entrada fija, procesar, verificar salida en staging, publicar solo resultado verificado dentro del propio espacio, repetir sin cambios y contrastar fallo intermedio sin publicación parcial ni cambio de salida válida previa. Documentar escritor único privado y sin afirmar atomicidad frente a concurrencia hostil.

## Estructura y publicación

Diez secciones localizadas ordenadas no vacías por archivo; título y fila simple de idiomas antes de secciones. Todos los proyectos requieren fixtures ficticias, instrucciones, entregables, validación, rúbrica y limpieza.

1. Objetivo
2. Prerrequisitos
3. Contexto del proyecto
4. Requisitos
5. Espacio seguro y datos ficticios
6. Pasos de implementación
7. Entregables
8. Validación y gestión de fallos
9. Rúbrica y limpieza
10. Navegación

09B: validate_curriculum.py verifica hoy estructura detallada de lecciones, pero solo texto no vacío para proyectos. Añadir validación específica de encabezados localizados y ordenados, título/objetivo exactos, fila de idiomas, prosa visible significativa, enlaces de prerrequisitos, navegación exacta (guía, proyecto anterior/siguiente publicado en M07), seguridad de líneas físicas/caracteres de control y enlaces locales, reutilizando controles existentes sin debilitar lecciones ni cambiar esquema/contrato 0.2.0. Probar idioma ausente, sección/orden/objetivo/navegación incorrectos, prosa invisible, rúbrica/evidencia obligatoria ausente y proyectos válidos; estructura no certifica calidad semántica. Revisar paridad material y rúbrica real manualmente. Ocho archivos por idioma deben existir antes de transiciones; cambiar solo ocho estados, guía in-progress. Sin marcadores vacíos. Conservar 28 métodos curriculares existentes; ajustar solo expectativas de publicación (incluir M07, 198 entradas localizadas, siguiente planificado M08), añadir regresiones necesarias, sin cuota fija.

## Matriz funcional planificada

P = nativo obligatorio planificado; D = documental, no verificado, sin crédito nativo. Slot es un grupo proyecto/entorno con fases positivas y negativas, no recuento de invocaciones.

| Project | Linux Bash | macOS Bash | macOS Zsh | CMD | PS 5.1 | PS 7 |
|---|---|---|---|---|---|---|
| P01 | P | P | P | P | P | P |
| P02 | P | D | P | P | D | P |
| P03 | P | P | P | P | P | P |
| P04 | P | D | P | P | D | P |
| P05 | P | D | P | P | D | P |
| P06 | P | P | P | P | P | P |
| P07 | P | D | P | P | D | P |
| P08 | P | P | P | P | P | P |

40 slots obligatorios planificados (8/12/20), ocho combinaciones documentales; P01/P03/P06/P08 cubren seis shells porque escritura/alcance/ejecución/propagación de fallos son centrales; P02/P04/P05/P07 usan cuatro shells representativos entre SO y familias texto/objetos. Tres ejecuciones suplementarias P06 Python stdlib (una por SO) separadas, nunca incluidas en 40 slots shell. Registrar invocaciones, métodos y sondas reales por separado; 57 pasos CI proyectados tras un paso nuevo por runner, no ejecutados. Evidencia obligatoria ausente es HOLD.

## Seguridad y evidencias

Usar datos ficticios fijos, ejecutables resueltos confiables, estados explícitos, límites de tiempo/salida, laboratorio privado desechable, identidad y tipo de archivos/directorios, rechazo de symlinks/junctions/reparse points y alias inseguros, oráculos independientes Python stdlib, salidas/inventario/bytes observados exactos, centinela externa conservada, limpieza propia. Reutilizar controles M04/M05/M06 cuando proceda, sin nuevos supervisores, ejecución arbitraria de Markdown o código del estudiante, instalaciones, elevación, red, secretos reales, infraestructura de pago, servicios persistentes ni dependencia Git/Python del estudiante. Fallar de forma cerrada si runtime obligatorio ausente o evidencia inválida; sin skip como PASS. Evidencia nativa es operación real del shell, no entregable generado por harness; sintética es fixture/oráculo discriminante; documental y pasos manuales sin crédito nativo. Registrar SO, shell/versión, ejecutable resuelto, invocación fija, estado y observaciones sanitizadas; diferencias GNU/BSD y texto/objetos, sin inferir compatibilidad Git Bash/WSL/editor/emulador. Alcance: checkout confiable, escritor único privado, sin atomicidad concurrente hostil, atime/caché runtime excluidos, hijo directo acotado no es sandbox.

## Rúbricas

Cada proyecto tiene anclas observables propias para corrección funcional 35, seguridad/aislamiento 25, validación/gestión de fallos 20, reproducibilidad 15 y documentación 5 (100 total). Crédito completo exige entregable y evidencia indicados, parcial solo por comprobaciones demostradas, cero para evidencia ausente. 80–100 aprobado, 60–79 revisión, 0–59 insuficiente; infracción crítica de seguridad elimina independientemente de nota. Rúbrica del estudiante no es aceptación CI ni evaluación IA. Aplicar anclas funcionales y de calidad de contratos P01–P08 anteriores; detallar puntuación parcial concreta en 09B.

## Plan y tareas

- T01 · 09A: Verificar baseline y gobernanza.
- T02 · 09A: Consolidar cierre Sprint 08.
- T03 · 09A: Especificar M07, matriz, rúbricas y aceptación.
- T04 · 09B: Materializar nueve archivos Junior.
- T05 · 09B: Materializar nueve archivos Mid-level.
- T06 · 09B: Materializar seis archivos Senior.
- T07 · 09B: Validar 24 archivos y cambiar ocho estados solo tras materializar.
- T08 · 09C: Implementar ocho escenarios funcionales representativos.
- T09 · 09C: Implementar regresiones discriminantes.
- T10 · 09C: Añadir un paso CI y abrir PR draft.
- T11 · 09D: Comprobar Quality Gates reales.
- T12 · 09D: Revisar Codex en HEAD exacto y hallazgos autorizados.
- T13 · 09D: Final Pre-Merge Audit independiente.
- T14 · 09E: Squash autorizado con HEAD esperado.
- T15 · 09E: Validación posterior real y cierre oficial.

09A: tres nuevas specs M07, tres roadmaps y tres specs fundamentales solamente (nueve archivos). 09B propuestos 30 archivos: 24 proyectos canónicos, manifiesto, scripts/validate_curriculum.py, tests/test_curriculum.py y tres specs M07. 09C propuestos siete archivos: scripts/m07_smoke.py, tests/test_m07_smoke.py, scripts/validate.py, .github/workflows/quality.yml y tres specs M07. Sin PR antes de 09C; draft, gates en HEAD exacto, auditoría independiente, ready/revisión automática si se activa, squash con HEAD esperado, main firmada con tree idéntica, parent único, eliminación automática de rama y logs reales posteriores. Sin push directo main, bypass, force, release o siguiente sprint sin autorización.

## Criterios de aceptación (todos pendientes)

- [ ] AC-09.01: Cierre Sprint 08 consolidado desde RC08-08 y evidencia verificada.
- [ ] AC-09.02: Baseline exacta y gobernanza conservadas.
- [ ] AC-09.03: Especificación, tareas, matriz y rúbricas trilingües aprobadas.
- [ ] AC-09.04: Ocho IDs canónicos M07 y distribución 3/3/2 conservados.
- [ ] AC-09.05: 24 archivos de proyectos y 240 secciones ordenadas materializados.
- [ ] AC-09.06: 174 blobs de lecciones anteriores idénticos.
- [ ] AC-09.07: Paridad estructural y semántica material EN/PT-BR/ES.
- [ ] AC-09.08: Títulos, objetivos, orden y prerrequisitos canónicos exactos.
- [ ] AC-09.09: 88 IDs, 264 rutas, Standard y contrato 0.2.0 conservados.
- [ ] AC-09.10: 66 publicados / 22 planificados solo tras materialización.
- [ ] AC-09.11: Ocho rúbricas completas y validación específica de proyectos.
- [ ] AC-09.12: P01 Workspace Builder slots obligatorios y controles.
- [ ] AC-09.13: P02 File Inventory Reporter slots obligatorios y controles.
- [ ] AC-09.14: P03 Environment Inspector slots obligatorios y controles.
- [ ] AC-09.15: P04 Log Analyzer slots obligatorios y controles.
- [ ] AC-09.16: P05 Backup & Restore Utility slots obligatorios y controles.
- [ ] AC-09.17: P06 Local Application Runner, ruta solo shell y evidencia Junior Python Backend.
- [ ] AC-09.18: P07 Cross-platform Health Check slots obligatorios y controles.
- [ ] AC-09.19: P08 Resilient Automation Pipeline slots obligatorios y controles.
- [ ] AC-09.20: Seguridad, aislamiento, oráculos independientes, negativos, repetibilidad y limpieza.
- [ ] AC-09.21: CI real en tres runners, matriz M07 obligatoria y gates anteriores conservados.
- [ ] AC-09.22: Codex en HEAD exacto y Final Pre-Merge Audit independiente.
- [ ] AC-09.23: Squash explícitamente autorizado y verificado.
- [ ] AC-09.24: Validación posterior real y cierre oficial.

Sin aceptación formal ni ejecución afirmada en 09A. Observaciones de lecciones anteriores siguen abiertas para autorización separada. Conservar inventario: 36 cuestionarios, 12 retos, 24 preguntas técnicas, ocho proyectos, tres simulacros (30/45/60), 75 registros de evaluación más ocho proyectos, 120 operaciones/14 categorías.

## 09B · Evidencias de implementación de proyectos

09B candidato (T04–T07): 24 blobs canónicos de proyectos materializados y releídos antes de las ocho transiciones M07 planned-to-published; 240 secciones localizadas ordenadas, 2076 líneas físicas sin líneas vacías finales, 189 ocurrencias de enlaces locales resueltas, 48 ocurrencias de bloques de fixtures/código idénticas por grupo de idiomas. Ocho rúbricas con nueve anclas explícitas de crédito parcial (20+15, 15+10, 10+10, 10+5, 5), bandas 80/60 y seguridad eliminatoria. Evidencias positivas, negativas y de repetición fijas, estados explícitos y limpieza propia documentados; P06 incluye scripts finitos Bash/Zsh, CMD y PowerShell solo shell y ruta Python stdlib opcional para Junior Python Backend; repetición normal P08 evita escritura en staging. Son tareas de implementación para estudiantes con orientación operacional por shell, no afirmación de ejecución de proyectos completos ni todas las variantes.

Validador estructural específico de proyectos reutiliza parser controlado de lecciones con secciones y tipo de diagnóstico parametrizados; comportamiento de lecciones conservado mediante transformación exacta de fuente. Comprueba fila exacta de prerrequisitos, enlaces locales canónicos rastreados, tres filas visibles de evidencia, anclas/puntos ordenados de rúbrica, bandas y limpieza; evaluación semántica sigue manual. Dos métodos curriculares nuevos (28 históricos conservados, 30 curriculares totales; expectativas M07, 198 contenidos localizados, próximo planificado M08; destinos de guía en inventario de pruebas y lectura UTF-8 de bytes conserva líneas físicas). Comprobación Python local aislada del fragmento copiado del parser (11923 caracteres, FNV-1a d8f2aa22 comparado con remoto) con tres blobs P01 exactos comprobados por Git SHA-1: seis comprobaciones positivas LF/CRLF y 66 mutaciones negativas/guía ausente aprobadas. Son 72 comprobaciones estructurales dirigidas, no checkout/suite completa, CI, ejecución nativa M07 ni certificación de seguridad. Gates completos y dos métodos nuevos deben ejecutarse en 09C/09D. 156 métodos por runner / 468 agregados proyectados antes de nuevas adiciones 09C, no recuentos ejecutados. 174 blobs de lecciones intactos; candidato 66 publicados / 22 planificados, main 58/30; 88 IDs, 264 rutas, Standard, 0.2.0 intactos. 40 slots shell obligatorios planificados (8/12/20), ocho documentales y tres grupos Python suplementarios P06 siguen sin ejecutarse y contados por separado. AC-09.01–24 pendientes de adjudicación formal. Límites históricos, 27 hallazgos y OBS-07.01/OBS-08.01 conservados. Sin harness/workflow/PR, merge ni release en 09B.

## 09C · Implementación de validación nativa

09C candidato (T08–T10): harness fijo scripts.m07_smoke y pruebas sintéticas tests/test_m07_smoke.py añadidos. Planificados 40 slots shell nativos obligatorios (Ubuntu 8, macOS 12, Windows 20), 170 invocaciones fijas de fases nativas (34/51/85) y seis sondas de versión shell (1/2/3); ocho combinaciones documentales sin crédito nativo. Tres grupos suplementarios P06 Python stdlib obligatorios separados (tres invocaciones por SO, nueve agregadas, más tres sondas Python); P06 solo shell ejecuta independientemente. Todo planificado, no ejecuciones verificadas. P01 create/repeat/conflict; P02 good/repeat/missing/extra/size; P03 good/repeat/missing con allowlist hijo, centinela prohibida excluida y padre intacto; P04 gramática/recuento y contrastes syntax/blank/semantic; P05 copy/repeat/corrupt/occupied con contraste binario de mismo tamaño; P06 good/repeat/bad salida/estado 0/7 exactos e hijo directo terminado y recolectado; P07 SO/versión/cwd/herramienta/lectura nativos y missing; P08 publish/repeat/syntax/duplicate/semantic/fail-absent/fail-prior/conflict. P08 bytes de stage observados mediante lectura nativa, suma esperada independiente y bytes finales exactos; fallo estado 7 con resultado previo protegido, sin residuo, repetición normal sin escribir stage. Lab heredado, runtimes confiables, hijos directos acotados a 10 segundos, snapshot work y centinela externa; subárbol privado fijo con nombres/tipos esperados explícitos, identidades retenidas y comprobaciones independientes de bytes/metadatos. Rutas desconocidas o sustituciones inseguras bloquean limpieza automática. Escritor único privado, sin sandbox de código/concurrencia hostil; cachés runtime y atime excluidos, metadatos de raíz excluidos solo en creación/eliminación intencional; ausencia comprobada CMD no atómica. Rutas Windows P07 asumidas ASCII/UTF-8 como M06; sin registrar rutas brutas. Siete métodos sintéticos nuevos, 163 métodos por runner / 489 agregados proyectados (154 históricos + 2 curriculares 09B + 7 M07), 57 pasos proyectados. Un grupo de idiomas y un paso workflow añadidos, checks previos intactos. Sin checkout local completo ni ejecución real nativa/pruebas en 09C: entorno no resolvió GitHub; solo comprobación estática fuente/tree. Logs reales tres runners, Codex y auditoría independiente exigidos en 09D; AC-09.01–24 pendientes. Conservar 198 blobs curriculares y manifiesto, 27 hallazgos históricos, excepciones M04/M05 y OBS-07.01/OBS-08.01.

## RC09-02 · Corrección controlada

RC09-02 corrección controlada, RC09-01 7482480635: workflow 47819677348 intento 1 falló en tres runners en test_env_and_application_streams (TypeError: argumento err no admitido); 486/489 pruebas unitarias PASS, 462 históricas y seis curriculares 09B PASS, 18/21 M07 PASS, 24/57 pasos aprobados, tres fallos, 30 omitidos, sin evidencia nativa M07 dedicada. Codex P1 4825288892, resumen 7481930431, recibo 6221202360; hallazgo pendiente de validación independiente. Exactamente tres llamadas en scripts/m07_smoke.py (líneas originales 724, 823, 895) usan stderr en vez de err; helper histórico M05, estados, streams y oráculos intactos. Conservados siete métodos M07, añadidos dos métodos sintéticos independientes para resultados negativos P06 shell en cinco labels/convenciones LF-CRLF y suplemento Python con resultados de hijos simulados; sin crédito nativo. Checkout local completo no disponible (fallo DNS GitHub). Verificación Python local aislada de fragmentos: seis fragmentos comprobados con FNV-1a remoto (2c5d4b1a, 44214a2b, 1758ee51, 9605960f, 7f3b43e6, a924f4cb), ambos nuevos métodos PASS con infraestructura de laboratorio/runtime sustituida por stubs y resultados sintéticos; P03 ocho positivos/32 negativos, P06 shell ocho positivos/40 negativos, suplemento una secuencia positiva/cinco negativas. Restaurar err separadamente en cada una de tres llamadas reprodujo TypeError. No equivale a suite completa ni ejecución nativa. Proyectados 165 métodos por runner / 495 agregados (462 históricos, seis 09B, 27 M07), 57 pasos CI; intactos 40 slots, 170 llamadas nativas, seis sondas shell, ocho combinaciones documentales, tres grupos Python/nueve llamadas/tres sondas. 24 criterios pendientes; exigir CI completo y Codex en HEAD exacto antes de adjudicar; sin resolución de hilo, merge ni release.

## RC09-03 · Corrección controlada del inventario CMD

Adjudicación RC09-02 7484230442: HEAD exacto 8b644f799c21c606a7dd2345e1df345bbff355c0, workflow 47824675675 intento 1 FAILURE pese a 495/495 pruebas unitarias, 55/57 pasos aprobados, 39/40 slots M07 (8/12/19), 169/170 invocaciones nativas (34/51/84), seis sondas shell y tres grupos suplementarios Python separados/nueve llamadas/tres sondas aprobados. M00–M06 PASS; ocho combinaciones documentales sin crédito nativo. Codex completado en HEAD exacto sin hallazgos (7481930431/7482670799); cierre técnico acotado CR-09.01/CI-09.01 respaldado por rutas negativas P03/P06 y Python y pruebas unitarias. CI-09.02 OPEN: CMD P02 extra devolvió 0 en vez de 2; size no alcanzado. Oráculo independiente bloqueó falso éxito. Mecanismo interno CMD no aislado: validación original mezclaba análisis de DIR hijo, FOR/IF anidados y EXIT /B dentro del bucle. Harness fijo enumera directamente fixture ASCII común protegida con FOR wildcard, observa nombre/tamaño mediante modificadores nativos, cuenta todas entradas y acumula indicador de invalidez; solo después de iteración rechaza nombres/tamaños inválidos o recuento con exit 2. Informe ordenado aún deriva de DIR /B /A-D /ON nativo y tamaño observado, nunca filas esperadas; currículo del alumno intacto. Sin garantía general para archivos ocultos o concurrencia hostil; preflight independiente, snapshots, oráculo de salida y limpieza intactos. Un método sintético nuevo cubre cinco fases P02, LF/CRLF, resultados correctos y rechazo de falso éxito/informe/estado/stream incorrectos; sin crédito nativo. Cinco fases CMD dedicadas existentes son regresión nativa, incluyendo extra y size. Proyectados 166 métodos por runner / 498 agregados; intactos 40 slots, 170 invocaciones, seis sondas shell, ocho combinaciones documentales, tres grupos Python/nueve llamadas/tres sondas y 57 pasos. Sin checkout completo local (DNS) ni CMD nativo; solo comprobación estática de fuente antes de publicar. Exigir CI y Codex nuevos en HEAD exacto; AC-09.01–24 pendientes. Sin auditoría, merge, cambio de draft o release autorizados.

## Soluciones de referencia

Después del Sprint 09, siete proyectos recibieron una carpeta `solution/`: una página por idioma y `solution.sh`, `solution.cmd` y `solution.ps1`. El P06 ya muestra sus scripts en la página del proyecto. `tests/test_project_solutions.py` ejecuta los archivos publicados, aparte de los casos fijos de M07 anteriores, y no les da crédito de slot nativo. La versión en PowerShell de P07 es solo para Windows. Zsh solo se ejecuta donde está instalado, y macOS no se verifica.
