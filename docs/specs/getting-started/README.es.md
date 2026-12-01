# Sprint 02 · Getting Started & Fundamentals

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones M00, 24 documentos Markdown, contrato 0.2.0, sin cambiar IDs estables, prerrequisitos, inventario Standard ni las 264 rutas reservadas. Inglés canónico; PT-BR y ES conservan objetivos y secuencia. Cada lección tiene objetivo, prerrequisitos, conceptos, ejemplos, resultados esperados, errores comunes, seguridad, actividad guiada, resumen y navegación. La guía queda in-progress mientras algunas entradas están publicadas; las entradas son planned o published. Published exige archivos localizados exactos, rastreados, regulares, no vacíos, títulos y navegación; las rutas planned siguen ausentes. No ejecutar contenido Markdown. Solo pruebas fijas aisladas con evidencia real de shell y SO; Git Bash, WSL y emuladores no verificados sin pruebas específicas. Sin Python/Git obligatorio ni infraestructura de pago. Sin publicación de release, catálogo, bancos de evaluación o integración.

Secuencia: especificación → pruebas de regresión → evolución del contrato → contenido → pruebas fijas de compatibilidad → CI/Codex → auditoría → squash autorizado → cierre posterior al merge. Ningún gate aceptado sin evidencia.

Markdown didáctico controlado: título seguido de línea vacía, fila independiente de enlaces simples de idioma en orden en/pt-BR/es y línea vacía. Siguen diez encabezados de secciones localizadas aislados. Objetivos son líneas de texto simple visible que coinciden exactamente con el orden de objetivos del manifiesto. La sección final de navegación contiene una fila independiente de enlaces simples: guía, lección anterior publicada si existe, siguiente publicada si existe. Etiquetas con texto legible; rutas relativas exactas, separador ` · `, sin envoltorios HTML ni Markdown. Cada sección necesita prosa visible significativa (cuentan etiquetas de enlaces de prerrequisitos/navegación); código inline o en bloque es complementario y no sustituye prosa, objetivos, encabezados ni navegación. Se permiten bloques de acentos graves/virgulillas de nivel superior con línea vacía antes de abrir; HTML bruto/comentarios, bloques indentados, citas, definiciones de referencia y escapes con barra invertida fuera de código quedan fuera del modelo. No es un renderizador Markdown general. Las pruebas fijas de shell nunca ejecutan Markdown.

Las líneas físicas usan solo LF o CRLF; CR aislado, otros separadores de control (incluidos NEL, U+2028/U+2029) y caracteres de control C0/C1 distintos de TAB y LF tras normalizar CRLF se rechazan en toda la lección, incluso en bloques de código. UTF-8 se lee sin conversión automática de saltos de línea. Para comprobar texto legible, las referencias HTML terminadas en punto y coma se decodifican una vez como texto; espacios, caracteres de ancho cero, rellenos Hangul invisibles, marcadores vacíos de lista/tarea y destinos de imágenes/enlaces no satisfacen por sí solos el requisito de prosa. Cuentan letras o números legibles en texto visible o etiquetas de enlaces; se mantienen la prosa multilingüe legítima, el texto numérico, las listas con contenido y el código complementario. Es una comprobación estructural, no una evaluación de calidad semántica ni un parser Markdown completo.

## Criterios de aceptación

- [ ] AC-02.01 · Base y evidencia de cierre
- [ ] AC-02.02 · Gobernanza preservada
- [ ] AC-02.03 · Conciliar registros de Sprint 01
- [ ] AC-02.04 · Especificación trilingüe
- [ ] AC-02.05 · Estructura reutilizable de lecciones
- [ ] AC-02.06 · Exactamente ocho lecciones M00
- [ ] AC-02.07 · 24 archivos localizados
- [ ] AC-02.08 · Paridad estructural y semántica
- [ ] AC-02.09 · 88 IDs, rutas y dependencias preservados
- [ ] AC-02.10 · Contrato 0.2.0
- [ ] AC-02.11 · Archivos publicados validados
- [ ] AC-02.12 · 80 entradas siguen planificadas
- [ ] AC-02.13 · Distinguir SO, CLI, shell, consola y emulador
- [ ] AC-02.14 · Diferencias entre shells
- [ ] AC-02.15 · Práctica desechable y mínimo privilegio
- [ ] AC-02.16 · Evidencia real de compatibilidad y límites
- [ ] AC-02.17 · Navegación secuencial y de idiomas
- [ ] AC-02.18 · Preservación de regresiones de la fundación
- [ ] AC-02.19 · Pruebas negativas de publicación y contrato
- [ ] AC-02.20 · Tres runners y logs reales
- [ ] AC-02.21 · Codex en HEAD exacto
- [ ] AC-02.22 · Auditoría independiente registrada
- [ ] AC-02.23 · Solo squash autorizado
- [ ] AC-02.24 · Cierre posterior al merge

## Cierre oficial

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).
