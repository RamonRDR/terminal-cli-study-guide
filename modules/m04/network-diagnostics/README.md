# Basic network diagnostics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Interpret local network indicators without changing settings

## Prerequisites

[System and resource information](../system-info/README.md)

## Concepts

An interface may have several addresses. Loopback stays on the local host; a listening socket is not proof a remote service works. A port is a transport endpoint, not an application identity. DNS resolves names; no resolution or external contact is required in this lesson.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Use only these fictional records, no live interface enumeration: interface lo, address 127.0.0.1, endpoint 127.0.0.1:49152, state LISTEN; interface sample0, address 192.0.2.10, endpoint 192.0.2.10:49153, state LISTEN. The latter is a documentation-only fictional address, never a target. A third record state CLOSED has no listener. Interpret each in text.

Read-only command illustrations, not commands to run here: Linux `ip addr show dev lo` and `ss -ltn`; macOS `ifconfig lo0` and `netstat -an`; Windows CMD `ipconfig` and `netstat -an`; PowerShell 5.1/7 `Get-NetIPAddress` and `Get-NetTCPConnection` (availability varies by OS/modules). Linux ip/ss are not macOS syntax; Windows and BSD netstat flags/output differ. These commands can disclose real interfaces and connections. Do not execute unfiltered inventories for this activity.

For a later supervised local experiment, the specification requires an owned server bound explicitly to numeric `127.0.0.1` or `::1`, an OS-assigned ephemeral port, a bounded connection carrying an exact fictional marker, confirmed peer/bind address, and closure of both sockets. Do not use an existing listener, guess a port, bind all interfaces or run a live experiment without that supervisor. This lesson's offline interpretation is not a tested socket experiment.

## Expected results

First fictional record is loopback listening; second is a non-loopback fictional address, not permission to contact it; third has no listener. LISTEN alone does not prove a successful exchange. A supervised local payload match would prove only that exact local exchange, not DNS, Internet access or firewall policy.

## Common errors

Do not equate an IP with identity, LISTEN with remote reachability, or a local connection with Internet health. Do not assume output columns or availability match across Linux, macOS and Windows. Never treat documentation addresses as targets.

## Safety

No ping to public hosts, DNS requests, port scans, connection to other processes, adapter/firewall changes, or wildcard binding. No raw IP, port inventory or connection list in reports. Use fictional data only unless later approved owned loopback supervision meets the specification; no privilege elevation.

## Guided activity

Classify the three records as loopback, non-loopback or no listener. Explain what additional owned local exchange would demonstrate and what it would not. Record only fictional classifications.

## Summary

Interpret local indicators without changing configuration; fictional evidence and verified loopback observations are different.

## Navigation

[Guide](../../../README.md) · [Previous: System and resource information](../system-info/README.md) · [Next: Error diagnostics](../error-diagnostics/README.md)
