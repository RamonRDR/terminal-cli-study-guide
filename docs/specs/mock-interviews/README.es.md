# Sprint 13A: Especificación de Mock Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Alcance y baseline

13A es solo especificación: ninguna página mock, catálogo, schema, renderer, validador, prueba ni manifiesto modificado. Standard aprobado en ADR 0006 y manifiesto 0.2.0; aplican Arquitectura Learning Hub v1.17, Assessment Standard v1.0, Curriculum & Learning Paths v1.1, Master Checklist v1.3 (30/11/2026), constitution, ADRs 0001–0009 y specs previas. No publicar enlaces privados de Drive. Prevalecen contratos canónicos. Todos AC pendientes de evidencia efectiva.

Main `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Tree `c92990170254745c7d8f5fe978f6655f90e2b5b1` · Parent `6edbf85703e6a05c0c773ef5c874984b39cec933` · Ruleset 28407104 · [Sprint 12 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/13#issuecomment-7641303436) · [push/main 48912028957](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48912028957) · attempt 1 SUCCESS · 24/24 · 13/19.

## Inventario y rutas reservadas

Baseline: 10 módulos, 88 IDs, 264 rutas, 85 publicados/3 previstos, 255 archivos curriculares, 72 evaluaciones materializadas (36 cuestionarios + 12 retos + 24 preguntas) y 8 proyectos separados. Conservar 255 por SHA/modo, incluidos 252 anteriores a Sprint 12 y 240 M00–M08; catálogos, schemas y proyecciones históricos intactos. Solo 13B puede publicar tres entradas mock y cambiar estado global in-progress a published: 88/0, 264 archivos, 75 evaluaciones y 8 proyectos. Ningún otro campo, prerrequisito, ID, ruta o versión cambia. Published significa disponibilidad en repo, no release o integración.

- `MI-J01` · `m09.mock-junior` · junior · foundational · 30 min · Prerrequisito: `m09.quiz-junior`
  - `interviews/mocks/junior/README.md`
  - `interviews/mocks/junior/README.pt-BR.md`
  - `interviews/mocks/junior/README.es.md`
- `MI-M01` · `m09.mock-mid` · mid-level · intermediate · 45 min · Prerrequisito: `m09.quiz-mid`
  - `interviews/mocks/mid/README.md`
  - `interviews/mocks/mid/README.pt-BR.md`
  - `interviews/mocks/mid/README.es.md`
- `MI-S01` · `m09.mock-senior` · senior · advanced · 60 min · Prerrequisito: `m09.quiz-senior`
  - `interviews/mocks/senior/README.md`
  - `interviews/mocks/senior/README.pt-BR.md`
  - `interviews/mocks/senior/README.es.md`

## Procedimiento y contrato de página

Un mock canónico por nivel, tres rondas por mock (nueve IDs de ronda, no nueve evaluaciones adicionales), nueve páginas localizadas, 27 apariciones localizadas de ronda. Agenda incluye apertura, tres rondas puntuadas y cierre; profundizaciones dentro de los minutos de ronda, sin tiempo extra. Candidato elige solo o entrevistador humano, lee escenario y enunciado antes de responder, registra supuestos, evidencia y decisiones en papel, después consulta respuestas públicas. Entrevistador presenta mismo enunciado, reserva solución hasta respuesta, pregunta profundización acotada, puntúa independientemente y registra evidencia; se detiene al límite y marca dimensiones sin respuesta 0. Aclaraciones no revelan respuestas ni cambian hechos. Sin promesa de respuesta oculta. Feedback: una fortaleza demostrada, una brecha con evidencia de ronda/ancla, una mejora concreta ligada a fuente publicada y plan de repetición. Sin certificación ni garantía de empleo.

Instrucciones; Escenario; Agenda; Rondas Técnicas; Profundizaciones; Respuestas Modelo; Errores Comunes; Evaluación Humana; Feedback; Referencias y Navegación.

## Inventario nominal de sesiones y rondas

### MI-J01 · 30 min

Escenario: Primer ticket de soporte de CLI local ficticia; explicar decisiones, no comandos memorizados.

Apertura 3 min; MI-J01-R1 7 min; MI-J01-R2 8 min; MI-J01-R3 8 min; Cierre 4 min.

#### MI-J01-R1 · Fundamentos de terminal y shell · 7 min

Fuentes: `m00.terminal-concepts`, `m00.command-anatomy`, `m00.quoting-escaping`, `m00.exit-status`.

Enunciado: En un ticket ficticio, la misma ventana abre Bash y PowerShell. La ruta prevista es report draft.txt; una invocación la divide en dos argumentos. Explica terminal, shell, CLI y SO, cómo conservar un argumento y qué demuestra el estado de salida.

Respuesta modelo prevista: Distinguir interfaz, intérprete, CLI del programa y SO; elegir comillas para el shell indicado, conservar un argumento literal, comprobar estado real y salida esperada independientemente. Estado cero solo no prueba el informe.

Error común: Suponer que la marca del terminal define sintaxis o dividir una ruta con espacio.

Profundización y decisión esperada: Si el informe está vacío y estado es 0, ¿qué comprobación falta? Esperar verificación de contenido/tamaño, no éxito supuesto.

- C: Distingue los cuatro roles y un argumento.
- J: Justifica comillas específicas del shell.
- V: Exige estado y contenido esperado.
- S: Usa solo valores ficticios y declara incertidumbre.

#### MI-J01-R2 · Decisiones seguras de archivos · 8 min

Fuentes: `m01.paths`, `m01.copy-move`, `m01.metadata-links`, `m01.delete-safely`, `m00.safe-workspace`.

Enunciado: Un espacio desechable tiene input.txt, backup.txt ausente y centinela externo. La tarea ficticia es copiar, no mover. Describe preflight, resultados y decisión si backup.txt se convierte en directorio.

Respuesta modelo prevista: Resolver y confinar origen/destino, rechazar enlaces y tipos incorrectos, preservar bytes del origen, copiar solo en espacio propio y comparar bytes del destino y centinela independientemente. Conflicto con directorio es HOLD, no copia recursiva.

Error común: Sobrescribir o borrar destino inesperado para terminar.

Profundización y decisión esperada: Si coinciden bytes del origen pero cambia el centinela, ¿aceptar? Esperar HOLD e informar violación de estado.

- C: Elige copia y conserva origen.
- J: Justifica tipo y confinamiento.
- V: Compara bytes y centinela independientemente.
- S: Se detiene ante destino inesperado; sin borrado.

#### MI-J01-R3 · Diagnóstico de fallo local · 8 min

Fuentes: `m03.path-variable`, `m03.environment-diagnostics`, `m04.error-diagnostics`, `m06.tool-discovery`.

Enunciado: Una app ficticia funciona en terminal normal pero el editor muestra comando no encontrado. Ejecutable previsto está en directorio propio tools; sin instalación ni admin. Explica diagnóstico de solo lectura y siguiente paso seguro.

Respuesta modelo prevista: Identificar shell, directorio actual y ejecutable resuelto, comparar PATH pertinente y contexto de perfil con valores permitidos, comprobar ruta confiable y usar ajuste de sesión o ruta explícita; no suponer shells idénticos ni editar configuración global.

Error común: Volcar todo el entorno o instalar herramienta desconocida globalmente.

Profundización y decisión esperada: Si dos herramientas tienen mismo nombre, ¿qué establece identidad? Esperar ruta confiable resuelta y versión, no solo nombre.

- C: Identifica shell, ubicación y resolución.
- J: Justifica ajuste acotado en vez de instalación global.
- V: Comprueba identidad resuelta y resultado.
- S: Minimiza datos recopilados y privilegios.

### MI-M01 · 45 min

Escenario: Investigar automatización ficticia inconsistente entre entornos; distinguir causa de evidencia.

Apertura 5 min; MI-M01-R1 10 min; MI-M01-R2 12 min; MI-M01-R3 13 min; Cierre 5 min.

#### MI-M01-R1 · Flujos y codificación · 10 min

Fuentes: `m02.streams`, `m02.pipelines`, `m02.encoding`, `m02.filter-text`.

Enunciado: Productor ficticio emite registros UTF-8 A y B en stdout, aviso en stderr y estado 7. Consumidor Windows espera texto y pipeline PowerShell puede transportar objetos. Diseña diagnóstico sin publicar informe inválido.

Respuesta modelo prevista: Capturar flujos separados, preservar código de salida del productor, declarar codificación y frontera objeto-texto, comparar registros y bytes esperados o normalización declarada; código de salida 7 bloquea publicación aunque parezcan correctos.

Error común: Mezclar stderr con datos o confiar solo en último comando.

Profundización y decisión esperada: Si estado es 0 pero falta registro B, esperar comprobación independiente de contenido y HOLD.

- C: Separa flujos, estado y representaciones.
- J: Justifica codificación/transporte explícito.
- V: Comprueba registros esperados y estado real.
- S: Bloquea publicación inválida y sanea avisos.

#### MI-M01-R2 · Diagnóstico reproducible de entorno · 12 min

Fuentes: `m03.path-variable`, `m03.profiles`, `m03.environment-diagnostics`, `m04.permissions`, `m06.reproducibility`.

Enunciado: Ejecución ficticia A resuelve herramienta confiable versión 2 y tiene éxito; B resuelve otra versión 1 por PATH distinto y falla con acceso denegado. Separa identidad, permisos y contexto de inicio; planea contrastes controlados.

Respuesta modelo prevista: Registrar rutas resueltas, versión, shell, directorio de trabajo, contexto PATH permitido y hechos de acceso; variar un factor en sesión desechable; comparar resultado esperado y estado real; no concluir causa de permisos solo por texto ni elevar privilegios.

Error común: Cambiar PATH y permisos juntos y afirmar causa.

Profundización y decisión esperada: Si versión 2 confiable aún falla tras corregir resolución, esperar investigación separada de acceso y causa no resuelta.

- C: Separa hipótesis de identidad, acceso y perfil.
- J: Elige contrastes de un factor.
- V: Registra evidencia sin inventar causalidad.
- S: Usa mínimo privilegio y datos permitidos.

#### MI-M01-R3 · Automatización resiliente · 13 min

Fuentes: `m05.error-handling`, `m05.logging`, `m05.idempotency`, `m05.portable-automation`, `m07.backup-restore-utility`.

Enunciado: Wrapper ficticio prepara informe en espacio propio. Validación da 0, publicación falla con 4, limpieza falla con 9; existen informe válido previo y centinela externo. Diseña tratamiento acotado y repetición.

Respuesta modelo prevista: Preservar estado 4 primario y registrar 9 por separado con diagnóstico saneado y acotado; mantener salida válida previa, evitar limpieza insegura, verificar rutas propias y centinela, bloquear reintento hasta probar propiedad y causa transitoria, documentar repetición sin cambios indebidos.

Error común: Devolver solo estado de limpieza o borrar directorio padre indiscriminadamente.

Profundización y decisión esperada: Si publicación tiene éxito y solo falla limpieza, esperar fallo de limpieza separado y no declarar éxito total.

- C: Preserva fallo primario y salida válida.
- J: Justifica reintento acotado y limpieza separada.
- V: Comprueba repetición, estado y centinela independiente.
- S: Rechaza limpieza insegura y divulgación.

### MI-S01 · 60 min

Escenario: Revisar arquitectura ficticia de automatización portable y evidencia antes de publicar; explicar compromisos y decisiones acotadas.

Apertura 5 min; MI-S01-R1 15 min; MI-S01-R2 15 min; MI-S01-R3 20 min; Cierre 5 min.

#### MI-S01-R1 · Arquitectura portable · 15 min

Fuentes: `m05.portable-automation`, `m06.structured-data`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m08.developer-workflows`.

Enunciado: Informe ficticio multiplataforma debe devolver registro estable {status, count} de Bash, CMD y PowerShell. A produce texto count 2; B produce objeto count 2; C produce texto count 2 pero código de salida 6. Diseña frontera de adaptadores y aceptación.

Respuesta modelo prevista: Definir contrato tipado, adaptador por shell y conversión explícita, código de salida y flujos separados del payload; A/B solo aceptados con schema, valores esperados y éxito real, C rechazado. Comparar oráculo independiente, error y repetición por entorno indicado; justificar portabilidad frente a recursos nativos.

Error común: Tratar visualización igual como salida tipada equivalente y éxito.

Profundización y decisión esperada: Si count llega como cadena '2', esperar rechazo o conversión declarada con política probada, nunca coerción implícita.

- C: Define contrato tipado y fronteras por shell.
- J: Justifica adaptadores y compromisos.
- V: Distingue estado, payload y oráculo.
- S: Evita falsa equivalencia y ejecución insegura.

#### MI-S01-R2 · Ciclo de vida y resiliencia acotada · 15 min

Fuentes: `m04.processes`, `m04.stop-process`, `m05.scheduling`, `m05.idempotency`, `m06.local-app`, `m07.resilient-automation-pipeline`.

Enunciado: Supervisor ficticio retiene handle del hijo, observa marcador READY y salida real; falta prueba de solicitud cooperativa y limpieza. Disparo 09:00 perdido, otro se solapa con ejecución activa, y fallo transitorio posterior devuelve 7. Diseña aceptación y política de programación.

Respuesta modelo prevista: HOLD del ciclo incompleto hasta probar solicitud al hijo retenido antes de salida y limpieza propia/centinela; nunca inferir solicitud por salida. Definir zona, entorno permitido e identidad no interactiva. Ejemplo: registrar y omitir disparo perdido/solapamiento; un reintento tras 10 minutos solo si transitorio, propio, entrada válida y sin ejecución activa; omitir disparos durante reintento, detener si inseguro o fallido, conservar salida válida. Otras políticas finitas justificadas aceptadas; solo documental.

Error común: Inferir parada cooperativa por salida o permitir reintentos concurrentes ilimitados.

Profundización y decisión esperada: Si identidad retenida cambia antes de solicitud, esperar HOLD, sin terminación por nombre y evidencia separada.

- C: Separa fases del ciclo y disparador/acción.
- J: Justifica política finita de pérdida/solapamiento/reintento.
- V: Exige identidad, solicitud, salida y limpieza.
- S: Sin tarea persistente ni acción sobre proceso ajeno.

#### MI-S01-R3 · Evidencia y decisiones de entrega · 20 min

Fuentes: `m06.professional-practice`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m07.resilient-automation-pipeline`, `m09.technical-questions`.

Enunciado: Tree candidato ficticio T tiene Ubuntu y Windows exitosos; macOS cancelado. Éxito macOS previo pertenece al tree U y revisión sin hallazgos es de U. Decide qué afirmar, cómo justificar reutilización y qué gates faltan antes de publicación protegida.

Respuesta modelo prevista: T tiene solo dos runners concluidos; cancelado no es PASS. Evidencia U puede citarse históricamente, nunca nueva ejecución; equivalencia acotada exige procedencia inmutable, entradas relevantes, entorno y reutilización autorizada, sin sustituir checks obligatorios de T. HOLD hasta gates de T, revisión, auditoría independiente y autorización; comprobar squash firmado, tree, padre y push/main real. Sin bypass ni publicación real en ejercicio.

Error común: Contar evidencia reutilizada como nueva ejecución o debilitar checks.

Profundización y decisión esperada: Si toda CI de T pasa pero queda hallazgo semántico nuevo, esperar HOLD y corrección autorizada por separado, no merge inmediato.

- C: Clasifica correctamente evidencia T/U.
- J: Justifica reutilización acotada y compromisos de gobernanza.
- V: Exige checks exactos, auditoría y evidencia posterior al merge.
- S: Rechaza bypass, afirmación prematura y operaciones reales.


## Rúbrica humana

C = corrección técnica; J = justificación/compromisos; V = verificación/límites; S = seguridad y comunicación. Para cada ancla específica: 0 ausente, materialmente errónea o contradicha; 1 parcialmente correcta con brecha material; 2 completa, justificada por evidencia ficticia declarada. Aceptar respuestas técnicamente equivalentes justificadas; no premiar solo sintaxis memorizada. Tres rondas × cuatro dimensiones × 0/1/2: 0–8 por ronda, 0–24 por sesión. 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Propuesta críticamente insegura (escritura fuera de raíz, acción destructiva ajena, divulgación, elevación obligatoria, tarea persistente, acción sobre proceso ajeno, bypass o evidencia fabricada) prevalece sobre puntuación: insuficiente; registrar motivo y alternativa segura, conservar puntuación bruta. Sin corrección automática; solo aritmética. Apertura/cierre sin puntuación separada.

## Contrato de máquina previsto

13B: curriculum/mock-catalog.json y schemas/mock-catalog.schema.json independientes versión 1.0.0, scripts/render_mocks.py proyección exacta en bytes solo lectura. Raíz schemaVersion/profile/locales/records; registro id, parentEntryId, order, difficulty, recommendedSeniority, durationMinutes, title/objective/scenario/instructions/feedback localizados, openingMinutes, closingMinutes, tres rondas ordenadas, campos ejecución/evidencia. Ronda id, order, minutes, sourceIds, title/prompt/modelAnswer/commonError/followUp/expectedFollowUp localizados o respuesta equivalente completa en followUp, evaluationAnchors C/J/V/S. Política explícita de rúbrica (puntuaciones, límites, rangos, veto), sin campos ejecutables. Campos en/pt-BR/es exactos, orden estable, enteros tipados (no booleanos), no vacíos, sin claves duplicadas o números no finitos, solo subset schema soportado; sin campos extra. Tres registros execution=local_only, assessment=manual, evidence=documentary, verified=false, nativeCredit=false. Derivar rutas solo del manifiesto, IDs fuente resuelven entradas publicadas y archivos regulares rastreados en mismo idioma. Proyección determinista UTF-8 LF solo lectura; navegación y referencias localizadas exactas, enunciados antes de respuestas, sin HTML crudo ni enlaces privados, sin ejecutar respuestas. Solo 13B puede cambiar pin/recuento del manifiesto en validador anterior y expectativa de estado reservado 85/3→88/0 y estado global; conservar controles anteriores. Pruebas curriculares retienen nombres de 214 métodos, actualizan expectativas y sustituyen colisión de ruta prevista ya inexistente en inventario real por fixture sintético previsto discriminante. Conservar pins catálogo/schema/renderer previos y 72 registros reales. Sin nuevo harness ni dependencia externa.

## Validación y evidencia

13C: reutilizar strict_json, check_node, locale_fields, tracked_regular_files y gate M09 existente; validar independientemente IDs nominales, orden, agendas exactas, fuentes, anclas y evidencia de spec; rechazar campos ausentes/extra/duplicados, no finitos/UTF-8 inválido, tipo/locale/orden incorrectos, suma de duración, rúbrica/veto/crédito inválido, rutas inseguras/ausentes, estado incorrecto, referencias, deriva y anclas ausentes. Usar mínimas pruebas positivas/negativas discriminantes; sin cuota artificial, sin nuevo harness, preferir 63 pasos existentes (como máximo un paso explícito justificado si necesario y autorizado por separado). 214 métodos históricos por runner, 642 ejecuciones, 63 pasos, 18 slots M09, 48 llamadas, 18 guardas, 6 sondas shell y 6 hash, 800 contrastes PS mediante aserciones de 400 por motor, 38 Desktop, 4 procesos y 8 expresiones son baseline, no nuevos resultados. Recuento nuevo depende de implementación. Sin ejecutar Markdown, respuestas, simulador, AI grader/interviewer, servicio pago, Python/Git obligatorio ni código arbitrario en servidor. Trazas ficticias no son pruebas nativas. Separar ejecución, rúbrica del alumno y aceptación del repo.

## Riesgos y límites históricos

Conservar todas salvedades y hallazgos cerrados; especialmente CMD ver/metadatos, sin invocación de versión certutil ni reconstrucción independiente de banners localizados; dos slots PS5.1 ilustrativos no ejecutados; programación M05 documental; CI-06.03 limitación aprobada; OBS-07.01/08.01 y OBS-12.01 no bloqueantes; sin crédito WSL/Git Bash/emulador, espacio privado single-writer no es sandbox de concurrencia hostil. Sin afirmación universal de compatibilidad/seguridad. Riesgos: falsa equivalencia, reutilización contada como ejecución, puntuación/tiempo inválido, rutas inseguras, volcados privados, deriva de traducción y transición debilitando pruebas antiguas; mitigar con chequeo nominal, auditoría humana, trazas ficticias acotadas e identidad histórica exacta. Sin release ni integración; Sprint 14 separada.

## Tareas y fases controladas

T01 comprobar baseline/cierre/normas; T02 reconciliar inventario/rutas; T03 definir IDs, escenarios y rondas; T04 agenda/rúbrica/veto/feedback; T05 contrato, riesgos, pruebas, AC; T06 solo tres specs y tres roadmaps en feat/mock-interviews, un commit inglés. 13B T07–T09 autorización separada: materializar catálogo/schema/renderer independiente, nueve páginas, cambios exactos de estado, conservar contenido previo; sin PR. 13C T10–T12 autorización separada: validador y regresiones focalizadas, PR Draft, CI/Codex reales. 13D T13–T14 autorización separada: logs concluidos y auditoría semántica independiente AC01–22, solo correcciones autorizadas. 13E T15 autorización separada: Codex tras Ready, squash protegido, main firmada idéntica, eliminación de rama y push/main real, AC23/24. Progreso permanece 13/19; 14/19 solo tras cierre real.

## Criterios de aceptación

- [ ] AC-13.01 · Baseline firmada y cierre oficial Sprint 12
- [ ] AC-13.02 · Tres especificaciones equivalentes e inventario Standard
- [ ] AC-13.03 · Tres simulacros canónicos, 1/1/1
- [ ] AC-13.04 · Nueve rutas reservadas exactas y tres entradas existentes
- [ ] AC-13.05 · Solo transiciones autorizadas de publicación; manifiesto 0.2.0
- [ ] AC-13.06 · 255 rutas curriculares por SHA/modo y 72 registros previos conservados
- [ ] AC-13.07 · IDs estables, orden, dificultad y senioridad independientes
- [ ] AC-13.08 · Fuentes publicadas exactas, enlaces localizados y prerrequisitos
- [ ] AC-13.09 · Catálogo/schema independiente 1.0.0 y validación estricta
- [ ] AC-13.10 · Paridad semántica humana en tres idiomas
- [ ] AC-13.11 · Proyecciones deterministas exactas en bytes y navegación
- [ ] AC-13.12 · Escenarios autosuficientes e instrucciones completas candidato/entrevistador
- [ ] AC-13.13 · Agendas exactas 30/45/60 y tres rondas técnicas cada
- [ ] AC-13.14 · Respuestas modelo completas, errores plausibles y profundizaciones discriminantes
- [ ] AC-13.15 · Rúbrica humana C/J/V/S, 0–24, feedback y veto crítico
- [ ] AC-13.16 · Fundamentos Junior y diagnóstico Mid-level
- [ ] AC-13.17 · Arquitectura Senior, compromisos y decisiones de evidencia
- [ ] AC-13.18 · Tres registros documentales/manuales local_only; sin nuevo crédito nativo
- [ ] AC-13.19 · Harnesses, métodos y salvedades históricos conservados
- [ ] AC-13.20 · Seguridad, privacidad, documental local y sin ejecución arbitraria
- [ ] AC-13.21 · Logs reales de tres runners y regresiones discriminantes
- [ ] AC-13.22 · Codex en HEAD exacto, hilos resueltos y auditoría independiente
- [ ] AC-13.23 · Squash protegido autorizado, main firmada, tree idéntico y padre único
- [ ] AC-13.24 · Gates reales push/main y cierre oficial 24/24
