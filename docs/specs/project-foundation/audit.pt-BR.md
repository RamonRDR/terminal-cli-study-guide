# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Baseline verificada 30/11/2026: público MIT, commit raiz main assinado pelo GitHub, apenas README e LICENSE, 20 topics planejados, zero PRs/runs/releases antes do bootstrap. Governança inicial desprotegida conforme esperado. Consulta de refs de tags retornou 404, sem verificação exaustiva. Topics serão reconciliados antes da publicação. Sem autorização de administração, merge, release, ativação de consumidor ou mudanças externas. CI, revisão, auditoria pré-merge e evidências pós-merge pendentes; sem alegar varredura exaustiva de segredos ou compatibilidade de shell.

- Base: `5a362169fc77c1f40d8684813107e81ccd641d66`
- Tree: `9ac6906db057111ef10d685e0cadd0971d073c29`
- Repository: `RamonRDR/terminal-cli-study-guide`
- Profile: Standard

Bootstrap usa Python stdlib apenas para mantenedores. Comandos smoke do CI são fixos e isolados; WSL, Git Bash, emuladores e todas as versões de shell não são certificados.
