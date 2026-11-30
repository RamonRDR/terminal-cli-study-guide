# Contribución

[English](../../CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md)

Cada PR: aprobar alcance, verificar base, rama autorizada, implementar/probar, PR, logs Actions, Codex Review en HEAD exacto, corregir y revalidar hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificar CI main/commit/tree/parent/rama/protección después de fusionar, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos pendientes. Conventional Commits EN; autoría noreply del mantenedor; verificar metadatos reales. Luz verde no es permiso. PR inicial antes de configurar comprobaciones obligatorias; administrador autoriza por separado ruleset activo, checks reales estrictos, historial lineal, conversaciones resueltas, PR obligatorio, solo squash, sin bypass, force/eliminación de main, auto-delete; verificar antes de continuar. Nunca deshabilitar checks para fusionar.

Para mantenedores: Python 3.12 y Git, ejecuta `python scripts/validate.py`, `python -m unittest discover -s tests -v` y `python scripts/shell_smoke.py`. Documenta plataforma y límites; usa datos temporales. Estudiantes no necesitan Python para lectura ni práctica de shell.
