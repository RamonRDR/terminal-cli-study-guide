# Cuestionarios Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evaluar portabilidad, resiliencia y decisiones técnicas

## Prerrequisitos

[Automatización portable](../../modules/m05/portable-automation/README.es.md) · [Prácticas profesionales de CLI](../../modules/m06/professional-practice/README.es.md)

## Instrucciones

Responde antes de consultar las respuestas públicas. Cada acierto vale un punto, si no cero; informa x/12. Elecciones son IDs estables de opción, respuestas Boolean son valores true/false reales y textos coinciden exactamente con una cadena aceptada. No implica ejecución shell, corrección por IA ni certificación profesional.

## Preguntas

### QS01 · Elegir evidencia de identidad del hijo propio y salida confirmada

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Finalización de procesos desechables](../../modules/m04/stop-process/README.es.md)

Hijo Windows propio finito es supervisado por handle retenido. ¿Qué evidencia justifica terminación confirmada?

- A. Nombre de proceso coincidente en listado.
- B. Solicitud de parada devolvió éxito.
- C. Identidad retenida, espera limitada, salida real y limpieza verificada del hijo propio.
- D. PID obsoleto y espera fija.

### QS02 · Interpretar evidencia ficticia de loopback sin afirmar acceso externo

Dificultad: Intermedia · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Diagnóstico básico de red](../../modules/m04/network-diagnostics/README.es.md)

Endpoint ficticio propio vinculado a `127.0.0.1` recibe payload exacto de prueba. ¿Qué se justifica?

- A. Intercambio loopback local registrado tuvo éxito en condiciones declaradas.
- B. Internet es accesible.
- C. Todas reglas de firewall son correctas.
- D. Servicio escucha en toda interfaz.

### QS03 · Separar intención común, transporte del shell y límites de versión

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Automatización portable](../../modules/m05/portable-automation/README.es.md)

Flujo debe producir resultados equivalentes en Bash, Zsh, CMD y PowerShell. ¿Qué diseño es sólido?

- A. Reutilizar comillas y flags POSIX literalmente en todo.
- B. Presuponer aliases PowerShell implementan flags GNU.
- C. Usar resultado de un SO como prueba de todas versiones.
- D. Especificar intención y oráculos comunes, adaptadores por shell y probar versiones y transportes exactos.

### QS04 · Elegir repetición sin escritura, conflicto y dry-run

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Idempotencia y simulación](../../modules/m05/idempotency/README.es.md)

Salida privada ya es exactamente correcta, otro caso tiene salida conflictiva. ¿Qué diseño dry-run/apply es seguro e idempotente?

- A. Siempre reescribir salida existente.
- B. Dry-run no escribe; apply verifica salida previa exacta sin reescribir y rechaza conflictos.
- C. Dry-run crea salida final primero.
- D. Tratar todo destino ocupado como éxito.

### QS05 · Elegir validación JSON/CSV sensible a tipos sin atajos de delimitador

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Datos estructurados en la CLI](../../modules/m06/structured-data/README.es.md)

JSON contiene count numérico 2; CSV contiene coma entre comillas en nombre. ¿Qué validación es defendible?

- A. Usar parsing por formato donde disponible, reglas explícitas de tipos y campos, rechazar registros inválidos; si no, revisar fixtures documentales manualmente.
- B. Tratar JSON `"2"` y `2` como siempre idénticos.
- C. Dividir toda coma CSV y comparar pantallas formateadas.
- D. Usar subcadena como parser JSON general.

### QS06 · Distinguir existencia, disponibilidad, parada y salida confirmada

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Ciclo de aplicación local](../../modules/m06/local-app/README.es.md)

Aplicación propia bajo supervisión emite marcador start y luego stop. ¿Qué establece el resultado del ciclo de vida supervisado completo, y no solo una salida natural finita?

- A. Mensaje stop siempre prueba terminación.
- B. Marcador start solo prueba disponibilidad y salida.
- C. Verificar disponibilidad con comprobación definida, retener identidad del hijo, enviar la solicitud cooperativa de parada a ese mismo hijo, esperar su salida real y verificar limpieza por separado.
- D. Terminar todo proceso con el mismo nombre.

### QS07 · Rechazar corrupción de igual tamaño mediante digest e inventario independientes

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Archivos comprimidos e integridad](../../command-reference/archive-integrity/README.es.md)

Backup privado tiene igual tamaño en bytes que origen pero digest diferente. ¿Qué decisión correcta de integridad?

- A. Aceptar porque tamaño coincide.
- B. Confiar en exit 0 de herramienta hash como igualdad.
- C. Reescribir origen para igualar backup.
- D. Rechazar backup; comparar digest real e inventario con expectativas independientes antes de restaurar.

### QS08 · Elegir staging fail-closed y conservación del resultado previo

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Elección única.

Referencias curriculares: [Pipeline de automatización resiliente](../../projects/resilient-automation-pipeline/README.es.md)

Resultado válido existente debe sobrevivir a fallo inyectado tras staging. ¿Qué política lo conserva?

- A. Truncar resultado existente antes de validar entrada.
- B. Validar entrada, crear etapa privada, verificar independientemente, publicar solo con éxito; en fallo conservar resultado previo y limpiar etapa propia.
- C. Tratar fallo como éxito si existe resultado previo.
- D. Borrar todos directorios de salida para reintentar.

### QS09 · Rechazar transferencia de crédito de etiqueta de runner o prueba ajena verde

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Prácticas profesionales de CLI](../../modules/m06/professional-practice/README.es.md)

Etiqueta verde de runner y prueba ajena aprobada establecen verificación nativa de variante nueva sin ejecutarla.

Elige un valor Boolean: true o false.

### QS10 · Reconocer límites de cobertura ilustrativa PS5.1

Dificultad: Intermedia · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Tareas en primer y segundo plano](../../modules/m04/jobs/README.es.md)

Ilustración M04 de job en background Windows PowerShell 5.1 es solo documental y no gana crédito nativo de práctica de job.

Elige un valor Boolean: true o false.

### QS11 · Indicar token exacto de clasificación del digest desde evidencia suministrada

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto exacto.

Referencias curriculares: [Archivos comprimidos e integridad](../../command-reference/archive-integrity/README.es.md)

Herramienta SHA-256 ficticia sale 0 pero digest observado difiere del esperado independientemente. Tokens de clasificación son MATCH, MISMATCH, MISSING. Introduce solo token mayúsculo exacto aplicable.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

### QS12 · Indicar token exacto de decisión fail-closed en una traza fija

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto exacto.

Referencias curriculares: [Flujos CLI reproducibles](../../modules/m06/reproducibility/README.es.md)

Traza ficticia: esperadas dos entradas exactas, observada entrada extra inesperada antes de mutación. Tokens de decisión son PROCEED, HOLD. Introduce solo token mayúsculo exacto fail-closed.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

## Respuestas

**QS01 · Respuesta:** C.

C establece propiedad y salida real. A no prueba propiedad; B prueba solo solicitud; D arriesga reutilización de PID y no prueba salida. Nunca termines procesos ajenos.

**QS02 · Respuesta:** A.

A limita conclusión a observación local ficticia. B exige evidencia externa; C no se deduce de una conexión; D contradice bind loopback explícito.

**QS03 · Respuesta:** D.

D separa contrato semántico del transporte. A ignora sintaxis; B confunde alias y herramientas externas; C transfiere evidencia sin ejecución. Conserva diferencias GNU/BSD y 5.1/7.

**QS04 · Respuesta:** B.

B conserva estado válido exacto y rechaza ambigüedad. A rompe repetición sin escritura; C viola vista previa; D confunde existencia con corrección. No implica garantía contra concurrencia hostil.

**QS05 · Respuesta:** A.

A distingue schema y transporte sin presuponer herramientas opcionales. C rompe CSV entre comillas; B convierte tipos; D ignora estructura JSON.

**QS06 · Respuesta:** C.

C comprueba cada fase en el mismo hijo retenido: disponibilidad, solicitud cooperativa de parada, salida real y limpieza como evidencia separada. Una salida natural sin solicitud de parada solo muestra conclusión, no el ciclo de vida supervisado completo. B confunde existencia y disponibilidad; A sustituye salida real por texto; D apunta a procesos ajenos.

**QS07 · Respuesta:** D.

D falla cerrado ante divergencia. A pierde cambio de igual tamaño; B confunde cálculo exitoso con igualdad (incluido certutil); C destruye evidencia del origen.

**QS08 · Respuesta:** B.

B protege resultado previo y conserva estado de fallo. A destruye estado pronto; C oculta fallo; D amplía limpieza más allá de propiedad. Se presupone escritor único, no atomicidad hostil.

**QS09 · Respuesta:** false.

Falso: evidencia debe identificar variante exacta ejecutada, entorno y resultado; etiqueta o éxito ajeno no transfiere crédito. Verdadero exagera cobertura.

**QS10 · Respuesta:** true.

Verdadero: excepción aprobada indica lectura sin ejecución en 5.1; usa PowerShell 7 en ese ejemplo práctico bajo condiciones de seguridad. Falso borra excepción explícita.

**QS11 · Respuesta:** `MISMATCH`.

Digest observado existe pero difiere; cálculo exitoso no es igualdad. MATCH exige valores iguales; MISSING exige destino ausente protegido. Son etiquetas de ejercicio, no códigos nativos.

**QS12 · Respuesta:** `HOLD`.

Inventario inesperado invalida precondición; conserva estado y detén para revisión. PROCEED aceptaría cambio no verificado. Token es etiqueta de decisión, no código de salida.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Cuestionarios Mid-level](../mid/README.es.md) · [Siguiente: Retos prácticos](../../challenges/README.es.md)
