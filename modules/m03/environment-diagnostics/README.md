# Environment diagnostics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare isolated environment settings and identify configuration differences

## Prerequisites

[History and privacy](../shell-history/README.md)

## Concepts

Diagnose differences by isolating one factor: shell/version, working directory, environment marker or executable resolution. Compare known values, not entire environment dumps; redaction after collection is weaker than not collecting secrets.

## Examples

Use the verified disposable child setup in the [environment lesson](../environment/README.md). Before reading M03_SETTING overwrite it with the fixed fictional value, never inspect an inherited value. POSIX: `export M03_SETTING=alpha`; CMD: `set "M03_SETTING=alpha"`; PowerShell: `$env:M03_SETTING = 'alpha'`. In a separate child repeat with beta in place of alpha. For lookup use the full verified [PATH lab](../path-variable/README.md), including collision and selected-path checks before execution.

In two independent disposable environments set only M03_SETTING to alpha and beta respectively. Read the marker below. For a resolution investigation use the verified fixture from the PATH lesson; the lookup is instructional and must use a verified system path for where.exe if necessary.

POSIX: `printf '%s\n' "${M03_SETTING-unset}"`; CMD: `if defined M03_SETTING (echo %M03_SETTING%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SETTING) { $env:M03_SETTING } else { 'unset' }`.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

The isolated marker results are alpha and beta. A different result identifies a controlled difference, not a general machine defect. Resolution inspection identifies a candidate path, not proof of provenance.

## Common errors

Do not dump environment, profile or history to diagnose; do not change persistent settings to force a match.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Compare the two markers and describe a minimal reproducible report with no personal paths or credentials.

## Summary

Change one factor, compare fixed evidence, preserve privacy.

## Navigation

[Guide](../../../README.md) · [History and privacy](../shell-history/README.md)
