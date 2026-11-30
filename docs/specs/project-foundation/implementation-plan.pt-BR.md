# Plano de implementação

[English](implementation-plan.md) · [Português](implementation-plan.pt-BR.md) · [Español](implementation-plan.es.md)

01A: verificar repo público, metadados, MIT e commit inicial. 01B: PR focado com docs de governança, nove ADRs, configuração, validador/testes iniciais e CI. 01C: descobrir nomes reais dos checks; autorizar configurações e readback separadamente. 01D: segundo PR autorizado para manifesto curricular planejado, IDs e pré-requisitos, contratos preliminares e fixtures negativas. Sprints posteriores entregam aulas, projetos, referência, avaliações e consumidor final. Release apenas após identidade, social preview real e autorização separada; integração é independente.

Arquitetura: Markdown localizado é a fonte didática; manifesto estruturado (Sprint 01D) descreverá IDs, ordem, objetivos e pré-requisitos. Catálogo JSON canônico (120 operações lógicas em 14 categorias), bancos de avaliações, schemas e validadores evoluem nas respectivas sprints. Consumidor confiável independente, versões exatas e lock externo na Sprint 14; rejeitar caminhos inseguros, conteúdo ausente/extra/modificado, chaves JSON duplicadas, symlinks/submódulos, versões não suportadas, IDs inválidos e referências quebradas. Nunca executar código do snapshot; usar staging, validar, ativar apenas pins aprovados; manter pin anterior e testar rollback. Prática local; marcar compatibilidade não verificada e distinguir evidência por shell/versão/SO.

Cada PR: aprovar escopo, verificar baseline, branch autorizada, implementar/testar, PR, logs Actions, Codex Review no HEAD exato, corrigir e revalidar findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, conferir CI main/commit/tree/parent/branch/proteção pós-merge, encerrar. Sem push direto na main, auto-merge, bypass, force push ou threads pendentes. Conventional Commits EN; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é permissão. PR bootstrap antes de configurar checks obrigatórios; administrador autoriza separadamente ruleset ativo, checks reais estritos, histórico linear, threads resolvidas, PR obrigatório, squash exclusivo, sem bypass, force/exclusão da main, auto-delete; readback antes de prosseguir. Nunca desabilitar checks para merge.

## Candidato da Sprint 01D

Registro histórico (naquele estágio; superado pelo encerramento da Sprint 01 abaixo).

O manifesto planejado, schema e validação estão implementados no candidato; nenhum conteúdo didático está publicado. Contratos preliminares exigem gates do PR antes do aceite. [Contratos](contracts/README.pt-BR.md).

## Encerramento Sprint 01 / Sprint 02

Sprint 01 e 01D encerradas, 24/24 aceitos. Três runners aprovados, 22 testes e 16 fixtures cada, seis smoke tests fixos, zero erros. FMA-01–04 e CR-01 encerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Contrato 0.2.0 (candidato Sprint 02): status do guia planned para zero entradas publicadas, in-progress para publicação parcial, published para todas; status das entradas planned ou published. Published exige arquivos UTF-8 exatos, rastreados, regulares e não vazios nos três idiomas; aulas exigem seções localizadas ordenadas, objetivos correspondentes e navegação. Caminhos planned permanecem ausentes, inclusive colisões sem distinção de maiúsculas. Pré-requisitos das entradas publicadas devem estar publicados. IDs, caminhos, dependências e inventário Standard preservados. Published significa disponibilidade no repositório, não release. Apenas M00 materializado aqui. Paridade semântica e correção de exemplos exigem revisão.
