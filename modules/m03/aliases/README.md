# Aliases and functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish aliases, functions and native executables

## Prerequisites

[Profiles and startup](../profiles/README.md)

## Concepts

Aliases expand or redirect names, functions contain shell code, and executables are separate files. POSIX alias expansion depends on shell/session mode; PowerShell aliases name a command, not an arbitrary argument string. CMD DOSKEY macros are interactive, not equivalent to functions.

## Examples

Use the verified disposable child setup in the [environment lesson](../environment/README.md). For CMD first complete the [PATH lab](../path-variable/README.md) with first selected; stop on any unexpected resolution or macro. Run the fixture name in the verified noninteractive CMD as described there. Do not inspect existing personal aliases or DOSKEY history.

Use unique fictional names in an isolated shell. Inspect an alias and invoke a fixed function separately. CMD demonstrates an internal command and the fixture executable from PATH; DOSKEY behavior is instructional only.

Bash/Zsh: `alias m03alias='printf alias-marker'`; `alias m03alias`; `m03func() { printf '%s\n' function-marker; }`; `m03func`.

PowerShell: `Set-Alias -Name m03alias -Value Write-Output -Scope Local`; `(Get-Command m03alias).CommandType`; `function m03func { 'function-marker' }`; `m03func`. CMD (in the verified noninteractive CMD from the PATH lab, never an interactive DOSKEY console): `echo internal-marker`; `m03-probe.cmd`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

Alias inspection identifies the alias; functions print function-marker. CMD echo prints internal-marker and the controlled executable prints first. CI tests alias existence/classification and function execution, not interactive DOSKEY or Bash alias expansion.

## Common errors

Do not shadow common commands or assume aliases accept parameters as functions do.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Classify each operation as alias, function, internal command or executable; explain the difference in CMD.

## Summary

Resolve command kind before treating names as interchangeable.

## Navigation

[Guide](../../../README.md) · [Profiles and startup](../profiles/README.md) · [History and privacy](../shell-history/README.md)
