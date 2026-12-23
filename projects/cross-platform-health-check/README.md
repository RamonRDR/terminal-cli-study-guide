# Cross-platform Health Check

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare read-only health evidence across supported environments

## Prerequisites

[System and resource information](../../modules/m04/system-info/README.md) · [Portable automation](../../modules/m05/portable-automation/README.md)

## Project context

Produce a small read-only diagnostic for a known local lab; compare meaning across platforms without claiming general machine health.

P07 · senior · advanced.

## Requirements

Report OS family, actual shell/version, resolved trusted tool availability, and verified relative workspace file read. Normalize OS family to linux, macos or windows and the two checks to OK; preserve raw version meaning, not equal strings. No hardware inventory, credentials, hostnames, usernames or network checks.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Zsh, CMD and PowerShell 7. macOS Bash and PowerShell 5.1 documentary only, unverified, no native credit.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Private root contains health.txt with ASCII READY (five bytes, no final newline). Contrast separate root omits health.txt. Use known sh on POSIX or cmd.exe on Windows; do not run any unknown lookup result.

```text
health.txt = READY
```

## Implementation steps

1. Identify actual shell and version: Bash/Zsh version variables and uname -s, CMD ver (Windows build), PowerShell PSVersionTable.PSVersion and Windows family. Avoid uname -a and broad environment dumps. Record only approved normalized fields.

2. Resolve known tool with command -v sh on POSIX, where $PATH:cmd.exe in CMD, or Get-Command cmd.exe -CommandType Application in PowerShell. Compare actual single canonical resolution against independently known trusted system executable; ambiguity/missing is failure. Do not print absolute personal paths in the submitted report.

3. Read health.txt using cat, type or Get-Content -LiteralPath -Raw after regular-file checks. Verify actual bytes READY and current workspace identity. Return a report only after all required checks; report a sanitized nonzero failure otherwise.

## Deliverables

Submit diagnostics and four ordered logical fields: os=actual normalized family, shell=actual shell/version, tool=OK, read=OK; include status and contrast evidence. Compare reports from available platforms without fabricating inaccessible OS results.

## Validation and failure handling

- Positive evidence: Exit 0 only for observed matching OS/version facts, known resolved tool and exact READY read; independent expected platform identity and fixture bytes, not a hardcoded healthy message.
- Negative evidence: Absent health.txt or invalid required tool/version evidence returns 2 without accepted healthy report; no system modification.
- Repeat evidence: Same normalized fields within the same runner and unchanged lab files; cross-platform comparison retains version differences.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): actual OS and shell facts.
- F2 (15): trusted tool and fixed read.
- S1 (15): read-only bounded selection.
- S2 (10): no personal data or external changes.
- V1 (10): independent identity/byte verification.
- V2 (10): missing/invalid evidence rejected.
- R1 (10): repeat stable normalized fields.
- R2 (5): record platform differences.
- D1 (5): clear limitation and report.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Local Application Runner](../local-application-runner/README.md) · [Resilient Automation Pipeline](../resilient-automation-pipeline/README.md)
