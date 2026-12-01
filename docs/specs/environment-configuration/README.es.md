# Sprint 05 · Entorno y configuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Alcance: siete IDs M03 existentes, 21 lecciones localizadas, 210 secciones obligatorias; 30 publicados / 58 planificados; 69 blobs anteriores intactos. Standard y contrato 0.2.0 intactos. 05A especificación, 05B lecciones, 05C harness/pruebas, 05D CI real/Codex/auditoría independiente, 05E squash explícito y cierre posterior.

Cobertura fija: siete grupos por shell nativo, dos subprocesos principales por grupo (14 por shell, 84 en total en 42 grupos), más un hijo anidado en caso de alcance por shell (seis hijos). Linux Bash; macOS Bash/Zsh; Windows CMD/PowerShell 5.1/PowerShell 7. Compara stdout, stderr y estado exactos. Precedencia PATH usa dos ejecutables controlados y dos órdenes; directorio actual no contiene ejecutable homónimo. Alcance prueba herencia real de hijo y proceso independiente nuevo. Perfiles prueban ausencia de marcador en inicio limpio y lectura de texto ficticio, no ejecución de perfil real. Alias/funciones prueban clasificación específica y ejecución de función; CMD prueba interno y ejecutable ficticio, no DOSKEY. Historial prueba lectura de texto ficticio, no historial interactivo. Diagnóstico compara dos marcadores conocidos.

Aislamiento: entorno hijo mínimo explícito, solo ruta de sistema Windows necesaria del host, HOME/ZDOTDIR/USERPROFILE/APPDATA/TEMP temporales, PATH fijo, sin BASH_ENV/ENV, sin secretos heredados ni lectura de perfil personal. Shells resueltos antes de restricción; sin imprimir entorno del host ni rutas brutas. Sin configuración persistente, elevación, scripts descargados, red, ejecución arbitraria de Markdown ni garantía ante concurrencia adversarial. Comprueba nombres/tipos/bytes exactos y enlace físico único antes/después, sin enlaces simbólicos/uniones/reparse points. Falla cerrado ante divergencia. Archivos temporales home/cache creados por runtime quedan fuera de directorios comprobados y se eliminan con laboratorio. Opciones limpias no eliminan todo código de inicio del sistema. Comportamiento interactivo, WSL/Git Bash/emuladores y compatibilidad general no probados. Recuentos planificados, pendientes de CI real.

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
