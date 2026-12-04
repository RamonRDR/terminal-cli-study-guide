# Implementation plan

[English](implementation-plan.md) · [Português](implementation-plan.pt-BR.md) · [Español](implementation-plan.es.md)

01A: verify public repository, metadata, MIT and initial commit. 01B: create focused PR with governance docs, nine ADRs, configuration, bootstrap validator/tests and CI. 01C: discover real check names; separately authorize governance settings and readback. 01D: second authorized PR for planned curriculum manifest, IDs and prerequisites, preliminary contracts and negative fixtures. Later sprints deliver lessons, projects, reference, assessments and final consumer. Release only after visual identity, actual social preview and separate authorization; integration is separate.

Architecture: localized Markdown is the learning source; structured manifest (Sprint 01D) will describe IDs, order, objectives and prerequisites. Canonical JSON command catalog (120 logical operations in 14 categories), assessment banks, schemas and validators evolve in their own sprints. Trusted independent consumer, exact versions and external lock in Sprint 14; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Local practice only; mark unverified compatibility, and distinguish evidence by shell/version/OS.

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. Bootstrap PR before mandatory checks are configured; administrator must separately authorize active ruleset, strict real checks, linear history, resolved conversations, PR required, squash only, no bypass, no force/deletion of main, auto-delete head branches; read back before further work. Never disable checks to merge.

## Sprint 01D candidate

Historical snapshot (as of that stage; superseded by the Sprint 01 closure below).

The planned manifest, schema and validation are implemented in the candidate; no learning content is published. Contracts are preliminary and require the PR gates before acceptance. [Contracts](contracts/README.md).

## Sprint 01 closure / Sprint 02

Sprint 01 and 01D closed, 24/24 accepted. Three runners passed, 22 tests and 16 fixtures each, six fixed shell smokes, zero errors. FMA-01–04 and CR-01 closed. These are historical results. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Historical Sprint 02 publication snapshot; superseded only in publication counts by the Sprint 03 candidate below.

Contract 0.2.0 (Sprint 02 candidate): guide status planned for zero published entries, in-progress for partial publication, published for all entries; entry status planned or published. Published requires exact tracked regular nonempty UTF-8 files for three locales; lessons require ordered localized headings, matching objectives and navigation. Planned paths must remain absent, including case-insensitive collisions. Published prerequisites must be published. Stable IDs, paths, dependencies and Standard inventory preserved. Published describes repository availability, not a release. Only M00 is materialized here. Semantic parity and example correctness require review.

## Sprint 02 closure / Sprint 03 candidate

Sprint 02 closed, 24/24 accepted. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; approved tree `31f7140fb766b595685694fcaa4405ad3cadffb7`. Three post-merge runners passed, 108 unit test executions, 54 negative fixtures, 1440 FMA-05 mutations, 468 negative and 54 positive FMA-07 subcases, six shell smoke tests and 17 M00 fixed cases. Subcase counts come from test source and passing aggregate methods. FMA-01–07 and CR-01–02 closed. [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Sprint 03 candidate: M00 and M01 materialized (16 entries, 48 lesson files), 72 entries remain planned. Contract 0.2.0 accepted in Sprint 02 remains normative; no version change. Sprint 03 gates and closure pending.

## Sprint 05 official closure / Sprint 06A scope

Sprint 05 closed on 2026-12-03, 24/24 accepted. FMA-01–15, CR-01–06, CI-04.01–04 and CI-05.01–02 closed (27); operational macOS HOLD superseded by successful retry. PR #6 squash, valid signature, single parent, approved tree unchanged, feature branch deleted, Ruleset 28407104 unchanged. 30 published / 58 planned, 90 lesson files, 88 IDs, 264 paths, Standard and 0.2.0 unchanged.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A approved scope only: nine existing M04 lesson IDs, 27 future localized files, 270 sections, 54 groups/108 principal cases across six native environments. Target 39 published / 49 planned after publication, not current state. Preserve 90 prior lesson blobs, manifest, contract 0.2.0 and Standard. 18 new M04 unit methods plus one curriculum method provisionally yield 126 per runner / 378 aggregate; actual counts subject to implementation and review. 06B lessons, 06C harness/tests and candidate PR, 06D CI/Codex/independent audit, 06E separately authorized squash and post-merge closure remain pending.

[M04](../processes-permissions/README.md).

## Sprint 06 official closure / Sprint 07A scope

Sprint 06 closed on 2026-12-04, 24/24 accepted. Exact signed main `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, single parent `0647296e67c624315d83456fb3a124a9c1692f1d`, manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c`. PR #7 squash, feature branch deleted, Ruleset 28407104 unchanged. Post-merge CI attempt 1: 426/426 unit executions (142 per runner; 102 M04, 93 M03), 48/48 steps; 108 planned slots, 106/106 mandatory native, exactly two non-executed illustrative Windows PowerShell 5.1 slots (jobs B and stop-process B), 52 full native groups and two mixed, zero failures. CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 authorized coverage exception, not a repaired defect or proven cause; M04-01–02 PASS, M04-03 conditional PASS. The 27 historical findings remain closed. 117 localized lesson files (90 previous blobs identical), 39 published / 49 planned, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A approved documentation-only scope: ten existing M05 lesson IDs, 30 future localized files, 300 required sections; 49 published / 39 planned and 147 lesson files are targets after publication, not the current state. Five representative scenarios in each of six native shell environments (30 total); scheduling is documentary only, without persistent tasks. No artificial unit-test quota. Preserve safety, prior findings, all 117 lesson blobs, manifest, Standard and 0.2.0. 07B lessons, 07C fixed tests and one CI step, 07D real gates/Codex/independent audit, 07E separately authorized squash and actual post-merge closure. No implementation or release in 07A. [M05](../shell-scripting-automation/README.md).
