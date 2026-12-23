# File Inventory Reporter

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Produce a reproducible inventory of fictional files

## Prerequisites

[Directory listing](../../modules/m01/listing/README.md) · [File discovery](../../modules/m01/search-files/README.md)

## Project context

A reviewer needs a small inventory that can be compared across machines without exposing absolute user paths.

P02 · junior · foundational.

## Requirements

Enumerate only regular files under data; output relative POSIX-style paths and byte sizes sorted ordinally by path, then count. Reject a missing, extra or incorrectly sized file against the independently supplied expected set.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Zsh, CMD and PowerShell 7. macOS Bash and PowerShell 5.1 documentary only, unverified, no native credit.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Prepare two ASCII regular files without final newline in data: a.txt contains A and demo report.txt contains XYZ. Keep the report outside data but inside the root, or return it to stdout. A separate contrast root adds extra.txt with Q; also test missing or wrong-size input independently.

```text
data/a.txt = A
data/demo report.txt = XYZ
```

## Implementation steps

1. Preflight data and every enumerated item; reject directories or links within this flat fixture. Never split a filename on whitespace.

2. Bash/Zsh enumerate quoted glob entries, inspect with test and wc -c on redirected file input, sort with LC_ALL=C; CMD use dir /b /a-d /on and for /f with delims= on this fixed flat ASCII set, with the for variable size modifier; PowerShell Get-ChildItem -LiteralPath, inspect each FileInfo Length, sort the fixed ASCII paths ordinally.

3. Generate one path|size row per observed file, then count. Check every row against the separate expected records before accepting. A missing or extra item is an error, not a filter to hide it.

## Deliverables

Submit the reporter and the ordered report below (logical lines, LF or CRLF transport), exit status, contrast result and before/after data inventory.

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

## Validation and failure handling

- Positive evidence: Exit 0 only for both exact rows and count 2. Inspect actual file sizes independently; do not construct the report from the expected rows.
- Negative evidence: Unexpected extra.txt, missing file or changed byte count returns 2, no accepted report, unchanged input.
- Repeat evidence: Two valid runs produce identical ordered logical lines and preserve data bytes and modification metadata.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): both observed path and size rows.
- F2 (15): count and deterministic ordering.
- S1 (15): regular-file preflight.
- S2 (10): input and external sentinel preserved.
- V1 (10): independent report comparison.
- V2 (10): missing/extra/wrong size rejected.
- R1 (10): repeat report identical.
- R2 (5): record shell and byte convention.
- D1 (5): clear report and evidence.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Workspace Builder](../workspace-builder/README.md) · [Environment Inspector](../environment-inspector/README.md)
