# Sprint 15B · Checkpoint parcial 1 de QA semántico

[English](qa-report.md) · [Português](qa-report.pt-BR.md) · [Español](qa-report.es.md) · [QA ledger](qa-matrix.json) · [Specification](README.es.md)

Audit HEAD `37e943ed0fa999314226dd96e5cf208bfa52df61` · Tree `672a115c9a9e899091d707ecc9c1c883913d069a` · Signed main `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 active / zero bypass. 2026-12-12. Gate B HOLD.

## Cobertura

Checkpoint parcial, NO aprobación del Gate B. Textos íntegros de 78/264 archivos (26/88 tríos, 29,55%) inspeccionados en esta ronda; 186 archivos/62 tríos no leídos. Ningún PASS semántico final asignado, pues reconciliación de fuentes/compatibilidad por afirmación sigue incompleta. M00/M01 cobertura textual completa, no certificación final. Inventariados 88/264 registros ruta/blob/modo, 120/720 comandos/variantes, 75 evaluaciones, ocho proyectos, 11/87 relaciones ordenadas. Doce quizzes Junior, enunciados/respuestas/explicaciones en tres idiomas y respuestas tipadas comprobadas (B,D,A,C,D,B,A,C,false,true,7,command -v printf); algunas páginas fuente pendientes. Una intención/seis variantes y registro CJ01 inspeccionados en catálogo por separado, proyecciones pendientes. Sin auditoría completa de páginas M08 ni evaluaciones restantes. Tres observaciones menores, ningún major/blocker establecido en recorte leído; resto desconocido es HOLD, no auditoría limpia.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 1/9 | 3/27 | 24 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 26/88 | 78/264 | 186 |

## Hallazgos iniciales

### QA15-001 · MINOR · m04.stop-process

Sección: Ejemplos; EN/PT-BR/ES. Observado: Etiqueta práctica de job propio PowerShell 5.1/7 sigue instrucción explícita de solo leer en 5.1. Esperado: Práctica PS7 inequívoca; 5.1 solo ilustración. Oráculo: docs/roadmap.md Sprint 06 closure; CI-06.03; 106/106 required of 108; two PS5.1 illustrations. Propuesta mínima: Alinear etiqueta con salvedad existente; sin cambiar código/crédito.

- `modules/m04/stop-process/README.md` · `e832e60c45eca8fc99c4680cdd8706afb7e09408`
- `modules/m04/stop-process/README.pt-BR.md` · `743b9dbbf9c82ad983f49bce4c8c041e1b10ed2f`
- `modules/m04/stop-process/README.es.md` · `5418df10c7924c4f9d9eb504e8fac17b48300b66`

Status: OPEN_PENDING_DISPOSITION.

### QA15-002 · MINOR · m06.local-app

Sección: Resultados esperados / Actividad guiada; EN/PT-BR/ES. Observado: S3 descrito como futuro/planificado pese a Sprint 08 cerrada. Esperado: Separar ejemplo del estudiante de harness S3 representativo ya homologado, sin afirmar ejecución de fragmentos. Oráculo: docs/roadmap.md Sprint 08 closure; PR #9; push/main 47578859223; 24/24 M06 slots; docs/specs/developer-tools-professional-cli/README.md S3. Propuesta mínima: Actualizar solo lenguaje temporal y referencia de evidencia; reconciliar OBS-08.01 en revisión consolidada; sin reabrir hallazgo histórico.

- `modules/m06/local-app/README.md` · `93b8a29d71c7055d8bb51bbc25fdc090d0fbae8a`
- `modules/m06/local-app/README.pt-BR.md` · `c210426119b5d01927d6fe710e394a884810349a`
- `modules/m06/local-app/README.es.md` · `b43f70c06b93dc37faee7de517381c8c161324b3`

Status: OPEN_PENDING_DISPOSITION.

### QA15-003 · MINOR · m07.backup-restore-utility

Sección: Requisitos; EN/PT-BR/ES. Observado: Lenguaje de planificación 09B/evidencia futura 09C persiste; cuatro slots nativos P05 etiquetados planificados. Esperado: Separar planificación histórica de CI representativo homologado; mantener práctica manual y dos combinaciones documentales. Oráculo: docs/specs/practical-projects/README.md P05; Sprint 09 closure 7485729636; workflow 47843765700; 40/40 required native project slots. Propuesta mínima: Aclarar tiempo/estado y referenciar evidencia; no promover ejemplos manuales/documentales. Auditar otros proyectos antes de consolidar alcance.

- `projects/backup-restore-utility/README.md` · `090b4589a3b10cc7ae9643f110c0ff0149a88b9d`
- `projects/backup-restore-utility/README.pt-BR.md` · `e44205f8b68b01643e5d779c4da67f76217b1104`
- `projects/backup-restore-utility/README.es.md` · `0cda4a0a072aec8ddd1c9ffac0072bd393320131`

Status: OPEN_PENDING_DISPOSITION.

## Evidencia reutilizada (no reejecutada)

Sprint14 closure 7658837715, FMA R4 7658487704, RC14-07 7657727106, push/main 49017621626 attempt 1 SUCCESS, jobs 150771381315/150771381034/150771381374, 840/840 and 63/63; 264 curricular SHA/mode, 11 blobs, five pairs, 36 historical scripts/tests; reference pin 432/128/6083711, exact projections, A-B-A, independent reader, 390 schema-only, 27 contextual/51 prior/27 title/36 nested/45 entity negatives, 48 nested extractions, 36 targets/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help; M09 18/48/18/6/6, M08 12/52, 800 PS, 38 Desktop, 4 processes/8 expressions; seven resolved threads. OBS-07.01/08.01/12.01/13.01; CI-06.03; two PS5.1 illustrations; CMD ver/file metadata; scheduling documentary; no WSL/Git Bash/emulator credit; local_only/manual/documentary/unverified, single writer, atime/cache exclusion, synthetic rollback, cooperative deadline, bounded reference grammar.

## Pendientes y frontera de autorización

Completar 62 tríos restantes en 15B, priorizando R1, mapear todas afirmaciones a evidencia exacta o estado documental; reconciliar 120/720 y 75 registros con proyecciones localizadas e IDs fuente, adjudicar OBS previas sin reabrir hallazgos cerrados. Actualizar matriz acumulativamente, conservar observaciones y asignar IDs estables a nuevos hallazgos. Sin 15C hasta cobertura completa y disposición consolidada aprobada. Sin ejecución arbitraria ni repetir CI. Sin cambios curriculares, lock, scripts, specs, roadmap ni externos en este checkpoint. Revisión parcial del asistente, no aceptación humana independiente.

## Checkpoint 2 · continuación acumulativa

HEAD `c6e9ebc24c1d23f1f90bb188ae9ed19f5bbb71c0` · Tree `ecac376857e3bcf82f671a7ffb22e3149c4fa1d6` · Previous matrix `9960b238537da27f8f0572f1ef599b83aebed6f0` · 2026-12-12 · Gate B HOLD.

Leídos los 24 archivos M04 antes no leídos (ocho tríos), total 102/264 archivos y 34/88 tríos (38,64%); M00/M01/M04 con cobertura textual íntegra, no certificación semántica. Restan 162 archivos/54 tríos. Comprobados blob/mode baseline y anterior/índice/siguiente localizados en nuevas filas; prerrequisitos coinciden con manifiesto por inspección, y se comprobaron todos los destinos locales de identity, system-info, error-diagnostics y troubleshooting. Asociación nativa exacta por afirmación sigue PENDING. Ningún PASS semántico final; conteos de comandos, evaluaciones y proyectos sin cambios desde checkpoint 1.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 34/88 | 102/264 | 162 |

### Nuevos hallazgos (MINOR, abiertos)

**QA15-004 · m04.jobs · R1/R3**

Salvedad explícita de solo lectura PS5.1 en línea 25 seguida de etiqueta imperativa combinada PowerShell 5.1/7 en línea 27. Práctica solo PS7; PS5.1 ilustración heredada sin crédito nativo. Aclarar etiqueta combinada; preservar seguridad/propiedad/timeout y salvedades CI; sin código ni promoción de cobertura.

- `modules/m04/jobs/README.md:25–27` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:25–27` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:25–27` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`

**QA15-005 · M04 · R3/R4**

Ocho lecciones M04 recién leídas describen seis entornos como planificados por separado, pese a Sprint 06 cerrada; fragmentos exactos siguen correctamente didácticos. Distinguir planificación histórica de evidencia nativa obligatoria representativa completada, conservando dos excepciones PS5.1 y sin crédito de fragmentos exactos. Aclarar lenguaje temporal y enlazar cierre en ocho tríos confirmados; inspeccionar demás ocurrencias antes de aprobar alcance consolidado; sin cambiar ejemplos ni estado de evidencia.

- `modules/m04/processes/README.md:19` · `857a241cec0476bd2a5585e82b84a3d8d4aca368`
- `modules/m04/processes/README.pt-BR.md:19` · `877042409e8333b8edfacf08401ae5f125b6942e`
- `modules/m04/processes/README.es.md:19` · `118ecccd8bd60b49b8e1ed91aca45fa8ac33e3b0`
- `modules/m04/jobs/README.md:19` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:19` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:19` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`
- `modules/m04/permissions/README.md:19` · `0ec2a24c3c97708063e742c119166bef75828bcc`
- `modules/m04/permissions/README.pt-BR.md:19` · `f777e6c30844bd9e12cd928edf3fa31645e99614`
- `modules/m04/permissions/README.es.md:19` · `77ed80c5de131b42ea1bc26d95dceabd5923596b`
- `modules/m04/identity/README.md:19` · `ce0676169a1490bd14c827d3cace4fabfab110a8`
- `modules/m04/identity/README.pt-BR.md:19` · `d9e9d1d7538ad8af5a5ea5872adb9962ae565aba`
- `modules/m04/identity/README.es.md:19` · `b5867cf62ef04ac9f8018c97ad9eda791f008c2c`
- `modules/m04/system-info/README.md:19` · `80029a9badaffc851104ae8140fe92523d177514`
- `modules/m04/system-info/README.pt-BR.md:19` · `ea2f5696cd04ad6b875f3083eea5eedb715450f8`
- `modules/m04/system-info/README.es.md:19` · `05e50fee419c89f0f0c7bfea9dc74d5fa09ec4d5`
- `modules/m04/network-diagnostics/README.md:19` · `d4e797f944b6beb146934e8aac36615ead1a32c2`
- `modules/m04/network-diagnostics/README.pt-BR.md:19` · `683f2ea69a91eb0391b08eb94df84d6a07051f8c`
- `modules/m04/network-diagnostics/README.es.md:19` · `cb0e26ebd4eb4856a86291023595d5a14a5e30c5`
- `modules/m04/error-diagnostics/README.md:19` · `e8490897acd2a91be502cf88c97e7cc1e8f77550`
- `modules/m04/error-diagnostics/README.pt-BR.md:19` · `ea44682fed89e5baf2b0d3ea52f316c777ea5cc2`
- `modules/m04/error-diagnostics/README.es.md:19` · `ed49e6da553ed42855c927668a6e5ce672c9a846`
- `modules/m04/troubleshooting/README.md:19` · `00d5c468ce59ad19352764b840bfd5a4ac03f403`
- `modules/m04/troubleshooting/README.pt-BR.md:19` · `2ab06307ad2428f790efa8c25c7d769a576b567e`
- `modules/m04/troubleshooting/README.es.md:19` · `464b00509e5a0f3670ce1efa088e993699eb2066`

Oracle / Oráculo: docs/roadmap.md:47, Sprint 06 closure 7411108247, push/main 47329622119; CI-06.03; 106/106 mandatory of 108, Jobs B and Stop Process B PS5.1 illustration only; PS7 equivalents verified (roadmap:53).

Restan filas NOT_READ de matriz y dimensiones semánticas pendientes, incluso 120/720 intenciones/variantes, 75 evaluaciones, ocho proyectos; reconciliar OBS-07.01/08.01/12.01/13.01. CI-06.03 confirmada por roadmap líneas 47/53 como excepción autorizada, no reabierta; sin reparación histórica ni nuevo crédito nativo. Sin cambios curriculares, PR, merge ni reejecución. Gate B HOLD; sin autorización 15C.

## Checkpoint 3 · continuación acumulativa

HEAD `ce8efdf52c8f7be5025402f8c189019574bf7291` · Tree `db7c7dbedb82db5f8e333b5d075978485e5f64cb` · Prior matrix `2826e6248d4d7980ca5cec0c43ddfb5f24daf325` · 2026-12-12 · Gate B HOLD.

27 archivos antes no leídos (nueve tríos) inspeccionados, total 129/264 archivos, 43/88 tríos (48,86%); M00–M04 cobertura textual completa, no aceptación semántica final. Restan 135 archivos / 45 tríos. Los 264 caminos/blob/modos curriculares coinciden con baseline firmada. Nuevas filas contienen nombres de secciones, notas semánticas iniciales, inspección de navegación/prerrequisitos localizados y localizadores de grupos representativos de scripts. Comprobación íntegra de enlaces y asociación nativa por afirmación pendientes. Cierre M02 7317290662, 42 grupos/193 comandos fijos; M03 7380125111, 42 grupos/84 comandos/6 hijos anidados y 12 órdenes FMA-15. Sin ejecución arbitraria ni crédito nativo nuevo.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 43/88 | 129/264 | 135 |

### Nuevos hallazgos (MINOR, abiertos)

**QA15-006 · m03.path-variable · R2/R3**

Línea 31 ES omite las dos órdenes nativas de búsqueda por entorno probado; EN/PT distinguen casos fijos de edición manual y rutas mostradas. Descripción equivalente de evidencia delimitada, sin crédito universal ni de fragmentos manuales. Alinear solo frase ES de evidencia con EN/PT; conservar salvedades manuales y código.

- `modules/m03/path-variable/README.es.md:31–31` · `cbb61aa3a32a18c2a978f671a1f85f89c4d3f455`

Oracle / Oráculo: docs/specs/environment-configuration/README.md:9,52,54,78; 12 FMA-15 native lookup orders; closed Sprint05 7380125111; no reopened FMA.

**QA15-007 · m03.aliases · R1/R4**

Línea 19 exige CMD no interactivo comprobado como laboratorio PATH; línea 25 presenta m03-probe.cmd aislado sin reiterar contexto de ejecución. Mantener explícito transporte no interactivo comprobado ya exigido en punto de ejecución; sin crédito DOSKEY interactivo. Aclarar línea 25 con referencia a ejecución no interactiva comprobada, manteniendo guarda e intención; tres idiomas.

- `modules/m03/aliases/README.md:19–25` · `948da15aac2a922f00f815a863e964c90c85ff29`
- `modules/m03/aliases/README.pt-BR.md:19–25` · `f31a24d8d909acd69d72e09fb3096946c5a9b5c6`
- `modules/m03/aliases/README.es.md:19–25` · `31f80232df2a0372160e504f3604950f3ba82644`

Oracle / Oráculo: m03.path-variable Examples lines 27/31; docs/specs/environment-configuration/README.md:9,52 (FMA-15); no historical defect reopened.

Estado histórico no bloqueante OBS-07.01/08.01 y OBS-12.01 confirmado en roadmap, disposición de contenido pendiente; OBS-13.01 pendiente. CI-06.03 conservada como limitación autorizada. Ningún hallazgo histórico reabierto. Siguen pendientes 120/720 comandos, 75 evaluaciones y dimensiones de ocho proyectos, con lecturas iniciales intactas. Gate B HOLD; sin autorización 15C.

## Checkpoint 4 · continuación acumulativa

HEAD `53738307a0dd3cfb1965a5eda3fdbec7a80485cc` · Tree `14bdaf3edd96d7bd86f429cfaecdd5265824f30c` · Prior matrix `662313eccd1f1108016dbeacbab48da7dc67b72c` · 2026-12-12 · Gate B HOLD.

51 archivos antes no leídos (17 tríos) inspeccionados; 180/264 archivos, 60/88 tríos (68,18%); M00–M06 cobertura textual completa, no aceptación semántica final. Restan 84 archivos/28 tríos. Todos los 264 caminos/blob/modos curriculares coinciden con baseline firmada. Localizadores representativos M05 S1–S5 y M06 S1–S4 registrados; 30/30, 68 invocaciones, seis sondas, S4 6/6; 24/24, 60 invocaciones, seis sondas respectivamente son históricos, no reejecutados. Programación documental; GUI/Git/runtimes opcionales sin promoción. Asociación por afirmación y enlaces exhaustivos pendientes.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 60/88 | 180/264 | 84 |

### Nuevo hallazgo

**QA15-008 · MAJOR · R2/R3 · CMD status**

Ejemplos CMD expanden %ERRORLEVEL% inmediatamente, pero no exigen ausencia de variable homónima ni extensiones habilitadas. En hijo desechable confiable que herede ERRORLEVEL, el estado mostrado puede no corresponder al comando. Establecer precondiciones del estado dinámico antes de operación observada o usar mecanismo verificado que discrimine éxito/fallo; no mostrar valores heredados previos. Autorización separada: aclarar/limpiar solo marcador nombrado en CMD desechable antes de operación, exigir extensiones verificadas; regresión positiva/negativa enfocada solo si aprobada. Comprobar patrón en otros lugares antes de consolidar alcance, sin reabrir hallazgo histórico.

- `modules/m06/tool-discovery/README.md:32–34` · `21b67be3377aa8e347ec2c974f8efe4498eaa5f2`
- `modules/m06/tool-discovery/README.pt-BR.md:32–34` · `3fa8c735fb47289e418cd3a39081268591ff0ba8`
- `modules/m06/tool-discovery/README.es.md:32–34` · `db8118bff51026813c0cab249be476f458335ee3`
- `modules/m06/workspace-layout/README.md:34–36` · `50ffcca5985d7fb1b94e4f8a5dbf8e9e1664932b`
- `modules/m06/workspace-layout/README.pt-BR.md:34–36` · `f0fc8019a54785d50af6860b8522516f21c64f37`
- `modules/m06/workspace-layout/README.es.md:34–36` · `e323c49a91993519b2a941bc642d86c48bfe25a9`
- `modules/m06/reproducibility/README.md:30–30` · `7441e5e7dbce82d6fd81a738a824edf9f262e4bf`
- `modules/m06/reproducibility/README.pt-BR.md:30–30` · `52f79f6139377e786f8cfb27770059e5ea7251aa`
- `modules/m06/reproducibility/README.es.md:30–30` · `c91de366ec6b63663d263a081ff0a477f9867193`

Oracle / Oráculo: Microsoft Learn if documentation, https://learn.microsoft.com/windows-server/administration/windows-commands/if (command extensions and ERRORLEVEL shadowing); m03.environment Examples line 19 (child inherits environment); m05.error-handling Examples lines 40–42 (clears ERRORLEVEL before call). Source inspection only, no native reproduction.

OBS históricas reconciliadas, permanecen abiertas para consolidación autorizada por separado: OBS-07.01 (7416346426), cinco tríos M05 confirmados con lenguaje futuro; OBS-08.01 (7427145409), seis tríos M06, QA15-002 subconjunto local-app; OBS-12.01 (7637830586), concordancia de género TM07 PT-BR, registro canónico 14, proyección línea 351; OBS-13.01 (7643751257), MI-S01-R3 dos runners exitosos frente a concluidos, registro canónico 2 ronda 2, tres proyecciones línea 63. Caminos/blobs/localizadores y alcance mínimo en matriz. Lecturas dirigidas M09 no cuentan como completas. Ningún hallazgo histórico reabierto. CI-06.03 conservada. Restan 120/720 comandos, 75 evaluaciones, ocho proyectos y dimensiones semánticas pendientes; Gate B HOLD, sin 15C.

## Checkpoint 5 · continuación acumulativa

HEAD `afce7bb5f269a8acc6f958ad667943d1efc80ae3` · Tree `e488d5ca876cb315d6434056c06e97240003cf31` · Prior matrix `9fd5a015415d4f6398b5f4f1ff62203a15fde188` · 2026-12-12 · Gate B HOLD.

21 archivos antes no leídos (siete tríos) inspeccionados; 201/264 archivos, 67/88 tríos (76,14%), M00–M07 cobertura textual completa. Ocho proyectos leídos; 240 secciones, 189 enlaces locales resueltos, 24 comprobaciones de prerrequisitos localizados, 216 ítems de rúbrica y 24 sumas 100. Aserciones representativas P01–P08 localizadas en m07_smoke.py; cierre 7485729636/run 47843765700: 40/40 slots, 170 llamadas, seis sondas, ocho combinaciones documentales, P06 tres grupos Python/nueve llamadas/tres sondas separados. Sin ejecución nueva ni certificación del estudiante.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 8/8 | 24/24 | 0 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 67/88 | 201/264 | 63 |

QA15-003 consolidado en ocho proyectos (líneas 23–25 de cada locale), más P06 línea 46; mismo MINOR, no siete hallazgos nuevos. Conservar límites manuales/documentales.

QA15-008 MAJOR ampliado: ejemplos de expansión porcentual en M00 exit-status, M02 filter-text, M04 jobs/stop-process/error-diagnostics y variante explícita CMD M08, además de tres tríos M06 previos (nueve tríos/27 archivos). Cribado dirigido de 88 rutas EN, líneas localizadas relevantes y registros canónicos. Orientaciones P06 y CJ01/CM01/TJ05 identificadas por separado; resultado CMD compartido en 93 variantes es revisión de texto común, no 93 defectos. M05 error-handling limpia marcador; sin reproducción nativa.

- `modules/m00/exit-status/README.es.md:19–19`
- `modules/m02/filter-text/README.es.md:51–51`
- `modules/m04/jobs/README.es.md:23–23`
- `modules/m04/stop-process/README.es.md:23–23`
- `modules/m04/error-diagnostics/README.es.md:23–23`
- `command-reference/scripting-control/README.es.md:162–168`

### Nuevo QA15-009 MINOR

Las dos variantes documentales PowerShell leen LASTEXITCODE nativo Int32, pero texto de resultado ps heredado describe éxito/errores de cmdlet, ErrorAction Stop y Booleano falso, no interpretación de estado nativo. Intención/explicación los distinguen correctamente. Resultado específico del comando nativo fijo inmediatamente anterior y código definido por programa; distinguir $? de cmdlet por separado. Aclarar resultado canónico de estas dos variantes sin debilitar orientación general de cmdlets ni cambiar estado documental. Evaluar impacto de esquema/renderizado antes de cambio autorizado por separado.

`command-reference/scripting-control/README.es.md:169–181` · `704af66e5944f53d501a488d350e1f9c3021f2d6` · `curriculum/command-catalog.json /records/106/variants/4,5` · `/outcomeDescriptions/ps`.

63 archivos/21 tríos no leídos (M08 42, M09 21). Dos intenciones canónicas/12 variantes leídas inicialmente, segundo bloque de tres proyecciones dirigido; tres campos de evaluaciones inspeccionados, sin aceptación íntegra adicional. Ocho proyectos con lectura/asociación de fases, aceptación semántica final pendiente; sin asociación completa por afirmación ni cribado exhaustivo de todos locales. Cuatro OBS y CI-06.03 conservadas. 264 SHA/modos curriculares coinciden con baseline. Gate B HOLD, sin 15C.

## Checkpoint 6 · confrontación canónica de Command Reference

HEAD `2e10cd0367c44085e6ac91b526e568e4176688e6` · Tree `0bf570e36972dcc2dd01b21aee80cd8cc2ce55db` · Prior matrix `ddefa95e28958816c67813a0e2e60a70a664bfbf` · 2026-12-12 · Gate B HOLD.

42 proyecciones M08 comparadas: reconstrucción y confrontación íntegra de secciones generadas Operaciones desde campos canónicos localizados y campos de variantes, ignorando whitespace final; cuatro encabezados, objetivos, alcance, destinos de enlaces locales y enlaces vecinos esperados comprobados. Sin divergencia de operación, 453 ocurrencias de enlaces locales resueltas. Catálogo 120 intenciones, 720 variantes únicas, Evidence Map 720/720 coincidencias de identidad/entorno/sintaxis/estado/crédito; 720 ejemplo=sintaxis y efecto coincidentes; todas las fuentes existen. Estado: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Campos históricos comando/run/job/commit/oráculo/decisión coinciden 24/24, 20 de run 48083642831 y cuatro de 48214033410. Sin relectura de logs o ejecución, sin crédito nuevo.

| Category | Intents | Variants | Projections | Local links |
| --- | ---: | ---: | ---: | ---: |
| m08.command-discovery | 8 | 48 | 3/3 | 27 |
| m08.filesystem-navigation | 12 | 72 | 3/3 | 33 |
| m08.file-management | 10 | 60 | 3/3 | 33 |
| m08.file-search | 8 | 48 | 3/3 | 30 |
| m08.text-processing | 10 | 60 | 3/3 | 36 |
| m08.streams-pipelines | 8 | 48 | 3/3 | 33 |
| m08.environment-config | 8 | 48 | 3/3 | 36 |
| m08.process-job-control | 8 | 48 | 3/3 | 33 |
| m08.permissions-identity | 8 | 48 | 3/3 | 30 |
| m08.system-resources | 8 | 48 | 3/3 | 27 |
| m08.network | 8 | 48 | 3/3 | 27 |
| m08.archive-integrity | 8 | 48 | 3/3 | 27 |
| m08.scripting-control | 8 | 48 | 3/3 | 42 |
| m08.developer-workflows | 8 | 48 | 3/3 | 39 |
| Total | 120 | 720 | 42/42 | 453 |

QA15-008: 93 consumidores de resultado CMD compartido, variante explícita registro 106/3 ya identificada. QA15-009: 206 consumidores de resultado PS compartido, variantes explícitas 106/4 y 106/5 confirmadas; ninguno de esos totales representa cantidad de defectos. Conservar descripciones correctamente acotadas. QA15-010 y QA15-011 son MINOR de precisión condicional/documental.

### QA15-010 · MINOR · R1/R2

CMD set CLI_DEMO y set CLI_ consultan prefijos, no una lista de nombres exactos. Fixture ficticio aislado identifica dos variables, pero no excluye expresamente otros nombres coincidentes; read-env pide distinguir ausente de vacío sin expresar la limitación del ejercicio CMD. Brecha condicional, sin evidencia de divulgación real.

Exigir conjunto ficticio exclusivo de prefijos verificado (o lectura exacta protegida), mantener prohibición de datos reales y distinguir limitación CMD ausente/vacío.

Aclarar dos variantes CMD y precondiciones del fixture en fuente canónica; mantener documentary/none; regenerar tres proyecciones solo tras autorización separada. Sin inspección del entorno real.

Oracle: Microsoft Learn set command, https://learn.microsoft.com/windows-server/administration/windows-commands/set_1 (prefix listing and set NAME= removal); M03 environment child inheritance; P03 explicit allowlist, fixed fictional fixture and CMD missing/empty distinction.

`command-reference/environment-config/README.es.md:52–58` · `1feccd66843f5c4ae054861e3ee0101103742d67`

`command-reference/environment-config/README.es.md:217–223`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/56/variants/3`, `/records/59/variants/3`.

### QA15-011 · MINOR · R2/R3

Las seis variantes opcionales git status --short se rotulan solo lectura, pero git status puede refrescar y escribir metadatos de caché del índice por defecto. Repositorio desechable aislado y restricción sin red permanecen; ninguna mutación observada en esta auditoría.

Distinguir inspección de working tree/contenido staged del refresco opcional de metadatos del índice; no prometer ausencia de escritura byte a byte.

Aclarar efecto y cautela canónicos solo de esta intención; evaluar invocación no-optional-locks por separado si necesaria, sin afirmación absoluta de no escritura; conservar optional/documentary/none y regenerar proyecciones solo con autorización.

Oracle: Git official documentation https://git-scm.com/docs/git-status (BACKGROUND REFRESH) and https://git-scm.com/docs/git (--no-optional-locks); source canonical effectCode read/sideEffects read, fixed isolated repo. No execution.

`command-reference/developer-workflows/README.es.md:184–237` · `05804ce4756ac02b010055cd221717f0534a2aa9`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/115/effectCode`, `/records/115/effect`, `/records/115/caution`, `/records/115/variants`.

Cobertura deliberadamente separada: 201/264 FULL_TEXT_READ (67 tríos, M00–M07 y quiz M09 anterior); 42/264 FULL_PROJECTION_COMPARED (14 tríos M08); 243/264 leídos o comparados (81/88); 21/264 (siete tríos M09) aún sin lectura o comparación íntegra. unreadFiles legado=63 significa no FULL_TEXT_READ. Equivalencia exacta de proyecciones generadas no es paridad semántica independiente. Resúmenes canónicos revisados, sin aceptación semántica final. 75 registros de evaluación, disposición final de ocho proyectos, aceptación semántica/evidencia individual y revisión semántica localizada completa pendientes. Gate B HOLD; sin 15C. Cuatro OBS y CI-06.03 conservadas.

## Checkpoint 7 · confrontación canónica de evaluaciones

HEAD `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Tree `245d7a6ebc43a9babd5d4159943f6159972034a4` · Parent `2e10cd0367c44085e6ac91b526e568e4176688e6` · Matriz anterior `fb799780d610509bc426b8af0b4ef5c79d1363dd` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid, tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 activo, cero actores bypass, usuario actual never, solo squash. Tres especificaciones 15A consultadas; 264 SHA/modos curriculares siguen coincidiendo con baseline.

Reconstrucción del texto íntegro de las 24 páginas M09 en JavaScript de solo lectura desde manifiesto, catálogos y reglas inspeccionadas de renderizadores fijados; 24/24 coincidencias textuales exactas (21 nuevas, tres páginas Junior previamente leídas). 681 ocurrencias de enlaces locales en proyecciones coincidentes, 173 ocurrencias de fuentes canónicas (61 IDs distintos), 519 destinos de fuentes localizados, ninguno ausente. Propiedad/fuentes/rutas de matriz coinciden 75/75. Sin ejecutar validador/prueba del repositorio, ejemplo o ejecución nativa.

| Grupo | Registros | Páginas exactas | Comprobaciones |
| --- | ---: | ---: | --- |
| Quiz | 36 | 9/9 | 12/12/12; 24 elección, 6 Boolean, 6 texto exacto; 36 respuestas tipadas |
| Reto | 12 | 3/3 | 4/4/4; 12 rúbricas suman 100 con veto crítico; 18 slots nativos previstos, 54 documentales, cero crédito nativo |
| Técnica | 24 | 3/3 | 8/8/8; cuatro anclas C/J/V/S por ítem |
| Mock | 3 | 9/9 | Agendas 30/45/60 min con sumas exactas, nueve rondas con cuatro anclas cada una |
| Total | 75 | 24/24 | 27 técnica/mock local_only/manual/documental/no verificado/cero crédito |

Catálogos: assessment `16735c1a0665f9983ebc54307837da562033df5a`, interview `e8ad6bd834473102b46eec2039fc425a5f8e9aae`, mock `617b883336ed645dfdbaaee1564a1962e23e6ebc`. Matriz registra punteros JSON canónicos y blob/ancla del registro por idioma. Revisados resúmenes EN de enunciados/respuestas/soluciones y contextos de riesgo seleccionados: estado frente a flujos, salvedades CMD CJ01/CM01/TJ05, PS nativo frente a cmdlet, JSON/CSV tipado, oráculos independientes bytes/digest, ciclo de vida propio, repetición sin escritura y límites de crédito histórico. Ningún nuevo hallazgo confirmado en esta revisión acotada; QA15-001–011 siguen abiertos (un MAJOR QA15-008, diez MINOR); recuento conversacional anterior de 11 MINOR incorrecto, sin cambio de severidad. Cuatro OBS y CI-06.03 conservadas; ningún nuevo defecto de expansión directa establecido en M09.

Cobertura: 201/264 FULL_TEXT_READ (67 tríos), 63/264 solo FULL_PROJECTION_COMPARED (21 tríos), 264/264 leídos o comparados (88/88); unreadFiles legado=63 significa no FULL_TEXT_READ. Igualdad exacta de proyección generada no equivale a paridad semántica independiente. Aceptación semántica final sigue cero; los 75 registros de evaluación, 120/720 registros de comandos, ocho proyectos y 88 dictámenes de entradas requieren adjudicación semántica/evidencia individual; sin releer logs históricos o nuevo crédito nativo. Gate B HOLD; sin 15C.

## Checkpoint 8 · Adjudicación semántica individual de evaluaciones

HEAD `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Tree `bba41b2731909f69a5aa43f1c4dc82beca0b334f` · Parent `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Prior matrix `e7869345a6dd5f1b283a70ee0be020779b655f01` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0 · current user never.

75 registros canónicos individuales y nueve rondas inspeccionados; enunciados, soluciones/respuestas, distractores o rúbricas/anclas, errores y profundizaciones EN/PT-BR/ES revisados según corresponda. Reutilizadas proyecciones exactas, propiedad y enlaces del checkpoint7. Extractos pertinentes EN de fuentes y ancla TS06, no relectura independiente de todos los idiomas de fuentes. Cada registro de matriz contiene justificación individual, puntero JSON canónico, blobs/anclas localizados y rutas/blobs/líneas de fuentes. Prerrequisitos de propietario y distinción dificultad/seniority conservados; dictamen final por entrada pendiente.

| Categoría | Revisados | PASS | HOLD | PENDING |
| --- | ---: | ---: | ---: | ---: |
| Quiz | 36 | 34 | 2 | 0 |
| Reto | 12 | 10 | 0 | 2 |
| Entrevista técnica | 24 | 24 | 0 | 0 |
| Mock | 3 | 3 | 0 | 0 |
| Total | 75 | 71 | 2 | 2 |

QA15-012 MINOR: respuesta A de QJ03 correcta, pero explicación dice ejecutable en vez de nombre de comando; fuente command-anatomy:15 distingue alias/built-ins. Canónico /records/2/explanation, quiz Junior línea 175 EN/PT-BR/ES. Conservar A. QA15-013 MAJOR: opción C de QS06 omite solicitud cooperativa en ciclo supervisado completo; enunciado ambiguo con finalización natural finita y explicación afirma comprobar fases. Fuente local-app:15,19,44,60 y contrastes TS01/MI-S01-R2. Canónico /records/29/prompt, /options/2/text, /explanation; quiz Senior líneas 90–95,185–187 EN/PT-BR/ES. Aclarar alcance y solicitud contemporánea solo cuando exigida. No se alega fallo runtime. Conservados QA15-001–011, cuatro OBS y CI-06.03. Totales dos MAJOR, once MINOR.

QA15-008: CJ01 y CM01 quedan PENDING porque guía de ERRORLEVEL inmediato no especifica mecanismo de captura y precondiciones. TJ05 es PASS conceptual, exige contexto correcto de expansión; salvedad conservada, sin nuevo defecto directo de expansión porcentual. Fuente histórica smoke líneas 137–150 habilita extensiones, deshabilita expansión retardada y limpia ERRORLEVEL antes de operaciones fijas; sin reabrir evidencia histórica. QA15-009: $? de cmdlet CJ01 frente a LASTEXITCODE nativo CM01 y distinción TJ05 correctos; hallazgo M08 conservado. Digests fijos cat/car CS01 coinciden con constantes y assertions independientes del smoke (22–23,233–240,324–336); PASS de contenido, previsto/no verificado/cero crédito permanece. Nueve rondas de mock con PASS candidato individual; cero crédito nativo nuevo.

71 PASS candidatos de contenido individual de evaluación, no aceptación final independiente de entradas curriculares, proyectos, afirmaciones nativas o Gate B. 2 HOLD y 2 PENDING; 88 dictámenes de entradas, 120/720 registros de comandos, ocho proyectos y revisión independiente de idiomas de fuentes/evidencia por afirmación siguen pendientes. 264/264 leídos o comparados conservados, 201 FULL_TEXT_READ + 63 FULL_PROJECTION_COMPARED. Sin ejecución/repetición de ejemplos, validador del repositorio, pruebas o job histórico; sin releer logs históricos. Gate B HOLD; sin 15C.

## Checkpoint 9 · Adjudicación semántica de comandos, bloque 1

HEAD `335ccbac3642ae78582293d24ebde6dae51f8747` · Tree `791e103c6580a95d36ef04752faa323e4105a966` · Parent `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Prior matrix `3caba8a3c6b0fc555e7413c93e1a9370b4553156` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid; tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 active, bypass 0, current user never.

Revisadas individualmente 32/120 intenciones y 192/720 variantes, command-discovery (8), filesystem-navigation (12), archive-integrity (8) y registros 56,59,106,115. Campos intención, explicación, título, fixture, efecto y cautela EN/PT-BR/ES leídos; cada variante tiene justificación específica, puntero y ancla de proyección fijada. Extractos EN pertinentes y documentación oficial; otras fuentes nominales heredadas, no releídas independientemente. Sin reconstrucción estructural, ejemplos, validadores, ejecución nativa ni relectura de logs históricos.

Intents: 17 PASS / 6 HOLD / 9 PENDING. Variants: 153 PASS / 18 HOLD / 21 PENDING.

| Category | Reviewed intents | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.command-discovery | 8 | 4/1/3 | 43/1/4 |
| m08.filesystem-navigation | 12 | 10/0/2 | 65/0/7 |
| m08.environment-config | 2 | 0/2/0 | 8/4/0 |
| m08.archive-integrity | 8 | 3/1/4 | 34/4/10 |
| m08.scripting-control | 1 | 0/1/0 | 3/3/0 |
| m08.developer-workflows | 1 | 0/1/0 | 0/6/0 |

QA15-014 MINOR: doskey /macros lista todas las macros de consola; shell nuevo solo no garantiza alias exclusivamente ficticios; exigir consola aislada o tratamiento documental sin listado. QA15-015 MINOR: término comprimido PT-BR/ES del registro 96 contradice cuatro variantes TAR -cf sin compresión; corregir solo título/intención/efecto localizados, sin cambiar sintaxis/evidencia. QA15-010 ampliado en registro 56 para distinción vacío/ausente por versión PowerShell 5.1/7, sin duplicado. QA15-008 HOLD 106/3; QA15-009 HOLD 106/4–5; QA15-011 HOLD 115 seis variantes. 93 resultados CMD/206 PS compartidos siguen recuentos de salvedades, no defectos separados. QA15-001–013, cuatro OBS y CI-06.03 conservados; totales 2 MAJOR, 13 MINOR.

24/24 variantes nativas heredadas con alcance examinado: 20 de 48083642831 y 4 de 48214033410. HOLD de traducción TAR no invalida resultado A1 histórico exacto. CMD cálculo/verificación usa llamada digest compartida y comparación independiente, no salida de divergencia; PS abc/abd literal sin evaluación ausente. Conservados 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Placeholders no verificados y transiciones/resolución no resueltas PENDING. Quedan 88 intenciones/528 variantes sin revisión individual; dictámenes evaluaciones y pendientes proyectos/entradas conservados. Gate B HOLD, sin 15C.

## Checkpoint 10 · Adjudicación semántica de comandos, bloque 2

HEAD `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Tree `2250a0b7b5ab9db5ee4b63671bf97235a15fe172` · Parent `335ccbac3642ae78582293d24ebde6dae51f8747` · Prior matrix `f551f7078fe8a12a422ff65435ad06c922431cd5` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 36/120 · 216/720 (records 20–55). Intenciones: 16 PASS / 3 HOLD / 17 PENDING. Variantes: 166 PASS / 9 HOLD / 41 PENDING.

| Categoría | Examinadas | Intenciones PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.file-management | 10 | 7/2/1 | 49/7/4 |
| m08.file-search | 8 | 2/1/5 | 29/2/17 |
| m08.text-processing | 10 | 5/0/5 | 55/0/5 |
| m08.streams-pipelines | 8 | 2/0/6 | 33/0/15 |

Acumulado candidato: 68/120 · 408/720. Intenciones: 33 PASS / 9 HOLD / 26 PENDING. Variantes: 319 PASS / 27 HOLD / 62 PENDING. Restantes: 52/120 · 312/720.

### Hallazgos y disposición propuesta

#### QA15-016 · MINOR · R2

Bytes ficticios previos sin codificación compatible ni salto final explícitos; anexado puede unir registro anterior. Exigir codificación compatible y archivo vacío o salto nativo final antes de afirmar un nuevo registro.

Oracle: m02.redirection:15,25,29; m02.encoding:15,25; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/23` · variants 0–5.

#### QA15-017 · MINOR · R2

XCOPY /E /I omite ocultos/de sistema sin /H; árbol sin enlaces no los excluye. Delimitar fixture a elementos normales visibles no de sistema; comparar miembros, directorios vacíos y bytes.

Oracle: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/xcopy (/h)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/25` · variants 3.

#### QA15-018 · MINOR · R2

BSD find -mtime -1 redondea edades positivas hacia arriba a períodos de 24 horas; archivos recientes pueden quedar fuera. Especificar predicado temporal BSD y contraste controlado; sin afirmar equivalencia GNU/BSD.

Oracle: https://man.freebsd.org/cgi/man.cgi?apropos=0&arch=default&format=html&manpath=macOS+27.0&query=find&sektion=1 (-mtime)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/34` · variants 1–2.

2 MAJOR · 16 MINOR · 0 BLOCKER.

### Alcance y limitaciones

Campos canónicos EN/PT-BR/ES, 216 variantes fijas, 12 proyecciones fijadas y fragmentos dirigidos de 12 lecciones fuente EN; comparación exacta checkpoint6 reutilizada. PASS candidato no es homologación nativa ni aceptación independiente Gate B. Se conservan 205 documentary y 11 unverified; sin ejecución, validadores, pruebas, relectura de logs históricos ni crédito nuevo. Se conservan los 15 findings anteriores, cuatro OBS, CI-06.03, disposiciones de evaluaciones/proyectos y evidencias históricas. Sin corrección curricular ni 15C.

## Checkpoint 11 · Adjudicación semántica de comandos, bloque 3

HEAD `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Tree `3af018ecd23c190f8654939a521330b3c693b229` · Parent `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Prior matrix `ae564d3bc55846fe1d32426a0e8c105457bea5eb` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 30/120 · 180/720 (57,58,60–87). Intenciones: 9 PASS / 3 HOLD / 18 PENDING. Variantes: 113 PASS / 11 HOLD / 56 PENDING.

| Categoría | Examinadas | Intenciones PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.environment-config | 6 | 2/1/3 | 23/3/10 |
| m08.process-job-control | 8 | 0/2/6 | 12/8/28 |
| m08.permissions-identity | 8 | 6/0/2 | 44/0/4 |
| m08.system-resources | 8 | 1/0/7 | 34/0/14 |

Acumulado candidato: 98/120 · 588/720. Intenciones: 42 PASS / 12 HOLD / 44 PENDING. Variantes: 432 PASS / 38 HOLD / 118 PENDING. Restantes: 22/120 · 132/720.

### QA15-019 · MINOR · R1/R2

PATH heredado vacío crea componente de búsqueda vacío final, contrario a excluir directorio actual. Exigir PATH confiable no vacío, sin entradas vacías/relativas, o lista delimitada aparte.

Oracle: m03.path-variable:15,19,23,25,41; https://manpages.ubuntu.com/manpages/trusty/man1/bash.1.html (PATH null component); analogous Zsh colon-list syntax.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/61` · variants 0–2.

### QA15-020 · MINOR · R1/R2

Listado general incluye otros procesos visibles; M04 vinculado restringe inspección práctica a shell de entrenamiento o hijo finito propio. Redactar no limita recopilación. Distinguir listado documental o delimitar objetivos propios aislados.

Oracle: m04.processes:15,19,23,33,37,41; canonical fixed commands; no observed disclosure.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/64` · variants 0–5.

### QA15-021 · MINOR · R2/R3

Receive-Job sin Keep consume salida en caché, contrario a efecto solo lectura. Describir consumo y retención con Keep; conservar identidad del trabajo completado y limpieza.

Oracle: m04.jobs:27,31,39; https://learn.microsoft.com/en-gb/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-5.1 ; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-7.6

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/70` · variants 4–5.

2 MAJOR · 19 MINOR · 0 BLOCKER.

### Alcance y limitaciones

Campos canónicos EN/PT-BR/ES y 180 variantes leídos; fragmentos dirigidos de diez lecciones fuente EN fijadas; proyecciones exactas y anclas del checkpoint6 reutilizadas, sin aceptación independiente de fuentes traducidas. 164 documentary, 14 unverified, 2 unavailable sin cambios. Ilustración histórica job-B PS5.1 conservada; 24 alcances nativos sin cambios. Identidad durante vida del PID, aislamiento de perfil/historial, timeout/limpieza, compatibilidad de runtime y unidades pendientes donde se indica. Sin ejecución, validador, pruebas, relectura de logs, crédito nuevo, cambios curriculares ni 15C. Conservados los 18 hallazgos anteriores.

## Checkpoint 12 · Adjudicación semántica de comandos, bloque 4

HEAD `0b3eb7e013ef1537b84f64b1ac033c572fbddd1c` · Tree `923cfa2e0341bfc7ea4fdfe0bce850cce8537bb5` · Parent `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Prior matrix `138b1120cd68770e74d6f6ad21a01d808d16a8f3` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Examinadas: 22/120 · 132/720 (88–95,104,105,107–114,116–119). Intenciones: 0 PASS / 8 HOLD / 14 PENDING. Variantes: 15 PASS / 42 HOLD / 75 PENDING.

| Categoría | Examinadas | Intenciones PASS/HOLD/PENDING | Variantes PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.network | 8 | 0/5/3 | 0/29/19 |
| m08.scripting-control | 7 | 0/1/6 | 9/6/27 |
| m08.developer-workflows | 7 | 0/2/5 | 6/7/29 |

Acumulado candidato: 120/120 · 720/720. Intenciones: 42 PASS / 20 HOLD / 58 PENDING. Variantes: 447 PASS / 80 HOLD / 193 PENDING.

### QA15-022 · MINOR · R1/R2

Inventarios locales generales son documentales, pero M08 permite inspección local de solo lectura mientras M04 vinculado restringe estas actividades a registros ficticios y prohíbe inventarios reales sin filtrar. Aclarar solo referencia frente a diagnóstico acotado autorizado aparte; sin divulgación observada.

Oracle: m04.network-diagnostics:15,21,23,25,29,37; canonical records 88–91,94.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 88–91,94 · 29 variants.

### QA15-023 · MINOR · R2/R3

Ramas de fallo emiten FAILED sin retener o propagar explícitamente estado original. M05 exige conservar evidencia de fallo. Rotular ejemplo solo de rama y distinguir resultado gestionado de estado propagado; oráculo exacto si se enseña propagación.

Oracle: m05.error-handling:15,21,26–32; fixed record 110.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 110 · 6 variants.

### QA15-024 · MINOR · R1/R2

Diff deshabilita diff externo/textconv pero no paginador configurado; M06 deshabilita paginador explícitamente y fixture dice sin helpers externos. Alinear no-pager o configuración verificada explícita; conservar estado opcional y no afirmar ausencia universal de escritura.

Oracle: m06.git-cli-context:19,27,36,40; https://git-scm.com/docs/git ; https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 116 · 6 variants.

### QA15-025 · MINOR · R2

CMD ver informa versión del SO Windows, no versión independiente del ejecutable del shell. Rotular metadato sustituto del SO y verificar ejecutable/versión aparte si hace falta.

Oracle: m06.reproducibility:15; m04.system-info:25; https://learn.microsoft.com/windows-server/administration/windows-commands/ver

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 119 · 1 variants.

2 MAJOR · 23 MINOR · 0 BLOCKER.

### Alcance y limitaciones

Campos canónicos EN/PT-BR/ES y 132 variantes leídos; fragmentos dirigidos de 13 lecciones fuente EN fijadas; proyecciones exactas y anclas checkpoint6 reutilizadas, sin aceptación independiente de fuentes traducidas. Conservados 119 documentary y 13 unverified, 21 hallazgos previos, cuatro OBS, CI-06.03 y 24 alcances nativos históricos. Sin ejecución, validador, pruebas, relectura de logs, crédito nuevo, cambios curriculares ni 15C.

### Dimensiones residuales antes de Gate B

88 disposiciones finales por entrada y ocho proyectos siguen pendientes; cuatro evaluaciones (2 HOLD, 2 PENDING); 20 HOLD y 58 PENDING intenciones, 80 HOLD y 193 PENDING variantes. Todos 120/720 examinados individualmente, pero 63 páginas solo comparadas por proyección; paridad semántica, progresión de prerrequisitos, navegación/terminología, reconciliación de fuentes localizadas y evidencias por afirmación, y localizadores exactos y disposiciones propuestas de hallazgos aún requieren consolidación. Sin dispensa implícita de afirmaciones materiales desconocidas; Gate B HOLD. Revisión final independiente pertenece a etapa autorizada por separado.

## Checkpoint 13 · Proyectos y evaluaciones residuales

Solo disposiciones candidatas. Leer la matriz inmutable del checkpoint 12 junto al [delta del checkpoint 13](qa-checkpoint-13.json); el delta sustituye únicamente los estados de revisión seleccionados. Confirmadas 24 coincidencias ruta/blob/modo de proyectos y 12 ocurrencias de proyección de evaluaciones. Reutilizados tríos leídos, proyecciones exactas y aserciones históricas fijas; revisión puntual EN, no nueva auditoría independiente de idiomas.

Ocho proyectos: HOLD (cronología QA15-003, ya ampliada a 24 páginas; P06 también captura CMD condicional QA15-008; P07 relacionado con QA15-025, sin nuevo contraste nativo). Cuatro evaluaciones residuales: QJ03 HOLD QA15-012; QS06 HOLD QA15-013; CJ01 y CM01 pasan de PENDING a HOLD QA15-008. Totales efectivos: proyectos 0 PASS / 8 HOLD / 0 PENDING; evaluaciones 71 PASS / 4 HOLD / 0 PENDING. Ningún hallazgo nuevo; 2 MAJOR, 23 MINOR, 0 BLOCKER.

Gate B HOLD. Pendientes: comandos 20 HOLD/58 PENDING, variantes 80 HOLD/193 PENDING, 88 disposiciones de entradas, 63 páginas solo proyectadas y consolidación de hallazgos. HOLD de proyectos y evaluaciones no resueltos. Sin nueva ejecución, crédito nativo, cambio curricular ni 15C.

## Checkpoint 14 · Reconciliación residual M08

Leer base inmutable y delta 13 con [delta del checkpoint 14](qa-checkpoint-14.json). Las 78 intenciones y 273 variantes residuales recibieron disposición candidata. Confirmadas 42 rutas de proyección y 42 fuentes vinculadas; catálogo/mapa de evidencia intactos. 121 variantes PENDING pasan a PASS candidato (53 limitaciones no ejecutables explícitas y 68 ilustraciones documentales), 8 a HOLD; 64 permanecen PENDING. Conservados 447 PASS anteriores de variantes y 42 PASS de intenciones.

Totales efectivos: 74 PASS / 24 HOLD / 22 PENDING intenciones; 568 PASS / 88 HOLD / 64 PENDING variantes. Nuevo QA15-026 MINOR cubre registros 0/113, 4 variantes Windows de búsqueda (candidatos frente a resolución confiable). QA15-017 vinculado a dos variantes PowerShell de copia de árbol; QA15-001/004 a dos variantes PS5.1 de jobs. 26 hallazgos abiertos: 2 MAJOR, 24 MINOR, 0 BLOCKER. Sin cambio de crédito nativo.

Gate B HOLD. PENDING restantes exigen oráculos puntuales de fuentes/fixtures/estado, especialmente visibilidad, semántica CMD, metadatos de plataforma, límites resolver/loopback, argumentos/bucles/predicados y layout. Quedan 88 disposiciones de entradas, 63 páginas solo proyectadas, ocho proyectos HOLD, cuatro evaluaciones HOLD, consolidación y revisión independiente. Sin correcciones ni workflows.

## Checkpoint 14B · Disposiciones candidatas residuales finales M08

22 intenciones PENDING más tres intenciones HOLD con variantes residuales, las 64 variantes adjudicadas: 27 PASS candidato y 37 HOLD; 0 PENDING. M08 efectivo: 83 PASS / 37 HOLD / 0 PENDING intenciones y 595 PASS / 125 HOLD / 0 PENDING variantes. Se conservan todas las variantes previamente adjudicadas.

Leer base, deltas 13 y 14, después [14B](qa-checkpoint-14b.json). QA15-027 visibilidad/miembros de búsqueda, QA15-028 expansión de variable heredada CMD, QA15-029 salvedad OSVersion legado, QA15-030 efecto de variable de bucle en sesión; todos MINOR. Ampliados QA15-019 PATH Windows, QA15-014 historial DOSKEY y QA15-022 límite offline/live. 30 hallazgos abiertos: 2 MAJOR, 28 MINOR, 0 BLOCKER. Documentación Microsoft y fragmentos de fuentes fijadas distinguen ejemplos documentales de evidencia nativa.

Gate B HOLD. Sin ejecución ni crédito nuevo. Restan disposiciones finales de entradas, paridad de idiomas de fuentes, navegación, prerrequisitos, consolidación de hallazgos y revisión independiente; HOLD de proyectos/evaluaciones intactos. Sin correcciones ni workflows.


## Checkpoint 15 · Adjudicación parcial de entradas y reconciliación de la matriz

Source `5ace4f89db5952ff89f9d6bae3508cce14169f6e` · tree `77735cfa0a14aec8665b0fff20b2276899a3653f` · [qa-checkpoint-15.json](qa-checkpoint-15.json).

Matriz inmutable y suplementos 13/14/14B reconciliados por ID; 264/264 coincidencias de ruta/blob/modo en los árboles actual y baseline firmada; 10 módulos, 88 entradas, 11 relaciones de módulos y 87 de entradas confrontadas nominalmente con el manifiesto fijado. Seis blobs originales y Ruleset 28407104 conservados. Estados efectivos: intenciones 83 PASS/37 HOLD; variantes 595 PASS/125 HOLD; evaluaciones 71 PASS/4 HOLD; proyectos 8 HOLD. Clasificaciones originales: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Cero crédito nuevo.

Revisión localizada completa de m00.terminal-concepts (PASS candidato) y m09.quiz-junior (HOLD QA15-012, dimensiones de fuentes referenciadas pendientes); seis páginas, 72 ocurrencias de enlaces locales, ningún destino ausente. Fuentes representativas M00 y cierre previo diferenciados de ejemplos literales; sin releer logs. Tres páginas Junior antes comparadas por proyección leídas; quedan 60. Entradas candidatas 1 PASS/1 HOLD/86 PENDING. Los 30 hallazgos originales indexados con registros y procedencia (2 MAJOR, 28 MINOR, 0 BLOCKER); consolidación final de alcance exacto/dependencias pendiente; ningún hallazgo nuevo ni waiver. Tres especificaciones leídas; encabezados y secciones residuales de informes inspeccionados, sin aceptación integral independiente de informes.

Gate B HOLD. Quedan 86 disposiciones, 60 páginas de proyección, revisión residual de afirmaciones/fuentes, grafo semántico/navegación, consolidación exacta de hallazgos y dimensiones pendientes. Conservar HOLD previos, salvedades y 15D independiente. Sin cambios curriculares, ejecución, CI, PR ni 15C.

## Checkpoint 15B residual — candidato parcial (2026-12-15)

Origen `68745c86609e5c208b3ee8e3391a57803392491d`, tree `968bc5f536b0dd97dba99d759aa95393a4168bd9`; checkpoint 15 inmutable. Gate B **HOLD**. 264 rutas/blobs/modos conciliados; 11 relaciones de módulos, 87 de entradas y estados previos conservados. Entradas: 7 PASS, 39 HOLD, 42 PENDING. Locales: 21/117/126. M00: seis nuevos PASS documentales candidatos y estado de salida HOLD QA15-008; 141 ocurrencias adicionales de enlaces locales, cero destinos ausentes. M08: 42 revisiones de prosa localizada distinta con proyecciones exactas previas, no lecturas completas independientes. M09: 15 páginas de proyección leídas completas y seis por secciones; el quiz Junior previo ya era FULL_TEXT_READ, por tanto quedan 48 lecturas completas independientes de las 63 proyecciones históricas. 30 hallazgos previos normalizados con localizadores fijados; extensión QA15-015 en terminología de categoría; nuevo QA15-031 MINOR en respuesta modelo localizada del simulacro (total 2 MAJOR, 29 MINOR). Cronología OBS-07.01/08.01 reconfirmada sin reapertura. Pendientes afirmaciones por fuente/idioma, prerrequisitos semánticos, anclas, lecturas restantes y alcance mínimo de corrección. Cero crédito nativo nuevo, sin pruebas ni cambios curriculares. Véase `qa-checkpoint-15b.json`.

Aclaración de localizador histórico: el oráculo M05 loops de QA15-030 contenía una referencia de blob malformada de 36 caracteres. Ruta fijada y texto en líneas 15, 19, 21, 54, 58 comprobados; blob correcto `74374a91f6a8ea6ac998ccad77bbb11be11c174d`. Ledger original conservado; sin divergencia curricular ni hallazgo curricular nuevo.

## Checkpoint 15C residual (Sprint 15B) - 2026-12-15

HEAD fuente `82eef19e73a5a8527aff58ad5b04704f77b071a2`, tree `8b99cad972ab335518c5cf118de955e4bd280df7`; checkpoint 15B inmutable. 34 lecciones antes PENDING ahora PASS candidato por reutilizar lectura trilingüe integral fijada, revisión dirigida en EN, enlaces localizados y límites de evidencia representativa/documental. Acumulado: 41 PASS candidatos, 39 HOLD, 8 PENDING; 123/117/24 disposiciones por idioma. 2184 ocurrencias acumuladas de enlaces locales; cero ausentes en el alcance examinado. Las 48 proyecciones residuales recuperadas y cotejadas, pero lectura semántica integral independiente pendiente (48); ningún crédito nuevo de lectura integral independiente. Cruce de identidades fuente/idioma: 120 intenciones, 720 variantes, 75 evaluaciones, nueve rondas de simulacros y 87 relaciones de prerrequisitos. 31 alcances candidatos de hallazgos indexados, consolidación final pendiente; preservados 2 MAJOR y 29 MINOR, extensión QA15-015, QA15-031 y localizador aclarado QA15-030. Registros previos, HOLD de proyectos, OBS/CI históricos y cero crédito nativo nuevo preservados. Gate B HOLD; sin candidato separado de aceptación ni autorización de Sprint 15C de correcciones. Revisión independiente de Sprint 15D preservada.

## Checkpoint 15D residual (Sprint 15B, no Sprint 15D independiente)

Disposición candidata parcial: cuatro categorías M08 (navegación del sistema de archivos, procesamiento de texto, flujos/pipelines y permisos/identidad) y cuestionario Mid-level PASS; simulacro Senior HOLD por extensión candidata de QA15-031 (terminología del código de salida frente al estado del payload tipado); simulacro Junior y preguntas técnicas siguen PENDING. Acumulado: 46 PASS candidatos, 40 HOLD, 2 PENDING (138/120/6 idiomas). De las 48 proyecciones residuales, 12 tuvieron revisión de contenido íntegro, una lectura bruta íntegra independiente estricta y 11 presentaciones indexadas sin pérdida; 47 todavía requieren lectura bruta íntegra independiente estricta, incluidas 36 sin revisión de contenido íntegro. Nueve relecturas brutas M09 ya acreditadas no añaden crédito residual. Reconciliación dirigida de fuentes en tres idiomas para cuatro categorías y 12 preguntas Mid-level registrada; revisión global por alegación, prerrequisitos semánticos y anclas incompleta. Preservados los 31 hallazgos (2 MAJOR, 29 MINOR), alcances QA15-015/030/031 y OBS/CI; consolidación final no completada. Lenguaje de planificación en M05 script-basics es observación no adjudicada. Disposiciones de registros, 264 coincidencias de ruta/blob/modo curriculares, 88 tríos, 120 intenciones, 720 variantes, 75 evaluaciones, ocho proyectos, 2184 ocurrencias anteriores de enlaces locales y 87/11 relaciones nominales preservados. Cero crédito nativo nuevo; sin cambios curriculares, pruebas, activación de CI, PR, merge, repin, release ni integración. Gate B HOLD; sin candidato de aceptación ni inicio de Sprint 15C, 15D independiente o 15E.

[Evidence supplement](qa-checkpoint-15d.json).

## Checkpoint 15E residual (Sprint 15B, no Sprint 15E de cierre)

Adjudicación candidata de 88/88 entradas: simulacro Junior PASS tras cotejo dirigido de fuentes de las tres rondas en tres idiomas; Preguntas Técnicas HOLD (24 preguntas leídas en tres idiomas, etiqueta de referencia derivada de QA15-015 y revisión por alegación incompleta). Acumulado 47 PASS candidatos, 41 HOLD, 0 PENDING (141/123/0 por idioma). Nueve nuevas lecturas brutas íntegras independientes (Preguntas Técnicas, Red, Archivos e Integridad, tres idiomas); quedan 38, 27 sin revisión íntegra y 11 indexadas anteriormente, sin doble conteo. Trío Junior releído sin crédito nuevo. Preservados 31 hallazgos (2 MAJOR, 29 MINOR); identidades de localizadores efectivos y JSON pointers revalidados mecánicamente, no consolidación semántica final. Conservados/revisados QA15-015 terminología/etiqueta derivada, QA15-022 privacidad, QA15-030 localizador corregido y extensión candidata QA15-031 Senior. Script-basics L19 corresponde a OBS-07.01 histórica no bloqueante (PR #8 comentario 7416346426; cierre 7418108931), sin duplicación. Reconciliación global de alegaciones/fuentes, relaciones/anclas y consolidación final incompletas; cero crédito nativo nuevo. Disposiciones de registros, recuentos y evidencias anteriores conservados. Gate B HOLD, sin candidato de aceptación ni inicio de sprint posterior.

[Evidence supplement](qa-checkpoint-15e.json).

## Ejecución por alcance PE-01: cobertura íntegra de lectura bruta

Completadas las 38 lecturas brutas independientes residuales (27 sin revisión íntegra anterior y 11 indexadas anteriormente), totalizando 264/264 archivos y 88/88 tríos en la dimensión de lectura estricta, sin doble conteo. Conservadas las 88 disposiciones candidatas (47 PASS/41 HOLD), 120 intenciones, 720 variantes, 75 evaluaciones y ocho proyectos. Los 31 hallazgos siguen abiertos (2 MAJOR, 29 MINOR). QA15-015 también afecta a la etiqueta derivada de la referencia de archivos en CS01 (PT/ES línea 327); sin nuevo hallazgo ni crédito nativo. La reconciliación global de alegaciones/fuentes por idioma, prerrequisitos semánticos, anclas y consolidación final de alcances no está certificada. Gate B HOLD; sin candidato de aceptación ni Sprint 15C. [Evidencia consolidada de ejecución por alcance](qa-scope-execution.json).

## PE-01 · Consolidación candidata acumulativa T07–T10

Reutilizadas las 264/264 lecturas íntegras independientes y 88/88 tríos por identidad inmutable, sin nuevo crédito de lectura. La reconciliación canónica/de fuentes registra 120 intenciones (83 PASS/37 HOLD), 720 variantes (595/125), 75 evaluaciones (71/4), nueve rondas y ocho proyectos HOLD; se conservan las disposiciones candidatas de 47 entradas PASS/41 HOLD. Las 87 relaciones de entradas y 11 de módulos incluyen razones de progresión y evidencia localizada exacta de prerrequisitos. Estados históricos conservados: 643 documentales, 51 no verificados, 2 no disponibles, 24 nativos verificados; cero crédito nativo nuevo.

Extracción de navegación en 15 lotes acotados: 264 páginas, 2.862 ocurrencias de enlaces locales, 792 enlaces de idioma, 261 enlaces localizados de prerrequisitos, 264 enlaces a la guía, 462 de 468 enlaces vecinos esperados; cero destinos locales existentes rotos o destinos de idioma incorrecto. No hay hiperenlaces locales con fragmentos en las páginas examinadas. Encabezados de registros: 360 operaciones, 216 evaluaciones no simuladas, 27 rondas de simulacros; nueve asociaciones página/registro padre de simulacros, no anclas GitHub. QA15-032 registra seis enlaces de avance ausentes en dos transiciones M09 en los tres idiomas. QA15-033 registra el estado planificado desactualizado de M05–M09 y ausencia de entradas de módulos en los tres índices, pese a las 88 entradas publicadas del manifiesto. v1.0.0 sigue siendo objetivo de release.

Conservados los 31 IDs originales; añadidos QA15-032 (MINOR) y QA15-033 (MAJOR): 33 IDs rastreados, 3 MAJOR, 30 MINOR, 0 BLOCKER. QA15-002 vinculado a OBS-08.01 histórica, no contado como nuevo defecto independiente; QA15-005 incluye nueve tríos M04, QA15-015 incluye ocho ocurrencias derivadas de etiquetas de archivos PT/ES en QS07, QS11, CS01 y TS02, y QA15-031 conserva ambos alcances Mid/Senior R1. Texto PT de CM02 es consistente con A seguido de B en contexto; sin nuevo hallazgo. Conservadas 75 páginas de localizadores dirigidos y 167/167 comprobaciones heredadas de JSON pointers. Ninguna corrección realizada; alcances mínimos son propuestas para autorización separada.

**Disposición: consolidación candidata T07–T10 entregada; Gate B HOLD.** Razonamiento semántico candidato individual acumulado, lecturas localizadas y vínculos exactos de fuentes no equivalen a nueva certificación independiente por alegación/idioma. Siguen abiertos QA15-008, QA15-013 y QA15-033 MAJOR. Sin aceptación final de AC, cambios curriculares/código/catálogo/renderizador, pruebas, activación de CI, PR, merge, repin, release, integración ni inicio de sprint posterior.

- [Ledger de navegación](qa-navigation-ledger.json)
- [Hallazgos consolidados](qa-findings-consolidated.json)
- [Reconciliación semántica acumulativa](qa-semantic-reconciliation.json)
- [Registro de consolidación candidata](qa-final-consolidation.json)
