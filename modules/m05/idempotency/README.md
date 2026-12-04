# Idempotency and dry runs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design repeatable operations and preview effects

## Prerequisites

[Logging and observability](../logging/README.md)

## Concepts

An idempotent operation reaches an intended state; repeating it from that state adds no unintended change. A dry run predicts effects without applying them. Existence alone does not establish correct content or ownership. Prefer create-if-absent for a fixed training fixture, reject conflicting state, and verify the intended bytes before declaring no change.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Verify the absolute path, all parent components and trusted interpreter. Save only the fixed example as a new regular, single-link script (ASCII, LF for POSIX, CRLF for CMD). Run it in its verified matching interpreter, in a separate noninteractive process without personal profiles or AutoRun; wait and inspect status immediately. Do not change execution policy; if preconditions fail, read only. These examples are instructional, not native M05 evidence. See [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

The following scripts model the decision only: state is a fixed fictional observation, not a filesystem probe. Start with absent and dry mode. In separately created copies change mode to apply and then state to ready; this simulates transitions without writing a fixture. A conflict must reject even in dry mode. The actual create-if-absent exercise below uses an editor and manual verified state, not these model scripts as filesystem guards.

Bash / Zsh:

```bash
state=absent
mode=dry
if [ "$state" = ready ]; then
  printf '%s\n' unchanged
elif [ "$state" != absent ]; then
  printf '%s\n' conflict >&2; exit 2
elif [ "$mode" = dry ]; then
  printf '%s\n' would-create
else
  printf '%s\n' plan-create
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=absent"
set "mode=dry"
if "%state%"=="ready" goto unchanged
if not "%state%"=="absent" goto conflict
if "%mode%"=="dry" (echo would-create) else (echo plan-create)
exit /b 0
:unchanged
echo unchanged
exit /b 0
:conflict
>&2 echo conflict
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
$state = 'absent'
$mode = 'dry'
if ($state -ceq 'ready') { Write-Output 'unchanged' }
elseif ($state -cne 'absent') {
    [Console]::Error.WriteLine('conflict'); exit 2
} elseif ($mode -ceq 'dry') { Write-Output 'would-create' }
else { Write-Output 'plan-create' }
exit 0
```

## Expected results

Absent/dry emits `would-create`; absent/apply emits `plan-create`; ready emits `unchanged`; all three exit zero. Conflict emits `conflict` on stderr and exits 2. No model invocation changes files. In the separate manual fixture activity, first apply creates exactly one file and the second does nothing.

## Common errors

A preview that creates files is not a dry run. Do not overwrite existing content, append on every run, trust a model variable as actual filesystem evidence or treat every existing path as success. Do not promise atomic safety from manual prechecks.

## Safety

For the separate fixture activity use only a fresh private verified workspace without concurrent writers. Check every parent, absence of the fixed target (including dangling links), regular single-link ownership after creation and exact bytes. Reject links, reparse points, unexpected paths/content and uncertain state; do not overwrite, move or delete them. If checks cannot be established, do the paper exercise only. Clean up only the verified owned fixture and script, never recursively.

## Guided activity

In a separate empty verified workspace, choose fixed `note.txt` and desired ASCII bytes `ready` without newline. Record inventory and verify target absent. Dry run: record would-create without opening an editor or writing anything; compare inventory. Apply once: create only the absent target with an editor able to save exactly those bytes, verify regular single-link identity and bytes using the prior filesystem lessons. Record inventory. Repeat: recheck the same identity and bytes; if correct, record unchanged without writing. If different, stop without mutation. Compare all three snapshots; clean up only the known verified fixture. This is a manual demonstration; future S4 will test native effects separately.

## Summary

Preview without mutation; apply only to verified expected state, then repeat without unnecessary writes.

## Navigation

[Guide](../../../README.md) · [Previous: Logging and observability](../logging/README.md) · [Next: Scheduling concepts](../scheduling/README.md)
