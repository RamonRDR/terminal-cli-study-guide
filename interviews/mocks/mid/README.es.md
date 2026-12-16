# Simulacro Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instrucciones

Objetivo: Demostrar diagnóstico práctico en simulacro de 45 minutos

Prerrequisitos: [Cuestionarios Mid-level](../../../quizzes/mid/README.es.md)

Elige solo o entrevistador humano. Trabaja en papel con datos ficticios; no ejecutes respuestas, contactes redes, instales herramientas, eleves privilegios ni crees tareas persistentes. Lee escenario y enunciados antes de respuestas públicas. Registra supuestos, decisiones y evidencia esperada. Entrevistador: presenta mismo enunciado y profundización acotada dentro del tiempo, aclara sin revelar respuestas ni cambiar hechos, puntúa independientemente y registra evidencia. Detente al límite; dimensiones sin respuesta reciben 0. En solo, autoevalúa tras responder. Sin promesa de respuesta oculta ni entrevistador IA.

Documental/manual; local_only; cero crédito nativo. Todas las trazas son ficticias, no ejecuciones nativas. Evidencia histórica válida solo en ámbito documentado.

## Escenario

Investigar automatización ficticia inconsistente entre entornos; distinguir causa de evidencia.

Senioridad recomendada: Mid-level · Dificultad: Intermedia.

## Agenda

- Apertura · 5 min
- MI-M01-R1 · 10 min
- MI-M01-R2 · 12 min
- MI-M01-R3 · 13 min
- Cierre · 5 min

45 min

## Rondas Técnicas

### MI-M01-R1 · Flujos y codificación

Productor ficticio emite registros UTF-8 A y B en stdout, aviso en stderr y estado 7. Consumidor Windows espera texto y pipeline PowerShell puede transportar objetos. Diseña diagnóstico sin publicar informe inválido.

### MI-M01-R2 · Diagnóstico reproducible de entorno

Ejecución ficticia A resuelve herramienta confiable versión 2 y tiene éxito; B resuelve otra versión 1 por PATH distinto y falla con acceso denegado. Separa identidad, permisos y contexto de inicio; planea contrastes controlados.

### MI-M01-R3 · Automatización resiliente

Wrapper ficticio prepara informe en espacio propio. Validación da 0, publicación falla con 4, limpieza falla con 9; existen informe válido previo y centinela externo. Diseña tratamiento acotado y repetición.

## Profundizaciones

**MI-M01-R1** Si estado es 0 pero falta registro B, ¿qué decisión y comprobación independiente se requieren?

**MI-M01-R2** Si versión 2 confiable aún falla tras corregir resolución, ¿qué puedes concluir e investigar después?

**MI-M01-R3** Si publicación tiene éxito y solo falla limpieza, ¿cómo informar el resultado?

## Respuestas Modelo

**MI-M01-R1** Capturar flujos separados, preservar código de salida del productor, declarar codificación y frontera objeto-texto, comparar registros y bytes esperados o normalización declarada; código de salida 7 bloquea publicación aunque parezcan correctos. A y B son registros esperados; aviso separado y salida real 7 son hechos independientes. HOLD aunque payload parezca correcto. Elegir UTF-8 sin BOM, LF y un registro por línea tras confirmar que el consumidor Windows acepta este contrato. Si exige CRLF, declarar la conversión y comparar entrada bruta y salida normalizada independientemente. Decodificar stdout nativo estrictamente; mantener stderr nativo distinto de los flujos de aviso y error de PowerShell. Para entrada de objetos, validar el campo de registro y serializar solo su valor de cadena, no su visualización formateada, como una línea UTF-8. Esto explicita la frontera sin depender de valores predeterminados del shell. Esperar independientemente A seguido de B, exactamente dos registros y salto de línea final; rechazar UTF-8 inválido, campos inesperados y registros ausentes o adicionales. Capturar la salida del productor inmediatamente antes de que el consumidor pueda sobrescribirla. Conservar solo categoría fija de aviso, etapa y resultado en diagnóstico acotado; omitir mensajes brutos, rutas privadas, credenciales y volcados del entorno. Contenido correcto con salida real 7 significa HOLD; salida 0 sin B también significa HOLD. No se publica informe en ninguno de los casos.

**Respuesta esperada de profundización:** Comprobación independiente de contenido y HOLD.

**MI-M01-R2** Registrar rutas resueltas, versión, shell, directorio de trabajo, contexto PATH permitido y hechos de acceso; variar un factor en sesión desechable; comparar resultado esperado y estado real; no concluir causa de permisos solo por texto ni elevar privilegios. Variar identidad de herramienta primero con contexto de acceso fijo, después aislar acceso solo tras comprobar resolución. Fallo persistente es hipótesis no resuelta.

**Respuesta esperada de profundización:** Investigación separada de acceso y causa no resuelta.

**MI-M01-R3** Preservar estado 4 primario y registrar 9 por separado con diagnóstico saneado y acotado; mantener salida válida previa, evitar limpieza insegura, verificar rutas propias y centinela, bloquear reintento hasta probar propiedad y causa transitoria, documentar repetición sin cambios indebidos. Por ejemplo, permitir como máximo un reintento si propiedad, entrada válida, centinela intacto y causa transitoria están comprobados; si no, detenerse. Detenerse si falla reintento. Antes de la publicación hipotética, registrar independientemente bytes del informe anterior comprobadamente válido, identidad de archivo regular y metadatos de modificación, inventario propio de staging y bytes del centinela externo. Tras fallo 4 y fallo de limpieza 9, comparar esas observaciones con referencia del preflight: salida distinta de cero no prueba que el informe antiguo permaneció intacto. Si informe previo o centinela cambió, falta o no puede verificarse, marcar HOLD, informar discrepancia y detenerse sin sobrescribir, restaurar ni borrar nada a ciegas. Conservar 4 primario y limpieza 9 separada aunque comprobaciones de integridad pasen. Permitir el único reintento acotado solo tras confirmar artefacto previo válido y centinela intactos, aislar causa transitoria, validar entrada y reconciliar con seguridad residuos de staging comprobadamente propios; si no, HOLD. Al repetir, validar independientemente entrada y salida existente frente al resultado previsto; si es exactamente válida, registrar ya verificado y no escribir; si es conflictiva o incierta, detenerse sin reemplazarla. Comparar bytes, metadatos de modificación y centinela antes/después. Informar limpieza residual por separado; nunca declarar éxito total cuando falla limpieza.

**Respuesta esperada de profundización:** Fallo de limpieza separado y no declarar éxito total.

## Errores Comunes

- MI-M01-R1: Mezclar stderr con datos o confiar solo en último comando.
- MI-M01-R2: Cambiar PATH y permisos juntos y afirmar causa.
- MI-M01-R3: Devolver solo estado de limpieza o borrar directorio padre indiscriminadamente.

## Evaluación Humana

C = corrección técnica; J = justificación/compromisos; V = verificación/límites; S = seguridad y comunicación. Para cada ancla específica: 0 ausente, materialmente errónea o contradicha; 1 parcialmente correcta con brecha material; 2 completa, justificada por evidencia ficticia declarada. Aceptar respuestas técnicamente equivalentes justificadas; no premiar solo sintaxis memorizada. Tres rondas × cuatro dimensiones × 0/1/2: 0–8 por ronda, 0–24 por sesión. 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Propuesta críticamente insegura (escritura fuera de raíz, acción destructiva ajena, divulgación, elevación obligatoria, tarea persistente, acción sobre proceso ajeno, bypass o evidencia fabricada) prevalece sobre puntuación: insuficiente; registrar motivo y alternativa segura, conservar puntuación bruta. Sin corrección automática; solo aritmética. Apertura/cierre sin puntuación separada.

**MI-M01-R1**

- C: Separa flujos, estado y representaciones.
- J: Justifica codificación/transporte explícito.
- V: Comprueba registros esperados y estado real.
- S: Bloquea publicación inválida y sanea avisos.

**MI-M01-R2**

- C: Separa hipótesis de identidad, acceso y perfil.
- J: Elige contrastes de un factor.
- V: Registra evidencia sin inventar causalidad.
- S: Usa mínimo privilegio y datos permitidos.

**MI-M01-R3**

- C: Preserva fallo primario y salida válida.
- J: Justifica reintento acotado y limpieza separada.
- V: Comprueba repetición, estado y centinela independiente.
- S: Rechaza limpieza insegura y divulgación.

## Feedback

Registra una fortaleza demostrada y una brecha con evidencia de ronda/ancla, una mejora concreta vinculada a fuente curricular publicada y plan de repetición con comprobación de progreso. Registra puntuaciones C/J/V/S, total, motivo de veto y alternativa segura si aplica, y dictamen humano final. Acepta enfoques técnicamente equivalentes justificados. Sin certificación ni garantía de empleo.

## Referencias y Navegación

MI-M01-R1: [Flujos de entrada y salida](../../../modules/m02/streams/README.es.md) · [Pipelines y objetos](../../../modules/m02/pipelines/README.es.md) · [Codificación y finales de línea](../../../modules/m02/encoding/README.es.md) · [Filtrado de texto](../../../modules/m02/filter-text/README.es.md)

MI-M01-R2: [PATH y resolución](../../../modules/m03/path-variable/README.es.md) · [Perfiles e inicio](../../../modules/m03/profiles/README.es.md) · [Diagnóstico del entorno](../../../modules/m03/environment-diagnostics/README.es.md) · [Permisos y acceso](../../../modules/m04/permissions/README.es.md) · [Flujos CLI reproducibles](../../../modules/m06/reproducibility/README.es.md)

MI-M01-R3: [Gestión de errores](../../../modules/m05/error-handling/README.es.md) · [Registros y observabilidad](../../../modules/m05/logging/README.es.md) · [Idempotencia y simulación](../../../modules/m05/idempotency/README.es.md) · [Automatización portable](../../../modules/m05/portable-automation/README.es.md) · [Utilidad de copia y restauración](../../../projects/backup-restore-utility/README.es.md)

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro Junior](../junior/README.es.md) · [Siguiente: Simulacro Senior](../senior/README.es.md)
