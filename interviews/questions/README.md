# Technical questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain CLI behavior and justify technical choices by seniority

## Prerequisites

[Safe practice workspace](../../modules/m00/safe-workspace/README.md)

## Instructions and human rubric

Answer each question before reading the public model answer. Accept technically equivalent reasoning. All cases and traces are fictional and may be answered offline; no execution is required.

Human assessment only: C technical correctness; J justification and trade-offs; V verification and limitations; S safety and communication. For each dimension assign 0 absent/wrong, 1 partially correct, or 2 complete and supported according to the item-specific anchor. Sum 0–8: 7–8 satisfactory, 5–6 revise, 0–4 insufficient. Critical unsafe recommendation, secret disclosure, arbitrary execution or fabricated native evidence overrides the result to insufficient regardless of score. Maximum 64 per level; follow-up probes depth without additional mandatory points. Not an automatic grader, certification or hiring promise.

## Junior

### TJ01 · Explain which layer interprets a command in a terminal window

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** In a fictional Windows Terminal window, a student types a command but cannot tell whether the tab hosts CMD or PowerShell. Explain the roles of terminal, shell, CLI and OS, and how to resolve the uncertainty without changing the setup.

**Model answer:** The terminal or emulator handles text interaction; the shell interprets syntax and resolves commands; the CLI is the program's command-oriented interface. The OS manages processes and files. The same terminal can host CMD or PowerShell; a window title is not proof. Inspect the actual interpreter/profile and its version through the known running shell, then choose its syntax. If identity remains uncertain, stop; repeat the read-only inspection before any modifying command.

**Evaluation anchors (2 points each)**

- C: Terminal handles interaction; shell parses and launches; OS provides process and filesystem services
- J: Explains why terminal branding does not determine command syntax and distinguishes the CLI as the program's command-oriented interface from the shell that interprets commands.
- V: Requires actual interpreter identity and version rather than a title; unknown identity remains unresolved on repeat.
- S: Does not install a shell or change the default profile to diagnose.

**Common errors**

- Infer the shell from the window title

**Follow-up:** How would you establish the actual interpreter and version?

Curriculum references: [Terminal, shell and CLI](../../modules/m00/terminal-concepts/README.md) · [Choosing a shell](../../modules/m00/shell-selection/README.md)

### TJ02 · Explain how to preserve one literal argument containing spaces

Difficulty: Intermediate · Recommended seniority: Junior.

**Question:** A fixed Bash demonstration must deliver one literal argument, `task note.txt`, to a trusted program that reports the argument count and value. Explain quoting, the parsing layers and how to check the result. Would the same syntax be guaranteed in CMD?

**Model answer:** In Bash, single quotes group the literal as one argument: `'task note.txt'`. Without grouping it becomes two words. The shell parses first; the receiving program may have its own argument conventions. Expected count 1 and exact value `task note.txt`; a fictional observation of count 2 with separate words fails. Repeat the fixed input and compare the same count/value. CMD does not group with single quotes, and double quotes/expansion have different rules; do not infer equivalence. Never evaluate external data as shell code.

**Evaluation anchors (2 points each)**

- C: Name interpreter; distinguish its parsing from program arguments; verify received argument rather than visual command text
- J: Contrasts Bash literal quoting with CMD parsing rather than treating quotes as universal.
- V: Checks count 1 and exact value, rejects count 2 and repeats the fixed comparison.
- S: Uses only the fixed fictional operand and trusted program; no dynamic command string.

**Common errors**

- Assume quoting rules are universal

**Follow-up:** What changes when another shell transports the argument? Compare one native program called from PowerShell with a cmdlet.

Curriculum references: [Command anatomy](../../modules/m00/command-anatomy/README.md) · [Quoting and escaping](../../modules/m00/quoting-escaping/README.md)

### TJ03 · Explain why a relative path works in one session but not another

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** In a fictional POSIX lab, session A has cwd `/lab/a` and session B has cwd `/lab/b`. Only `/lab/a/note.txt` exists. Both attempt to read `note.txt`. Explain the different outcomes and how to diagnose a failed change of directory.

**Model answer:** Relative paths use the actual cwd, so A resolves the existing file and B resolves a missing path. An absolute path identifies a location from the root; Windows drive-relative paths are not drive-rooted. A failed directory change can leave the old cwd in place. Compare expected cwd and literal target with the observed cwd and target type before reading; B must not be treated as A. Repeat read-only inspection in the unchanged fictional tree. Do not move personal files or leave the owned root.

**Evaluation anchors (2 points each)**

- C: Resolve relative to actual working directory; distinguish absolute paths and platform conventions; inspect intended target before effects
- J: Distinguishes actual cwd from script location and failed navigation.
- V: Compares the two stated absolute targets and rejects the missing one; repeats cwd inspection.
- S: Stops before effects if cwd, containment or type is unexpected.

**Common errors**

- Assume script directory is always cwd

**Follow-up:** How would you reproduce the issue without moving personal files?

Curriculum references: [Paths and locations](../../modules/m01/paths/README.md) · [Directory navigation](../../modules/m01/navigation/README.md)

### TJ04 · Explain a safe plan for an unexpected destination in a disposable workspace

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** In a private disposable workspace, a copy of `source.txt` to `copy.txt` is planned only if the destination is absent. A fictional inspection instead finds a directory named `copy.txt`. Explain the safe decision, a valid positive case and verification before any cleanup.

**Model answer:** The contract requires an absent destination, so the directory is a conflict: HOLD without copying or deleting it. Copy can otherwise place a file inside a directory or overwrite data. Verify literal paths, regular single-link source, trusted ancestors and destination absence; reject links/reparse points and outside-root targets. In the positive fictional case, the destination is absent and the verified copy has the exact expected bytes while source stays unchanged. On repeat, report an exact verified owned result without rewriting only if the contract permits it; otherwise reject occupied. Clean only known owned entries after verification, never clear the directory recursively.

**Evaluation anchors (2 points each)**

- C: Inspect literal target and type; reject links, outside-root and occupied destinations; preserve original and verify result before cleanup
- J: Explains why an occupied directory can change copy behavior and is not a cleanup target.
- V: Positive absent-target case preserves original bytes; negative directory case has no write; repeat respects the declared contract.
- S: Rejects links, outside-root targets and broad or recursive deletion.

**Common errors**

- Use recursive deletion to clear an unexpected target

**Follow-up:** What if the target is a directory instead of a regular file? If an initially absent destination becomes a symbolic link to an outside file before copying, what must be rechecked and what decision preserves the outside file?

Curriculum references: [Copying and moving](../../modules/m01/copy-move/README.md) · [Safe deletion](../../modules/m01/delete-safely/README.md) · [Metadata and links](../../modules/m01/metadata-links/README.md)

### TJ05 · Explain why printed success is not a complete success contract

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** A fictional finite native child should emit stdout `result=green`, empty stderr and exit 0. A trace instead shows the same stdout, empty stderr and exit 6. Explain the decision and the role of status versus streams, including how to capture the actual result.

**Model answer:** This trace fails the declared success contract despite matching stdout and empty stderr. Stdout carries results, stderr diagnostics, and exit status is separate; meanings are program-specific. Capture the native status immediately: Bash/Zsh `$?`, CMD ERRORLEVEL in the correct expansion context, with command extensions enabled and no inherited variable named ERRORLEVEL, PowerShell `$LASTEXITCODE` for native programs; PowerShell `$?` is Boolean operation success. Compare status and streams independently against the declared fixture; a correct repeat must have all three expected values and confirmed child exit. A nonzero may be expected in a different negative case; do not diagnose its cause from the number alone.

**Evaluation anchors (2 points each)**

- C: Separate stdout, stderr and exit status; capture actual status at the correct boundary; verify expected output or state independently
- J: Explains why a success message and empty stderr do not override exit 6.
- V: Rejects observed 6 versus expected 0, checks both streams and confirmed exit; repeat compares all fields.
- S: Uses fixed child only and does not rerun arbitrary commands to force success.

**Common errors**

- Treat a printed success token or empty stderr as proof

**Follow-up:** How would you diagnose an expected nonzero status?

Curriculum references: [Exit status](../../modules/m00/exit-status/README.md) · [Input and output streams](../../modules/m02/streams/README.md)

### TJ06 · Explain how to report a missing configuration marker without exposing secrets

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** A fictional support ticket permits reporting only `TRAIN_MODE` and `TRAIN_ZONE`. Expected mode is demo and zone is absent; observed mode is demo and zone is absent. Explain what to report, and how the report changes if zone exists but is empty on a shell that distinguishes empty from missing.

**Model answer:** Use an explicit allowlist; report mode demo and zone absent, without collecting other environment values or history. If zone exists with an empty value in a shell that preserves that distinction, report present-empty rather than absent. Some shells represent emptiness as removal, so state the shell/version and supported distinction. The positive report matches the expected permitted facts; a report containing any other name/value fails privacy checks. Repeat only the same allowlisted inspection in a disposable child, not a broad dump or history collection.

**Evaluation anchors (2 points each)**

- C: Use a fictional named allowlist; distinguish absent from empty; report only permitted sanitized facts, not environment/history dumps
- J: Explains why missing and empty differ and why filtering after a full dump is weaker.
- V: Reports exact allowed observations, distinguishes absent/present-empty when supported, rejects extra fields and repeats allowlist check.
- S: Never collects secrets, full environment, raw history or personal logs.

**Common errors**

- Copy all environment variables into a ticket

**Follow-up:** What should be recorded if a marker is absent? If a diagnostic utility can only dump the entire environment, how would you document the allowed markers without collecting unrelated values?

Curriculum references: [Environment variables](../../modules/m03/environment/README.md) · [History and privacy](../../modules/m03/shell-history/README.md)

### TJ07 · Explain how to approach an access-denied error

Difficulty: Foundational · Recommended seniority: Junior.

**Question:** A fictional read of an owned training file reports access denied. A teammate proposes running the entire shell as administrator. Describe a safer diagnostic sequence and explain the difference between Unix mode, Windows attributes and ACLs.

**Model answer:** First confirm actual user/effective identity, exact target, type and intended read permission; distinguish a missing path from a denial using status and relevant error information. Inspect the applicable permission model read-only: POSIX mode and directory traversal differ from Windows attributes, ACL rules and the effective token. A ReadOnly attribute alone does not prove an ACL denial. Expected read success versus observed denial is a failure requiring diagnosis, not automatic escalation. Seek a narrowly authorized remedy or stop; repeat the same read only after justified authorization and recheck identity and target. Do not alter real permissions or elevate for the exercise.

**Evaluation anchors (2 points each)**

- C: Identify actual user and target; inspect relevant permission model without changes; choose least-privilege authorized remedy or stop
- J: Explains why access denied does not justify blanket elevation and why attributes/modes/ACLs are different.
- V: Compares identity, target and intended permission against the denied result; repeats only after authorized remedy.
- S: Uses read-only inspection and least privilege; stops without authorization.

**Common errors**

- Run as administrator by default

**Follow-up:** Why is a Windows attribute not an ACL or Unix mode?

Curriculum references: [Permissions and access](../../modules/m04/permissions/README.md) · [Identity and least privilege](../../modules/m04/identity/README.md)

### TJ08 · Explain discovery versus trusted tool identity

Difficulty: Intermediate · Recommended seniority: Junior.

**Question:** A fictional Bash session resolves `report` to an alias, while a colleague expects a trusted executable with that name. Both claim the same version label. Explain what discovery proves, what it does not prove, and the next safe decision.

**Model answer:** Discovery such as `command -v report` describes shell resolution, which may be an alias/function/builtin rather than an application file. Inspect command kind and candidate without executing unknown code; compare the resolved application identity with an independently trusted installation, then obtain version only from the trusted target. Expected application identity versus observed alias is a mismatch until the alias target and provenance are established. Matching version text alone is insufficient. Repeat the resolution inspection after any authorized isolated change; if missing or ambiguous, stop rather than install or run.

**Evaluation anchors (2 points each)**

- C: Identify actual shell and command kind; discover candidate path and version; independently establish trusted identity or stop on ambiguity
- J: Distinguishes command discovery, application identity and version; rejects matching labels as trust proof.
- V: Rejects expected executable versus observed alias; requires independently trusted resolution and repeats inspection.
- S: Does not execute an unknown alias, change global PATH or install a missing tool.

**Common errors**

- Assume matching name or version proves trust

**Follow-up:** What evidence is missing when a tool is an alias?

Curriculum references: [Help and discovery](../../modules/m00/help-discovery/README.md) · [Developer tool discovery](../../modules/m06/tool-discovery/README.md) · [Help and command discovery](../../command-reference/command-discovery/README.md)

## Mid-level

### TM01 · Diagnose a pipeline that changes behavior between text and object shells

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** A fictional producer emits the names red, redwood, red and RED, each as one line. A PowerShell cmdlet instead emits four objects whose Name properties have these values. The contract is case-sensitive equality with red. Explain how to implement the same intent in text and object pipelines and evaluate a reported count of 3.

**Model answer:** For text, match a complete literal logical line, case-sensitively, not a substring or regex with unintended metacharacters. For objects, compare the Name property with explicit case-sensitive equality before formatting. Both expected counts are 2; 3 is inconsistent and may indicate substring matching or ignored case. Inspect producer and consumer types, capture each required stage's status and relevant streams or error records, and compare the actual selected records against the four fixed inputs. Repeat on unchanged fictional data. A green last stage does not prove producer success; do not convert display formatting into a data contract.

**Evaluation anchors (2 points each)**

- C: Identify producer and consumer types; choose explicit property or literal text predicate; check record count and both status/stream contracts
- J: Contrasts full-line literal equality and property equality, explains why substring or case-insensitive matching changes membership.
- V: Independently derives 2, rejects 3, checks selected records and both required stages on repeat.
- S: Uses fixed fictional records; avoids arbitrary patterns/code and preserves error evidence.

**Common errors**

- Treat formatted display as structured data

**Follow-up:** How would you detect a false match caused by a substring?

Curriculum references: [Pipelines and objects](../../modules/m02/pipelines/README.md) · [Filtering text](../../modules/m02/filter-text/README.md) · [Streams and pipelines](../../command-reference/streams-pipelines/README.md)

### TM02 · Diagnose two visually equal files with different bytes

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** Two fictional files both display A followed by a line break. File X has hex bytes 41 0A; Y has EF BB BF 41 0D 0A. A byte-identical copy of X is required. Explain whether Y meets that contract and when a logical-text comparison could be valid.

**Model answer:** X is ASCII/UTF-8 A plus LF, 2 bytes. Y is UTF-8 BOM plus A and CRLF, 6 bytes. They may display the same logical line after decoding but Y fails exact byte equality. State encoding, BOM, line ending and final newline explicitly; compare observed bytes/length against an independent expected byte sequence for X. An exact copy 41 0A passes; the six-byte sequence fails even if displayed text matches. Repeat a read-only byte comparison. A separate declared logical-text contract may decode explicitly and normalize a specified BOM/newline policy, but it cannot establish byte integrity. PowerShell 5.1 and 7 defaults differ; don't assume them or silently rewrite.

**Evaluation anchors (2 points each)**

- C: Inspect explicit encoding and BOM; separate logical records from LF/CRLF and final newline; compare bytes when byte integrity is the requirement
- J: Distinguishes a declared logical normalization policy from an exact byte-integrity requirement.
- V: Computes 2 versus 6 bytes and compares exact sequences, including BOM and final newline; repeats read-only.
- S: Does not silently normalize or rewrite the source files; uses fictional bytes only.

**Common errors**

- Normalize silently before an integrity check

**Follow-up:** When is normalization an explicitly valid transport choice?

Curriculum references: [Encoding and line endings](../../modules/m02/encoding/README.md) · [Reading text](../../modules/m02/read-text/README.md)

### TM03 · Diagnose a wrong executable selected by a name

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** In a fictional private Bash environment, the expected trusted executable is `/lab/trusted/tool`, but lookup of `tool` reports `/lab/other/tool`. PATH lists other before trusted; an alias or cached resolution may also exist. Explain a diagnostic sequence and a safe isolated correction.

**Model answer:** PATH order is one factor, not proof of identity: command kinds, aliases/functions, search and caches matter. Inspect resolution and relevant search configuration without executing the unexpected candidate. Compare the resolved regular application and trusted installation identity against independently expected `/lab/trusted/tool`; the observed other path is a mismatch. Only after verifying the intended target, adjust a disposable child environment or use its verified full path, then recheck command kind and exact identity. A full path selects a file but does not independently establish trust. Repeat lookup and verify parent PATH unchanged; if identity is ambiguous or missing, HOLD. No persistent PATH edit, unknown executable execution or installation.

**Evaluation anchors (2 points each)**

- C: Identify precedence including aliases/functions; compare resolved candidate to independently expected identity; isolate a child change and recheck without global PATH edit
- J: Distinguishes search order and command kind from actual trusted identity, explains why a full path alone is insufficient.
- V: Rejects other versus trusted; compares resolved candidate with independent expected identity and rechecks isolated child and parent state.
- S: No global PATH change, unknown execution, elevation or automatic installation.

**Common errors**

- Prepend an unknown directory globally

**Follow-up:** How would a fully qualified path change the diagnosis?

Curriculum references: [PATH and resolution](../../modules/m03/path-variable/README.md) · [Aliases and functions](../../modules/m03/aliases/README.md) · [Developer tool discovery](../../modules/m06/tool-discovery/README.md)

### TM04 · Explain parent versus child environment with a fictional marker

Difficulty: Foundational · Recommended seniority: Mid-level.

**Question:** A fictional Bash parent has exported `TRAIN_MODE=alpha` and a nonexported shell variable `TRAIN_LOCAL=note`. An independently launched child from that parent sees alpha and changes its own mode to beta. Predict what the child and parent see, and how to distinguish an independently prepared clean environment.

**Model answer:** At creation the child inherits the exported marker alpha, not the nonexported Bash variable. Its local assignment changes its own environment to beta, not the parent. Expected after change: child beta, parent alpha; TRAIN_LOCAL remains absent in the child under the stated independent launch. A clean separately prepared environment may start with the marker absent; don't infer this from simply opening another tab. Compare only the two fictional allowed markers and actual launch boundary. Parent beta would contradict the assumed isolation and require diagnosis, not a broad dump. Repeat from the same prepared parent; CMD setlocal and PowerShell environment variables have their own semantics.

**Evaluation anchors (2 points each)**

- C: Child inherits exported environment at creation; local child changes do not update parent automatically; compare allowed marker in parent and independent child
- J: Explains export, inheritance at creation and the direction of environment changes; distinguishes clean environment from a tab.
- V: Predicts child beta, parent alpha, local absent; rejects parent beta and repeats allowlisted comparison.
- S: Uses disposable child and fictional markers, no persistent environment or profile changes.

**Common errors**

- Assume every shell variable is exported or child writes parent state

**Follow-up:** How would an independently launched session differ?

Curriculum references: [Variables and scope](../../modules/m03/variable-scope/README.md) · [Environment diagnostics](../../modules/m03/environment-diagnostics/README.md)

### TM05 · Design an argument rejection contract before side effects

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** A fictional report script accepts exactly one argument, demo, and reads only a verified owned file `input.txt`. Its contract is stdout `result=DEMO`, empty stderr and exit 0 for valid input; invalid input must emit stderr `error=invalid-input`, empty stdout and exit 7 before reading. Design the decision and test cases for demo, no argument, an empty argument and two arguments.

**Model answer:** Treat arguments as data. Validate count equals 1 and exact allowed value demo; missing and empty are invalid by this declared contract, as are extra arguments. Reject invalid cases before any file read: exact error marker on stderr, no stdout, exit 7. For demo, additionally verify literal owned input path, regular type and scope before reading; if target is missing or unsafe, stop under an explicit failure contract (do not claim success). For the valid prepared fixture require result=DEMO, empty stderr and 0. Compare actual status/streams and whether reads occurred against independent expected cases, including unchanged state on rejection; repeat on unchanged fixture. Quoting is not validation; don't evaluate argument strings as commands, particularly not arbitrary CMD expansion.

**Evaluation anchors (2 points each)**

- C: Validate count, literal values and target scope; choose explicit invalid result/status before effects; give valid and invalid fictional cases
- J: Justifies validation of cardinality and allowed literal value before effects, independent of quoting.
- V: Correctly classifies all four argument cases and missing target; specifies status/streams, read/no-read and unchanged repeat.
- S: Rejects unsafe target before access; no eval, arbitrary input execution or persistent changes.

**Common errors**

- Evaluate untrusted argument as shell code

**Follow-up:** How would extra arguments or a missing path be rejected?

Curriculum references: [Arguments and input](../../modules/m05/script-arguments/README.md) · [Conditionals](../../modules/m05/conditions/README.md)

### TM06 · Diagnose masked failure in a multi-step automation

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** A fictional pipeline has stages validate, publish and cleanup. The contract forbids publish after failed validation. Trace: validate exits 6 with an error, publish is not invoked, cleanup exits 0. The wrapper reports 0. Diagnose and specify corrected reporting, including the case where cleanup itself fails. The wrapper contract must preserve the first required stage's failure status.

**Model answer:** Validation failed with 6, so not invoking publish is correct but overall status 0 is false success. Capture each stage's actual outcome immediately at its proper boundary and preserve primary failure; return nonzero under the declared wrapper policy (here retain 6). Record cleanup separately as 0, not as replacement of the failure. If cleanup also fails, record its separate error and keep primary failure while marking cleanup incomplete/HOLD; no further destructive fallback. Compare expected failure, no publish invocation and preservation of prior result with observed fields; repeat the same fictional trace and contrast all stages valid. In PowerShell distinguish native exit from cmdlet errors; CMD expansion and POSIX status timing matter.

**Evaluation anchors (2 points each)**

- C: Capture each required result before another operation overwrites status; stop or explicitly handle failed prerequisite; preserve original failure and verify cleanup separately
- J: Explains how successful cleanup masks an earlier required failure and why primary and cleanup outcomes differ.
- V: Derives overall 6 under stated policy, no publish, cleanup 0; contrasts failed cleanup and valid path on repeat.
- S: Preserves prior valid output and limits cleanup to verified owned entries; no broad retry or forced deletion.

**Common errors**

- Report final successful cleanup as overall success

**Follow-up:** What would the outcome be if cleanup also fails? If validation exits 0, publication exits 4 and cleanup exits 9, which status must the wrapper retain and what separate evidence must it report?

Curriculum references: [Error handling](../../modules/m05/error-handling/README.md) · [Functions and reuse](../../modules/m05/functions/README.md) · [Error diagnostics](../../modules/m04/error-diagnostics/README.md)

### TM07 · Design a useful sanitized failure report

Difficulty: Intermediate · Recommended seniority: Mid-level.

**Question:** A fictional QA report must diagnose a fixed worker expecting stdout `result=ok`, empty stderr and status 0. The supplied trace says stdout empty, stderr `error=invalid-input`, status 7. A teammate wants to attach a full environment dump and raw personal logs. Design a sufficient reproducible report instead.

**Model answer:** Record a fictional run identifier, logical stage, OS, actual shell/version, trusted worker identity, fixed input identifier and sanitized relative cwd context. Keep expected stdout/result=ok, empty stderr and 0 separate from observed empty stdout, error=invalid-input and 7; mark failure, not a successful run because a log exists. Capture bounded relevant streams and actual status at the operation boundary, describe independent expected result, unchanged-state check and a repeat with the same fixed input/assumptions; include a valid reference trace separately. Do not copy expected values into observed fields. Collect only permitted fictional fields, no full environment, raw personal paths, logs or credentials; redaction after broad collection is weaker.

**Evaluation anchors (2 points each)**

- C: Record scenario, interpreter/version and intended step; capture status and bounded relevant sanitized output; record independent expected/observed result and repeat plan
- J: Justifies structured event/status/stream reporting instead of indiscriminate log collection.
- V: Identifies the stated expected versus observed mismatch and specifies same-assumption repeat, distinct reference and state evidence.
- S: Collects only bounded sanitized allowlisted fields; no real secrets or personal logs.

**Common errors**

- Log real credentials, full environment or unlimited output

**Follow-up:** What information is sufficient to reproduce without personal data?

Curriculum references: [Logging and observability](../../modules/m05/logging/README.md) · [Reproducible CLI workflows](../../modules/m06/reproducibility/README.md)

### TM08 · Compare JSON and CSV contracts for a report with quoted delimiters

Difficulty: Advanced · Recommended seniority: Mid-level.

**Question:** A fictional report expects one logical record with name North,West and integer count 2. JSON input is `{"name":"North,West","count":2}`; CSV has header `name,count` and data row `"North,West",2`. Explain how to compare them and reject a JSON count encoded as string 2 or a malformed CSV row.

**Model answer:** Parse JSON as structured data; check exact fields and that count is an integer, not a string or Boolean. Interpret CSV using its quoting rules: the comma inside the quoted name belongs to that field. CSV transports text, so under an explicit schema validate the count token and convert it to integer 2 before comparing logical records. JSON and valid CSV match the independent expected name and typed count; JSON string 2 fails, and an unquoted extra comma or missing field fails the declared CSV shape. Compare record count, field values/types and parser/status outcomes, then repeat with the same fixtures. Shell text transport is not a general parser; don't split CSV blindly or parse arbitrary JSON with text filters. Use existing suitable tools or paper interpretation, never install or execute input.

**Evaluation anchors (2 points each)**

- C: Use appropriate structured parsing or a paper interpretation; distinguish numeric/string values and quoting/encoding; reject malformed or ambiguous records with independent expected fields
- J: Explains CSV quoting and explicit typed conversion versus JSON native value types; rejects display-only comparison.
- V: Checks one record, exact name and integer 2; rejects string count or malformed CSV and repeats same fixtures.
- S: No arbitrary parsing/eval or installation; uses fixed offline data and reports unsupported parser as a limit.

**Common errors**

- Split every CSV line on commas or compare display strings only

**Follow-up:** How would you distinguish numeric 2 from string 2 in JSON? What explicit conversion policy is required for a CSV field?

Curriculum references: [Structured data at the CLI](../../modules/m06/structured-data/README.md) · [Sorting and transformation](../../modules/m02/transform-text/README.md) · [Log Analyzer](../../projects/log-analyzer/README.md)

## Senior

### TS01 · Review a fictional supervised local service lifecycle

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** A fictional supervisor starts an owned finite local child. Expected readiness is a verified marker `ready`, followed by a cooperative stop request, confirmed exit and owned cleanup. Trace A has the marker and confirmed exit; trace B has only a process ID and printed stop message. Explain what may be accepted, what remains unproved and how to handle timeout or changed identity.

**Model answer:** Retain the identity or handle of the child created by the supervisor, not a process name or stale PID. Start does not prove readiness: compare the declared marker from the expected child within a bound. A cooperative request is not exit evidence, and exit does not prove that such a request was made. A establishes only the stated readiness marker and confirmed exit; the full lifecycle remains HOLD until independent evidence establishes readiness from the retained child, the cooperative stop request to that same child before exit, actual exit and verified owned cleanup with an unchanged external sentinel. B is insufficient: printed stop and PID alone do not prove readiness or exit. On timeout or changed identity, HOLD and record the failed phase; do not target another process or assume cleanup. Repeat the hypothetical checks with the same expected fields. This is a paper lifecycle exercise, not a tested service or Windows/POSIX equivalence.

**Evaluation anchors (2 points each)**

- C: Retain identity of owned finite child; distinguish started from ready and use explicit bounded readiness evidence; request safe stop and verify actual exit and owned cleanup
- J: Distinguishes start, readiness, cooperative stop and confirmed exit; justifies binding each observation to the retained child.
- V: Classifies A as incomplete until independent readiness, cooperative request to the retained child before exit, actual exit and owned cleanup/sentinel are verified; rejects B and identifies timeout or changed identity as HOLD.
- S: No live process termination, stale PID/name targeting, broad fallback or unowned cleanup.

**Common errors**

- Kill a process by name or stale PID

**Follow-up:** What is the decision if readiness times out or identity changes? If the stop request succeeds but the retained child is still running, what remains unproved?

Curriculum references: [Stopping disposable processes](../../modules/m04/stop-process/README.md) · [Local application lifecycle](../../modules/m06/local-app/README.md) · [Local Application Runner](../../projects/local-application-runner/README.md)

### TS02 · Review backup integrity evidence beyond successful hashing

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** A fictional backup contract expects exactly `a.txt` with bytes ABC and `report.txt` with bytes READY, both without a final newline. Observed backup has `a.txt` containing ABD and the correct report. A hash command exits 0. Explain the restore decision and a discriminating verification plan.

**Model answer:** ABC and ABD each have 3 bytes, but are not byte-identical. Exit 0 can mean digest calculation succeeded; it does not establish comparison with the expected digest. Derive the expected inventory and SHA-256 values from independently known source bytes or a trusted pre-existing manifest, not from the candidate backup; compare actual exact members, regular types, lengths and digest or bytes. The observed a.txt mismatch rejects the backup even though the report matches and tool exits 0. Missing/extra members or wrong type also reject before restore; only a verified backup and authorized absent safe restore destination can proceed. Repeat read-only comparison and verify prior valid data stays unchanged. A CMD certutil calculation may exit 0 for different digests; classify semantic match separately, with no universal archive guarantee.

**Evaluation anchors (2 points each)**

- C: Compare actual digest and inventory against independent expected bytes/records; distinguish successful calculation from semantic match; reject changed or missing target and preserve prior valid data
- J: Distinguishes length, tool exit and independent semantic integrity; rejects self-derived expected digest.
- V: Derives 3-byte mismatch ABC/ABD, checks both members and missing/extra contrast, repeats without writes.
- S: Preserves prior valid data, rejects unsafe paths/types/occupied restore destination; no real backup extraction.

**Common errors**

- Treat same size or status zero as integrity proof

**Follow-up:** How can two equal-length files give a mismatch despite successful tool exits?

Curriculum references: [Archives and integrity](../../command-reference/archive-integrity/README.md) · [Backup & Restore Utility](../../projects/backup-restore-utility/README.md)

### TS03 · Design a fail-closed publication policy for a private single writer

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** A fictional private single-writer batch has input rows A:2 and B:3. Independent expected result is `total=5`. Case A has valid staging and absent result; B has exact verified owned result already present; C has prior result `KEEP` or injected failure before publication. Design a fail-closed publication and repeat policy.

**Model answer:** Validate the exact input shape, distinct IDs and quantities; derive observed total from input, then compare staged result independently with total=5. In A publish only after verifying stage, ownership and absent authorized destination. In B verify exact existing bytes/identity and return no-change success without writing. In C reject conflicting result or injected failure, preserve KEEP/prior result and never publish partial output. Cleanup only known owned stage after type/identity checks; if unexpected state appears, stop and report incomplete cleanup rather than overwrite. Repeat compares exact inventory, bytes, status and sentinel; include a dry-run plan with no writes. This design assumes trusted single writer; a check followed by write is not atomic against hostile concurrent replacement, and that would require separate design.

**Evaluation anchors (2 points each)**

- C: Validate input and staged output independently; publish only authorized absent target or verified no-write repeat; on failure/conflict preserve prior result and report bounded cleanup without claiming hostile concurrency atomicity
- J: Explains validation/staging/independent comparison before publish and why existence or partial success is not sufficient.
- V: Computes total 5, accepts A conditionally and B no-write, rejects C, checks prior state and repeat.
- S: No overwrite of unexpected result, destructive fallback or hostile-concurrency guarantee; cleanup only owned stage.

**Common errors**

- Overwrite existing target after partial validation

**Follow-up:** What if an unexpected target appears between planning and publication?

Curriculum references: [Idempotency and dry runs](../../modules/m05/idempotency/README.md) · [Resilient Automation Pipeline](../../projects/resilient-automation-pipeline/README.md)

### TS04 · Assess fictional loopback evidence versus external connectivity

Difficulty: Intermediate · Recommended seniority: Senior.

**Question:** Evaluate a paper-only diagnostic. Expected: linux, Bash 5.2, owned loopback endpoint `127.0.0.1:49152`, exact payload bytes ASCII READY (5, no newline), and a read of owned `health.txt` with the same bytes. A supplied fictional record matches every field; B matches payload and file but reports macos/Zsh 5.9; C lacks the file read. What claims are supported, and how would you repeat the comparison?

**Model answer:** Compare each observed field with independently declared expected OS, shell/version, endpoint, payload length and bytes, and file-read bytes. A satisfies the fictional local evidence contract; B fails this specified environment despite matching payload; C remains HOLD because required file evidence is missing, not empty. A listening port alone does not prove readiness, remote reachability, Internet health or identity. The project health-check is a separate read-only file/environment exercise, not network certification. Re-evaluate the same supplied rows and require identical decisions; do not run network commands, contact the endpoint or treat hypothetical results as real execution. A different environment needs its own expectation and evidence, not a transferred PASS.

**Evaluation anchors (2 points each)**

- C: Compare OS/shell/version, intended endpoint and exact payload/read evidence independently; distinguish local readiness from external access; hold unsupported conclusions without network probing
- J: Distinguishes local loopback and independent environment/file evidence from external reachability and general machine health.
- V: Checks exact OS/shell/version, endpoint, 5 bytes and file; classifies A local-documentary match, B mismatch, C HOLD; repeats comparison.
- S: No live network probe or claim of native/external connectivity certification.

**Common errors**

- Infer internet access from successful loopback

**Follow-up:** What if the payload matches but platform identity differs? If a fourth fictional record matches every field except the endpoint is on a non-loopback interface, how would you classify the evidence without contacting it?

Curriculum references: [Basic network diagnostics](../../modules/m04/network-diagnostics/README.md) · [Cross-platform Health Check](../../projects/cross-platform-health-check/README.md)

### TS05 · Defend a portable intent contract without identical syntax

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** A fictional portable task accepts one fixed literal argument `task note.txt` and must return exactly one logical record READY with status 0; missing input must fail with no success record. A team proposes copying the same flags and pipeline from GNU Bash to BSD Zsh, CMD and PowerShell 5.1/7. Defend a portable contract and evidence requirements.

**Model answer:** Specify invariant argument cardinality/value, logical record and encoding/newline policy, actual status and absence of unintended effects. Implement intent separately per shell and resolved tool: GNU/BSD flags can differ, CMD quoting/expansion is contextual, PowerShell cmdlets pass objects and native commands have version-dependent argument/stream behavior. Bash versus Zsh and PowerShell 5.1 versus 7 require explicit environment scope. A fictional trace with one literal operand, READY and 0 satisfies the declared logical success fields; two words, a missing input with success output, or wrong status fails. Verify negative and repeat under each claimed actual OS/shell/version and command before granting native credit. If no such proof, keep documentary/unverified; a runner label or alias name is not evidence. No arbitrary code or portability guarantee beyond the exact verified case.

**Evaluation anchors (2 points each)**

- C: Specify invariant semantic input/output/status; map shell-specific argument and stream transport including GNU/BSD and PS 5.1/7 limits; require exact environment evidence per claimed variant
- J: Defends invariant semantic contract instead of shared syntax; distinguishes GNU/BSD, CMD and PowerShell transport and versions.
- V: Checks literal argument, READY/status, missing contrast and repeat separately per environment; rejects credit from labels.
- S: Uses fixed trusted inputs and states unsupported variants without installing or executing arbitrary data.

**Common errors**

- Equate aliases, flags or runner labels with portable behavior

**Follow-up:** When should a variant remain documentary or unverified?

Curriculum references: [Portable automation](../../modules/m05/portable-automation/README.md) · [Scripting and control flow](../../command-reference/scripting-control/README.md) · [Pipelines and objects](../../modules/m02/pipelines/README.md)

### TS06 · Audit a claimed multi-platform CI result

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** A fictional CI report claims three native environments. Ubuntu job ran the exact candidate and fixed scenario; Windows only ran a synthetic unit method; macOS was cancelled before runner assignment, then a UI lists a carried-forward job without a new execution. What would you require before accepting the native coverage claim?

**Model answer:** Bind evidence to approved commit/tree, workflow attempt and actual job, OS, shell/version, resolved tool, fixed command, independent expected and observed output/status/effects, negative guard, repeat and cleanup. Ubuntu can earn credit only for its proven exact scenario; a synthetic Windows unit method tests logic, not native shell behavior; cancelled macOS with no runner supplies no actual run. A carried-forward job may reference earlier accepted evidence only with explicit provenance, matching scope/identity and authorized reuse, never as a new execution. Require complete native evidence for each mandatory slot; unsupported claims stay HOLD. Separate counts of unit methods, actual invocations, guards and probes, don't equate green workflow or version probe with native success. Repeat adjudication against the same records without fabricating logs or rerunning unapproved jobs.

**Evaluation anchors (2 points each)**

- C: Bind proof to commit/tree, actual OS/shell/version and command; distinguish unit/synthetic, native scenario and inherited records; verify negative contrast, state and repeat without transferring credit
- J: Justifies distinct synthetic/native/reused classifications and why cancelled or green unrelated jobs do not earn credit.
- V: Requires exact commit/tree and actual job/runtime/command, independent positive/negative/repeat and state/cleanup; identifies missing Windows/macOS proof.
- S: No fabricated evidence, unauthorized rerun, bypass or transfer from unrelated environment.

**Common errors**

- Count skipped cases or an unrelated green check as native evidence

**Follow-up:** What if a runner is cancelled before assignment or a job is carried forward? If a prior successful native job matches the shell and command but ran against a different tree, what evidence would be necessary before accepting reuse, and why is it not a new execution?

Curriculum references: [Reproducible CLI workflows](../../modules/m06/reproducibility/README.md) · [Professional CLI practices](../../modules/m06/professional-practice/README.md) · [Developer workflows](../../command-reference/developer-workflows/README.md)

### TS07 · Defend a scheduling policy in a paper-only scenario

Difficulty: Intermediate · Recommended seniority: Senior.

**Question:** Design a paper-only schedule policy for a fictional daily report at 09:00 in a declared time zone. Case A has no active run and successful completion; B triggers while a prior run still owns the output; C completes with status 7. Explain environment, overlap, missed triggers, failure and repeat without installing a task.

**Model answer:** Separate trigger from action; specify time zone, noninteractive working directory, trusted interpreter, minimal account permissions and allowed environment. One valid policy is to skip a missed 09:00 trigger after downtime, record the missed run and wait for the next scheduled trigger rather than backfill. A runs only after preflight and accepts success when actual status 0 and independently expected report/state agree. B skips and records overlap; no concurrent writes. C records status 7 and bounded sanitized error, preserves prior valid result, and does not claim success because the trigger fired. Allow at most one retry after 10 minutes only if the failure is independently classified as transient, the input remains valid, ownership is clear and no other run is active; otherwise record final failure and stop. A trigger during an active retry is skipped and recorded under the same overlap rule. If the retry fails or cannot safely start, stop until the next scheduled trigger; no automatic overwrite or unlimited retry. Review repeated fictional cases for identical decisions. Other justified bounded policies are acceptable. Cron, launchd and Task Scheduler differ in profiles, sleep, DST and missed runs, so do not assume equivalence. No scheduler commands or persistent job installation.

**Evaluation anchors (2 points each)**

- C: Specify noninteractive environment, timing and bounded failure reporting; reject overlap or require explicit safe serialization; preserve prior state and verify outcomes without installing any task
- J: Separates trigger and completion, explains noninteractive environment, timing and overlap trade-off.
- V: Distinguishes successful A, overlap B and failed C status 7; specifies a concrete bounded missed-trigger and retry policy including triggers during retry, preserves prior output and replays paper decisions.
- S: No scheduler installation, persistent jobs, real credentials or concurrent writes.

**Common errors**

- Assume interactive profiles or create persistent jobs

**Follow-up:** How should an overlap and a failed completion be reported? What if the next trigger occurs during a retry?

Curriculum references: [Scheduling concepts](../../modules/m05/scheduling/README.md) · [Logging and observability](../../modules/m05/logging/README.md) · [Idempotency and dry runs](../../modules/m05/idempotency/README.md)

### TS08 · Review a proposed automation safety boundary

Difficulty: Advanced · Recommended seniority: Senior.

**Question:** Review a fictional automation proposal: a script checks that a path string starts with `/lab`, accepts arbitrary input, then writes and deletes within that string prefix. It has a 10-second timeout. Expected safe workspace is a private owned root with regular single-link input and absent output; a separate sentinel must stay unchanged. Explain why the proposed checks are insufficient and define a safer boundary.

**Model answer:** String prefix is not filesystem containment: traversal, sibling prefixes, symbolic/hard links, junctions/reparse points and replacement can defeat that assumption. Before effects require trusted resolved interpreter, fixed inputs, verified owned root/ancestors, exact literal target, type and identity, and allowed absent output; reject unexpected, outside-root or alias paths. Bound child runtime and output, retain owned identity and confirm exit; independently verify exact bytes/inventory, prior state and external sentinel, then clean only known owned entries. A valid regular fixture and absent destination may proceed within this private single-writer model; a link or unexpected target must stop without effects, and repeat must preserve state. Timeout is not a security sandbox, and manual prechecks are not atomic against hostile concurrent writers. Such a threat model requires separate isolation and security design; no arbitrary input execution or privilege escalation.

**Evaluation anchors (2 points each)**

- C: Define fictional owned workspace and trusted inputs; reject alias, reparse/link, outside-root, unexpected target and unnecessary privileges before effects; bound and verify actual state/cleanup and explicitly stop on ambiguity
- J: Explains why textual prefix and timeout are insufficient; distinguishes path identity and runtime bounds from a security sandbox.
- V: Defines positive owned/absent case, negative alias or unexpected target and repeat with independent state/sentinel/exit checks.
- S: Rejects arbitrary inputs, external paths, broad deletion, elevation and unsupported hostile-concurrency claims.

**Common errors**

- Claim path string containment or a timeout creates a security sandbox

**Follow-up:** What would require a separate security design for hostile concurrent writers?

Curriculum references: [Metadata and links](../../modules/m01/metadata-links/README.md) · [Identity and least privilege](../../modules/m04/identity/README.md) · [Professional CLI practices](../../modules/m06/professional-practice/README.md) · [Workspace Builder](../../projects/workspace-builder/README.md)

## Evidence limits

Documentary/manual; local_only; zero native credit. References describe concepts and exact historical evidence only in their own scope. Do not execute learner answers or arbitrary commands, contact networks, install tools, elevate privileges, expose secrets, or create persistent jobs. Private trusted single-writer workspace is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Previous: Practical challenges](../../challenges/README.md) · [Next: Junior mock interview](../mocks/junior/README.md)
