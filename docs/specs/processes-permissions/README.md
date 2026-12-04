# Sprint 06 · Processes, Permissions & Troubleshooting

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Current approved coverage (RC06-11; supersedes historical targets)

The user explicitly revised educational coverage: 108 planned slots, 54 groups, six native environments; 106 mandatory native cases and exactly two non-executed legacy instructional slots, Windows PowerShell 5.1 jobs B and stop-process B. Read those examples without executing on 5.1; native job practice remains on PowerShell 7. No native PASS, synthetic substitute or fallback for either slot. Linux 18 required, macOS 36, Windows 52 plus two illustrative (CMD 18, PS5.1 16, PS7 18). With all required cases passing, 52 groups have two native passes and two groups have one native pass plus one illustrative slot, not full native certification. Any required failure, unavailable runtime or unsafe cleanup blocks the gate. Earlier 108-native targets below are historical, not current requirements. CI-06.03 is an explicitly accepted scope exception, not a repaired PowerShell defect; cause remains unproved. RC06-10 workflow 47321314542: 420/420 unit executions, 96 M04, 93 M03; 106/108 native cases passed, only the two legacy cases failed. CR-06.01 regression passed on all runners and exact HEAD d6a2e90 Codex found no new issues (receipt 7409563981). Historical comparison stays retired; safety regressions retained. Two new synthetic methods check exact scope, zero launch, required failure and unavailable runtime; expected 142 per runner / 426 total, 102 M04, 93 M03. All 117 lessons retained, only six localized lesson notices added; no command, safety or governance relaxation. Final audit and merge separate.

## Scope and baseline

Sprint 05 closed on 2026-12-03, 24/24 accepted. FMA-01–15, CR-01–06, CI-04.01–04 and CI-05.01–02 closed (27); operational macOS HOLD superseded by successful retry. PR #6 squash, valid signature, single parent, approved tree unchanged, feature branch deleted, Ruleset 28407104 unchanged. 30 published / 58 planned, 90 lesson files, 88 IDs, 264 paths, Standard and 0.2.0 unchanged.

Main `0647296e67c624315d83456fb3a124a9c1692f1d` · Tree `97e6befb2a40659ac5770e6caaf0f4c3d316ffb7` · Parent `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Manifest `896e76f6c292c2a98c6c67f396083299d8e60aec`.

[Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380125111) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7358360576) · [Gates](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7332262994) · [Reaudit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7353476011) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7360516984) · [Retry](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7380042839) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46967226174/attempts/2).

Sprint 06A approved scope only: nine existing M04 lesson IDs, 27 future localized files, 270 sections, 54 groups/108 principal cases across six native environments. Target 39 published / 49 planned after publication, not current state. Preserve 90 prior lesson blobs, manifest, contract 0.2.0 and Standard. 18 new M04 unit methods plus one curriculum method provisionally yield 126 per runner / 378 aggregate; actual counts subject to implementation and review. 06B lessons, 06C harness/tests and candidate PR, 06D CI/Codex/independent audit, 06E separately authorized squash and post-merge closure remain pending.

Normative references: AGENTS, constitution, specification, contract 0.2.0, ADRs 0003/0004/0007/0008/0009 and roadmap. Learning Hub Architecture v1.17, Curriculum v1.1, Checklist v1.3, README v1.16 and Brand Book v1.13 consulted; no private Drive URLs in repository. Standard inventory unchanged: 36 quizzes 12/12/12, 12 challenges 4/4/4, 24 technical questions 8/8/8, 8 projects 3/3/2, 3 mocks 1/1/1 of 30/45/60 min, 75 assessment records plus 8 projects, 120 reference operations/14 categories. 10 modules, 88 IDs, 264 reserved paths. M04 depends on M01 and M03; all entries foundational/Junior. Exact manifest is authoritative.

[Manifest](../../../curriculum/manifest.json) · [Constitution](../project-foundation/constitution.md) · [Contract](../project-foundation/contracts/README.md) · [Roadmap](../../roadmap.md) · [M03](../environment-configuration/README.md).

## Canonical lessons and planned cases

### m04.processes · Process inspection

Identify processes and their identifiers

Prerequisites: `m01.metadata-links`, `m03.environment-diagnostics`. Reserved paths: `modules/m04/processes/README.md`, `modules/m04/processes/README.pt-BR.md`, `modules/m04/processes/README.es.md`.

A: inspect only an owned live worker, exact expected PID and identity; B: independently inspect a second owned worker and distinguish parent/child or independent relationship with bounded lifetime. POSIX ps with GNU/BSD-specific fields; CMD tasklist with fixed PID filter and structured parsing; PowerShell Get-Process by verified Id.

### m04.jobs · Foreground and background jobs

Distinguish shell jobs from OS processes

Prerequisites: `m04.processes`. Reserved paths: `modules/m04/jobs/README.md`, `modules/m04/jobs/README.pt-BR.md`, `modules/m04/jobs/README.es.md`.

A: bounded foreground completion; B: own background task completion with ready/done handshake and wait. Bash/Zsh background and wait; CMD start /wait versus a bounded separate worker (no claim of CMD jobs table); PowerShell Start-Job/Wait-Job/Receive-Job with Remove-Job and verified cleanup. Interactive fg/bg illustrative only.

### m04.stop-process · Stopping disposable processes

Stop only a process created for practice and verify termination

Prerequisites: `m04.jobs`. Reserved paths: `modules/m04/stop-process/README.md`, `modules/m04/stop-process/README.pt-BR.md`, `modules/m04/stop-process/README.es.md`.

A: cooperative completion and verified exit; B: controlled stop of an owned live worker, validate identity immediately before effect and prove completion/reap. POSIX TERM only to own child; Windows CMD taskkill by exact verified PID, PowerShell Stop-Process or Stop-Job for owned object. No force, recursive tree or arbitrary PID example by default; unsafe/unsupported path fails closed.

### m04.permissions · Permissions and access

Compare Unix permissions and Windows access concepts

Prerequisites: `m04.stop-process`. Reserved paths: `modules/m04/permissions/README.md`, `modules/m04/permissions/README.pt-BR.md`, `modules/m04/permissions/README.es.md`.

A: inspect disposable regular file and exact expected mode/attribute/ACL properties; B: POSIX reversible owner permission change, verify original and restored mode, Windows reversible read-only attribute on own fixture with ACL read-only inspection. No Windows ACL edits, no ownership changes. GNU/BSD metadata syntax separate. Attributes are not ACLs; metadata is not effective access proof.

### m04.identity · Identity and least privilege

Inspect identity without requiring administrative elevation

Prerequisites: `m04.permissions`. Reserved paths: `modules/m04/identity/README.md`, `modules/m04/identity/README.pt-BR.md`, `modules/m04/identity/README.es.md`.

A: verify current process identity properties against privately obtained expected identity; B: verify non-elevated/least-privilege policy or report actual elevated context without pretending otherwise. POSIX id/whoami; CMD whoami; PowerShell Windows identity inspection. No raw user, SID or group output; no impersonation.

### m04.system-info · System and resource information

Inspect OS, disk and resource indicators read-only

Prerequisites: `m04.identity`. Reserved paths: `modules/m04/system-info/README.md`, `modules/m04/system-info/README.pt-BR.md`, `modules/m04/system-info/README.es.md`.

A: inspect OS family/architecture, compare bounded semantic fields with host oracle; B: verify own file size and read-only disk capacity relationship, no fixed free-space value. POSIX uname/df/du; CMD ver/dir (systeminfo illustrative only); PowerShell Get-PSDrive or verified read-only OS query. No host inventory dumps.

### m04.network-diagnostics · Basic network diagnostics

Interpret local network indicators without changing settings

Prerequisites: `m04.system-info`. Reserved paths: `modules/m04/network-diagnostics/README.md`, `modules/m04/network-diagnostics/README.pt-BR.md`, `modules/m04/network-diagnostics/README.es.md`.

A: parse fixed fictional network/interface records with known loopback distinction; B: bounded own loopback endpoint and verified local port/connection state when native interface is feasible, otherwise explicit approved offline variant and no live claim. Linux ip/ss; macOS ifconfig/netstat; CMD ipconfig/netstat; PowerShell Get-NetIPAddress/Get-NetTCPConnection where available. Filter in memory, no external targets, DNS, scans or settings changes.

### m04.error-diagnostics · Error diagnostics

Classify command-not-found, access and path errors

Prerequisites: `m04.network-diagnostics`. Reserved paths: `modules/m04/error-diagnostics/README.md`, `modules/m04/error-diagnostics/README.pt-BR.md`, `modules/m04/error-diagnostics/README.es.md`.

A: fixed absent command and missing path controls with explicit status/error classification; B: controlled access-denied observation if deterministic without elevation or ACL change, else separately labeled fictional access error and native contrast; compare status/category not localized messages. POSIX status/stderr, CMD immediate errorlevel, PS nonterminating vs terminating and native exit code. Never claim synthetic denial proves OS denial.

### m04.troubleshooting · Troubleshooting workflow

Use a reproducible hypothesis, evidence and verification sequence

Prerequisites: `m04.error-diagnostics`. Reserved paths: `modules/m04/troubleshooting/README.md`, `modules/m04/troubleshooting/README.pt-BR.md`, `modules/m04/troubleshooting/README.es.md`.

A: reproduce fixed missing-path or wrong-resolution symptom, correct only disposable fixture/path, recheck exact marker; B: independent fixed access/exit diagnostic contrast, minimal correction and verified outcome. Record hypothesis, evidence, cause, correction and verification; no machine-wide changes.

## Coverage and evidence

Six native environments planned: Linux Bash 9 groups/18 principal cases; Windows CMD, Windows PowerShell 5.1 and PowerShell 7 27/54; macOS Bash and Zsh 18/36. Total 54/108, two independent cases per lesson per environment. Each principal case is a fixed shell execution with explicit oracle; auxiliary launches, nested children, sockets, synthetic negatives and interactive examples counted separately. Offline fixture interpretation executed in a real shell is not real network observation. Record OS/version/resolved executable, GNU/BSD differences, exact commands, status and sanitized results. Git Bash, WSL, Windows Terminal, VS Code terminal and interactive job control remain unverified; emulators are not shells. No mandatory elevated privileges, external service or Python/Git for learners. All metrics M04 planned, not achieved.

## Risk controls and isolation

Use a fresh temporary root per independent case, verified regular directories and fixed names, exclusive fixture creation, explicit minimal environment and verified absolute shell/system executable. Reuse M03 principles, not its mutable state; no arbitrary Markdown execution, downloaded scripts, inherited secrets, real profiles/history, external services, elevation or mandatory Python/Git for learners. Inspect every component with lstat before access/descent and after execution; reject symlinks, junctions, reparse points, nonregular objects, unexpected inventory, multiple hard links, wrong bytes and replacement. Pre/post checks are not an atomic sandbox against concurrent adversaries.

Process supervisor: create only finite, non-daemon workers from fixed commands; retain Popen/direct-child relationship or native stable process/job handle, expected creation identity and private ready/nonce handshake. Never accept a learner-supplied PID, process-name search, wildcard, system PID, arbitrary group or recursive tree. For POSIX direct child keep unreaped ownership until completed; distinguish exited/zombie and wait/reap, use creation identity where available; no claim that a standalone PID check eliminates PID-reuse race. Windows validate handle/creation identity and liveness before any PID-targeted operation; if identity cannot be bound safely to the action, do not issue a PID-targeted stop. Prefer cooperative exit, then controlled termination only of the still-owned child/handle, bounded wait and cleanup in finally; no blind escalation, no broad kill, no retries on a changed identity. Track each nested worker/job, ensure no remaining live owned child, close handles and release sockets. Unexpected or unconfirmable cleanup is failure, not PASS. Use bounded output capture and deadlines shorter than CI job timeout; workers self-expire even if supervisor fails. Interactive teaching must use an explicitly disposable session, a dedicated finite child and verified ownership; if safety conditions unavailable, read fictional transcript instead, never substitute real processes.

Permissions: fixed disposable regular files only; check link count and identity before and after changes, use descriptor-based metadata verification/mutation when available and reject unsafe replacement. Store exact initial mode/attribute, test reversible owner-only POSIX mode or Windows read-only attribute, restore before deleting; no recursive chmod, ACL edits, ownership/account changes, system paths or admin. ACL and effective access differ; no assertion of access denial for privileged account or Windows attribute alone. Reject unsafe target before effect; use same-content hardlink and external sentinel in disposable outer root to prove no external mutation. No guarantee against concurrent adversarial swaps.

Network: offline fictional records and, when supported, bind only numeric 127.0.0.1 or ::1 (no wildcard), OS-assigned ephemeral port, owned endpoint, bounded connection and exact payload; verify bound address and close both sides in finally. No external DNS, hostname probing, scan, public ping, firewall or adapter changes. Read-only diagnostics may expose host details: filter before emitting, no full dumps, real names/SIDs/IPs/PIDs/paths/process arguments, credential material or raw unexpected stderr. Log fixed labels, booleans, counts, durations and sanitized categories only. Fail closed on unsafe/unsupported required native case; optional illustrative and synthetic cases explicitly labeled, no silent substitution or skip counted as native PASS. Any material coverage exception requires approval before acceptance.

## Oracles and regression plan

For fictional output, require exact ASCII records, consistent LF/CRLF as applicable, final newline, expected status and stderr (empty unless an explicitly specified controlled error); no trimming or broad normalization. For variable fields parse only expected bounded schema, reject extra/missing/duplicate records and unknown types, compare private expected PID/creation identity, mode/attribute, size or socket tuple and semantic relations (capacity nonnegative, available not exceeding capacity), emit only sanitized verdicts. For intended errors verify discriminating category, exact known fixed exit status where portable, otherwise documented platform-specific status and structured type, plus unchanged sentinel and successful contrast. Verify before/after lifecycle and restoration even on failed invocation. START/VERIFIED with exact label/case, status and elapsed time; no VERIFIED until oracle and cleanup both pass. Distinguish real observed process, fixture interpretation, simulated negative, unit-method execution and nested subprocess count.

Provisional 18 new M04 unit methods: (1) fixed cases/transport allowlist, (2) root/inventory/bytes, (3) symlink/junction/reparse, (4) hardlink/sentinel, (5) pre/post replacement, (6) ownership/identity mismatch and PID reuse simulation, (7) reject nonowned target before call, (8) cooperative completion, (9) bounded termination and reap, (10) failure/timeout cleanup, (11) job/child cleanup, (12) mode/attribute restoration, (13) ACL read-only and access distinction, (14) identity/system field oracle, (15) loopback-only endpoint and socket cleanup, (16) error discrimination, (17) exact streams/shape/redaction, (18) documentary preconditions and command parity. Include positive and negative cases in each relevant method, actual native assertions separated from synthetic mocks; mock forbidden calls and assert zero invocations; external sentinel unchanged on success/failure. Add one curriculum method with 27 positive documents, navigation/section/objective/path mutations and prerequisite rejection; preserve historical planned-path collision test by targeting next still-planned module in 06B/C, not deleting the control. Do not lower old oracle. Counts provisional; reconcile source, actual logs, applicability and subcases before gates.

Post-merge: 321 unit-method executions (107 per runner; 31 M03 each, 93 aggregate), 45/45 steps, 42 M03 groups/84 commands/6 nested children, 4 PowerShell startup probes, 88 START/VERIFIED pairs; 12 FMA-14 acceptance cases/12 children, 6 CMD components/4 children, 11 batch fixtures, 4 historical observations (legacy inherited 1/2, prior-inline inherited 1/3, reset 2/2 and 3/3), 12 FMA-15 lookup orders, 16 documentary Bash subprocesses, 72 CR-05 byte and 72 structural subcases, 15 positive/90 negative marker classifications and 3 redaction controls. Five runtime methods per runner. 202 blobs, 182 Markdown, 90 lessons, 21 M03 documents/210 sections/183 local links, 69 earlier lesson blobs preserved. Prior regressions: six original smokes, 17 M00, 48 M01, 42 M02 groups/193 commands (133 original commands retained), 30 real semantic rejects, 18 native hardlink scenarios/36 additional writes, 9 native CMD quote controls, 90 GNU/BSD controls, 87 CMD constructions, 18 transport rejects, 75 synthetic semantic rejects, 3 source alias controls.

Workflow 46967226174 attempt 1: Ubuntu 143771484134 and Windows 143771484509 passed; macOS 143771484178 cancelled without steps, log 404 BlobNotFound. Attempt 2: Ubuntu 144288946220 and Windows 144289020618 retained byte-identical normalized logs (672/942 lines), new macOS 144288943472 passed (807 lines), all exact main. Count each runner once. Cancellation cause and exact historical CMD parsing mechanism unproven. Child counts derive from fixed source and parent records; synthetic subcases from source and passed aggregate methods, not independent process traces. No fresh universal security or compatibility claim. Historical candidate sections below/above describe their own stages, not current open findings.

## Implementation plan and tasks

06A: approved documentation only, branch feat/processes-permissions from exact baseline; consolidate Sprint 05 and prepare this specification, plan, tasks and acceptance matrix. No M04 lesson, manifest, code, workflow or governance change. 06B: separate approval, materialize exact 27 reserved lesson paths, all ten localized sections, locale row and within-module navigation; preserve titles/objectives/prerequisites exactly, add M04 access from guide READMEs only after materialization; publish nine entries atomically with matching lesson files and adapt publication-specific tests at the appropriate authorized stage. 06C: separate approval, implement scripts/m04_smoke.py and tests/test_m04_smoke.py with Python stdlib, add curriculum regression, add exactly one fixed M04 step to existing quality.yml preserving check names, job timeouts, actions pins, permissions and all previous steps. If required, add M04 locale triple to bootstrap required_groups with tests, keeping checks unchanged; reconcile scope before edit. Candidate PR title feat: publish M04 processes and permissions. Inspect diff, parent/tree/author, run available tests and report limits; PR only after authorized implementation, no merge. 06D: actual CI 3/3, 16 steps per runner / 48 aggregate planned, exact synthetic merge and HEAD checks, Codex exact HEAD, resolve findings, separate independent audit 22/22 pre-merge; no merge on a green signal alone. 06E: explicit authorized squash with expected HEAD; verify commit/tree/single parent/signature/branch deletion/protection, real main CI, preserve all evidence, 24/24 closure. Stop on drift, unsafe cases or unexpected failures; fixes on authorized branch only. Rollback before merge means no promotion; after merge any revert is separate reviewed PR, never reset main. No release, tag, consumer/registry, other guide, web, identity or infrastructure changes.

- [ ] 06A document scope, verify baseline and record commit/tree; no implementation.
- [ ] 06B materialize lessons and verify parity, links and exact nine status transitions.
- [ ] 06C implement fixed cases, positive/negative tests, CI step and candidate PR.
- [ ] 06D inspect actual logs, Codex and independent audit, remediate with approval.
- [ ] 06E explicit squash and verify main, closure 24/24.

## Acceptance criteria

All criteria pending formal evidence; 01–22 pre-merge, 23–24 lifecycle only.

- [x] AC-06.01 · Exact Sprint 05 closure and baseline
- [x] AC-06.02 · Governance unchanged
- [x] AC-06.03 · Trilingual specification, plan and tasks
- [x] AC-06.04 · Nine existing M04 lesson IDs
- [x] AC-06.05 · 27 localized lesson files
- [x] AC-06.06 · 90 prior lesson blobs preserved
- [x] AC-06.07 · Structural and material semantic parity
- [x] AC-06.08 · Canonical titles, objectives, order and dependencies
- [x] AC-06.09 · 264 paths unchanged
- [x] AC-06.10 · Standard inventory unchanged
- [x] AC-06.11 · Contract 0.2.0 unchanged
- [x] AC-06.12 · 39 published / 49 planned only after materialization
- [x] AC-06.13 · Process inspection and identity
- [x] AC-06.14 · Jobs and safe termination
- [x] AC-06.15 · Permissions, attributes and ACLs
- [x] AC-06.16 · Identity and least privilege
- [x] AC-06.17 · System information and local network diagnosis
- [x] AC-06.18 · Error classification and status
- [x] AC-06.19 · Reproducible troubleshooting
- [x] AC-06.20 · Isolation, strict oracles, cleanup and safety regressions
- [x] AC-06.21 · Actual three-runner CI and previous regressions
- [x] AC-06.22 · Codex exact HEAD and independent final audit
- [x] AC-06.23 · Explicit authorized squash
- [x] AC-06.24 · Post-merge validation and closure

## 06C candidate / explicit HOLD M04-01

Implemented the fixed harness, 18 additional M04 methods and one curriculum method, one workflow step, and the bootstrap locale group. Planned totals remain 54 groups/108 principal slots, 126 methods per runner/378 aggregate, 48 steps. CMD stop-process B is deliberately HOLD: taskkill takes a PID and this implementation cannot bind that operation to the retained handle; no taskkill invocation, no synthetic PASS. Proposed separately approved alternative: use the retained owned Windows process handle to terminate and wait, explicitly label it supervised native Windows evidence rather than taskkill evidence; retain taskkill as non-executable illustration. PowerShell uses an owned job object, POSIX TERM uses an unreaped direct child with identity/ready checks. CMD background uses a directly owned native CMD batch child with private stdout readiness and stdin completion pipes; EOF releases the child if its supervisor exits, and the live supervisor enforces deadlines, completion and cleanup. No independent self-expiry while a hung supervisor retains the input pipe is claimed. CMD cooperative stop uses a separately supervised finite worker and native shell marker. Neither is POSIX job control. HOLD M04-02: CMD OS version observation does not establish architecture; propose explicitly accepting the native version-only case, or a separately approved independent native architecture probe. PowerShell jobs retain the exact job object and a live host process handle obtained from the new job's ready record; verify job removal and host exit. On abnormal outer timeout no independent nested host exit evidence is claimed; fail closed. Network A is explicitly fictional with native shell read; B requires actual owned listener observation and loopback exchange. Access-denial B on non-elevated POSIX uses an owned descriptor, exact mode 0200, same identity, exact bytes through pread, independent PermissionError and native cat failure, then exact restoration and a positive native read. If read is not denied, HOLD M04-03. Windows and elevated POSIX retain the explicit conditional fictional denial with positive native read; no ACL changes or native denial claim. Native operations log sanitized status separately. Any material coverage change, including these narrower variants, must receive explicit acceptance before final gates. The harness exits nonzero on HOLD or unverified required case. No results claimed before CI; no merge authorized. PowerShell job readiness carries PID and creation identity; compare both before accepting the retained host handle. PowerShell listener observation uses Windows netstat in that shell, not Get-NetTCPConnection certification. Separate supervisor readiness/reap and loopback cleanup markers do not inflate principal counts.

## RC06-01 / authorized M04-01 and M04-02 resolution candidate

Historical workflow 47226309013 attempt 1 on HEAD 8df74d458272d0ea0066c8b78d22562195ac3bf9 and synthetic 603e93859856abf8cf5f4734d2e1081496478ed8: 378 unit-method executions (126 per runner; 54 M04 and 93 M03 aggregate), all passed; Ubuntu job 144681426888 (809 log lines) 9 groups/18 cases PASS, macOS 144681426368 (1003 lines) 18/36 PASS, Windows 144681426825 (1229 lines) 17/39, overall 44/54 groups and 93/108 cases, 15 failures/HOLD. CMD M04-01 and M04-02 were the two deliberate HOLDs. PowerShell 5.1 passed 5/18 cases, PowerShell 7 passed 18/18. New diagnostic findings, not fixed in this authorized scope: CI-06.01 eight exact-record rejections (processes A/B, jobs A, permissions A/B, error-diagnostics A, troubleshooting A/B); CI-06.02 three native stream/status rejections (system-info B, network-diagnostics A, error-diagnostics B); CI-06.03 two work-inventory rejections (jobs B and stop-process B, native status 1). In CI-06.01/02 the logged operation status was zero. These are observed categories, not proven encoding, startup, inventory filename or job failure root causes. Preserve strict oracles and do not alter PowerShell commands here. See [attempt 1](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47226309013/attempts/1).

Approved alternative M04-01: inspect the owned disposable worker using CMD tasklist, then use the original CPython Popen/CreateProcess handle, retained at launch. Check private nonce, PID, creation FILETIME and native unsignaled state; use TerminateProcess on that same handle with fixed exit 73 (no PID lookup/reopen, no taskkill). Require bounded wait, signaled state, same creation identity and exact exit code 73; close the retained handle only after confirmed exit, verify closure and fixture cleanup. Failed request, changed identity, wrong exit or timeout is failure, not acceptance. The unit regressions separate synthetic identity/timeout controls from actual Windows execution. This is supervised Windows native termination and native CMD inspection, not native taskkill certification; taskkill remains a non-executable illustration in unchanged lessons.

Approved alternative M04-02: retain native CMD ver oracle unchanged; query the native architecture independently with stdlib ctypes GetNativeSystemInfo and IsWow64Process2 on the current maintenance process. Check recognized architecture codes and agreement, no environment or Python pointer-width inference. Unknown codes, unavailable API, or disagreement (including possible emulation differences) fail closed. This is supervised Windows architecture evidence, not a CMD architecture command. Three new unit methods: native handle/identity; mismatch/timeout and cleanup; architecture mapping/native query. Planned 21 M04 methods per runner, 129 total per runner / 387 aggregate, 63 M04 and 93 M03 aggregate, 54 groups/108 principal slots, 48 workflow steps unchanged. Native API calls and additional unit invocations do not multiply curricular slots. M04-03 unchanged: actual POSIX denial or HOLD; Windows/elevated conditional fictional variant remains. No fresh success claimed until logs. CI-06.01–03 remain open, no merge or independent final audit authorized.

## RC06-02 / CI-06.01–03 controlled diagnostic and transport candidate

Workflow 47228755178: 387/387 unit executions, 46/54 M04 groups, 95/108 principal cases. CMD and PowerShell 7 passed 18/18 each; Windows PowerShell 5.1 passed 5/18, with the same eight exact-record, three stream/status and two inventory rejections. M04-01 and M04-02 passed native supervised alternatives; M04-03 conditional denial unchanged. See PR #7 comment 7396926579.

Candidate: use the fixed M03-style -Command transport only for Windows PowerShell 5.1 (M03 passed strict native checks on the same runner), retain -EncodedCommand for PowerShell 7 and preserve the entire fixed command table. This is a bounded transport hypothesis, not an established root cause; require new native evidence. No fallback, stream suppression, oracle relaxation or job/inventory allowlist changes. Log only bounded stream sizes, newline/NUL counts, BOM class, finite marker hints, exact-oracle predicates, inventory missing/extra counts and finite suffix classes, and operation/cleanup failure indicators. Marker hits do not establish semantics; no raw streams, paths, filenames, hashes or private identifiers. Both operation and cleanup failures remain failures; no automatic deletion of unknown files. Four new regression methods are synthetic controls, not native compatibility evidence. Planned 133 unit methods per runner / 399 aggregate, 25 M04 per runner / 75 aggregate, 54 groups/108 slots, 48 workflow steps. All findings CI-06.01–03 remain open until actual evidence and subsequent review; no merge or release.

## RC06-05 / CI-06.03 targeted diagnostic candidate

Workflow 47238517718 on HEAD 22b4832fb6ece889cc3f6133d3a082f76d125136: 399/399 unit executions, 75 M04, 52/54 M04 groups, 106/108 principal cases, PS5.1 16/18; CI-06.01 (8/8) and CI-06.02 (3/3) passed with the fixed -Command transport. M04-01–03 and earlier gates passed. CI-06.03 remains open: jobs B and stop-process B both status 1, stdout empty, stderr 400 bytes and seven CRLF lines, no recognized prior markers; each has one unexpected entry in suffix class other, no missing entries. See PR #7 comment 7408643296. The evidence does not identify the original error or entry type.

Instrument only PS5.1 background/stop-job with fixed failure-stage markers for creation, readiness, identity, wait, receive, verification, stopping and cleanup. Emit to stderr only on caught failure, rethrow, preserve the native result, existing job object/handle checks and deadlines. Report only allowlisted stage, error category, exception type and first error-ID token classification; unknown values become other. Python accepts only exact diagnostic markers with finite fields, bounded count, and never uses them to accept stdout/stderr. Inventory diagnostics use lstat only for unexpected entries, finite type counts and extensionless count; no traversal, reads, allowlisting or deletion of unknown entries. No global environment inheritance, no change to PS7 job commands, no fallback, no synthetic substitute. Three new regression methods are synthetic controls; planned 136 per runner / 408 aggregate, 28 M04 per runner / 84 aggregate, 54 groups / 108 principal slots and 48 workflow steps unchanged. Functional correction remains conditional on actual new evidence; no cause or PASS claimed. HOLD, no independent final audit, merge or release.

## RC06-07 / CI-06.03 readiness and Documents comparison candidate

Workflow 47316921987: 408/408 unit executions, 84 M04, 93 M03, 52/54 groups, 106/108 slots, PS5.1 16/18. Both failing jobs: status 1, stdout empty, stderr 476 bytes / eight CRLF, readiness InvalidArgument with kind/id other, one extensionless directory excess. See PR #7 comment 7408943281. Microsoft documents the Windows PowerShell 5.1 default job location as HOME/Documents (https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/start-job?view=powershell-5.1); this is a hypothesis, not proof of the directory or error.

Split readiness into deadline, first/repeated Receive-Job, count, sleep and condition; extend finite argument-error classifications and report finite job-state and error-provenance hints without raw identifiers or paths. Parent-cmdlet and child-match are observations, not definitive attribution. Fixed name predicates for Documents, Microsoft, WindowsPowerShell and PowerShell do not disclose unknown names or accept any extra entry. Run two native PS5.1 background diagnostic comparisons in fresh labs, baseline and precreated private home/Documents, with tracked directory identity, identical original fixed job and strict streams/inventory. Report outcomes outside principal counts; no fallback or promotion to curricular PASS. Unknown entries still fail closed and are not removed or moved. Principal cases unchanged pending actual comparative evidence; no functional correction claimed. Three synthetic regression methods added: planned 139 per runner / 417 aggregate, 31 M04 per runner / 93 aggregate, 93 M03 aggregate, 54 groups / 108 slots, 48 workflow steps. HOLD, no merge or release.

A comparison operation may be NOT-VERIFIED without principal credit; any laboratory setup/cleanup guard failure independently blocks the workflow gate, without changing principal counts.

## RC06-09 / CR-06.01 corrective simplification

Workflow 47318886048: 417/417 unit executions, 93 M04, 93 M03, 52/54 groups, 106/108 principal cases. Both native HOME/Documents comparisons failed identically; precreation refuted as sufficient correction. First Receive-Job PSArgumentException, InvalidArgument, parent/child Running, fixed Microsoft directory predicate true. CI-06.03 remains open; cause not established. See RC06-09 PR #7 comment 7409373797. Codex P2 finding 4798772255: broad catch swallowed unconfirmed process cleanup. Remove inner exception suppression; any failed invocation, status, exact stream check, or lab cleanup makes the historical comparison fail closed. Retire this disproved comparison from routine CI; retain helper and regressions, no new native comparison launched by run(). No reduction in required 54 groups/108 principal cases or their strict oracles. One new synthetic regression method covers direct cleanup failure, nonzero native result, unexpected stderr, absent completion and positive result. Expected 140 methods/runner, 420 aggregate, 96 M04, 93 M03. CR-06.01 candidate pending CI/Codex; no claim of actual nested exit for failed cases. CI-06.03 remains HOLD; material simplification of legacy native coverage requires explicit approval. No merge or release.

## Official closure RC06-16 (supersedes all historical HOLD and planned records)

Sprint 06 closed on 2026-12-04, 24/24 accepted. Exact signed main `4d9e2ac0f17dea9a7a4807cc4996743758c02833`, tree `a8639a31b0054a44041f83edc32489161844f8d4`, single parent `0647296e67c624315d83456fb3a124a9c1692f1d`, manifest `fe2b530c449ead6ea635b8afe00e741f0a35170c`. PR #7 squash, feature branch deleted, Ruleset 28407104 unchanged. Post-merge CI attempt 1: 426/426 unit executions (142 per runner; 102 M04, 93 M03), 48/48 steps; 108 planned slots, 106/106 mandatory native, exactly two non-executed illustrative Windows PowerShell 5.1 slots (jobs B and stop-process B), 52 full native groups and two mixed, zero failures. CR-06.01 closed, CI-06.01–02 PASS, CI-06.03 authorized coverage exception, not a repaired defect or proven cause; M04-01–02 PASS, M04-03 conditional PASS. The 27 historical findings remain closed. 117 localized lesson files (90 previous blobs identical), 39 published / 49 planned, 88 IDs, 264 paths, Standard and 0.2.0 unchanged. [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7411108247) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410255633) · [Squash](https://github.com/RamonRDR/terminal-cli-study-guide/pull/7#issuecomment-7410761533) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47329622119).

All AC-06.01–24 accepted under the revised proportional scope. Historical records above are retained as history, not current requirements.
