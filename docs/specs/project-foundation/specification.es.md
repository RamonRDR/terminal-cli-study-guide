# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, público MIT, ID `terminal-cli-study-guide`. El estudiante podrá configurar una terminal, navegar archivos, procesar texto, gestionar entornos y diagnosticar errores, escribir scripts seguros y reproducir la ejecución local de una aplicación. Windows CMD, Windows PowerShell 5.1, PowerShell 7, Bash, Zsh, Git Bash, WSL, Windows Terminal y terminal de VS Code están en el alcance. Distinguir SO, shell, CLI, consola y emulador; comparar sintaxis, parámetros, efectos, alias, salidas (objetos o texto), comillas, rutas, codificación y códigos de salida; GNU y BSD cuando corresponda. No equiparar alias ni afirmar compatibilidad no probada. Ejemplos desechables, sin credenciales reales ni elevación obligatoria. Sin simulador web, shell en servidor, evaluación o entrevistas por IA, servicio de pago, Python/Git obligatorio ni modificaciones de otras guías.

Arquitectura: Markdown localizado es la fuente didáctica; manifiesto estructurado (Sprint 01D) describirá IDs, orden, objetivos y prerrequisitos. Catálogo JSON canónico (120 operaciones lógicas en 14 categorías), bancos de evaluación, esquemas y validadores evolucionan en sus sprints. Consumidor confiable independiente, versiones exactas y lock externo en Sprint 14; rechazar rutas inseguras, contenido ausente/extra/modificado, claves JSON duplicadas, enlaces simbólicos/submódulos, versiones no admitidas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; preparar staging, validar, activar solo revisiones aprobadas; conservar revisión anterior y probar reversión. Práctica local; marcar compatibilidad no verificada y distinguir evidencia por shell/versión/SO.

Standard: 36 cuestionarios (12/12/12), 12 retos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2), 3 simulacros (1/1/1; 30/45/60 minutos), en orden Junior/Mid-level/Senior. 75 registros de evaluación más 8 proyectos; idiomas y variantes de shell no multiplican los recuentos. Dificultad y senioridad recomendada son distintas.

## Currículo planificado

- M00 Primeros pasos y fundamentos: 8
- M01 Sistema de archivos y navegación: 8
- M02 Canalizaciones, redirección y texto: 7
- M03 Entorno y configuración: 7
- M04 Procesos, permisos y diagnóstico: 9
- M05 Scripts de shell y automatización: 10
- M06 Herramientas de desarrollo y CLI profesional: 9
- M07 Proyectos prácticos: 8
- M08 Referencia de comandos: 14
- M09 Práctica y entrevistas técnicas: 8

Total: 88 entradas planificadas, no completadas.

## Proyectos prácticos

- Junior: Workspace Builder
- Junior: File Inventory Reporter
- Junior: Environment Inspector
- Mid-level: Log Analyzer
- Mid-level: Backup & Restore Utility
- Mid-level: Local Application Runner
- Senior: Cross-platform Health Check
- Senior: Resilient Automation Pipeline

Local Application Runner tendrá alternativa independiente de Python y evidencia para la ruta Junior Python Backend. Todos los proyectos requieren datos ficticios, instrucciones, validación y rúbrica.

## Candidato de Sprint 01D

Registro histórico (en aquella etapa; sustituido por el cierre de Sprint 01 abajo).

El manifiesto planificado, esquema y validación están implementados en el candidato; no hay contenido didáctico publicado. Contratos preliminares requieren gates del PR antes de aceptación. [Contratos](contracts/README.es.md).

## Cierre Sprint 01 / Sprint 02

Sprint 01 y 01D cerradas, 24/24 aceptados. Tres runners aprobados, 22 pruebas y 16 fixtures cada uno, seis pruebas smoke fijas, cero errores. FMA-01–04 y CR-01 cerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Instantánea histórica de publicación Sprint 02; sustituida solo en recuentos de publicación por el candidato Sprint 03 abajo.

Contrato 0.2.0 (candidato Sprint 02): estado de guía planned sin entradas publicadas, in-progress con publicación parcial, published con todas; entradas planned o published. Published exige archivos UTF-8 exactos, rastreados, regulares y no vacíos en tres idiomas; lecciones requieren secciones localizadas ordenadas, objetivos correspondientes y navegación. Rutas planned siguen ausentes, incluidas colisiones sin distinguir mayúsculas. Prerrequisitos de entradas publicadas deben estar publicados. IDs, rutas, dependencias e inventario Standard preservados. Published significa disponibilidad en repositorio, no release. Solo M00 materializado aquí. Paridad semántica y corrección de ejemplos requieren revisión.

## Cierre Sprint 02 / candidato Sprint 03

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 y M01 materializados (16 entradas, 48 archivos de lecciones), 72 entradas planificadas. Contrato 0.2.0 aceptado en Sprint 02 sigue normativo; sin cambiar versión. Gates y cierre Sprint 03 pendientes.

## Cierre Sprint 03 / candidato Sprint 04

Sprint 03 cerrada, 24/24 aceptados, FMA-01–09 y CR-01–02 cerrados. CI posterior al merge: 171 ejecuciones unitarias, 48 casos M01, 39 pasos. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Candidato Sprint 04: siete lecciones M02, 21 archivos localizados, 23 entradas publicadas y 65 planificadas. Contrato 0.2.0 y Standard intactos; gates pendientes. [M02](../pipelines-redirection-text/README.es.md).

## Cierre Sprint 04 / candidato Sprint 05

Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Alcance: siete IDs M03 existentes, 21 lecciones localizadas, 210 secciones obligatorias; 30 publicados / 58 planificados; 69 blobs anteriores intactos. Standard y contrato 0.2.0 intactos. 05A especificación, 05B lecciones, 05C harness/pruebas, 05D CI real/Codex/auditoría independiente, 05E squash explícito y cierre posterior. [M03](../environment-configuration/README.es.md).

## Cierre oficial Sprint 05 / alcance Sprint 06A

Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes.

[M04](../processes-permissions/README.es.md).

## Cierre oficial Sprint 06 / alcance Sprint 07A

Sprint 06 cerrada el 04/12/2026, 24/24 aceptados. Main exacta firmada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifiesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, rama feature eliminada, Ruleset 28407104 intacto. CI posterior al merge intento 1: 426/426 ejecuciones unitarias (142 por runner; 102 M04, 93 M03), 48/48 pasos; 108 slots planificados, 106/106 nativos obligatorios, exactamente dos slots ilustrativos Windows PowerShell 5.1 no ejecutados (jobs B y stop-process B), 52 grupos íntegramente nativos y dos mixtos, cero fallos. CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 excepción de cobertura autorizada, no defecto reparado ni causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. Los 27 findings históricos permanecen cerrados. 117 archivos de lecciones localizadas (90 blobs anteriores idénticos), 39 publicados / 49 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoría](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A: alcance aprobado exclusivamente documental: diez IDs M05 existentes, 30 futuros archivos localizados, 300 secciones obligatorias; 49 publicados / 39 planificados y 147 archivos de lecciones son metas posteriores a la publicación, no el estado actual. Cinco escenarios representativos en cada uno de los seis entornos nativos (30 en total); programación de tareas exclusivamente documental, sin tareas persistentes. Sin cuota artificial de pruebas unitarias. Preservar seguridad, findings anteriores, los 117 blobs de lecciones, manifiesto, Standard y 0.2.0. 07B lecciones, 07C pruebas fijas y un paso CI, 07D gates reales/Codex/auditoría independiente, 07E squash autorizado por separado y cierre posterior real. Sin implementación ni release en 07A. [M05](../shell-scripting-automation/README.es.md).

## Cierre oficial Sprint 07 / alcance Sprint 08A

Sprint 07 CERRADA el 04/12/2026, 24/24 aceptados. Main firmada, parent único, squash PR #8, feature eliminada, main protegida, Ruleset 28407104 intacto. Posterior al merge intento 1: 51/51 pasos, 444/444 ejecuciones unitarias (148 por runner, 426 históricas + 18 M05), 30/30 nativos M05, 68 invocaciones, seis sondas separadas, S4 6/6. M00–M04 conservados; M04 106/106 nativos obligatorios de 108 planificados, 52 grupos completos y dos mixtos; PS5.1 Jobs B y Stop Process B solo ilustrativos, no ejecutados/sin crédito, equivalentes PS7 verificados. Cero fallos obligatorios/HOLD. CR-06.01 cerrado; CI-06.01–02 PASS; CI-06.03 limitación de cobertura aprobada, no defecto reparado/causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados, sin nueva auditoría forense. OBS-07.01 aceptada como observación editorial no bloqueante; futuras ediciones de lecciones autorizadas por separado. Programación solo documental; CMD en espacio privado con escritor único, sin atomicidad frente a concurrencia hostil, atime/caché runtime excluidos, hijo directo acotado no es sandbox de código hostil.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A alcance aprobado exclusivamente documental: M06 intermedio / Mid-level, prerrequisito M05. Nueve IDs canónicos existentes, 27 futuros archivos localizados, 270 secciones ordenadas. Conservar 147 blobs anteriores de lecciones, 49 publicados / 39 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0. Metas solo tras 08B: 58 publicados / 30 planificados, 174 archivos de lecciones. S1–S4: 24 slots planificados obligatorios (Ubuntu 4, macOS 8, Windows 12), no ejecutados. S3 ciclo supervisado por harness con comprobación nativa del shell; S4 transporte textual nativo, tratamiento estructurado PowerShell y oráculo independiente Python stdlib. Herramientas opcionales documentales/manuales; Python/Git opcionales para estudiantes; sin nuevas instalaciones. Conservar 148 métodos unitarios históricos por runner y gates anteriores. 08B–08E pendientes de aprobaciones separadas.

[M06](../developer-tools-professional-cli/README.es.md).

## Cierre oficial Sprint 08 / alcance Sprint 09A

Sprint 08 CERRADA el 06/12/2026, AC-08.01–24 aceptados, 24/24. PR #9 squash firmado, parent único, tree aprobada idéntica, rama feature eliminada automáticamente, main protegida y Ruleset 28407104 intactos. Workflow posterior 47578859223 intento 1 SUCCESS: 462/462 ejecuciones unitarias (154 por runner; 444 históricas + 18 M06), 54/54 pasos, 24/24 slots nativos M06 obligatorios, 60 invocaciones y seis sondas. M00–M05 conservados; M04 106/106 obligatorios de 108 planificados, dos ilustrativos PS5.1 Jobs B y Stop Process B no ejecutados/sin crédito, equivalentes PS7 verificados; M05 30/30, programación documental. HOLD operativo RC08-01 superado, causa original de cancelación macOS indeterminada; sin corrección de defecto demostrada. Codex manual y automático PASS en candidato exacto, cero findings/threads; auditoría independiente 22/22. 27 hallazgos históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados; CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 limitación aprobada, M04-01–02 PASS, M04-03 PASS condicional. OBS-07.01 y OBS-08.01 aceptadas, editoriales, pendientes de consolidación autorizada por separado; sin editar lecciones aquí. Escritor único privado, sin atomicidad frente a concurrencia hostil, exclusiones atime/caché e hijo directo acotado no es sandbox de código hostil. 174 lecciones (147 anteriores idénticas), 58 publicados/30 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0 intactos. 9/19 hitos cerrados.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

09A alcance aprobado exclusivamente documental: ocho proyectos M07 existentes (3 Junior / 3 Mid-level / 2 Senior), 24 futuros archivos localizados, 240 secciones obligatorias propuestas. Actual 58 publicados / 30 planificados y 174 blobs de lecciones; meta 66/22 y 24 archivos de proyectos solo tras materialización 09B. 40 slots nativos obligatorios planificados (Ubuntu 8, macOS 12, Windows 20), ocho combinaciones documentales sin crédito nativo, tres ejecuciones suplementarias P06 Python stdlib contadas por separado; ninguna ejecución M07 aún. 15 tareas, 24 criterios pendientes. Validación estructural específica de proyectos prevista en 09B sin cambiar contrato/schema 0.2.0; 09C un paso CI adicional, sin cuota artificial de pruebas. Conservar gates históricos, Standard, 88 IDs, 264 rutas, 154 métodos unitarios históricos por runner. 09B–09E requieren aprobaciones separadas.

[M07](../practical-projects/README.es.md).

## Sprint 09 · CLOSED / Sprint 10A

Sprint 09 CLOSED el 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 squash firmado, padre único, tree aprobada idéntica, rama eliminada automáticamente, main protegida y Ruleset 28407104 intacto. CI real posterior intento 1 SUCCESS: 498/498 unitarias (166 por runner), 57/57 pasos, 40/40 slots nativos M07, 170 llamadas, seis sondas shell, 40 registros de evidencia; ocho combinaciones documentales sin crédito nativo; tres grupos Python separados/nueve llamadas/tres sondas. M00–M06 conservados, M04 106/106 de 108 planificados con dos PS5.1 ilustrativos, M05 30/30 programación documental, M06 24/24. 174 lecciones anteriores más 24 archivos localizados M07/240 secciones = 198, 66 publicados/22 planificados, 88 IDs/264 rutas, Standard 0.2.0. 27 hallazgos históricos CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; causa interna CMD no aislada; OBS-07.01/OBS-08.01 OPEN no bloqueantes. Todas limitaciones previas conservadas; sin revisión de seguridad Codex separada. 10/19 hitos aceptados (incluyendo discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A solo planificación: 14 categorías M08 existentes/120 IDs de intención propuestos, 42 futuros archivos localizados, catálogo/schema canónicos independientes, 720 clasificaciones de compatibilidad planificadas, 12 slots nativos complementarios propuestos compresión/hash (2/4/6). 80 publicados/8 planificados y 240 archivos curriculares localizados son metas solo tras 10B; sin materialización M08, código o CI en 10A. 24 criterios pendientes. 10B–10E con autorizaciones separadas.

[M08](../command-reference/README.es.md).
