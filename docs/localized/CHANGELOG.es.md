# Registro de cambios

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## No publicado

- Actualización del Learning Hub: el bloque del hub en el README ahora también enlaza Software Testing, y el [registro de guías relacionadas](../specs/learning-hub-foundation/related-guides.es.md) cubre esa guía. Las lecciones, los catálogos, las tags y las releases no cambian.

## 1.1.0

Notas de versión: [v1.1.0](../releases/v1.1.0.es.md).

- Proyectos prácticos: siete proyectos ahora enlazan una solución de referencia completa, en los tres idiomas, con un script para Bash y Zsh, uno para CMD y uno para PowerShell. Local Application Runner ya muestra sus scripts. Las pruebas unitarias ejecutan los archivos publicados en cada shell disponible en la máquina. Las instrucciones, rúbricas y lecciones no cambian.
- CI: se ejecuta solo en Ubuntu y Windows. El job de macOS y la ejecución semanal se eliminaron, porque muchas veces GitHub no tenía un runner de macOS disponible ([ADR-0009](../adr/0009-repository-governance.es.md)). macOS ya no se verifica. Las lecciones no cambian.
- Actualización del Learning Hub: el bloque del hub en el README, generado por el sincronizador del hub, ahora también enlaza HTTP & API y FastAPI, y el [registro de guías relacionadas](../specs/learning-hub-foundation/related-guides.es.md) cubre las dos. El lock de referencia del consumidor nombra el mismo contenido de v1.0.0 por su nuevo ID de commit, porque el historial se reescribió el 21/12/2026 para eliminar metadatos personales; el árbol y los blobs bloqueados son iguales. Las lecciones y los catálogos no cambian.

- Roadmap: las Sprints 17 y 18 figuran como cerradas en los tres idiomas, de acuerdo con los PR #18 y #19 y con la etiqueta y la Release v1.0.0 publicadas.

- Integración con el Learning Hub: la guía está registrada en el Learning Hub; el bloque del hub en el README, generado por el sincronizador del hub, enlaza Python, Git, SQL y Terminal y el nuevo [registro de guías relacionadas](../specs/learning-hub-foundation/related-guides.es.md). Lecciones, catálogos y la etiqueta v1.0.0 no cambian.

- Mantenimiento: el pin del consumidor offline del Learning Hub pasa de la Sprint 13 (`d1f8243`) a la release v1.0.0 (`ad01054`), para que el registry pueda fijar el contenido publicado. Las herramientas de referencia congeladas se derivan de nuevo de la v1.0.0 y los límites de contenido pasan a 4 MiB por archivo y 32 MiB en total. El contenido para estudiantes no cambia.

## 1.0.0

Primera versión estable. Notas de versión: [v1.0.0](../releases/v1.0.0.es.md). La etiqueta y el GitHub Release se crean solo después de integrar y verificar el commit de publicación.

## Historial de desarrollo (antes de 1.0.0)

- Fundación propuesta de Sprint 01B: documentación, configuración y comprobaciones iniciales de calidad. Sin publicación ni etiqueta creada.

- Fundación Sprint 01 y M00 Sprint 02 aceptados; contrato 0.2.0 y 24 archivos de lecciones localizados.
- Candidato Sprint 03 añade ocho lecciones M01 (24 archivos localizados), casos fijos aislados de archivos y regresiones; sin release ni etiqueta creada.

- Sprint 03 M01 aceptada, 24/24; candidato Sprint 04 añade siete lecciones M02 (21 archivos localizados), harness fijo de pipelines/texto y regresiones. Sin release/etiqueta.

- Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).
- Candidato Sprint 05: siete lecciones M03, 21 archivos localizados y regresiones fijas aisladas de entorno; sin release/etiqueta.
- Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).
- Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes.

- Sprint 06 cerrada el 04/12/2026, 24/24 aceptados. Main exacta firmada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifiesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, rama feature eliminada, Ruleset 28407104 intacto. CI posterior al merge intento 1: 426/426 ejecuciones unitarias (142 por runner; 102 M04, 93 M03), 48/48 pasos; 108 slots planificados, 106/106 nativos obligatorios, exactamente dos slots ilustrativos Windows PowerShell 5.1 no ejecutados (jobs B y stop-process B), 52 grupos íntegramente nativos y dos mixtos, cero fallos. CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 excepción de cobertura autorizada, no defecto reparado ni causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. Los 27 findings históricos permanecen cerrados. 117 archivos de lecciones localizadas (90 blobs anteriores idénticos), 39 publicados / 49 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoría](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

- Sprint 07A: alcance aprobado exclusivamente documental: diez IDs M05 existentes, 30 futuros archivos localizados, 300 secciones obligatorias; 49 publicados / 39 planificados y 147 archivos de lecciones son metas posteriores a la publicación, no el estado actual. Cinco escenarios representativos en cada uno de los seis entornos nativos (30 en total); programación de tareas exclusivamente documental, sin tareas persistentes. Sin cuota artificial de pruebas unitarias. Preservar seguridad, findings anteriores, los 117 blobs de lecciones, manifiesto, Standard y 0.2.0. 07B lecciones, 07C pruebas fijas y un paso CI, 07D gates reales/Codex/auditoría independiente, 07E squash autorizado por separado y cierre posterior real. Sin implementación ni release en 07A. [M05](../specs/shell-scripting-automation/README.es.md).
