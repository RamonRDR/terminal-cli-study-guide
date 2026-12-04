# Logging and observability

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Record useful diagnostic events without sensitive data

## Prerequisites

[Error handling](../error-handling/README.md)

## Concepts

Observability answers what happened, whether it succeeded and which logical stage failed. A useful event has a stable name, category and outcome; timestamps or run IDs can help in real systems but must not reveal personal data. stdout is the result channel and stderr can carry bounded diagnostics; a message on stderr is not itself an exit status.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Verify the absolute path, all parent components and trusted interpreter. Save only the fixed example as a new regular, single-link script (ASCII, LF for POSIX, CRLF for CMD). Run it in its verified matching interpreter, in a separate noninteractive process without personal profiles or AutoRun; wait and inspect status immediately. Do not change execution policy; if preconditions fail, read only. These examples are instructional, not native M05 evidence. See [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

The fictional operation succeeds and emits a fixed event on stderr followed by a fixed result on stdout. Capture the channels separately if the training environment supports it; otherwise predict their contents on paper. Compare with the explicit failure from the preceding lesson.

Bash / Zsh:

```bash
printf '%s\n' 'event=completed category=demo' >&2
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
>&2 echo event=completed category=demo
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
[Console]::Error.WriteLine('event=completed category=demo')
Write-Output 'ready'
exit 0
```

## Expected results

stdout contains `ready`; stderr contains `event=completed category=demo`; exit zero. Each channel has one line. A nonempty diagnostic channel is permitted for this particular documented contract, not for every script.

## Common errors

Do not merge streams before verifying their roles, dump the environment or record raw exception messages. Do not infer success from a completed event without status. PowerShell warning, verbose and information streams are not simply identical to native stderr.

## Safety

Use fixed fictional categories and bounded records. Never log credentials, tokens, raw paths, host/user names, full environment or arbitrary input. Keep any training captures private, and clean only verified owned artifacts. No external logging service.

## Guided activity

Build a three-column table of event, result and status for this success and the previous failure. Decide what minimal information a maintainer needs without exposing any machine data.

## Summary

Log what matters, keep results and diagnostics distinct, preserve status and omit sensitive data.

## Navigation

[Guide](../../../README.md) · [Previous: Error handling](../error-handling/README.md) · [Next: Idempotency and dry runs](../idempotency/README.md)
