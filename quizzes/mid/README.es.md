# Cuestionarios Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evaluar razonamiento de flujos y diagnóstico

## Prerrequisitos

[Flujo de diagnóstico](../../modules/m04/troubleshooting/README.es.md) · [Estructura de scripts](../../modules/m05/script-basics/README.es.md)

## Instrucciones

Responde antes de consultar las respuestas públicas. Cada acierto vale un punto, si no cero; informa x/12. Elecciones son IDs estables de opción, respuestas Boolean son valores true/false reales y textos coinciden exactamente con una cadena aceptada. No implica ejecución shell, corrección por IA ni certificación profesional.

## Preguntas

### QM01 · Separar stdout, stderr y estado de salida

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Flujos de entrada y salida](../../modules/m02/streams/README.es.md)

Hijo ficticio emite `ready` en stdout, `warning` en stderr y sale 0. ¿Qué concluir?

- A. La línea stderr prueba fallo.
- B. Las tres observaciones son distintas; exit 0 solo no prueba contrato.
- C. Stdout contiene código de salida.
- D. Descarta stderr siempre.

### QM02 · Elegir pipeline de texto u objetos sin presumir equivalencia

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Pipelines y objetos](../../modules/m02/pipelines/README.es.md)

Cmdlet PowerShell emite objetos de archivo. Debes filtrar tamaño numérico antes de formatear. ¿Qué enfoque conserva tipos?

- A. Analizar tabla mostrada con filtro textual.
- B. Tratar todo pipeline como bytes stdin.
- C. Filtrar propiedades antes de formatear; usar adaptador textual separado para herramientas nativas.
- D. Ordenar encabezados formateados en lugar de valores.

### QM03 · Distinguir coincidencias literales, ancladas y sensibles a mayúsculas

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Filtrado de texto](../../modules/m02/filter-text/README.es.md)

En archivo ficticio con líneas `red`, `redwood`, `RED`, elige invocación Bash/GNU grep que coincide solo con la línea minúscula exacta `red`.

- A. `grep -Fx 'red' records.txt`
- B. `grep -F 'red' records.txt`
- C. `grep -Fix 'red' records.txt`
- D. `grep -E '^red' records.txt`

### QM04 · Diagnosticar diferencias de BOM, LF/CRLF y codificación

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Codificación y finales de línea](../../modules/m02/encoding/README.es.md)

Dos archivos muestran `café` igual, pero uno tiene BOM UTF-8 y CRLF, otro sin BOM y LF. ¿Qué diagnóstico se justifica?

- A. Pantalla idéntica prueba bytes idénticos.
- B. CRLF significa que archivo no puede contener UTF-8.
- C. BOM es parte de la palabra visible en todo decodificador.
- D. Inspeccionar bytes por separado del texto lógico decodificado; BOM y saltos pueden cambiar digest.

### QM05 · Diagnosticar precedencia de PATH con evidencia controlada

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [PATH y resolución](../../modules/m03/path-variable/README.es.md)

En hijo desechable, dos fixtures PATH ficticios confiables tienen mismo nombre de comando. ¿Qué experimento demuestra precedencia?

- A. Leer PATH una vez e inferir ejecución.
- B. Modificar PATH permanente del usuario.
- C. Invertir solo orden de fixtures en dos hijos controlados; verificar resolución exacta y salida real distinta.
- D. Ejecutar primer programa desconocido encontrado.

### QM06 · Predecir herencia del hijo y conservación del padre

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Variables y alcance](../../modules/m03/variable-scope/README.es.md)

En Bash, padre exportó `TRAIN_MODE=alpha`; hijo separado cambia a `beta` y sale. ¿Qué conserva el padre?

- A. `beta`, porque hijo escribe de vuelta automáticamente.
- B. `alpha`; hijo heredó copia del entorno.
- C. Variable desaparece del padre.
- D. Ambos valores en una variable.

### QM07 · Distinguir comando ausente, ruta ausente y acceso denegado

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Diagnóstico de errores](../../modules/m04/error-diagnostics/README.es.md)

Tres trazas ficticias muestran búsqueda de comando fallida, ruta de archivo ausente y acceso denegado verificado. ¿Cómo diagnosticar?

- A. Clasificar por separado con evidencia de búsqueda, ruta/tipo y acceso.
- B. Todos significan acceso denegado.
- C. Todos significan comando ausente.
- D. Solo el último estado establece la causa.

### QM08 · Seleccionar contrato de validación de argumentos y fallo explícito

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Elección única.

Referencias curriculares: [Argumentos y entrada](../../modules/m05/script-arguments/README.es.md)

Script finito acepta exactamente un token fijo `demo`. ¿Qué contrato es apropiado?

- A. Usar el primer argumento sin comprobar su valor literal ni si existen argumentos adicionales.
- B. Aceptar cualquier cantidad y siempre salir 0.
- C. Imprimir éxito aunque falle validación.
- D. Validar cantidad y valor literal primero; devolver no cero explícito y diagnóstico al rechazar.

### QM09 · Rechazar equivalencia entre modo Unix, atributo Windows y ACL

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Permisos y acceso](../../modules/m04/permissions/README.es.md)

Bit de modo Unix, atributo read-only de Windows y ACL de Windows son evidencias intercambiables de acceso efectivo.

Elige un valor Boolean: true o false.

### QM10 · Reconocer que un horario documental no es tarea instalada

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Conceptos de programación de tareas](../../modules/m05/scheduling/README.es.md)

Tabla de decisión en papel para tarea recurrente ficticia es evidencia documental, no prueba de instalación de tarea.

Elige un valor Boolean: true o false.

### QM11 · Indicar conteo exacto de un conjunto ficticio fijo

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto exacto.

Referencias curriculares: [Ordenación y transformación](../../modules/m02/transform-text/README.es.md)

Registros ficticios son `beta`, `alpha`, `beta`, `gamma`. Introduce conteo decimal exacto de registros completos `beta` sensibles a mayúsculas, sin espacios.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

### QM12 · Indicar estado exacto de una traza de fallo fija

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto exacto.

Referencias curriculares: [Gestión de errores](../../modules/m05/error-handling/README.es.md)

Función Bash ficticia devuelve 7; llamador guarda inmediatamente `rc=$?`, registra mensaje con éxito y ejecuta `exit "$rc"`. Introduce estado decimal final, sin espacios.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

## Respuestas

**QM01 · Respuesta:** B.

B conserva flujos y estado; compara todos con valores esperados. A trata diagnóstico como estado; C confunde contenido con metadato; D oculta evidencia.

**QM02 · Respuesta:** C.

C conserva propiedades y distingue transporte textual nativo. A pierde estructura fiable; B ignora pipelines de objetos; D compara presentación, no valores numéricos.

**QM03 · Respuesta:** A.

A usa cadena fija y línea completa, sensible a mayúsculas por defecto. B incluye redwood; C incluye RED; D ancla solo inicio, incluyendo redwood. Usa grep confiable y fixture verificado.

**QM04 · Respuesta:** D.

D distingue codificación, transporte y contenido. A ignora bytes distintos; B confunde saltos con codificación; C presupone decodificadores iguales.

**QM05 · Respuesta:** C.

C controla una variable y verifica selección real. A carece de evidencia de invocación; B cambia configuración persistente; D confía en código desconocido. Usa solo fixtures conocidos.

**QM06 · Respuesta:** B.

B refleja aislamiento de proceso. A presupone propagación hijo→padre; C presupone eliminación; D inventa valor combinado. setlocal CMD y ámbito PowerShell no son sintaxis idéntica.

**QM07 · Respuesta:** A.

A distingue causas con evidencia inmediata. B y C fusionan condiciones distintas; D puede usar estado obsoleto o código sin significado causal.

**QM08 · Respuesta:** D.

D separa entrada aceptada y rechazo antes de efectos. A acepta un literal inválido o argumentos adicionales; B oculta entrada inválida; C crea éxito falso. Transporte difiere, especifica intérprete.

**QM09 · Respuesta:** false.

Falso: cada uno representa metadato o política distintos; acceso efectivo exige identidad y contexto. Verdadero los equipara indebidamente.

**QM10 · Respuesta:** true.

Verdadero: horario M05 es solo documental; no se instala tarea persistente. Falso confunde planificación con ejecución.

**QM11 · Respuesta:** `2`.

Dos registros igualan beta. Cuatro es total de líneas y uno es valor distinto beta, no ocurrencias.

**QM12 · Respuesta:** `7`.

rc guardado conserva fallo; registro exitoso no cambia valor guardado. Cero ocultaría fallo original.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Cuestionarios Junior](../junior/README.es.md) · [Siguiente: Cuestionarios Senior](../senior/README.es.md)
