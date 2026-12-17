# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## Unreleased

- Maintenance: the offline Learning Hub consumer pin moves from Sprint 13 (`d1f8243`) to the v1.0.0 release (`ad01054`) so the registry can lock the published content. The frozen reference tooling is re-derived from v1.0.0 and the content limits are 4 MiB per file and 32 MiB in total. Learner content is unchanged.

## 1.0.0

First stable release. Release notes: [v1.0.0](docs/releases/v1.0.0.md). The tag and GitHub Release are created only after the release commit is merged and verified.

## Development history (before 1.0.0)

- Proposed Sprint 01B foundation documents, repository configuration and bootstrap quality checks. No release or tag created.

- Sprint 01 foundation and Sprint 02 M00 accepted; contract 0.2.0 and 24 localized lessons.
- Sprint 03 candidate adds eight M01 lessons (24 localized files), isolated fixed filesystem cases and regression tests; no release or tag created.

- Sprint 03 M01 accepted, 24/24; candidate Sprint 04 adds seven M02 lessons (21 localized files), fixed pipelines/text harness and regression tests. No release/tag.

- Sprint 04 closed, 24/24 accepted. FMA-01–12, CR-01–04 and CI-04.01–04 closed. Post-merge CI: 225 unit executions, 42 M02 groups, 193 fixed commands, 42 steps; zero errors. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).
- Sprint 05 candidate: seven M03 lessons, 21 localized files and isolated fixed environment regressions; no release/tag.
- Sprint 05 closed on 2026-12-03, 24/24 accepted. FMA-01–15, CR-01–06, CI-04.01–04 and CI-05.01–02 closed (27); operational macOS HOLD superseded by successful retry. PR #6 squash, valid signature, single parent, approved tree unchanged, feature branch deleted, Ruleset 28407104 unchanged. 30 published / 58 planned, 90 lesson files, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).
- Sprint 06A approved scope only: nine existing M04 lesson IDs, 27 future localized files, 270 sections, 54 groups/108 principal cases across six native environments. Target 39 published / 49 planned after publication, not current state. Preserve 90 prior lesson blobs, manifest, contract 0.2.0 and Standard. 18 new M04 unit methods plus one curriculum method provisionally yield 126 per runner / 378 aggregate; actual counts subject to implementation and review. 06B lessons, 06C harness/tests and candidate PR, 06D CI/Codex/independent audit, 06E separately authorized squash and post-merge closure remain pending.

- Sprint 06 closed on 2026-12-04, 24/24 accepted. Exact signed main `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, single parent `0647296e67c624315d83456fb3a124a9c1692f1d`, manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c`. PR #7 squash, feature branch deleted, Ruleset 28407104 unchanged. Post-merge CI attempt 1: 426/426 unit executions (142 per runner; 102 M04, 93 M03), 48/48 steps; 108 planned slots, 106/106 mandatory native, exactly two non-executed illustrative Windows PowerShell 5.1 slots (jobs B and stop-process B), 52 full native groups and two mixed, zero failures. CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 authorized coverage exception, not a repaired defect or proven cause; M04-01–02 PASS, M04-03 conditional PASS. The 27 historical findings remain closed. 117 localized lesson files (90 previous blobs identical), 39 published / 49 planned, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

- Sprint 07A approved documentation-only scope: ten existing M05 lesson IDs, 30 future localized files, 300 required sections; 49 published / 39 planned and 147 lesson files are targets after publication, not the current state. Five representative scenarios in each of six native shell environments (30 total); scheduling is documentary only, without persistent tasks. No artificial unit-test quota. Preserve safety, prior findings, all 117 lesson blobs, manifest, Standard and 0.2.0. 07B lessons, 07C fixed tests and one CI step, 07D real gates/Codex/independent audit, 07E separately authorized squash and actual post-merge closure. No implementation or release in 07A. [M05](docs/specs/shell-scripting-automation/README.md).
