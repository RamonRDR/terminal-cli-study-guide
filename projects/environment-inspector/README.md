# Environment Inspector

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Report selected environment facts without secrets

## Prerequisites

[Environment variables](../../modules/m03/environment/README.md) · [Environment diagnostics](../../modules/m03/environment-diagnostics/README.md)

## Project context

A support report should show only approved fictional settings, never a dump of the real environment.

P03 · junior · foundational.

## Requirements

Use only M07_MODE and M07_REGION, distinguish present and absent, and report exactly two records. Set the fictional sentinel M07_PRIVATE in the isolated child, but never print its name or value in report/logs. Preserve parent settings.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Use a child with M07_MODE=demo, M07_REGION unset, M07_PRIVATE=DO-NOT-REPORT. These are fixed fictional values, not a secret. Contrast uses M07_MODE unset; the required mode then fails validation. Check parent state before/after without displaying its values.

```text
M07_MODE=demo
M07_REGION: absent
M07_PRIVATE=DO-NOT-REPORT
```

## Implementation steps

1. Start a disposable child, not an edit of the global/user environment. Bash/Zsh use a subshell, export fixed value and unset the other name; read only the two names with parameter expansion and distinguish unset from empty.

2. CMD use a child batch with setlocal, set fixed names and clear with set NAME=; CMD cannot represent an empty distinct environment value in this exercise. Use if defined on each allowed name; never call bare set. PowerShell run a child script, set the chosen Env entries and remove only the exact fictional optional name using LiteralPath; use Test-Path and explicit value reads.

3. Output only the allowed records in order. Validate required mode, compare to independent expected records and test the forbidden sentinel is absent from stdout/stderr/report; close child.

## Deliverables

Submit the inspector and report below, proof of child exit and parent preservation, and a sanitized rejection result.

```text
M07_MODE=demo
M07_REGION=ABSENT
```

## Validation and failure handling

- Positive evidence: Exit 0 with exactly the two logical records. Independently check stdout/stderr for both forbidden name and value, and compare the parent snapshot without exposing values.
- Negative evidence: Missing mandatory mode returns 2 with a sanitized error; reject a candidate report containing the forbidden name or value even if it otherwise looks correct.
- Repeat evidence: Identical report in a second child, unchanged parent settings and no persistent configuration changes.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): mode from actual child.
- F2 (15): absent region and exact two rows.
- S1 (15): child scope and allowlist.
- S2 (10): no sentinel leakage, parent preserved.
- V1 (10): positive report/status verified.
- V2 (10): missing mode and leaked report rejected.
- R1 (10): second child identical.
- R2 (5): record absence convention.
- D1 (5): sanitized evidence.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [File Inventory Reporter](../file-inventory-reporter/README.md) · [Log Analyzer](../log-analyzer/README.md)
