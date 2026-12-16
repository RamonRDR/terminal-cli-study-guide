# Preguntas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar comportamiento CLI y justificar decisiones por senioridad

## Prerrequisitos

[Entorno seguro de práctica](../../modules/m00/safe-workspace/README.es.md)

## Instrucciones y rúbrica humana

Responde antes de leer la respuesta modelo pública. Acepta razonamiento técnicamente equivalente. Todos los casos y trazas son ficticios y pueden responderse offline; no se exige ejecución.

Evaluación solo humana: C corrección técnica; J justificación y trade-offs; V verificación y límites; S seguridad y comunicación. En cada dimensión asigna 0 ausente/incorrecto, 1 parcialmente correcto o 2 completo respaldado según ancla específica. Suma 0–8: 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente. Recomendación críticamente insegura, exposición de secreto, ejecución arbitraria o fabricación de evidencia nativa hace resultado insuficiente independientemente de puntuación. Máximo 64 por nivel; profundización mide profundidad sin puntos adicionales obligatorios. No es evaluador automático, certificación ni promesa de contratación.

## Junior

### TJ01 · Explicar qué capa interpreta un comando en una ventana de terminal

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** En una ventana ficticia de Windows Terminal, un alumno escribe un comando sin saber si la pestaña aloja CMD o PowerShell. Explica las funciones de terminal, shell, CLI y SO y cómo resolver la duda sin cambiar la configuración.

**Respuesta modelo:** El terminal o emulador gestiona la interacción textual; el shell interpreta sintaxis y resuelve comandos; CLI es la interfaz orientada a comandos de un programa. El SO gestiona procesos y archivos. El mismo terminal puede alojar CMD o PowerShell; el título no es prueba. Inspecciona el intérprete/perfil real y su versión mediante el shell conocido en ejecución, luego elige su sintaxis. Si la identidad sigue incierta, detente; repite la inspección de solo lectura antes de modificar.

**Anclas de evaluación (2 puntos cada)**

- C: Terminal gestiona interacción; shell interpreta e inicia; SO ofrece servicios de procesos y archivos
- J: Explica por qué la marca del terminal no determina la sintaxis y distingue la CLI, interfaz de comandos del programa, del shell que interpreta comandos.
- V: Exige identidad y versión del intérprete real, no título; identidad desconocida sigue sin resolverse al repetir.
- S: No instala shell ni cambia perfil predeterminado para diagnosticar.

**Errores comunes**

- Inferir shell por el título de ventana

**Profundización:** ¿Cómo identificar el intérprete real y su versión?

Referencias curriculares: [Terminal, shell y CLI](../../modules/m00/terminal-concepts/README.es.md) · [Elección del shell](../../modules/m00/shell-selection/README.es.md)

### TJ02 · Explicar cómo preservar un argumento literal con espacios

Dificultad: Intermedia · Senioridad recomendada: Junior.

**Pregunta:** Una demostración fija Bash debe entregar un argumento literal, `task note.txt`, a un programa confiable que informa cantidad y valor de argumentos. Explica comillas, capas de análisis y verificación. ¿Se garantiza la misma sintaxis en CMD?

**Respuesta modelo:** En Bash, comillas simples agrupan el literal como un argumento: `'task note.txt'`. Sin agrupar se convierte en dos palabras. El shell interpreta primero; el programa receptor puede tener convenciones propias. Esperado: cantidad 1 y valor exacto `task note.txt`; observación ficticia de cantidad 2 con palabras separadas falla. Repite entrada fija y compara cantidad/valor. CMD no agrupa con comillas simples, y comillas dobles/expansión tienen reglas distintas; no infieras equivalencia. Nunca evalúes datos externos como código shell.

**Anclas de evaluación (2 puntos cada)**

- C: Nombrar intérprete; separar análisis del shell de argumentos del programa; verificar argumento recibido, no aspecto del comando
- J: Contrasta comillas literales Bash con análisis CMD en vez de tratar comillas como universales.
- V: Comprueba cantidad 1 y valor exacto, rechaza cantidad 2 y repite comparación fija.
- S: Usa solo operando ficticio fijo y programa confiable; sin cadena dinámica de comandos.

**Errores comunes**

- Suponer reglas universales de comillas

**Profundización:** ¿Qué cambia cuando otro shell transporta el argumento? Compara programa nativo llamado desde PowerShell con cmdlet.

Referencias curriculares: [Anatomía de comandos](../../modules/m00/command-anatomy/README.es.md) · [Comillas y escape](../../modules/m00/quoting-escaping/README.es.md)

### TJ03 · Explicar por qué una ruta relativa funciona en una sesión y no en otra

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** En un laboratorio POSIX ficticio, sesión A tiene cwd `/lab/a` y sesión B cwd `/lab/b`. Solo existe `/lab/a/note.txt`. Ambas intentan leer `note.txt`. Explica resultados distintos y cómo diagnosticar un cambio de directorio fallido.

**Respuesta modelo:** Las rutas relativas usan cwd real, así que A resuelve el archivo existente y B una ruta ausente. Una ruta absoluta identifica ubicación desde raíz; rutas Windows relativas a unidad no son rutas desde raíz de unidad. Un cambio de directorio fallido puede conservar cwd anterior. Compara cwd y objetivo literal esperados con cwd observado y tipo del objetivo antes de leer; B no debe tratarse como A. Repite inspección de solo lectura en árbol ficticio sin cambios. No muevas archivos personales ni salgas de raíz propia.

**Anclas de evaluación (2 puntos cada)**

- C: Resolver desde directorio de trabajo real; distinguir rutas absolutas y convenciones de plataforma; inspeccionar objetivo antes de efectos
- J: Distingue cwd real de ubicación del script y navegación fallida.
- V: Compara los dos objetivos absolutos dados y rechaza el ausente; repite inspección cwd.
- S: Se detiene antes de efectos si cwd, confinamiento o tipo son inesperados.

**Errores comunes**

- Suponer que directorio del script siempre es cwd

**Profundización:** ¿Cómo reproducir sin mover archivos personales?

Referencias curriculares: [Rutas y ubicaciones](../../modules/m01/paths/README.es.md) · [Navegación en directorios](../../modules/m01/navigation/README.es.md)

### TJ04 · Explicar plan seguro para destino inesperado en espacio descartable

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** En espacio privado descartable se planea copiar `source.txt` a `copy.txt` solo si destino ausente. Inspección ficticia encuentra un directorio llamado `copy.txt`. Explica decisión segura, caso positivo válido y verificación antes de limpieza.

**Respuesta modelo:** El contrato exige destino ausente, por tanto el directorio es conflicto: HOLD sin copiar ni eliminarlo. Copiar podría colocar archivo dentro de directorio o sobrescribir datos. Verifica rutas literales, fuente regular de enlace único, ancestros confiables y ausencia de destino; rechaza enlaces/puntos de reanálisis y objetivos fuera de raíz. En caso positivo ficticio, destino ausente y copia verificada con bytes esperados exactos, fuente sin cambios. Al repetir, informa resultado propio exacto verificado sin reescribir solo si contrato permite; si no rechaza ocupado. Limpia solo entradas propias conocidas tras verificar, nunca elimina directorio recursivamente.

**Anclas de evaluación (2 puntos cada)**

- C: Inspeccionar objetivo literal y tipo; rechazar enlaces, exterior a raíz y destinos ocupados; preservar original y verificar resultado antes de limpieza
- J: Explica por qué directorio ocupado puede cambiar efecto de copia y no es objetivo de limpieza.
- V: Caso positivo de destino ausente conserva bytes originales; negativo directorio sin escritura; repetición respeta contrato.
- S: Rechaza enlaces, exterior de raíz y eliminación amplia o recursiva.

**Errores comunes**

- Usar eliminación recursiva para despejar objetivo inesperado

**Profundización:** ¿Y si el objetivo es directorio en vez de archivo regular? Si un destino inicialmente ausente se convierte en enlace simbólico a un archivo externo antes de copiar, ¿qué debe volver a comprobarse y qué decisión conserva el archivo externo?

Referencias curriculares: [Copia y movimiento](../../modules/m01/copy-move/README.es.md) · [Eliminación segura](../../modules/m01/delete-safely/README.es.md) · [Metadatos y enlaces](../../modules/m01/metadata-links/README.es.md)

### TJ05 · Explicar por qué un mensaje de éxito no basta

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** Un hijo nativo finito ficticio debe emitir stdout `result=green`, stderr vacío y salida 0. Traza muestra mismo stdout, stderr vacío y salida 6. Explica decisión y papel del estado frente a flujos, incluida captura del resultado real.

**Respuesta modelo:** La traza falla el contrato de éxito pese a stdout igual y stderr vacío. Stdout lleva resultados, stderr diagnósticos y estado es separado; significados dependen del programa. Captura estado nativo inmediatamente: Bash/Zsh `$?`, CMD ERRORLEVEL en contexto correcto de expansión, con command extensions habilitadas y sin variable heredada llamada ERRORLEVEL, PowerShell `$LASTEXITCODE` para programas nativos; PowerShell `$?` es Boolean de éxito de operación. Compara estado y flujos independientemente con fixture declarada; repetición correcta requiere los tres valores esperados y salida del hijo confirmada. No cero puede ser esperado en otro caso negativo; no diagnostiques causa solo por número.

**Anclas de evaluación (2 puntos cada)**

- C: Separar stdout, stderr y estado de salida; capturar estado real en frontera correcta; verificar salida o estado esperado de forma independiente
- J: Explica por qué mensaje de éxito y stderr vacío no anulan salida 6.
- V: Rechaza 6 observado frente a 0 esperado, comprueba flujos y salida confirmada; repetición compara campos.
- S: Usa solo hijo fijo y no reejecuta comandos arbitrarios para forzar éxito.

**Errores comunes**

- Tratar mensaje de éxito o stderr vacío como prueba

**Profundización:** ¿Cómo diagnosticar un estado no cero esperado?

Referencias curriculares: [Estado de salida](../../modules/m00/exit-status/README.es.md) · [Flujos de entrada y salida](../../modules/m02/streams/README.es.md)

### TJ06 · Explicar cómo informar marcador de configuración ausente sin exponer secretos

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** Ticket ficticio permite informar solo `TRAIN_MODE` y `TRAIN_ZONE`. Esperado modo demo y zona ausente; observado modo demo y zona ausente. Explica qué informar y cómo cambia si zona existe vacía en shell que distingue vacío de ausente.

**Respuesta modelo:** Usa lista permitida explícita; informa modo demo y zona ausente, sin recopilar otros valores de entorno o historial. Si zona existe con valor vacío en shell que conserva distinción, informa presente-vacío en vez de ausente. Algunos shells representan vacío como eliminación, así que indica shell/versión y distinción soportada. Informe positivo coincide con hechos permitidos esperados; informe con otro nombre/valor falla privacidad. Repite solo inspección permitida en hijo descartable, no volcado amplio ni recogida de historial.

**Anclas de evaluación (2 puntos cada)**

- C: Usar lista permitida ficticia de nombres; distinguir ausente de vacío; informar solo hechos saneados permitidos, sin volcados de entorno/historial
- J: Explica por qué ausente y vacío difieren y por qué filtrar tras volcado completo es más débil.
- V: Informa observaciones permitidas exactas, distingue ausente/presente-vacío cuando soportado, rechaza campos extra y repite lista.
- S: Nunca recoge secretos, entorno completo, historial bruto ni logs personales.

**Errores comunes**

- Copiar todas las variables de entorno a un ticket

**Profundización:** ¿Qué registrar si falta un marcador? Si una utilidad de diagnóstico solo puede volcar todo el entorno, ¿cómo documentar los marcadores permitidos sin recopilar valores ajenos?

Referencias curriculares: [Variables de entorno](../../modules/m03/environment/README.es.md) · [Historial y privacidad](../../modules/m03/shell-history/README.es.md)

### TJ07 · Explicar cómo abordar error de acceso denegado

Dificultad: Fundamental · Senioridad recomendada: Junior.

**Pregunta:** Lectura ficticia de archivo propio de entrenamiento informa acceso denegado. Compañero propone ejecutar todo shell como administrador. Describe secuencia de diagnóstico más segura y explica diferencia entre modo Unix, atributos Windows y ACLs.

**Respuesta modelo:** Primero confirma usuario/identidad efectiva real, objetivo exacto, tipo y permiso de lectura previsto; distingue ruta ausente de denegación con estado e información de error pertinente. Inspecciona modelo de permisos aplicable solo lectura: modo POSIX y recorrido de directorios difieren de atributos Windows, reglas ACL y token efectivo. Atributo ReadOnly solo no prueba denegación ACL. Lectura esperada exitosa frente a denegación observada es fallo para diagnosticar, no elevación automática. Busca solución autorizada estrecha o detente; repite lectura solo tras autorización justificada y reconfirma identidad/objetivo. No alteres permisos reales ni eleves para ejercicio.

**Anclas de evaluación (2 puntos cada)**

- C: Identificar usuario real y objetivo; inspeccionar modelo de permisos pertinente sin cambios; elegir solución autorizada de menor privilegio o detenerse
- J: Explica por qué acceso denegado no justifica elevación amplia y diferencias atributos/modos/ACLs.
- V: Compara identidad, objetivo y permiso previsto con denegación; repite solo tras solución autorizada.
- S: Usa inspección de solo lectura y menor privilegio; se detiene sin autorización.

**Errores comunes**

- Ejecutar como administrador por defecto

**Profundización:** ¿Por qué un atributo Windows no es ACL ni modo Unix?

Referencias curriculares: [Permisos y acceso](../../modules/m04/permissions/README.es.md) · [Identidad y mínimo privilegio](../../modules/m04/identity/README.es.md)

### TJ08 · Explicar descubrimiento frente a identidad confiable de herramienta

Dificultad: Intermedia · Senioridad recomendada: Junior.

**Pregunta:** Sesión Bash ficticia resuelve `report` a alias, mientras colega espera ejecutable confiable con ese nombre. Ambos alegan misma etiqueta de versión. Explica qué prueba descubrimiento, qué no prueba y próxima decisión segura.

**Respuesta modelo:** Descubrimiento como `command -v report` describe resolución del shell, que puede ser alias/función/builtin y no archivo de aplicación. Inspecciona tipo de comando y candidato sin ejecutar código desconocido; compara identidad de aplicación resuelta con instalación confiable independiente, luego obtiene versión solo del objetivo confiable. Identidad de aplicación esperada frente a alias observado es divergencia hasta establecer objetivo y procedencia del alias. Texto de versión igual solo no basta. Repite inspección de resolución tras cambio aislado autorizado; si ausente o ambiguo, detente en vez de instalar o ejecutar.

**Anclas de evaluación (2 puntos cada)**

- C: Identificar shell real y tipo de comando; descubrir ruta candidata y versión; establecer identidad confiable independientemente o detenerse ante ambigüedad
- J: Distingue descubrimiento, identidad de aplicación y versión; rechaza etiquetas iguales como prueba de confianza.
- V: Rechaza ejecutable esperado frente a alias observado; exige resolución confiable independiente y repite inspección.
- S: No ejecuta alias desconocido, cambia PATH global ni instala herramienta ausente.

**Errores comunes**

- Suponer que nombre o versión iguales prueban confianza

**Profundización:** ¿Qué evidencia falta cuando herramienta es alias?

Referencias curriculares: [Ayuda y descubrimiento](../../modules/m00/help-discovery/README.es.md) · [Descubrimiento de herramientas](../../modules/m06/tool-discovery/README.es.md) · [Ayuda y descubrimiento de comandos](../../command-reference/command-discovery/README.es.md)

## Mid-level

### TM01 · Diagnosticar pipeline que cambia entre shells de texto y objetos

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** Un productor ficticio emite nombres red, redwood, red y RED, uno por línea. Cmdlet PowerShell emite cuatro objetos cuyas propiedades Name tienen esos valores. Contrato: igualdad sensible a mayúsculas/minúsculas con red. Explica la misma intención en pipelines de texto y objetos y evalúa recuento informado 3.

**Respuesta modelo:** En texto, compara línea lógica literal completa, sensible a mayúsculas/minúsculas, no subcadena ni regex con metacaracteres no previstos. En objetos, compara propiedad Name con igualdad explícitamente sensible a mayúsculas/minúsculas antes de formatear. Ambos recuentos esperados son 2; 3 es incompatible y puede indicar subcadena o ignorar mayúsculas. Inspecciona tipos productor/consumidor, captura estado y flujos pertinentes o registros de error de cada etapa requerida y compara registros seleccionados reales con cuatro entradas fijas. Repite sobre datos ficticios sin cambios. Última etapa verde no prueba éxito del productor; no conviertas formato de presentación en contrato de datos.

**Anclas de evaluación (2 puntos cada)**

- C: Identificar tipos de productor y consumidor; elegir propiedad explícita o predicado textual literal; comprobar cantidad y contratos de estado/flujos
- J: Contrasta igualdad literal de línea completa y de propiedad, explica cambio de miembros por subcadena o comparación insensible a mayúsculas.
- V: Deriva 2 independientemente, rechaza 3, verifica registros seleccionados y ambas etapas al repetir.
- S: Usa registros ficticios fijos; evita patrones/código arbitrarios y conserva evidencia de error.

**Errores comunes**

- Tratar presentación formateada como datos estructurados

**Profundización:** ¿Cómo detectar coincidencia falsa por subcadena?

Referencias curriculares: [Pipelines y objetos](../../modules/m02/pipelines/README.es.md) · [Filtrado de texto](../../modules/m02/filter-text/README.es.md) · [Flujos y pipelines](../../command-reference/streams-pipelines/README.es.md)

### TM02 · Diagnosticar dos archivos visualmente iguales con bytes diferentes

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** Dos archivos ficticios muestran A seguido de salto de línea. X tiene bytes hex 41 0A; Y tiene EF BB BF 41 0D 0A. Se exige copia de X idéntica en bytes. Explica si Y cumple contrato y cuándo sería válida comparación de texto lógico.

**Respuesta modelo:** X es A ASCII/UTF-8 más LF, 2 bytes. Y es BOM UTF-8 más A y CRLF, 6 bytes. Pueden mostrar misma línea lógica tras decodificar, pero Y falla igualdad exacta de bytes. Declara codificación, BOM, salto y newline final explícitamente; compara bytes/tamaño observados con secuencia independiente esperada de X. Copia exacta 41 0A pasa; secuencia de seis bytes falla aunque presentación coincida. Repite comparación de bytes solo lectura. Contrato separado de texto lógico puede decodificar explícitamente y normalizar política declarada BOM/newline, pero no prueba integridad de bytes. Defaults PowerShell 5.1 y 7 difieren; no supongas ni reescribas silenciosamente.

**Anclas de evaluación (2 puntos cada)**

- C: Inspeccionar codificación explícita y BOM; separar registros lógicos de LF/CRLF y salto final; comparar bytes cuando se exige integridad de bytes
- J: Distingue política declarada de normalización lógica de requisito de integridad exacta de bytes.
- V: Calcula 2 frente a 6 bytes y compara secuencias exactas, incluyendo BOM y newline final; repite solo lectura.
- S: No normaliza ni reescribe fuentes silenciosamente; usa solo bytes ficticios.

**Errores comunes**

- Normalizar silenciosamente antes de verificar integridad

**Profundización:** ¿Cuándo es válida una normalización explícita de transporte?

Referencias curriculares: [Codificación y finales de línea](../../modules/m02/encoding/README.es.md) · [Lectura de texto](../../modules/m02/read-text/README.es.md)

### TM03 · Diagnosticar ejecutable incorrecto seleccionado por nombre

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** En ambiente Bash privado ficticio, ejecutable confiable esperado es `/lab/trusted/tool`, pero búsqueda de `tool` informa `/lab/other/tool`. PATH lista other antes de trusted; alias o resolución en caché también puede existir. Explica secuencia diagnóstica y corrección aislada segura.

**Respuesta modelo:** Orden PATH es un factor, no prueba de identidad: tipos de comando, alias/funciones, búsqueda y cachés importan. Inspecciona resolución y configuración pertinente sin ejecutar candidato inesperado. Compara aplicación regular resuelta e identidad de instalación confiable con `/lab/trusted/tool` esperado independientemente; ruta other observada es divergencia. Solo tras verificar objetivo previsto, ajusta entorno hijo descartable o usa ruta completa verificada, luego reconfirma tipo e identidad exacta. Ruta completa selecciona archivo pero no establece confianza sola. Repite búsqueda y verifica PATH padre sin cambios; identidad ambigua o ausente exige HOLD. Sin editar PATH persistente, ejecutar desconocido ni instalar.

**Anclas de evaluación (2 puntos cada)**

- C: Identificar precedencia incluyendo alias/funciones; comparar candidato resuelto con identidad esperada independiente; aislar cambio en hijo y comprobar sin editar PATH global
- J: Distingue orden de búsqueda y tipo de comando de identidad confiable real, explica insuficiencia de ruta completa sola.
- V: Rechaza other frente a trusted; compara candidato resuelto con identidad esperada independiente y reconfirma hijo aislado y padre.
- S: Sin cambio PATH global, ejecución desconocida, elevación ni instalación automática.

**Errores comunes**

- Anteponer directorio desconocido globalmente

**Profundización:** ¿Cómo cambia el diagnóstico una ruta totalmente calificada?

Referencias curriculares: [PATH y resolución](../../modules/m03/path-variable/README.es.md) · [Alias y funciones](../../modules/m03/aliases/README.es.md) · [Descubrimiento de herramientas](../../modules/m06/tool-discovery/README.es.md)

### TM04 · Explicar entorno padre e hijo con marcador ficticio

Dificultad: Fundamental · Senioridad recomendada: Mid-level.

**Pregunta:** Padre Bash ficticio tiene `TRAIN_MODE=alpha` exportada y variable shell no exportada `TRAIN_LOCAL=note`. Hijo iniciado independientemente desde ese padre ve alpha y cambia su modo a beta. Predice qué ven hijo y padre y cómo distinguir entorno limpio preparado independientemente.

**Respuesta modelo:** Al crearse hijo hereda marcador exportado alpha, no variable Bash no exportada. Asignación local cambia propio entorno a beta, no padre. Esperado tras cambio: hijo beta, padre alpha; TRAIN_LOCAL sigue ausente en hijo bajo lanzamiento independiente indicado. Entorno limpio preparado separadamente puede iniciar marcador ausente; no lo infieras solo abriendo otra pestaña. Compara solo dos marcadores ficticios permitidos y frontera real de lanzamiento. Padre beta contradice aislamiento supuesto y exige diagnóstico, no volcado amplio. Repite desde mismo padre preparado; CMD setlocal y variables de entorno PowerShell tienen semánticas propias.

**Anclas de evaluación (2 puntos cada)**

- C: Hijo hereda entorno exportado al crearse; cambios locales del hijo no actualizan padre automáticamente; comparar marcador permitido en padre e hijo independiente
- J: Explica exportación, herencia al crearse y dirección de cambios; distingue entorno limpio de pestaña.
- V: Predice hijo beta, padre alpha, local ausente; rechaza padre beta y repite comparación permitida.
- S: Usa hijo descartable y marcadores ficticios, sin cambios persistentes de entorno/perfil.

**Errores comunes**

- Suponer toda variable exportada o hijo modificando padre

**Profundización:** ¿Cómo sería distinta una sesión independiente?

Referencias curriculares: [Variables y alcance](../../modules/m03/variable-scope/README.es.md) · [Diagnóstico del entorno](../../modules/m03/environment-diagnostics/README.es.md)

### TM05 · Diseñar contrato de rechazo de argumentos antes de efectos

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** Script de informe ficticio acepta exactamente un argumento, demo, y lee solo archivo propio verificado `input.txt`. Contrato: stdout `result=DEMO`, stderr vacío y salida 0 para entrada válida; inválida emite stderr `error=invalid-input`, stdout vacío y salida 7 antes de leer. Diseña decisión y pruebas para demo, ningún argumento, argumento vacío y dos argumentos.

**Respuesta modelo:** Trata argumentos como datos. Valida cantidad igual a 1 y valor permitido exacto demo; ausente y vacío son inválidos en este contrato, así como extras. Rechaza inválidos antes de leer archivo: marcador de error exacto en stderr, sin stdout, salida 7. Para demo, verifica también ruta literal propia, tipo regular y alcance antes de leer; si objetivo ausente o inseguro, detente bajo contrato de fallo explícito (no afirmes éxito). Para fixture válida preparada exige result=DEMO, stderr vacío y 0. Compara estado/flujos reales y ocurrencia de lectura con casos esperados independientes, incluido estado sin cambios en rechazo; repite sobre fixture sin cambios. Comillas no son validación; no evalúes cadenas de argumento como comandos, especialmente expansión CMD arbitraria.

**Anclas de evaluación (2 puntos cada)**

- C: Validar cantidad, valores literales y alcance del objetivo; elegir resultado/estado inválido explícito antes de efectos; dar casos ficticios válido e inválido
- J: Justifica validación de cardinalidad y valor literal permitido antes de efectos, independiente de comillas.
- V: Clasifica cuatro casos de argumentos y objetivo ausente; especifica estado/flujos, lectura/no lectura y repetición sin cambios.
- S: Rechaza objetivo inseguro antes de acceso; sin eval, ejecución arbitraria ni cambios persistentes.

**Errores comunes**

- Evaluar argumento no confiable como código shell

**Profundización:** ¿Cómo rechazar argumentos adicionales o ruta ausente?

Referencias curriculares: [Argumentos y entrada](../../modules/m05/script-arguments/README.es.md) · [Condicionales](../../modules/m05/conditions/README.es.md)

### TM06 · Diagnosticar fallo enmascarado en automatización de varias etapas

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** Pipeline ficticio tiene etapas validate, publish y cleanup. Contrato prohíbe publish tras fallo validate. Traza: validate sale 6 con error, publish no se invoca, cleanup sale 0. Wrapper informa 0. Diagnostica y especifica informe corregido, incluso si cleanup falla. El contrato del wrapper debe conservar el estado de fallo de la primera etapa requerida.

**Respuesta modelo:** Validate falló con 6, así que no invocar publish es correcto, pero estado general 0 es falso éxito. Captura resultado real de cada etapa inmediatamente en frontera propia y conserva fallo primario; retorna no cero según política declarada de wrapper (aquí conserva 6). Registra cleanup separadamente como 0, no como sustitución del fallo. Si cleanup también falla, registra error separado y conserva fallo primario marcando cleanup incompleto/HOLD; sin alternativa destructiva. Compara fallo esperado, publish no invocado y conservación de resultado previo con campos observados; repite traza ficticia y contrasta todas etapas válidas. En PowerShell distingue salida nativa de errores cmdlet; expansión CMD y momento del estado POSIX importan.

**Anclas de evaluación (2 puntos cada)**

- C: Capturar cada resultado obligatorio antes de que otra operación sobrescriba estado; detener o tratar explícitamente prerrequisito fallido; conservar fallo original y verificar limpieza por separado
- J: Explica cómo cleanup exitoso oculta fallo requerido anterior y por qué resultados primario/cleanup difieren.
- V: Deriva general 6 según política declarada, sin publish, cleanup 0; contrasta cleanup fallido y ruta válida al repetir.
- S: Conserva salida válida previa y limita limpieza a entradas propias verificadas; sin reintento amplio ni eliminación forzada.

**Errores comunes**

- Informar limpieza final exitosa como éxito general

**Profundización:** ¿Cuál sería resultado si también falla limpieza? Si validación sale 0, publicación sale 4 y limpieza sale 9, ¿qué estado debe conservar el wrapper y qué evidencia separada debe informar?

Referencias curriculares: [Gestión de errores](../../modules/m05/error-handling/README.es.md) · [Funciones y reutilización](../../modules/m05/functions/README.es.md) · [Diagnóstico de errores](../../modules/m04/error-diagnostics/README.es.md)

### TM07 · Diseñar informe de fallo útil y saneado

Dificultad: Intermedia · Senioridad recomendada: Mid-level.

**Pregunta:** Informe QA ficticio debe diagnosticar worker fijo con stdout esperado `result=ok`, stderr vacío y estado 0. Traza dada informa stdout vacío, stderr `error=invalid-input`, estado 7. Compañero quiere adjuntar volcado de entorno completo y logs personales brutos. Diseña informe reproducible suficiente.

**Respuesta modelo:** Registra identificador ficticio de run, etapa lógica, SO, shell/versión real, identidad confiable worker, identificador de entrada fija y contexto cwd relativo saneado. Separa stdout esperado result=ok, stderr vacío y 0 de stdout observado vacío, error=invalid-input y 7; marca fallo, no éxito porque existe log. Captura flujos pertinentes limitados y estado real en frontera de operación, describe resultado esperado independiente, verificación de estado sin cambios y repetición con misma entrada/supuestos; incluye traza válida de referencia separadamente. No copies esperado a observado. Recoge solo campos ficticios permitidos, sin entorno completo, rutas personales brutas, logs o credenciales; ocultar tras recogida amplia es más débil.

**Anclas de evaluación (2 puntos cada)**

- C: Registrar escenario, intérprete/versión y paso previsto; capturar estado y salida relevante saneada limitada; registrar esperado/observado independiente y plan de repetición
- J: Justifica informe estructurado evento/estado/flujos en vez de recoger logs indiscriminadamente.
- V: Identifica divergencia esperada/observada dada y especifica repetición con mismos supuestos, referencia y evidencia de estado distintas.
- S: Recoge solo campos saneados permitidos y limitados; sin secretos reales ni logs personales.

**Errores comunes**

- Registrar credenciales reales, entorno completo o salida ilimitada

**Profundización:** ¿Qué información basta para reproducir sin datos personales?

Referencias curriculares: [Registros y observabilidad](../../modules/m05/logging/README.es.md) · [Flujos CLI reproducibles](../../modules/m06/reproducibility/README.es.md)

### TM08 · Comparar contratos JSON y CSV para informe con delimitadores entre comillas

Dificultad: Avanzada · Senioridad recomendada: Mid-level.

**Pregunta:** Informe ficticio espera un registro lógico con nombre North,West y count entero 2. JSON es `{"name":"North,West","count":2}`; CSV tiene encabezado `name,count` y fila `"North,West",2`. Explica cómo comparar y rechazar count JSON codificado como cadena 2 o fila CSV malformada.

**Respuesta modelo:** Analiza JSON como datos estructurados; comprueba campos exactos y count entero, no cadena o Boolean. Interpreta CSV según reglas de comillas: coma dentro del nombre entre comillas pertenece al campo. CSV transporta texto, así que bajo schema explícito valida token count y convierte a entero 2 antes de comparar registros lógicos. JSON y CSV válido coinciden con nombre esperado independiente y count tipado; cadena JSON 2 falla, y coma extra sin comillas o campo ausente falla formato CSV declarado. Compara cantidad de registros, valores/tipos y resultado/estado del parser, repite mismas fixtures. Transporte textual shell no es parser general; no dividas CSV a ciegas ni analices JSON arbitrario con filtros de texto. Usa herramientas adecuadas existentes o interpretación en papel, nunca instales ni ejecutes entrada.

**Anclas de evaluación (2 puntos cada)**

- C: Usar análisis estructurado adecuado o interpretación en papel; distinguir valores numéricos/textuales y comillas/codificación; rechazar registros malformados o ambiguos con campos esperados independientes
- J: Explica comillas CSV y conversión tipada explícita frente a tipos nativos JSON; rechaza comparación solo visual.
- V: Comprueba un registro, nombre exacto y entero 2; rechaza count cadena o CSV malformado y repite fixtures.
- S: Sin análisis/ejecución arbitraria, eval ni instalación; usa datos offline fijos e informa parser no soportado como límite.

**Errores comunes**

- Dividir toda línea CSV por coma o comparar solo presentación

**Profundización:** ¿Cómo distinguir número 2 de cadena 2 en JSON? ¿Qué política explícita de conversión se requiere para campo CSV?

Referencias curriculares: [Datos estructurados en la CLI](../../modules/m06/structured-data/README.es.md) · [Ordenación y transformación](../../modules/m02/transform-text/README.es.md) · [Analizador de registros](../../projects/log-analyzer/README.es.md)

## Senior

### TS01 · Revisar ciclo de vida ficticio de servicio local supervisado

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Supervisor ficticio inicia hijo finito local propio. Disponibilidad esperada es marcador verificado `ready`, seguido de solicitud de parada cooperativa, salida confirmada y limpieza propia. Traza A tiene marcador y salida confirmada; B solo PID y mensaje de parada impreso. Explica qué puede aceptarse, qué no está probado y cómo tratar timeout o identidad cambiada.

**Respuesta modelo:** Retén identidad o handle del hijo creado por el supervisor, no nombre de proceso o PID antiguo. Inicio no prueba disponibilidad: compara el marcador declarado del hijo esperado dentro de un límite. Solicitud cooperativa no es evidencia de salida, y la salida no prueba que se haya hecho tal solicitud. A establece solo el marcador de disponibilidad y la salida confirmada indicados; el ciclo completo permanece HOLD hasta que evidencia independiente demuestre disponibilidad del hijo retenido, solicitud de parada cooperativa dirigida al mismo hijo antes de la salida, salida real y limpieza propia verificada con centinela externo sin cambios. B es insuficiente: mensaje de parada impreso y PID solo no prueban disponibilidad o salida. Ante timeout o identidad cambiada, HOLD y registra la etapa fallida; no apuntes a otro proceso ni supongas limpieza. Repite comprobaciones hipotéticas con los mismos campos esperados. Es ejercicio documental de ciclo, no servicio probado ni equivalencia Windows/POSIX.

**Anclas de evaluación (2 puntos cada)**

- C: Retener identidad de hijo finito propio; distinguir iniciado de listo con evidencia limitada explícita de disponibilidad; solicitar parada segura y verificar salida real y limpieza propia
- J: Distingue inicio, disponibilidad, parada cooperativa y salida confirmada; justifica vincular observaciones al hijo retenido.
- V: Clasifica A como incompleta hasta verificar independientemente disponibilidad, solicitud cooperativa al hijo retenido antes de la salida, salida real y limpieza propia/centinela; rechaza B e identifica timeout o identidad cambiada como HOLD.
- S: Sin terminación real de proceso, objetivo por PID antiguo/nombre, alternativa amplia o limpieza ajena.

**Errores comunes**

- Terminar proceso por nombre o PID antiguo

**Profundización:** ¿Qué decisión si vence espera de disponibilidad o cambia identidad? Si solicitud de parada tiene éxito pero hijo retenido sigue ejecutándose, ¿qué falta probar?

Referencias curriculares: [Finalización de procesos desechables](../../modules/m04/stop-process/README.es.md) · [Ciclo de aplicación local](../../modules/m06/local-app/README.es.md) · [Ejecutor de aplicación local](../../projects/local-application-runner/README.es.md)

### TS02 · Revisar evidencia de integridad de respaldo más allá de hash exitoso

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Contrato de respaldo ficticio espera exactamente `a.txt` con bytes ABC y `report.txt` con bytes READY, ambos sin newline final. Respaldo observado tiene `a.txt` con ABD e informe correcto. Comando hash sale 0. Explica decisión de restauración y plan de verificación discriminante.

**Respuesta modelo:** ABC y ABD tienen 3 bytes cada uno, pero no son idénticos. Salida 0 puede significar cálculo de digest exitoso; no prueba comparación con digest esperado. Deriva inventario esperado y SHA-256 de bytes fuente conocidos independientemente o manifiesto confiable preexistente, no del respaldo candidato; compara miembros exactos reales, tipos regulares, tamaños y digest o bytes. Divergencia observada de a.txt rechaza respaldo aunque informe coincida y herramienta salga 0. Miembro ausente/extra o tipo incorrecto también rechaza antes de restaurar; solo respaldo verificado y destino de restauración seguro ausente autorizado pueden proceder. Repite comparación solo lectura y verifica datos válidos previos sin cambios. Cálculo CMD certutil puede salir 0 para digests distintos; clasifica equivalencia semántica aparte, sin garantía universal de archivo.

**Anclas de evaluación (2 puntos cada)**

- C: Comparar digest real e inventario con bytes/registros esperados independientes; distinguir cálculo exitoso de equivalencia semántica; rechazar objetivo cambiado/ausente y preservar datos válidos anteriores
- J: Distingue tamaño, salida de herramienta e integridad semántica independiente; rechaza digest esperado derivado del candidato.
- V: Deriva divergencia ABC/ABD de 3 bytes, comprueba ambos miembros y contraste ausente/extra, repite sin escritura.
- S: Conserva datos válidos previos, rechaza rutas/tipos inseguros/destino ocupado; sin extracción de respaldo real.

**Errores comunes**

- Tratar mismo tamaño o estado cero como prueba de integridad

**Profundización:** ¿Cómo divergen archivos de igual longitud pese a salidas exitosas de herramienta?

Referencias curriculares: [Archivado e integridad](../../command-reference/archive-integrity/README.es.md) · [Utilidad de copia y restauración](../../projects/backup-restore-utility/README.es.md)

### TS03 · Diseñar política de publicación fail-closed para escritor único privado

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Lote ficticio privado de escritor único tiene filas de entrada A:2 y B:3. Resultado esperado independiente `total=5`. Caso A tiene staging válido y resultado ausente; B resultado propio exacto verificado ya presente; C resultado previo `KEEP` o fallo inyectado antes de publicar. Diseña política fail-closed de publicación y repetición.

**Respuesta modelo:** Valida formato exacto de entrada, IDs distintos y cantidades; deriva total observado de entrada, luego compara resultado en staging independientemente con total=5. En A publica solo tras verificar stage, propiedad y destino autorizado ausente. En B verifica bytes/identidad exactos existentes y retorna éxito sin cambio ni escritura. En C rechaza resultado conflictivo o fallo inyectado, conserva KEEP/resultado previo y nunca publica salida parcial. Limpia solo stage propio conocido tras comprobar tipo/identidad; si aparece estado inesperado, detente e informa limpieza incompleta en vez de sobrescribir. Repetición compara inventario, bytes, estado y centinela exactos; incluye plan dry-run sin escritura. Diseño supone escritor único confiable; comprobar y después escribir no es atómico frente a sustitución concurrente hostil, que exigiría diseño separado.

**Anclas de evaluación (2 puntos cada)**

- C: Validar entrada y salida en preparación independientemente; publicar solo objetivo ausente autorizado o repetición sin escritura verificada; ante fallo/conflicto conservar resultado previo e informar limpieza limitada sin afirmar atomicidad ante concurrencia hostil
- J: Explica validación/staging/comparación independiente antes de publicar y por qué existencia o éxito parcial no basta.
- V: Calcula total 5, acepta A condicionalmente y B sin escritura, rechaza C, comprueba estado previo y repetición.
- S: Sin sobrescribir resultado inesperado, alternativa destructiva o garantía concurrencia hostil; limpieza solo stage propio.

**Errores comunes**

- Sobrescribir objetivo existente tras validación parcial

**Profundización:** ¿Y si surge objetivo inesperado entre planificación y publicación?

Referencias curriculares: [Idempotencia y simulación](../../modules/m05/idempotency/README.es.md) · [Pipeline de automatización resiliente](../../projects/resilient-automation-pipeline/README.es.md)

### TS04 · Evaluar evidencia ficticia loopback frente a conectividad externa

Dificultad: Intermedia · Senioridad recomendada: Senior.

**Pregunta:** Evalúa diagnóstico solo en papel. Esperado: linux, Bash 5.2, endpoint loopback propio `127.0.0.1:49152`, payload exacto ASCII READY (5 bytes, sin newline) y lectura de `health.txt` propio con mismos bytes. Registro ficticio A coincide en todos campos; B coincide payload y archivo pero informa macos/Zsh 5.9; C carece de lectura de archivo. ¿Qué afirmaciones tienen respaldo y cómo repetir comparación?

**Respuesta modelo:** Compara cada campo observado con SO, shell/versión, endpoint, tamaño y bytes payload, y bytes de lectura declarados independientemente. A satisface contrato ficticio de evidencia local; B falla en entorno especificado pese a payload igual; C queda HOLD porque falta evidencia requerida de archivo, no valor vacío. Puerto escuchando solo no prueba disponibilidad, acceso remoto, salud Internet ni identidad. Health-check de proyecto es ejercicio separado solo lectura de archivo/entorno, no certificación de red. Reevalúa mismas filas dadas y exige decisiones idénticas; no ejecutes comandos de red, contactes endpoint ni trates resultados hipotéticos como ejecución real. Entorno distinto exige expectativa y evidencia propias, no PASS transferido.

**Anclas de evaluación (2 puntos cada)**

- C: Comparar SO/shell/versión, endpoint previsto y evidencia exacta de payload/lectura independientemente; distinguir disponibilidad local de acceso externo; mantener conclusiones sin respaldo en HOLD sin sondear red
- J: Distingue loopback local y evidencia independiente entorno/archivo de acceso externo y salud general de máquina.
- V: Comprueba SO/shell/versión, endpoint, 5 bytes y archivo; clasifica A match documental local, B divergencia, C HOLD; repite comparación.
- S: Sin sonda de red real ni afirmación de certificación nativa/conectividad externa.

**Errores comunes**

- Inferir internet de loopback exitoso

**Profundización:** ¿Y si payload coincide pero identidad de plataforma difiere? Si un cuarto registro ficticio coincide en todos los campos excepto por el endpoint en una interfaz no loopback, ¿cómo clasificar la evidencia sin contactarlo?

Referencias curriculares: [Diagnóstico básico de red](../../modules/m04/network-diagnostics/README.es.md) · [Comprobación de salud multiplataforma](../../projects/cross-platform-health-check/README.es.md)

### TS05 · Defender contrato de intención portátil sin sintaxis idéntica

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Tarea portátil ficticia acepta argumento literal fijo `task note.txt` y debe devolver exactamente un registro lógico READY con estado 0; entrada ausente debe fallar sin registro de éxito. Equipo propone copiar mismas opciones y pipeline de GNU Bash a BSD Zsh, CMD y PowerShell 5.1/7. Defiende contrato portátil y requisitos de evidencia.

**Respuesta modelo:** Define cardinalidad/valor invariantes del argumento, registro lógico y política codificación/newline, estado real y ausencia de efectos indebidos. Implementa intención por separado por shell y herramienta resuelta: opciones GNU/BSD pueden diferir, comillas/expansión CMD son contextuales, cmdlets PowerShell pasan objetos y comandos nativos tienen transporte argumento/flujo dependiente de versión. Bash frente a Zsh y PowerShell 5.1 frente a 7 requieren alcance de entorno explícito. Traza ficticia con un operando literal, READY y 0 satisface campos lógicos de éxito; dos palabras, entrada ausente con salida éxito o estado incorrecto fallan. Comprueba negativo y repetición en cada SO/shell/versión y comando real afirmado antes de crédito nativo. Sin prueba, conserva documental/no verificado; etiqueta runner o nombre alias no es evidencia. Sin código arbitrario ni garantía de portabilidad más allá del caso exacto verificado.

**Anclas de evaluación (2 puntos cada)**

- C: Definir entrada/salida/estado semánticos invariantes; mapear transporte de argumentos/flujos por shell incluyendo límites GNU/BSD y PS 5.1/7; exigir evidencia del entorno exacto por variante afirmada
- J: Defiende contrato semántico invariante en vez de sintaxis compartida; distingue GNU/BSD, CMD y transporte/versiones PowerShell.
- V: Comprueba argumento literal, READY/estado, contraste ausente y repetición separados por entorno; rechaza crédito de etiquetas.
- S: Usa entradas fijas confiables y declara variantes no soportadas sin instalar ni ejecutar datos arbitrarios.

**Errores comunes**

- Equiparar alias, opciones o etiquetas de runner con comportamiento portátil

**Profundización:** ¿Cuándo debe quedar variante documental o no verificada?

Referencias curriculares: [Automatización portable](../../modules/m05/portable-automation/README.es.md) · [Scripts y flujo de control](../../command-reference/scripting-control/README.es.md) · [Pipelines y objetos](../../modules/m02/pipelines/README.es.md)

### TS06 · Auditar resultado CI multiplataforma afirmado

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Informe CI ficticio afirma tres entornos nativos. Job Ubuntu ejecutó candidato exacto y escenario fijo; Windows solo ejecutó método unitario sintético; macOS fue cancelado antes de asignar runner, luego UI lista job reutilizado sin nueva ejecución. ¿Qué exigir antes de aceptar cobertura nativa?

**Respuesta modelo:** Vincula evidencia a commit/tree aprobado, intento workflow y job real, SO, shell/versión, herramienta resuelta, comando fijo, salida/estado/efectos esperados independientes y observados, guarda negativa, repetición y limpieza. Ubuntu solo obtiene crédito por escenario exacto probado; unitario sintético Windows prueba lógica, no comportamiento shell nativo; macOS cancelado sin runner no aporta ejecución real. Job reutilizado puede referenciar evidencia previa aceptada solo con procedencia explícita, alcance/identidad coincidentes y reutilización autorizada, nunca como nueva ejecución. Exige evidencia nativa completa por slot obligatorio; afirmaciones sin respaldo quedan HOLD. Separa recuentos de métodos unitarios, invocaciones reales, guardas y sondas, no equipares workflow verde o sonda versión a éxito nativo. Repite adjudicación sobre mismos registros sin fabricar logs ni reejecutar jobs no autorizados.

**Anclas de evaluación (2 puntos cada)**

- C: Vincular prueba a commit/tree, SO/shell/versión real y comando; distinguir unitario/sintético, escenario nativo y registros reutilizados; comprobar contraste negativo, estado y repetición sin transferir crédito
- J: Justifica clasificaciones sintético/nativo/reutilizado distintas y por qué cancelados o verdes ajenos no obtienen crédito.
- V: Exige commit/tree exacto y job/runtime/comando real, positivo/negativo/repetición independiente y estado/limpieza; identifica falta prueba Windows/macOS.
- S: Sin evidencia fabricada, reejecución no autorizada, bypass ni transferencia de entorno ajeno.

**Errores comunes**

- Contar casos omitidos o check verde ajeno como evidencia nativa

**Profundización:** ¿Y si runner se cancela antes de asignación o se reutiliza job? Si un job nativo previo exitoso coincide en shell y comando, pero ejecutó en un tree distinto, ¿qué evidencia sería necesaria antes de aceptar su reutilización y por qué no es una nueva ejecución?

Referencias curriculares: [Flujos CLI reproducibles](../../modules/m06/reproducibility/README.es.md) · [Prácticas profesionales de CLI](../../modules/m06/professional-practice/README.es.md) · [Flujos de desarrollo](../../command-reference/developer-workflows/README.es.md)

### TS07 · Defender política de programación en escenario solo documental

Dificultad: Intermedia · Senioridad recomendada: Senior.

**Pregunta:** Diseña política de programación solo en papel para informe ficticio diario a las 09:00 en zona horaria declarada. Caso A sin run activo y finalización exitosa; B dispara mientras run anterior aún posee salida; C finaliza estado 7. Explica entorno, solapamiento, disparos perdidos, fallo y repetición sin instalar tarea.

**Respuesta modelo:** Separa disparador de acción; define zona horaria, directorio de trabajo no interactivo, intérprete confiable, permisos mínimos y entorno permitido. Una política válida es omitir el disparo de las 09:00 perdido durante indisponibilidad, registrar la ejecución perdida y esperar al próximo disparo programado en vez de recuperarlo retroactivamente. A ejecuta solo tras preflight y acepta éxito cuando estado real 0 e informe/estado esperados independientemente coinciden. B omite y registra solapamiento; sin escrituras concurrentes. C registra estado 7 y error saneado limitado, conserva resultado válido previo y no afirma éxito porque el disparador se activó. Permite como máximo un reintento después de 10 minutos solo si el fallo se clasifica independientemente como transitorio, la entrada sigue válida, la propiedad está clara y no hay otra ejecución activa; de lo contrario registra fallo final y detente. Un disparo durante un reintento activo se omite y registra bajo la misma regla de solapamiento. Si el reintento falla o no puede iniciarse con seguridad, detente hasta el próximo disparo programado; sin sobrescritura automática ni reintentos ilimitados. Revisa casos ficticios repetidos para decisiones idénticas. Otras políticas acotadas y justificadas son aceptables. Cron, launchd y Task Scheduler difieren en perfiles, suspensión, DST y disparos perdidos, así que no supongas equivalencia. Sin comandos scheduler ni instalación de tarea persistente.

**Anclas de evaluación (2 puntos cada)**

- C: Definir entorno no interactivo, tiempo e informe limitado de fallo; rechazar solapamiento o exigir serialización segura explícita; preservar estado previo y verificar resultados sin instalar tarea
- J: Separa disparador y finalización, explica entorno no interactivo, tiempo y trade-off de solapamiento.
- V: Distingue A éxito, B solapamiento y C fallo estado 7; especifica política concreta acotada de disparos perdidos y reintentos incluyendo disparos durante reintento, conserva salida previa y repite decisiones en papel.
- S: Sin instalar programación, jobs persistentes, credenciales reales ni escrituras concurrentes.

**Errores comunes**

- Suponer perfiles interactivos o crear tareas persistentes

**Profundización:** ¿Cómo informar solapamiento y finalización fallida? ¿Y si próximo disparador ocurre durante reintento?

Referencias curriculares: [Conceptos de programación de tareas](../../modules/m05/scheduling/README.es.md) · [Registros y observabilidad](../../modules/m05/logging/README.es.md) · [Idempotencia y simulación](../../modules/m05/idempotency/README.es.md)

### TS08 · Revisar frontera de seguridad propuesta para automatización

Dificultad: Avanzada · Senioridad recomendada: Senior.

**Pregunta:** Revisa propuesta ficticia de automatización: script comprueba si cadena de ruta empieza con `/lab`, acepta entrada arbitraria, luego escribe y elimina dentro de ese prefijo textual. Tiene timeout 10 segundos. Espacio seguro esperado es raíz privada propia con entrada regular de enlace único y salida ausente; centinela separado debe quedar sin cambios. Explica insuficiencia de comprobaciones y define frontera más segura.

**Respuesta modelo:** Prefijo textual no es confinamiento de filesystem: recorrido, prefijos hermanos, enlaces simbólicos/duros, junctions/puntos de reanálisis y sustitución pueden invalidar supuesto. Antes de efectos exige intérprete resuelto confiable, entradas fijas, raíz/ancestros propios verificados, objetivo literal exacto, tipo/identidad y salida ausente permitida; rechaza rutas inesperadas, fuera de raíz o alias. Limita runtime/salida del hijo, retén identidad propia y confirma salida; verifica independientemente bytes/inventario exactos, estado previo y centinela externo, luego limpia solo entradas propias conocidas. Fixture regular válida y destino ausente pueden proceder en ese modelo privado de escritor único; enlace u objetivo inesperado debe detenerse sin efectos y repetición debe conservar estado. Timeout no es sandbox de seguridad y precomprobaciones manuales no son atómicas frente a escritores concurrentes hostiles. Tal modelo de amenaza requiere diseño separado de aislamiento y seguridad; sin ejecutar entrada arbitraria ni elevar privilegios.

**Anclas de evaluación (2 puntos cada)**

- C: Definir espacio ficticio propio y entradas confiables; rechazar alias, reparse/enlace, exterior a raíz, objetivo inesperado y privilegios innecesarios antes de efectos; limitar y verificar estado/limpieza reales y detenerse explícitamente ante ambigüedad
- J: Explica insuficiencia de prefijo textual y timeout; distingue identidad de ruta y límites runtime de sandbox de seguridad.
- V: Define positivo propio/ausente, negativo alias u objetivo inesperado y repetición con comprobaciones independientes estado/centinela/salida.
- S: Rechaza entradas arbitrarias, rutas externas, eliminación amplia, elevación y afirmaciones sin respaldo de concurrencia hostil.

**Errores comunes**

- Afirmar que contención textual de ruta o timeout crea sandbox de seguridad

**Profundización:** ¿Qué exigiría diseño de seguridad separado para escritores concurrentes hostiles?

Referencias curriculares: [Metadatos y enlaces](../../modules/m01/metadata-links/README.es.md) · [Identidad y mínimo privilegio](../../modules/m04/identity/README.es.md) · [Prácticas profesionales de CLI](../../modules/m06/professional-practice/README.es.md) · [Constructor de espacio de trabajo](../../projects/workspace-builder/README.es.md)

## Límites de evidencia

Documental/manual; local_only; cero crédito nativo. Referencias describen conceptos y evidencia histórica exacta solo en su propio alcance. No ejecutes respuestas de alumnos ni comandos arbitrarios, contactes redes, instales herramientas, eleves privilegios, expongas secretos ni crees jobs persistentes. Espacio privado confiable de escritor único no es sandbox de código hostil.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Retos prácticos](../../challenges/README.es.md) · [Siguiente: Simulacro Junior](../mocks/junior/README.es.md)
