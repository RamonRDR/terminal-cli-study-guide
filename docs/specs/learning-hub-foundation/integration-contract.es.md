# Contrato de integración

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Especificación](README.es.md) · [Handoff](handoff.es.md)

## Identidad y responsabilidades

El guía MIT independiente es canónico. Manifiesto Standard 0.2.0; catálogos de comandos, evaluaciones, entrevistas y simulacros 1.0.0. Diez módulos, 88 entradas publicadas (58 lecciones, ocho proyectos, 14 categorías de referencia y ocho entradas de navegación de evaluaciones), 264 rutas localizadas, cero planificadas. Los 75 registros son 36 quizzes, 12 retos, 24 preguntas técnicas y tres simulacros; ocho proyectos separados. Comandos: 120 intenciones, 14 categorías, seis entornos. No duplicar traducciones, variantes ni navegación.

Conservar IDs nativos, orden base 1, prerrequisitos anteriores, mapas de locale (en, pt-BR, es), dificultad y recommendedSeniority independientes. Namespace por guideId/tipo/ID estable. Derivar anterior/siguiente del orden del manifiesto (null en extremos); conservar sourceIds, entryId, parentEntryId, IDs de ronda, categoryId, intentId y variantId; sin asociaciones inferidas. Distribuciones junior/mid-level/senior: quizzes 12/12/12, retos 4/4/4, preguntas 8/8/8, proyectos 3/3/2, simulacros 1/1/1 (30/45/60 minutos).

Semántica quiz: ID de opción, booleano o cadena aceptada de tipo exacto; sin coerción, trim ni ejecución. Rúbrica manual y veto crítico de retos preservados; entrevistas C/J/V/S 0–8 y simulacros 0–24. Respuestas públicas y feedback humano, sin certificación, promesa de respuestas ocultas ni agregación de competencia. Retos local_only; entrevistas/simulacros local_only/manual/documentary, verified=false/nativeCredit=false. Conservar estados de comandos y clasificaciones del evidence-map; CI fijo no es crédito del estudiante.

## Frontera de confianza offline

Lock 1.0.0 externo, JSON UTF-8 estricto, versiones exactas y once blobs íntegros; revision/tree SHA-1 minúscula íntegra. Usar lock y checkout de tooling aprobados independientemente, base Git local confiable y binario Git resuelto. Autoconsistencia no es aprobación; identidad de objeto no verifica firma. Consumidor lee objetos brutos, verifica hashes/tipos/tamaños y bytes exactos de schemas, inventario íntegro de staging, proyecciones exactas y referencias locales sin ejecutar código del snapshot ni Markdown. Sin checkout, replacement, red, filtros, hooks ni imports del snapshot.

Límites: 1024 archivos y 1024 directorios, 2 MiB/blob, 16 MiB contenido expandido, 16 MiB metadatos de trees, lock 32 KiB, 32 niveles, 240 caracteres ASCII por ruta, 60 segundos/operación Git, 240 segundos totales (comprobaciones cooperativas entre operaciones acotadas; cleanup puede añadir tiempo). Batch-check de tamaños antes de lectura por lotes acotados; lotes de trees por nivel y blobs deduplicados evitan cientos de procesos. Rechazar aliases, symlinks, submódulos, otros modos, nombres reservados y colisiones case/prefijo. Staging privado desechable de escritor único; inventario bruto antes/después y staging exactos. Cleanup via TemporaryDirectory, fallos retornan no cero. No sandbox de concurrencia hostil; atime y cachés runtime excluidos.

Registry actualmente admite solo python/git; terminal-cli es propuesta de adaptador futuro, no enum publicado. Conservar pins/orden y mapear reference-category y challenge explícitamente. Registry/site futuros poseen activación, saneamiento/renderizado, fallback accesible y progreso por ID/revisión; sin llamadas GitHub por visitante ni shell servidor. Sin release, CTA, activación de ruta, runtime, grader, simulador ni crédito nativo nuevo.

## Referencias offline admitidas y diagnósticos

El consumidor comprueba enlaces/imágenes Markdown inline (título opcional entre comillas o paréntesis), referencias definidas completas/colapsadas/cortas, HTML estático a href e img src, anclas HTML explícitas id/name e IDs de títulos ATX/Setext en la gramática acotada del guía. Código cercado/indentado, código inline y comentarios son inertes. Rutas y fragmentos locales se resuelven por inventario exacto sensible a mayúsculas y anclas de títulos/explícitas; no se consultan referencias externas http/https/mailto. Formas activas no admitidas detectadas por la gramática fallan cerradas. No es parser CommonMark/GFM/HTML completo, saneador ni renderizador; sintaxis más rica exige extensión revisada antes del uso. CLI HOLD emite solo categorías fijas acotadas, nunca excepciones arbitrarias, rutas privadas, argv ni streams de procesos.
