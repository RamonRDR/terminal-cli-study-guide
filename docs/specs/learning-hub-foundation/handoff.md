# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Specification](README.md) · [Contract](integration-contract.md)

Reference only; not active. The content pin is the v1.0.0 release commit (the Sprint 13 pin d1f8243 is superseded); the tooling revision, handoff revision and future release tag/commit are independently approved and recorded externally, never embedded as self-referential SHA. The fixture is not an active registry/site lock.

- Content revision: `ad010546dc290acd07c55f0fdb5ef0ecab6fe8ae`
- Tree: `dc4195f09d3b010c89eace7488df777c2a77ba41`
- 535 regular files (100644), 140 directories, 18503519 bytes.
- [Reference lock](../../../tests/fixtures/learning-hub/reference-lock.json) · [Lock schema](../../../schemas/revision-lock.schema.json) · [Consumer](../../../scripts/learning_hub_consumer.py)

Run from separately approved tooling, with a pre-existing local repository and independently approved external lock. No acquisition by the consumer. Missing objects fail closed. Exit 0 only after exact checks and cleanup; nonzero is HOLD. The example is maintainer documentation, not a learner requirement.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

14C must independently demonstrate the real pin, strict negative cases, repeatability and local/synthetic rollback (A retained on invalid B, valid explicitly approved B selected only after PASS, then A restored byte-identically). No production rollback or concurrent atomicity claim. History acquisition and workflow changes require separate authorization. Draft PR, actual three-OS logs and exact HEAD Codex Review follow in 14C; 14D independent audit, 14E protected squash and postmerge closure.

Integration status: the Learning Hub registry lists this guide with the reviewed terminal adapter and the v1.0.0 lock ([learning-hub#15](https://github.com/RamonRDR/learning-hub/pull/15), [#16](https://github.com/RamonRDR/learning-hub/pull/16)); reciprocal README links are in the Python ([#126](https://github.com/RamonRDR/python-study-guide/pull/126)), Git ([#30](https://github.com/RamonRDR/git-study-guide/pull/30)), SQL ([#29](https://github.com/RamonRDR/sql-study-guide/pull/29)) and profile ([#8](https://github.com/RamonRDR/RamonRDR/pull/8)) repositories. [Related guides](related-guides.md)

## Historical evidence (not rerun)

[Sprint 13 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · 669/669 unit executions (223/runner), 63/63 steps; 18 M09 slots, 48 calls, 18 guards, six shell/six hash probes, 800 PS contrasts, 38 Desktop, four processes/eight expressions; 9 mock projections, 27 rounds, 108 anchors, 189 links, 35 sources/105 paths. OBS-12.01, OBS-13.01, OBS-07.01, OBS-08.01, CI-06.03; two PS5.1 illustrative cases; CMD ver/file metadata instead of certutil invocation/localized banner reconstruction; scheduling documentary; no WSL/Git Bash/emulator credit; single-writer, not hostile concurrency; atime/runtime cache excluded.
