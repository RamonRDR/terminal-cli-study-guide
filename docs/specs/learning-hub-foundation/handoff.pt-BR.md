# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificação](README.pt-BR.md) · [Contrato](integration-contract.pt-BR.md)

Apenas referência; não ativo. O pin de conteúdo é o commit da release v1.0.0 (o pin d1f8243 da Sprint 13 foi substituído); revisão de tooling, revisão de handoff e tag/commit de release futuro são aprovados independentemente e registrados externamente, nunca embutidos como SHA autorreferente. Fixture não é lock ativo de registry/site.

- Revisão de conteúdo: `ad010546dc290acd07c55f0fdb5ef0ecab6fe8ae`
- Tree: `dc4195f09d3b010c89eace7488df777c2a77ba41`
- 535 arquivos regulares (100644), 140 diretórios, 18503519 bytes.
- [Lock de referência](../../../tests/fixtures/learning-hub/reference-lock.json) · [Schema do lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py)

Executar de tooling aprovado separadamente, com repositório local preexistente e lock externo aprovado independentemente. Sem aquisição pelo consumidor. Objetos ausentes falham fechados. Exit 0 somente após checagens exatas e cleanup; não zero é HOLD. Exemplo é documentação de mantenedor, não exigência ao aluno.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

14C deve comprovar independentemente pin real, negativos estritos, repetição e rollback local/sintético (A retido em B inválido, B válido aprovado explicitamente selecionado só após PASS, depois A restaurado byte-idêntico). Sem alegação de rollback de produção ou atomicidade concorrente. Aquisição de histórico e mudanças no workflow exigem autorização separada. PR Draft, logs reais três SOs e Codex Review no HEAD exato na 14C; 14D auditoria independente, 14E squash protegido e encerramento pós-merge.

Status da integração: o registry do Learning Hub lista este guia com o adaptador terminal revisado e o lock da v1.0.0 ([learning-hub#15](https://github.com/RamonRDR/learning-hub/pull/15), [#16](https://github.com/RamonRDR/learning-hub/pull/16)); os links recíprocos de README estão nos repositórios Python ([#126](https://github.com/RamonRDR/python-study-guide/pull/126)), Git ([#30](https://github.com/RamonRDR/git-study-guide/pull/30)), SQL ([#29](https://github.com/RamonRDR/sql-study-guide/pull/29)) e no perfil ([#8](https://github.com/RamonRDR/RamonRDR/pull/8)). [Guias relacionados](related-guides.pt-BR.md)

## Evidências históricas (não reexecutadas)

[Encerramento Sprint 13](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · 669/669 execuções unitárias (223/runner), 63/63 etapas; 18 slots M09, 48 chamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, quatro processos/oito expressões; nove projeções de simulados, 27 rodadas, 108 âncoras, 189 links, 35 fontes/105 caminhos. OBS-12.01, OBS-13.01, OBS-07.01, OBS-08.01, CI-06.03; dois casos ilustrativos PS5.1; CMD ver/metadados de arquivo em vez de invocação certutil/reconstrução de banner localizado; agendamento documental; sem crédito WSL/Git Bash/emulador; escritor único, não concorrência hostil; atime/cache runtime excluídos.
