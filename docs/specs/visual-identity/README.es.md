# Sprint 16 · Identidad visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `c2a9fd836f039998d2fcf50516a7ca3b32730a21` · Tree `eea883c402b65cde19d8d084d236c9fc8c4e4676` · Parent `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 · PR #16 MERGED · [Cierre Sprint 15 7770864806](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770864806) · [push/main 49795490541](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49795490541) intento 1 SUCCESS, 852/852, 63/63.

## 1. Alcance y fuentes normativas

16A es solo candidata de especificación: sin cambios en assets, README, currículo, catálogos, pruebas o workflows, sin PR, release ni integración. EN principal, paridad PT-BR y ES; guía independiente MIT. Fuentes normativas leídas por título y versión (URLs privadas de Drive excluidas): Brand Book v1.13, Estándar de README v1.16, Arquitectura e Integración v1.17, Checklist Maestro v1.3; constitución CONST-01–12; ADR 0001–0009. Referencias aprobadas: marca madre V1 del Learning Hub y submarca V1 de Git Study Guide (22 exports aprobados), ambas públicas.

## 2. Dirección aprobada

El mantenedor aprobó la dirección visual el 16/12/2026 a partir de una lámina de propuesta (en el chat). Se preserva la geometría de la marca madre V1: hexágono, llaves de código, marca de código y libro abierto. Solo cambian el glifo central y el acento: un prompt de terminal `>_` reemplaza el glifo de la tecnología. Sin logos de terceros, sin marcas de shell o proveedor, sin insinuar patrocinio. La lámina es dirección, no export final; 16B produce los exports sin redibujar la geometría aprobada.

| Token | Valor | Uso | Contraste (WCAG) |
| --- | --- | --- | --- |
| Acento Terminal (oscuro) | `#17C964` (candidato del Brand Book) | glifo, eslogan sobre Deep Navy | 8,64:1 sobre `#06111F`; 6,69:1 sobre `#1F2937` |
| Acento Terminal (claro) | `#0E7A3C` (nuevo, propuesto) | glifo sobre fondos claros | 4,96:1 sobre `#F1F5F9` |
| Hexágono en claro | `#007F7A` (nuevo, propuesto) | contorno y llaves en la variante clara | 4,44:1 sobre `#F1F5F9` |
| Libro en claro | `#1F2937` Slate | trazos del libro en la variante clara | 13,40:1 sobre `#F1F5F9` |
| Compartidos | `#06111F`, `#F1F5F9`, `#00D0C9` (9,81:1 sobre navy), `#B7C9DA`, `#31475C` | tokens de la marca madre | sin cambios |

`#17C964` solo falla sobre fondos claros (2,00:1 sobre `#F1F5F9`), así que nunca se usa en texto ni trazos finos sobre superficies claras. Los dos tokens nuevos requieren aceptación explícita en el Brand Book antes de 16D; esta guía no edita el Brand Book.

## 3. Inventario de assets (meta de 16B)

Rutas según el Brand Book: `docs/assets/learning-hub/` y `docs/assets/language-badges/`. 22 exports propios, como en Git V1: logotipo horizontal (SVG/PNG); símbolo oscuro, claro, monocromo oscuro y monocromo claro (SVG/PNG cada uno); banner 1280 × 400; social preview 1280 × 640; card 640 × 400; badges de estudio `study-terminal-{en,pt-br,es}` 207 × 34 (SVG/PNG). Copiados byte a byte con hashes de origen, sin redibujar: `badge-{en,pt-br,es}.svg`, `study-python-*.svg`, `study-git-*.svg`, `language-{en,pt-br,es}-v2.svg`. README localizado de assets (EN/PT-BR/ES) con texto alternativo, licencia y autoría.

Métricas del card solo del manifiesto y catálogos (sin conteos variables en la identidad permanente): 10 módulos, 120 intenciones de comando, 8 proyectos, 36 cuestionarios. Recalcular si cambia el catálogo.

Divergencia a resolver en 16B: el Brand Book indica el logotipo horizontal de la marca madre en 900 × 240; la submarca Git aprobada usa 1000 × 300. Resuelto en 16B: 1000 × 300, siguiendo la submarca aprobada; excepción registrada en la procedencia de los assets. Símbolo claro: los tokens existentes de la marca madre `#007D80` (4.52:1 sobre `#F1F5F9`) y `#06111F` sustituyen a los propuestos `#007F7A` y `#1F2937`, siguiendo el símbolo claro de Git V1; `#0E7A3C` sigue siendo el único token nuevo.

## 4. Reglas técnicas

SVG realmente vectorial: sin raster incrustado, scripts, animación, fuentes ni referencias remotas; texto en contornos (Inter, SIL OFL 1.1; fuentes no versionadas). viewBox coherente, texto alternativo localizado en `<title>`, área segura. PNG exportado del mismo SVG en tamaño nativo. Verificar legibilidad a 24/32/64 px, temas oscuro y claro, GitHub escritorio y móvil. Maestros, fuentes editables, lámina, hashes y aceptación archivados por el mantenedor en la carpeta de la guía en Drive.

## 5. Tareas y gates

- 16A (esta): especificación; aprobación separada para iniciar 16B.
- 16B: producir los 22 exports y copias en una rama dedicada, con script generador determinista fuera del CI salvo aprobación; aceptación visual del mantenedor en la lámina final.
- 16C: validador de inventario, dimensiones, seguridad SVG, hashes y paridad de texto alternativo; pruebas positivas/negativas enfocadas; Draft PR.
- 16D: logs reales de CI en los tres runners, Codex en el HEAD exacto, auditoría final independiente.
- 16E: squash protegido autorizado por separado, CI posterior al merge y cierre.

La presentación del README (banner, bloque Learning Hub, badges) es la Sprint 17. Configurar el social preview en Settings es una acción manual del mantenedor antes de v1.0.0 (Sprint 18); preparar el archivo no es configurarlo.

## 6. Criterios de aceptación

Los 24 criterios esperan evidencia de cada fase; 16A no los marca como aceptados.

| AC | Evidencia requerida | Estado |
| --- | --- | --- |
| AC-16.01 | Baseline firmada, cierre de Sprint 15 y gobernanza protegida verificados; sin drift. | PENDING |
| AC-16.02 | Versiones de normas, divergencias y esta especificación en tres idiomas. | PENDING |
| AC-16.03 | Aceptación del mantenedor de la dirección y de los dos tokens claros nuevos. | PENDING |
| AC-16.04 | Geometría de la marca madre preservada; solo glifo y acento adaptados. | PENDING |
| AC-16.05 | Sin logos de terceros ni patrocinio insinuado; licencia y autoría declaradas. | PENDING |
| AC-16.06 | WCAG AA para texto y 3:1 para gráficos en cada variante; tabla de razones medidas. | PENDING |
| AC-16.07 | 22 exports propios en dimensiones exactas. | PENDING |
| AC-16.08 | Badges compartidos copiados idénticos a las fuentes registradas. | PENDING |
| AC-16.09 | Seguridad SVG: solo vector, sin raster, script, animación, fuente ni referencia remota. | PENDING |
| AC-16.10 | PNG derivados de los SVG aprobados; hashes registrados. | PENDING |
| AC-16.11 | Texto alternativo localizado y paridad del README de assets EN/PT-BR/ES. | PENDING |
| AC-16.12 | Legibilidad a 24/32/64 px, claro y oscuro. | PENDING |
| AC-16.13 | Métricas del card iguales a manifiesto y catálogos. | PENDING |
| AC-16.14 | Divergencia de tamaño del logotipo resuelta y registrada. | PENDING |
| AC-16.15 | Aceptación visual del mantenedor en la lámina final de exports. | PENDING |
| AC-16.16 | Maestros y lámina archivados en privado; ninguna URL privada en el repositorio. | PENDING |
| AC-16.17 | Validador de assets con pruebas positivas y negativas discriminantes. | PENDING |
| AC-16.18 | Currículo, catálogos, lock, contrato 0.2.0 y evidencias de Sprint 15 sin cambios. | PENDING |
| AC-16.19 | Sin servicio de pago, IA obligatoria ni nueva herramienta obligatoria para estudiantes. | PENDING |
| AC-16.20 | Ledger de hallazgos con severidades; sin excepción silenciosa. | PENDING |
| AC-16.21 | CI del candidato exacto en los tres runners; 852 ejecuciones de la baseline preservadas más adiciones justificadas. | PENDING |
| AC-16.22 | Codex en el HEAD exacto, hilos adjudicados, auditoría final independiente. | PENDING |
| AC-16.23 | Squash autorizado por separado, main firmada, tree exacta, parent único, rama eliminada, ruleset sin cambios. | PENDING |
| AC-16.24 | Logs push/main y cierre trilingüe 24/24; sin release ni cambios en Settings. | PENDING |
