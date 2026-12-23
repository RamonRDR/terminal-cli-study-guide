# Log Analyzer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Summarize synthetic logs and validate expected results

## Prerequisites

[Filtering text](../../modules/m02/filter-text/README.md) · [Sorting and transformation](../../modules/m02/transform-text/README.md) · [Logging and observability](../../modules/m05/logging/README.md)

## Project context

An operations team needs severity totals from a tiny synthetic log, not analysis of real production logs.

P04 · mid-level · intermediate.

## Requirements

Accept exactly records with grammar LEVEL|event, LEVEL one of INFO/WARN/ERROR, event one or more ASCII lowercase letters or underscores. No blanks, extra separators or arbitrary whitespace. Count by exact level, order INFO/WARN/ERROR, and reject malformed records before accepting a report.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Zsh, CMD and PowerShell 7. macOS Bash and PowerShell 5.1 documentary only, unverified, no native credit.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Prepare events.log with these four logical records and a final newline. Use LF on POSIX and CRLF on CMD if needed. Contrast appends BROKEN|retry or replaces a record with an extra separator; also test a valid but wrong count.

```text
INFO|task_started
WARN|retry_requested
ERROR|task_failed
INFO|task_finished
```

## Implementation steps

1. Read every logical line without dropping blank records, validate grammar and count only after validation. Bash/Zsh use awk with an anchored regular expression and exact first field, LC_ALL=C; PowerShell Get-Content -LiteralPath with -cmatch and exact split fields.

2. For CMD use findstr /r /x /v with three patterns for invalid nonmatching lines, additionally detect blank physical lines and compare record counts (for /f alone skips blanks). Use exact full-line patterns per level and count matching lines; check FINDSTR statuses, including no matches versus error. Do not pass input as executable batch syntax; this fixed ASCII fixture is not a general hostile-log parser.

3. Emit the three counters in the specified order only after validating the entire input. Compare against independent fixed expected counters. Keep source bytes and status record.

## Deliverables

Submit the analyzer, three ordered counts below, status, malformed and semantic contrast results, and unchanged source evidence.

```text
INFO=2
WARN=1
ERROR=1
```

## Validation and failure handling

- Positive evidence: Exit 0 only after exact grammar and counts 2/1/1; compare report independently against the four-record fixture.
- Negative evidence: Malformed input or grammatically valid but divergent count returns 2, no accepted summary; source remains unchanged.
- Repeat evidence: Same summary and unchanged source bytes on two valid runs; no timestamp-dependent output.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

After your own attempt, compare it with the [reference solution](solution/README.md).

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): strict grammar over every record.
- F2 (15): three exact observed counts.
- S1 (15): safe fixed input handling.
- S2 (10): source and sentinel preserved.
- V1 (10): independent expected count check.
- V2 (10): malformed and semantic contrast rejected.
- R1 (10): repeat summary identical.
- R2 (5): record newline/command distinctions.
- D1 (5): clear analyzer and evidence.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Environment Inspector](../environment-inspector/README.md) · [Backup & Restore Utility](../backup-restore-utility/README.md)
