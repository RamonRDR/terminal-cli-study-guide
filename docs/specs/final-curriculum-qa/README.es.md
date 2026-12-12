# Sprint 15 · QA curricular final

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `5efb1615bc86330c8740594371e025d20c4ded6d` · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Parent `d1f8243e1acb9c6f2630a34e87d372445599c660` · Ruleset 28407104 · PR #15 MERGED · [Closure 7658837715](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658837715) · [AC-14.23 7658542331](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658542331) · [FMA R4 7658487704](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658487704) · [RC14-07 7657727106](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7657727106) · [push/main 49017621626](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49017621626) attempt 1 SUCCESS.

## 1. Alcance y fuentes normativas

15A es solo candidata de planificación. EN primario, paridad semántica PT-BR y ES, guía MIT independiente, perfil Standard. 15/19 cerradas (78,95%); Sprint 15 no aceptada. Sin cambios curriculares, pruebas, PR, release ni integración en 15A. Fuentes normativas consultadas por título/versión; URLs privadas de Drive excluidas.

Architecture & Integration v1.17; Learning Hub Assessment Standard v1.0; Curriculum & Learning Paths v1.1; Master Checklist v1.3 (01, 02, 05; AC-FIN-01/02/05); constitution CONST-01–12; ADR 0001–0009; Sprint 14 integration contract and handoff.

[Constitution](../project-foundation/constitution.es.md) · [ADRs](../../adr/README.es.md) · [Roadmap](../../roadmap.es.md) · [Contract](../learning-hub-foundation/integration-contract.es.md) · [Handoff](../learning-hub-foundation/handoff.es.md).

## 2. Inventario y evidencias heredadas

Inventario de planificación observado en manifiesto/tree y catálogos: 88 IDs únicos, 264 rutas exactas distintas, todas publicadas; 87 relaciones anteriores de entradas, 11 de módulos; 120 intenciones/720 variantes, 75 evaluaciones y ocho proyectos. Inspección de una entrada EN por módulo y encabezados de la primera lección PT-BR/ES para planificar la revisión; no es auditoría semántica de 264 archivos. Distribuciones Junior/Mid-level/Senior: quiz 12/12/12, desafío 4/4/4, pregunta 8/8/8, proyecto 3/3/2, mock 1/1/1 (30/45/60).

| ID | Módulo | IDs | Rutas | Prerrequisitos |
| --- | --- | ---: | ---: | --- |
| M00 | Primeros pasos y fundamentos | 8 | 24 | — |
| M01 | Sistema de archivos y navegación | 8 | 24 | M00 |
| M02 | Pipelines, redirección y texto | 7 | 21 | M01 |
| M03 | Entorno y configuración | 7 | 21 | M00 |
| M04 | Procesos, permisos y diagnóstico | 9 | 27 | M01, M03 |
| M05 | Scripts de shell y automatización | 10 | 30 | M02, M03, M04 |
| M06 | Herramientas de desarrollo y CLI profesional | 9 | 27 | M05 |
| M07 | Proyectos prácticos | 8 | 24 | M01 |
| M08 | Referencia de comandos | 14 | 42 | — |
| M09 | Práctica y entrevistas técnicas | 8 | 24 | M00 |
| Total | | 88 | 264 | 11 |

Evidencia histórica reutilizada, no reejecutada: 840/840 (223 historical + 57 Sprint14 per runner, 669 + 171 aggregate), 63/63; Ubuntu 150771381315, macOS 150771381034, Windows 150771381374. 264/264 curricular SHA/mode, 11 pinned blobs, 5 catalog/schema pairs, 36 historical scripts/tests. Reference pin 432/128/6083711; 390 schema-only, 27 contextual, 51 prior, 27 title, 36 nested and 45 entity negatives; 48 nested extractions, 36 entity target entries/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help, exact projections, independent reader, synthetic A-B-A. M08 12/52; M09 18/48/18/6/6; 800 PS, 38 Desktop, 4 processes/8 expressions. Seven Sprint14 threads resolved.

## 3. Matriz trazable

Generar matriz trazable en lectura desde manifiesto exacto, no segundo catálogo canónico. 88 filas por moduleId/entryId, con tipo/orden/prerrequisitos/objetivo y ruta+blob+modo EN/PT-BR/ES, sección/línea o ancla estable, paridad semántica, terminología, intención/seguridad de ejemplos, destinos de navegación, IDs de evidencia, estado, hallazgo, responsable/fecha y salvedades. Cada uno de 264 archivos recibe lectura y dictamen semántico; distinguir PASS mecánico heredado de PASS semántico humano. Expandir filas relacionadas para 120 intenciones (720 variantes con estado/evidencia propios), 75 evaluaciones y ocho proyectos; registrar sourceIds, entryId/parentEntryId, IDs de rondas, rúbrica/respuesta, propietario de proyección y ocurrencia por idioma. Deduplicar IDs canónicos, no obligaciones por idioma. Ejemplo m00.terminal-concepts: rutas derivadas del manifiesto, tres conjuntos de secciones (Objective/Objetivo, Prerequisites/Pré-requisitos/Prerrequisitos, Concepts/Conceitos/Conceptos, Ejemplos, Resultados esperados, Errores comunes, Seguridad, Actividad guiada, Resumen, Navegación); encabezados observados son evidencia estructural, estado semántico PENDING. Para M07 usar estructura de proyecto; M08 operaciones/variantes; M09 estructura específica de evaluación, sin imponer secciones de lección. Estado PENDING/PASS/HOLD/N/A justificado (N/A solo en dimensión inaplicable, nunca para ocultar página no leída); localizar artefacto/blob y evidencia por decisión.

## 4. Revisión basada en riesgos

Priorizar R1 seguridad y corrección técnica (operaciones destructivas, rutas/enlaces, quoting, encoding, propiedad de proceso, permisos, credenciales); R2 paridad semántica y pedagogía (equivalencias engañosas, prerrequisitos, salidas, explicaciones, rúbricas, dificultad frente a seniority); R3 deriva de evidencia (proyecciones generadas, fuentes de referencias/evaluaciones, afirmaciones reales de shell/versión); R4 navegación/terminología/coherencia editorial. Revisar todas las filas; prioridad cambia secuencia, no cobertura. Usar fuente canónica y documentación independiente de plataforma cuando afirmación técnica material incierta; enlaces externos no certificados en disponibilidad. Comparar intención, argumentos/quoting/estado, salidas esperadas y fallos; nunca ejecutar ejemplos arbitrarios ni exigir administrador. Seis entornos nativos: Ubuntu Bash, macOS Bash/Zsh, Windows CMD/Windows PowerShell 5.1/PowerShell 7. Windows Terminal es emulador; Git Bash/WSL no probados por etiquetas. Conservar CI-06.03 y dos slots ilustrativos PS5.1, alternativas CMD ver/metadatos, planificación documental, herramientas opcionales, OBS-07.01/08.01/12.01/13.01, local_only/manual/documentary/unverified sin promoción de crédito nativo; escritor único, exclusiones atime/cache, rollback sintético, plazo cooperativo y gramática limitada. Sin garantía exhaustiva de compatibilidad ni sanitización. PASS histórico no prueba semántica universal.

## 5. Tareas y gates por fase

T01–T06 / 15A: verificar baseline, normas, inventario, riesgos, matriz y AC; solo seis archivos documentales en rama dedicada, commit inglés, sin PR. T07–T10 / 15B: revisión semántica en lectura de 264 archivos y registros relacionados, autorizada por separado; producir matriz/informe QA localizado en rama solo si autorizado; sin correcciones. Gate B exige cobertura y todos hallazgos con ID, severidad, ruta/línea, esperado/observado, evidencia, idiomas/registros afectados y alcance mínimo sugerido; afirmación material incierta HOLD. T11–T14 / 15C: aprobar por separado hallazgos consolidados y archivos exactos antes de cambiar currículo; si ninguno, candidato solo de evidencia. Por defecto conservar rutas/blobs curriculares, catálogo/schema/lock/scripts históricos; excepción necesaria exige SHA/modo antiguo/nuevo, razón, paridad, dependencias fuente canónica/proyección, oráculo independiente y regresión positiva/negativa focalizada, con aceptación explícita. Nunca editar pin histórico ni mover tags; nuevo pin canónico de release requiere autorización posterior. Nuevas pruebas solo por riesgo material descubierto, sin cuota artificial. PR Draft con matriz, diff y evidencias; validadores/checks existentes en lectura, proyecciones regeneradas solo desde fuente modificada autorizada; sin edición manual de proyección generada. T15–T18 / 15D: logs reales tres runners y Codex en HEAD exacto, adjudicar hilos tras prueba, FMA independiente; HOLD por fallo/deriva/hallazgo abierto, sin retry automático. T19–T21 / 15E: Ready si necesario con autorización separada (comprobar Codex disparado), squash guardado, main firmada/tree/padre único, protección y eliminación de rama; CI real push/main, cierre 24/24. Conservar Sprints16–18, registry, otros guías, web, producción, administración, presupuesto, releases/tags. Sin servicio pagado ni IA/runtime. Reutilizar evidencia intacta por SHA e identidad CI exacta; no reabrir hallazgos históricos sin evidencia nueva. Cero crédito nativo nuevo. Distinguir resultados históricos, planificados, ejecutados y juicio humano; sin N/A en gates obligatorios.

## 6. Oráculos y hallazgos

Oráculos: manifiesto/tree y catálogo/schema canónico para recuentos estructurales, validadores/renderers confiables existentes para proyecciones deterministas y propiedad exacta, mapa de evidencia y assertions de métodos fijados con logs reales para crédito nativo/subcasos, documentación de plataforma y revisor independiente para semántica. Positivos exigen destinos/salidas válidos reales y negativos rechazo por motivo exacto, no solo no cero. Hallazgos QA15-NNN: BLOCKER (inseguro/incorrecto o gate obligatorio roto), MAJOR (brecha material semántica/paridad), MINOR (editorial no material), OBS (limitación aceptada solo con justificación); BLOCKER/MAJOR HOLD hasta corrección probada, MINOR requiere disposición, sin waiver implícito. Conservar siete hilos cerrados. Entrega 15B es informe candidato, no PASS final de AC; 15D revisa independientemente cobertura/evidencia antes de aceptación.

## 7. Criterios de aceptación

Los 24 criterios esperan evidencias por fase; 15A no los marca aceptados.

| AC | Evidencia exigida | Estado |
| --- | --- | --- |
| AC-15.01 | Baseline firmada, cierre y gobernanza protegida verificados; sin divergencia. | PENDING |
| AC-15.02 | Normas vigentes, paridad de especificación y alcance autorizado; registro de conflictos de fuentes/versiones. | PENDING |
| AC-15.03 | 10 módulos, 88 IDs publicados únicos, 264 rutas exactas, sin ausencias/extras ni planificados; registro SHA/modo. | PENDING |
| AC-15.04 | Matriz completa: 88 filas de entrada × 3 idiomas; cada ruta/sección con localizador y estado; ninguna fila sin evaluación. | PENDING |
| AC-15.05 | 58 lecciones: 174 archivos localizados, diez secciones obligatorias en orden y objetivos/resultados significativos. | PENDING |
| AC-15.06 | 8 proyectos: 24 archivos; requisitos, fixtures seguras, entregables, fallos, rúbrica y limpieza alineados. | PENDING |
| AC-15.07 | 11 relaciones de módulos y 87 de entradas válidas y anteriores; progresión y prerrequisitos autosuficientes revisados semánticamente. | PENDING |
| AC-15.08 | Sentido EN/PT-BR/ES, terminología, tokens de código, salvedades e intención didáctica alineados; sin traducción literal forzada. | PENDING |
| AC-15.09 | Anterior/índice/siguiente, idiomas y referencias cruzadas corresponden a IDs/idioma, extremos correctos y destino/ancla local. | PENDING |
| AC-15.10 | Ejemplos enseñan intención, sintaxis, salida y estado reales; revisión semántica de todos, mapear casos representativos probados, sin ejecución arbitraria. | PENDING |
| AC-15.11 | Seguridad/mínimo privilegio: datos ficticios, espacio/proceso propio desechable, quoting, rutas, limpieza y alertas destructivas. | PENDING |
| AC-15.12 | Matriz de compatibilidad: cada afirmación material mapeada a shell/SO/versión/estado/evidencia; ilustrativo/no verificado nunca promovido. | PENDING |
| AC-15.13 | 120 intenciones, 14 categorías, 720 variantes, 42 páginas; revisar efectos, salvedades, fuentes y estados; proyecciones exactas. | PENDING |
| AC-15.14 | 36 quizzes: 12/12/12, 24 elección/6 booleanos/6 texto, respuestas tipadas correctas, explicaciones, distractores y fuentes alineadas. | PENDING |
| AC-15.15 | 12 desafíos 4/4/4 y 8 proyectos 3/3/2; objetivos, rúbricas humanas, veto crítico, dificultad distinta de seniority; sin afirmación de runtime. | PENDING |
| AC-15.16 | 24 preguntas 8/8/8: enunciados autosuficientes, respuestas modelo, errores, seguimiento y C/J/V/S 0–8 anclados a objetivos. | PENDING |
| AC-15.17 | 3 mocks 1/1/1, 30/45/60 min, tres rondas cada uno, tiempos coherentes, C/J/V/S 0–24 y veto crítico; manual/documental. | PENDING |
| AC-15.18 | 75 registros canónicos y 8 proyectos, todos IDs fuente/propiedad/idiomas/versiones y 24 páginas de evaluación reconciliados; cinco schemas y proyecciones. | PENDING |
| AC-15.19 | Lock de referencia y frontera del consumidor confiable conservados; sin repin/activación ni crédito/ejecución nueva; evidencia de pin y A-B-A mantenida. | PENDING |
| AC-15.20 | Registro completo de hallazgos, OBS y salvedades; bloqueantes resueltos y reevaluados o HOLD; sin excepción silenciosa. | PENDING |
| AC-15.21 | CI del PR candidato exacto en tres runners; conservar 840 métodos baseline/63 etapas; adiciones justificadas, logs reales y evidencia nativa. | PENDING |
| AC-15.22 | Codex en HEAD exacto, hilos adjudicados, auditoría final independiente de matriz, diff autorizado, oráculos y salvedades. | PENDING |
| AC-15.23 | Squash protegido autorizado por separado, main firmada, tree exacta, padre único baseline, eliminación de rama y ruleset intacto. | PENDING |
| AC-15.24 | Logs reales push/main, evidencia completa y cierre trilingüe 24/24; sin release ni activación externa. | PENDING |
