# Sprint 12 · Preguntas de entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Alcance y baseline

12A es solo especificación. Standard sigue aprobado (24 preguntas técnicas abiertas, ocho por senioridad recomendada; sin corrección automática). El manifiesto normativo reserva UNA entrada `m09.technical-questions` con TRES páginas localizadas, no nueve. Cada página tendrá tres secciones ordenadas de senioridad, nueve secciones localizadas, 72 apariciones y 24 registros canónicos. No crear entradas ni archivos por nivel. Las tres entradas y nueve rutas de simulacros se reservan a Sprint 13. Los 24 criterios esperan evidencia final.

Fuentes consultadas: ADRs 0001–0009, contratos de fundación 0.2.0, especificaciones M00–M08, especificación Sprint 11 y manifiesto exacto; Arquitectura Learning Hub v1.17, Curriculum & Learning Paths v1.1 y Checklist Maestro v1.3 (internos, sin enlaces privados).

Main `6edbf85703e6a05c0c773ef5c874984b39cec933` · tree `ba14c474f6c1e9d3af204861623cae0fce1885d5` · parent `5909566b81e7db2a74569259e88e76c1feb6ebc8` · Ruleset 28407104 · [Sprint 11 / PR #12](https://github.com/RamonRDR/terminal-cli-study-guide/pull/12#issuecomment-7633595905) · [CI push/main](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48866084130).

Actual: 10 módulos/88 IDs/264 rutas, 84 publicados/4 previstos, 252 archivos curriculares, 240 M00–M08 y 12 páginas M09 previas. Conservar 48 evaluaciones (36/12), ocho proyectos, 54 celdas documentales y 18 planned-native en catálogo sin promoción automática. Meta solo tras 12B: 85 publicados/3 previstos, 255 archivos, 72 evaluaciones materializadas (48+24), meta final 75 con Sprint 13. Manifiesto 0.2.0 y Standard intactos; tres simulacros ausentes.

`interviews/questions/README.md` · `interviews/questions/README.pt-BR.md` · `interviews/questions/README.es.md`

## Inventario nominal

TJ/TM/TS son nuevos IDs de registros de evaluación (no IDs del manifiesto); orden global 1–24, ocho por nivel. Dificultad es campo independiente (`foundational`, `intermediate`, `advanced`). Son objetivos y esquemas de respuesta modelo, no preguntas publicadas. Cada fila define contenido técnico requerido, error discriminante y profundización; 12B ampliará a enunciado autosuficiente, respuesta modelo y anclas de evaluación específicas. Las ampliaciones no cuentan como nuevos registros.

### Junior

| ID | Dificultad | IDs fuente | Objetivo observable | Anclas de respuesta modelo | Error común | Profundización |
|---|---|---|---|---|---|---|
| TJ01 | foundational | `m00.terminal-concepts`; `m00.shell-selection` | Explicar qué capa interpreta un comando en una ventana de terminal | Terminal gestiona interacción; shell interpreta e inicia; SO ofrece servicios de procesos y archivos | Inferir shell por el título de ventana | ¿Cómo identificar el intérprete real y su versión? |
| TJ02 | intermediate | `m00.command-anatomy`; `m00.quoting-escaping` | Explicar cómo preservar un argumento literal con espacios | Nombrar intérprete; separar análisis del shell de argumentos del programa; verificar argumento recibido, no aspecto del comando | Suponer reglas universales de comillas | ¿Qué cambia cuando otro shell transporta el argumento? |
| TJ03 | foundational | `m01.paths`; `m01.navigation` | Explicar por qué una ruta relativa funciona en una sesión y no en otra | Resolver desde directorio de trabajo real; distinguir rutas absolutas y convenciones de plataforma; inspeccionar objetivo antes de efectos | Suponer que directorio del script siempre es cwd | ¿Cómo reproducir sin mover archivos personales? |
| TJ04 | foundational | `m01.copy-move`; `m01.delete-safely`; `m01.metadata-links` | Explicar plan seguro para destino inesperado en espacio descartable | Inspeccionar objetivo literal y tipo; rechazar enlaces, exterior a raíz y destinos ocupados; preservar original y verificar resultado antes de limpieza | Usar eliminación recursiva para despejar objetivo inesperado | ¿Y si el objetivo es directorio en vez de archivo regular? |
| TJ05 | foundational | `m00.exit-status`; `m02.streams` | Explicar por qué un mensaje de éxito no basta | Separar stdout, stderr y estado de salida; capturar estado real en frontera correcta; verificar salida o estado esperado de forma independiente | Tratar mensaje de éxito o stderr vacío como prueba | ¿Cómo diagnosticar un estado no cero esperado? |
| TJ06 | foundational | `m03.environment`; `m03.shell-history` | Explicar cómo informar marcador de configuración ausente sin exponer secretos | Usar lista permitida ficticia de nombres; distinguir ausente de vacío; informar solo hechos saneados permitidos, sin volcados de entorno/historial | Copiar todas las variables de entorno a un ticket | ¿Qué registrar si falta un marcador? |
| TJ07 | foundational | `m04.permissions`; `m04.identity` | Explicar cómo abordar error de acceso denegado | Identificar usuario real y objetivo; inspeccionar modelo de permisos pertinente sin cambios; elegir solución autorizada de menor privilegio o detenerse | Ejecutar como administrador por defecto | ¿Por qué un atributo Windows no es ACL ni modo Unix? |
| TJ08 | intermediate | `m00.help-discovery`; `m06.tool-discovery`; `m08.command-discovery` | Explicar descubrimiento frente a identidad confiable de herramienta | Identificar shell real y tipo de comando; descubrir ruta candidata y versión; establecer identidad confiable independientemente o detenerse ante ambigüedad | Suponer que nombre o versión iguales prueban confianza | ¿Qué evidencia falta cuando herramienta es alias? |

### Mid-level

| ID | Dificultad | IDs fuente | Objetivo observable | Anclas de respuesta modelo | Error común | Profundización |
|---|---|---|---|---|---|---|
| TM01 | intermediate | `m02.pipelines`; `m02.filter-text`; `m08.streams-pipelines` | Diagnosticar pipeline que cambia entre shells de texto y objetos | Identificar tipos de productor y consumidor; elegir propiedad explícita o predicado textual literal; comprobar cantidad y contratos de estado/flujos | Tratar presentación formateada como datos estructurados | ¿Cómo detectar coincidencia falsa por subcadena? |
| TM02 | intermediate | `m02.encoding`; `m02.read-text` | Diagnosticar dos archivos visualmente iguales con bytes diferentes | Inspeccionar codificación explícita y BOM; separar registros lógicos de LF/CRLF y salto final; comparar bytes cuando se exige integridad de bytes | Normalizar silenciosamente antes de verificar integridad | ¿Cuándo es válida una normalización explícita de transporte? |
| TM03 | intermediate | `m03.path-variable`; `m03.aliases`; `m06.tool-discovery` | Diagnosticar ejecutable incorrecto seleccionado por nombre | Identificar precedencia incluyendo alias/funciones; comparar candidato resuelto con identidad esperada independiente; aislar cambio en hijo y comprobar sin editar PATH global | Anteponer directorio desconocido globalmente | ¿Cómo cambia el diagnóstico una ruta totalmente calificada? |
| TM04 | foundational | `m03.variable-scope`; `m03.environment-diagnostics` | Explicar entorno padre e hijo con marcador ficticio | Hijo hereda entorno exportado al crearse; cambios locales del hijo no actualizan padre automáticamente; comparar marcador permitido en padre e hijo independiente | Suponer toda variable exportada o hijo modificando padre | ¿Cómo sería distinta una sesión independiente? |
| TM05 | intermediate | `m05.script-arguments`; `m05.conditions` | Diseñar contrato de rechazo de argumentos antes de efectos | Validar cantidad, valores literales y alcance del objetivo; elegir resultado/estado inválido explícito antes de efectos; dar casos ficticios válido e inválido | Evaluar argumento no confiable como código shell | ¿Cómo rechazar argumentos adicionales o ruta ausente? |
| TM06 | intermediate | `m05.error-handling`; `m05.functions`; `m04.error-diagnostics` | Diagnosticar fallo enmascarado en automatización de varias etapas | Capturar cada resultado obligatorio antes de que otra operación sobrescriba estado; detener o tratar explícitamente prerrequisito fallido; conservar fallo original y verificar limpieza por separado | Informar limpieza final exitosa como éxito general | ¿Cuál sería resultado si también falla limpieza? |
| TM07 | intermediate | `m05.logging`; `m06.reproducibility` | Diseñar informe de fallo útil y saneado | Registrar escenario, intérprete/versión y paso previsto; capturar estado y salida relevante saneada limitada; registrar esperado/observado independiente y plan de repetición | Registrar credenciales reales, entorno completo o salida ilimitada | ¿Qué información basta para reproducir sin datos personales? |
| TM08 | advanced | `m06.structured-data`; `m02.transform-text`; `m07.log-analyzer` | Comparar contratos JSON y CSV para informe con delimitadores entre comillas | Usar análisis estructurado adecuado o interpretación en papel; distinguir valores numéricos/textuales y comillas/codificación; rechazar registros malformados o ambiguos con campos esperados independientes | Dividir toda línea CSV por coma o comparar solo presentación | ¿Cómo distinguir número 2 de cadena 2 en JSON? |

### Senior

| ID | Dificultad | IDs fuente | Objetivo observable | Anclas de respuesta modelo | Error común | Profundización |
|---|---|---|---|---|---|---|
| TS01 | advanced | `m04.stop-process`; `m06.local-app`; `m07.local-application-runner` | Revisar ciclo de vida ficticio de servicio local supervisado | Retener identidad de hijo finito propio; distinguir iniciado de listo con evidencia limitada explícita de disponibilidad; solicitar parada segura y verificar salida real y limpieza propia | Terminar proceso por nombre o PID antiguo | ¿Qué decisión si vence espera de disponibilidad o cambia identidad? |
| TS02 | advanced | `m08.archive-integrity`; `m07.backup-restore-utility` | Revisar evidencia de integridad de respaldo más allá de hash exitoso | Comparar digest real e inventario con bytes/registros esperados independientes; distinguir cálculo exitoso de equivalencia semántica; rechazar objetivo cambiado/ausente y preservar datos válidos anteriores | Tratar mismo tamaño o estado cero como prueba de integridad | ¿Cómo divergen archivos de igual longitud pese a salidas exitosas de herramienta? |
| TS03 | advanced | `m05.idempotency`; `m07.resilient-automation-pipeline` | Diseñar política de publicación fail-closed para escritor único privado | Validar entrada y salida en preparación independientemente; publicar solo objetivo ausente autorizado o repetición sin escritura verificada; ante fallo/conflicto conservar resultado previo e informar limpieza limitada sin afirmar atomicidad ante concurrencia hostil | Sobrescribir objetivo existente tras validación parcial | ¿Y si surge objetivo inesperado entre planificación y publicación? |
| TS04 | intermediate | `m04.network-diagnostics`; `m07.cross-platform-health-check` | Evaluar evidencia ficticia loopback frente a conectividad externa | Comparar SO/shell/versión, endpoint previsto y evidencia exacta de payload/lectura independientemente; distinguir disponibilidad local de acceso externo; mantener conclusiones sin respaldo en HOLD sin sondear red | Inferir internet de loopback exitoso | ¿Y si payload coincide pero identidad de plataforma difiere? |
| TS05 | advanced | `m05.portable-automation`; `m08.scripting-control`; `m02.pipelines` | Defender contrato de intención portátil sin sintaxis idéntica | Definir entrada/salida/estado semánticos invariantes; mapear transporte de argumentos/flujos por shell incluyendo límites GNU/BSD y PS 5.1/7; exigir evidencia del entorno exacto por variante afirmada | Equiparar alias, opciones o etiquetas de runner con comportamiento portátil | ¿Cuándo debe quedar variante documental o no verificada? |
| TS06 | advanced | `m06.reproducibility`; `m06.professional-practice`; `m08.developer-workflows` | Auditar resultado CI multiplataforma afirmado | Vincular prueba a commit/tree, SO/shell/versión real y comando; distinguir unitario/sintético, escenario nativo y registros reutilizados; comprobar contraste negativo, estado y repetición sin transferir crédito | Contar casos omitidos o check verde ajeno como evidencia nativa | ¿Y si runner se cancela antes de asignación o se reutiliza job? |
| TS07 | intermediate | `m05.scheduling`; `m05.logging`; `m05.idempotency` | Defender política de programación en escenario solo documental | Definir entorno no interactivo, tiempo e informe limitado de fallo; rechazar solapamiento o exigir serialización segura explícita; preservar estado previo y verificar resultados sin instalar tarea | Suponer perfiles interactivos o crear tareas persistentes | ¿Cómo informar solapamiento y finalización fallida? |
| TS08 | advanced | `m01.metadata-links`; `m04.identity`; `m06.professional-practice`; `m07.workspace-builder` | Revisar frontera de seguridad propuesta para automatización | Definir espacio ficticio propio y entradas confiables; rechazar alias, reparse/enlace, exterior a raíz, objetivo inesperado y privilegios innecesarios antes de efectos; limitar y verificar estado/limpieza reales y detenerse explícitamente ante ambigüedad | Afirmar que contención textual de ruta o timeout crea sandbox de seguridad | ¿Qué exigiría diseño de seguridad separado para escritores concurrentes hostiles? |

## Contrato previsto de registro, publicación y revisión

Catálogo independiente `curriculum/interview-catalog.json` y schema independiente `schemas/interview-catalog.schema.json` versión 1.0.0 propuestos para 12B, separados del catálogo/schema congelados de 48 registros. Raíz guideId/profile/locales/schemaVersion y registros ordenados; cada registro id, entryId=`m09.technical-questions`, order, kind=`technical-interview`, format=`open`, difficulty/recommendedSeniority independientes, title/objective/prompt/modelAnswer/commonErrors/followUp/evaluationAnchors localizados, sourceIds publicados ordenados, execution=`local_only`, assessment=`manual`, evidence=`documentary`, verified=false/nativeCredit=false. Campos localizados no vacíos en/pt-BR/es, commonErrors al menos uno y evaluationAnchors cuatro dimensiones rotuladas; inventario exacto ordenado, JSON UTF-8 estricto, rechazar duplicados/no finitos, sin campos extras, subset de schema documentado. Sin evaluador de cadena exacta ni ejecución de respuesta del alumno. Aceptar razonamiento equivalente correcto. Proyección determinista UTF-8 con título, enlaces EN/PT-BR/ES, objetivos/prerrequisitos manifiesto, instrucciones, tres encabezados de senioridad y 24 IDs ordenados con enunciado, respuesta modelo, criterios, errores, profundización, enlaces fuente, límites de evidencia y navegación final; sin HTML bruto, marcadores ocultos, rutas inseguras o enlaces privados. Enlaces en idioma exacto, fuentes publicadas, sin ciclos. Solo un estado del manifiesto podrá cambiar en 12B; sin cambio de schema/versión. Pin `MANIFEST_BLOB` y expectativas curriculares afectadas requieren evolución controlada en publicación; no repinar catálogo/schema antiguos ni alterar proyecciones previas. Reutilizar strict_json, check_node, verificaciones locale/path/grafo/proyección y stdlib mediante adaptadores pequeños revisados cuando corresponda, sin duplicar validador general. Conservar 206 métodos históricos por runner; nuevos métodos justificados por discriminación, sin cuotas. Preferir pasos CI existentes; máximo un paso explícito adicional si necesario. Sin ampliar harness ni dependencia externa.

## Rúbrica humana y matriz de evidencia

Por ítem puntuar cuatro dimensiones 0/1/2: C corrección técnica (tres anclas modelo); J justificación y trade-off (justificar elección y contrastar error); V verificación/límites (evidencia esperada frente a observada independiente adecuada y alcance); S seguridad y comunicación clara (menor privilegio, sin afirmaciones sin respaldo, parada segura). Cada dimensión: 0 ausente/incorrecta, 1 parcial correcta, 2 completa respaldada; 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente. Recomendación críticamente insegura, exposición de credenciales, ejecución arbitraria o fabricación de evidencia nativa reemplaza puntuación por insuficiente. Profundización mide profundidad, no puntuación adicional obligatoria. Informar por ítem y nivel 0–64, sin promesa de contratación/certificación; sin evaluación IA. En 12B especificar cuatro anclas por ítem ligadas a respuesta modelo, error, evidencia y seguridad. Junior explica fundamentos, Mid-level diagnostica y justifica, Senior revisa trade-offs y límites; dificultad independiente.

| Nivel | Registros | Documental/manual | Nuevos slots nativos | Crédito nativo |
|---|---:|---:|---:|---:|
| Junior | 8 | 8 | 0 | 0 |
| Mid-level | 8 | 8 | 0 | 0 |
| Senior | 8 | 8 | 0 | 0 |
| Total | 24 | 24 | 0 | 0 |

Todas las preguntas pueden responderse offline. Cuando sea útil una traza, proporcionar campos ficticios esperados/observados explícitos, distinguir ausencia de vacío, incluir contraste negativo y decisión de repetición; no rotular ejecución real. Evidencia M00–M09 existente puede referenciarse con alcance y límites exactos, sin transferencia. Sin nuevas sondas shell/herramienta ni escenarios. Sin exposición de credenciales/datos reales, admin, instalación, cambios globales, red real, programación persistente, eliminación amplia, ejecución arbitraria de alumno/Markdown/catálogo, simulador o entrevistador IA. Ilustración opcional del alumno solo en espacio local descartable con datos ficticios, intérprete confiable y entradas propias; Git/Python no obligatorios al alumno. Escritor único privado, sin garantía concurrencia hostil o sandbox de seguridad. Conservar límite CMD `ver` y metadato, dos casos ilustrativos PS5.1, programación M05 documental, CI-06.03 limitación aprobada, OBS-07.01/08.01 no bloqueantes, sin crédito WSL/Git Bash/emulador.

## Tareas y gates

- 12A T01–T06: baseline/cierre y contratos; reconciliar inventario exacto; definir 24 IDs/objetivos; anclas modelo/error/profundización; rúbrica/evidencia/plan de validación; solo tres specs y tres roadmaps, un commit feature. Sin publicación curricular ni afirmar CI nuevo.
- 12B T07–T09 autorización separada: elaborar banco/schema canónico y proyecciones; reconciliar solo estado technical-questions y pin/expectativas afectadas; verificar contenido exacto, enlaces fuente, blobs históricos y semántica.
- 12C T10–T12 autorización separada: extender validación reutilizable con controles discriminantes positivos/negativos de ID/orden/cantidad, campos ausentes/extras/duplicados, locale incorrecto, referencia/estado, límites/veto rúbrica, crédito indebido, deriva de proyección, rutas inseguras y ausencia de corrección/ejecución automática; PR Draft candidato y CI real tres runners. Reutilizar 206 métodos históricos por runner, 618 total, 63 pasos, 18 slots M09, 48 llamadas, 18 guardas, seis shell/seis registros hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones; sin afirmar nuevos resultados antes de logs.
- 12D T13–T14 autorización separada: leer gates reales/Codex HEAD exacto y auditoría semántica independiente AC01–22; solo correcciones autorizadas; evitar reejecución redundante.
- 12E T15 autorización separada: squash protegido con guarda y validación real push/main AC23/24; cierre oficial 13/19 solo tras evidencia. Sin release, integración, administración ni implementación Sprint 13.

## Criterios de aceptación

- [ ] AC-12.01 · Cierre anterior y baseline firmado protegido exacto
- [ ] AC-12.02 · Especificación trilingüe, alcance e inventario 24 IDs aprobados
- [ ] AC-12.03 · Exactamente 24 preguntas abiertas distintas, 8/8/8
- [ ] AC-12.04 · Una entrada existente y tres páginas reservadas; nueve secciones de nivel
- [ ] AC-12.05 · Solo transición autorizada de estado; 85/3, 255 archivos, schema 0.2.0
- [ ] AC-12.06 · 252 blobs curriculares previos y 48 evaluaciones intactos
- [ ] AC-12.07 · IDs/orden estables y dificultad/senioridad independientes
- [ ] AC-12.08 · Fuentes publicadas, enlaces de locale exacto, prerrequisitos y sin ciclos
- [ ] AC-12.09 · Schema/catálogo de entrevista independientes estrictos, pins y sin deriva previa
- [ ] AC-12.10 · Paridad semántica real de enunciados, respuestas, errores, rúbrica y profundizaciones
- [ ] AC-12.11 · Páginas deterministas exactas, contenido significativo y navegación
- [ ] AC-12.12 · Enunciados autosuficientes inequívocos y respuestas modelo correctas independientemente
- [ ] AC-12.13 · Errores plausibles y una profundización discriminante por registro
- [ ] AC-12.14 · Anclas humanas C/J/V/S, límites y veto crítico; sin corrección automática
- [ ] AC-12.15 · Razonamiento fundamental Junior y elecciones seguras
- [ ] AC-12.16 · Diagnóstico Mid-level y decisiones prácticas
- [ ] AC-12.17 · Razonamiento Senior de trade-off, evidencia y límites
- [ ] AC-12.18 · 24 registros documentales/manuales, trazas hipotéticas explícitas, cero nuevos slots/crédito nativo
- [ ] AC-12.19 · Clasificaciones nativas/documentales y límites históricos conservados
- [ ] AC-12.20 · Seguridad, privacidad, local-only y ninguna ejecución de respuestas
- [ ] AC-12.21 · Gates históricos y regresiones negativas enfocadas; logs reales exactos tres runners
- [ ] AC-12.22 · Codex HEAD exacto, hilos y auditoría final independiente separada
- [ ] AC-12.23 · Squash autorizado con guarda, main firmada/tree idéntico/padre único/eliminación/protección
- [ ] AC-12.24 · Gates reales push/main y cierre oficial 24/24

## 12B · Implementation candidate

12B materializa 24 registros abiertos 8/8/8, con enunciados, respuestas modelo, errores comunes, profundizaciones y cuatro anclas humanas específicas C/J/V/S localizados completos. Tres páginas reservadas exactas, nueve secciones de nivel y 72 apariciones localizadas; 52 IDs fuente publicados distintos (conceptos canónicos EN inspeccionados, 156 rutas de locale comprobadas). 24 documentales/manuales, cero slots nativos/crédito nuevo. Rúbrica 0/1/2 por dimensión, 0–8, 7–8 satisfactorio/5–6 revisar/0–4 insuficiente y veto crítico. Catálogo/schema independiente 1.0.0; renderer solo lectura reutiliza helpers de ruta confiable/JSON estricto. Manifiesto cambia exactamente un estado; 85/3, 255 archivos, 72 evaluaciones materializadas. 252 blobs curriculares y catálogo/schema/proyecciones previos intactos. Validador previo cambia solo pin manifiesto y recuento 84→85; pruebas curriculares actualizan entrada/recuento y seleccionan simulacro aún previsto para colisión; métodos conservados. Comprobaciones estructurales/subset schema y tokens de código localizados en memoria, sin ejecución Python/CI integral ni auditoría semántica final independiente afirmada; 12C–12E pendientes. Sin PR, merge, release ni Sprint 13.

Catalog `d1d5b1cf76328591801b3fe105acdc059729c21a` · Schema `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` · Renderer `ca7c372c58ef2b67e7f54c0aa268bd36376fecd9` · Manifest `e51a3c2ae548bd2e3ddbfe71d490dc73fa92b3d1`.
