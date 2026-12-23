# Resilient Automation Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design a repeatable local workflow with failure handling and verification

## Prerequisites

[Portable automation](../../modules/m05/portable-automation/README.md) · [Professional CLI practices](../../modules/m06/professional-practice/README.md)

## Project context

A small local batch must validate input, stage a result and publish only a verified artifact. Model failure and idempotency, not production orchestration.

P08 · senior · advanced.

## Requirements

Input orders.txt contains two logical rows A|2 and B|3, ASCII with final newline. Validate exact two distinct IDs and single-digit quantities; derive total=5 from actual input, stage one result line, compare independent expected value before publishing result.txt. If an exact valid result exists, repeat without rewriting. Reject any conflicting prior result.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Use the following input. Stage and result.txt initially absent, separate private contrast roots with malformed input or injected fixed failure after staging and before publishing; one contrast starts with verified prior result.txt total=5. External sentinel stays untouched.

```text
A|2
B|3
```

## Implementation steps

1. Preflight source, stage and result paths, require private single writer. Validate every record against anchored grammar, distinct IDs and record count; refuse malformed or unexpected entries. Bash/Zsh use awk with strict field checks and sum, CMD use FINDSTR exact patterns for the two fixed IDs and validated numeric digits, FOR /F with delimiter pipe and set /a only on validated digits (count physical records independently); PowerShell use -cmatch, split and integer conversion after validation. On the ordinary repeat branch, verify input, independently calculated total and the prior valid result before returning 0; do not create stage at all.

2. Write calculated total to a new staging file using checked absence/exclusive creation. Re-read actual staged content and independently compare to total=5. For the fixed injected failure, return 7 after staging and before publishing, remove only owned stage; on existing valid result test failure before the repeat success decision.

3. If no failure and result absent, publish within the same private root by verified rename/move (mv, move, Move-Item -LiteralPath) only after checking destination absence; existing exact result is a no-write success, conflicting result is rejection. Compare final bytes/logical lines and unchanged input, remove only known staging file if still owned. No hostile-concurrency atomicity claim.

## Deliverables

Submit pipeline, fixed input inventory, final result.txt containing one logical line total=5 with final newline, separate status/evidence for first, repeat, invalid input and injected failure with/without prior result.

```text
total=5
```

## Validation and failure handling

- Positive evidence: Exit 0 only after actual sum, staged verification and final verification; compare independent 5 and exact record, input unchanged, staging absent after completion.
- Negative evidence: Malformed or wrong total exits 2; fixed intermediate failure exits 7, no result if absent and prior valid result bytes/metadata unchanged if present. Stage cleaned; conflicting result must not be overwritten.
- Repeat evidence: Second good run exits 0 with same verified result bytes and modification metadata, no rewrite, unchanged input and no stage residue.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): validated actual sum and staged record.
- F2 (15): verified publication and exact final record.
- S1 (15): private guarded paths and ownership.
- S2 (10): prior result/input/sentinel protected.
- V1 (10): independent staged/final oracle.
- V2 (10): malformed/intermediate failure contrast.
- R1 (10): repeat result unchanged and no stage.
- R2 (5): record phase statuses and limits.
- D1 (5): clear workflow and recovery evidence.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Cross-platform Health Check](../cross-platform-health-check/README.md)
