# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado atual: Sprint 01 aceita (24/24), Sprint 02 candidata, contrato 0.2.0. As seções históricas abaixo documentam o snapshot anterior 0.1.0, não o estado atual.

Registro histórico (naquele estágio; superado pelo encerramento da Sprint 01 abaixo).

Baseline verificada 30/11/2026: público MIT, commit raiz main assinado pelo GitHub, apenas README e LICENSE, 20 topics planejados, zero PRs/runs/releases antes do bootstrap. Governança inicial desprotegida conforme esperado. Consulta de refs de tags retornou 404, sem verificação exaustiva. Topics serão reconciliados antes da publicação. Sem autorização de administração, merge, release, ativação de consumidor ou mudanças externas. CI, revisão, auditoria pré-merge e evidências pós-merge pendentes; sem alegar varredura exaustiva de segredos ou compatibilidade de shell.

- Base: `5a362169fc77c1f40d8684813107e81ccd641d66`
- Tree: `9ac6906db057111ef10d685e0cadd0971d073c29`
- Repository: `RamonRDR/terminal-cli-study-guide`
- Profile: Standard

Bootstrap usa Python stdlib apenas para mantenedores. Comandos smoke do CI são fixos e isolados; WSL, Git Bash, emuladores e todas as versões de shell não são certificados.

## Encerramento do PR #1

Registro histórico (naquele estágio; superado pelo encerramento da Sprint 01 abaixo).

01B e 01C encerradas em 30/11/2026; FMA-01/02 encerrados. Squash assinado na main, árvore aprovada exata; CI pós-merge com três jobs aprovados, 12 testes por SO, 77 Markdown/0 erros, seis smoke tests. Governança ativa, três checks estritos, sem bypass. PR #2 permanece pendente de revisão.

- Main: `219a64dd891f4d1955a6aead462adc6c32a61c55`
- Tree: `b470ae8afd82c039c007cd834ea895492aab055b`
- Ruleset: `28407104`
- [PR #1](https://github.com/RamonRDR/terminal-cli-study-guide/pull/1#issuecomment-7284595171)
- [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46461189576)

## Encerramento Sprint 01 / Sprint 02

Sprint 01 e 01D encerradas, 24/24 aceitos. Três runners aprovados, 22 testes e 16 fixtures cada, seis smoke tests fixos, zero erros. FMA-01–04 e CR-01 encerrados. Resultados históricos. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Encerramento oficial](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Contrato 0.2.0 (candidato Sprint 02): status do guia planned para zero entradas publicadas, in-progress para publicação parcial, published para todas; status das entradas planned ou published. Published exige arquivos UTF-8 exatos, rastreados, regulares e não vazios nos três idiomas; aulas exigem seções localizadas ordenadas, objetivos correspondentes e navegação. Caminhos planned permanecem ausentes, inclusive colisões sem distinção de maiúsculas. Pré-requisitos das entradas publicadas devem estar publicados. IDs, caminhos, dependências e inventário Standard preservados. Published significa disponibilidade no repositório, não release. Apenas M00 materializado aqui. Paridade semântica e correção de exemplos exigem revisão.
