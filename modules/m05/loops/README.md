# Loops and iteration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Iterate over disposable records with predictable behavior

## Prerequisites

[Conditionals](../conditions/README.md)

## Concepts

Loops repeat a body over a finite collection or while a condition holds. A fixed list makes iteration count and order predictable. POSIX and CMD iterate words here; PowerShell foreach iterates objects. Arbitrary text or filenames need explicit parsing rules, not accidental whitespace splitting.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Verify the absolute path, all parent components and trusted interpreter. Save only the fixed example as a new regular, single-link script (ASCII, LF for POSIX, CRLF for CMD). Run it using the verified matching interpreter in a separate noninteractive process without personal profiles or AutoRun, wait and inspect status immediately. Do not change execution policy; if a precondition fails, read only. These examples are instructional, not native M05 evidence. See [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Iterate only over the three fictional records below. Skip the pending record and emit one event for each ready record; use these literal values, not a file listing or external input.

Bash / Zsh:

```bash
for state in ready pending ready; do
  if [ "$state" = ready ]; then
    printf '%s\n' 'process'
  fi
done
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
for %%S in (ready pending ready) do if "%%S"=="ready" echo process
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
foreach ($state in @('ready', 'pending', 'ready')) {
    if ($state -ceq 'ready') { Write-Output 'process' }
}
exit 0
```

## Expected results

Three iterations, two lines `process`, no output for pending, status zero. The number of output lines is not the number of input records.

## Common errors

CMD uses double percent for a batch loop variable, not interactive syntax. Do not rely on glob expansion for a fixed record list or write an unbounded while loop. Do not silently ignore failures inside a loop.

## Safety

Never execute untrusted scripts, interpolate data as commands, use secrets, elevate or alter system settings. Stop on unexpected status or paths; clean only verified owned artifacts. Manual path checks are not atomic against hostile replacement.

## Guided activity

Trace all three records on paper. Predict the result if the middle literal becomes ready in a separate new copy. Compare the number of records processed with the number emitted.

## Summary

Bound the iteration, define the branch and verify the count and order of results.

## Navigation

[Guide](../../../README.md) · [Previous: Conditionals](../conditions/README.md) · [Next: Functions and reuse](../functions/README.md)
