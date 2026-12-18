# Hoja de ruta v1.0.0

[English](roadmap.md) · [Português](roadmap.pt-BR.md) · [Español](roadmap.es.md)

- 00 · Descubrimiento y planificación: aprobada
- 01 · Fundación y gobernanza: cerrada
- 02 · Primeros pasos: cerrada
- 03 · Archivos y navegación: cerrada
- 04 · Canalizaciones y texto: cerrada
- 05 · Entorno y configuración: cerrada
- 06 · Procesos y permisos: cerrada
- 07 · Scripts y automatización: cerrada
- 08 · CLI profesional: cerrada
- 09 · Proyectos prácticos: cerrada
- 10 · Referencia de comandos: cerrada
- 11 · Cuestionarios y retos: cerrada
- 12 · Entrevistas técnicas: cerrada
- 13 · Simulacros: cerrada
- 14 · Fundación Learning Hub: cerrada
- 15 · QA curricular final: cerrada
- 16 · Identidad visual: cerrada
- 17 · README y presentación: cerrada
- 18 · Publicación final v1.0.0: cerrada (etiqueta y Release v1.0.0 publicadas)

Integración tras la publicación requiere aprobación separada.

Sprint 01 y 01D cerradas, 24/24 aceptados. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

[Especificación Sprint 03](specs/filesystem-navigation/README.es.md).

Sprint 03 cerrada, 24/24 aceptados; 171 ejecuciones unitarias, 48 casos M01, 39 pasos, FMA-01–09 y CR-01–02 cerrados. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

[Especificación Sprint 04](specs/pipelines-redirection-text/README.es.md).

Sprint 04 cerrada, 24/24 aceptados. FMA-01–12, CR-01–04 y CI-04.01–04 cerrados. CI posterior: 225 ejecuciones unitarias, 42 grupos M02, 193 comandos fijos, 42 pasos; cero errores. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

[Sprint 05 · Variables de entorno](specs/environment-configuration/README.es.md).

Sprint 05 cerrada el 03/12/2026, 24/24 aceptados. FMA-01–15, CR-01–06, CI-04.01–04 y CI-05.01–02 cerrados (27); HOLD operativo macOS superado por reejecución aprobada. Squash PR #6, firma válida, parent único, tree aprobada intacta, rama eliminada, Ruleset 28407104 intacto. 30 publicados / 58 planificados, 90 archivos de lecciones, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A: solo alcance aprobado: nueve IDs M04 existentes, 27 futuros archivos localizados, 270 secciones, 54 grupos/108 casos principales en seis entornos nativos. Meta 39 publicados / 49 planificados tras publicación, no estado actual. Conservar 90 blobs anteriores, manifiesto, contrato 0.2.0 y Standard. 18 nuevos métodos M04 más uno curricular estiman 126 por runner / 378 agregados; recuentos reales sujetos a implementación y revisión. 06B lecciones, 06C harness/pruebas y PR candidato, 06D CI/Codex/auditoría independiente, 06E squash autorizado por separado y cierre posterior pendientes. [M04](specs/processes-permissions/README.es.md).

## Cierre oficial Sprint 06 / alcance Sprint 07A

Sprint 06 cerrada el 04/12/2026, 24/24 aceptados. Main exacta firmada `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, parent único `0647296e67c624315d83456fb3a124a9c1692f1d`, manifiesto `fe2b530c449ead6ea635b8afe00e741f0a35170c`. Squash PR #7, rama feature eliminada, Ruleset 28407104 intacto. CI posterior al merge intento 1: 426/426 ejecuciones unitarias (142 por runner; 102 M04, 93 M03), 48/48 pasos; 108 slots planificados, 106/106 nativos obligatorios, exactamente dos slots ilustrativos Windows PowerShell 5.1 no ejecutados (jobs B y stop-process B), 52 grupos íntegramente nativos y dos mixtos, cero fallos. CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 excepción de cobertura autorizada, no defecto reparado ni causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. Los 27 findings históricos permanecen cerrados. 117 archivos de lecciones localizadas (90 blobs anteriores idénticos), 39 publicados / 49 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Auditoría](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A: alcance aprobado exclusivamente documental: diez IDs M05 existentes, 30 futuros archivos localizados, 300 secciones obligatorias; 49 publicados / 39 planificados y 147 archivos de lecciones son metas posteriores a la publicación, no el estado actual. Cinco escenarios representativos en cada uno de los seis entornos nativos (30 en total); programación de tareas exclusivamente documental, sin tareas persistentes. Sin cuota artificial de pruebas unitarias. Preservar seguridad, findings anteriores, los 117 blobs de lecciones, manifiesto, Standard y 0.2.0. 07B lecciones, 07C pruebas fijas y un paso CI, 07D gates reales/Codex/auditoría independiente, 07E squash autorizado por separado y cierre posterior real. Sin implementación ni release en 07A. [M05](specs/shell-scripting-automation/README.es.md).

## Cierre oficial Sprint 07 / alcance Sprint 08A

Sprint 07 CERRADA el 04/12/2026, 24/24 aceptados. Main firmada, parent único, squash PR #8, feature eliminada, main protegida, Ruleset 28407104 intacto. Posterior al merge intento 1: 51/51 pasos, 444/444 ejecuciones unitarias (148 por runner, 426 históricas + 18 M05), 30/30 nativos M05, 68 invocaciones, seis sondas separadas, S4 6/6. M00–M04 conservados; M04 106/106 nativos obligatorios de 108 planificados, 52 grupos completos y dos mixtos; PS5.1 Jobs B y Stop Process B solo ilustrativos, no ejecutados/sin crédito, equivalentes PS7 verificados. Cero fallos obligatorios/HOLD. CR-06.01 cerrado; CI-06.01–02 PASS; CI-06.03 limitación de cobertura aprobada, no defecto reparado/causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados, sin nueva auditoría forense. OBS-07.01 aceptada como observación editorial no bloqueante; futuras ediciones de lecciones autorizadas por separado. Programación solo documental; CMD en espacio privado con escritor único, sin atomicidad frente a concurrencia hostil, atime/caché runtime excluidos, hijo directo acotado no es sandbox de código hostil.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A alcance aprobado exclusivamente documental: M06 intermedio / Mid-level, prerrequisito M05. Nueve IDs canónicos existentes, 27 futuros archivos localizados, 270 secciones ordenadas. Conservar 147 blobs anteriores de lecciones, 49 publicados / 39 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0. Metas solo tras 08B: 58 publicados / 30 planificados, 174 archivos de lecciones. S1–S4: 24 slots planificados obligatorios (Ubuntu 4, macOS 8, Windows 12), no ejecutados. S3 ciclo supervisado por harness con comprobación nativa del shell; S4 transporte textual nativo, tratamiento estructurado PowerShell y oráculo independiente Python stdlib. Herramientas opcionales documentales/manuales; Python/Git opcionales para estudiantes; sin nuevas instalaciones. Conservar 148 métodos unitarios históricos por runner y gates anteriores. 08B–08E pendientes de aprobaciones separadas.

[M06](specs/developer-tools-professional-cli/README.es.md).

## Cierre oficial Sprint 08 / alcance Sprint 09A

Sprint 08 CERRADA el 06/12/2026, AC-08.01–24 aceptados, 24/24. PR #9 squash firmado, parent único, tree aprobada idéntica, rama feature eliminada automáticamente, main protegida y Ruleset 28407104 intactos. Workflow posterior 47578859223 intento 1 SUCCESS: 462/462 ejecuciones unitarias (154 por runner; 444 históricas + 18 M06), 54/54 pasos, 24/24 slots nativos M06 obligatorios, 60 invocaciones y seis sondas. M00–M05 conservados; M04 106/106 obligatorios de 108 planificados, dos ilustrativos PS5.1 Jobs B y Stop Process B no ejecutados/sin crédito, equivalentes PS7 verificados; M05 30/30, programación documental. HOLD operativo RC08-01 superado, causa original de cancelación macOS indeterminada; sin corrección de defecto demostrada. Codex manual y automático PASS en candidato exacto, cero findings/threads; auditoría independiente 22/22. 27 hallazgos históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados; CR-06.01 cerrado, CI-06.01–02 PASS, CI-06.03 limitación aprobada, M04-01–02 PASS, M04-03 PASS condicional. OBS-07.01 y OBS-08.01 aceptadas, editoriales, pendientes de consolidación autorizada por separado; sin editar lecciones aquí. Escritor único privado, sin atomicidad frente a concurrencia hostil, exclusiones atime/caché e hijo directo acotado no es sandbox de código hostil. 174 lecciones (147 anteriores idénticas), 58 publicados/30 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0 intactos. 9/19 hitos cerrados.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

09A alcance aprobado exclusivamente documental: ocho proyectos M07 existentes (3 Junior / 3 Mid-level / 2 Senior), 24 futuros archivos localizados, 240 secciones obligatorias propuestas. Actual 58 publicados / 30 planificados y 174 blobs de lecciones; meta 66/22 y 24 archivos de proyectos solo tras materialización 09B. 40 slots nativos obligatorios planificados (Ubuntu 8, macOS 12, Windows 20), ocho combinaciones documentales sin crédito nativo, tres ejecuciones suplementarias P06 Python stdlib contadas por separado; ninguna ejecución M07 aún. 15 tareas, 24 criterios pendientes. Validación estructural específica de proyectos prevista en 09B sin cambiar contrato/schema 0.2.0; 09C un paso CI adicional, sin cuota artificial de pruebas. Conservar gates históricos, Standard, 88 IDs, 264 rutas, 154 métodos unitarios históricos por runner. 09B–09E requieren aprobaciones separadas.

[M07](specs/practical-projects/README.es.md).

## Sprint 09 · CLOSED / Sprint 10A

Sprint 09 CLOSED el 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 squash firmado, padre único, tree aprobada idéntica, rama eliminada automáticamente, main protegida y Ruleset 28407104 intacto. CI real posterior intento 1 SUCCESS: 498/498 unitarias (166 por runner), 57/57 pasos, 40/40 slots nativos M07, 170 llamadas, seis sondas shell, 40 registros de evidencia; ocho combinaciones documentales sin crédito nativo; tres grupos Python separados/nueve llamadas/tres sondas. M00–M06 conservados, M04 106/106 de 108 planificados con dos PS5.1 ilustrativos, M05 30/30 programación documental, M06 24/24. 174 lecciones anteriores más 24 archivos localizados M07/240 secciones = 198, 66 publicados/22 planificados, 88 IDs/264 rutas, Standard 0.2.0. 27 hallazgos históricos CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; causa interna CMD no aislada; OBS-07.01/OBS-08.01 OPEN no bloqueantes. Todas limitaciones previas conservadas; sin revisión de seguridad Codex separada. 10/19 hitos aceptados (incluyendo discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A solo planificación: 14 categorías M08 existentes/120 IDs de intención propuestos, 42 futuros archivos localizados, catálogo/schema canónicos independientes, 720 clasificaciones de compatibilidad planificadas, 12 slots nativos complementarios propuestos compresión/hash (2/4/6). 80 publicados/8 planificados y 240 archivos curriculares localizados son metas solo tras 10B; sin materialización M08, código o CI en 10A. 24 criterios pendientes. 10B–10E con autorizaciones separadas.

[M08](specs/command-reference/README.es.md).

## Sprint 10 · CLOSED / Sprint 11A

Sprint 10 CLOSED el 10/12/2026, 24/24 aceptados; 11/19 (57,89%). PR #11 squash firmado, árbol aprobado idéntico y padre único, rama eliminada, Ruleset 28407104 activo. Workflow real push/main 48565842873 intento 2 SUCCESS: Ubuntu/Windows intento 1 jobs 149220230702/149220230575 conservados, solo macOS intento 2 job 149262103743 repetido tras cancelación sin runner; causa interna indeterminada. 555 pruebas, 60 pasos, 12 slots M08, 52 llamadas, seis sondas shell y 12 herramientas, 800 contrastes, 38 controles Desktop, cuatro procesos/ocho expresiones suplementarias. 80/8, 240 archivos localizados, 198 blobs anteriores conservados. Limitaciones históricas conservadas; sin certificación adicional de seguridad.

Main `5909566b81e7db2a74569259e88e76c1feb6ebc8` · tree `ec2368db9b3567ba15605bec39d3a61dc9c1b043` · parent `2d37762c6d74112c6d29246b352d16b4594b3d04` · manifest `0b1179ffce69dd4ee86651de425f193afb46fdaa` · Ruleset 28407104 · [Sprint 10 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/11#issuecomment-7590910894) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48565842873/attempts/2).

11A solo planificación: 36 cuestionarios (12/12/12) y 12 retos (4/4/4), cuatro entradas M09 existentes, 12 archivos futuros localizados; 18 slots nativos obligatorios previstos (3/6/9), 54 celdas documentales/no verificadas; 24 AC pendientes. Meta solo tras publicación 84/4, 252 archivos. Sin materialización ni nueva validación en 11A; 11B–11E aprobaciones separadas.

[M09 · Sprint 11](specs/quizzes-challenges/README.es.md).

## Candidato de implementación 11B

Materializados 48 registros canónicos (36 cuestionarios, 12 retos) y 12 páginas localizadas; catálogo y schema independiente 1.0.0, comprobador de proyección determinista de solo lectura. Manifiesto 0.2.0 cambia exactamente cuatro estados de entradas (84 publicadas/4 planificadas, 252 archivos curriculares). Tres expectativas de pruebas existentes reconcilian conteos/IDs y ruta aún planificada sin cambiar número de pruebas. 18 celdas planned-native y 54 documentales/no verificadas, cero crédito nativo. Comprobaciones estructurales en memoria del subconjunto del schema emitido e inventario nominal exacto realizadas durante generación; comprobaciones Python completas, auditoría semántica, regresiones negativas y evidencia CI nativa diferidas, no afirmadas. Sin nuevo harness/workflow, merge, release ni integración. Los 24 criterios finales sujetos a evidencia y adjudicación.

[M09](specs/quizzes-challenges/README.es.md).

## Candidato de validación 11C

T10–T12 implementadas: parser JSON UTF-8 estricto (rechaza claves duplicadas, constantes/números no finitos), subconjunto del schema fijado e identidad aprobada del catálogo/manifiesto, comparación independiente del inventario de la especificación y tokens de código localizados, proyección byte a byte, corrección/rúbrica tipadas y 20 métodos unitarios discriminantes. Harness M09 fijo usa seis entornos establecidos, guardas de laboratorio propio heredadas y ejecución limitada (10 s/64 KiB muestreados por flujo); verifica bytes, identidad, inventario, estado padre y centinela externo. Solo scripts fijos confiables, sin ejecución de alumno/catálogo/Markdown. Totales previstos: 205 métodos por runner (185 conservados + 20 nuevos), 615 ejecuciones agregadas, 63 pasos CI, 18 slots, 48 llamadas de escenario (8 por shell), 18 no invocaciones protegidas, seis sondas shell y seis llamadas de sonda hash; identidades de herramientas de lectura verificadas por separado, sin contar como sondas hash. CJ01 línea exacta; CM01 flujos exactos y salida real 0/6 del hijo; CS01 SHA-256 independiente de bytes fijos, igualdad/divergencia y guarda de ausencia; sin afirmar salida nativa de divergencia CMD. 54 celdas documentales siguen no verificadas, toda evidencia de catálogo prevista/sin crédito hasta adjudicación. Sin afirmar crédito nativo o resultado real de prueba antes de logs CI. Sin nueva autorización de auditoría/merge. Pins de contratos aprobados exactos aplican al candidato Sprint 11 y requieren evolución explícita en sprints de publicación futuros.

## Sprint 11 / Sprint 12A

Sprint 11 cerrada, AC-11.01–24 PASS, 24/24. Main firmada `6edbf85703e6a05c0c773ef5c874984b39cec933`, tree aprobado `ba14c474f6c1e9d3af204861623cae0fce1885d5`, padre único `5909566b81e7db2a74569259e88e76c1feb6ebc8`, feature eliminada, Ruleset 28407104 intacto. Push/main real intento 1 SUCCESS: 618 unitarias, 63 pasos, 18 slots M09, 48 llamadas, 18 guardas, seis shell/seis registros hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones. FMA-11.01–04 CLOSED. 84/4, 252 archivos, 48 evaluaciones. [Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/12#issuecomment-7633595905) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48866084130).

12A solo planificación: 24 preguntas técnicas abiertas 8/8/8; manifiesto tiene una entrada technical-questions y tres páginas reservadas (nueve secciones localizadas de nivel, no nueve archivos); 24 registros documentales/manuales, cero nuevos slots nativos. Actual 84/4, 252 archivos; meta 85/3, 255 solo tras 12B. 24 AC esperan evidencia final, 12B–12E autorizaciones separadas. Progreso 12/19 (63,16%).

[Sprint 12](specs/technical-interviews/README.es.md).

## 12B · Implementation candidate

12B materializa 24 registros abiertos 8/8/8, con enunciados, respuestas modelo, errores comunes, profundizaciones y cuatro anclas humanas específicas C/J/V/S localizados completos. Tres páginas reservadas exactas, nueve secciones de nivel y 72 apariciones localizadas; 52 IDs fuente publicados distintos (conceptos canónicos EN inspeccionados, 156 rutas de locale comprobadas). 24 documentales/manuales, cero slots nativos/crédito nuevo. Rúbrica 0/1/2 por dimensión, 0–8, 7–8 satisfactorio/5–6 revisar/0–4 insuficiente y veto crítico. Catálogo/schema independiente 1.0.0; renderer solo lectura reutiliza helpers de ruta confiable/JSON estricto. Manifiesto cambia exactamente un estado; 85/3, 255 archivos, 72 evaluaciones materializadas. 252 blobs curriculares y catálogo/schema/proyecciones previos intactos. Validador previo cambia solo pin manifiesto y recuento 84→85; pruebas curriculares actualizan entrada/recuento y seleccionan simulacro aún previsto para colisión; métodos conservados. Comprobaciones estructurales/subset schema y tokens de código localizados en memoria, sin ejecución Python/CI integral ni auditoría semántica final independiente afirmada; 12C–12E pendientes. Sin PR, merge, release ni Sprint 13.

Catalog `d1d5b1cf76328591801b3fe105acdc059729c21a` · Schema `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` · Renderer `ca7c372c58ef2b67e7f54c0aa268bd36376fecd9` · Manifest `e51a3c2ae548bd2e3ddbfe71d490dc73fa92b3d1`.

## Sprint 12 closure / Sprint 13A

Sprint 12 CERRADA, 24/24 PASS. Squash firmado PR #13, tree idéntico, padre único, rama eliminada, Ruleset 28407104 activo/cero bypass. Push/main real intento 1 SUCCESS: 642/642 pruebas (214 por runner; 618 históricas +24 entrevistas), 63/63 pasos, 18 slots M09, 48 llamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones. 252 archivos previos intactos, 255 actuales, 85/3, 72 evaluaciones, 24 entrevistas documentales/manuales, cero crédito nativo. OBS-12.01 no bloqueante; límites históricos conservados. 13/19 cerradas.

Main `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Tree `c92990170254745c7d8f5fe978f6655f90e2b5b1` · Parent `6edbf85703e6a05c0c773ef5c874984b39cec933` · Ruleset 28407104 · [Sprint 12 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/13#issuecomment-7641303436) · [push/main 48912028957](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48912028957) · attempt 1 SUCCESS · 24/24 · 13/19.

13A solo documental: tres mocks Standard MI-J01/MI-M01/MI-S01, 30/45/60 min, tres rondas por mock, nueve rutas reservadas, rúbrica humana C/J/V/S 0–24, veto crítico, documental/manual, cero slots/crédito nativo. 85/3 y 255 archivos siguen actuales; 88/0, published global, 264 archivos, 75 evaluaciones son metas solo de 13B. 24 AC pendientes de evidencia; 13B–13E autorización separada. Sin implementación, PR, release ni integración.

[Sprint 13](specs/mock-interviews/README.es.md).

## Cierre Sprint 13 / Sprint 14A

Main `d1f8243e1acb9c6f2630a34e87d372445599c660` · Tree `29a02edd279ab2e7206144dfac0aeb6f593953a3` · Parent `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Ruleset 28407104 · PR #14 MERGED · AC-13.24 7650246463 · AC-13.23 7644872738 · FMA-13.01-R2 7644603669 · CI 48933483400 attempt 1 SUCCESS.

Evidencia histórica reutilizada, no reejecutada: 669/669 ejecuciones unitarias (223 por runner), 63/63 etapas, 18 slots M09, 48 llamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones; nueve proyecciones Python, 27 rondas, 108 anclas, 189 enlaces, 35 fuentes/105 rutas. 24/24 Sprint 13; proyecto 14/19 (73,68%). Todos AC abajo pendientes de evidencia, alcance 14A solo candidato.

14A solo documental: proponer lock externo inmutable del guía, consumidor de referencia offline confiable, contrato/handoff localizados y validación discriminante, con pin real Sprint 13; sin lock activo registry/site ni release. Conservar 264 archivos, 75 evaluaciones más ocho proyectos, cinco catálogos/schemas existentes, validadores y harnesses. 14B–14E autorizaciones separadas.

[Sprint 14A](specs/learning-hub-foundation/README.es.md).

## Cierre Sprint 14 / Sprint 15A

Main `5efb1615bc86330c8740594371e025d20c4ded6d` · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Parent `d1f8243e1acb9c6f2630a34e87d372445599c660` · Ruleset 28407104 · PR #15 MERGED · [Closure 7658837715](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658837715) · [AC-14.23 7658542331](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658542331) · [FMA R4 7658487704](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658487704) · [RC14-07 7657727106](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7657727106) · [push/main 49017621626](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49017621626) attempt 1 SUCCESS.

Sprint 14 CERRADA 24/24; firma, tree exacta, padre único, eliminación automática y protección confirmados. Progreso 15/19 (78,95%). 840/840 (223 historical + 57 Sprint14 per runner, 669 + 171 aggregate), 63/63; Ubuntu 150771381315, macOS 150771381034, Windows 150771381374. 264/264 curricular SHA/mode, 11 pinned blobs, 5 catalog/schema pairs, 36 historical scripts/tests. Reference pin 432/128/6083711; 390 schema-only, 27 contextual, 51 prior, 27 title, 36 nested and 45 entity negatives; 48 nested extractions, 36 entity target entries/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help, exact projections, independent reader, synthetic A-B-A. M08 12/52; M09 18/48/18/6/6; 800 PS, 38 Desktop, 4 processes/8 expressions. Seven Sprint14 threads resolved.

15A solo planificación: QA semántico trazable de 10 módulos/88 IDs/264 archivos, 75 evaluaciones/ocho proyectos, 120 intenciones/720 variantes, reutilización de evidencia y hallazgos controlados. 24 AC pendientes; 15B auditoría en lectura, 15C correcciones/PR autorizados por separado, 15D auditoría independiente, 15E squash protegido y cierre posmerge real. Sin edición curricular, repin, runtime/crédito nativo nuevo, activación registry ni release. OBS y salvedades conservadas.

[Sprint 15A](specs/final-curriculum-qa/README.es.md).

## Cierre de Sprint 15 / Sprint 16A

Sprint 15 CERRADA 24/24. Main `c2a9fd836f039998d2fcf50516a7ca3b32730a21` · tree `eea883c402b65cde19d8d084d236c9fc8c4e4676` · parent único `5efb1615bc86330c8740594371e025d20c4ded6d` · firma válida · squash PR #16, rama eliminada, Ruleset 28407104 sin cambios · push/main 49795490541 intento 1 SUCCESS, 852/852 (284 por runner), 63/63 · [Cierre 7770864806](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770864806) · [FMA-15.01 7770119509](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770119509). 33/33 hallazgos de QA corregidos; referencia fijada juzgada por tooling congelado de Sprint 14; lock, contrato 0.2.0 y schemas sin cambios; sin nuevo crédito nativo. Progreso 16/19 (84,21 %).

16A solo especificación: dirección aprobada (geometría de la marca madre, glifo de prompt de terminal), acento Terminal `#17C964` en oscuro y dos tokens claros propuestos, 22 exports propios más badges compartidos copiados, 24 AC pendientes. 16B–16E con aprobaciones separadas.

[Sprint 16A](specs/visual-identity/README.es.md).

## Sprint 16B / 16C

16B: 22 exports deterministas y 12 copias compartidas byte por byte; lámina final aceptada por el mantenedor el 16/12/2026. El símbolo claro usa los tokens existentes de la marca madre `#007D80` y `#06111F` (precedente Git V1); `#0E7A3C` es el único token nuevo, pendiente de aceptación en el Brand Book. Logotipo 1000 × 300 sigue la submarca Git. 16C: validador de assets solo con biblioteca estándar y pruebas discriminantes; Draft PR. 16D y 16E requieren aprobación separada. [Procedencia de los assets](specs/visual-identity/asset-provenance.json).

## Cierre de Sprint 16 / Sprint 17

Sprint 16 integrada como main `5e88de9f` (PR #17), cerrada 24/24 después de que el job macOS posmerge se ejecutara en el intento 5 del run 49830778163 (intentos 1–4 sin runner alojado). La Sprint 17 alinea los tres README con la presentación Learning Hub. [Sprint 17](specs/repository-presentation/README.es.md).

## Sprint 18

Notas de versión, changelog 1.0.0 y estado 1.0 en el README; la etiqueta y el GitHub Release siguen al merge y la verificación. [Sprint 18](specs/final-release/README.es.md) · [Notas de versión](releases/v1.0.0.es.md).

## Después de la 1.0.0: pin del consumidor del Learning Hub

El pin de referencia del consumidor pasa a la release v1.0.0 (`ad010546dc290acd07c55f0fdb5ef0ecab6fe8ae`, tree `dc4195f0`): 535 archivos, 140 directorios, 18503519 bytes. Las herramientas de referencia congeladas se derivan de nuevo de la v1.0.0, y los límites pasan a 4 MiB por archivo y 32 MiB en total. El registro en el registry sigue en el repositorio del Learning Hub. [Handoff](specs/learning-hub-foundation/handoff.es.md).
