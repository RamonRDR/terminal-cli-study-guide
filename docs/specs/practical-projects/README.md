# Practical Projects · Sprint 09

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

09A approved documentation-only scope: eight existing M07 projects (3 Junior / 3 Mid-level / 2 Senior), 24 future localized files, 240 proposed required sections. Current 58 published / 30 planned and 174 lesson blobs; target 66/22 and 24 project files only after 09B materialization. 40 planned mandatory native slots (Ubuntu 8, macOS 12, Windows 20), eight documentary combinations without native credit, three supplemental P06 Python stdlib runs separately counted; no M07 execution yet. 15 tasks, 24 acceptance criteria pending. Project-specific structural validation planned in 09B without contract/schema 0.2.0 change; 09C one added CI step, no artificial test quota. Preserve all historical gates, Standard, 88 IDs, 264 paths, 154 historical unit methods per runner. 09B–09E require separate approvals.

`7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · tree `0e287dba57fe1670b6670d3e09ee6a13cf4ac3a8` · parent `327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · manifest `5df25122518858a707c6e8467f82ce3a3e4e8e92`.

[RC08-08](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464298303) · [RC08-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7464222886) · [RC08-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/9#issuecomment-7447068740) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47578859223).

Sprint 08 CLOSED on 2026-12-06, AC-08.01–24 accepted, 24/24. PR #9 signed squash, sole parent, identical approved tree, feature branch automatically deleted, protected main and Ruleset 28407104 unchanged. Post-merge workflow 47578859223 attempt 1 SUCCESS: 462/462 unit executions (154 per runner; 444 historical + 18 M06), 54/54 steps, 24/24 mandatory native M06 slots, 60 invocations and six probes. M00–M05 preserved; M04 106/106 required of 108 planned, two PS5.1 illustrative Jobs B and Stop Process B not executed/no credit, PS7 equivalents verified; M05 30/30, scheduling documentary. RC08-01 operational HOLD superseded, original macOS cancellation cause undetermined; no proven defect correction. Manual and automatic Codex exact candidate PASS, zero findings/threads; independent audit 22/22. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed; CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 approved limitation, M04-01–02 PASS, M04-03 conditional PASS. OBS-07.01 and OBS-08.01 accepted editorial observations remain for separately authorized consolidation; no lesson edits here. Private single writer, no hostile-concurrency atomicity, atime/cache exclusions and bounded direct child not a hostile-code sandbox remain applicable. 174 lessons (147 earlier identical), 58 published/30 planned, 88 IDs, 264 paths, Standard, contract 0.2.0 unchanged. 9/19 milestones closed.

## Canonical scope

M07 · order 8 · prerequisite M01 · type project · status planned.

### P01 · Workspace Builder

- ID: `m07.workspace-builder` · order 1 · foundational / junior.
- Objective: Build and verify a disposable directory structure
- Prerequisites: `m00.safe-workspace`, `m01.create-files`.
- EN / PT-BR / ES: `projects/workspace-builder/README.md` · `projects/workspace-builder/README.pt-BR.md` · `projects/workspace-builder/README.es.md`.

Create input/, output/, logs/ and input/demo report.txt with fixed bytes; inspect exact tree and contents; repeat without overwriting. Reject occupied or wrong-type destination, preserving prior contents.

### P02 · File Inventory Reporter

- ID: `m07.file-inventory-reporter` · order 2 · foundational / junior.
- Objective: Produce a reproducible inventory of fictional files
- Prerequisites: `m01.listing`, `m01.search-files`.
- EN / PT-BR / ES: `projects/file-inventory-reporter/README.md` · `projects/file-inventory-reporter/README.pt-BR.md` · `projects/file-inventory-reporter/README.es.md`.

Inventory fictional regular files including a spaced name, relative paths and byte sizes; report stable ordering/counts without mutating input. Reject missing, unexpected or incorrect inventory against an independent expected set.

### P03 · Environment Inspector

- ID: `m07.environment-inspector` · order 3 · foundational / junior.
- Objective: Report selected environment facts without secrets
- Prerequisites: `m03.environment`, `m03.environment-diagnostics`.
- EN / PT-BR / ES: `projects/environment-inspector/README.md` · `projects/environment-inspector/README.pt-BR.md` · `projects/environment-inspector/README.es.md`.

Report only allowlisted fictional child-process environment fields; distinguish missing from present, preserve parent state and exclude a forbidden fictional sentinel. Never enumerate or log the actual environment wholesale.

### P04 · Log Analyzer

- ID: `m07.log-analyzer` · order 4 · intermediate / mid-level.
- Objective: Summarize synthetic logs and validate expected results
- Prerequisites: `m02.filter-text`, `m02.transform-text`, `m05.logging`.
- EN / PT-BR / ES: `projects/log-analyzer/README.md` · `projects/log-analyzer/README.pt-BR.md` · `projects/log-analyzer/README.es.md`.

Summarize fixed synthetic logs INFO=2, WARN=1, ERROR=1; verify ordered counts, unchanged input and reject malformed records or mismatched counts; document strict record grammar rather than substring matches.

### P05 · Backup & Restore Utility

- ID: `m07.backup-restore-utility` · order 5 · intermediate / mid-level.
- Objective: Back up and restore fictional data with integrity checks
- Prerequisites: `m01.copy-move`, `m05.idempotency`.
- EN / PT-BR / ES: `projects/backup-restore-utility/README.md` · `projects/backup-restore-utility/README.pt-BR.md` · `projects/backup-restore-utility/README.es.md`.

Copy fictional source into separate backup and restore destinations; compare exact inventory and bytes independently, preserve source, reject corrupt backup before restore and refuse occupied destination; do not restore over real data.

### P06 · Local Application Runner

- ID: `m07.local-application-runner` · order 6 · intermediate / mid-level.
- Objective: Reproduce a local application run with a Python-independent alternative
- Prerequisites: `m06.local-app`, `m05.error-handling`.
- EN / PT-BR / ES: `projects/local-application-runner/README.md` · `projects/local-application-runner/README.pt-BR.md` · `projects/local-application-runner/README.es.md`.

Run a finite shell-only application using fixed fictional input, verify actual output and exit 0, contrast intentional nonzero exit, preserve workspace and cleanup. Optional Python stdlib application variant on each OS produces equivalent observable evidence for Junior Python Backend; never require Python/Git for the shell route. No network, ports or persistent service.

### P07 · Cross-platform Health Check

- ID: `m07.cross-platform-health-check` · order 7 · advanced / senior.
- Objective: Compare read-only health evidence across supported environments
- Prerequisites: `m04.system-info`, `m05.portable-automation`.
- EN / PT-BR / ES: `projects/cross-platform-health-check/README.md` · `projects/cross-platform-health-check/README.pt-BR.md` · `projects/cross-platform-health-check/README.es.md`.

Collect bounded read-only OS/shell facts, trusted tool availability and fixed workspace read; compare normalized meaning, not identical platform strings. Reject missing/invalid required evidence rather than declare healthy; no security scan or real-system mutation.

### P08 · Resilient Automation Pipeline

- ID: `m07.resilient-automation-pipeline` · order 8 · advanced / senior.
- Objective: Design a repeatable local workflow with failure handling and verification
- Prerequisites: `m05.portable-automation`, `m06.professional-practice`.
- EN / PT-BR / ES: `projects/resilient-automation-pipeline/README.md` · `projects/resilient-automation-pipeline/README.pt-BR.md` · `projects/resilient-automation-pipeline/README.es.md`.

Validate fixed input, process, verify staged output, publish only verified result inside own workspace, repeat unchanged and contrast intermediate failure with no partial publication or change to prior valid output. Document private single writer and no hostile-concurrency atomicity claim.

## Project structure and publication

Ten ordered nonempty localized sections per file; title and plain locale row before sections. All projects require fictional fixtures, instructions, deliverables, validation, rubric and cleanup.

1. Objective
2. Prerequisites
3. Project context
4. Requirements
5. Safe workspace and fixtures
6. Implementation steps
7. Deliverables
8. Validation and failure handling
9. Rubric and cleanup
10. Navigation

09B: currently validate_curriculum.py checks detailed lesson structure but only nonempty text for projects. Add project-specific ordered localized headings, exact title/objective, locale row, visible meaningful prose, prerequisite links, exact navigation (guide, previous/next published project within M07), physical line/control-character safety and local link checks, reusing existing controls without weakening lesson validation or changing schema/contract 0.2.0. Test missing locale, wrong heading/order/objective/navigation, invisible prose, missing rubric/required evidence and valid projects; structural checks do not certify semantic quality. Review material parity and actual rubric manually. All eight files per locale must exist before status transitions; change only eight statuses, keep guide in-progress. No placeholders. Preserve 28 existing curriculum methods; adjust only publication expectations (M07 included, 198 localized entries, next planned M08), add necessary regressions, no fixed quota.

## Planned functional matrix

P = mandatory planned native; D = documentary, unverified, no native credit. A slot is one project/environment group with positive and negative phases, not an invocation count.

| Project | Linux Bash | macOS Bash | macOS Zsh | CMD | PS 5.1 | PS 7 |
|---|---|---|---|---|---|---|
| P01 | P | P | P | P | P | P |
| P02 | P | D | P | P | D | P |
| P03 | P | P | P | P | P | P |
| P04 | P | D | P | P | D | P |
| P05 | P | D | P | P | D | P |
| P06 | P | P | P | P | P | P |
| P07 | P | D | P | P | D | P |
| P08 | P | P | P | P | P | P |

40 mandatory planned slots (8/12/20), eight documentary combinations; P01/P03/P06/P08 cover six shells because write/scope/execution/failure propagation are central; P02/P04/P05/P07 use four representative shells across OS and text/object families. Three supplemental P06 Python stdlib runs (one per OS) are separate, never included in 40 shell slots. Record actual invocations, methods and probes separately; 57 CI steps projected after one new step per runner, not executed. Required missing evidence is HOLD.

## Safety and evidence

Use fixed fictional data, trusted resolved executables, explicit statuses, bounded times/output, private disposable laboratory, file/directory identity and type checks, reject symlinks/junctions/reparse points and unsafe aliases, independent Python stdlib oracles, exact observed outputs/inventory/bytes, external sentinel preserved, owned cleanup. Reuse M04/M05/M06 controls where suitable, no new supervisors, no arbitrary Markdown or learner code execution, no installs, elevation, network, real secrets, paid infrastructure, persistent services or Git/Python learner dependency. Fail closed on missing required runtime or invalid evidence; no skip-as-pass. Native evidence is actual shell operation, not harness-generated deliverable; synthetic evidence is discriminating fixtures/oracle regressions; documentary variants and manual steps get no native credit. Record OS, shell/version, resolved executable, fixed invocation, status and sanitized observations; GNU/BSD and text/object distinctions, no inferred Git Bash/WSL/editor/emulator compatibility. Scope: trusted checkout, private single writer, no hostile concurrent atomicity, atime/runtime cache excluded, bounded direct child not sandbox.

## Rubrics

Each project has its own observable scoring anchors for functional correctness 35, safety/isolation 25, validation/failure handling 20, reproducibility 15 and documentation 5 (100 total). Full credit requires the stated deliverable and relevant evidence, partial credit only for demonstrably completed checks, zero for missing evidence. 80–100 pass, 60–79 revision, 0–59 insufficient; any critical safety violation is disqualifying regardless of score. Learner rubric is not repository CI acceptance or AI grading. Apply functional and quality anchors in each P01–P08 contract above; specify concrete partial-credit breakdowns in 09B.

## Implementation plan and tasks

- T01 · 09A: Verify baseline and governance.
- T02 · 09A: Consolidate Sprint 08 closure.
- T03 · 09A: Specify M07, matrix, rubrics and acceptance.
- T04 · 09B: Materialize nine Junior files.
- T05 · 09B: Materialize nine Mid-level files.
- T06 · 09B: Materialize six Senior files.
- T07 · 09B: Validate 24 files and change eight statuses only after materialization.
- T08 · 09C: Implement eight representative functional scenarios.
- T09 · 09C: Implement discriminating regressions.
- T10 · 09C: Add one CI step and open draft PR.
- T11 · 09D: Inspect actual Quality Gates.
- T12 · 09D: Review Codex on exact HEAD and authorized findings.
- T13 · 09D: Independent Final Pre-Merge Audit.
- T14 · 09E: Authorized expected-HEAD squash.
- T15 · 09E: Actual post-merge validation and official closure.

09A: three new M07 specifications, three roadmaps and three foundation specifications only (nine files). 09B proposed 30 files: 24 canonical project files, manifest, scripts/validate_curriculum.py, tests/test_curriculum.py and three M07 specs. 09C proposed seven files: scripts/m07_smoke.py, tests/test_m07_smoke.py, scripts/validate.py, .github/workflows/quality.yml and three M07 specs. No PR before 09C; draft, exact-HEAD gates, independent audit, ready/automatic review if triggered, expected-HEAD squash, signed main with identical tree, single parent, automatic branch deletion and actual post-merge logs. No direct main push, bypass, force, release or next sprint without authorization.

## Acceptance criteria (all pending)

- [ ] AC-09.01: Sprint 08 closure consolidated from RC08-08 and verified evidence.
- [ ] AC-09.02: Exact baseline and governance preserved.
- [ ] AC-09.03: Trilingual specification, tasks, matrix and rubrics approved.
- [ ] AC-09.04: Eight canonical M07 IDs and 3/3/2 distribution preserved.
- [ ] AC-09.05: 24 localized project files and 240 ordered sections materialized.
- [ ] AC-09.06: 174 earlier lesson blobs identical.
- [ ] AC-09.07: Structural and material semantic parity across EN/PT-BR/ES.
- [ ] AC-09.08: Canonical titles, objectives, order and prerequisites exact.
- [ ] AC-09.09: 88 IDs, 264 paths, Standard and contract 0.2.0 preserved.
- [ ] AC-09.10: 66 published / 22 planned only after materialization.
- [ ] AC-09.11: Eight complete rubrics and project-specific validation.
- [ ] AC-09.12: P01 Workspace Builder required slots and controls.
- [ ] AC-09.13: P02 File Inventory Reporter required slots and controls.
- [ ] AC-09.14: P03 Environment Inspector required slots and controls.
- [ ] AC-09.15: P04 Log Analyzer required slots and controls.
- [ ] AC-09.16: P05 Backup & Restore Utility required slots and controls.
- [ ] AC-09.17: P06 Local Application Runner, shell-only route and Junior Python Backend evidence.
- [ ] AC-09.18: P07 Cross-platform Health Check required slots and controls.
- [ ] AC-09.19: P08 Resilient Automation Pipeline required slots and controls.
- [ ] AC-09.20: Safety, isolation, independent oracles, negative controls, repeatability and cleanup.
- [ ] AC-09.21: Actual three-runner CI, required M07 matrix and prior gates preserved.
- [ ] AC-09.22: Exact-HEAD Codex and independent Final Pre-Merge Audit.
- [ ] AC-09.23: Explicitly authorized and verified squash.
- [ ] AC-09.24: Actual post-merge validation and official closure.

No formal acceptance or execution claimed in 09A. Prior lesson observations remain open for separate authorization. Preserve inventory: 36 quizzes, 12 challenges, 24 technical questions, eight projects, three mocks (30/45/60), 75 assessment records plus eight projects, 120 operations/14 categories.

## 09B · Project implementation evidence

09B candidate (T04–T07): 24 canonical project blobs materialized and re-read before the eight M07 planned-to-published transitions; 240 ordered localized sections, 2076 physical lines excluding trailing blank lines, 189 local-link occurrences resolved, 48 fenced fixture/code occurrences identical by locale group. Eight project rubrics contain nine explicit partial-credit anchors (20+15, 15+10, 10+10, 10+5, 5), score bands 80/60 and safety elimination. Fixed positive, negative and repeat evidence, explicit statuses and owned cleanup documented; P06 includes finite Bash/Zsh, CMD and PowerShell shell-only scripts and optional Python stdlib route for Junior Python Backend; P08 ordinary repeat avoids staging writes. These are learner implementation tasks with shell-specific operational guidance, not a claim that completed learner projects or all variants have run.

Project-specific structural validator reuses the existing controlled lesson parser with parameterized section names and diagnostic kind; lesson behavior retained by exact source transformation. Checks exact prerequisite row, tracked canonical local links, three visible evidence rows, ordered rubric anchors/points, score bands and cleanup; semantic evaluation remains manual. Two new curriculum test methods added (28 historical retained, 30 curriculum total; publication expectations M07, 198 localized contents, next planned M08; guide targets added to test inventory and raw UTF-8 reads preserve physical lines). Local isolated Python check of copied parser excerpt (11923 characters, FNV-1a d8f2aa22 compared to remote) with all three exact P01 blobs verified by Git SHA-1: six positive LF/CRLF checks and 66 negative mutations/absent guide checks passed. This is 72 targeted structural checks, not a full checkout/unit suite, CI, native M07 execution or security certification. Full repository gates and two new methods must run in 09C/09D. 156 methods per runner / 468 aggregate projected before further 09C additions, not executed counts. 174 prior lesson blobs intact; 66 published / 22 planned candidate, 58/30 main; 88 IDs, 264 paths, Standard, 0.2.0 unchanged. 40 planned required shell slots (8/12/20), eight documentary combinations and three supplemental P06 Python groups remain unexecuted and separately counted. AC-09.01–24 all pending formal adjudication. Historical limits, 27 findings and OBS-07.01/OBS-08.01 preserved. No harness/workflow/PR, merge or release in 09B.

## 09C · Native validation implementation

09C candidate (T08–T10): fixed scripts.m07_smoke harness and synthetic tests/test_m07_smoke.py added. Planned 40 required native shell slots (Ubuntu 8, macOS 12, Windows 20), 170 fixed native phase invocations (34/51/85) and six shell version probes (1/2/3); eight documentary combinations have no native credit. Three separately required supplemental P06 Python stdlib groups (three invocations per OS, nine aggregate, plus three Python version probes); shell-only P06 executes independently. All are planned, not verified runs. P01 create/repeat/conflict; P02 good/repeat/missing/extra/size; P03 good/repeat/missing with child allowlist, forbidden sentinel excluded and parent unchanged; P04 grammar/count and syntax/blank/semantic contrasts; P05 copy/repeat/corrupt/occupied with same-size binary contrast; P06 good/repeat/bad exact output/status 0/7 and reaped direct child; P07 native OS/version/cwd/tool/read and missing; P08 publish/repeat/syntax/duplicate/semantic/fail-absent/fail-prior/conflict. P08 stage bytes observed through native read, independent expected sum and exact final bytes; failure status 7 with prior result protected, no residue, ordinary repeat no stage write. Inherited Lab, trusted runtimes, bounded 10-second direct children, work snapshot and external sentinel; fixed private project subtree with explicit expected names/types, remembered identities, independent bytes and metadata checks. Unknown paths or unsafe replacements block automatic cleanup. Private single writer only, no hostile-code/concurrency sandbox; runtime caches and atime excluded, root metadata excluded only for intentional creation/removal; CMD checked absence not atomic. P07 Windows paths assumed ASCII/UTF-8 as in M06; no raw paths logged. Seven synthetic test methods added, 163 methods per runner / 489 aggregated projected (154 historical + 2 curriculum 09B + 7 M07), 57 steps projected. One locale group and one workflow step added, earlier checks untouched. No full local checkout or actual native/test execution in 09C: environment could not resolve GitHub; static source/tree checks only. Exact real three-runner logs, Codex and independent audit required in 09D; all AC-09.01–24 pending. Preserve all 198 curricular blobs and manifest, 27 historical findings, M04/M05 exceptions and OBS-07.01/OBS-08.01.

## RC09-02 · Controlled remediation

RC09-02 controlled remediation, RC09-01 7482480635: workflow 47819677348 attempt 1 failed all three runners at test_env_and_application_streams (TypeError: unsupported err keyword); 486/489 unit executions passed, 462 historical and six 09B curriculum PASS, 18/21 M07 PASS, 24/57 successful steps, three failed, 30 skipped, no dedicated native M07 evidence. Codex P1 4825288892, summary 7481930431, receipt 6221202360; finding remains pending independent validation. Exactly three calls in scripts/m07_smoke.py (original lines 724, 823, 895) use stderr instead of err; historical M05 helper, statuses, streams and oracles unchanged. Preserve seven existing M07 methods, add two independent synthetic regressions for P06 negative shell results across five labels/LF-CRLF conventions and Python supplement with mocked child results; no native credit. Local full checkout unavailable (GitHub DNS failure). Isolated local Python excerpt verification: six source excerpts checked against remote FNV-1a (2c5d4b1a, 44214a2b, 1758ee51, 9605960f, 7f3b43e6, a924f4cb), both new test methods PASS using stubbed laboratory/runtime infrastructure and synthetic child results; P03 eight positive/32 negative, P06 shell eight positive/40 negative, supplement one positive sequence/five negative sequences. Restoring err independently at each of three call sites reproduced TypeError. Not a complete repository test or native execution. Projected 165 methods per runner / 495 aggregate (462 historical, six 09B, 27 M07), 57 CI steps; unchanged 40 slots, 170 native calls, six shell probes, eight documentary combinations, three Python groups/nine calls/three probes. All 24 criteria pending; require full CI and exact-HEAD Codex before adjudication; no thread resolution, merge or release.

## RC09-03 · Controlled CMD inventory remediation

RC09-02 adjudication 7484230442: exact HEAD 8b644f799c21c606a7dd2345e1df345bbff355c0, workflow 47824675675 attempt 1 FAILURE despite 495/495 unit executions, 55/57 successful steps, 39/40 M07 slots (8/12/19), 169/170 native invocations (34/51/84), six shell probes and all three separate Python supplemental groups/nine calls/three probes. M00–M06 passed; eight documentary combinations earn no native credit. Exact-HEAD Codex completed without findings (7481930431/7482670799); CR-09.01/CI-09.01 scoped technical closure supported by all P03/P06 and Python negative paths and unit evidence. CI-09.02 OPEN: CMD P02 extra returned 0 instead of 2; size not reached. Independent oracle blocked the false success. Exact internal CMD mechanism not isolated: original validation mixed child DIR parsing, nested FOR/IF and in-loop EXIT /B. Fixed harness now enumerates the guarded ordinary ASCII fixture directly with FOR wildcard, observes name/size using native modifiers, counts every entry and accumulates an invalid flag; only after iteration rejects invalid names/sizes or count with exit 2. Sorted report still comes from native DIR /B /A-D /ON and observed size, never expected rows; learner curriculum unchanged. No general hidden-file or hostile-concurrency guarantee; existing independent preflight, snapshots, output oracle and cleanup intact. One new synthetic method covers all five P02 phases, LF/CRLF, correct results and false success/wrong report/status/stream rejection; no native credit. Existing five dedicated CMD phases are the native regression, including extra and size. 166 unit methods per runner / 498 aggregate projected, 40 required slots, 170 native invocations, six shell probes, eight documentary combinations, three Python groups/nine calls/three probes, 57 steps unchanged. No complete local checkout (DNS) or native CMD available; static source verification only before publishing. Require new exact-HEAD CI and Codex; all AC-09.01–24 pending. No audit, merge, draft transition or release authorized.

## Reference solutions

After Sprint 09, seven projects received a `solution/` folder: one page per locale plus `solution.sh`, `solution.cmd` and `solution.ps1`. P06 already shows its scripts in the project page. `tests/test_project_solutions.py` runs the published files, separately from the fixed M07 cases above, and gives them no native slot credit. The PowerShell version of P07 is only for Windows. Zsh runs only where it is installed, and macOS is not verified.
