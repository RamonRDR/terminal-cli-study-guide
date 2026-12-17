# Roadmap v1.0.0

[English](roadmap.md) · [Português](roadmap.pt-BR.md) · [Español](roadmap.es.md)

- 00 · Discovery & Planning: approved
- 01 · Project Foundation & Governance: closed
- 02 · Getting Started: closed
- 03 · Filesystem & Navigation: closed
- 04 · Pipelines & Text Processing: closed
- 05 · Environment & Configuration: closed
- 06 · Processes & Permissions: closed
- 07 · Shell Scripting & Automation: closed
- 08 · Professional Developer CLI: closed
- 09 · Practical Projects: closed
- 10 · Command Reference: closed
- 11 · Quizzes & Challenges: closed
- 12 · Technical Interviews: closed
- 13 · Mock Interviews: closed
- 14 · Learning Hub Foundation: closed
- 15 · Curriculum Final QA: closed
- 16 · Visual Identity: closed
- 17 · README & Repository Presentation: candidate
- 18 · Final Release v1.0.0: candidate (tag and Release after merge)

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

## Sprint 06 official closure / Sprint 07A scope

Sprint 06 closed on 2026-12-04, 24/24 accepted. Exact signed main `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, single parent `0647296e67c624315d83456fb3a124a9c1692f1d`, manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c`. PR #7 squash, feature branch deleted, Ruleset 28407104 unchanged. Post-merge CI attempt 1: 426/426 unit executions (142 per runner; 102 M04, 93 M03), 48/48 steps; 108 planned slots, 106/106 mandatory native, exactly two non-executed illustrative Windows PowerShell 5.1 slots (jobs B and stop-process B), 52 full native groups and two mixed, zero failures. CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 authorized coverage exception, not a repaired defect or proven cause; M04-01–02 PASS, M04-03 conditional PASS. The 27 historical findings remain closed. 117 localized lesson files (90 previous blobs identical), 39 published / 49 planned, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Sprint 07A approved documentation-only scope: ten existing M05 lesson IDs, 30 future localized files, 300 required sections; 49 published / 39 planned and 147 lesson files are targets after publication, not the current state. Five representative scenarios in each of six native shell environments (30 total); scheduling is documentary only, without persistent tasks. No artificial unit-test quota. Preserve safety, prior findings, all 117 lesson blobs, manifest, Standard and 0.2.0. 07B lessons, 07C fixed tests and one CI step, 07D real gates/Codex/independent audit, 07E separately authorized squash and actual post-merge closure. No implementation or release in 07A. [M05](specs/shell-scripting-automation/README.md).

## Sprint 07 official closure / Sprint 08A scope

Sprint 07 CLOSED on 2026-12-04, 24/24 accepted. Signed main, single parent, PR #8 squash, feature deleted, protected main, Ruleset 28407104 unchanged. Post-merge attempt 1: 51/51 steps, 444/444 unit executions (148 per runner, 426 historical + 18 M05), 30/30 native M05, 68 invocations, six separate probes, S4 6/6. M00–M04 preserved; M04 106/106 required native of 108 planned, 52 full and two mixed groups; PS5.1 Jobs B and Stop Process B illustrative only, not executed/no credit, PS7 equivalents verified. Zero required failures/HOLD. CR-06.01 closed; CI-06.01–02 PASS; CI-06.03 approved coverage limitation, not repaired defect/proven cause; M04-01–02 PASS, M04-03 conditional PASS. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed, not newly forensically audited. OBS-07.01 accepted nonblocking editorial observation; future lesson edits separately authorized. Scheduling documentary only; CMD private single writer, no hostile-concurrency atomicity, atime/runtime cache excluded, bounded direct child not a hostile-code sandbox.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A approved documentation-only scope: M06 intermediate / Mid-level, prerequisite M05. Nine existing canonical IDs, 27 future localized files, 270 ordered sections. Preserve 147 prior lesson blobs, 49 published / 39 planned, 88 IDs, 264 paths, Standard, contract 0.2.0. Targets after 08B only: 58 published / 30 planned, 174 lesson files. S1–S4: 24 mandatory planned slots (Ubuntu 4, macOS 8, Windows 12), not executed. S3 harness-supervised lifecycle with native shell verification; S4 native text transport, PowerShell structured handling and independent Python stdlib oracle. Optional tools documentary/manual; Python/Git optional for learners; no new installs. Preserve 148 historical unit methods per runner and prior gates. 08B–08E pending separate approvals.

[M06](specs/developer-tools-professional-cli/README.md).

## Sprint 08 official closure / Sprint 09A scope

Sprint 08 CLOSED on 2026-12-06, AC-08.01–24 accepted, 24/24. PR #9 signed squash, sole parent, identical approved tree, feature branch automatically deleted, protected main and Ruleset 28407104 unchanged. Post-merge workflow 47578859223 attempt 1 SUCCESS: 462/462 unit executions (154 per runner; 444 historical + 18 M06), 54/54 steps, 24/24 mandatory native M06 slots, 60 invocations and six probes. M00–M05 preserved; M04 106/106 required of 108 planned, two PS5.1 illustrative Jobs B and Stop Process B not executed/no credit, PS7 equivalents verified; M05 30/30, scheduling documentary. RC08-01 operational HOLD superseded, original macOS cancellation cause undetermined; no proven defect correction. Manual and automatic Codex exact candidate PASS, zero findings/threads; independent audit 22/22. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed; CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 approved limitation, M04-01–02 PASS, M04-03 conditional PASS. OBS-07.01 and OBS-08.01 accepted editorial observations remain for separately authorized consolidation; no lesson edits here. Private single writer, no hostile-concurrency atomicity, atime/cache exclusions and bounded direct child not a hostile-code sandbox remain applicable. 174 lessons (147 earlier identical), 58 published/30 planned, 88 IDs, 264 paths, Standard, contract 0.2.0 unchanged. 9/19 milestones closed.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

09A approved documentation-only scope: eight existing M07 projects (3 Junior / 3 Mid-level / 2 Senior), 24 future localized files, 240 proposed required sections. Current 58 published / 30 planned and 174 lesson blobs; target 66/22 and 24 project files only after 09B materialization. 40 planned mandatory native slots (Ubuntu 8, macOS 12, Windows 20), eight documentary combinations without native credit, three supplemental P06 Python stdlib runs separately counted; no M07 execution yet. 15 tasks, 24 acceptance criteria pending. Project-specific structural validation planned in 09B without contract/schema 0.2.0 change; 09C one added CI step, no artificial test quota. Preserve all historical gates, Standard, 88 IDs, 264 paths, 154 historical unit methods per runner. 09B–09E require separate approvals.

[M07](specs/practical-projects/README.md).

## Sprint 09 · CLOSED / Sprint 10A

Sprint 09 CLOSED on 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 signed squash, single parent, identical approved tree, automatic branch deletion, protected main and Ruleset 28407104 unchanged. Actual post-merge CI attempt 1 SUCCESS: 498/498 unit executions (166 per runner), 57/57 steps, 40/40 native M07 slots, 170 calls, six shell probes, 40 evidence records; eight documentary combinations no native credit; three separate Python groups/nine calls/three probes. M00–M06 retained, M04 106/106 of 108 planned with two PS5.1 illustrative, M05 30/30 scheduling documentary, M06 24/24. 174 prior lessons plus 24 M07 localized project files/240 sections = 198, 66 published/22 planned, 88 IDs/264 paths, Standard 0.2.0. 27 historical findings remain CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; CMD internal cause not isolated; OBS-07.01/OBS-08.01 OPEN nonblocking. All prior limitations retained; no separate Codex security review. 10/19 milestones accepted (including discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A planning only: 14 existing M08 categories/120 proposed intent IDs, 42 future localized files, independent canonical catalog/schema, 720 planned compatibility classifications, 12 proposed archive/hash native gap slots (2/4/6). 80 published/8 planned and 240 localized curricular files are targets after 10B only; no M08 materialization, code or CI in 10A. 24 acceptance criteria pending. 10B–10E separately authorized.

[M08](specs/command-reference/README.md).

## Sprint 10 · CLOSED / Sprint 11A

Sprint 10 CLOSED on 2026-12-10, 24/24 accepted; 11/19 (57.89%). PR #11 signed squash, identical approved tree and single parent, branch removed, Ruleset 28407104 active. Actual push/main workflow 48565842873 attempt 2 SUCCESS: Ubuntu/Windows actual attempt 1 jobs 149220230702/149220230575 preserved, macOS attempt 2 job 149262103743 only retried after cancellation without runner; root cause undetermined. 555 unit executions, 60 steps, 12 M08 slots, 52 calls, six shell and 12 tool probes, 800 contrasts, 38 Desktop controls, four supplementary processes/eight expressions. 80/8, 240 localized files, 198 earlier blobs preserved. All historical limitations retained; no additional security certification.

Main `5909566b81e7db2a74569259e88e76c1feb6ebc8` · tree `ec2368db9b3567ba15605bec39d3a61dc9c1b043` · parent `2d37762c6d74112c6d29246b352d16b4594b3d04` · manifest `0b1179ffce69dd4ee86651de425f193afb46fdaa` · Ruleset 28407104 · [Sprint 10 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/11#issuecomment-7590910894) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48565842873/attempts/2).

11A planning only: 36 quizzes (12/12/12) and 12 challenges (4/4/4), four existing M09 entries, 12 future localized files; 18 planned required native slots (3/6/9), 54 documentary/unverified cells; all 24 AC pending. Target only after publication 84/4, 252 files. No materialization or new validation in 11A; 11B–11E separate approvals.

[M09 · Sprint 11](specs/quizzes-challenges/README.md).

## 11B implementation candidate

Materialized 48 canonical assessment records (36 quizzes, 12 challenges) and 12 localized pages; catalog and independent schema 1.0.0, read-only deterministic projection checker. The manifest 0.2.0 changes exactly four entry statuses (84 published/4 planned, 252 curricular files). Three existing test expectations reconcile publication counts/IDs and the still-planned path without changing the number of tests. 18 planned-native and 54 documentary/unverified challenge cells, zero native credit. In-memory structural checks against the emitted schema subset and exact nominal inventory performed during generation; full Python repository checks, semantic audit, negative regressions and native CI evidence are deferred, not claimed. No new harness/workflow, merge, release or integration. All 24 final criteria remain subject to evidence and adjudication.

[M09](specs/quizzes-challenges/README.md).

## 11C validation candidate

T10–T12 implemented: strict UTF-8 JSON parser (duplicate keys, nonfinite constants/numbers rejected), pinned schema subset and approved catalog/manifest identity, independently matched specification inventory and localized code tokens, byte-exact projection, typed grading/rubric and 20 discriminating unit methods. Fixed M09 harness uses the six established shell environments, inherited owned-lab guards and bounded execution (10 s/64 KiB sampled per stream); checks exact bytes, identity, inventory, parent state and external sentinel. Only trusted fixed scripts, no learner/catalog/Markdown execution. Planned totals: 205 methods per runner (185 retained + 20 new), 615 aggregate executions, 63 CI steps, 18 slots, 48 scenario calls (8 per shell), 18 guarded non-invocations, six shell and six hash-probe calls; read-tool identities separately checked, not counted as hash probe calls. CJ01 exact line; CM01 exact streams and 0/6 actual child exit; CS01 independent fixed-byte SHA-256 match/mismatch and missing guard; no native mismatch exit claim for CMD. 54 documentary cells remain unverified, all catalog evidence remains planned/uncredited pending adjudication. No native credit or actual test result claimed before real CI logs. No new review/merge authorization. Exact approved contract pins apply to this Sprint 11 candidate and require explicit evolution in later publication sprints.

## Sprint 11 / Sprint 12A

Sprint 11 closed, AC-11.01–24 PASS, 24/24. Signed main `6edbf85703e6a05c0c773ef5c874984b39cec933`, approved tree `ba14c474f6c1e9d3af204861623cae0fce1885d5`, sole parent `5909566b81e7db2a74569259e88e76c1feb6ebc8`, feature deleted, Ruleset 28407104 unchanged. Actual push/main attempt 1 SUCCESS: 618 unit executions, 63 steps, 18 M09 slots, 48 calls, 18 guards, six shell/six hash records, 800 PS contrasts, 38 Desktop, four processes/eight expressions. FMA-11.01–04 CLOSED. 84/4, 252 files, 48 assessments. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/12#issuecomment-7633595905) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48866084130).

12A planning only: 24 open technical questions 8/8/8; existing manifest has one technical-questions entry and three reserved pages (nine localized level sections, not nine files); 24 documentary/manual records, zero new native slots. Current 84/4, 252 files; target 85/3, 255 only after 12B. All 24 AC pending final evidence, 12B–12E separate approvals. Progress 12/19 (63.16%).

[Sprint 12](specs/technical-interviews/README.md).

## 12B · Implementation candidate

12B materializes 24 open technical interview records, 8/8/8, with complete localized stems, model answers, common errors, follow-ups and four item-specific human anchors C/J/V/S. Three exact reserved pages, nine level sections and 72 localized occurrences; 52 distinct published source IDs (canonical English concepts inspected, all 156 locale paths verified). 24 documentary/manual, zero new native slots/credit. Rubric 0/1/2 each, 0–8, 7–8 satisfactory/5–6 revise/0–4 insufficient and critical veto. Independent catalog/schema 1.0.0; projection renderer is read-only and reuses existing trusted path/strict JSON helpers. Manifest changes exactly one status; 85/3, 255 files, 72 materialized assessments. Existing 252 curriculum blobs and old assessment catalog/schema/projections unchanged. Prior validator changes only manifest pin and publication count 84→85; curriculum tests update expected entry/count and select remaining planned mock for collision test; method names preserved. Structural/schema-subset and localized code-span checks performed in memory, no full Python/CI execution or independent final semantic audit claimed; 12C–12E pending. No PR, merge, release or Sprint 13.

Catalog `d1d5b1cf76328591801b3fe105acdc059729c21a` · Schema `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` · Renderer `ca7c372c58ef2b67e7f54c0aa268bd36376fecd9` · Manifest `e51a3c2ae548bd2e3ddbfe71d490dc73fa92b3d1`.

## Sprint 12 closure / Sprint 13A

Sprint 12 CLOSED, 24/24 PASS. Signed squash PR #13, identical tree, sole parent, feature deleted, Ruleset 28407104 active/zero bypass. Real push/main attempt 1 SUCCESS: 642/642 tests (214 per runner; 618 historical +24 interviews), 63/63 steps, 18 M09 slots, 48 calls, 18 guards, six shell/six hash probes, 800 PS contrasts, 38 Desktop, four processes/eight expressions. 252 prior files intact, 255 current, 85/3, 72 assessments, 24 interviews documentary/manual, zero native credit. OBS-12.01 nonblocking; all historical limitations retained. 13/19 closed.

Main `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Tree `c92990170254745c7d8f5fe978f6655f90e2b5b1` · Parent `6edbf85703e6a05c0c773ef5c874984b39cec933` · Ruleset 28407104 · [Sprint 12 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/13#issuecomment-7641303436) · [push/main 48912028957](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48912028957) · attempt 1 SUCCESS · 24/24 · 13/19.

13A documentation only: three Standard mocks MI-J01/MI-M01/MI-S01, 30/45/60 min, three rounds per mock, nine reserved paths, 0–24 human C/J/V/S rubric, critical veto, documentary/manual, zero native slots/credit. 85/3 and 255 files remain current; 88/0, global published, 264 files, 75 assessments are 13B targets only. All 24 AC pending evidence; 13B–13E separate authorization. No implementation, PR, release or integration.

[Sprint 13](specs/mock-interviews/README.md).

## Sprint 13 closure / Sprint 14A

Main `d1f8243e1acb9c6f2630a34e87d372445599c660` · Tree `29a02edd279ab2e7206144dfac0aeb6f593953a3` · Parent `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Ruleset 28407104 · PR #14 MERGED · AC-13.24 7650246463 · AC-13.23 7644872738 · FMA-13.01-R2 7644603669 · CI 48933483400 attempt 1 SUCCESS.

Historical evidence reused, not newly executed: 669/669 unit executions (223 per runner), 63/63 steps, 18 M09 slots, 48 calls, 18 guards, six shell/six hash probes, 800 PS contrasts, 38 Desktop, four processes/eight expressions; nine Python projections, 27 rounds, 108 anchors, 189 links, 35 sources/105 paths. 24/24 Sprint 13; project 14/19 (73.68%). All AC below pending evidence, 14A scope is candidate only.

14A documentation-only: propose guide-side immutable external lock, trusted offline reference consumer, localized contract/handoff and discriminating verification, with real Sprint 13 reference pin; no active registry/site lock or release. Preserve all 264 curricular files, 75 assessments plus eight projects, five existing catalogs/schemas, validators and harnesses. 14B–14E separate approvals.

[Sprint 14A](specs/learning-hub-foundation/README.md).

## Sprint 14 closure / Sprint 15A

Main `5efb1615bc86330c8740594371e025d20c4ded6d` · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Parent `d1f8243e1acb9c6f2630a34e87d372445599c660` · Ruleset 28407104 · PR #15 MERGED · [Closure 7658837715](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658837715) · [AC-14.23 7658542331](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658542331) · [FMA R4 7658487704](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658487704) · [RC14-07 7657727106](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7657727106) · [push/main 49017621626](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49017621626) attempt 1 SUCCESS.

Sprint 14 CLOSED 24/24; signature, exact tree, sole parent, automatic branch deletion and protection confirmed. Progress 15/19 (78.95%). 840/840 (223 historical + 57 Sprint14 per runner, 669 + 171 aggregate), 63/63; Ubuntu 150771381315, macOS 150771381034, Windows 150771381374. 264/264 curricular SHA/mode, 11 pinned blobs, 5 catalog/schema pairs, 36 historical scripts/tests. Reference pin 432/128/6083711; 390 schema-only, 27 contextual, 51 prior, 27 title, 36 nested and 45 entity negatives; 48 nested extractions, 36 entity target entries/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help, exact projections, independent reader, synthetic A-B-A. M08 12/52; M09 18/48/18/6/6; 800 PS, 38 Desktop, 4 processes/8 expressions. Seven Sprint14 threads resolved.

15A planning only: traceable semantic QA of 10 modules/88 IDs/264 localized files, 75 assessments/eight projects, 120 intents/720 variants, evidence reuse and controlled findings. 24 AC pending; 15B read-only audit, 15C separately authorized corrections/PR, 15D independent audit, 15E guarded squash and real postmerge closure. No curriculum edit, repin, new runtime/native credit, registry activation or release. OBS and limitations retained.

[Sprint 15A](specs/final-curriculum-qa/README.md).

## Sprint 15 closure / Sprint 16A

Sprint 15 CLOSED 24/24. Main `c2a9fd836f039998d2fcf50516a7ca3b32730a21` · tree `eea883c402b65cde19d8d084d236c9fc8c4e4676` · sole parent `5efb1615bc86330c8740594371e025d20c4ded6d` · signature valid · PR #16 squash, branch deleted, Ruleset 28407104 unchanged · push/main 49795490541 attempt 1 SUCCESS, 852/852 (284 per runner), 63/63 · [Closure 7770864806](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770864806) · [FMA-15.01 7770119509](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770119509). 33/33 QA findings corrected; pinned reference judged by frozen Sprint 14 tooling; lock, contract 0.2.0 and schemas unchanged; no new native credit. Progress 16/19 (84.21%).

16A specification only: approved direction (parent geometry, terminal prompt glyph), Terminal accent `#17C964` on dark and two proposed light tokens, 22 own exports plus copied shared badges, 24 AC pending. 16B–16E separate approvals.

[Sprint 16A](specs/visual-identity/README.md).

## Sprint 16B / 16C

16B: 22 deterministic exports and 12 byte-identical shared copies; final sheet accepted by the maintainer on 2026-12-16. Light symbol uses the existing parent tokens `#007D80` and `#06111F` (Git V1 precedent); `#0E7A3C` is the only new token, pending Brand Book acceptance. Logo 1000 × 300 follows the Git submark. 16C: standard-library asset validator with discriminating tests; Draft PR. 16D and 16E need separate approval. [Asset provenance](specs/visual-identity/asset-provenance.json).

## Sprint 16 closure / Sprint 17

Sprint 16 merged as main `5e88de9f` (PR #17), closed 24/24 after the macOS post-merge job ran on attempt 5 of run 49830778163 (attempts 1–4 not acquired by a hosted runner). Sprint 17 aligns the three READMEs with the Learning Hub presentation. [Sprint 17](specs/repository-presentation/README.md).

## Sprint 18

Release notes, changelog 1.0.0 and README 1.0 status; tag and GitHub Release follow merge and verification. [Sprint 18](specs/final-release/README.md) · [Release notes](releases/v1.0.0.md).

## After 1.0.0: Learning Hub consumer pin

The consumer reference pin moves to the v1.0.0 release (`ad010546dc290acd07c55f0fdb5ef0ecab6fe8ae`, tree `dc4195f0`): 535 files, 140 directories, 18503519 bytes. The frozen reference tooling is re-derived from v1.0.0, and the limits become 4 MiB per file and 32 MiB in total. The registry registration follows in the Learning Hub repository. [Handoff](specs/learning-hub-foundation/handoff.md).
