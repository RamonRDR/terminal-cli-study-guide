# Sprint 08 · Herramientas de desarrollo y CLI profesional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Alcance

Sprint 07 CERRADA el 04/12/2026, 24/24 aceptados. Main firmada, parent único, squash PR #8, feature eliminada, main protegida, Ruleset 28407104 intacto. Posterior al merge intento 1: 51/51 pasos, 444/444 ejecuciones unitarias (148 por runner, 426 históricas + 18 M05), 30/30 nativos M05, 68 invocaciones, seis sondas separadas, S4 6/6. M00–M04 conservados; M04 106/106 nativos obligatorios de 108 planificados, 52 grupos completos y dos mixtos; PS5.1 Jobs B y Stop Process B solo ilustrativos, no ejecutados/sin crédito, equivalentes PS7 verificados. Cero fallos obligatorios/HOLD. CR-06.01 cerrado; CI-06.01–02 PASS; CI-06.03 limitación de cobertura aprobada, no defecto reparado/causa demostrada; M04-01–02 PASS, M04-03 PASS condicional. 27 findings históricos (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) siguen cerrados, sin nueva auditoría forense. OBS-07.01 aceptada como observación editorial no bloqueante; futuras ediciones de lecciones autorizadas por separado. Programación solo documental; CMD en espacio privado con escritor único, sin atomicidad frente a concurrencia hostil, atime/caché runtime excluidos, hijo directo acotado no es sandbox de código hostil.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A alcance aprobado exclusivamente documental: M06 intermedio / Mid-level, prerrequisito M05. Nueve IDs canónicos existentes, 27 futuros archivos localizados, 270 secciones ordenadas. Conservar 147 blobs anteriores de lecciones, 49 publicados / 39 planificados, 88 IDs, 264 rutas, Standard, contrato 0.2.0. Metas solo tras 08B: 58 publicados / 30 planificados, 174 archivos de lecciones. S1–S4: 24 slots planificados obligatorios (Ubuntu 4, macOS 8, Windows 12), no ejecutados. S3 ciclo supervisado por harness con comprobación nativa del shell; S4 transporte textual nativo, tratamiento estructurado PowerShell y oráculo independiente Python stdlib. Herramientas opcionales documentales/manuales; Python/Git opcionales para estudiantes; sin nuevas instalaciones. Conservar 148 métodos unitarios históricos por runner y gates anteriores. 08B–08E pendientes de aprobaciones separadas.

## Lecciones canónicas

| ID | Título | Objetivo | Prerrequisito | Enfoque | Cobertura |
|---|---|---|---|---|---|
| `m06.tool-discovery` | Descubrimiento de herramientas | Identificar versiones instaladas y requisitos de ejecución | `m05.portable-automation` | Resolución confiable, PATH, alias, versiones y ausencia | S1 |
| `m06.workspace-layout` | Organización del workspace | Organizar un espacio de trabajo local reproducible | `m06.tool-discovery` | Espacio privado, rutas relativas y fixtures ficticias | S2 |
| `m06.editor-terminal` | Terminal integrado al editor | Identificar perfil y directorio del terminal integrado | `m06.workspace-layout` | Perfil del editor, cwd e inspección manual GUI | S2 + DOC |
| `m06.git-cli-context` | Contexto de la CLI de Git | Reconocer comandos opcionales de Git y referenciar la guía Git independiente | `m06.editor-terminal` | Git local opcional status/diff y guía Git independiente | DOC |
| `m06.runtime-cli` | Contexto de CLI de runtimes | Identificar puntos de entrada de runtimes y ejecución dependiente de versión | `m06.git-cli-context` | Puntos de entrada y argumentos Python/Node.js opcionales | S1 + DOC |
| `m06.local-app` | Ciclo de aplicación local | Planificar inicio, comprobación y parada de una aplicación local desechable | `m06.runtime-cli` | Preparar, iniciar, disponibilidad, parada cooperativa, limpieza; alternativa al estudiante sin Python | S3 + QA |
| `m06.structured-data` | Datos estructurados en la CLI | Reconocer diferencias en el manejo de JSON y CSV entre shells | `m06.local-app` | JSON/CSV, delimitadores entre comillas, codificación, texto frente a objetos | S4 |
| `m06.reproducibility` | Flujos CLI reproducibles | Registrar entradas, versiones, salidas y pasos repetibles | `m06.structured-data` | Registrar entradas sanitizadas, versiones, salidas/estado y repetir | S4 |
| `m06.professional-practice` | Prácticas profesionales de CLI | Revisar un flujo local por seguridad, claridad y verificación | `m06.reproducibility` | Revisar seguridad, mínimo privilegio, claridad y comprobación | S1–S4 + DOC |

Diez secciones ordenadas no vacías: Objetivo, Prerrequisitos, Conceptos, Ejemplos, Resultados esperados, Errores comunes, Seguridad, Actividad guiada, Resumen, Navegación. Objetivos/títulos localizados exactos, prerrequisitos, filas aisladas locale/navegación, sin placeholders ni enlaces a lecciones ausentes.

## Herramientas y límites

Un shell disponible para práctica del estudiante. Python stdlib obligatorio solo para QA del mantenedor; Git ya usado en CI, opcional al estudiante y documental en M06. VS Code, Windows Terminal, Node.js, npm, jq opcionales manuales/documentales; sin dependencia CI adicional. Git Bash/WSL y emuladores sin verificar; Docker, deployment e infraestructura de pago fuera del alcance. Referenciar Git Study Guide independiente, sin duplicar currículo. Herramienta opcional ausente: alternativa manual/solo lectura, sin crédito de cobertura.

## Cobertura representativa

- S1 · Tool discovery: resolver herramienta fija conocida en PATH controlado y comparar con identidad de ejecutable confiable; detectar nombre ficticio fijo ausente. Estado explícito; nunca iniciar herramienta desconocida. Sondas de versión separadas. Runtimes opcionales sin homologación nativa.

- S2 · Workspace context: fixtures privadas conocidas, nombre con espacios, identidad cwd, lectura relativa y archivo ausente. Contenido/estado exactos, inventario intacto; sin homologación GUI.

- S3 · Local application lifecycle: reutilizar Worker y laboratory M04 adecuados. Harness inicia hijo directo propio, confirma identidad/disponibilidad, parada cooperativa, salida efectiva/estado, timeout y limpieza. Shell nativo comprueba disponibilidad/estado fijos y resultado, con contraste no listo o detenido según corresponda. Distinguir harness de observaciones nativas; sin seis supervisores nativos independientes, servidor HTTP, puerto de escucha ni servicio persistente.

- S4 · Structured and reproducible workflow: JSON/CSV ficticios fijos con espacios y delimitadores entre comillas. Bash/Zsh/CMD transporte textual nativo; PowerShell 5.1/7 tratamiento estructurado nativo. Oráculo semántico independiente Python stdlib comprueba registros previstos, resultado/estado exactos, repetibilidad, entradas/inventario intactos. Control discriminante de registro malformado/incorrecto en capa parser/oráculo adecuada. Sin afirmar análisis completo Bash/CMD ni rechazo idéntico.

| Entorno | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Linux Bash | P | P | P | P |
| macOS Bash | P | P | P | P |
| macOS Zsh | P | P | P | P |
| Windows CMD | P | P | P | P |
| Windows PowerShell 5.1 | P | P | P | P |
| PowerShell 7 | P | P | P | P |

## Seguridad y riesgos

Reutilizar shell_runtime, verified_executable, laboratory/Lab, environment, bounded, Worker y cases adecuados sin alterar harnesses históricos. Scripts/argv fijos, ejecutables confiables, espacio privado, entradas ficticias, tiempo/salida acotados, estado y resultado exactos; verificar propiedad, contención, identidad e inventario, rechazar enlaces/reparse points, objetivos inesperados y sustituciones. Limpieza falla de forma cerrada. Sin comandos arbitrarios/eval, ejecución Markdown, red externa, descargas/instalaciones, elevación, cambios de política, configuraciones personales, secretos reales, borrado amplio ni tareas persistentes. Registros sanitizados; hijo directo acotado no es sandbox de código hostil. Runtime obligatorio ausente, oráculo o limpieza fallidos bloquean gate, sin omisión/sustitución silenciosa. Riesgos: suplantación de herramienta, colisiones, hijo huérfano, datos malformados, falsa compatibilidad, exposición, expansión de alcance. Usar controles existentes y pruebas negativas discriminantes mínimas; sin cuota artificial ni supervisor nuevo.

## Plan de implementación y tareas

- 08A / T01–T03: verificar baseline/gobernanza; consolidar Sprint 07; registrar spec, plan, tareas y criterios trilingües. Solo nueve docs aprobados; sin lecciones, manifiesto, scripts, pruebas, workflow ni PR.

- 08B / T04–T06: autorizar por separado nueve lecciones EN, equivalentes PT-BR/ES, verificar enlaces, paridad semántica, seguridad y plantilla; tras existir las 27 actualizar solo nueve estados M06 y expectativas curriculares existentes necesarias; conservar 147 blobs anteriores.

- 08C / T07–T09: autorizar por separado cuatro escenarios, regresiones sintéticas mínimas, grupo locales y un paso workflow; scripts/m06_smoke.py, tests/test_m06_smoke.py, scripts/validate.py, .github/workflows/quality.yml según necesidad; PR borrador. Conservar 148 métodos históricos/runner, gates anteriores. 54 pasos CI previstos, no evidencia.

- 08D / T10–T12: logs reales tres runners, HEAD/tree exactos, Codex, corregir findings materiales solo con autorización, Final Pre-Merge Audit independiente AC-08.01–22. Detener ciclos diagnósticos especulativos; excepciones de cobertura requieren aprobación.

- 08E / T13–T14: autorizar por separado squash con expected HEAD, comprobar revisión automática si activada; verificar main firmada, tree exacta, parent único, rama eliminada, ruleset, CI posterior real; autorizar por separado cierre trilingüe 24/24.

## Criterios de aceptación

- [ ] AC-08.01 · Cierre Sprint 07 consolidado con evidencia real
- [ ] AC-08.02 · Baseline/gobernanza exactas conservadas
- [ ] AC-08.03 · Spec, plan y tareas trilingües aprobados
- [ ] AC-08.04 · Nueve IDs M06 conservados
- [ ] AC-08.05 · 27 archivos localizados y 270 secciones materializados
- [ ] AC-08.06 · 147 blobs anteriores de lecciones idénticos
- [ ] AC-08.07 · Paridad estructural y semántica material EN/PT-BR/ES
- [ ] AC-08.08 · Títulos, objetivos, orden, prerrequisitos canónicos
- [ ] AC-08.09 · 264 rutas reservadas conservadas
- [ ] AC-08.10 · Inventario Standard intacto
- [ ] AC-08.11 · Contrato 0.2.0 intacto
- [ ] AC-08.12 · 58 publicados / 30 planificados solo tras materialización
- [ ] AC-08.13 · S1 descubrimiento y tratamiento de ausencia
- [ ] AC-08.14 · S2 espacio, rutas y contexto
- [ ] AC-08.15 · Editor y Git documentales, sin homologación indebida
- [ ] AC-08.16 · Runtimes opcionales y requisitos de ejecución claros
- [ ] AC-08.17 · S3 ciclo supervisado, comprobación nativa y salida efectiva
- [ ] AC-08.18 · S4 transporte e interpretación según cobertura declarada
- [ ] AC-08.19 · S4 repetibilidad y conservación del estado esperado
- [ ] AC-08.20 · Seguridad, límites, limpieza y regresiones negativas discriminantes
- [ ] AC-08.21 · CI real tres runners, 24 slots obligatorios y gates históricos
- [ ] AC-08.22 · Codex HEAD exacto y auditoría final independiente
- [ ] AC-08.23 · Squash autorizado explícitamente y verificado
- [ ] AC-08.24 · Validación posterior real y cierre oficial

## Evidencias y gobernanza

Todos los criterios pendientes de sus gates. P = slot obligatorio planificado; DOC = documental/manual; QA = evidencia harness. Registrar SO/shell/versión, operación fija, estado, oráculo y limpieza reales; separar observaciones nativas, supervisión harness, pruebas sintéticas y evidencia documental; sin multiplicación por idioma ni PASS futuro. Ruleset 28407104, checks estrictos, historial lineal, hilos resueltos, sin bypass/push directo main, solo squash, auto-merge desactivado, eliminación automática feature. Conventional Commits inglés. Sin release ni próxima sprint sin aprobación.

Inventario Standard: cuestionarios 12/12/12, retos 4/4/4, preguntas técnicas 8/8/8, proyectos 3/3/2, simulacros 1/1/1 (30/45/60 min), 75 registros de evaluación, 120 operaciones de referencia, 14 categorías.

[Hoja de ruta](../../roadmap.es.md) · [Constitución](../project-foundation/constitution.es.md) · [Contrato](../project-foundation/contracts/README.es.md) · [M05](../shell-scripting-automation/README.es.md).

## Candidato de contenido Sprint 08B (sustituye estado de contenido pendiente de 08A)

08B materializa las nueve lecciones canónicas M06: 27 archivos localizados, 270 secciones ordenadas no vacías, 264 ocurrencias de enlaces locales y tres referencias externas a Git Study Guide independiente, 75 ocurrencias de bloques de código/datos (25 por locale, idénticos por lección), 1698 líneas de lecciones. Los 147 blobs anteriores se conservan; solo nueve estados M06 pasan a published tras existir todos los archivos en árbol preparado. Candidato: 58 publicados / 30 planificados, 174 archivos de lecciones, 88 IDs, 264 rutas, Standard, schema 0.2.0. Tres expectativas existentes de publicación en tests/test_curriculum.py adaptadas (conjunto de módulos publicados, 174 rutas, colisión planificada movida a M07); métodos históricos y controles negativos conservados. Checks estáticos de blobs Git preparados: títulos, objetivos, secciones ordenadas, prosa no vacía, enlaces locale/prerrequisito/navegación, líneas físicas y paridad de ejemplos cercados; ningún destino local ausente. Sentidos didácticos EN/PT-BR/ES revisados durante autoría. Ejemplos y actividades manuales/documentales, no evidencia nativa ejecutada. Git, Python y runtimes opcionales siguen opcionales al estudiante; ejemplo foreground de ciclo independiente de Python no es ejecución S3 por harness. Límites de evidencia S3/S4 intactos. Sin cambios de harness, workflow, lecciones anteriores, README ni scripts QA. 148 métodos históricos por runner conservados en código; sin afirmar nuevo CI, ejecución unitaria local o nativa. 24 slots nativos S1–S4 obligatorios pendientes 08C/08D; 24 AC pendientes de adjudicación apropiada. Sin PR, merge, release ni implementación 08C en esta etapa.

## Candidato funcional Sprint 08C

S1–S4 fijos implementados en scripts/m06_smoke.py y seis métodos sintéticos discriminantes en tests/test_m06_smoke.py; añadidos un paso CI M06 y un grupo de locales. Observaciones nativas obligatorias planificadas: 24 slots (4 Ubuntu, 8 macOS, 12 Windows), diez invocaciones de fases nativas por shell (60 previstas), seis sondas de versión separadas. S1 resolución fija comparada con ejecutable confiable, búsqueda ausente con estado explícito; S2 identidad cwd real, lectura relativa con espacio en nombre, lectura ausente fallida, inventario intacto; S3 observaciones nativas ausente/listo de bytes de disponibilidad propios, inicio, identidad, salida cooperativa 0 y reap supervisados por Worker M04 retenido, no seis supervisores nativos. S4 dos lecturas buenas idénticas, contraste sintácticamente válido con count incorrecto, transporte textual exacto Bash/Zsh/CMD o campos tipados PowerShell, oráculo independiente Python stdlib JSON/CSV rechaza contraste semántico; sin afirmar rechazo universal de parser. Scripts fijos, Lab privado, tiempo/salida acotados, streams/estado exactos, snapshot work excluye atime/caché runtime; sin servicio externo ni nueva instalación. Git/editor/herramientas opcionales documentales, Python/Git opcionales para estudiantes. Sin afirmar ejecución por implementación; CI y Codex pendientes de comprobación. 148 métodos históricos por runner conservados; seis nuevos implican 154 por runner / 462 agregados previstos, no resultados reales. Todos 174 blobs de lecciones y manifiesto intactos; candidato 58 publicados / 30 planificados, 88 IDs, 264 rutas, Standard y 0.2.0 intactos. AC pendientes de adjudicación, sin merge ni release.
