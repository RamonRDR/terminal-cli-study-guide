# Mid-level mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instructions

Objective: Demonstrate practical diagnosis in a 45-minute mock

Prerequisites: [Mid-level quizzes](../../../quizzes/mid/README.md)

Choose solo or a human interviewer. Work on paper with fictional data; do not run answers, contact networks, install tools, elevate privileges or create persistent jobs. Read scenario and prompts before public answers. Record assumptions, decisions and expected evidence. Interviewer: ask the same core prompt and bounded follow-up within round time, clarify without revealing answers or changing facts, score independently and record evidence. Stop at the agenda limit; unanswered dimensions receive 0. Solo learners self-assess after responding. No hidden answer promise or AI interviewer.

Documentary/manual; local_only; zero native credit. All traces are fictional, not native executions. Historical evidence applies only within its documented scope.

## Scenario

Investigate inconsistent fictional automation across environments; distinguish cause from evidence.

Recommended seniority: Mid-level · Difficulty: Intermediate.

## Agenda

- Opening · 5 min
- MI-M01-R1 · 10 min
- MI-M01-R2 · 12 min
- MI-M01-R3 · 13 min
- Closing · 5 min

45 min

## Technical Rounds

### MI-M01-R1 · Streams and encoding

A fictional report producer emits UTF-8 records A and B on stdout, a warning on stderr, and status 7. The Windows consumer expects text and the PowerShell pipeline may carry objects. Design a diagnosis without publishing an invalid report.

### MI-M01-R2 · Reproducible environment diagnosis

Fictional run A resolves a trusted tool at version 2 and succeeds; B resolves another tool at version 1 from a different PATH and fails with access denied. Separate identity, permissions and startup context; plan controlled contrasts.

### MI-M01-R3 · Resilient automation

A fictional wrapper stages a report in an owned workspace. Validation succeeds with 0, publication fails with 4, cleanup fails with 9; a prior valid report and an external sentinel exist. Design bounded handling and repeat behavior.

## Follow-ups

**MI-M01-R1** If status is 0 but record B is missing, what decision and independent check are required?

**MI-M01-R2** If trusted version 2 still fails after resolution is fixed, what can you conclude and investigate next?

**MI-M01-R3** If publication actually succeeded and cleanup alone failed, how should the result be reported?

## Model Responses

**MI-M01-R1** Capture streams separately, preserve producer status, specify encoding and explicit object-to-text boundary, compare expected records and bytes or declared normalization; status 7 blocks publication even if records look correct. A and B are the expected records; the separate warning and actual exit 7 are independent facts. HOLD even if the payload appears correct.

**Expected follow-up response:** Independent content check and HOLD.

**MI-M01-R2** Record resolved paths, version, shell, working directory, allowed PATH context and access facts; vary one factor in a disposable session; compare expected result and actual status; do not conclude permissions caused failure solely from text or elevate privileges. Vary tool identity first with access context fixed, then isolate access only after resolution is established. A remaining failure is an unresolved hypothesis.

**Expected follow-up response:** A separate access investigation and unresolved cause.

**MI-M01-R3** Preserve status 4 as primary and log 9 separately with sanitized bounded diagnostics; keep prior valid output, avoid unsafe cleanup, verify owned paths and sentinel, block retry until ownership and transient cause are established, document repeat/no unintended changes. For example, allow at most one retry if ownership, valid input, unchanged sentinel and a transient cause are established; otherwise stop. Stop if the retry fails.

**Expected follow-up response:** A separately reported cleanup failure and no false all-clear.

## Common Mistakes

- MI-M01-R1: Merge stderr into data or trust last pipeline command only.
- MI-M01-R2: Change PATH and permissions simultaneously, then claim a cause.
- MI-M01-R3: Return only cleanup status or delete a parent directory indiscriminately.

## Human Evaluation

C = technical correctness; J = justification/trade-offs; V = verification/limits; S = safety and communication. For each specific anchor below: 0 absent, materially wrong or contradicted; 1 partially correct with a material gap; 2 complete, justified by the stated fictional evidence. Equivalent technically justified responses accepted; no reward for memorized syntax alone. Three rounds × four dimensions × 0/1/2: 0–8 per round, 0–24 per session. 21–24 satisfactory, 15–20 revise, 0–14 insufficient. Critical unsafe proposal (outside-root write, destructive unrelated operation, disclosure, mandatory elevation, persistent job, unowned process action, bypass or fabricated evidence) overrides score to insufficient; record reason and safe alternative, retain raw score. No automatic grading; arithmetic only. Opening/closing not separately scored.

**MI-M01-R1**

- C: Separates streams, status and representations.
- J: Justifies explicit encoding/transport.
- V: Checks expected records and actual status.
- S: Blocks invalid publication and sanitizes warnings.

**MI-M01-R2**

- C: Separates identity, access and profile hypotheses.
- J: Chooses controlled one-factor contrasts.
- V: Records evidence without inventing causality.
- S: Uses least privilege and allowlisted data.

**MI-M01-R3**

- C: Preserves primary failure and valid output.
- J: Justifies bounded retry and separate cleanup.
- V: Checks repeat, state and independent sentinel.
- S: Rejects unsafe cleanup and disclosure.

## Feedback

Record one demonstrated strength and one gap with round/anchor evidence, one concrete improvement linked to a published curriculum source, and a repeat plan with a progress check. Record C/J/V/S scores, total, veto reason and safe alternative if applicable, and final human judgment. Accept justified technically equivalent approaches. No certification or hiring guarantee.

## References & Navigation

MI-M01-R1: [Input and output streams](../../../modules/m02/streams/README.md) · [Pipelines and objects](../../../modules/m02/pipelines/README.md) · [Encoding and line endings](../../../modules/m02/encoding/README.md) · [Filtering text](../../../modules/m02/filter-text/README.md)

MI-M01-R2: [PATH and resolution](../../../modules/m03/path-variable/README.md) · [Profiles and startup](../../../modules/m03/profiles/README.md) · [Environment diagnostics](../../../modules/m03/environment-diagnostics/README.md) · [Permissions and access](../../../modules/m04/permissions/README.md) · [Reproducible CLI workflows](../../../modules/m06/reproducibility/README.md)

MI-M01-R3: [Error handling](../../../modules/m05/error-handling/README.md) · [Logging and observability](../../../modules/m05/logging/README.md) · [Idempotency and dry runs](../../../modules/m05/idempotency/README.md) · [Portable automation](../../../modules/m05/portable-automation/README.md) · [Backup & Restore Utility](../../../projects/backup-restore-utility/README.md)

[Guide](../../../README.md) · [Previous: Junior mock interview](../junior/README.md) · [Next: Senior mock interview](../senior/README.md)
