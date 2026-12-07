# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target v1.0.0, public MIT, guide ID `terminal-cli-study-guide`. Learners can configure a terminal, navigate files, process text, manage environments and diagnose errors, write safe scripts and reproduce a local application run. Windows CMD, Windows PowerShell 5.1, PowerShell 7, Bash, Zsh, Git Bash, WSL, Windows Terminal and VS Code terminal are in scope. Explain OS, shell, CLI, console and emulator separately; compare syntax, parameters, effects, aliases, outputs (objects vs text), quoting, paths, encoding and exit codes; GNU vs BSD where relevant. Never equate aliases or claim untested compatibility. Examples use disposable data and no real credentials or mandatory elevation. No browser simulator, server shell, AI grading or interviewer, paid service, compulsory Python/Git or modifications to existing guides.

Architecture: localized Markdown is the learning source; structured manifest (Sprint 01D) will describe IDs, order, objectives and prerequisites. Canonical JSON command catalog (120 logical operations in 14 categories), assessment banks, schemas and validators evolve in their own sprints. Trusted independent consumer, exact versions and external lock in Sprint 14; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Local practice only; mark unverified compatibility, and distinguish evidence by shell/version/OS.

Standard: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2), 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. 75 assessment records plus 8 projects; locales and shell variants do not multiply counts. Difficulty and recommended seniority are distinct.

## Planned curriculum

- M00 Getting Started & Fundamentals: 8
- M01 Filesystem & Navigation: 8
- M02 Pipelines, Redirection & Text Processing: 7
- M03 Environment & Configuration: 7
- M04 Processes, Permissions & Troubleshooting: 9
- M05 Shell Scripting & Automation: 10
- M06 Developer Tools & Professional CLI: 9
- M07 Practical Projects: 8
- M08 Command Reference: 14
- M09 Practice & Technical Interviews: 8

Total: 88 planned entries, not completed.

## Practical projects

- Junior: Workspace Builder
- Junior: File Inventory Reporter
- Junior: Environment Inspector
- Mid-level: Log Analyzer
- Mid-level: Backup & Restore Utility
- Mid-level: Local Application Runner
- Senior: Cross-platform Health Check
- Senior: Resilient Automation Pipeline

Local Application Runner must include a Python-independent alternative and evidence for the Junior Python Backend path. All projects require fictional data, instructions, validation and a rubric.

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

## Sprint 03 closure / Sprint 04 candidate

Sprint 03 closed, 24/24 accepted, FMA-01–09 and CR-01–02 closed. Post-merge CI: 171 unit executions, 48 M01 cases, 39 steps. Main `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Sprint 04 candidate: seven M02 lessons, 21 localized files, 23 published entries and 65 planned. Contract 0.2.0 and Standard unchanged; gates pending. [M02](../pipelines-redirection-text/README.md).

## Sprint 04 closure / Sprint 05 candidate

Sprint 04 closed, 24/24 accepted. FMA-01–12, CR-01–04 and CI-04.01–04 closed. Post-merge CI: 225 unit executions, 42 M02 groups, 193 fixed commands, 42 steps; zero errors. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Scope: seven existing M03 IDs, 21 localized lessons, 210 required sections; 30 published / 58 planned; all 69 prior lesson blobs unchanged. Standard and contract 0.2.0 unchanged. 05A specification, 05B lessons, 05C harness/tests, 05D real CI/Codex/independent audit, 05E explicit squash and post-merge closure. [M03](../environment-configuration/README.md).

## Sprint 05 official closure / Sprint 06A scope

Sprint 05 closed on 2026-12-03, 24/24 accepted. FMA-01–15, CR-01–06, CI-04.01–04 and CI-05.01–02 closed (27); operational macOS HOLD superseded by successful retry. PR #6 squash, valid signature, single parent, approved tree unchanged, feature branch deleted, Ruleset 28407104 unchanged. 30 published / 58 planned, 90 lesson files, 88 IDs, 264 paths, Standard and 0.2.0 unchanged.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A approved scope only: nine existing M04 lesson IDs, 27 future localized files, 270 sections, 54 groups/108 principal cases across six native environments. Target 39 published / 49 planned after publication, not current state. Preserve 90 prior lesson blobs, manifest, contract 0.2.0 and Standard. 18 new M04 unit methods plus one curriculum method provisionally yield 126 per runner / 378 aggregate; actual counts subject to implementation and review. 06B lessons, 06C harness/tests and candidate PR, 06D CI/Codex/independent audit, 06E separately authorized squash and post-merge closure remain pending.

[M04](../processes-permissions/README.md).

## Sprint 06 official closure / Sprint 07A scope

Sprint 06 closed on 2026-12-04, 24/24 accepted. Exact signed main `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, single parent `0647296e67c624315d83456fb3a124a9c1692f1d`, manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c`. PR #7 squash, feature branch deleted, Ruleset 28407104 unchanged. Post-merge CI attempt 1: 426/426 unit executions (142 per runner; 102 M04, 93 M03), 48/48 steps; 108 planned slots, 106/106 mandatory native, exactly two non-executed illustrative Windows PowerShell 5.1 slots (jobs B and stop-process B), 52 full native groups and two mixed, zero failures. CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 authorized coverage exception, not a repaired defect or proven cause; M04-01–02 PASS, M04-03 conditional PASS. The 27 historical findings remain closed. 117 localized lesson files (90 previous blobs identical), 39 published / 49 planned, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A approved documentation-only scope: ten existing M05 lesson IDs, 30 future localized files, 300 required sections; 49 published / 39 planned and 147 lesson files are targets after publication, not the current state. Five representative scenarios in each of six native shell environments (30 total); scheduling is documentary only, without persistent tasks. No artificial unit-test quota. Preserve safety, prior findings, all 117 lesson blobs, manifest, Standard and 0.2.0. 07B lessons, 07C fixed tests and one CI step, 07D real gates/Codex/independent audit, 07E separately authorized squash and actual post-merge closure. No implementation or release in 07A. [M05](../shell-scripting-automation/README.md).

## Sprint 07 official closure / Sprint 08A scope

Sprint 07 CLOSED on 2026-12-04, 24/24 accepted. Signed main, single parent, PR #8 squash, feature deleted, protected main, Ruleset 28407104 unchanged. Post-merge attempt 1: 51/51 steps, 444/444 unit executions (148 per runner, 426 historical + 18 M05), 30/30 native M05, 68 invocations, six separate probes, S4 6/6. M00–M04 preserved; M04 106/106 required native of 108 planned, 52 full and two mixed groups; PS5.1 Jobs B and Stop Process B illustrative only, not executed/no credit, PS7 equivalents verified. Zero required failures/HOLD. CR-06.01 closed; CI-06.01–02 PASS; CI-06.03 approved coverage limitation, not repaired defect/proven cause; M04-01–02 PASS, M04-03 conditional PASS. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed, not newly forensically audited. OBS-07.01 accepted nonblocking editorial observation; future lesson edits separately authorized. Scheduling documentary only; CMD private single writer, no hostile-concurrency atomicity, atime/runtime cache excluded, bounded direct child not a hostile-code sandbox.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A approved documentation-only scope: M06 intermediate / Mid-level, prerequisite M05. Nine existing canonical IDs, 27 future localized files, 270 ordered sections. Preserve 147 prior lesson blobs, 49 published / 39 planned, 88 IDs, 264 paths, Standard, contract 0.2.0. Targets after 08B only: 58 published / 30 planned, 174 lesson files. S1–S4: 24 mandatory planned slots (Ubuntu 4, macOS 8, Windows 12), not executed. S3 harness-supervised lifecycle with native shell verification; S4 native text transport, PowerShell structured handling and independent Python stdlib oracle. Optional tools documentary/manual; Python/Git optional for learners; no new installs. Preserve 148 historical unit methods per runner and prior gates. 08B–08E pending separate approvals.

[M06](../developer-tools-professional-cli/README.md).

## Sprint 08 official closure / Sprint 09A scope

Sprint 08 CLOSED on 2026-12-06, AC-08.01–24 accepted, 24/24. PR #9 signed squash, sole parent, identical approved tree, feature branch automatically deleted, protected main and Ruleset 28407104 unchanged. Post-merge workflow 47578859223 attempt 1 SUCCESS: 462/462 unit executions (154 per runner; 444 historical + 18 M06), 54/54 steps, 24/24 mandatory native M06 slots, 60 invocations and six probes. M00–M05 preserved; M04 106/106 required of 108 planned, two PS5.1 illustrative Jobs B and Stop Process B not executed/no credit, PS7 equivalents verified; M05 30/30, scheduling documentary. RC08-01 operational HOLD superseded, original macOS cancellation cause undetermined; no proven defect correction. Manual and automatic Codex exact candidate PASS, zero findings/threads; independent audit 22/22. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed; CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 approved limitation, M04-01–02 PASS, M04-03 conditional PASS. OBS-07.01 and OBS-08.01 accepted editorial observations remain for separately authorized consolidation; no lesson edits here. Private single writer, no hostile-concurrency atomicity, atime/cache exclusions and bounded direct child not a hostile-code sandbox remain applicable. 174 lessons (147 earlier identical), 58 published/30 planned, 88 IDs, 264 paths, Standard, contract 0.2.0 unchanged. 9/19 milestones closed.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

09A approved documentation-only scope: eight existing M07 projects (3 Junior / 3 Mid-level / 2 Senior), 24 future localized files, 240 proposed required sections. Current 58 published / 30 planned and 174 lesson blobs; target 66/22 and 24 project files only after 09B materialization. 40 planned mandatory native slots (Ubuntu 8, macOS 12, Windows 20), eight documentary combinations without native credit, three supplemental P06 Python stdlib runs separately counted; no M07 execution yet. 15 tasks, 24 acceptance criteria pending. Project-specific structural validation planned in 09B without contract/schema 0.2.0 change; 09C one added CI step, no artificial test quota. Preserve all historical gates, Standard, 88 IDs, 264 paths, 154 historical unit methods per runner. 09B–09E require separate approvals.

[M07](../practical-projects/README.md).

## Sprint 09 · CLOSED / Sprint 10A

Sprint 09 CLOSED on 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 signed squash, single parent, identical approved tree, automatic branch deletion, protected main and Ruleset 28407104 unchanged. Actual post-merge CI attempt 1 SUCCESS: 498/498 unit executions (166 per runner), 57/57 steps, 40/40 native M07 slots, 170 calls, six shell probes, 40 evidence records; eight documentary combinations no native credit; three separate Python groups/nine calls/three probes. M00–M06 retained, M04 106/106 of 108 planned with two PS5.1 illustrative, M05 30/30 scheduling documentary, M06 24/24. 174 prior lessons plus 24 M07 localized project files/240 sections = 198, 66 published/22 planned, 88 IDs/264 paths, Standard 0.2.0. 27 historical findings remain CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; CMD internal cause not isolated; OBS-07.01/OBS-08.01 OPEN nonblocking. All prior limitations retained; no separate Codex security review. 10/19 milestones accepted (including discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A planning only: 14 existing M08 categories/120 proposed intent IDs, 42 future localized files, independent canonical catalog/schema, 720 planned compatibility classifications, 12 proposed archive/hash native gap slots (2/4/6). 80 published/8 planned and 240 localized curricular files are targets after 10B only; no M08 materialization, code or CI in 10A. 24 acceptance criteria pending. 10B–10E separately authorized.

[M08](../command-reference/README.md).
