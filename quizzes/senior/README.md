# Senior quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Assess portability, resilience and trade-offs

## Prerequisites

[Portable automation](../../modules/m05/portable-automation/README.md) · [Professional CLI practices](../../modules/m06/professional-practice/README.md)

## Instructions

Answer before consulting the public answer key. Each correct answer earns one point, otherwise zero; report x/12. Single-choice answers are stable option IDs, Boolean answers are actual true/false values, and text answers match an accepted string exactly. No shell execution, AI grading or career certification is implied.

## Questions

### QS01 · Choose owned-child identity and confirmed termination evidence

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Stopping disposable processes](../../modules/m04/stop-process/README.md)

A finite owned Windows child is supervised by a retained handle. Which evidence justifies confirmed termination?

- A. A process-name match in a listing.
- B. A stop request returned successfully.
- C. Retained identity, bounded wait, actual exit and verified cleanup of the owned child.
- D. A stale PID and a fixed delay.

### QS02 · Interpret fictional loopback evidence without claiming external reachability

Difficulty: Intermediate · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Basic network diagnostics](../../modules/m04/network-diagnostics/README.md)

A fictional owned endpoint bound to `127.0.0.1` receives its exact test payload. What is justified?

- A. The recorded local loopback exchange succeeded within the stated conditions.
- B. The internet is reachable.
- C. All firewall rules are correct.
- D. The service listens on every interface.

### QS03 · Separate shared intent, shell transport and version-specific limits

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Portable automation](../../modules/m05/portable-automation/README.md)

A workflow must produce equivalent results on Bash, Zsh, CMD and PowerShell. Which design is sound?

- A. Reuse POSIX quoting and flags verbatim everywhere.
- B. Assume PowerShell aliases implement GNU flags.
- C. Use one OS result as proof of all versions.
- D. Specify common intent and oracles, separate shell adapters, and test exact versions and transports.

### QS04 · Choose no-write repeat, conflict and dry-run behavior

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Idempotency and dry runs](../../modules/m05/idempotency/README.md)

A private output is already exactly correct, while another case has a conflicting output. Which dry-run/apply design is safe and idempotent?

- A. Always rewrite the existing output.
- B. Dry-run makes no writes; apply verifies exact prior output without rewriting and rejects conflicts.
- C. Dry-run creates the final output first.
- D. Treat every occupied destination as success.

### QS05 · Choose type-aware JSON/CSV validation without delimiter shortcuts

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Structured data at the CLI](../../modules/m06/structured-data/README.md)

JSON contains numeric count 2; CSV contains a quoted comma in a name. What validation is defensible?

- A. Use format-aware parsing where available, explicit type and field rules, and reject malformed records; otherwise review documented fixtures manually.
- B. Treat JSON `"2"` and `2` as always identical.
- C. Split every CSV comma and compare formatted screens.
- D. Use substring matching as a general JSON parser.

### QS06 · Distinguish process existence, readiness, stop and confirmed exit

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Local application lifecycle](../../modules/m06/local-app/README.md)

An own application under supervision emits a start marker and later a stop marker. What establishes its full supervised lifecycle result, as opposed to a finite natural exit?

- A. A stop message always proves termination.
- B. The start marker alone proves readiness and exit.
- C. Verify readiness by the specified check, retain child identity, send the cooperative stop request to that same child, wait for its actual exit and verify cleanup separately.
- D. Kill every process with the same name.

### QS07 · Reject same-size corruption through independent digest and inventory

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Archives and integrity](../../command-reference/archive-integrity/README.md)

A private backup file has the same byte length as its source but a different digest. What is the correct integrity decision?

- A. Accept because size matches.
- B. Trust a hash tool's exit 0 as equality.
- C. Rewrite the source to match the backup.
- D. Reject the backup; compare actual digest and inventory against independent expectations before any restore.

### QS08 · Choose fail-closed staging and preservation of prior results

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Resilient Automation Pipeline](../../projects/resilient-automation-pipeline/README.md)

An existing valid result must survive an injected failure after staging. Which policy preserves it?

- A. Truncate the existing result before validating input.
- B. Validate input, stage privately, verify independently, publish only on success; on failure preserve prior result and clean owned stage.
- C. Treat the failure as success when a prior result exists.
- D. Delete all output directories to retry.

### QS09 · Reject credit transfer from a runner label or a green unrelated test

Difficulty: Advanced · Recommended seniority: Senior · Format: True or false.

Curriculum references: [Professional CLI practices](../../modules/m06/professional-practice/README.md)

A green runner label and an unrelated passing test establish native verification of a new command variant without running it.

Choose a Boolean value: true or false.

### QS10 · Recognize legacy PS5.1 illustrative coverage limits

Difficulty: Intermediate · Recommended seniority: Senior · Format: True or false.

Curriculum references: [Foreground and background jobs](../../modules/m04/jobs/README.md)

The M04 Windows PowerShell 5.1 background-job illustration is documentary only and does not earn native job-practice credit.

Choose a Boolean value: true or false.

### QS11 · Return the exact expected digest classification token from supplied evidence

Difficulty: Advanced · Recommended seniority: Senior · Format: Exact text.

Curriculum references: [Archives and integrity](../../command-reference/archive-integrity/README.md)

A fictional SHA-256 tool exits 0 but observed digest differs from independently expected digest. Classification tokens are MATCH, MISMATCH, MISSING. Enter only the exact applicable uppercase token.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

### QS12 · Return the exact fail-closed decision token from a fixed trace

Difficulty: Advanced · Recommended seniority: Senior · Format: Exact text.

Curriculum references: [Reproducible CLI workflows](../../modules/m06/reproducibility/README.md)

Fictional trace: expected two exact inputs, observed an extra unexpected entry before any mutation. Decision tokens are PROCEED, HOLD. Enter only the exact uppercase fail-closed token.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

## Answer key

**QS01 · Answer:** C.

C establishes ownership and actual exit. A does not prove ownership; B proves a request only; D risks PID reuse and does not prove exit. Never stop unrelated processes.

**QS02 · Answer:** A.

A limits the conclusion to the fictional local observation. B needs external evidence; C cannot be inferred from one connection; D contradicts the explicit loopback binding.

**QS03 · Answer:** D.

D separates semantic contract from transport. A ignores syntax; B conflates aliases with external tools; C transfers evidence without execution. Keep GNU/BSD and 5.1/7 distinctions.

**QS04 · Answer:** B.

B preserves exact valid state and rejects ambiguity. A breaks no-write repeat; C violates preview; D mistakes existence for correctness. No hostile-concurrency guarantee follows.

**QS05 · Answer:** A.

A distinguishes schema and transport without assuming optional tools. C breaks quoted CSV; B coerces types; D ignores JSON structure.

**QS06 · Answer:** C.

C checks each phase on the same retained child: readiness, the cooperative stop request, actual exit, and cleanup as separate evidence. A natural exit without a stop request shows completion only, not the full supervised lifecycle. B conflates existence and readiness; A substitutes text for exit; D targets unrelated processes.

**QS07 · Answer:** D.

D fails closed on divergence. A misses same-size changes; B confuses successful computation with equality (including certutil); C destroys source evidence.

**QS08 · Answer:** B.

B protects prior result and preserves failure status. A destroys state prematurely; C masks failure; D expands cleanup beyond ownership. Single writer is assumed, not hostile-concurrency atomicity.

**QS09 · Answer:** false.

False: evidence must identify the exact executed variant, environment and outcome; a label or unrelated success cannot transfer credit. True overstates coverage.

**QS10 · Answer:** true.

True: the approved exception instructs reading without executing on 5.1; use PowerShell 7 for that practical job example under safety conditions. False erases the explicit exception.

**QS11 · Answer:** `MISMATCH`.

The observed digest exists but differs; successful computation is not equality. MATCH requires equal values; MISSING requires absent guarded target. These are exercise labels, not native exit codes.

**QS12 · Answer:** `HOLD`.

Unexpected inventory invalidates the precondition; preserve state and stop for review. PROCEED would accept an unverified change. The token is a decision label, not a process exit code.

## Navigation

[Guide](../../README.md) · [Previous: Mid-level quizzes](../mid/README.md) · [Next: Practical challenges](../../challenges/README.md)
