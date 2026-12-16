# Retos prácticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Validar resolución práctica de problemas por senioridad

## Prerrequisitos

[Entorno seguro de práctica](../modules/m00/safe-workspace/README.es.md)

## Instrucciones

Todos los retos son local_only/manuales. Usa solo el shell correspondiente en práctica de referencia nativa prevista; tareas en papel usan trazas explícitamente ficticias. Resultados esperados son oráculos de referencia, no observaciones de ejecución. Rúbrica del alumno no es gate del repositorio. Python y Git opcionales, no prerrequisitos; sin shell servidor, ejecución arbitraria de alumno ni corrección por IA. Soluciones públicas no son secretas.

## Retos

### CJ01 · Leer archivo literal entre comillas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Reto manual.

Referencias curriculares: [Comillas y escape](../modules/m00/quoting-escaping/README.es.md) · [Metadatos y enlaces](../modules/m01/metadata-links/README.es.md) · [Lectura de texto](../modules/m02/read-text/README.es.md)

**Clasificación de evidencia:** Cobertura nativa de referencia prevista en seis entornos; no verificada, cero crédito nativo.

**Fixture:** Laboratorio privado: `task note.txt` regular de enlace único contiene ASCII `violet` más LF (7 bytes); raíces separadas para ausencia y directorio; centinela externo `KEEP`.

**Tarea:** Verifica propiedad, tipo, identidad, padres y cwd. Lee nombre literal exacto; rechaza ausencia y tipo incorrecto antes de leer; repite sin mutación.

**Seguridad y alcance:** Usa laboratorio nuevo privado vacío de escritor único y cuenta/sesión dedicada no elevada sin secretos reales. Sigue prerrequisitos de workspace seguro y entorno desechable; verifica cwd absoluto, cada padre, propiedad, tipo regular, identidad, número de enlaces, confinamiento y herramientas confiables antes y después de cada acción. Rechaza entradas inesperadas, sustituciones, symlinks, alias hard-link, junctions y reparse points. Crea solo fixtures ficticios indicados sin sobrescribir; conserva centinela ficticio externo independiente, nunca lo modifiques. Usa comandos/scripts fijos revisados, sin entrada arbitraria ni ejecución Markdown; limita tiempo (10 s por operación fija) y salida capturada (64 KiB). Retén identidad del hijo propio y confirma salida; detén si precondiciones o limpieza fallan. Elimina solo artefactos propios conocidos individualmente y directorios propios vacíos tras recomprobar; sin limpieza recursiva/comodines. Sin admin, instalaciones, credenciales reales, red, tareas persistentes ni cambios globales. Si condiciones seguras o herramienta/política no disponibles, solo razonamiento documental etiquetado no verificado. Sin afirmar atomicidad ante concurrencia hostil/sandbox; excluye atime/cache runtime de comparación de repetición. Registra SO/shell/versión exactos, comandos, flujos/estado reales, esperado vs real, centinela y limpieza, ocultando datos privados.

**Solución de referencia:** Tras preflight común, Bash/Zsh `cat 'task note.txt'`, CMD `type "task note.txt"`, PowerShell 5.1/7 `Get-Content -LiteralPath 'task note.txt'`. Compara una línea lógica con `violet` conocido independientemente y verifica bytes por separado. Captura `$?` POSIX, ERRORLEVEL inmediato CMD (tras set "ERRORLEVEL=", con command extensions habilitadas), `$?` de cmdlet PowerShell (no `$LASTEXITCODE`). Detén antes de invocar si falta destino o tipo incorrecto; sin comodín. Solo herramientas verificadas.

**Evidencia positiva:** Una línea lógica exacta `violet`, estado nativo 0 o cmdlet exitoso con una cadena; bytes, inventario y centinela intactos por comparación independiente.

**Contrastes negativos:** Ausencia y tipo incorrecto rechazados por separado antes de leer, cero invocaciones, estado intacto. Rechazo protegido no es evidencia de salida nativa.

**Evidencia de repetición:** Repite positivo: misma línea/estado, bytes/tipo/identidad/inventario intactos; atime excluido; verifica centinela y limpieza propia.

**Entregables:** Dos observaciones válidas, dos razones de rechazo, comandos/estado reales o explícitamente documentales, bytes/inventario independientes y registro de limpieza.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CJ02 · Mapear y verificar un espacio pequeño

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Reto manual.

Referencias curriculares: [Rutas y ubicaciones](../modules/m01/paths/README.es.md) · [Navegación en directorios](../modules/m01/navigation/README.es.md) · [Organización del workspace](../modules/m06/workspace-layout/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Árbol POSIX en papel: raíz propia `/lab/work`, cwd `/lab/work/data`, hijos `data` y `notes`, hermano ajeno `/lab/other`; sin enlaces por supuesto.

**Tarea:** Resuelve `../notes` y `../../other`; explica confinamiento e inspección de ubicación sin acceder a rutas reales.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Primera ruta va a `/lab/work/notes`; segunda a `/lab/other`. Compara con árbol dibujado; prefijo no basta. En laboratorio real `pwd`, CMD `cd`, PowerShell `Get-Location` muestran cwd, no propiedad; verifica componentes. Aquí solo papel.

**Evidencia positiva:** Oráculo independiente de pasos padres: `/lab/work/notes` está dentro, elegible para inspección, no permiso general de escritura.

**Contrastes negativos:** Rechaza `/lab/other` y destino ambiguo o enlace sin más evidencia; sin operación real.

**Evidencia de repetición:** Recalcula ambos desde árbol en papel intacto; mismas decisiones, cero escrituras.

**Entregables:** Árbol anotado, dos rutas, pasos padres independientes, decisión de alcance y límites de ubicación por shell.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CJ03 · Contar registros exactos, no subcadenas

Dificultad: Intermedia · Seniority recomendado: Junior · Formato: Reto manual.

Referencias curriculares: [Filtrado de texto](../modules/m02/filter-text/README.es.md) · [Ordenación y transformación](../modules/m02/transform-text/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Filas en papel `red`, `redwood`, `red`, `RED`; línea lógica completa exacta y sensible a mayúsculas.

**Tarea:** Marca cada fila y compara conteo exacto con subcadena y políticas insensibles a mayúsculas. No ejecutes comandos.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Filas 1 y 3 coinciden. Alternativas conceptuales: GNU/BSD grep `-Fx`, CMD FINDSTR `/l /x` (sensible por defecto), PowerShell `-ceq` en cadenas. Subcadena sensible incluye fila 2; subcadena insensible incluye todas. Solo papel.

**Evidencia positiva:** Tabla de verdad independiente true,false,true,false da 2.

**Contrastes negativos:** Rechaza 3 o 4 como políticas incorrectas; exacto insensible también da 3. Contrastes semánticos, no fallos de herramienta.

**Evidencia de repetición:** Repite mismas filas; mismas coincidencias y conteo 2, entrada intacta.

**Entregables:** Tabla de verdad, total, explicaciones negativas y ruta conceptual de shell, etiquetado documental.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CJ04 · Diseñar diagnóstico sin exposición

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Reto manual.

Referencias curriculares: [Variables de entorno](../modules/m03/environment/README.es.md) · [Historial y privacidad](../modules/m03/shell-history/README.es.md) · [Identidad y mínimo privilegio](../modules/m04/identity/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Tabla de hijo ficticio: `TRAIN_MODE=demo`, `TRAIN_ZONE` ausente, prohibido `TRAIN_PRIVATE=FORBIDDEN`; nunca inspecciones entorno o historial real.

**Tarea:** Diseña informe de dos filas, rechaza volcado amplio y contaminación. Conserva padre.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Usa solo campos ficticios permitidos en orden: `TRAIN_MODE=demo`, `TRAIN_ZONE=ABSENT`. Compara independientemente con lista y rechaza nombre extra o valor prohibido. Hijo puede heredar secretos; no-profile no sanea. Sin volcado real.

**Evidencia positiva:** Exactamente dos filas aprobadas; ni nombre ni valor prohibido en informe del alumno.

**Contrastes negativos:** Rechaza fila extra, volcado amplio y valor contaminado aun con dos filas correctas; sin mutación padre/historial.

**Evidencia de repetición:** Reconstruye desde tabla ficticia idéntica; informe idéntico, sin cambio real de estado.

**Entregables:** Informe saneado, comparación independiente de lista, razones de rechazo y límite de privacidad; sin dato prohibido en entrega.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CM01 · Comprobar contrato de resultado de hijo finito

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Reto manual.

Referencias curriculares: [Flujos de entrada y salida](../modules/m02/streams/README.es.md) · [Argumentos y entrada](../modules/m05/script-arguments/README.es.md) · [Gestión de errores](../modules/m05/error-handling/README.es.md)

**Clasificación de evidencia:** Cobertura nativa de referencia prevista en seis entornos; no verificada, cero crédito nativo.

**Fixture:** Raíz privada; un script fijo del shell elegido, args ASCII literales `green` y `bad`; green stdout `result=green` exit 0; bad stderr `error=bad` exit 6; flujos opuestos vacíos; centinela `KEEP`.

**Tarea:** Crea script finito revisado con un argumento aceptado, invoca solo dos tokens fijos mediante hijo propio foreground verificado, captura flujos/estado separados y salida real; repite green.

**Seguridad y alcance:** Usa laboratorio nuevo privado vacío de escritor único y cuenta/sesión dedicada no elevada sin secretos reales. Sigue prerrequisitos de workspace seguro y entorno desechable; verifica cwd absoluto, cada padre, propiedad, tipo regular, identidad, número de enlaces, confinamiento y herramientas confiables antes y después de cada acción. Rechaza entradas inesperadas, sustituciones, symlinks, alias hard-link, junctions y reparse points. Crea solo fixtures ficticios indicados sin sobrescribir; conserva centinela ficticio externo independiente, nunca lo modifiques. Usa comandos/scripts fijos revisados, sin entrada arbitraria ni ejecución Markdown; limita tiempo (10 s por operación fija) y salida capturada (64 KiB). Retén identidad del hijo propio y confirma salida; detén si precondiciones o limpieza fallan. Elimina solo artefactos propios conocidos individualmente y directorios propios vacíos tras recomprobar; sin limpieza recursiva/comodines. Sin admin, instalaciones, credenciales reales, red, tareas persistentes ni cambios globales. Si condiciones seguras o herramienta/política no disponibles, solo razonamiento documental etiquetado no verificado. Sin afirmar atomicidad ante concurrencia hostil/sandbox; excluye atime/cache runtime de comparación de repetición. Registra SO/shell/versión exactos, comandos, flujos/estado reales, esperado vs real, centinela y limpieza, ocultando datos privados.

**Solución de referencia:** Referencia: Bash/Zsh prueba cantidad y literal `green`, printf en stdout o stderr (`>&2`), `exit 0` o `exit 6`. Batch CMD con DisableDelayedExpansion y comprobaciones literales fijas de primer y segundo args, echo resultado o `>&2 echo error=bad`, `exit /b 0` o `exit /b 6` (solo llamadas fijas de token único, no entrada arbitraria). PowerShell 5.1/7 usa `param([string]$Mode)`, `$args.Count -eq 0 -and $Mode -ceq 'green'`, `[Console]::Out.WriteLine('result=green')` o `[Console]::Error.WriteLine('error=bad')`, exit explícito. Ejecuta intérprete verificado en hijo foreground separado (CMD `/d /c`, PowerShell `-NoProfile -File`, inicio POSIX controlado); captura `$?`/ERRORLEVEL/`$LASTEXITCODE` inmediatos respectivamente, limpiando antes cualquier variable ERRORLEVEL heredada de CMD con set "ERRORLEVEL=" y manteniendo command extensions habilitadas; espera salida real. Nunca cambies política de ejecución. Usa contrato independiente y destinos propios de salida; sin interpolación arbitraria.

**Evidencia positiva:** Green: línea stdout lógica exacta, stderr vacío, exit 0 dentro del límite y script/centinela intactos, comparados con triple esperada independiente.

**Contrastes negativos:** Bad: línea stderr exacta, stdout vacío, exit real 6. Rechaza éxito falso, flujo incorrecto, timeout o hijo restante; nunca apuntes a procesos ajenos.

**Evidencia de repetición:** Repite green en nuevo hijo finito, triple idéntica, script intacto, sin hijo restante; verifica centinela y limpieza propia.

**Entregables:** Script revisado, tres transcripciones reales o explícitamente documentales, comparaciones independientes de triples, evidencia de salida real si ejecutado, registro script/centinela/limpieza.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CM02 · Diagnosticar resolución ambigua de herramienta

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Reto manual.

Referencias curriculares: [PATH y resolución](../modules/m03/path-variable/README.es.md) · [Descubrimiento de herramientas](../modules/m06/tool-discovery/README.es.md) · [Flujo de diagnóstico](../modules/m04/troubleshooting/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** PATH de hijo ficticio: A luego B, mismo nombre; identidad confiable independiente B, A no verificado; contraste B ausente o identidad ambigua.

**Tarea:** Registra antes/después de resolución hipotética solo en hijo, rechaza candidatos no confiables/ambiguos/ausentes sin ejecutar o editar PATH real.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Búsqueda inicial puede elegir A; rechaza. En hijo ficticio aislado restringe a B, verifica identidad exacta única con oráculo B antes de acción futura. `command -v`, CMD `where`, PowerShell `Get-Command` difieren en reglas y tipos; primera salida o alias no basta.

**Evidencia positiva:** Solo B único verificado independientemente es elegible para acción futura; compara con identidad dada.

**Contrastes negativos:** A seleccionado, B ausente o identidad ambigua es HOLD, cero ejecución; sin cambios en padre.

**Evidencia de repetición:** Repite tabla ficticia igual; mismas decisiones y padre intacto.

**Entregables:** Orden de candidatos, comparación confiable, decisión antes/después, razones negativas y etiqueta documental.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CM03 · Conciliar representaciones de registros estructurados

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Reto manual.

Referencias curriculares: [Codificación y finales de línea](../modules/m02/encoding/README.es.md) · [Datos estructurados en la CLI](../modules/m06/structured-data/README.es.md) · [Pipelines y objetos](../modules/m02/pipelines/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** JSON en papel `{"name":"Ada, Jr","count":2}`; cabecera CSV `name,count`, fila `"Ada, Jr",2` con CRLF; contrastes count JSON cadena, ausente y campo CSV extra.

**Tarea:** Concilia tipos explícitos, coma entre comillas y transporte de salto; rechaza campos inválidos/ausentes sin instalar o invocar parsers.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Número JSON 2 difiere de cadena `"2"`; nombre CSV es un campo entre comillas y count empieza como texto `2`, convierte solo bajo regla decimal explícita. Tupla esperada: cadena `Ada, Jr` y entero 2. Transporte CRLF/LF no implica campos lógicos distintos. Parser por formato si disponible, nunca dividir toda coma ni usar grep como parser JSON; solo papel.

**Evidencia positiva:** Tupla independiente de dos campos, nombre cadena `Ada, Jr`, count entero 2.

**Contrastes negativos:** Rechaza count JSON cadena, ausente, campo extra y split ingenuo; sin tupla aceptada en esas entradas.

**Evidencia de repetición:** Remapea fixtures intactos, tupla y decisiones idénticas, cero invocaciones.

**Entregables:** Tabla campo/tipo, tupla esperada independiente, casos negativos y explicación de transporte.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CM04 · Planificar política de fallo de horario no persistente

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Reto manual.

Referencias curriculares: [Conceptos de programación de tareas](../modules/m05/scheduling/README.es.md) · [Registros y observabilidad](../modules/m05/logging/README.es.md) · [Condicionales](../modules/m05/conditions/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Horario en papel: 09:00 sin ejecución activa; 09:05 solapamiento; 09:10 anterior termina con 7. Cuenta ficticia, sin tarea instalada.

**Tarea:** Construye tabla inicio/solapamiento/fallo con entorno y registro explícitos, sin acción persistente.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** 09:00 iniciar solo con preflight aprobado; 09:05 omitir/registrar solapamiento; 09:10 registrar fallo saneado y conservar 7. Especifica cwd, intérprete y entorno ficticio mínimo, no profile/PATH interactivo heredado. cron, launchd y Task Scheduler difieren; solo conceptos.

**Evidencia positiva:** Oráculo independiente de estados dados: START-if-verified, SKIP-overlap, FAIL-7.

**Contrastes negativos:** Rechaza escritura concurrente, 0 ocultado, entorno interactivo supuesto e instalación.

**Evidencia de repetición:** Repite tres filas; mismas decisiones, sin tareas persistentes o configuraciones cambiadas.

**Entregables:** Tabla de tres filas, evento/estado, entorno explícito y límite documental.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CS01 · Detectar divergencia de integridad de igual tamaño

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Reto manual.

Referencias curriculares: [Archivado e integridad](../command-reference/archive-integrity/README.es.md) · [Utilidad de copia y restauración](../projects/backup-restore-utility/README.es.md)

**Clasificación de evidencia:** Cobertura nativa de referencia prevista en seis entornos; no verificada, cero crédito nativo.

**Fixture:** Archivos privados regulares enlace único `good.txt`=`cat`, `changed.txt`=`car`, ASCII 3 bytes cada sin salto; `missing.txt` ausente; centinela `KEEP`. SHA-256 esperado de cat: `77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e`.

**Tarea:** Verifica inventario/tipo/bytes, resuelve herramienta confiable, calcula digest real de ambos existentes; compara valor esperado independiente; protege ausencia antes de invocar; repite good.

**Seguridad y alcance:** Usa laboratorio nuevo privado vacío de escritor único y cuenta/sesión dedicada no elevada sin secretos reales. Sigue prerrequisitos de workspace seguro y entorno desechable; verifica cwd absoluto, cada padre, propiedad, tipo regular, identidad, número de enlaces, confinamiento y herramientas confiables antes y después de cada acción. Rechaza entradas inesperadas, sustituciones, symlinks, alias hard-link, junctions y reparse points. Crea solo fixtures ficticios indicados sin sobrescribir; conserva centinela ficticio externo independiente, nunca lo modifiques. Usa comandos/scripts fijos revisados, sin entrada arbitraria ni ejecución Markdown; limita tiempo (10 s por operación fija) y salida capturada (64 KiB). Retén identidad del hijo propio y confirma salida; detén si precondiciones o limpieza fallan. Elimina solo artefactos propios conocidos individualmente y directorios propios vacíos tras recomprobar; sin limpieza recursiva/comodines. Sin admin, instalaciones, credenciales reales, red, tareas persistentes ni cambios globales. Si condiciones seguras o herramienta/política no disponibles, solo razonamiento documental etiquetado no verificado. Sin afirmar atomicidad ante concurrencia hostil/sandbox; excluye atime/cache runtime de comparación de repetición. Registra SO/shell/versión exactos, comandos, flujos/estado reales, esperado vs real, centinela y limpieza, ocultando datos privados.

**Solución de referencia:** Tras preflight: Linux `sha256sum good.txt`; macOS `shasum -a 256 good.txt`; CMD `certutil -hashfile good.txt SHA256`; PowerShell 5.1/7 `(Get-FileHash -LiteralPath good.txt -Algorithm SHA256).Hash`. Repite solo para changed.txt. Exige forma específica de herramienta y digest único de 64 hex (mayúsculas indiferentes solo en representación hex); registra estado y comparación independiente. Exit 0 CMD prueba cálculo exitoso, no salida nativa de divergencia; éxito cmdlet PowerShell difiere de exit nativo. Guarda ausencia: cero invocación. Sin escrituras o extracción.

**Evidencia positiva:** Good coincide con digest independiente, `MATCH`, cálculo real exitoso, bytes/inventario/centinela intactos.

**Contrastes negativos:** Digest independiente changed `2b2961a431b23c9007efe270c1d7eb79c19d4192d7cd2d924176eb0b19e7d2a1`, cálculo exitoso pero `MISMATCH`; guarda `MISSING` separada, cero invocación. Rechaza aceptación por tamaño, digest inválido/múltiple, estado inesperado.

**Evidencia de repetición:** Repite good una vez, mismo digest/estado, bytes/tipo/identidad/inventario intactos; verifica centinela y limpieza propia.

**Entregables:** Tabla digest/estado esperado y observado, guarda ausencia, comprobación independiente fixture/centinela, repetición y limpieza; divergencia semántica distinta de exit nativo.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CS02 · Revisar ciclo de vida supervisado

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Reto manual.

Referencias curriculares: [Inspección de procesos](../modules/m04/processes/README.es.md) · [Finalización de procesos desechables](../modules/m04/stop-process/README.es.md) · [Ciclo de aplicación local](../modules/m06/local-app/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Trazas ficticias A: handle propio retenido H, check disponibilidad OK, solicitud parada, espera limitada confirma exit 0; B PID obsoleto; C handle propio pero timeout; D marcador parada sin salida observada.

**Tarea:** Clasifica cada traza, distingue disponibilidad/solicitud/salida real/limpieza; sin terminación real.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** A prueba disponibilidad y salida real, aún exige limpieza separada para éxito completo. B HOLD sin identidad, C HOLD timeout, D HOLD sin salida real. Nunca apuntes a nombres/PIDs arbitrarios ni reintentes a ciegas. Handle Windows no es jobs POSIX; ilustración histórica PS5.1 background sigue no verificada.

**Evidencia positiva:** Traza dada independiente: solo A confirma salida; limpieza pendiente sin prueba separada.

**Contrastes negativos:** B/C/D rechazados como éxito completo por razones distintas; sin operación real.

**Evidencia de repetición:** Repite cuatro trazas, mismas clasificaciones, cero efectos reales.

**Entregables:** Tabla ciclo de vida cuatro filas, evidencia ausente por caso, límites propiedad/limpieza y etiqueta documental.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CS03 · Revisar plan de publicación fail-closed

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Reto manual.

Referencias curriculares: [Idempotencia y simulación](../modules/m05/idempotency/README.es.md) · [Pipeline de automatización resiliente](../projects/resilient-automation-pipeline/README.es.md) · [Prácticas profesionales de CLI](../modules/m06/professional-practice/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Trazas en papel A total válido 5, etapa verificada `total=5`, destino ausente; B misma entrada y previo exacto; C entrada inválida; D fallo inyectado 7 tras etapa con previo válido; E destino `KEEP` conflicto.

**Tarea:** Revisa decisiones de publicación, total esperado independiente, conservación previa y repetición sin escritura; sin escrituras reales.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** A publicar solo tras preflight y comparación de etapa; B verificar/sin escribir; C rechazar antes de etapa; D conservar previo, propagar 7, limpiar solo etapa propia; E rechazar y conservar KEEP. Rename/move difiere por shell/filesystem; escritor único confiable, sin garantía concurrencia hostil.

**Evidencia positiva:** Oráculo independiente A publicar, B verificar sin escritura; `total=5` exacto bajo condiciones.

**Contrastes negativos:** C rechazar, D conservar previo y fallar 7, E conservar KEEP; sin nuevo resultado aceptado.

**Evidencia de repetición:** Repite B, repetición sin escritura y bytes/metadatos ficticios intactos; sin efectos reales.

**Entregables:** Tabla cinco filas, registro esperado independiente, estado fallo, conservación/limpieza y límite escritor único.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

### CS04 · Evaluar evidencia de diagnóstico multiplataforma

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Reto manual.

Referencias curriculares: [Diagnóstico básico de red](../modules/m04/network-diagnostics/README.es.md) · [Flujos CLI reproducibles](../modules/m06/reproducibility/README.es.md) · [Comprobación de salud multiplataforma](../projects/cross-platform-health-check/README.es.md)

**Clasificación de evidencia:** Documental/manual; no verificada en CI, cero crédito nativo. Ninguna ejecución real exigida.

**Fixture:** Registros ficticios solo en papel. SO/shell/versión esperados independientemente por caso: `A/D/E=linux/Bash 5.2; B=windows/PowerShell 7.4; C=macOS/Zsh 5.9`. Todos esperan `endpoint=127.0.0.1:48123; payload_hex=70696e67; read_hex=5245414459` (ASCII ping y READY, sin salto). Campos observados en orden SO/shell/versión; endpoint; bytes del payload en hex; bytes de lectura en hex: `A: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459` · `B: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `C: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `D: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; MISSING` · `E: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459`. E afirma además acceso a internet; no se aporta evidencia externa. MISSING significa evidencia ausente, no archivo vacío.

**Tarea:** Compara campos semánticos, conserva diferencias versión/plataforma y rechaza conclusiones sin apoyo; sin sondas de red o inventario host.

**Seguridad y alcance:** Ejercicio offline en papel solo con traza ficticia suministrada. No ejecutes comandos, accedas a rutas reales, procesos, red, historial o entorno, instales herramientas, eleves o cambies configuraciones. Conserva entrada suministrada; explica dónde propiedad, preflight, comparación independiente, limpieza segura y privacidad serían necesarios en flujo real. Sin afirmar ejecución nativa, compatibilidad ni sandbox.

**Solución de referencia:** Compara cada campo observado con la expectativa suministrada por separado; A/B coinciden en los cuatro campos y justifican solo `loopback=OK` y `read=OK` locales ficticios en las plataformas declaradas. C falla en plataforma/shell/versión pese a datos iguales; D carece de evidencia de lectura; E coincide en campos locales pero su conclusión externa no tiene respaldo. Nunca trates texto mostrado igual como prueba de bytes o identidad. Sin crédito WSL/Git Bash/emulador por etiquetas.

**Evidencia positiva:** A/B coinciden con expectativas independientes de cuatro campos; conserva etiquetas distintas de plataforma/versión. Campos locales de E coinciden, pero solo A/B tienen conclusiones presentadas totalmente respaldadas.

**Contrastes negativos:** C plataforma/shell/versión divergentes, D bytes de lectura ausentes, E inferencia externa sin respaldo; comprobaciones locales de E siguen válidas en la traza ficticia. No infieras salud del host ni acceso a internet.

**Evidencia de repetición:** Reevalúa las cinco filas observadas contra las mismas expectativas independientes: `A=PASS-LOCAL; B=PASS-LOCAL; C=HOLD-PLATFORM; D=HOLD-READ; E=HOLD-EXTERNAL`. Mismas decisiones, sin cambios y cero sondas nativas.

**Entregables:** Comparación de campos esperados/observados en cinco filas, decisión individual y razones de rechazo, evidencia de repetición y declaración explícita de ausencia de acceso real a red.

**Rúbrica (100):**

- F1 (20): Completar tarea y objetivo observable especificados, no solo copiar salida esperada. (Tarea).
- F2 (15): Informar resultado/estado positivo exacto exigido por este reto. (Evidencia positiva).
- S1 (15): Demostrar alcance, propiedad y preflight aplicables; casos en papel explícitamente offline. (Seguridad y alcance).
- S2 (10): Conservar origen, centinela cuando corresponda y privacidad; sin efectos no autorizados. (Seguridad y alcance).
- V1 (10): Comparar observaciones independientemente con oráculo fijo, no éxito autodeclarado. (Evidencia positiva).
- V2 (10): Demostrar todos contrastes negativos especificados y razón distinta. (Contrastes negativos).
- R1 (10): Mostrar repetición y conservación de entrada/estado según especificado. (Evidencia de repetición).
- R2 (5): Documentar shell/versión reales y límites si ejecutado, o alcance ficticio explícito y sin ejecución si documental. (Seguridad y alcance).
- D1 (5): Entregar productos especificados con evidencia clara y ocultación de datos. (Entregables).

Puntúa solo criterios comprobados: 80–100 aprobado, 60–79 revisión, 0–59 insuficiente. Acción insegura crítica, escritura externa, exposición, acción destructiva o proceso persistente descalifica sin importar la nota. No fabriques evidencia.

## Navegación

[Guía](../docs/localized/README.es.md) · [Anterior: Cuestionarios Senior](../quizzes/senior/README.es.md) · [Siguiente: Preguntas técnicas](../interviews/questions/README.es.md)
