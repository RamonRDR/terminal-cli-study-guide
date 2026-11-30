# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: Sprint 01 aceptada (24/24), Sprint 02 candidata, contrato 0.2.0. Las secciones históricas siguientes documentan la instantánea anterior 0.1.0, no el estado actual.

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

Contrato 0.2.0 (candidato Sprint 02): estado de guía planned sin entradas publicadas, in-progress con publicación parcial, published con todas; entradas planned o published. Published exige archivos UTF-8 exactos, rastreados, regulares y no vacíos en tres idiomas; lecciones requieren secciones localizadas ordenadas, objetivos correspondientes y navegación. Rutas planned siguen ausentes, incluidas colisiones sin distinguir mayúsculas. Prerrequisitos de entradas publicadas deben estar publicados. IDs, rutas, dependencias e inventario Standard preservados. Published significa disponibilidad en repositorio, no release. Solo M00 materializado aquí. Paridad semántica y corrección de ejemplos requieren revisión.
