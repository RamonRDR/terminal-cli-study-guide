# Contratos preliminares de la fundación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Estado: 0.2.0 aceptado en Sprint 02; sin cambios para el candidato Sprint 03. 0.1.0 aceptado en Sprint 01. Sin integración activa.

Instantánea histórica 0.1.0: las siete secciones y el párrafo de verificación siguientes conservan el diseño de Sprint 01D aceptado al cierre. Las afirmaciones en lenguaje de planificación se refieren solo a aquella etapa. Los cambios normativos actuales de publicación curricular están en Evolución del contrato 0.2.0 abajo; las disposiciones no modificadas siguen vigentes.

## 1. Manifiesto curricular
Inventario planificado canónico: [manifiesto](../../../../curriculum/manifest.json) y [esquema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M09, IDs estables de entrada mNN.slug-semántico, órdenes explícitos desde uno. IDs independientes de títulos traducidos; cambiar un ID requiere migración revisada. Orden de entrada es navegación, no afirmación de que toda entrada anterior sea obligatoria. Prerrequisitos de módulo son dependencias mínimas; los de entradas son IDs anteriores explícitos, pueden cruzar módulos y no pueden formar ciclos. Títulos y listas de objetivos requieren en, pt-BR y es. Dificultad y senioridad recomendada son campos independientes. Rutas planificadas reservadas, no documentos existentes; sin marcadores vacíos ni lecciones en 01D. Esquema 0.1.0 solo acepta estado planificado; requiere evolución revisada antes de materializar lecciones.

## 2. Localización
Una entrada semántica, tres rutas reservadas; sin conteos extra por idioma o shell. Inglés canónico para IDs estructurales, no sustituto de contenido traducido. Preservar significado y orden, usar títulos y objetivos localizados y luego verificar archivos reales antes de marcarlos disponibles. Rutas POSIX relativas canónicas. Exigir títulos de módulos no vacíos y listas de objetivos con igual cantidad en los tres idiomas; la equivalencia semántica y de orden todavía requiere revisión humana. Rechazar colisiones de archivos planificados y rastreados sin distinguir mayúsculas, conflictos de prefijo entre archivos y directorios y componentes con nombres de dispositivos reservados de Windows. Los directorios compartidos sin conflicto siguen siendo válidos. Sin enlaces privados de Drive públicos.

## 3. Referencia de comandos
14 categorías y meta total de 120 operaciones lógicas; asignación por categoría es presupuesto provisional, no 120 comandos implementados. Registros futuros tendrán IDs estables por intención y variantes explícitas por shell, sintaxis, parámetros, efectos, tipos de salida, errores, seguridad y evidencia de compatibilidad; sin equivalencia basada solo en alias. Catálogo e IDs de operaciones concretas quedan en Sprint 10.

## 4. Evaluación
Inventario Standard: cuestionarios 12/12/12, retos 4/4/4, preguntas técnicas 8/8/8, proyectos 3/3/2, simulacros 1/1/1 de 30/45/60 minutos. Niveles Junior/Mid-level/Senior. 75 registros de evaluación y ocho proyectos, distintos de las ocho entradas de navegación de evaluación. Objetivos de proyectos requieren datos desechables y luego instrucciones, validación y rúbricas; Local Application Runner incluye alternativa independiente de Python y evidencia para la ruta Junior Python Backend. Bancos, tareas y rúbricas son entregas futuras.

## 5. Compatibilidad
Registrar SO, ejecutable resuelto, versión de shell, comando fijo exacto y resultado en pruebas smoke. CMD usa compilación de Windows. Etiqueta del runner o prueba de versión no certifica toda sintaxis, Git Bash, WSL ni emuladores. Variantes no probadas siguen sin verificar. Ejemplos reales requieren evidencia específica; preservar diferencias GNU/BSD y texto/objetos.

## 6. Límites de ejecución
Práctica local en entornos desechables con datos ficticios, sin elevación obligatoria, credenciales reales, servicio de pago, ejecución arbitraria en servidor, simulador web, evaluación o entrevistador IA. Python/Git no son dependencias obligatorias del alumno. Validadores de bootstrap usan biblioteca estándar Python para mantenedores. Solo comandos fijos en pruebas smoke. Evaluador del esquema curricular implementa únicamente el subconjunto documentado de palabras clave, no un motor JSON Schema completo. Preflight supone checkout confiable y aislado; sin análisis exhaustivo de secretos ni certificación de seguridad.

## 7. Integración Learning Hub
Consumidor confiable independiente, contrato versionado y pin/lock exacto aprobado; usar staging y rechazar IDs inválidos, claves JSON duplicadas, rutas inseguras, symlinks/submódulos, contenido ausente/extra/modificado, versiones incompatibles y referencias rotas. No ejecutar código del snapshot. Mantener último pin aceptado y probar reversión. Esquema final, consumidor, lock de hashes y activación quedan en Sprint 14 o después; sin modificar registry, otra guía, sitio o publicación aquí.

## Verificación
Ejecutar los tres jobs existentes con paso de validación curricular y todas las pruebas. Fixtures negativas son mutaciones sintéticas, no currículo publicado. Review en HEAD exacto, auditoría separada, autorización explícita de squash, verificación posterior al merge. Sin cierre automático antes de evidencias.

## Evolución del contrato 0.2.0

Instantánea histórica de publicación Sprint 02; sustituida solo en recuentos de publicación por el candidato Sprint 03 abajo.

Contrato 0.2.0 (candidato Sprint 02): estado de guía planned sin entradas publicadas, in-progress con publicación parcial, published con todas; entradas planned o published. Published exige archivos UTF-8 exactos, rastreados, regulares y no vacíos en tres idiomas; lecciones requieren secciones localizadas ordenadas, objetivos correspondientes y navegación. Rutas planned siguen ausentes, incluidas colisiones sin distinguir mayúsculas. Prerrequisitos de entradas publicadas deben estar publicados. IDs, rutas, dependencias e inventario Standard preservados. Published significa disponibilidad en repositorio, no release. Solo M00 materializado aquí. Paridad semántica y corrección de ejemplos requieren revisión.

Markdown didáctico controlado: título seguido de línea vacía, fila independiente de enlaces simples de idioma en orden en/pt-BR/es y línea vacía. Siguen diez encabezados de secciones localizadas aislados. Objetivos son líneas de texto simple visible que coinciden exactamente con el orden de objetivos del manifiesto. La sección final de navegación contiene una fila independiente de enlaces simples: guía, lección anterior publicada si existe, siguiente publicada si existe. Etiquetas con texto legible; rutas relativas exactas, separador ` · `, sin envoltorios HTML ni Markdown. Cada sección necesita prosa visible significativa (cuentan etiquetas de enlaces de prerrequisitos/navegación); código inline o en bloque es complementario y no sustituye prosa, objetivos, encabezados ni navegación. Se permiten bloques de acentos graves/virgulillas de nivel superior con línea vacía antes de abrir; HTML bruto/comentarios, bloques indentados, citas, definiciones de referencia y escapes con barra invertida fuera de código quedan fuera del modelo. No es un renderizador Markdown general. Las pruebas fijas de shell nunca ejecutan Markdown.

Las líneas físicas usan solo LF o CRLF; CR aislado, otros separadores de control (incluidos NEL, U+2028/U+2029) y caracteres de control C0/C1 distintos de TAB y LF tras normalizar CRLF se rechazan en toda la lección, incluso en bloques de código. UTF-8 se lee sin conversión automática de saltos de línea. Para comprobar texto legible, las referencias HTML terminadas en punto y coma se decodifican una vez como texto; espacios, caracteres de ancho cero, rellenos Hangul invisibles, marcadores vacíos de lista/tarea y destinos de imágenes/enlaces no satisfacen por sí solos el requisito de prosa. Cuentan letras o números legibles en texto visible o etiquetas de enlaces; se mantienen la prosa multilingüe legítima, el texto numérico, las listas con contenido y el código complementario. Es una comprobación estructural, no una evaluación de calidad semántica ni un parser Markdown completo.

Sprint 01 y 01D cerradas, 24/24 aceptados. Tres runners aprobados, 22 pruebas y 16 fixtures cada uno, seis pruebas smoke fijas, cero errores. FMA-01–04 y CR-01 cerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

## Cierre Sprint 02 / candidato Sprint 03

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 y M01 materializados (16 entradas, 48 archivos de lecciones), 72 entradas planificadas. Contrato 0.2.0 aceptado en Sprint 02 sigue normativo; sin cambiar versión. Gates y cierre Sprint 03 pendientes.
