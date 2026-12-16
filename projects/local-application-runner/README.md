# Local Application Runner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reproduce a local application run with a Python-independent alternative

## Prerequisites

[Local application lifecycle](../../modules/m06/local-app/README.md) · [Error handling](../../modules/m05/error-handling/README.md)

## Project context

Reproduce a finite local application run, including a failing invocation. This is a CLI entry-point exercise, not a server or an HTTP API.

P06 · mid-level · intermediate.

## Requirements

Implement the shell-only route with the fixed input demo and the contrast bad; emit result=DEMO on stdout with exit 0, or error=invalid-input on stderr with exit 7 and no success output. The optional stdlib Python route provides equivalent Junior Python Backend evidence, never a dependency of the shell route.

Native slots verified by representative fixed cases in Sprint 09 CI: Linux Bash, macOS Bash/Zsh, CMD, PowerShell 5.1/7.

Learner examples stay manual: Sprint 09 CI verified separate representative fixed cases for the native slots above, not these exact snippets. Git Bash, WSL and terminal emulators are not certified by these examples. No Python or Git required for shell practice.

## Safe workspace and fixtures

Follow the Safe workspace prerequisite: create a unique disposable root under a trusted temporary directory, record its identity and confirm the current directory. Use only your own fixed paths and fictional files; inspect every destination and its ancestors for type, links, junctions/reparse points and unexpected entries. Stop on uncertainty; never elevate, install, access network or modify user/system data. Keep a separate fictional sentinel outside the root; never write or remove it. Work as a single writer, no guarantee against hostile concurrent changes. For fixed commands resolve trusted executables first; use bounded execution and output (10 seconds per learner invocation, 64 KiB maximum captured output). No real credentials, arbitrary inputs or Markdown execution.

Save only the matching script below as a new regular file in the private root (app.sh, app.cmd or app.ps1); optional app.py separately. Fixed ASCII arguments only, no external input, no network or ports. Resolve and trust the interpreter before use; do not change machine execution policy.

```text
good input: demo
contrast input: bad
stdout good: result=DEMO
stderr contrast: error=invalid-input
```

## Implementation steps

1. Save the matching script, then execute it in a separate foreground child with each fixed argument; no background service. For Bash or Zsh use the verified shell executable with app.sh demo, then app.sh bad; record $? immediately after each.

2. For CMD launch a child cmd /d /c app.cmd demo or bad from the private root, record ERRORLEVEL immediately. CMD variant is limited to the two fixed arguments; never feed arbitrary user text to batch parsing. For PowerShell launch the verified powershell.exe or pwsh executable with -NoProfile -File app.ps1 demo or bad; record LASTEXITCODE immediately. If local policy blocks the file, report the limitation instead of changing policy. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

3. Optionally run a verified Python 3 executable with app.py demo and app.py bad; compare stdout, stderr and status with shell route. Record interpreter version, exact command, exit and elapsed time, never claim an API/backend service was tested. Sprint 09 CI ran one separate supplementary positive/negative Python group per OS, not this exact learner run.

```bash
# app.sh (also Zsh)
if [ "$#" -eq 1 ] && [ "$1" = demo ]; then
    printf '%s\n' 'result=DEMO'
    exit 0
fi
printf '%s\n' 'error=invalid-input' >&2
exit 7
```

```bat
@echo off
setlocal
if "%~1"=="demo" if "%~2"=="" (
    echo result=DEMO
    exit /b 0
)
>&2 echo error=invalid-input
exit /b 7
```

```powershell
param([string]$Mode)
if ($args.Count -eq 0 -and $Mode -ceq 'demo') {
    [Console]::Out.WriteLine('result=DEMO')
    exit 0
}
[Console]::Error.WriteLine('error=invalid-input')
exit 7
```

```python
import sys

if sys.argv[1:] == ["demo"]:
    print("result=DEMO")
    raise SystemExit(0)
print("error=invalid-input", file=sys.stderr)
raise SystemExit(7)
```

## Deliverables

Submit the shell script and a transcript of both invocations with separate stdout, stderr, status and actual termination; optionally provide the Python variant and equivalent transcript for Junior Python Backend.

## Validation and failure handling

- Positive evidence: Actual child terminates with 0, stdout exactly one logical line result=DEMO, stderr empty; compare independent expected values. Check process completion within a 10-second local deadline.
- Negative evidence: Fixed bad argument terminates with 7, stdout empty, stderr exactly error=invalid-input. Timeout, unexpected status or stream mismatch is failure, not pass; stop only the retained own child if needed.
- Repeat evidence: Repeat demo and verify same logical output/status and unchanged script bytes; no lingering child or service. Python supplemental results do not add shell slot credit.

Record exact observed status, stdout/stderr as applicable, expected vs actual values, and before/after inventory. Any unexpected result is failure; do not assert success from the exit code alone. Synthetic oracle fixtures do not count as native executions.

## Rubric and cleanup

Functional 35 / Safety 25 / Validation 20 / Reproducibility 15 / Documentation 5.

- F1 (20): shell-only positive actual output.
- F2 (15): shell-only contrast and actual termination.
- S1 (15): bounded own child, no network.
- S2 (10): workspace/sentinel and no persistent process.
- V1 (10): independent status/stream verification.
- V2 (10): intentional failure and timeout handling.
- R1 (10): repeat shell evidence unchanged.
- R2 (5): record interpreter version and commands.
- D1 (5): document optional Python path and evidence format.

Score: 80–100 pass, 60–79 revision, 0–59 insufficient. Each numbered item earns its listed points only when its check is evidenced, otherwise zero; category sums give concrete partial credit. Critical safety violation (outside-root write, disclosure, unauthorized deletion/overwrite or persistent process) disqualifies regardless of score. This rubric evaluates the learner, not repository gates.

Cleanup: record and verify ownership and identity again; close any own child, remove only the individually known regular files you created, then remove known empty directories from deepest to root. Never use recursive deletion, wildcard deletion or delete an unexpected replacement. If identity or inventory changed, stop and report HOLD; verify the external sentinel remains intact. Exclude atime/runtime caches from state comparisons. A bounded direct child is not a hostile-code sandbox.

## Navigation

[Guide](../../README.md) · [Backup & Restore Utility](../backup-restore-utility/README.md) · [Cross-platform Health Check](../cross-platform-health-check/README.md)
