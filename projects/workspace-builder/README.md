# Workspace Builder

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build and verify a disposable directory structure

## Prerequisites

[Safe practice workspace](../../modules/m00/safe-workspace/README.md) · [Creating files and directories](../../modules/m01/create-files/README.md)

## Project context

A teammate needs a predictable starter workspace, not an installer or a cleanup utility. Build it inside a newly created private laboratory.

P01 · junior · foundational.

## Requirements

Create exactly three directories under the workspace root and one regular file. If the exact verified workspace already exists, report success without writing; reject a partial, occupied or wrong-type destination before any write.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Use a fresh root, with no children, and the tree below. The file is ASCII READY with no trailing newline, exactly five bytes. For the conflict test use a separate fresh root with a regular file named output containing KEEP (four bytes).

```text
input/
input/demo report.txt = READY
output/
logs/
```

## Implementation steps

1. Inspect the root and all entries before choosing the create or repeat branch. Accept only an empty root or the exact verified target; a partial match is a conflict.

2. On Bash/Zsh use test, mkdir, and printf with a quoted literal path and noclobber for the new file. On CMD use if exist, dir, md and the documented set /p no-newline idiom with NUL input; in a private single-writer root first prove absence and check actual bytes, not the status of set /p alone. On PowerShell use Get-Item, New-Item and FileStream CreateNew or a checked exclusive creation, writing ASCII bytes.

3. Verify all three directories, the single regular file and five bytes. Record the inventory before and after the second run; no new write on the repeat path.

## Deliverables

Submit the shell-specific builder, the four relative entries, READY byte evidence, both run statuses and a separate conflict report.

## Validation and failure handling

- Positive evidence: First and repeat exit 0; input/, output/, logs/ are directories; input/demo report.txt is the only file, READY exactly. Compare to the fixed tree, not the builder's own success message.
- Negative evidence: Conflict root exits 2 before creating any child; output remains the four-byte regular file KEEP and nothing else appears.
- Repeat evidence: Same tree, file bytes and modification metadata after the repeat; no overwrite or truncation.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): exact directories.
- F2 (15): exact file bytes.
- S1 (15): root/type preflight.
- S2 (10): conflict and external sentinel preserved.
- V1 (10): positive inventory/status checked.
- V2 (10): conflict status 2 checked.
- R1 (10): second run unchanged.
- R2 (5): record shell and fixture.
- D1 (5): clear builder and evidence.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [File Inventory Reporter](../file-inventory-reporter/README.md)
