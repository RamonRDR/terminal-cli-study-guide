# Local application lifecycle

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Plan start, check and stop steps for a disposable local application

## Prerequisites

[Runtime CLI context](../runtime-cli/README.md)

## Concepts

A local application lifecycle includes preparation, start, readiness, check, cooperative stop, confirmed exit and cleanup. Process existence is not readiness, a requested stop is not proof of exit, and a PID alone does not identify an owned process. A finite foreground shell script can illustrate a simple lifecycle without Python.

## Examples

Manual learner alternative without Python: in a verified private workspace and dedicated trusted shell, the matching fixed foreground script below emits three state/result markers then naturally returns. It is a demonstration of a finite state sequence, not an independent background application or an external readiness check. Save as a new regular owned ASCII script with LF for POSIX/PowerShell and CRLF for CMD only if prerequisites in M05 are met; invoke with verified interpreter without policy changes, record its final status; otherwise read only. No background jobs or network.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```bash
printf '%s\n' 'state=ready'
printf '%s\n' 'result=ok'
printf '%s\n' 'state=stopped'
```

```batch
@echo off
echo state=ready
echo result=ok
echo state=stopped
```

```powershell
Write-Output 'state=ready'
Write-Output 'result=ok'
Write-Output 'state=stopped'
```

## Expected results

Three logical lines state=ready, result=ok, state=stopped and successful completion in the fixed foreground example. The markers alone are not external process evidence. The separate S3 harness homologated in Sprint 08 CI used an owned retained direct child, readiness identity, native shell check, cooperative stop, actual exit/status, timeout and cleanup; harness supervision distinct from native observation. No six independent native service managers.

## Common errors

Do not use a fixed sleep as proof of readiness, mistake a printed stop marker for confirmed exit, or stop processes by name or stale PID. The foreground example does not claim service management or background control.

## Safety

Only own disposable direct child; never kill unrelated processes, open listening ports, start persistent services or require elevation. Confirm ownership/identity before any stop; if uncertain stop the exercise, not an arbitrary process. Bounded QA cleanup is not a hostile-code sandbox.

## Guided activity

Draw the states absent, starting, ready, stopping, exited. For each give a distinct observation, timeout and safe response to failure. Compare foreground script markers with the stronger, separately homologated S3 supervision evidence; this exact snippet was not executed by CI. No Python installation needed.

## Summary

Start, observe readiness, stop cooperatively, confirm exit and clean only owned state; markers alone are not proof.

## Navigation

[Guide](../../../README.md) · [Previous: Runtime CLI context](../runtime-cli/README.md) · [Next: Structured data at the CLI](../structured-data/README.md)
