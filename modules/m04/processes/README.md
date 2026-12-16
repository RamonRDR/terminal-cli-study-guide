# Process inspection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify processes and their identifiers

## Prerequisites

[Metadata and links](../../m01/metadata-links/README.md) · [Environment diagnostics](../../m03/environment-diagnostics/README.md)

## Concepts

An OS process is an executing program with a PID, lifetime, parent and state. A shell job is not necessarily one process. A PID can be reused after exit; a name, PID or matching username alone does not prove ownership. Inspection is not authorization to terminate.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

In Linux Bash or macOS Bash/Zsh, in the dedicated child session run `sleep 10 &`, immediately `m04_pid=$!`, then `ps -p "$m04_pid" -o pid=,ppid=` and `wait "$m04_pid"`. Execute in order, before the finite worker ends; if it has already ended, record that and do not retry against the old PID. GNU and BSD ps output conventions differ; compare the numeric PID and parent, not whitespace. The worker expires by itself; wait only for this child.

Windows PowerShell 5.1/7: `Get-Process -Id $PID` inspects the current dedicated shell process, not a target to stop. A process object and its creation identity are stronger evidence than a name. CMD tasklist can filter a PID, but CMD start does not return a reliable owned process handle. Illustration only, do not execute: `tasklist /fi "PID eq OWNED_PID" /fo csv /nh`; OWNED_PID is a nonnumeric placeholder, never a real target. For actual child inspection use a verified supervisor owning that child; otherwise interpret the fictional record below.

Fictional records: parent PID 4100, worker PID 4101, PPID 4100, state running; later the worker exits. These numbers are data, never command arguments.

## Expected results

POSIX wait should return the child's actual exit status (normally zero for sleep); the PID may disappear before inspection. PowerShell reports the dedicated shell's own identity. The fictional parent-child relation is demonstrable; neither a missing process nor a repeated PID establishes identity.

## Common errors

Do not confuse a shell PID with its child, an exited child with a live process, or a process name with proof of ownership. Avoid listing all process arguments or treating a snapshot as a durable identity.

## Safety

Inspect only your own training shell or finite owned child; never inspect real user process arguments or publish raw PIDs, usernames, command lines or paths. Do not send a signal. Record only a sanitized match/no-match and exit outcome. If ownership or liveness is uncertain, use fictional records.

## Guided activity

Draw a parent-child diagram for 4100 and 4101. Compare the fictional record before and after exit; explain why PID reuse makes a later matching number insufficient. If live practice is safe, compare the captured PID privately, wait for completion, and report only match and completed.

## Summary

Identify a process by its lifetime and relationship, not only its PID; keep inspection separate from termination.

## Navigation

[Guide](../../../README.md) · [Next: Foreground and background jobs](../jobs/README.md)
