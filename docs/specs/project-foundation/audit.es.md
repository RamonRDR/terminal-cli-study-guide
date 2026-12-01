# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: Sprints 01 y 02 aceptadas; candidato Sprint 03. Las secciones anteriores son históricas.

Registro histórico (en aquella etapa; sustituido por el cierre de Sprint 01 abajo).

Base verificada 30/11/2026: público MIT, commit raíz main firmado por GitHub, solo README y LICENSE, 20 temas previstos, cero PRs/runs/releases antes del bootstrap. Gobernanza inicial sin protección según lo esperado. Consulta de refs de tags devolvió 404, sin verificación exhaustiva. Temas se reconciliarán antes de publicar. Sin autorización de administración, fusión, publicación, activación de consumidor o cambios externos. CI, revisión, auditoría previa y evidencia posterior pendientes; sin afirmar detección exhaustiva de secretos ni compatibilidad de shells.

- Base: `5a362169fc77c1f40d8684813107e81ccd641d66`
- Tree: `9ac6906db057111ef10d685e0cadd0971d073c29`
- Repository: `RamonRDR/terminal-cli-study-guide`
- Profile: Standard

Bootstrap usa Python stdlib solo para mantenedores. Comandos smoke de CI son fijos y aislados; WSL, Git Bash, emuladores y todas las versiones de shell no se certifican.

## Cierre de PR #1

Registro histórico (en aquella etapa; sustituido por el cierre de Sprint 01 abajo).

01B y 01C cerradas el 30/11/2026; FMA-01/02 cerrados. Squash firmado en main, árbol aprobado exacto; CI posterior al merge con tres jobs aprobados, 12 pruebas por SO, 77 Markdown/0 errores, seis pruebas smoke. Gobernanza activa, tres checks estrictos, sin bypass. PR #2 queda pendiente de revisión.

- Main: `219a64dd891f4d1955a6aead462adc6c32a61c55`
- Tree: `b470ae8afd82c039c007cd834ea895492aab055b`
- Ruleset: `28407104`
- [PR #1](https://github.com/RamonRDR/terminal-cli-study-guide/pull/1#issuecomment-7284595171)
- [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46461189576)

## Cierre Sprint 01 / Sprint 02

Sprint 01 y 01D cerradas, 24/24 aceptados. Tres runners aprobados, 22 pruebas y 16 fixtures cada uno, seis pruebas smoke fijas, cero errores. FMA-01–04 y CR-01 cerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Instantánea histórica de publicación Sprint 02; sustituida solo en recuentos de publicación por el candidato Sprint 03 abajo.

Contrato 0.2.0 (candidato Sprint 02): estado de guía planned sin entradas publicadas, in-progress con publicación parcial, published con todas; entradas planned o published. Published exige archivos UTF-8 exactos, rastreados, regulares y no vacíos en tres idiomas; lecciones requieren secciones localizadas ordenadas, objetivos correspondientes y navegación. Rutas planned siguen ausentes, incluidas colisiones sin distinguir mayúsculas. Prerrequisitos de entradas publicadas deben estar publicados. IDs, rutas, dependencias e inventario Standard preservados. Published significa disponibilidad en repositorio, no release. Solo M00 materializado aquí. Paridad semántica y corrección de ejemplos requieren revisión.

## Cierre Sprint 02 / candidato Sprint 03

Sprint 02 cerrada, 24/24 aceptados. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; tree aprobada `31f7140fb766b595685694fcaa4405ad3cadffb7`. Tres runners posteriores al merge aprobados, 108 ejecuciones de pruebas unitarias, 54 fixtures negativos, 1440 mutaciones FMA-05, 468 subcasos negativos y 54 positivos FMA-07, seis smoke tests de shell y 17 casos fijos M00. Recuentos de subcasos derivados del código y métodos agregados aprobados. FMA-01–07 y CR-01–02 cerrados. [Cierre oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Candidato Sprint 03: M00 y M01 materializados (16 entradas, 48 archivos de lecciones), 72 entradas planificadas. Contrato 0.2.0 aceptado en Sprint 02 sigue normativo; sin cambiar versión. Gates y cierre Sprint 03 pendientes.
