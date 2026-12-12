# Sprint 14 · Fundación Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `d1f8243e1acb9c6f2630a34e87d372445599c660` · Tree `29a02edd279ab2e7206144dfac0aeb6f593953a3` · Parent `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Ruleset 28407104 · PR #14 MERGED · AC-13.24 7650246463 · AC-13.23 7644872738 · FMA-13.01-R2 7644603669 · CI 48933483400 attempt 1 SUCCESS.

Evidencia histórica reutilizada, no reejecutada: 669/669 ejecuciones unitarias (223 por runner), 63/63 etapas, 18 slots M09, 48 llamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones; nueve proyecciones Python, 27 rondas, 108 anclas, 189 enlaces, 35 fuentes/105 rutas. 24/24 Sprint 13; proyecto 14/19 (73,68%). Todos AC abajo pendientes de evidencia, alcance 14A solo candidato.

## 1. Alcance y fuentes normativas

14A es exclusivamente documental. El guía público independiente MIT sigue siendo canónico; EN primario, paridad PT-BR y ES. Standard ya materializado, aún sin release ni integración externa. Arquitectura e Integración v1.17 (incluido Assessment Standard v1.0), Curriculum & Learning Paths v1.1, Checklist Maestro v1.3 (gates 01/02, especialmente 02.03/06/07/09/10/12), constitución y ADRs 0001–0009 rigen esta propuesta. No se publican URLs privadas de Drive. Release posterior, registry/perfil/enlaces recíprocos, autoría de rutas, website/runtime, identidad visual, presentación README y administración requieren aprobación propia. Sin infraestructura de pago, Python/Git obligatorios al estudiante, evaluación IA ni simulador.

Comparación de solo lectura: schema 1.0.0 del registry y catalog.py en commit 40e80eecc2463679b5378c6899336bae590762f4 admiten solo adaptadores python/git; Python precede Git. Terminal no es entrada publicada. Nombre terminal-cli para futuro adaptador es propuesta, no enum soportado ni cambio aprobado del registry. Mantener contratos nativos, tipo reference-category, dificultad y formatos de evaluación; extensión revisada posterior debe mapearlos explícitamente (incluido challenge, no coding-exercise), añadir después de entradas publicadas y conservar pins existentes. Sin entrada placeholder, CTA ni release inventada. Ruta Junior Python Backend podrá referenciar IDs reales de guía/módulo/entrada y pin aprobado; no crear ni activar ruta aquí.

Precedentes: releases Python v2.0.0 y Git v1.0.0 usan revisiones inmutables de contenido distintas (03e91ff9952f2b02293f16a11260d166eb00ea8a y 03c30438a5490d6c8f9b22dbf457a644658e042f), commits de release y tooling confiable; no copiar schemas a ciegas. AC-27 del registry aísla adquisición fijada de solo lectura y sincronización desechable del QA offline. Esta sprint prepara solo contrato del guía; sin escrituras en otros repositorios.

[Sprint 13 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI push/main 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · [Registry catalog](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/catalog/technologies.json) · [Registry schema](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/schemas/technology-catalog.schema.json) · [Registry AC-27](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/docs/integration-qa-ac27.md) · [Python reference](https://github.com/RamonRDR/python-study-guide/blob/36e13115cac25af90f604a54983f240b5000884e/docs/specs/learning-hub-foundation/handoff.md) · [Git reference](https://github.com/RamonRDR/git-study-guide/blob/706105ee5ef51befd2282a143e7deafd256c61a8/docs/specs/project-foundation/handoff.md)

## 2. Contenido canónico y mapeo del consumidor

Snapshot fuente es el commit firmado de cierre de Sprint 13, no main flotante: 10 módulos, 88 entradas (58 lecciones, 8 proyectos, 14 categorías de referencia, 8 entradas de navegación de evaluaciones), 264 rutas localizadas, 88/0 publicados, 75 registros canónicos (36 quizzes, 12 retos, 24 preguntas técnicas, 3 mocks) más 8 proyectos, 120 intenciones/14 categorías/6 entornos. No contar traducciones, variantes ni entradas de navegación como actividades adicionales. Conservar orden explícito base 1 de módulo/entrada, IDs nativos exactos, mapas de locale, prerrequisitos anteriores, dificultad/recommendedSeniority independientes. Namespace guideId + tipo de entidad + ID estable; navegación deriva del orden del manifiesto, null en extremos; conservar rutas, sourceIds y propiedad (entryId para quiz/reto/entrevista; parentEntryId e IDs de ronda para mock; categoryId e intentId/variantId para comandos). No inferir asociaciones ni migrar IDs. Los 264 archivos curriculares y catálogos/schemas existentes siguen idénticos en bytes.

Distribuciones Standard Junior/Mid-level/Senior: quizzes 12/12/12, retos 4/4/4, preguntas 8/8/8, proyectos 3/3/2, mocks 1/1/1 (30/45/60 min). Quiz 24 choice, 6 boolean, 6 text exacto: reutilizar semántica de grade existente (ID de opción/bool/cadena aceptada de tipo exacto; sin coerción, trim, eval ni ejecutar respuesta). Retos manuales usan rúbrica humana nativa y veto crítico; entrevistas C/J/V/S 0–8, mocks 0–24. Conservar soluciones públicas, profundizaciones y feedback humano; sin garantía de respuestas ocultas, certificación ni agregación de competencia. Sin afirmar browser-compatible: retos local_only, campos de evidencia documental/nativa mantienen sentido original, entrevistas/mocks local_only/manual/documentary verified=false/nativeCredit=false. Escenarios fijos CI no son ejecución del estudiante ni crédito de catálogo. Conservar estado/evidencia de variantes y clasificaciones del evidence-map sin promoción.

## 3. Lock externo y frontera de confianza

Proponer lockVersion exacta 1.0.0, guideId terminal-cli-study-guide, revision y tree (SHA-1 íntegra de 40 hex minúsculos), objeto versions con manifest 0.2.0, commands/assessments/interviews/mocks cada 1.0.0, objeto blobs con las once rutas fijas de la tabla inferior (IDs Git blob exactos). Todos campos obligatorios, sin extras, duplicados, números no finitos o fraccionarios, versiones no soportadas, revisiones mezcladas ni refs abreviadas/simbólicas. JSON UTF-8 estricto; subset documentado Draft 2020-12, no certificación JSON Schema general. Lock fuera del snapshot de contenido; fixture de referencia versionada no es lock activo. Lock inicial apunta contenido Sprint 13 ya aprobado, nunca incorpora SHA futura del tooling o release en sí. Revisión íntegra de tooling aprobada por mantenedor, revisión de handoff y tag/commit de release son distintas y registradas externamente tras gates reales. Sin tag ni lock activo de sitio/registry ahora.

Confiar en lock y checkout de tooling aprobados independientemente, base Git local confiable y binario Git resuelto; comprobar lock contra pin íntegro aprobado antes de adopción (lock no confiable autoconsistente no es autorización). Leer objetos brutos por ID íntegro con replacement objects deshabilitados, sin fetch ni protocolos de red, sin filtros/hooks de checkout ni imports del snapshot, sin ejecutar contenido. Validar commit y tree solicitados, identidad recursiva completa de ruta/modo/blob, hashes Git blob y tamaños brutos; comparar bytes de schemas soportados confiables y contratos semánticos exactos, no schemas suministrados por snapshot no confiable. Identidad Git no equivale a verificación de firma; procedencia de baseline firmada registrada aparte. Staging solo en directorio nuevo privado desechable de escritor único, disjunto de fuente/tooling/lock. Rechazar symlinks, submódulos, modos de archivo distintos de 100644, alias hard-link/reparse points, traversal, colisiones case/prefijo, nombres reservados Windows, caracteres de control/ambiguos y archivos inesperados; validar rutas POSIX relativas y padres antes de materializar. Todos archivos fuente son datos inertes, no allowlist de ejecución.

| Path | Git blob SHA |
| --- | --- |
| `curriculum/manifest.json` | `8b3e22dce9d3d5719b94bdf35de56c11ee657758` |
| `curriculum/command-catalog.json` | `a76c60380bf19cf6bf9ee4f518081494d71366b5` |
| `curriculum/assessment-catalog.json` | `16735c1a0665f9983ebc54307837da562033df5a` |
| `curriculum/interview-catalog.json` | `e8ad6bd834473102b46eec2039fc425a5f8e9aae` |
| `curriculum/mock-catalog.json` | `617b883336ed645dfdbaaee1564a1962e23e6ebc` |
| `schemas/curriculum-manifest.schema.json` | `c7fa193986d5adf437b2fbb353e78fb5d3084023` |
| `schemas/command-catalog.schema.json` | `f49e46c634880bc25217c736702333e0a7be78a0` |
| `schemas/assessment-catalog.schema.json` | `de14afdbc3c5eb752d4b42e0f02eb13d9536dd7f` |
| `schemas/interview-catalog.schema.json` | `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` |
| `schemas/mock-catalog.schema.json` | `bbd6bf543e1a1cbc852a30aa3bac30c9434ea620` |
| `docs/specs/command-reference/evidence-map.json` | `d996f99f19bc20d016b089cb2b1222539785390a` |

## 4. Importación, validación y rollback

CLI de referencia de solo lectura propuesta: python -m scripts.learning_hub_consumer --repository PATH --lock PATH (ejecutar solo desde tooling aprobado aparte). Adquisición Git local fuera del alcance; sin red en validador o CI obligatorio aparte del checkout existente. Entorno explícito/binario absoluto confiable, shell=False, deshabilitar replacement objects y red, rechazar fetch parcial/promisor, limitar tiempo y salida antes de asignación, comprobar errores y limpieza. Tree baseline observado: 432 blobs regulares, 128 directorios, 6.083.711 bytes, mayor blob 617.794 bytes. Techos conservadores propuestos en este alcance fijo: 1024 archivos, 16 MiB totales, 2 MiB por blob, 60 segundos por operación Git; justificar batching acotado y plazo total en 14B y probar límites sin afirmar aislamiento de código hostil. Rechazar cualquier archivo adicional/ausente/modificado en staging frente al tree íntegro, no solo once blobs del lock; comparar inventario fuente antes/después sin mutarlo; no depender de filtros de working tree o índice Git del snapshot exportado. Retornar no cero y razón acotada saneada ante entrada inválida, éxito solo tras validación exacta y limpieza segura. Sin salida persistente, instalación, programador, ejecución arbitraria ni despliegue.

Reutilizar validadores puros confiables: validate_manifest, validate_catalog, validate_gap_adjudication, assessment strict_json/check_node/check_catalog/check_projection, interview/mock check_repository(manifest, tracked, read). Pasar inventario verificado en memoria/rutas y bytes brutos; no llamar tracked_regular_files o git ls-files en staging; adaptar orquestación en nuevo consumidor, conservar validadores/renderers históricos intactos. Comprobar cinco pares schema/catálogo y versiones, relaciones nominales, locale/orden, conteos, estado published, proyecciones exactas en bytes (comandos, quizzes/retos, entrevistas, mocks), evidence map, enlaces y fuentes requeridas; usar helpers confiables Markdown/ruta cuando adecuados. Resolver enlaces/assets locales en mismo pin; no buscar referencias externas, no tratar Markdown/HTML como ejecutable. Sitio futuro posee saneamiento, renderizado, fallback accesible y progreso local por ID/revisión, nunca solicitudes GitHub por visitante o shell servidor. Sin runtime habilitado. Calidad semántica sigue revisión humana separada.

Prueba de rollback local/sintética: validar A aprobado, intentar B con lock/snapshot errado/ausente/modificado y comprobar A retenido; validar B sintético distinto explícitamente permitido, seleccionar B solo tras PASS, reseleccionar A y comprobar identidad bytes/inventario. Sin activación producción, lock mutable de sitio ni despliegue; modelar selección solo como estado local de prueba. Probar pin íntegro real Sprint 13 mediante historial del checkout existente; exigir objeto presente, nunca fetch en validador; si checkout superficial CI no lo contiene, planear adquisición de historial acotada en 14C con aprobación explícita, fallar cerrado en ausencia. Sin afirmar rollback real ni atomicidad ante concurrencia hostil.

## 5. Entregables y gates de las fases

T01–T06 (14A): verificar baseline firmada/cierre, normas y precedentes solo lectura; definir inventario, frontera, contrato, plan y criterios; tres specs y tres roadmaps únicamente, un commit inglés, sin PR. T07–T09 (14B): nuevos schemas/revision-lock.schema.json, tests/fixtures/learning-hub/reference-lock.json, scripts/learning_hub_consumer.py, integration-contract y handoff localizados en este directorio; sin runtime nuevo ni mutación de currículo/validadores existentes. Contrato/handoff distinguen pin de referencia de tooling/release futuros revisados; documentar CLI exacta y ejemplos solo como datos. T10–T12 (14C): pruebas discriminantes tests/test_learning_hub_consumer.py y adaptación mínima necesaria de workflow existente si requiere historial; sin cuota de pruebas; conservar 223 métodos históricos por runner y 63 etapas existentes, documentar etapa adicional necesaria en vez de ocultarla. Snapshot fijado real, lock/schema/identidad/ruta/tamaño/timeout/relaciones estrictos, archivos ausentes/adicionales/modificados, fixtures negativas y repetición/rollback, sin ejecutar snapshot ni mutar fuente. Abrir PR Draft, registro trilingüe, Codex en HEAD exacto y leer logs concluidos de tres SOs. T13–T14 (14D): auditoría independiente separada y AC-14.01–22, paridad semántica, eficacia de pruebas, pin real y evidencias, HOLD ante hallazgos. T15 (14E): autorización explícita Ready/Codex/squash protegido, main firmada, tree exacto, padre, borrado branch y CI real push/main; AC-14.23–24 solo entonces. Cada fase autorización separada; sin correcciones/reintentos automáticos.

## 6. Política de riesgos y evidencias

Riesgos: revisión mezclada/confusión de confianza → lock externo íntegro y código confiable independiente; ataque de ruta/modo/tamaño → fallar cerrado antes de escribir; deriva schema → schemas confiables exactos más semántica; historial superficial incompleto → adquisición controlada explícita o HOLD; activación parcial → validar antes de seleccionar y rollback sintético; compatibilidad inflada → conservar etiquetas documentales y alcance exacto; acoplamiento → solo revisión de adaptador futura. Conservar OBS-12.01/OBS-13.01, OBS-07.01/08.01, excepción de cobertura CI-06.03, dos casos ilustrativos PS5.1, CMD ver/metadatos archivo en vez de invocación certutil/reconstrucción banners localizados, programación documental, sin crédito WSL/Git Bash/emulador, escritor único no sandbox de concurrencia hostil, exclusiones atime/cache runtime. Cero crédito nativo nuevo.

## 7. Criterios de aceptación

- [ ] AC-14.01 Baseline firmada y cierre Sprint 13 verificados
- [ ] AC-14.02 Tres specs, alcance, fuentes y separación de fases
- [ ] AC-14.03 264 rutas por SHA/modo; subconjuntos históricos 255/252/240
- [ ] AC-14.04 Manifiesto 0.2.0 Standard 10/88/264, 88/0, tipos exactos
- [ ] AC-14.05 75 evaluaciones, 8 proyectos, 120 intenciones/14 categorías y distribuciones
- [ ] AC-14.06 IDs nativos exactos, orden, locale y asociaciones tipadas; sin mapeo inventado
- [ ] AC-14.07 Schema lock externo 1.0.0 forma estricta, versiones y 11 blobs
- [ ] AC-14.08 Lock referencia apunta pin/tree real Sprint 13, no activo ni autorreferente
- [ ] AC-14.09 Tooling y bytes schema confiables independientes, sin ejecutar snapshot
- [ ] AC-14.10 Identidad Git bruta, sin replacement/fetch/filter, fallo cerrado ante objeto ausente/mezclado
- [ ] AC-14.11 Tree íntegro rutas/modos/hashes, confinamiento estricto y rechazo de colisiones
- [ ] AC-14.12 Consumo acotado, timeout, salida y diagnósticos saneados
- [ ] AC-14.13 Staging aislado inventario exacto; ausente/adicional/modificado rechazado; fuente conservada
- [ ] AC-14.14 Validación semántica estricta de manifiesto/catálogos/schemas/evidence-map confiables
- [ ] AC-14.15 Proyecciones deterministas exactas y validación de referencias internas
- [ ] AC-14.16 Semántica quiz, rúbricas manuales y clasificación de ejecución conservadas
- [ ] AC-14.17 Tres contratos y handoffs localizados; distinción release/tooling/contenido
- [ ] AC-14.18 Positivo fijado real, negativos discriminantes, repetición y rollback sintético
- [ ] AC-14.19 223 métodos históricos/runner y 63 etapas conservados; evidencias nativas y límites
- [ ] AC-14.20 Sin activación registry/site/runtime/release ni crédito nativo nuevo; responsabilidades explícitas
- [ ] AC-14.21 CI real concluido tres SOs, comparaciones nominales y pruebas discriminantes
- [ ] AC-14.22 Codex PASS en HEAD exacto y Final Pre-Merge Audit independiente
- [ ] AC-14.23 Squash protegido explícito con main firmada, tree/padre exactos y borrado branch
- [ ] AC-14.24 CI real postmerge y cierre oficial trilingüe 24/24
