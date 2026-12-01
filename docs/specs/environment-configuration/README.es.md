# Sprint 05 · Entorno y configuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Alcance: siete IDs M03 existentes, 21 lecciones localizadas, 210 secciones obligatorias; 30 publicados / 58 planificados; 69 blobs anteriores intactos. Standard y contrato 0.2.0 intactos. 05A especificación, 05B lecciones, 05C harness/pruebas, 05D CI real/Codex/auditoría independiente, 05E squash explícito y cierre posterior.

Cobertura fija: siete grupos por shell nativo, dos subprocesos principales por grupo (14 por shell, 84 en total en 42 grupos), más un hijo anidado en caso de alcance por shell (seis hijos). Linux Bash; macOS Bash/Zsh; Windows CMD/PowerShell 5.1/PowerShell 7. Compara stdout, stderr y estado exactos. Precedencia PATH usa dos ejecutables controlados y dos órdenes; directorio actual no contiene ejecutable homónimo. Alcance prueba herencia real de hijo y proceso independiente nuevo. Perfiles prueban ausencia de marcador en inicio limpio y lectura de texto ficticio, no ejecución de perfil real. Alias/funciones prueban clasificación específica y ejecución de función; CMD prueba interno y ejecutable ficticio, no DOSKEY. Historial prueba lectura de texto ficticio, no historial interactivo. Diagnóstico compara dos marcadores conocidos.

Aislamiento: entorno hijo mínimo explícito, solo ruta de sistema Windows necesaria del host, HOME/ZDOTDIR/USERPROFILE/APPDATA/TEMP temporales, PATH fijo, sin BASH_ENV/ENV, sin secretos heredados ni lectura de perfil personal. Shells resueltos antes de restricción; sin imprimir entorno del host ni rutas brutas. Sin configuración persistente, elevación, scripts descargados, red, ejecución arbitraria de Markdown ni garantía ante concurrencia adversarial. Comprueba nombres/tipos/bytes exactos y enlace físico único antes/después, sin enlaces simbólicos/uniones/reparse points. Falla cerrado ante divergencia. Archivos home/cache creados por runtime quedan fuera del inventario fijo de bytes pero ahora sujetos a comprobaciones FMA-13 de tipo/enlace y se eliminan con laboratorio. Opciones limpias no eliminan todo código de inicio del sistema. Comportamiento interactivo, WSL/Git Bash/emuladores y compatibilidad general no probados. Recuentos planificados, pendientes de CI real.

Inventario de regresiones: 11 nuevos métodos M03 y uno curricular; meta de 87 métodos unitarios por runner (261 total). Método de transporte Windows retorna sin aserciones nativas en otros SO. Oráculo de flujos, entorno explícito, orden PATH, entrada inesperada, enlace físico de contenido idéntico, mutación, raíz vacía y rechazo de comando/prefijo cubiertos. Métodos agregados no equivalen a casos nativos.

## Criterios de aceptación

- [ ] AC-05.01 · Cierre Sprint 04 y baseline exacta
- [ ] AC-05.02 · Gobernanza preservada
- [ ] AC-05.03 · Especificación trilingüe
- [ ] AC-05.04 · Siete lecciones canónicas M03
- [ ] AC-05.05 · 21 documentos localizados
- [ ] AC-05.06 · 69 blobs anteriores preservados
- [ ] AC-05.07 · Paridad estructural y semántica
- [ ] AC-05.08 · Objetivos, IDs y dependencias canónicos
- [ ] AC-05.09 · 264 rutas preservadas
- [ ] AC-05.10 · Inventario Standard preservado
- [ ] AC-05.11 · Contrato 0.2.0 preservado
- [ ] AC-05.12 · 30 publicados / 58 planificados
- [ ] AC-05.13 · Variables de entorno
- [ ] AC-05.14 · PATH y resolución de ejecutables
- [ ] AC-05.15 · Alcance y herencia
- [ ] AC-05.16 · Perfiles e inicio
- [ ] AC-05.17 · Alias y funciones
- [ ] AC-05.18 · Historial y privacidad
- [ ] AC-05.19 · Diagnóstico del entorno
- [ ] AC-05.20 · Aislamiento, seguridad y regresiones
- [ ] AC-05.21 · CI real en tres runners y regresiones anteriores
- [ ] AC-05.22 · Codex en HEAD exacto y auditoría independiente
- [ ] AC-05.23 · Squash autorizado explícitamente
- [ ] AC-05.24 · Validación posterior y cierre

## RC05-01 / CR-05

RC05-01 / CR-05: workflow inicial 46690862975 agotó 20 segundos en el primer caso Windows PowerShell 5.1. Causa sigue siendo hipótesis hasta evidencia nativa. Ruta explícita de módulos del ejecutable resuelto (comprobar manifiestos Management y Utility incluidos), restablecer PSModulePath antes de comandos e hijo anidado, añadir solo System32 después de las dos rutas fixture en PATH PowerShell, caché de análisis en laboratorio desechable, desactivar telemetría/comprobación de actualización de PowerShell. Sin heredar PATH, PSModulePath, perfiles/historial ni valores secretos del host. Dos sondeos fijos de inicio por versión PowerShell (major del motor y proveedor de entorno; cuatro subprocesos principales adicionales en Windows), separados de los 84 comandos curriculares/6 hijos. Timeout limitado a 40 segundos en PowerShell y 20 en otros, no es la única corrección; START/VERIFIED sanitizados con duración y clase de fallo, sin argv/stdout/stderr crudos en error. CR-05: preservar 12 blobs correctos; regresión de bytes comprueba comandos fijos y una barra en cada formato, sondeos Bash fijos nativos 7 positivos/1 negativo solo en Ubuntu y macOS Bash (16 subprocesos totales, distintos de curriculares e inicio). Sin ejecutar Markdown. Cinco métodos adicionales, objetivo anterior RC05-01 de 92 métodos por runner / 276 total (posteriormente aprobado), no todos nativos en cada SO. Gates pendientes.

[Microsoft PSModulePath](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_psmodulepath?view=powershell-5.1) · [Microsoft environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.6) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7318080042).

### Candidato de corrección FMA-13–15

FMA-13: comprobar siete directorios de runtime y descendientes mediante lstat/tipo/metadatos de enlaces antes y después de cada invocación fija, incluso fallo y último subproceso. Permitir directorios ordinarios generados por runtime y archivos regulares de enlace único con contenido variable; sin inventario de bytes de runtime. Hojas escribibles explícitas ModuleAnalysisCache e history pueden faltar o ser archivos regulares de enlace único, no directorios, enlaces simbólicos, uniones, reparse points ni alias de enlace físico. Sin seguir enlaces ni leer contenido externo de runtime. Preservar excepción de manifiestos de módulos de sistema confiables y comprobaciones anteriores de fixtures fijos. Sin garantía ante concurrencia adversarial ni sandbox de SO. Probar caché ordinaria/ausente, tipo incorrecto, enlace físico, enlace simbólico POSIX existente/colgante, unión/reparse sintéticos, unión Windows nativa, rechazo previo y sustitución en primer/último paso con éxito/fallo y centinela externo ficticio.

FMA-14/15: seis familias de lecciones revisadas en EN/PT-BR/ES (18 documentos), manteniendo diez secciones cada una, títulos/IDs/objetivos/navegación originales y spans printf correctos. Precondición explícita de sesión/cuenta de entrenamiento desechable, home/historial POSIX temporales, limpieza de marcador nombrado sin leer valor anterior, ausencia comprobada, hijo anidado frente a independiente, opciones de inicio solo ilustrativas sin preparación segura, laboratorio PATH manual completo con fixtures ficticios exactos, permiso/extensión, directorio work vacío, dos órdenes PATH explícitos, igualdad de ruta seleccionada antes de ejecución y contraste por ruta completa. Sin Python/Git obligatorio para alumno. Práctica interactiva Windows requiere cuenta de entrenamiento desechable; si no, actividad textual ficticia segura. Alias y diagnóstico referencian laboratorio comprobado. Sin afirmar aislamiento de cuenta personal ni certificación de historial interactivo.

Ocho métodos unitarios adicionales (24 métodos M03, 100 métodos totales por runner / 300 ejecuciones planificadas). Se conservan 84 comandos curriculares/42 grupos/6 hijos de alcance, cuatro sondeos de inicio, 16 subprocesos Bash documentales y 12 subcasos de bytes positivos/12 negativos CR-05 por runner. Nuevos controles nativos FMA-14: un contraste heredado ficticio y un control de limpieza por entorno (12 subprocesos principales, 12 hijos anidados explícitos). Nueva búsqueda nativa FMA-15: dos órdenes por entorno (12 subprocesos principales); comparar rutas de candidatos reales con laboratorio, no imprimir rutas crudas. Controles estructurales documentales adicionales: 12 positivos y 12 mutaciones negativas por runner. Recuentos sintéticos/de metadatos derivados del código de métodos, distintos de subprocesos nativos. Unión nativa Windows usa creación de unión del SO en laboratorio desechable; pruebas de enlaces simbólicos POSIX nativas allí, simulaciones de metadatos unión/reparse multiplataforma. Gates y reauditoría independiente pendientes. 87/261 y 92/276 son objetivos históricos de candidatos anteriores, no objetivo actual. CI-05.01 y CR-05 siguen cerrados; FMA-13–15 esperan evidencia. [Audit HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7320048313) · [Quality Gates PASS anterior](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7319820260).

### Candidato de corrección RC05-02 / CI-05.02

Workflow 46711628489 intento 1: Ubuntu 100/100 métodos aprobados, Windows 99/100 (un error en test_native_inherited_marker_reset), macOS cancelado con steps nulos y log no disponible (404 BlobNotFound). Workflow fijo ya desactiva fail-fast; causa de cancelación no probada. Fallo anterior alcanzó oráculo estricto de registros en primer shell Windows (CMD), sin registrar índice, estado o comparaciones individuales de flujos. Sin causa raíz probada de timeout, quoting o espacios.

Mantener oráculo estricto LF/CRLF y estado cero/stderr vacío, aislamiento y fixtures anteriores. Corregir transporte fijo CMD: línea bruta, /d /v:off /s /c explícitos en ambas fronteras, ramas IF agrupadas, sin espacios adyacentes a separadores, comprobar registro exacto M03_SHARED=child dentro de CMD anidado y presencia/ausencia del marcador local. Sin herencia indiscriminada ni rutas/flujos crudos. Añadir START por shell/modo/índice, estado, coincidencia exacta stdout, stderr vacío y booleano de diferencia solo de espacio final; comparación de espacios es exclusivamente diagnóstica y nunca normalización de aceptación. Conservar dos comandos CMD anteriores exactos y transporte anterior como sondeos observacionales solo Windows para distinguir casos originales; reportar resultados sin usarlos para aprobar sustitutos. Cada sustituto debe pasar oráculo estricto original. Reproducción nativa CMD pendiente del nuevo CI. Sin cambios en lecciones o workflow en esta corrección.

Tres métodos adicionales (27 métodos M03, 103 por runner / 309 ejecuciones planificadas): transporte CMD fijo positivo/negativo, diagnóstico/oráculo estricto con sanitización, dos invocaciones diagnósticas CMD antiguas nativas (dos posibles hijos anidados; contar resultados reales por separado, no currículo aceptado). Seis variantes negativas de flujo para cinco labels y un caso de sanitización por runner; controles positivos estrictos por label. 100/300 era objetivo anterior; solo 200 métodos se ejecutaron en workflow fallido. Conservar 42 grupos/84 comandos curriculares/6 hijos, cuatro sondeos PowerShell, 16 subprocesos Bash documentales, 72 subcasos de bytes CR-05, 12 invocaciones de aceptación FMA-14/12 hijos explícitos, 12 consultas FMA-15 y 72 subcasos estructurales. Objetivos anteriores de regresión sin cambios. FMA-13–15 y CI-05.02 abiertos hasta gates en nuevo HEAD y reauditoría separada; CR-06 resuelto con evidencia 4758993254. [Quality Gates HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7321123662).
