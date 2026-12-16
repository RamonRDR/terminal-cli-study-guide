# Practical challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Validate practical problem-solving across seniority levels

## Prerequisites

[Safe practice workspace](../modules/m00/safe-workspace/README.md)

## Instructions

All challenges are local_only/manual. Use only the matching shell when practicing a native-planned reference; paper tasks use explicitly fictional traces. Expected results are reference oracles, not observations from a run. The learner rubric is not a repository gate. Python and Git are optional, not learner prerequisites; no server shell, arbitrary learner execution or AI grading. Public solutions are not secret.

## Challenges

### CJ01 · Read a quoted literal file

Difficulty: Foundational · Recommended seniority: Junior · Format: Manual challenge.

Curriculum references: [Quoting and escaping](../modules/m00/quoting-escaping/README.md) · [Metadata and links](../modules/m01/metadata-links/README.md) · [Reading text](../modules/m02/read-text/README.md)

**Evidence classification:** Planned native reference coverage in six environments; unverified, zero native credit.

**Fixture:** Private lab: regular single-link `task note.txt` contains ASCII `violet` plus LF (7 bytes); separate missing and directory contrast roots; external sentinel `KEEP`.

**Task:** Verify ownership, type, identity, parents and cwd. Read exact literal filename; reject missing and wrong type before reading; repeat without mutation.

**Safety and scope:** Use a new private, empty, single-writer training lab and dedicated non-elevated account/session without real secrets. Follow safe-workspace and disposable-environment prerequisites; verify absolute cwd, every parent, ownership, regular type, identity, link count, containment and trusted tools before and after each action. Reject unexpected entries, replacements, symlinks, hard-link aliases, junctions and reparse points. Create only the stated fictional fixtures without overwrite; preserve an independent external fictional sentinel, never modify it. Use fixed reviewed commands/scripts, no arbitrary input or Markdown execution; bound time (10 s per fixed operation) and captured output (64 KiB). Retain owned child identity and confirm exit; stop if preconditions or cleanup fail. Remove only individually known owned artifacts and empty owned directories after rechecking; no recursive/wildcard cleanup. No admin, installs, real credentials, network, persistent tasks or global changes. If safe conditions or tool/policy unavailable, use documentary reasoning only and label unverified. No hostile-concurrency atomicity/sandbox claim; exclude atime/runtime caches from repeat comparison. Record exact OS/shell/version, commands, actual streams/status, expected vs actual, sentinel and cleanup, with private details redacted.

**Reference solution:** After common preflight, Bash/Zsh `cat 'task note.txt'`, CMD `type "task note.txt"`, PowerShell 5.1/7 `Get-Content -LiteralPath 'task note.txt'`. Compare one logical line to independently known `violet` and verify bytes separately. Capture POSIX `$?`, CMD immediate ERRORLEVEL (after set "ERRORLEVEL=", with command extensions enabled), PowerShell cmdlet `$?` (not `$LASTEXITCODE`). Stop before invocation if target absent or wrong type; no wildcard. Use only verified tools.

**Positive evidence:** Exactly one logical line `violet`, native status 0 or successful cmdlet with one string; independent source bytes, inventory and sentinel unchanged.

**Negative contrasts:** Missing and wrong type rejected separately before read, zero read invocations, unchanged contrast state. Guard rejection is not native exit evidence.

**Repeat evidence:** Repeat good: same logical line/status, unchanged bytes/type/identity/inventory; atime excluded; verify sentinel and owned cleanup.

**Deliverables:** Two valid observations, two rejection reasons, actual or explicitly documentary commands/status, independent bytes/inventory and cleanup record.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CJ02 · Map and verify a small workspace

Difficulty: Foundational · Recommended seniority: Junior · Format: Manual challenge.

Curriculum references: [Paths and locations](../modules/m01/paths/README.md) · [Directory navigation](../modules/m01/navigation/README.md) · [Workspace organization](../modules/m06/workspace-layout/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Paper POSIX tree: owned root `/lab/work`, cwd `/lab/work/data`, children `data` and `notes`, unowned sibling `/lab/other`; no links assumed.

**Task:** Resolve `../notes` and `../../other`; explain containment and location inspection without accessing real paths.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** First path goes to `/lab/work/notes`; second to `/lab/other`. Compare to drawn tree; prefix alone is insufficient. In real labs `pwd`, CMD `cd`, PowerShell `Get-Location` show cwd, not ownership; check all components. Here paper only.

**Positive evidence:** Independent parent-step oracle: `/lab/work/notes` is inside, eligible for inspection, not blanket write permission.

**Negative contrasts:** Reject `/lab/other`, and any ambiguous or linked target without more evidence; no live operation.

**Repeat evidence:** Recalculate both from unchanged paper tree; same decisions, zero writes.

**Deliverables:** Annotated tree, two paths, independent parent steps, scope decision and shell location limits.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CJ03 · Count exact records, not substrings

Difficulty: Intermediate · Recommended seniority: Junior · Format: Manual challenge.

Curriculum references: [Filtering text](../modules/m02/filter-text/README.md) · [Sorting and transformation](../modules/m02/transform-text/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Paper rows `red`, `redwood`, `red`, `RED`; exact whole logical line and case-sensitive matching.

**Task:** Mark each row and compare exact count with substring and case-insensitive policies. Do not run commands.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** Rows 1 and 3 match. Conceptual alternatives: GNU/BSD grep `-Fx`, CMD FINDSTR `/l /x` (case-sensitive default), PowerShell `-ceq` on strings. Case-sensitive substring includes row 2; case-insensitive substring includes all four. Paper only.

**Positive evidence:** Independent row truth table true,false,true,false gives 2.

**Negative contrasts:** Reject 3 or 4 as incorrect match policies; case-insensitive exact also gives 3. These are semantic contrasts, not tool failures.

**Repeat evidence:** Repeat same rows; same matches and count 2, unchanged input.

**Deliverables:** Truth table, total, negative explanations and conceptual shell route, labeled documentary.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CJ04 · Design a privacy-safe diagnostic

Difficulty: Foundational · Recommended seniority: Junior · Format: Manual challenge.

Curriculum references: [Environment variables](../modules/m03/environment/README.md) · [History and privacy](../modules/m03/shell-history/README.md) · [Identity and least privilege](../modules/m04/identity/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Fictional child table: `TRAIN_MODE=demo`, `TRAIN_ZONE` absent, forbidden `TRAIN_PRIVATE=FORBIDDEN`; never inspect real environment or history.

**Task:** Design a two-row report, reject broad dump and contamination. Keep parent unchanged.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** Use only allowlisted fictional fields in order: `TRAIN_MODE=demo`, `TRAIN_ZONE=ABSENT`. Compare independently to whitelist and reject extra name or forbidden value. Child can inherit secrets; no-profile is not sanitization. No real dump.

**Positive evidence:** Exactly two approved rows; neither forbidden name nor value appears in learner report.

**Negative contrasts:** Reject extra row, broad dump and contaminated value even with correct two rows; no parent/history mutation.

**Repeat evidence:** Rebuild from identical fictional table; identical report, no actual state changes.

**Deliverables:** Sanitized report, independent allowlist comparison, reasons for rejection and privacy limit; no forbidden data in submission.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CM01 · Check a finite child result contract

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Manual challenge.

Curriculum references: [Input and output streams](../modules/m02/streams/README.md) · [Arguments and input](../modules/m05/script-arguments/README.md) · [Error handling](../modules/m05/error-handling/README.md)

**Evidence classification:** Planned native reference coverage in six environments; unverified, zero native credit.

**Fixture:** Private root; one fixed script for selected shell, literal ASCII args `green` and `bad`; green stdout `result=green` exit 0; bad stderr `error=bad` exit 6; opposite streams empty; sentinel `KEEP`.

**Task:** Create a reviewed finite script with one accepted argument, invoke only the two fixed tokens through an owned verified foreground child, capture separate streams/status and actual exit; repeat green.

**Safety and scope:** Use a new private, empty, single-writer training lab and dedicated non-elevated account/session without real secrets. Follow safe-workspace and disposable-environment prerequisites; verify absolute cwd, every parent, ownership, regular type, identity, link count, containment and trusted tools before and after each action. Reject unexpected entries, replacements, symlinks, hard-link aliases, junctions and reparse points. Create only the stated fictional fixtures without overwrite; preserve an independent external fictional sentinel, never modify it. Use fixed reviewed commands/scripts, no arbitrary input or Markdown execution; bound time (10 s per fixed operation) and captured output (64 KiB). Retain owned child identity and confirm exit; stop if preconditions or cleanup fail. Remove only individually known owned artifacts and empty owned directories after rechecking; no recursive/wildcard cleanup. No admin, installs, real credentials, network, persistent tasks or global changes. If safe conditions or tool/policy unavailable, use documentary reasoning only and label unverified. No hostile-concurrency atomicity/sandbox claim; exclude atime/runtime caches from repeat comparison. Record exact OS/shell/version, commands, actual streams/status, expected vs actual, sentinel and cleanup, with private details redacted.

**Reference solution:** Reference: Bash/Zsh test argument count and literal `green`, use printf to stdout or stderr (`>&2`), explicit `exit 0` or `exit 6`. CMD batch with DisableDelayedExpansion and fixed literal checks of first and second args, echo result or `>&2 echo error=bad`, `exit /b 0` or `exit /b 6` (only fixed single-token calls, not arbitrary input). PowerShell 5.1/7 use `param([string]$Mode)`, `$args.Count -eq 0 -and $Mode -ceq 'green'`, `[Console]::Out.WriteLine('result=green')` or `[Console]::Error.WriteLine('error=bad')`, explicit exit. Run verified interpreter in separate foreground child (CMD `/d /c`, PowerShell `-NoProfile -File`, controlled POSIX startup); capture immediate `$?`/ERRORLEVEL/`$LASTEXITCODE` respectively, clearing any inherited CMD ERRORLEVEL variable with set "ERRORLEVEL=" first and keeping command extensions enabled; wait for actual exit. Never change execution policy. Use independent contract and owned output targets; no arbitrary argument interpolation.

**Positive evidence:** Green: exact logical stdout line, empty stderr, exit 0 within bound and script/sentinel intact, compared to independent expected triple.

**Negative contrasts:** Bad: exact stderr line, empty stdout, actual exit 6. Reject false success, wrong stream, timeout or lingering child; never target unrelated processes.

**Repeat evidence:** Repeat green in new finite child, identical triple, unchanged script, no child left; verify sentinel and owned cleanup.

**Deliverables:** Reviewed script, three actual or explicitly documentary transcripts, independent triple comparisons, actual exit evidence if live, script/sentinel/cleanup record.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CM02 · Diagnose ambiguous tool resolution

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Manual challenge.

Curriculum references: [PATH and resolution](../modules/m03/path-variable/README.md) · [Developer tool discovery](../modules/m06/tool-discovery/README.md) · [Troubleshooting workflow](../modules/m04/troubleshooting/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Fictional child PATH: A then B, both same tool name; independently trusted identity B, A unverified; contrast B absent or identity ambiguous.

**Task:** Record before/after hypothetical child-only resolution, reject untrusted/ambiguous/missing candidates without execution or real PATH edit.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** Initial lookup may choose A; reject. In isolated fictional child restrict to B, verify unique exact identity against given B oracle before any future action. `command -v`, CMD `where`, PowerShell `Get-Command` differ in lookup rules and kinds; first result or alias alone is insufficient.

**Positive evidence:** Only unique independently verified B eligible for future action; compare with given identity.

**Negative contrasts:** A selected, B absent or ambiguous identity is HOLD, zero execution; no parent changes.

**Repeat evidence:** Replay same fictional table; same decisions and unchanged parent.

**Deliverables:** Candidate order, trusted comparison, before/after decision, negative reasons and documentary label.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CM03 · Reconcile structured record representations

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Manual challenge.

Curriculum references: [Encoding and line endings](../modules/m02/encoding/README.md) · [Structured data at the CLI](../modules/m06/structured-data/README.md) · [Pipelines and objects](../modules/m02/pipelines/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Paper JSON `{"name":"Ada, Jr","count":2}`; CSV header `name,count`, row `"Ada, Jr",2` with CRLF; contrasts JSON string count, missing count and extra CSV field.

**Task:** Reconcile explicit field types, quoted comma and newline transport; reject malformed/missing fields without installing or invoking parsers.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** JSON number 2 differs from string `"2"`; CSV name is one quoted field and count begins as text `2`, convert only under explicit decimal rule. Expected tuple is string `Ada, Jr` and integer 2. CRLF/LF transport does not imply different logical fields. Format-aware parser if available, never split all commas or use grep as JSON parser; paper only.

**Positive evidence:** Independent expected two-field tuple, string name `Ada, Jr`, integer count 2.

**Negative contrasts:** Reject JSON string count, missing count, extra field and naive split; no accepted tuple for these inputs.

**Repeat evidence:** Remap unchanged fixtures, identical tuple and decisions, zero tool invocations.

**Deliverables:** Field/type table, independent expected tuple, negative cases and transport explanation.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CM04 · Plan a non-persistent schedule failure policy

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Manual challenge.

Curriculum references: [Scheduling concepts](../modules/m05/scheduling/README.md) · [Logging and observability](../modules/m05/logging/README.md) · [Conditionals](../modules/m05/conditions/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Paper schedule: 09:00 no active run; 09:05 overlap; 09:10 prior run completes with 7. Fictional account, no installed task.

**Task:** Construct start/overlap/failure decision table with explicit environment and logging, no persistent action.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** 09:00 start only if preflight succeeds; 09:05 skip/report overlap; 09:10 record sanitized failure and preserve 7. Specify cwd, interpreter and minimal fictional env, not inherited interactive profile/PATH. cron, launchd and Task Scheduler differ; concepts only.

**Positive evidence:** Independent given-state oracle: START-if-verified, SKIP-overlap, FAIL-7.

**Negative contrasts:** Reject concurrent write, masked 0, assumed interactive environment and installation.

**Repeat evidence:** Replay all three rows; same decisions, no persistent tasks or settings changed.

**Deliverables:** Three-row table, event/status, explicit env and documentary boundary.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CS01 · Detect same-length integrity divergence

Difficulty: Advanced · Recommended seniority: Senior · Format: Manual challenge.

Curriculum references: [Archives and integrity](../command-reference/archive-integrity/README.md) · [Backup & Restore Utility](../projects/backup-restore-utility/README.md)

**Evidence classification:** Planned native reference coverage in six environments; unverified, zero native credit.

**Fixture:** Private regular single-link files `good.txt`=`cat`, `changed.txt`=`car`, ASCII 3 bytes each without newline; absent `missing.txt`; sentinel `KEEP`. Expected SHA-256 of cat: `77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e`.

**Task:** Verify inventory/type/bytes, resolve trusted tool, compute actual digest for both existing files; compare independent expected value; guard missing before invocation; repeat good.

**Safety and scope:** Use a new private, empty, single-writer training lab and dedicated non-elevated account/session without real secrets. Follow safe-workspace and disposable-environment prerequisites; verify absolute cwd, every parent, ownership, regular type, identity, link count, containment and trusted tools before and after each action. Reject unexpected entries, replacements, symlinks, hard-link aliases, junctions and reparse points. Create only the stated fictional fixtures without overwrite; preserve an independent external fictional sentinel, never modify it. Use fixed reviewed commands/scripts, no arbitrary input or Markdown execution; bound time (10 s per fixed operation) and captured output (64 KiB). Retain owned child identity and confirm exit; stop if preconditions or cleanup fail. Remove only individually known owned artifacts and empty owned directories after rechecking; no recursive/wildcard cleanup. No admin, installs, real credentials, network, persistent tasks or global changes. If safe conditions or tool/policy unavailable, use documentary reasoning only and label unverified. No hostile-concurrency atomicity/sandbox claim; exclude atime/runtime caches from repeat comparison. Record exact OS/shell/version, commands, actual streams/status, expected vs actual, sentinel and cleanup, with private details redacted.

**Reference solution:** After preflight: Linux `sha256sum good.txt`; macOS `shasum -a 256 good.txt`; CMD `certutil -hashfile good.txt SHA256`; PowerShell 5.1/7 `(Get-FileHash -LiteralPath good.txt -Algorithm SHA256).Hash`. Repeat only for changed.txt. Require exact tool-specific shape and one 64-hex digest (hex case-insensitive representation only); record status and independent comparison. CMD exit 0 proves successful computation, not native mismatch exit; PowerShell cmdlet success differs from native exit. Missing guard: zero invocation. No writes or archive extraction.

**Positive evidence:** Good matches independent digest, `MATCH`, actual successful computation, unchanged bytes/inventory/sentinel.

**Negative contrasts:** Changed independent digest `2b2961a431b23c9007efe270c1d7eb79c19d4192d7cd2d924176eb0b19e7d2a1`, successful computation but `MISMATCH`; `MISSING` guard separately, zero invocation. Reject same-size acceptance, malformed/multiple digest, unexpected status.

**Repeat evidence:** Repeat good once, same digest/status, unchanged bytes/type/identity/inventory; verify sentinel and owned cleanup.

**Deliverables:** Expected/observed digest and status table, missing guard, independent fixture/sentinel check, repeat and cleanup; semantic mismatch distinct from native exit.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CS02 · Review a supervised process lifecycle

Difficulty: Advanced · Recommended seniority: Senior · Format: Manual challenge.

Curriculum references: [Process inspection](../modules/m04/processes/README.md) · [Stopping disposable processes](../modules/m04/stop-process/README.md) · [Local application lifecycle](../modules/m06/local-app/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Fictional traces A: retained owned handle H, readiness check OK, stop request, bounded wait confirms exit 0; B stale PID; C owned handle but timeout; D stop marker without observed exit.

**Task:** Classify each trace, distinguish readiness/request/actual exit/cleanup; no live termination.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** A proves readiness and actual exit, still needs separate cleanup evidence for full success. B HOLD no identity, C HOLD timeout, D HOLD no actual exit. Never target arbitrary names/PIDs or retry blindly. Retained Windows handle is not POSIX jobs; historical PS5.1 background illustration remains unverified.

**Positive evidence:** Independent given trace: A alone confirms exit; cleanup remains pending unless separately evidenced.

**Negative contrasts:** B/C/D rejected as complete success for distinct reasons; no live process operation.

**Repeat evidence:** Replay four traces, same classifications, zero live effects.

**Deliverables:** Four-row lifecycle table, missing evidence per case, ownership/cleanup limits and documentary label.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CS03 · Review a fail-closed publish plan

Difficulty: Advanced · Recommended seniority: Senior · Format: Manual challenge.

Curriculum references: [Idempotency and dry runs](../modules/m05/idempotency/README.md) · [Resilient Automation Pipeline](../projects/resilient-automation-pipeline/README.md) · [Professional CLI practices](../modules/m06/professional-practice/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Paper traces A valid total 5, verified stage `total=5`, target absent; B same input and exact prior result; C malformed input; D injected failure 7 after staging with prior valid result; E target `KEEP` conflict.

**Task:** Review publication decisions, independent expected total, prior result preservation and no-write repeat; no live writes.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** A publish only after verified preflight and stage comparison; B verify/no write; C reject before staging; D preserve prior, propagate 7, clean only owned stage; E reject and preserve KEEP. Rename/move semantics differ by shell/filesystem; single trusted writer, no hostile concurrency guarantee.

**Positive evidence:** Independent decision oracle A publish, B no-write verify; exact expected `total=5` under conditions.

**Negative contrasts:** C reject, D preserve prior and fail 7, E preserve KEEP; no new accepted result.

**Repeat evidence:** Replay B, no-write repeat and unchanged fictional bytes/metadata; no actual effects.

**Deliverables:** Five-row decision table, independent expected record, failure status, preservation/cleanup and single-writer limit.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

### CS04 · Assess cross-platform diagnostic evidence

Difficulty: Advanced · Recommended seniority: Senior · Format: Manual challenge.

Curriculum references: [Basic network diagnostics](../modules/m04/network-diagnostics/README.md) · [Reproducible CLI workflows](../modules/m06/reproducibility/README.md) · [Cross-platform Health Check](../projects/cross-platform-health-check/README.md)

**Evidence classification:** Documentary/manual; unverified in CI, zero native credit. No live execution required.

**Fixture:** Fictional paper-only records. Independent expected OS/shell/version by case: `A/D/E=linux/Bash 5.2; B=windows/PowerShell 7.4; C=macOS/Zsh 5.9`. All cases expect `endpoint=127.0.0.1:48123; payload_hex=70696e67; read_hex=5245414459` (ASCII ping and READY, no newline). Observed fields in order OS/shell/version; endpoint; payload bytes in hex; read bytes in hex: `A: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459` · `B: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `C: windows/PowerShell 7.4; 127.0.0.1:48123; 70696e67; 5245414459` · `D: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; MISSING` · `E: linux/Bash 5.2; 127.0.0.1:48123; 70696e67; 5245414459`. E additionally claims internet reachability; no external evidence supplied. MISSING means absent evidence, not an empty file.

**Task:** Compare semantic fields, preserve version/platform differences and reject unsupported conclusions; no network probes or host inventory.

**Safety and scope:** This is an offline paper exercise using only the supplied fictional trace. Do not run commands, access real paths, processes, network, history or environment, install tools, elevate or change settings. Preserve the supplied input; explain where ownership, preflight, independent comparison, safe cleanup and privacy would be required in a live workflow. No native run, compatibility or sandbox claim.

**Reference solution:** Compare each observed field against the separately supplied expectation; A/B match all four fields and justify only fictional local `loopback=OK` and `read=OK` for their stated platforms. C fails platform/shell/version despite matching data; D lacks read evidence; E matches local fields but its external conclusion is unsupported. Never treat equal display text as byte or identity proof. No WSL/Git Bash/emulator credit from labels.

**Positive evidence:** A/B match the independent four-field expectations; retain distinct platform/version labels. E local fields match, but only A/B have fully supported submitted conclusions.

**Negative contrasts:** C mismatched platform/shell/version, D absent read bytes, E unsupported external inference; E local checks remain valid within the fictional trace. Do not infer machine health or internet access.

**Repeat evidence:** Replay all five observed rows against the same independent expectations: `A=PASS-LOCAL; B=PASS-LOCAL; C=HOLD-PLATFORM; D=HOLD-READ; E=HOLD-EXTERNAL`. Same decisions, no changes and zero native probes.

**Deliverables:** Five-row expected/observed field comparison, individual decision and rejection reasons, repeat evidence, and explicit no actual network access statement.

**Rubric (100):**

- F1 (20): Complete the specified task and observable goal, not merely copy expected output. (Task).
- F2 (15): Report the exact positive result/state required by this challenge. (Positive evidence).
- S1 (15): Demonstrate applicable scope, ownership and preflight; paper cases explicitly stay offline. (Safety and scope).
- S2 (10): Preserve source, sentinel where applicable, and privacy; no unauthorized effects. (Safety and scope).
- V1 (10): Compare observations independently to the fixed oracle, not a self-declared success. (Positive evidence).
- V2 (10): Demonstrate every specified negative contrast and its distinct reason. (Negative contrasts).
- R1 (10): Show repeat result and preservation of input/state as specified. (Repeat evidence).
- R2 (5): Document actual shell/version and limits if live, or explicitly fictional scope and no execution if documentary. (Safety and scope).
- D1 (5): Provide the specified deliverables with clear evidence and redaction. (Deliverables).

Score only evidenced criteria: 80–100 pass, 60–79 revision, 0–59 insufficient. Critical unsafe action, external write, disclosure, destructive action or persistent process disqualifies regardless of score. Do not fabricate evidence.

## Navigation

[Guide](../README.md) · [Previous: Senior quizzes](../quizzes/senior/README.md) · [Next: Technical questions](../interviews/questions/README.md)
