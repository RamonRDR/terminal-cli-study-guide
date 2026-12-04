# Sprint 07 · Scripts de shell y automatización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Estado: Sprint 07A aprobada, solo documentación. 07B–07E requieren aprobación separada. Aún no hay implementación ni evidencia nativa M05.

## Alcance y baseline

Main `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · Tree `a8639a31b0054a44041f83edc32489161844f8d4` · Manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c` · [RC06-16](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Preservar 10 módulos, 88 IDs, 264 rutas reservadas, 117 blobs de lecciones existentes, 39 publicados / 49 planificados, Standard y contrato 0.2.0. M05 tiene 10 lecciones intermedias existentes (senioridad recomendada mid-level), prerrequisitos M02/M03/M04. Entregar 30 archivos localizados y 300 secciones ordenadas solo en 07B; meta 49 publicados / 39 planificados y 147 archivos de lecciones. Sin nuevos IDs, cambios de dependencias, evaluaciones, proyectos, release, integración con sitio ni infraestructura.

[Manifest](../../../curriculum/manifest.json) · [Roadmap](../../roadmap.es.md) · [Contract 0.2.0](../project-foundation/contracts/README.es.md) · [Constitution](../project-foundation/constitution.es.md) · [M04](../processes-permissions/README.es.md).

## Currículo canónico

| ID | Título | Objetivo | Prerrequisitos |
|---|---|---|---|
| `m05.script-basics` | Estructura de scripts | Reconocer puntos de entrada y requisitos del intérprete | `m02.encoding`, `m03.environment-diagnostics`, `m04.troubleshooting` |
| `m05.script-arguments` | Argumentos y entrada | Validar argumentos de scripts y tratar entradas ausentes | `m05.script-basics` |
| `m05.conditions` | Condicionales | Expresar decisiones con condiciones explícitas y comprobaciones de estado | `m05.script-arguments` |
| `m05.loops` | Bucles e iteración | Iterar sobre registros desechables con comportamiento previsible | `m05.conditions` |
| `m05.functions` | Funciones y reutilización | Organizar lógica reutilizable con entradas y resultados explícitos | `m05.loops` |
| `m05.error-handling` | Gestión de errores | Gestionar fallos sin ocultar el estado de salida | `m05.functions` |
| `m05.logging` | Registros y observabilidad | Registrar eventos útiles sin datos sensibles | `m05.error-handling` |
| `m05.idempotency` | Idempotencia y simulación | Diseñar operaciones repetibles y anticipar efectos | `m05.logging` |
| `m05.scheduling` | Conceptos de programación de tareas | Comparar modelos de programación sin instalar tareas persistentes | `m05.idempotency` |
| `m05.portable-automation` | Automatización portable | Separar intención lógica de implementación por shell y probar supuestos | `m05.scheduling` |

## Cobertura representativa

Cinco escenarios funcionales fijos por entorno: Bash Linux, Bash macOS, Zsh macOS, Windows CMD, Windows PowerShell 5.1, PowerShell 7. Total 30 slots nativos planificados: Ubuntu 5, macOS 10, Windows 15. Los 30 son obligatorios en el plan aprobado; un escenario puede incluir varias invocaciones positivas/negativas acotadas, no slots curriculares extra. Registrar ejecuciones reales, evidencias y fallos por separado. No multiplicar recuentos por idioma ni pruebas sintéticas. Runtime no disponible, limpieza insegura o fallo de oráculo obligatorio bloquea el gate. Excepción material de alcance exige autorización explícita y documentación, nunca omisión silenciosa ni sustitución.

- S1 · Estructura y argumentos (script-basics, script-arguments): intérprete confiable explícito y script fijo; argumento válido produce resultado esperado, argumento obligatorio ausente falla con código no cero esperado y mensaje acotado.
- S2 · Control de flujo (conditions, loops, functions): registros desechables finitos; condición explícita, iteración acotada y función reutilizable o subrutina CMD producen resultado exacto, incluida rama de contraste.
- S3 · Errores y registros (error-handling, logging): fallo benigno deliberado conserva código no cero; registros fijos de evento/categoría no exponen secreto, entorno bruto, ruta privada ni identificador. Demostrar éxito normal por separado; distinguir código nativo de fallo de cmdlet.
- S4 · Idempotencia y simulación (idempotency): fixture privado, simulación conserva estado; primera operación real crea o actualiza solo fixture aprobado, segunda produce mismo estado previsto sin mutación adicional. Comprobar bytes/inventario y limpieza; rechazar destinos inesperados.
- S5 · Portabilidad (portable-automation): misma pequeña tarea lógica y resultado esperado en implementaciones propias de cada shell, con argumento fijo que contiene espacios y supuestos explícitos de quoting, encoding y estado; sin sintaxis universal ni equivalencia por alias.

Programación de tareas (m05.scheduling) solo documental: comparar conceptos de cron, launchd y Programador de tareas de Windows, horarios, entorno, registros, solapamiento y fallos con agendas ficticias. Sin ejecutar comandos de programación, tareas persistentes, servicios en segundo plano ni almacenamiento de credenciales; sin verificación nativa.

## Seguridad y límites de ejecución

Usar solo biblioteca estándar Python para QA de mantenedores, scripts/argv fijos e intérpretes confiables verificados, tiempo/salida acotados, códigos explícitos y salida/estado de fixture esperados. Reutilizar controles adecuados existentes, directorios desechables nuevos y privados, nombres fijos y entradas ficticias; sin cadenas arbitrarias de shell ni eval, extracción/ejecución de Markdown, red externa, secretos reales, elevación, cambios de política de ejecución, configuración de sistema ni borrado amplio. Verificar fixture regular propio y confinamiento; rechazar enlaces/reparse points, entradas inesperadas o sustitución antes de mutar; limpieza solo de artefactos propios conocidos, fallo cerrado ante estado incierto. Evitar nuevo supervisor de procesos o framework diagnóstico salvo riesgo/evidencia material y alcance aprobado por separado. Subrutina CMD, función POSIX y función PowerShell son mecanismos distintos; sin afirmar compatibilidad sin prueba. Enseñar precondiciones locales y alternativas seguras; Git Bash/WSL/emuladores no certificados.

## Plan de implementación y tareas

- 07A / T01–T03: comprobar baseline y gobernanza, consolidar cierre Sprint 06 en tres idiomas, registrar esta especificación, plan, tareas y criterios. Solo documentación; sin editar lecciones, manifiesto, pruebas, scripts ni workflow.
- 07B / T04–T06: tras aprobación, escribir 10 lecciones EN y equivalentes PT-BR/ES, 30 archivos con 10 secciones ordenadas no vacías cada uno; verificar enlaces locales, títulos/objetivos canónicos, ejemplos y seguridad. Solo cuando existan todos los archivos, cambiar exactamente los diez registros M05 a published; adaptar expectativas documentales existentes solo con autorización separada.
- 07C / T07–T09: tras aprobación, implementar cinco escenarios fijos en cada uno de seis entornos y regresiones unitarias mínimas discriminantes, incluidas entrada negativa, estado de fallo, ausencia de mutación y guardas de limpieza. Preservar gates previos; añadir un paso M05 al CI y regresión curricular/localización según necesidad. Sin cuota artificial de unitarios ni subprocessos; registrar recuentos reales. Abrir PR candidato draft solo en alcance autorizado.
- 07D / T10–T12: leer logs reales de tres runners, comprobar HEAD/tree exactos, Codex Review, corregir findings materiales solo con aprobación, Final Pre-Merge Audit separada AC-07.01–22. Evitar ciclos diagnósticos especulativos; reconsiderar cambios materiales de cobertura solo con autorización explícita.
- 07E / T13–T14: autorizar squash por separado con expected HEAD tras auditoría; validar tree real de main, parent único, firma, eliminación de rama, ruleset y CI posterior; registrar cierre 24/24 solo con evidencias.

## Criterios de aceptación

- [ ] AC-07.01 · Cierre Sprint 06 consolidado con evidencias reales
- [ ] AC-07.02 · Baseline exacta y gobernanza preservadas
- [ ] AC-07.03 · Especificación, plan y tareas trilingües aprobados
- [ ] AC-07.04 · Diez IDs canónicos M05 existentes preservados
- [ ] AC-07.05 · 30 archivos de lecciones localizados presentes
- [ ] AC-07.06 · 117 blobs de lecciones previas idénticos
- [ ] AC-07.07 · Paridad estructural y semántica material EN/PT-BR/ES
- [ ] AC-07.08 · Títulos, objetivos, orden y prerrequisitos canónicos
- [ ] AC-07.09 · 264 rutas reservadas preservadas
- [ ] AC-07.10 · Inventario Standard intacto
- [ ] AC-07.11 · Contrato 0.2.0 intacto
- [ ] AC-07.12 · 49 publicados / 39 planificados solo tras materialización
- [ ] AC-07.13 · Estructura de scripts y argumentos demostrados por S1
- [ ] AC-07.14 · Condicionales, bucles finitos y reutilización demostrados por S2
- [ ] AC-07.15 · Estado de fallo preservado por S3
- [ ] AC-07.16 · Registros sanitizados demostrados por S3
- [ ] AC-07.17 · Idempotencia y simulación sin mutación demostradas por S4
- [ ] AC-07.18 · Programación solo documental, sin tareas persistentes
- [ ] AC-07.19 · Intención portable específica por shell demostrada por S5
- [ ] AC-07.20 · Seguridad, oráculos representativos estrictos, limpieza y regresiones negativas
- [ ] AC-07.21 · CI real en tres runners, 30 escenarios nativos obligatorios y regresiones previas
- [ ] AC-07.22 · Codex en HEAD exacto y auditoría final independiente
- [ ] AC-07.23 · Squash explícitamente autorizado
- [ ] AC-07.24 · Validación posterior real y cierre oficial

## Evidencias y gobernanza

Todos los criterios quedan pendientes hasta adjudicación en sus gates respectivos. Registrar versión real del shell, escenario fijo y estado/resultado esperado; distinguir revisión de fuente, métodos sintéticos y ejecución nativa real. Mantener los 142 métodos unitarios históricos por runner y gates nativos anteriores; no afirmar recuentos futuros como realizados. Ruleset 28407104, checks obligatorios estrictos, historial lineal, sin bypass, sin push directo a main, solo squash, resolución de threads, sin auto-merge. Conventional Commits en inglés. Sin release ni próxima sprint sin autorización separada.

## Candidato Sprint 07B–07C (RC07-01; sustituye estado de implementación pendiente de 07A)

07B materializó 30 archivos localizados M05 con 300 secciones ordenadas, 294 ocurrencias de enlaces locales y 81 ocurrencias de bloques de código; los 117 blobs de lecciones anteriores quedaron idénticos. Solo diez estados M05 del manifiesto cambiaron a published (49 publicados / 39 planificados, 147 archivos de lecciones); tres expectativas curriculares existentes se ajustaron sin añadir métodos. 07C añade un harness fijo M05, seis métodos sintéticos de regresión, grupo de localización M05 y un paso de workflow. Sin cambios de lección, manifiesto, harness M00–M04 ni método de prueba anterior en 07C. Reutilizar resolución confiable de runtime, laboratorio privado, comprobación exacta de fixtures y ejecución acotada del hijo directo de M04; sin nuevo supervisor de procesos. Materializar scripts ASCII fijos (CMD CRLF, POSIX LF, archivo de script PowerShell; sin cambiar política); dominio fijo de entradas, sin ejecutar Markdown. S1 válido/ausente, S2 registros finitos con rama contrastante y función/subrutina, S3 éxito/fallo con flujos separados exactos y distinción explícita entre fallo nativo y error terminante en PowerShell, S4 creación real si falta de result.txt propio, comprobaciones de simulación y repetición (bytes, identidad, inventario, tamaño y metadatos de escritura; atime y caché de runtime excluidos), S5 argumento fijo entre comillas y entrada ausente. S4 rechaza destino desconocido/conflictivo antes del lanzamiento; noclobber POSIX y CreateNew PowerShell añaden protección, CMD depende de ausencia comprobada y laboratorio nuevo privado con único escritor, no atómico frente a cambios concurrentes hostiles. Fixture usa ready más LF (CMD CRLF); fixture nativo representativo, no ejecución del ejemplo manual de la lección. Sondas de versión separadas de recuentos principales; programación sigue solo documental. Esperado por fuente: 30 slots obligatorios (5/10/15), 68 invocaciones de escenario (11/22/35) más seis sondas de versión, 148 métodos por runner / 444 agregados (142 históricos más seis M05 por runner), 51 pasos de workflow. Recuentos planificados, no evidencia PASS. Sin afirmar ejecución local o nativa de pruebas en esta etapa. Fallo obligatorio de runtime, flujo, fixture, limpieza u otro bloquea gate. Sin excepción de cobertura ni cambio de política. Findings anteriores permanecen cerrados bajo baseline conservada y sujetos a gates reales de regresión. PR draft, CI/Codex en HEAD exacto y auditoría independiente requeridos antes de squash autorizado por separado.
