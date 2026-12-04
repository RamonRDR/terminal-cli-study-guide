# Roadmap v1.0.0

[English](roadmap.md) · [Português](roadmap.pt-BR.md) · [Español](roadmap.es.md)

- 00 · Discovery & Planning: approved
- 01 · Project Foundation & Governance: closed
- 02 · Getting Started: closed
- 03 · Filesystem & Navigation: closed
- 04 · Pipelines & Text Processing: closed
- 05 · Environment & Configuration: closed
- 06 · Processes & Permissions: planned
- 07 · Shell Scripting & Automation: planned
- 08 · Professional Developer CLI: planned
- 09 · Practical Projects: planned
- 10 · Command Reference: planned
- 11 · Quizzes & Challenges: planned
- 12 · Technical Interviews: planned
- 13 · Mock Interviews: planned
- 14 · Learning Hub Foundation: planned
- 15 · Curriculum Final QA: planned
- 16 · Visual Identity: planned
- 17 · README & Repository Presentation: planned
- 18 · Final Release v1.0.0: planned

Integration after release requires separate approval.

Sprint 01 and 01D closed, 24/24 accepted. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Sprint 02 closed, 24/24 accepted. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; approved tree `31f7140fb766b595685694fcaa4405ad3cadffb7`. Three post-merge runners passed, 108 unit test executions, 54 negative fixtures, 1440 FMA-05 mutations, 468 negative and 54 positive FMA-07 subcases, six shell smoke tests and 17 M00 fixed cases. Subcase counts come from test source and passing aggregate methods. FMA-01–07 and CR-01–02 closed. [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

[Sprint 03 specification](specs/filesystem-navigation/README.md).

Sprint 03 closed, 24/24 accepted; 171 unit executions, 48 M01 cases, 39 steps, FMA-01–09 and CR-01–02 closed. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

[Sprint 04 specification](specs/pipelines-redirection-text/README.md).

Sprint 04 closed, 24/24 accepted. FMA-01–12, CR-01–04 and CI-04.01–04 closed. Post-merge CI: 225 unit executions, 42 M02 groups, 193 fixed commands, 42 steps; zero errors. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

[Sprint 05 · Environment variables](specs/environment-configuration/README.md).

Sprint 05 closed on 2026-12-03, 24/24 accepted. FMA-01–15, CR-01–06, CI-04.01–04 and CI-05.01–02 closed (27); operational macOS HOLD superseded by successful retry. PR #6 squash, valid signature, single parent, approved tree unchanged, feature branch deleted, Ruleset 28407104 unchanged. 30 published / 58 planned, 90 lesson files, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A approved scope only: nine existing M04 lesson IDs, 27 future localized files, 270 sections, 54 groups/108 principal cases across six native environments. Target 39 published / 49 planned after publication, not current state. Preserve 90 prior lesson blobs, manifest, contract 0.2.0 and Standard. 18 new M04 unit methods plus one curriculum method provisionally yield 126 per runner / 378 aggregate; actual counts subject to implementation and review. 06B lessons, 06C harness/tests and candidate PR, 06D CI/Codex/independent audit, 06E separately authorized squash and post-merge closure remain pending. [M04](specs/processes-permissions/README.md).
