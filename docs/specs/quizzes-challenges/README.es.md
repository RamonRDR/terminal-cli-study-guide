# Sprint 11 · Cuestionarios y retos prácticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Alcance y baseline

11A autorizada solo para planificación; los 24 criterios generales siguen pendientes hasta su comprobación. No se implementa evaluación, solución, harness, schema, validador ni cambio del manifiesto. Standard es el perfil aprobado para un dominio acotado. Fuentes: ADRs 0001–0009, contratos preliminares 0.2.0, currículo M00–M08 y proyectos M07; Arquitectura Learning Hub v1.17, Curriculum & Learning Paths v1.1, Checklist Mestre v1.3 (30/11/2026, fuentes privadas sin enlaces públicos).

Main `5909566b81e7db2a74569259e88e76c1feb6ebc8` · tree `ec2368db9b3567ba15605bec39d3a61dc9c1b043` · parent `2d37762c6d74112c6d29246b352d16b4594b3d04` · manifest `0b1179ffce69dd4ee86651de425f193afb46fdaa` · Ruleset 28407104 · [Sprint 10 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/11#issuecomment-7590910894) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48565842873/attempts/2).

Baseline: 10 módulos, 88 IDs curriculares, 264 rutas reservadas, 80 publicados/8 planificados, 240 archivos curriculares; 36 cuestionarios + 12 retos = 48 nuevos registros de evaluación, no 48 nuevos IDs de manifiesto. Metas solo tras publicación: 84/4, 252 archivos localizados. 24 preguntas técnicas, 3 simulacros y 8 proyectos existentes intactos; inventario Standard permanece 75 evaluaciones más 8 proyectos.

## Inventario canónico de cuestionarios

QJ = Junior, QM = Mid-level, QS = Senior; CJ/CM/CS siguen el mismo orden. IDs son identificadores estables de registros, no entradas adicionales del manifiesto. Cada cuestionario es una pregunta: 8 elecciones únicas (cuatro IDs estables de opción, una correcta), 2 Boolean tipados y 2 cadenas aceptadas exactas por nivel. Dificultad independiente de seniority recomendado. El objetivo es el resultado previsto, no la pregunta o respuesta en sí.

| ID | Referencia curricular | Formato | Dificultad | Objetivo observable |
|---|---|---|---|---|
| QJ01 | `m00.terminal-concepts` | choice | foundational | Distinguir terminal, shell y SO |
| QJ02 | `m00.shell-selection` | choice | foundational | Identificar el shell real, no el emulador |
| QJ03 | `m00.command-anatomy` | choice | foundational | Identificar comando, opción y argumento |
| QJ04 | `m00.quoting-escaping` | choice | intermediate | Predecir una ruta literal con espacios en el shell indicado |
| QJ05 | `m01.paths` | choice | foundational | Resolver ruta relativa desde un cwd ficticio |
| QJ06 | `m01.listing` | choice | foundational | Distinguir nombres ocultos y atributos Windows |
| QJ07 | `m01.copy-move` | choice | foundational | Elegir copia verificada sin sobrescritura |
| QJ08 | `m02.redirection` | choice | intermediate | Distinguir anexado de sobrescritura sin tocar la entrada |
| QJ09 | `m01.delete-safely` | boolean | foundational | Juzgar si un directorio inesperado es destino seguro de borrado |
| QJ10 | `m03.environment` | boolean | foundational | Reconocer por qué volcados completos del entorno exponen secretos |
| QJ11 | `m00.exit-status` | text | foundational | Indicar el token exacto del estado observado del hijo |
| QJ12 | `m08.command-discovery` | text | foundational | Indicar el comando fijo exacto de ayuda y descubrimiento en un shell indicado |
| QM01 | `m02.streams` | choice | foundational | Separar stdout, stderr y estado de salida |
| QM02 | `m02.pipelines` | choice | intermediate | Elegir pipeline de texto u objetos sin presumir equivalencia |
| QM03 | `m02.filter-text` | choice | intermediate | Distinguir coincidencias literales, ancladas y sensibles a mayúsculas |
| QM04 | `m02.encoding` | choice | intermediate | Diagnosticar diferencias de BOM, LF/CRLF y codificación |
| QM05 | `m03.path-variable` | choice | intermediate | Diagnosticar precedencia de PATH con evidencia controlada |
| QM06 | `m03.variable-scope` | choice | intermediate | Predecir herencia del hijo y conservación del padre |
| QM07 | `m04.error-diagnostics` | choice | intermediate | Distinguir comando ausente, ruta ausente y acceso denegado |
| QM08 | `m05.script-arguments` | choice | intermediate | Seleccionar contrato de validación de argumentos y fallo explícito |
| QM09 | `m04.permissions` | boolean | intermediate | Rechazar equivalencia entre modo Unix, atributo Windows y ACL |
| QM10 | `m05.scheduling` | boolean | foundational | Reconocer que un horario documental no es tarea instalada |
| QM11 | `m02.transform-text` | text | intermediate | Indicar conteo exacto de un conjunto ficticio fijo |
| QM12 | `m05.error-handling` | text | intermediate | Indicar estado exacto de una traza de fallo fija |
| QS01 | `m04.stop-process` | choice | advanced | Elegir evidencia de identidad del hijo propio y salida confirmada |
| QS02 | `m04.network-diagnostics` | choice | intermediate | Interpretar evidencia ficticia de loopback sin afirmar acceso externo |
| QS03 | `m05.portable-automation` | choice | advanced | Separar intención común, transporte del shell y límites de versión |
| QS04 | `m05.idempotency` | choice | advanced | Elegir repetición sin escritura, conflicto y dry-run |
| QS05 | `m06.structured-data` | choice | advanced | Elegir validación JSON/CSV sensible a tipos sin atajos de delimitador |
| QS06 | `m06.local-app` | choice | advanced | Distinguir existencia, disponibilidad, parada y salida confirmada |
| QS07 | `m08.archive-integrity` | choice | advanced | Rechazar corrupción de igual tamaño mediante digest e inventario independientes |
| QS08 | `m07.resilient-automation-pipeline` | choice | advanced | Elegir staging fail-closed y conservación del resultado previo |
| QS09 | `m06.professional-practice` | boolean | advanced | Rechazar transferencia de crédito de etiqueta de runner o prueba ajena verde |
| QS10 | `m04.jobs` | boolean | intermediate | Reconocer límites de cobertura ilustrativa PS5.1 |
| QS11 | `m08.archive-integrity` | text | advanced | Indicar token exacto de clasificación del digest desde evidencia suministrada |
| QS12 | `m06.reproducibility` | text | advanced | Indicar token exacto de decisión fail-closed en una traza fija |

## Inventario canónico de retos

N = ejercicio de referencia nativo obligatorio previsto en los seis entornos, no ejecutado en 11A; D = documental/manual y no verificado en CI. Retos del alumno local_only/manuales. Un reto en papel puede completarse sin conexión y sin ejecutar shell. Cada fila define objetivo distinto y evidencia positiva, negativa y repetición; reproducir un proyecto no gana crédito adicional.

| ID | Referencias curriculares | Dificultad | Cobertura | Tema | Evidencia positiva/negativa/repetición prevista |
|---|---|---|---|---|---|
| CJ01 | `m00.quoting-escaping`; `m01.metadata-links`; `m02.read-text` | foundational | N | Leer archivo literal entre comillas | Archivo privado `task note.txt` contiene línea ASCII `violet`; observar exactamente esa línea lógica; rechazar ruta ausente o tipo incorrecto antes de leer; repetir sin mutación. |
| CJ02 | `m01.paths`; `m01.navigation`; `m06.workspace-layout` | foundational | D | Mapear y verificar un espacio pequeño | Dado árbol relativo ficticio con `data` y `notes`, identificar cwd e hijo previsto; rechazar ruta hermana/externa; repetir inspección con el mismo árbol. |
| CJ03 | `m02.filter-text`; `m02.transform-text` | intermediate | D | Contar registros exactos, no subcadenas | Filas ficticias `red`, `redwood`, `red`, `RED`; conteo exacto sensible a mayúsculas 2; rechazar 3 o 4 y explicar divergencia; repetir sin cambiar entrada. |
| CJ04 | `m03.environment`; `m03.shell-history`; `m04.identity` | foundational | D | Diseñar diagnóstico sin exposición | Lista ficticia `TRAIN_MODE` y `TRAIN_ZONE` ausente; informar solo marcador permitido y ausencia, rechazar nombre/valor ficticio prohibido y volcado amplio; repetir informe saneado. |
| CM01 | `m02.streams`; `m05.script-arguments`; `m05.error-handling` | intermediate | N | Comprobar contrato de resultado de hijo finito | Hijo fijo con `green` emite `result=green`, estado 0, stderr vacío; `bad` emite `error=bad` en stderr, estado 6, stdout vacío; repetir positivo, confirmar salida y fixture intacto. |
| CM02 | `m03.path-variable`; `m06.tool-discovery`; `m04.troubleshooting` | intermediate | D | Diagnosticar resolución ambigua de herramienta | Dados dos candidatos PATH ficticios ordenados, seleccionar solo identidad confiable independiente; rechazar ambigüedad/ausencia sin ejecutarlos; registrar decisión antes/después en hijo aislado hipotético. |
| CM03 | `m02.encoding`; `m06.structured-data`; `m02.pipelines` | intermediate | D | Conciliar representaciones de registros estructurados | Filas JSON/CSV ficticias con nombre y conteo, incluida coma entre comillas; distinguir tipos y salto de transporte; rechazar campo inválido/ausente; repetir comparación lógica sin instalar parsers. |
| CM04 | `m05.scheduling`; `m05.logging`; `m05.conditions` | intermediate | D | Planificar política de fallo de horario no persistente | Tabla de decisión en papel para horario, solapamiento y salida no cero; elegir omitir/registrar en vez de escritura concurrente; rechazar entorno interactivo supuesto; repetir filas ficticias, sin instalar agenda. |
| CS01 | `m08.archive-integrity`; `m07.backup-restore-utility` | advanced | N | Detectar divergencia de integridad de igual tamaño | Fixtures ASCII privadas `cat` y `car` (3 bytes, sin salto); comparar SHA-256 observado con oráculo independiente de bytes fijos de `cat`; distinguir igualdad, divergencia y ausencia bloqueada; repetir sin escribir; comparación CMD independiente, no salida nativa de divergencia. |
| CS02 | `m04.processes`; `m04.stop-process`; `m06.local-app` | advanced | D | Revisar ciclo de vida supervisado | Transcripción ficticia de disponibilidad/salida de hijo propio; aceptar identidad retenida y salida real; rechazar PID obsoleto, timeout o solo mensaje de parada; repetir revisión de la misma transcripción. Sin terminación real en esta evaluación. |
| CS03 | `m05.idempotency`; `m07.resilient-automation-pipeline`; `m06.professional-practice` | advanced | D | Revisar plan de publicación fail-closed | Traza ficticia de entrada, staging y resultado previo; aceptar solo etapa verificada y destino ausente o repetición exacta sin escritura; rechazar entrada inválida, fallo inyectado y conflicto conservando resultado; sin garantía de concurrencia. |
| CS04 | `m04.network-diagnostics`; `m06.reproducibility`; `m07.cross-platform-health-check` | advanced | D | Evaluar evidencia de diagnóstico multiplataforma | Comparar evidencia ficticia de SO/shell/versión, loopback propio y lectura, por campos semánticos y no cadenas de pantalla; rechazar SO incorrecto, prueba ausente o inferencia de acceso externo; repetir comparación, sin sonda real de red. |

## Contrato de registros y publicación

Solo cuatro entradas de navegación existentes: m09.quiz-junior, m09.quiz-mid, m09.quiz-senior, m09.challenges. Los archivos son las 12 rutas reservadas abajo. En 11B se propone catálogo independiente `curriculum/assessment-catalog.json` y schema `schemas/assessment-catalog.schema.json` versión 1.0.0, separado del manifiesto 0.2.0; orden exacto y proyección Markdown localizada determinista, UTF-8/JSON estrictos, sin claves duplicadas/números no finitos, IDs únicos, campos localizados ordenados, respuesta/rúbrica tipada, IDs curriculares de origen, clasificación de ejecución/evidencia. Sin lock consumidor ni registry (Sprint 14). Cada uno de los 48 registros contiene ID estable, entrada padre, orden, dificultad/seniority independientes, título/objetivo y contenido localizado, referencias, formato, respuesta o rúbrica, estado de ejecución y evidencia. Validar paridad estructural y revisar significado independientemente; tokens de código, números, flags, IDs de opción y resultados esperados idénticos cuando la semántica lo exija. Prerrequisitos publicados y enlaces resueltos; encabezados y navegación localizados, sin HTML bruto, placeholders ni rutas inseguras. Solo cuatro estados del manifiesto pueden cambiar en 11B; conservar otros campos, rutas, 240 blobs curriculares y schema.

`quizzes/junior/README.md`, `quizzes/junior/README.pt-BR.md`, `quizzes/junior/README.es.md`

`quizzes/mid/README.md`, `quizzes/mid/README.pt-BR.md`, `quizzes/mid/README.es.md`

`quizzes/senior/README.md`, `quizzes/senior/README.pt-BR.md`, `quizzes/senior/README.es.md`

`challenges/README.md`, `challenges/README.pt-BR.md`, `challenges/README.es.md`

## Contrato de rúbricas y respuestas

Corrección determinista: elección por ID de opción, Boolean JSON real (no cadena/int), texto por cadenas aceptadas exactas, sensible a mayúsculas, sin trim implícito, coerción ni eval. normalize_lf explícito solo para transporte multilínea declarado; textos previstos aquí exactos de una línea. Puntuar 1 por acierto, 0 en otro caso; informar x/12 por nivel, sin certificación profesional. Respuesta explica por qué es correcta y por qué cada alternativa errónea/interpretación falsa falla, con referencia curricular y shell/versión cuando corresponda; no prometer secreto de respuestas. Soluciones de retos son enfoques de referencia, no única sintaxis aceptable. Rúbrica de cada reto: F1 20 (objetivo observable), F2 15 (salida/estado esperado exacto), S1 15 (alcance y preflight), S2 10 (fuente/centinela/privacidad), V1 10 (comprobación positiva independiente), V2 10 (contraste negativo), R1 10 (repetición sin cambio indebido), R2 5 (entorno/límites), D1 5 (entregables claros). Total 100; cada ítem gana puntos solo con evidencia. 80–100 aprobado, 60–79 revisión, 0–59 insuficiente; operación insegura crítica, escritura externa, exposición, destrucción o proceso persistente descalifica sin importar la nota. En tareas documentales la evidencia es traza ficticia o tabla de decisión explícita, no ejecución nativa fabricada; rúbrica evalúa alumno, no gates del repositorio.

## Matriz nativa prevista y seguridad

CJ01, CM01, CS01 previstos en Ubuntu Bash, macOS Bash/Zsh, Windows CMD/PowerShell 5.1/7: 18 slots obligatorios (3/6/9), otras 54 combinaciones reto/entorno documentales/no verificadas sin crédito; 36 cuestionarios son contenido determinista, no slots shell. Una sonda shell por entorno, sondas de herramientas separadas según necesidad; registrar invocaciones/pruebas reales, sin cuotas artificiales. Validación nativa ejecuta solo scripts/argv fijos confiables del mantenedor y fixtures ficticios, nunca respuestas del alumno o Markdown. Reutilizar guardas históricas adecuadas sin cambiar harnesses históricos salvo autorización. Oráculo stdlib independiente de bytes/tipos/líneas lógicas/estado; sin salida observada hardcoded. Bloquear destinos ausentes/inválidos antes de invocar; razón explícita y cero invocaciones cuando bloqueado, distinguir divergencia semántica de salida del proceso. Lab privado de escritor único, intérpretes confiables resueltos, sin symlinks/reparse points/junctions/aliases, verificar propiedad/tipo/identidad y confinamiento antes/después de cada efecto, centinela ficticio externo independiente, tiempo/salida limitados (10 s/64 KiB por operación fija del alumno salvo justificación en 11C), hijo finito propio con identidad retenida y salida confirmada, limpieza segura solo de entradas conocidas. Sin credenciales reales, red, admin, entrada arbitraria, horario persistente, instalación o cambios globales. Sin afirmar sandbox ni atomicidad ante concurrencia hostil; atime/cache runtime excluidos. Registrar comando exacto, shell/versión, SO, run/job/commit, stdout/stderr/estado, oráculo, repetición y limpieza; separar pruebas sintéticas/nativas. Explicitar GNU/BSD, estado/expansión CMD, salidas nativas/objetos PowerShell y 5.1/7; sin crédito Git Bash/WSL/emuladores ni herramientas opcionales.

## Tareas y criterios de aceptación

- T01 verificar cierre, baseline y contratos; T02 reconciliar Standard y rutas exactas; T03 inventariar IDs/formatos/objetivos de cuestionarios; T04 IDs de retos, evidencia positiva/negativa/repetición y rúbrica; T05 planificar contrato de máquina, matriz nativa, riesgos, pruebas y AC; T06 publicar solo especificación y roadmap trilingües en rama feature (11A).

- 11B, aprobación separada: T07 implementar catálogo/schema independientes y páginas localizadas deterministas, sin nuevas entradas curriculares; T08 implementar respuestas/rúbricas y reconciliar solo cuatro estados de manifiesto; T09 validar inventario, rutas y paridad, preservar 240 blobs. Sin ejecutar código del alumno.

- 11C, aprobación separada: T10 implementar validadores estrictos de parser/proyección/respuesta/rúbrica; T11 harness fijo de 18 slots y oráculos independientes; T12 pruebas discriminantes de IDs/opciones ausentes/duplicados, orden/idioma/ruta/estado/tipo incorrectos, Boolean vs entero/cadena, whitespace/mayúsculas, referencias rotas, sumas de rúbrica inválidas, falso éxito, bytes alterados, alias/escape, timeout, fallo y limpieza; añadir como máximo un paso explícito M09 si necesario; conservar gates Ubuntu/macOS/Windows y 185 métodos históricos por runner (555 ejecuciones baseline, 60 pasos); totales nuevos reales determinados por pruebas, no cuotas.

- 11D, aprobación separada: T13 leer logs CI reales y Codex HEAD exacto, resolver hallazgos solo con correcciones autorizadas; T14 auditoría pre-merge independiente AC01–22, sin repeticiones redundantes. 11E, aprobación separada: T15 squash protegido y validación post-merge real AC23/24, cierre solo tras toda evidencia.

- [ ] AC-11.01 · Cierre previo y baseline protegida exacta
- [ ] AC-11.02 · Especificación trilingüe, 48 IDs ordenados y alcance aprobados
- [ ] AC-11.03 · 36 cuestionarios, 12/12/12 y formatos exactos
- [ ] AC-11.04 · 12 retos, 4/4/4 exactos
- [ ] AC-11.05 · Cuatro entradas existentes, 12 archivos localizados exactos
- [ ] AC-11.06 · Solo cuatro estados planificado→publicado; 84/4 y 252 archivos
- [ ] AC-11.07 · 240 blobs curriculares previos intactos por SHA/modo
- [ ] AC-11.08 · IDs/orden estables, dificultad y seniority validadas independientemente
- [ ] AC-11.09 · Prerrequisitos/enlaces publicados resueltos por idioma; sin ciclos ni drift
- [ ] AC-11.10 · Enunciados, opciones, explicaciones, instrucciones y rúbricas semánticamente equivalentes
- [ ] AC-11.11 · Contrato/schema independiente estricto; sin cambio de schema del manifiesto
- [ ] AC-11.12 · Corrección tipada exacta de elección/Boolean/texto y controles negativos
- [ ] AC-11.13 · Respuestas explicadas y alternativas erróneas plausibles, sin ambigüedad
- [ ] AC-11.14 · Evidencia positiva, negativa, repetición e independiente por reto, límites local-only explícitos
- [ ] AC-11.15 · Rúbricas suman 100 por reto, veto crítico de seguridad, distinción alumno/CI
- [ ] AC-11.16 · 18 slots nativos obligatorios y 54 celdas documentales/no verificadas, sin crédito transferido
- [ ] AC-11.17 · CJ01 lectura literal real y contrastes protegidos en seis entornos
- [ ] AC-11.18 · CM01 estado/flujos reales y salida del hijo en seis entornos
- [ ] AC-11.19 · CS01 digest real y prueba independiente de divergencia/ausencia en seis entornos
- [ ] AC-11.20 · Guardas de seguridad, invocaciones fijas limitadas, sin ejecución arbitraria ni limpieza insegura
- [ ] AC-11.21 · Gates históricos más pruebas discriminantes y logs reales de tres runners
- [ ] AC-11.22 · Codex del HEAD exacto, hilos resueltos y auditoría final independiente
- [ ] AC-11.23 · Squash autorizado por separado, firma válida, árbol exacto, padre único, eliminación y protección
- [ ] AC-11.24 · Evidencia real push/main, cierre trilingüe y progreso adjudicado 12/19

## Conservación histórica y exclusiones

27 hallazgos históricos CLOSED y cierres CR/CI posteriores, CI-10.03–06 VERIFIED, FMA-10.01 CLOSED, OBS-07.01/08.01 abiertos no bloqueantes. M04 106/106 obligatorios de 108 con dos PS5.1 ilustrativos; M05 30/30 horario documental; M06 24/24 herramientas opcionales sin crédito; M07 40/40 slots, 170 llamadas, ocho combinaciones documentales, tres grupos Python suplementarios/nueve llamadas. M08 120 intenciones/14 categorías/42 páginas, 720 celdas (643 documentales, 51 no verificadas, 2 indisponibles, 24 native-verified, 0 planned-native), 696 PENDING sin crédito y 24 VERIFIED, cuatro historicalA2 intactos, 23 variantes opcionales sin transferencia; 12 slots/52 llamadas, 800 contrastes por aserción exacta, 38 controles Desktop, cuatro procesos/ocho expresiones sin slot adicional. CI-06.03 limitación aprobada; mecanismo CMD original no aislado; comparación certutil independiente, no salida nativa de divergencia; sin afirmación literal de archivo ausente. Sin cambiar repos Python/Git, registry, web, release, presupuesto, protección o main. Sin certificación adicional de seguridad.

## Candidato de implementación 11B

Materializados 48 registros canónicos (36 cuestionarios, 12 retos) y 12 páginas localizadas; catálogo y schema independiente 1.0.0, comprobador de proyección determinista de solo lectura. Manifiesto 0.2.0 cambia exactamente cuatro estados de entradas (84 publicadas/4 planificadas, 252 archivos curriculares). Tres expectativas de pruebas existentes reconcilian conteos/IDs y ruta aún planificada sin cambiar número de pruebas. 18 celdas planned-native y 54 documentales/no verificadas, cero crédito nativo. Comprobaciones estructurales en memoria del subconjunto del schema emitido e inventario nominal exacto realizadas durante generación; comprobaciones Python completas, auditoría semántica, regresiones negativas y evidencia CI nativa diferidas, no afirmadas. Sin nuevo harness/workflow, merge, release ni integración. Los 24 criterios finales sujetos a evidencia y adjudicación.

## Candidato de validación 11C

T10–T12 implementadas: parser JSON UTF-8 estricto (rechaza claves duplicadas, constantes/números no finitos), subconjunto del schema fijado e identidad aprobada del catálogo/manifiesto, comparación independiente del inventario de la especificación y tokens de código localizados, proyección byte a byte, corrección/rúbrica tipadas y 20 métodos unitarios discriminantes. Harness M09 fijo usa seis entornos establecidos, guardas de laboratorio propio heredadas y ejecución limitada (10 s/64 KiB muestreados por flujo); verifica bytes, identidad, inventario, estado padre y centinela externo. Solo scripts fijos confiables, sin ejecución de alumno/catálogo/Markdown. Totales previstos: 205 métodos por runner (185 conservados + 20 nuevos), 615 ejecuciones agregadas, 63 pasos CI, 18 slots, 48 llamadas de escenario (8 por shell), 18 no invocaciones protegidas, seis sondas shell y seis llamadas de sonda hash; identidades de herramientas de lectura verificadas por separado, sin contar como sondas hash. CJ01 línea exacta; CM01 flujos exactos y salida real 0/6 del hijo; CS01 SHA-256 independiente de bytes fijos, igualdad/divergencia y guarda de ausencia; sin afirmar salida nativa de divergencia CMD. 54 celdas documentales siguen no verificadas, toda evidencia de catálogo prevista/sin crédito hasta adjudicación. Sin afirmar crédito nativo o resultado real de prueba antes de logs CI. Sin nueva autorización de auditoría/merge. Pins de contratos aprobados exactos aplican al candidato Sprint 11 y requieren evolución explícita en sprints de publicación futuros.

## RC11-01

Candidato RC11-01: objetivo QJ12 PT-BR alineado con ayuda/descubrimiento; QM08 A sustituida por política sin validación de argumentos; seis registros de elección permutados en tres idiomas, claves equilibradas no periódicas; CS04 campos ficticios esperados/observados independientes y cinco decisiones; guarda CMD de digest único detecta extras continuos y espaciados en cada banner. Un método discriminante nuevo y aserción de claves en prueba existente; 206 por runner / 618 agregadas previstas, 63 pasos y 18 slots intactos. Pin catálogo actualizado, sin transferencia de crédito. CI/Codex reales y adjudicación R2 pendientes.
