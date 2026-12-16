# System and resource information

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect OS, disk and resource indicators read-only

## Prerequisites

[Identity and least privilege](../identity/README.md)

## Concepts

OS family, CPU architecture, disk capacity, free space and allocated file size describe different properties. Apparent file bytes can differ from allocated blocks. Values change over time; a valid result has meaningful units and relationships, not a universal number.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Create an absent regular single-link note.txt with the exact fictional ASCII bytes abc (no newline) in the verified workspace using an editor that can save without BOM or newline; otherwise record actual byte count including any newline. Do not write to system files.

Linux Bash/macOS Bash or Zsh: `uname -s` and `uname -m` inspect kernel family and architecture; `df -k .` shows filesystem capacity at current location and `du -k note.txt` allocated blocks of the fixture; `wc -c < note.txt` measures bytes. GNU/BSD formats and block accounting can differ.

CMD: `ver` reports Windows version; `dir /-c note.txt` reports named fixture size and volume information. `systeminfo` can reveal host and installation details; illustrative only, do not run as part of this exercise. PowerShell 5.1/7: `[System.Environment]::OSVersion.Platform` for platform; `Get-Item -LiteralPath 'note.txt' | Select-Object Length` for fixture byte length; `Get-PSDrive -PSProvider FileSystem` illustrates filesystem drive capacity, but avoid dumping all drives in a report and inspect only the current verified workspace's filesystem drive privately. No OS inventory dump.

Fictional records: capacity 1000 KiB, available 400 KiB, note length 3 bytes, allocated 4 KiB.

## Expected results

File length is 3 only if bytes are exactly abc. Allocated blocks may differ. Capacity and available space should have coherent nonnegative units; available is not greater than capacity. Kernel and architecture names vary. Record expected relation rather than exact machine totals.

## Common errors

Do not compare KiB with bytes, free space with memory, or allocated size with content length. Do not assume GNU and BSD formatting or OS version strings match. A virtual machine may report virtual resources.

## Safety

Read only the necessary indicators and the fictional file. Do not share machine name, serial numbers, installed software, full drive list or paths. No system changes or cleanup outside the lab. If output includes sensitive data, keep it local and report only semantic checks.

## Guided activity

Compute the fictional available fraction 400/1000 and distinguish 3 bytes from 4 KiB allocated. Check your fictional fixture size if safe and report only matches-expected and units, not real capacity.

## Summary

Use scoped read-only facts with correct units and compare semantic relationships.

## Navigation

[Guide](../../../README.md) · [Previous: Identity and least privilege](../identity/README.md) · [Next: Basic network diagnostics](../network-diagnostics/README.md)
