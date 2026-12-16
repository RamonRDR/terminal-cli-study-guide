# Foreground and background jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish shell jobs from OS processes

## Prerequisites

[Process inspection](../processes/README.md)

## Concepts

Foreground means the shell waits for the command; background lets the shell continue. POSIX jobs are shell-local groups, not all OS processes. CMD start launches another process or window; it does not implement POSIX jobs. PowerShell jobs are objects with state and output, distinct from ordinary process objects.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Linux Bash/macOS Bash or Zsh: compare `sleep 2` with `sleep 2 &`, immediately `m04_pid=$!`, then `wait "$m04_pid"`. In an interactive shell jobs can list its own jobs; fg and bg require job control and are illustrative only here. A finite sleep ends even if you stop interacting.

CMD: `start "" /wait "%SystemRoot%\System32\cmd.exe" /d /c exit 0` then immediately `echo %ERRORLEVEL%`. The empty quoted title is intentional. Without /wait start may return before the child exits; this is a conceptual contrast, not a reliable PID or job table. Do not open an unbounded background child. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

**Coverage limitation:** The Windows PowerShell 5.1 background-job example is a legacy illustration only, not natively verified; read it without executing it on 5.1. Use PowerShell 7 for the owned-job practical activity, subject to all safety preconditions. This does not claim exact lesson snippets were executed by CI.

PowerShell 7 (on 5.1, read only as the legacy illustration above): assign the returned job with `$m04_job = Start-Job -ScriptBlock { Start-Sleep -Seconds 2; "done" }`. Run `Wait-Job -Job $m04_job -Timeout 15`, privately check its State is Completed, then `Receive-Job -Job $m04_job` and `Remove-Job -Job $m04_job`. If it is not completed, follow the owned-job cleanup procedure in the next lesson; do not remove unrelated jobs. Do not repeat the start command while the original job remains.

## Expected results

Foreground returns after completion, background may return before completion, and wait establishes the child result. CMD /wait waits for the fixed child; its status is inspected immediately. PowerShell job yields done once, after Completed; Receive-Job consumes available output unless retention is requested. Job metadata is variable.

## Common errors

Do not use a fixed delay as proof of readiness or completion. Do not treat start as returning a PID or assume PowerShell jobs and POSIX jobs have the same scope. A timeout is not successful completion.

## Safety

Use finite workers only, retain the exact child or job reference and wait for it. Do not use wildcard cleanup, all-job stop or remove operations, or leave unbounded tasks running. Keep private process metadata local; stop on failed cleanup.

## Guided activity

Write a timeline of shell return and worker completion for the foreground and background examples. For a fictional job with state Running, then Completed, identify when output can be collected. If practicing live, complete cleanup and record only the order and result.

## Summary

Background execution is not completion; wait on the owned reference, collect output and clean up.

## Navigation

[Guide](../../../README.md) · [Previous: Process inspection](../processes/README.md) · [Next: Stopping disposable processes](../stop-process/README.md)
