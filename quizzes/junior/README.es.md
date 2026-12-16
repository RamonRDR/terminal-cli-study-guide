# Cuestionarios Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evaluar conocimientos fundamentales de comandos y seguridad

## Prerrequisitos

[Entorno seguro de práctica](../../modules/m00/safe-workspace/README.es.md)

## Instrucciones

Responde antes de consultar las respuestas públicas. Cada acierto vale un punto, si no cero; informa x/12. Elecciones son IDs estables de opción, respuestas Boolean son valores true/false reales y textos coinciden exactamente con una cadena aceptada. No implica ejecución shell, corrección por IA ni certificación profesional.

## Preguntas

### QJ01 · Distinguir terminal, shell y SO

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Terminal, shell y CLI](../../modules/m00/terminal-concepts/README.es.md)

¿Qué afirmación distingue terminal, shell y SO?

- A. Terminal es el SO.
- B. Terminal ofrece interfaz, shell interpreta comandos, SO gestiona recursos.
- C. Shell es solo la ventana.
- D. CLI exige gráficos.

### QJ02 · Identificar el shell real, no el emulador

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Elección del shell](../../modules/m00/shell-selection/README.es.md)

Una pestaña de Windows Terminal está abierta. ¿Cómo distinguir Windows PowerShell 5.1 de PowerShell 7?

- A. Esquema de colores.
- B. Nombre de la aplicación terminal.
- C. Carpeta actual.
- D. Inspeccionar versión real e identidad del ejecutable.

### QJ03 · Identificar comando, opción y argumento

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Anatomía de comandos](../../modules/m00/command-anatomy/README.es.md)

En Bash, identifica comando, opción y operando de ruta en `ls -l notes`, respectivamente.

- A. `ls`, `-l`, `notes`
- B. `notes`, `ls`, `-l`
- C. `-l`, `notes`, `ls`
- D. Los tres son comandos.

### QJ04 · Predecir una ruta literal con espacios en el shell indicado

Dificultad: Intermedia · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Comillas y escape](../../modules/m00/quoting-escaping/README.es.md)

En Bash, con `cat` verificado y archivo regular `task note.txt`, ¿qué escritura envía un nombre literal sin expansión?

- A. `cat task note.txt`
- B. `cat task*`
- C. `cat 'task note.txt'`
- D. `cat '$filename'`

### QJ05 · Resolver ruta relativa desde un cwd ficticio

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Rutas y ubicaciones](../../modules/m01/paths/README.es.md)

Cwd POSIX ficticio es `/lab/data`, sin enlaces. ¿Dónde resuelve `../notes`?

- A. `/lab/data/notes`
- B. `/lab/data`
- C. `/notes`
- D. `/lab/notes`

### QJ06 · Distinguir nombres ocultos y atributos Windows

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Listado de directorios](../../modules/m01/listing/README.es.md)

¿Cuál compara correctamente dotfiles POSIX y atributos Hidden de Windows?

- A. Todo dotfile tiene Hidden de Windows.
- B. Punto inicial es convención POSIX; Hidden Windows es metadato.
- C. Nombre solo prueba atributo Windows.
- D. Archivos ocultos no pueden listarse.

### QJ07 · Elegir copia verificada sin sobrescritura

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Copia y movimiento](../../modules/m01/copy-move/README.es.md)

Origen regular verificado tiene destino de copia existente inesperado. ¿Qué es seguro?

- A. Detenerse; inspeccionar conflicto y verificar destino ausente separado.
- B. Forzar sobrescritura.
- C. Borrar destino automáticamente.
- D. Copiar a todos directorios cercanos.

### QJ08 · Distinguir anexado de sobrescritura sin tocar la entrada

Dificultad: Intermedia · Seniority recomendado: Junior · Formato: Elección única.

Referencias curriculares: [Redirección](../../modules/m02/redirection/README.es.md)

En Bash, `out.txt` privado verificado contiene una línea. ¿Qué operador agrega stdout sin tocar entrada `records.txt`?

- A. `> out.txt`
- B. `< out.txt`
- C. `>> out.txt`
- D. `> records.txt`

### QJ09 · Juzgar si un directorio inesperado es destino seguro de borrado

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Eliminación segura](../../modules/m01/delete-safely/README.es.md)

Ruta de archivo desechable resuelve inesperadamente a directorio. Es seguro pasarla a comando de borrado sin comprobaciones.

Elige un valor Boolean: true o false.

### QJ10 · Reconocer por qué volcados completos del entorno exponen secretos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Variables de entorno](../../modules/m03/environment/README.es.md)

Volcado completo del entorno puede exponer credenciales aunque solo se necesite un marcador ficticio.

Elige un valor Boolean: true o false.

### QJ11 · Indicar el token exacto del estado observado del hijo

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto exacto.

Referencias curriculares: [Estado de salida](../../modules/m00/exit-status/README.es.md)

Subshell Bash `(exit 7)` termina. Introduce token decimal de `$?` inmediato, sin espacios.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

### QJ12 · Indicar el comando fijo exacto de ayuda y descubrimiento en un shell indicado

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto exacto.

Referencias curriculares: [Ayuda y descubrimiento de comandos](../../command-reference/command-discovery/README.es.md)

Introduce el comando Bash fijo M08 de descubrimiento: `command` con opción `-v` y operando `printf`, espacios ASCII simples, sin comillas externas.

Introduce solo el texto exacto solicitado (sensible a mayúsculas, sin trim ni conversión de tipo implícitos).

## Respuestas

**QJ01 · Respuesta:** B.

B separa interfaz, intérprete y recursos. A confunde interfaz con SO; C confunde shell con emulador; D exige gráficos indebidamente.

**QJ02 · Respuesta:** D.

D verifica el intérprete; `$PSVersionTable.PSVersion` indica versión. A es visual; B identifica emulador; C identifica ubicación.

**QJ03 · Respuesta:** A.

A identifica nombre del comando, opción de listado largo y operando de ruta; si ls se resuelve a ejecutable, alias o función depende del shell. B convierte ruta en comando; C convierte opción en comando; D ignora roles de argumentos.

**QJ04 · Respuesta:** C.

C agrupa nombre literal. A divide en dos argumentos; B expande glob; D proporciona `$filename` literal, no el nombre. Las comillas CMD difieren.

**QJ05 · Respuesta:** D.

D sube un padre y selecciona notes. A omite padre; C sube dos niveles; B omite hijo. No prueba existencia ni permiso.

**QJ06 · Respuesta:** B.

B distingue nombre de metadato. A y C infieren atributos por nombres; D ignora opciones explícitas de listado.

**QJ07 · Respuesta:** A.

A conserva entrada inesperada; verifica bytes tras copia aprobada. B destruye datos previos; C borra elemento no verificado; D amplía alcance.

**QJ08 · Respuesta:** C.

C agrega a salida verificada. A trunca; B redirige entrada; D arriesga truncar origen. Reglas de codificación difieren por shell.

**QJ09 · Respuesta:** false.

Falso: detén y conserva destino; CMD `del` puede actuar sobre contenido del directorio. Verdadero ignora tipo y propiedad.

**QJ10 · Respuesta:** true.

Verdadero: variables ajenas pueden contener secretos; usa lista ficticia en hijo desechable. Falso presupone valores heredados seguros.

**QJ11 · Respuesta:** `7`.

El hijo sale explícitamente 7; captura inmediatamente. `0` y `True` no representan estado; no diagnostica causa.

**QJ12 · Respuesta:** `command -v printf`.

La invocación documentada observa resolución, no identidad confiable ni certificación entre shells. Otras grafías pueden funcionar, pero no son la transcripción exacta pedida.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Cuestionarios Mid-level](../mid/README.es.md)
