# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificación](README.es.md) · [Contrato](integration-contract.es.md)

Solo referencia; no activo. El pin de contenido es el commit de la release v1.0.0 (el pin d1f8243 de la Sprint 13 queda sustituido); revisión de tooling, revisión de handoff y tag/commit de release futuro se aprueban independientemente y registran externamente, nunca como SHA autorreferente. Fixture no es lock activo de registry/site.

- Revisión de contenido: `ad93b00caf9038ed333016e95a97ed82289d8ed1`
- Tree: `dc4195f09d3b010c89eace7488df777c2a77ba41`
- 535 archivos regulares (100644), 140 directorios, 18503519 bytes.
- [Lock de referencia](../../../tests/fixtures/learning-hub/reference-lock.json) · [Schema del lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py)

Ejecutar desde tooling aprobado aparte, con repositorio local preexistente y lock externo aprobado independientemente. Sin adquisición por el consumidor. Objetos ausentes fallan cerrados. Exit 0 solo tras comprobaciones exactas y cleanup; no cero es HOLD. Ejemplo es documentación de mantenedor, no requisito del estudiante.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

14C debe demostrar independientemente pin real, negativos estrictos, repetición y rollback local/sintético (A retenido ante B inválido, B válido aprobado explícitamente seleccionado solo tras PASS, después A restaurado byte-idéntico). Sin alegación de rollback de producción ni atomicidad concurrente. Adquisición de historial y cambios de workflow requieren aprobación separada. PR Draft, logs reales tres SOs y Codex Review en HEAD exacto en 14C; 14D auditoría independiente, 14E squash protegido y cierre postmerge.

Estado de la integración: el registry del Learning Hub lista esta guía con el adaptador terminal revisado y el lock de v1.0.0 ([learning-hub#15](https://github.com/RamonRDR/learning-hub/pull/15), [#16](https://github.com/RamonRDR/learning-hub/pull/16)); los enlaces recíprocos de README están en los repositorios Python ([#126](https://github.com/RamonRDR/python-study-guide/pull/126)), Git ([#30](https://github.com/RamonRDR/git-study-guide/pull/30)), SQL ([#29](https://github.com/RamonRDR/sql-study-guide/pull/29)) y en el perfil ([#8](https://github.com/RamonRDR/RamonRDR/pull/8)). [Guías relacionadas](related-guides.es.md)

## Evidencias históricas (no reejecutadas)

[Cierre Sprint 13](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · 669/669 ejecuciones unitarias (223/runner), 63/63 etapas; 18 slots M09, 48 llamadas, 18 guardas, seis sondas shell/seis hash, 800 contrastes PS, 38 Desktop, cuatro procesos/ocho expresiones; nueve proyecciones de simulacros, 27 rondas, 108 anclas, 189 enlaces, 35 fuentes/105 rutas. OBS-12.01, OBS-13.01, OBS-07.01, OBS-08.01, CI-06.03; dos casos ilustrativos PS5.1; CMD ver/metadatos de archivo en vez de invocación certutil/reconstrucción de banner localizado; agendamiento documental; sin crédito WSL/Git Bash/emulador; escritor único, no concurrencia hostil; atime/cache runtime excluidos.
