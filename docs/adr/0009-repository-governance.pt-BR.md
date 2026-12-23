# Governança e CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: aceito no PR #1; alegações de implementação limitadas às evidências verificadas.

Cada PR: aprovar escopo, verificar baseline, branch autorizada, implementar/testar, PR, logs Actions, Codex Review no HEAD exato, corrigir e revalidar findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, conferir CI main/commit/tree/parent/branch/proteção pós-merge, encerrar. Sem push direto na main, auto-merge, bypass, force push ou threads pendentes. Conventional Commits EN; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é permissão. PR bootstrap antes de configurar checks obrigatórios; administrador autoriza separadamente ruleset ativo, checks reais estritos, histórico linear, threads resolvidas, PR obrigatório, squash exclusivo, sem bypass, force/exclusão da main, auto-delete; readback antes de prosseguir. Nunca desabilitar checks para merge.

Revisão de 2026-12-23, aceita somente após o squash autorizado: o Repository Quality é verificado e obrigatório no Ubuntu e no Windows em cada pull request e na `main`. No macOS, ele roda toda semana na `main` e manualmente antes de cada release, e não é um check obrigatório. Motivo: nos repositórios dos guias, muitas vezes o GitHub não tinha runner de macOS disponível, e alguns jobs foram cancelados antes de começar. Consequência: um erro que só acontece no macOS pode ser encontrado depois de um merge. Uma release precisa de uma execução manual do commit exato aprovada nos três sistemas.

Segunda revisão de 2026-12-23, aceita somente após o squash autorizado: o macOS sai do CI. O Repository Quality roda no Ubuntu e no Windows em cada pull request, na `main` e em execuções manuais; não há execução semanal. Isso substitui as regras de macOS da revisão anterior. Motivo: os jobs de macOS ficavam esperando um runner e seguravam as releases. Consequência: um erro que só acontece no macOS pode não ser encontrado, e o macOS fica sem verificação daqui em diante. Uma release precisa que o commit exato passe no Ubuntu e no Windows. Os resultados anteriores no macOS continuam como evidência histórica.

Revisar por ADR aprovado; preservar revisões anteriores.
