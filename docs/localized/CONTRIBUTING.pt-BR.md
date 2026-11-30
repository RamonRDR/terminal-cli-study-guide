# Contribuição

[English](../../CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md)

Cada PR: aprovar escopo, verificar baseline, branch autorizada, implementar/testar, PR, logs Actions, Codex Review no HEAD exato, corrigir e revalidar findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, conferir CI main/commit/tree/parent/branch/proteção pós-merge, encerrar. Sem push direto na main, auto-merge, bypass, force push ou threads pendentes. Conventional Commits EN; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é permissão. PR bootstrap antes de configurar checks obrigatórios; administrador autoriza separadamente ruleset ativo, checks reais estritos, histórico linear, threads resolvidas, PR obrigatório, squash exclusivo, sem bypass, force/exclusão da main, auto-delete; readback antes de prosseguir. Nunca desabilitar checks para merge.

Para mantenedores: Python 3.12 e Git, execute `python scripts/validate.py`, `python -m unittest discover -s tests -v` e `python scripts/shell_smoke.py`. Documente plataforma e limites; use dados temporários. Alunos não precisam de Python para leitura ou prática de shell.
