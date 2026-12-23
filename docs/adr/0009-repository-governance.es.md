# Gobernanza y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: aceptado en PR #1; afirmaciones de implementación limitadas a evidencia verificada.

Cada PR: aprobar alcance, verificar base, rama autorizada, implementar/probar, PR, logs Actions, Codex Review en HEAD exacto, corregir y revalidar hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificar CI main/commit/tree/parent/rama/protección después de fusionar, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos pendientes. Conventional Commits EN; autoría noreply del mantenedor; verificar metadatos reales. Luz verde no es permiso. PR inicial antes de configurar comprobaciones obligatorias; administrador autoriza por separado ruleset activo, checks reales estrictos, historial lineal, conversaciones resueltas, PR obligatorio, solo squash, sin bypass, force/eliminación de main, auto-delete; verificar antes de continuar. Nunca deshabilitar checks para fusionar.

Revisión del 2026-12-23, aceptada solo después del squash autorizado: Repository Quality se verifica y es obligatorio en Ubuntu y Windows en cada pull request y en `main`. En macOS se ejecuta cada semana en `main` y manualmente antes de cada release, y no es un check obligatorio. Motivo: en los repositorios de las guías, muchas veces GitHub no tenía un runner de macOS disponible, y algunos jobs se cancelaron antes de empezar. Consecuencia: un error que solo ocurre en macOS puede encontrarse después de un merge. Una release necesita una ejecución manual del commit exacto aprobada en los tres sistemas.

Revisar mediante ADR aprobado; preservar revisiones anteriores.
