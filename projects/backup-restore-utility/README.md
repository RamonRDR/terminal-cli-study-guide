# Backup & Restore Utility

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Back up and restore fictional data with integrity checks

## Prerequisites

[Copying and moving](../../modules/m01/copy-move/README.md) · [Idempotency and dry runs](../../modules/m05/idempotency/README.md)

## Project context

Practice restore verification without touching a real backup, archive or user directory.

P05 · mid-level · intermediate.

## Requirements

Use separate source, backup and restored directories. Copy only the two known regular files after checking the complete source inventory. Verify backup before restoring; refuse an occupied or wrong-type destination; compare inventory and bytes at each stage.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Zsh, CMD and PowerShell 7. macOS Bash and PowerShell 5.1 documentary only, unverified, no native credit.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Source contains a.txt with ABC (3 bytes) and demo report.txt with READY (5 bytes), ASCII without final newline. Backup and restored must be absent initially. Contrast one uses a separate backup with a.txt changed to ABD (same length); contrast two has restored occupied with KEEP.

```text
source/a.txt = ABC
source/demo report.txt = READY
```

## Implementation steps

1. Preflight all destinations and source names/types before creating anything. Use separate private roots for positive and contrast cases. Establish the expected fixture bytes independently.

2. Bash/Zsh use mkdir and cp on each quoted file, then cmp for binary equality; CMD use md, copy /b with exact quoted filenames and fc /b, checking status; PowerShell New-Item and Copy-Item -LiteralPath with checked destination, then compare byte arrays or SHA-256 with Get-FileHash. Never use a recursive wildcard copy or restore into source.

3. Verify the backup inventory and bytes before creating restored; copy the two verified files and compare restored with source and expected fixture. Repeat verification only, not a destructive overwrite; if a repeated invocation finds exact valid artifacts, report already verified.

## Deliverables

Submit utility, inventories of all three roots, binary comparison evidence and positive/negative statuses; expected each directory has exactly a.txt and demo report.txt with original bytes.

## Validation and failure handling

- Positive evidence: Exit 0 when source, backup and restored inventories match the fixed expected names and bytes. Independently compare actual source, backup and restored bytes, not just equal lengths.
- Negative evidence: Same-size ABD corruption returns 2 before restored is created; occupied restored returns 2 and KEEP remains unchanged. Never overwrite source or the occupied destination.
- Repeat evidence: Reverify the exact existing backup and restored without copying again; source and both valid artifacts retain bytes and modification metadata.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): backup exact bytes/inventory.
- F2 (15): restored exact bytes/inventory.
- S1 (15): separate verified paths.
- S2 (10): source/conflict/sentinel preserved.
- V1 (10): actual binary oracle.
- V2 (10): same-length corruption and occupied destination rejected.
- R1 (10): repeat unchanged.
- R2 (5): record comparisons and shell.
- D1 (5): clear recovery instructions.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Log Analyzer](../log-analyzer/README.md) · [Local Application Runner](../local-application-runner/README.md)
