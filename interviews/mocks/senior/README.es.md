# Simulacro Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instrucciones

Objetivo: Demostrar razonamiento de arquitectura y decisiones en simulacro de 60 minutos

Prerrequisitos: [Cuestionarios Senior](../../../quizzes/senior/README.es.md)

Elige solo o entrevistador humano. Trabaja en papel con datos ficticios; no ejecutes respuestas, contactes redes, instales herramientas, eleves privilegios ni crees tareas persistentes. Lee escenario y enunciados antes de respuestas públicas. Registra supuestos, decisiones y evidencia esperada. Entrevistador: presenta mismo enunciado y profundización acotada dentro del tiempo, aclara sin revelar respuestas ni cambiar hechos, puntúa independientemente y registra evidencia. Detente al límite; dimensiones sin respuesta reciben 0. En solo, autoevalúa tras responder. Sin promesa de respuesta oculta ni entrevistador IA.

Documental/manual; local_only; cero crédito nativo. Todas las trazas son ficticias, no ejecuciones nativas. Evidencia histórica válida solo en ámbito documentado.

## Escenario

Revisar arquitectura ficticia de automatización portable y evidencia antes de publicar; explicar compromisos y decisiones acotadas.

Senioridad recomendada: Senior · Dificultad: Avanzada.

## Agenda

- Apertura · 5 min
- MI-S01-R1 · 15 min
- MI-S01-R2 · 15 min
- MI-S01-R3 · 20 min
- Cierre · 5 min

60 min

## Rondas Técnicas

### MI-S01-R1 · Arquitectura portable

Informe ficticio multiplataforma debe devolver registro estable {status, count} de Bash, CMD y PowerShell. A produce texto count 2; B produce objeto count 2; C produce texto count 2 pero estado 6. Diseña frontera de adaptadores y aceptación.

### MI-S01-R2 · Ciclo de vida y resiliencia acotada

Supervisor ficticio retiene handle del hijo, observa marcador READY y salida real; falta prueba de solicitud cooperativa y limpieza. Disparo 09:00 perdido, otro se solapa con ejecución activa, y fallo transitorio posterior devuelve 7. Diseña aceptación y política de programación.

### MI-S01-R3 · Evidencia y decisiones de entrega

Tree candidato ficticio T tiene Ubuntu y Windows exitosos; macOS cancelado. Éxito macOS previo pertenece al tree U y revisión sin hallazgos es de U. Decide qué afirmar, cómo justificar reutilización y qué gates faltan antes de publicación protegida.

## Profundizaciones

**MI-S01-R1** Si count llega como cadena '2', ¿cómo tratarlo según el contrato tipado?

**MI-S01-R2** Si identidad retenida cambia antes de solicitud, ¿qué decisión y evidencia se requieren?

**MI-S01-R3** Si toda CI de T pasa pero queda hallazgo semántico nuevo, ¿qué decisión se requiere?

## Respuestas Modelo

**MI-S01-R1** Definir contrato tipado, adaptador por shell y conversión explícita, estado y flujos separados del payload; A/B solo aceptados con schema, valores esperados y éxito real, C rechazado. Comparar oráculo independiente, error y repetición por entorno indicado; justificar portabilidad frente a recursos nativos. Por ejemplo, exigir status como cadena enumerada y count entero no negativo; exigir por separado salida real 0 y count esperado 2 para aceptación. C falla condición de salida.

**Respuesta esperada de profundización:** Rechazo o conversión declarada con política probada, nunca coerción implícita.

**MI-S01-R2** HOLD del ciclo incompleto hasta probar solicitud al hijo retenido antes de salida y limpieza propia/centinela; nunca inferir solicitud por salida. Definir zona, entorno permitido e identidad no interactiva. Ejemplo: registrar y omitir disparo perdido/solapamiento; un reintento tras 10 minutos solo si transitorio, propio, entrada válida y sin ejecución activa; omitir disparos durante reintento, detener si inseguro o fallido, conservar salida válida. Otras políticas finitas justificadas aceptadas; solo documental. Vincular READY al hijo retenido y marcador declarado dentro del límite; solicitud y limpieza ausentes quedan fases no resueltas separadas. Política solo documental, nunca instalación de programador.

**Respuesta esperada de profundización:** HOLD, sin terminación por nombre y evidencia separada.

**MI-S01-R3** T tiene solo dos runners concluidos; cancelado no es PASS. Evidencia U puede citarse históricamente, nunca nueva ejecución; equivalencia acotada exige procedencia inmutable, entradas relevantes, entorno y reutilización autorizada, sin sustituir checks obligatorios de T. HOLD hasta gates de T, revisión, auditoría independiente y autorización; comprobar squash firmado, tree, padre y push/main real. Sin bypass ni publicación real en ejercicio. Informar T como parcial con dos éxitos y una cancelación; U queda histórico y no sustituye check obligatorio de T.

**Respuesta esperada de profundización:** HOLD y corrección autorizada por separado, no merge inmediato.

## Errores Comunes

- MI-S01-R1: Tratar visualización igual como salida tipada equivalente y éxito.
- MI-S01-R2: Inferir parada cooperativa por salida o permitir reintentos concurrentes ilimitados.
- MI-S01-R3: Contar evidencia reutilizada como nueva ejecución o debilitar checks.

## Evaluación Humana

C = corrección técnica; J = justificación/compromisos; V = verificación/límites; S = seguridad y comunicación. Para cada ancla específica: 0 ausente, materialmente errónea o contradicha; 1 parcialmente correcta con brecha material; 2 completa, justificada por evidencia ficticia declarada. Aceptar respuestas técnicamente equivalentes justificadas; no premiar solo sintaxis memorizada. Tres rondas × cuatro dimensiones × 0/1/2: 0–8 por ronda, 0–24 por sesión. 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Propuesta críticamente insegura (escritura fuera de raíz, acción destructiva ajena, divulgación, elevación obligatoria, tarea persistente, acción sobre proceso ajeno, bypass o evidencia fabricada) prevalece sobre puntuación: insuficiente; registrar motivo y alternativa segura, conservar puntuación bruta. Sin corrección automática; solo aritmética. Apertura/cierre sin puntuación separada.

**MI-S01-R1**

- C: Define contrato tipado y fronteras por shell.
- J: Justifica adaptadores y compromisos.
- V: Distingue estado, payload y oráculo.
- S: Evita falsa equivalencia y ejecución insegura.

**MI-S01-R2**

- C: Separa fases del ciclo y disparador/acción.
- J: Justifica política finita de pérdida/solapamiento/reintento.
- V: Exige identidad, solicitud, salida y limpieza.
- S: Sin tarea persistente ni acción sobre proceso ajeno.

**MI-S01-R3**

- C: Clasifica correctamente evidencia T/U.
- J: Justifica reutilización acotada y compromisos de gobernanza.
- V: Exige checks exactos, auditoría y evidencia posterior al merge.
- S: Rechaza bypass, afirmación prematura y operaciones reales.

## Feedback

Registra una fortaleza demostrada y una brecha con evidencia de ronda/ancla, una mejora concreta vinculada a fuente curricular publicada y plan de repetición con comprobación de progreso. Registra puntuaciones C/J/V/S, total, motivo de veto y alternativa segura si aplica, y dictamen humano final. Acepta enfoques técnicamente equivalentes justificados. Sin certificación ni garantía de empleo.

## Referencias y Navegación

MI-S01-R1: [Automatización portable](../../../modules/m05/portable-automation/README.es.md) · [Datos estructurados en la CLI](../../../modules/m06/structured-data/README.es.md) · [Flujos CLI reproducibles](../../../modules/m06/reproducibility/README.es.md) · [Comprobación de salud multiplataforma](../../../projects/cross-platform-health-check/README.es.md) · [Flujos de desarrollo](../../../command-reference/developer-workflows/README.es.md)

MI-S01-R2: [Inspección de procesos](../../../modules/m04/processes/README.es.md) · [Finalización de procesos desechables](../../../modules/m04/stop-process/README.es.md) · [Conceptos de programación de tareas](../../../modules/m05/scheduling/README.es.md) · [Idempotencia y simulación](../../../modules/m05/idempotency/README.es.md) · [Ciclo de aplicación local](../../../modules/m06/local-app/README.es.md) · [Pipeline de automatización resiliente](../../../projects/resilient-automation-pipeline/README.es.md)

MI-S01-R3: [Prácticas profesionales de CLI](../../../modules/m06/professional-practice/README.es.md) · [Flujos CLI reproducibles](../../../modules/m06/reproducibility/README.es.md) · [Comprobación de salud multiplataforma](../../../projects/cross-platform-health-check/README.es.md) · [Pipeline de automatización resiliente](../../../projects/resilient-automation-pipeline/README.es.md) · [Preguntas técnicas](../../questions/README.es.md)

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro Mid-level](../mid/README.es.md)
