# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Base verificada 30/11/2026: público MIT, commit raíz main firmado por GitHub, solo README y LICENSE, 20 temas previstos, cero PRs/runs/releases antes del bootstrap. Gobernanza inicial sin protección según lo esperado. Consulta de refs de tags devolvió 404, sin verificación exhaustiva. Temas se reconciliarán antes de publicar. Sin autorización de administración, fusión, publicación, activación de consumidor o cambios externos. CI, revisión, auditoría previa y evidencia posterior pendientes; sin afirmar detección exhaustiva de secretos ni compatibilidad de shells.

- Base: `5a362169fc77c1f40d8684813107e81ccd641d66`
- Tree: `9ac6906db057111ef10d685e0cadd0971d073c29`
- Repository: `RamonRDR/terminal-cli-study-guide`
- Profile: Standard

Bootstrap usa Python stdlib solo para mantenedores. Comandos smoke de CI son fijos y aislados; WSL, Git Bash, emuladores y todas las versiones de shell no se certifican.

## Cierre de PR #1

01B y 01C cerradas el 30/11/2026; FMA-01/02 cerrados. Squash firmado en main, árbol aprobado exacto; CI posterior al merge con tres jobs aprobados, 12 pruebas por SO, 77 Markdown/0 errores, seis pruebas smoke. Gobernanza activa, tres checks estrictos, sin bypass. PR #2 queda pendiente de revisión.

- Main: `219a64dd891f4d1955a6aead462adc6c32a61c55`
- Tree: `b470ae8afd82c039c007cd834ea895492aab055b`
- Ruleset: `28407104`
- [PR #1](https://github.com/RamonRDR/terminal-cli-study-guide/pull/1#issuecomment-7284595171)
- [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46461189576)
