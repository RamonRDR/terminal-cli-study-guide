# Sprint 07 · Shell Scripting & Automation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: approved Sprint 07A, documentation only. 07B–07E require separate approval. No implementation or native M05 evidence yet.

## Scope and baseline

Main `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · Tree `a8639a31b0054a44041f83edc32489161844f8d4` · Manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c` · [RC06-16](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

Preserve 10 modules, 88 IDs, 264 reserved paths, 117 existing lesson blobs, 39 published / 49 planned entries, Standard and contract 0.2.0. M05 has 10 existing intermediate lessons (recommended mid-level), prerequisites M02/M03/M04. Deliver 30 localized files and 300 ordered sections only in 07B; target 49 published / 39 planned and 147 localized lesson files. No new IDs, changed prerequisites, assessments, projects, release, site integration or infrastructure.

[Manifest](../../../curriculum/manifest.json) · [Roadmap](../../roadmap.md) · [Contract 0.2.0](../project-foundation/contracts/README.md) · [Constitution](../project-foundation/constitution.md) · [M04](../processes-permissions/README.md).

## Canonical curriculum

| ID | Title | Objective | Prerequisites |
|---|---|---|---|
| `m05.script-basics` | Script structure | Recognize script entry points and interpreter requirements | `m02.encoding`, `m03.environment-diagnostics`, `m04.troubleshooting` |
| `m05.script-arguments` | Arguments and input | Validate script arguments and handle missing inputs | `m05.script-basics` |
| `m05.conditions` | Conditionals | Express decisions with explicit conditions and status checks | `m05.script-arguments` |
| `m05.loops` | Loops and iteration | Iterate over disposable records with predictable behavior | `m05.conditions` |
| `m05.functions` | Functions and reuse | Organize reusable logic with explicit inputs and results | `m05.loops` |
| `m05.error-handling` | Error handling | Handle failures without masking exit status | `m05.functions` |
| `m05.logging` | Logging and observability | Record useful diagnostic events without sensitive data | `m05.error-handling` |
| `m05.idempotency` | Idempotency and dry runs | Design repeatable operations and preview effects | `m05.logging` |
| `m05.scheduling` | Scheduling concepts | Compare scheduling models without installing persistent jobs | `m05.idempotency` |
| `m05.portable-automation` | Portable automation | Separate logical intent from shell-specific implementation and test assumptions | `m05.scheduling` |

## Representative coverage

Five fixed functional scenarios per environment: Linux Bash, macOS Bash, macOS Zsh, Windows CMD, Windows PowerShell 5.1, PowerShell 7. Total 30 planned native scenario slots: Ubuntu 5, macOS 10, Windows 15. All 30 required under this approved plan; a scenario may have several bounded positive/negative invocations, not separate curricular slots. Report actual executions, evidence and failures separately. Do not multiply native counts by language or synthetic tests. Missing runtime, unsafe cleanup or failed required oracle blocks the gate. Any material scope exception needs explicit approval and documentation, never a silent skip or substitute.

- S1 · Structure and arguments (script-basics, script-arguments): explicit trusted interpreter and fixed script; valid argument produces expected result, missing required argument fails with expected nonzero exit and bounded message.
- S2 · Control flow (conditions, loops, functions): finite disposable records; explicit condition, bounded iteration and reusable function or CMD subroutine produce the exact expected result, including a contrasting branch.
- S3 · Errors and logs (error-handling, logging): a deliberate benign failure remains nonzero; fixed event/category records expose no secret, raw environment, private path or identifier. Demonstrate normal success separately; distinguish native exit code from cmdlet failure.
- S4 · Idempotency and dry run (idempotency): private fixture, dry run leaves state unchanged; first real operation creates or updates only the approved fixture, second produces the same intended state with no extra mutation. Check bytes/inventory and cleanup; reject unexpected targets.
- S5 · Portability (portable-automation): same small logical task and expected result in shell-specific implementations, including a fixed argument containing spaces and explicit quoting/encoding/status assumptions; no universal syntax or alias equivalence.

Scheduling (m05.scheduling) is documentary only: compare cron, launchd and Windows Task Scheduler concepts, timing, environment, logging, overlap and failure handling with fictional schedules. No scheduler commands executed, persistent jobs, background services or credential storage; no native certification.

## Safety and execution limits

Use standard-library Python only for maintainer QA, fixed scripts/argv and verified trusted interpreters, bounded time/output, explicit exit codes and expected output/fixture state. Reuse existing suitable controls, use new private disposable directories, fixed filenames and fake inputs; no arbitrary shell strings or eval, Markdown extraction/execution, external network, real secrets, elevation, execution-policy changes, system configuration or broad deletion. Verify regular owned fixture and containment; reject links/reparse points, unexpected entries or replacement before mutation; cleanup only known owned artifacts, fail closed on uncertain state. Avoid a new process supervisor or diagnostic framework unless material risk/evidence requires separately approved scope. CMD subroutine, POSIX function and PowerShell function are distinct mechanisms; no unsupported compatibility claims. Teach local prerequisites and safe alternatives; Git Bash/WSL/emulators are not certified.

## Implementation plan and tasks

- 07A / T01–T03: verify baseline and governance, consolidate Sprint 06 closure across three languages, record this specification, plan, tasks and criteria. Documentation only; no lesson, manifest, test, script or workflow edits.
- 07B / T04–T06: after approval, write 10 EN lessons then equivalent PT-BR/ES, 30 files with 10 ordered nonempty sections each; verify local links, canonical titles/objectives, examples and safety. Only after all files exist, transition exactly the ten M05 records to published; adapt existing documentation expectations only as separately authorized.
- 07C / T07–T09: after approval, implement five fixed scenarios in each of six environments and minimal discriminating unit regressions, including negative input, failure status, no mutation and cleanup guards. Preserve earlier gates; add one M05 CI step and curriculum/locale regression as needed. No artificial unit or subprocess quota; record actual counts. Open a draft candidate PR only within authorized scope.
- 07D / T10–T12: read real logs of all three runners, verify exact HEAD and tree, Codex Review, correct material findings only with approval, separate Final Pre-Merge Audit of AC-07.01–22. Stop speculative diagnostic loops; reconsider material coverage changes only by explicit authorization.
- 07E / T13–T14: separately authorize squash with expected HEAD after audit; validate actual main tree, single parent, signature, branch deletion, ruleset and post-merge CI; record closure 24/24 only after evidence.

## Acceptance criteria

- [ ] AC-07.01 · Sprint 06 closure consolidated with actual evidence
- [ ] AC-07.02 · Exact baseline and governance preserved
- [ ] AC-07.03 · Approved trilingual specification, plan and tasks
- [ ] AC-07.04 · Ten existing canonical M05 IDs preserved
- [ ] AC-07.05 · 30 localized lesson files present
- [ ] AC-07.06 · 117 previous lesson blobs identical
- [ ] AC-07.07 · EN/PT-BR/ES structural and material semantic parity
- [ ] AC-07.08 · Canonical titles, objectives, order and prerequisites
- [ ] AC-07.09 · 264 reserved paths preserved
- [ ] AC-07.10 · Standard inventory unchanged
- [ ] AC-07.11 · Contract 0.2.0 unchanged
- [ ] AC-07.12 · 49 published / 39 planned only after materialization
- [ ] AC-07.13 · Script structure and arguments demonstrated by S1
- [ ] AC-07.14 · Conditionals, finite loops and reuse demonstrated by S2
- [ ] AC-07.15 · Failure status preserved by S3
- [ ] AC-07.16 · Sanitized logs demonstrated by S3
- [ ] AC-07.17 · Idempotency and no-mutation dry run demonstrated by S4
- [ ] AC-07.18 · Scheduling documentary only, no persistent tasks
- [ ] AC-07.19 · Shell-specific portable intent demonstrated by S5
- [ ] AC-07.20 · Safety, strict representative oracles, cleanup and negative regressions
- [ ] AC-07.21 · Real CI on three runners, 30 required native scenarios and prior regressions
- [ ] AC-07.22 · Codex exact HEAD and independent final audit
- [ ] AC-07.23 · Explicitly authorized squash
- [ ] AC-07.24 · Actual post-merge validation and official closure

## Evidence and governance

All criteria are pending until adjudicated at their appropriate gates. Record the actual shell version, fixed scenario and status/expected result; distinguish source review, synthetic methods and actual native execution. Keep the 142 historical unit methods per runner and prior native gates; do not claim future counts as achieved. Ruleset 28407104, strict required checks, linear history, no bypass, no direct main push, squash only, thread resolution, no auto-merge. Conventional Commits in English. No release or next sprint without separate approval.

## Sprint 07B–07C candidate (RC07-01; supersedes the 07A pending implementation status)

07B materialized 30 localized M05 files with 300 ordered sections, 294 local link occurrences and 81 fenced-code occurrences; the 117 earlier lesson blobs remained identical. Only ten M05 manifest statuses changed to published (49 published / 39 planned, 147 lesson files); three existing curriculum expectations were adjusted without adding methods. 07C adds one fixed M05 harness, six synthetic regression methods, the M05 locale group and one workflow step. No lesson, manifest, M00–M04 harness or prior test method change in 07C. Use the existing M04 trusted runtime resolution, private laboratory, exact fixture checks and bounded direct-child execution; no new process supervisor. Materialize fixed ASCII scripts (CMD CRLF, POSIX LF, PowerShell script file; no policy override); fixed input domain only, no Markdown execution. S1 valid/missing, S2 finite records with contrasting branch and function/subroutine, S3 success/failure exact separate streams and explicit native-versus-terminating-error distinction on PowerShell, S4 real owned result.txt create-if-absent, dry-run and repeat checks (bytes, identity, inventory, size and write metadata; atime and runtime cache excluded), S5 fixed quoted argument and missing input. S4 rejects unknown/conflicting target before launch; POSIX noclobber and PowerShell CreateNew add protections, CMD relies on checked absence and fresh private single-writer laboratory, not atomic against concurrent hostile changes. The fixture uses ready plus LF (CMD CRLF); this is a representative native fixture, not execution of the lesson's manual example. Runtime version probes separate from principal counts; scheduling remains documentary only. Expected from source: 30 required scenario slots (5/10/15), 68 scenario invocations (11/22/35) plus six version probes, 148 unit methods per runner / 444 aggregate (142 historical plus six M05 per runner), 51 workflow steps. Counts are planned, not PASS evidence. No local or native test execution claimed at this stage. Required runtime, stream, fixture, cleanup or other failure blocks the gate. No coverage exception or policy change. Prior findings remain closed under the preserved baseline and subject to real regression gates. Draft PR, exact HEAD CI/Codex and independent audit required before any separately authorized squash.
