# Stopping disposable processes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Stop only a process created for practice and verify termination

## Prerequisites

[Foreground and background jobs](../jobs/README.md)

## Concepts

Cooperative exit lets a program complete or acknowledge cancellation; a termination request can fail or be asynchronous. TERM is a POSIX request, not a universal graceful guarantee. Windows process termination is not the same signal model. Exit, wait/reap and verified cleanup are separate events. Identity must stay bound to the owned target through the action.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

POSIX Bash/Zsh: repeat the finite sleep and wait from the previous lesson; this is the safe cooperative completion contrast. The syntax `kill -TERM "$verified_owned_pid"` is illustrative only, not a command to run from a saved shell PID: a shell may reap the child and the PID may be reused. A supervisor retaining an unreaped direct-child relationship or stable handle must prove ownership at the effect. If unavailable, do not signal.

CMD cooperative contrast: repeat `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` and immediately `echo %ERRORLEVEL%` from the preceding lesson, in the verified dedicated training session. This fixed child exits itself; /wait returns after it finishes. Do not infer ownership of any unrelated process from this command. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

CMD `taskkill /pid OWNED_PID` and PowerShell `Stop-Process -Id OWNED_PID` are syntax illustrations only, not runnable examples. OWNED_PID is an intentionally nonnumeric placeholder; do not substitute a PID manually. CMD start alone cannot establish ownership; a supervisor needs stable identity/creation information and liveness at the action. No force or tree termination.

**Coverage limitation:** The Windows PowerShell 5.1 controlled job-stop example is a legacy illustration only, not natively verified; read it without executing it on 5.1. Use PowerShell 7 for the owned-job practical activity, subject to all safety preconditions. This does not claim exact lesson snippets were executed by CI.

PowerShell 7 owned-job practice (on 5.1, read only as the legacy illustration above): `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 5; "done" }`; retain that exact object in the same session. `Wait-Job -Job $m04_job -Timeout 20`; if State is Completed, `Receive-Job -Job $m04_job -ErrorAction Stop`. If still Running, only after confirming the same newly created job object in this session, `Stop-Job -Job $m04_job -ErrorAction Stop`, then wait again with the same bounded wait. Verify terminal state Completed, Stopped or Failed; a failure is not acceptance. Only after confirming terminal state, `Remove-Job -Job $m04_job -ErrorAction Stop`. On an exception, inspect only the retained object in a finally-style cleanup; do not restart it or remove other jobs. Stop if the object or state is uncertain. A finished job needs no stop. Do not use this method to claim a native PID-targeted termination was verified.

Fictional supervisor trace: owned=true, identity=match, request=TERM, exit=observed, reaped=true. Negative trace: owned=true, identity=mismatch, request=not-issued. Compare both without executing a termination.

## Expected results

Normal completion should end with observed exit and cleanup. A stopped job is not a successful computation; report its actual terminal state. A request without confirmed exit is incomplete. The mismatched fictional identity produces no stop request.

## Common errors

Never send a termination to a PID copied from an unrelated listing, reused variable, system process, arbitrary group or process name. A successful request is not proof of exit. Do not confuse Stop-Job with Stop-Process.

## Safety

Never force termination, target a tree or select by wildcard/name. If ownership changes or a child cannot be safely confirmed, stop rather than retry. Keep worker life finite; use verified wait and cleanup, no broad fallback. No admin. Do not publish real process identifiers. PID-targeted native tests require the later supervised harness and are not verified here.

## Guided activity

Classify fictional traces: owned/match/exit observed; owned/mismatch; owned/match/request accepted but exit unknown. Identify which allow completion, which must refuse the request, and which require bounded observation. Practice only the cooperative or exact owned-job branch above.

## Summary

Stop only an owned, identity-bound disposable target; confirm actual exit and cleanup, not just a command result.

## Navigation

[Guide](../../../README.md) · [Previous: Foreground and background jobs](../jobs/README.md) · [Next: Permissions and access](../permissions/README.md)
