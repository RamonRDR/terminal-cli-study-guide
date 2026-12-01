# Sprint 03 · Sistema de archivos y navegación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Baseline: Sprint 02 cerrada, 24/24 aceptados. Main y tree exactas abajo. Alcance: ocho IDs M01 existentes, 24 archivos trilingües nuevos, 16 entradas publicadas / 72 planificadas, sin modificar contrato/schema ni inventario Standard; los 24 blobs M00 permanecen idénticos. Conserva la navegación dentro de cada módulo; el primer prerrequisito M01 enlaza al laboratorio seguro M00 y las guías indexan ambos módulos. Sin release ni integración.

Main: `0c65587cac83dfffc755c9b7772760420d4a097e` · Tree: `31f7140fb766b595685694fcaa4405ad3cadffb7` · [Sprint 02 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

03A especificación y baseline; 03B contenido educativo; 03C validación y regresiones; 03D PR, logs reales de tres runners, Codex en HEAD exacto y auditoría independiente; 03E squash explícito, validación posterior al merge y cierre. Los criterios permanecen sin marcar hasta evidencia y aceptación.

Casos fijos M01: rutas, navegación, listado, creación, copia/movimiento, eliminación, búsqueda, metadatos, un caso por shell requerido (Linux Bash; Windows CMD, Windows PowerShell 5.1, PowerShell 7; macOS Bash/Zsh). Cada caso usa un laboratorio temporal nuevo y nombres ficticios literales fijos; comprueba archivos/directorios normales y ausencia de enlaces/uniones antes de comandos; sin ejecutar Markdown arbitrario, eliminar con comodines, elevar ni acceder a rutas externas. Verifica efectos reales incluyendo original, copia renombrada, centinela de eliminación, pertenencia de búsqueda y metadatos; prueba opcional de inspección de enlace solo POSIX crea enlace relativo dentro del fixture temporal. Listar un nombre con punto en Windows no prueba el atributo Oculto. Los ejemplos interactivos de eliminación no se ejecutan como pruebas interactivas; la eliminación fija de archivo exacto queda confinada a fixtures generados. Registra SO, ejecutable, versión/build, comando, código de retorno y resultados verificados. Otros ejemplos, Git Bash, WSL, emuladores, creación de enlaces Windows y paridad completa de opciones GNU/BSD siguen sin verificar.

Alcance de la corrección FMA-08/FMA-09: la evidencia de metadatos debe validar nombre/ruta exactos, tamaño en bytes y modo de archivo normal o atributos Windows (expansiones FOR de CMD, propiedades PowerShell, formatos GNU/BSD stat). La evidencia de enlace POSIX debe usar stat GNU/BSD sin seguir el enlace para comprobar la entrada exacta y el modo simbólico, y una ejecución readlink -n separada para comprobar los bytes exactos del destino relativo sin delimitador; snapshot lstat/os.readlink comprueba el destino literal independientemente sin normalización de Path. Rechaza registros adicionales, sufijos engañosos y cambios de espacios. Captura la salida de metadatos en bytes. Para registros delimitados de stat/CMD/PowerShell, decodifica ASCII fijo sin traducción universal de saltos de línea y elimina exactamente un LF POSIX o CRLF/LF en Windows para salidas no vacías. El destino separado de readlink -n se compara byte a byte, sin decodificar ni eliminar caracteres; el comportamiento predeterminado de saltos de línea GNU/BSD difiere. Rechaza terminadores ausentes, CR/LF restantes y registros no ASCII; se permite salida vacía en el comando fijo de creación de enlace. Los modos BSD se limitan a 16 bits. Las regresiones incluyen subprocesos reales que escriben bytes en los tres sistemas y destinos reales de enlaces POSIX con CR/LF y sufijos engañosos. Los metadatos Windows aceptan solo los formatos normal/archive del archivo nuevo fijo (atributos CMD de 11 posiciones, PowerShell 32 o 128 aislados), no atributos arbitrarios o reservados. El fixture fijo de eliminación rechaza la clasificación inesperada de directorio, enlace simbólico, unión o reparse point antes de cualquier comando; las regresiones conservan centinelas ficticios internos/externos, usando enlaces simbólicos temporales reales cuando son compatibles y clasificación simulada explícita en caso contrario. Las clasificaciones de unión y reparse genérico Windows son simuladas, no creación real de enlaces Windows. La lección de eliminación incluye comprobaciones de lectura de tipos de padres/destino y el riesgo de destino directorio en CMD. Las vistas previas y confirmaciones interactivas son didácticas, no certificadas por CI; los fixtures nuevos confiables no constituyen un sandbox contra concurrencia adversarial.

## Criterios de aceptación

- [ ] AC-03.01 · Cierre oficial Sprint 02 y baseline exacta
- [ ] AC-03.02 · Gobernanza preservada
- [ ] AC-03.03 · Especificación trilingüe
- [ ] AC-03.04 · Exactamente ocho lecciones canónicas M01
- [ ] AC-03.05 · 24 nuevos documentos localizados
- [ ] AC-03.06 · 24 blobs de lecciones M00 preservados
- [ ] AC-03.07 · Paridad estructural y semántica
- [ ] AC-03.08 · Objetivos, IDs y dependencias canónicos preservados
- [ ] AC-03.09 · 264 rutas canónicas preservadas
- [ ] AC-03.10 · Inventario Standard sin cambios
- [ ] AC-03.11 · Contrato 0.2.0 sin cambios
- [ ] AC-03.12 · 16 entradas publicadas y 72 planificadas
- [ ] AC-03.13 · Rutas relativas y absolutas
- [ ] AC-03.14 · Navegación en directorios
- [ ] AC-03.15 · Listado y entradas ocultas
- [ ] AC-03.16 · Creación desechable de archivos y directorios
- [ ] AC-03.17 · Copia, movimiento y renombrado con verificación
- [ ] AC-03.18 · Eliminación segura de destino exacto
- [ ] AC-03.19 · Búsqueda y diferencias de globbing
- [ ] AC-03.20 · Metadatos y enlaces
- [ ] AC-03.21 · Preservar regresiones y CI real en tres sistemas
- [ ] AC-03.22 · Codex en HEAD exacto y auditoría independiente
- [ ] AC-03.23 · Solo squash autorizado explícitamente
- [ ] AC-03.24 · Validación posterior al merge y cierre oficial
