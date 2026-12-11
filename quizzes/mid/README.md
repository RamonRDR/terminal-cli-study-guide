# Mid-level quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Assess workflow reasoning and troubleshooting

## Prerequisites

[Troubleshooting workflow](../../modules/m04/troubleshooting/README.md) · [Script structure](../../modules/m05/script-basics/README.md)

## Instructions

Answer before consulting the public answer key. Each correct answer earns one point, otherwise zero; report x/12. Single-choice answers are stable option IDs, Boolean answers are actual true/false values, and text answers match an accepted string exactly. No shell execution, AI grading or career certification is implied.

## Questions

### QM01 · Separate stdout, stderr and exit status

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Input and output streams](../../modules/m02/streams/README.md)

A fictional child emits `ready` on stdout, `warning` on stderr, and exits 0. What can be concluded?

- A. The stderr line proves failure.
- B. The three observations are distinct; exit 0 alone does not prove the result contract.
- C. Stdout contains the exit code.
- D. Discard stderr in all cases.

### QM02 · Choose a text or object pipeline without assuming equivalence

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Pipelines and objects](../../modules/m02/pipelines/README.md)

A PowerShell cmdlet emits file objects. You need numeric length filtering before formatting. Which approach preserves types?

- A. Parse the displayed table with a text filter.
- B. Treat every pipeline as raw stdin bytes.
- C. Apply property filtering before display formatting; use a separate text adapter for native tools.
- D. Sort the formatted headings instead of values.

### QM03 · Distinguish literal, anchored and case-sensitive matches

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Filtering text](../../modules/m02/filter-text/README.md)

In a fictional file with lines `red`, `redwood`, `RED`, choose the Bash/GNU grep invocation matching only the exact lowercase line `red`.

- A. `grep -Fx 'red' records.txt`
- B. `grep -F 'red' records.txt`
- C. `grep -Fix 'red' records.txt`
- D. `grep -E '^red' records.txt`

### QM04 · Diagnose BOM, LF/CRLF and encoding differences

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Encoding and line endings](../../modules/m02/encoding/README.md)

Two files display `café` identically, but one has UTF-8 BOM and CRLF, the other no BOM and LF. Which diagnosis is justified?

- A. Identical screen rendering proves identical bytes.
- B. CRLF means the file cannot contain UTF-8.
- C. BOM is part of the visible word in every decoder.
- D. Inspect bytes separately from decoded logical text; BOM and line endings can change the digest.

### QM05 · Diagnose PATH precedence using controlled evidence

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [PATH and resolution](../../modules/m03/path-variable/README.md)

In a disposable child, two trusted fictional PATH fixtures have the same command name. Which experiment demonstrates precedence?

- A. Read PATH once and infer execution.
- B. Modify the permanent user PATH.
- C. Reverse only fixture order in two controlled children; verify exact resolution and actual distinct output.
- D. Run the first unknown program found.

### QM06 · Predict child inheritance and parent preservation

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Variables and scope](../../modules/m03/variable-scope/README.md)

In Bash, parent has exported `TRAIN_MODE=alpha`; a separate child changes it to `beta` and exits. What does the parent retain?

- A. `beta`, because child writes back automatically.
- B. `alpha`; child inherited a copy of the environment.
- C. The variable disappears from the parent.
- D. Both values in one environment variable.

### QM07 · Distinguish missing command, missing path and denied access

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Error diagnostics](../../modules/m04/error-diagnostics/README.md)

Three fictional traces show failed command lookup, absent regular-file path and a verified access denial. How should they be diagnosed?

- A. Classify separately using lookup, path/type and access evidence.
- B. All mean permission denied.
- C. All mean command not found.
- D. The latest status alone establishes the cause.

### QM08 · Select an argument-validation and explicit failure contract

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Arguments and input](../../modules/m05/script-arguments/README.md)

A finite script accepts exactly one fixed token `demo`. Which contract is appropriate?

- A. Use the first argument without checking its literal value or whether extra arguments exist.
- B. Accept any number of arguments and always exit 0.
- C. Print success even when validation fails.
- D. Validate count and literal value first; return explicit nonzero and diagnostic on rejection.

### QM09 · Reject equivalence of Unix mode, Windows attribute and ACL

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Permissions and access](../../modules/m04/permissions/README.md)

A Unix mode bit, the Windows read-only attribute and a Windows ACL are interchangeable evidence of effective access.

Choose a Boolean value: true or false.

### QM10 · Recognize that a paper schedule is not an installed task

Difficulty: Foundational · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Scheduling concepts](../../modules/m05/scheduling/README.md)

A paper decision table for a fictional recurring job is documentary evidence, not proof that a scheduler task was installed.

Choose a Boolean value: true or false.

### QM11 · Return exact count for a fixed fictional record set

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Exact text.

Curriculum references: [Sorting and transformation](../../modules/m02/transform-text/README.md)

Fictional records are `beta`, `alpha`, `beta`, `gamma`. Enter the exact decimal count of complete case-sensitive `beta` records, no whitespace.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

### QM12 · Return exact status of a fixed failure trace

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Exact text.

Curriculum references: [Error handling](../../modules/m05/error-handling/README.md)

A fictional Bash function returns 7; the caller immediately saves `rc=$?`, logs a message successfully, then `exit "$rc"`. Enter the final decimal status, no whitespace.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

## Answer key

**QM01 · Answer:** B.

B keeps both streams and status; compare all with expected values. A treats a diagnostic as status; C confuses content with metadata; D hides evidence.

**QM02 · Answer:** C.

C retains properties and distinguishes native text transport. A loses reliable property structure; B ignores object pipelines; D compares presentation, not numeric values.

**QM03 · Answer:** A.

A uses fixed string and whole-line match, case-sensitive by default. B includes redwood; C includes RED; D anchors only the start, including redwood. Use trusted grep and verified fixture.

**QM04 · Answer:** D.

D distinguishes encoding, transport and content. A ignores byte differences; B confuses line endings with encoding; C assumes identical decoder behavior.

**QM05 · Answer:** C.

C controls one variable and verifies actual selection. A lacks invocation evidence; B changes persistent settings; D trusts unknown code. Use known fixtures only.

**QM06 · Answer:** B.

B reflects process isolation. A assumes child-to-parent propagation; C assumes deletion; D invents a combined value. CMD setlocal and PowerShell scope are not identical syntax.

**QM07 · Answer:** A.

A distinguishes independent causes with immediate evidence. B and C collapse distinct conditions; D may use a stale status or a code without causal meaning.

**QM08 · Answer:** D.

D separates accepted input and rejection before effects. A accepts an invalid literal or extra arguments; B hides invalid input; C creates false success. Shell transport differs, so specify the interpreter.

**QM09 · Answer:** false.

False: each represents different metadata or access policy; effective access requires identity and context. True incorrectly equates them.

**QM10 · Answer:** true.

True: scheduling in M05 is documentary only; no persistent task is installed. False confuses planning with execution.

**QM11 · Answer:** `2`.

Two records equal beta. Four is total lines and one is distinct beta values, not occurrence count.

**QM12 · Answer:** `7`.

Saved rc preserves failure; logging success does not change the saved value. Zero would mask the original failure.

## Navigation

[Guide](../../README.md) · [Previous: Junior quizzes](../junior/README.md) · [Next: Senior quizzes](../senior/README.md)
