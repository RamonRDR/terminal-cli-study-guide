# PATH and resolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain executable discovery and PATH precedence

## Prerequisites

[Environment variables](../environment/README.md)

## Concepts

PATH lists search directories, not executable identities. POSIX uses colon and Windows semicolon; built-ins, functions, aliases, current directory, extensions and caches can affect resolution. A full path selects a specific file.

## Examples

Prepare a new empty verified lab from M00 with ordinary directories work, first, second and home, using the file manager. No symlinks, junctions or aliases of other files; choose a simple absolute path without shell metacharacters or PATH separators (apart from the drive colon on Windows). Check each directory and every ancestor before writing. Use only the disposable child setup in the [environment lesson](../environment/README.md). Do not modify the trusted parent PATH. Stop if any precondition fails.

Using a text editor, create exactly first/m03-probe and second/m03-probe on POSIX (plain ASCII, LF, no extension). First file has two lines: `#!/bin/sh` and `echo first`. Second has two lines: `#!/bin/sh` and `echo second`. Verify the contents and the trusted /bin/sh interpreter. While still in the lab root and before restricting PATH, run `chmod u+x first/m03-probe second/m03-probe`; check with `ls -l first/m03-probe second/m03-probe`. On Windows create exactly `first\m03-probe.cmd` and `second\m03-probe.cmd` (plain ASCII, CRLF, no extra .txt extension). First file has lines `@echo off` and `echo first`; second `@echo off` and `echo second`. Verify names, regular file types and contents; do not use existing executables.

Start a matching fresh disposable child from the verified lab root. Store its actual root and move to work. Verify work is empty (including hidden entries), then restrict PATH. For each shell execute its steps separately; stop on a failed command or unexpected output.

POSIX: `M03_LAB=$(pwd -P)`; `cd "$M03_LAB/work"`; `pwd -P`; `ls -a`; `export PATH="$M03_LAB/first:$M03_LAB/second"`. Check selection with `command -v m03-probe` and `test "$(command -v m03-probe)" = "$M03_LAB/first/m03-probe"` (status 0 required). Only then run `m03-probe`. Alias/function, stale hash or unexpected path: stop. Direct comparison: `"$M03_LAB/second/m03-probe"` prints second.

CMD: `set "M03_LAB=%CD%"`; `cd /d "%M03_LAB%\work"`; `cd`; `dir /a`; `set "PATH=%M03_LAB%\first;%M03_LAB%\second"`. Verify the system where.exe absolute path before use: `"%SystemRoot%\System32\where.exe" m03-probe.cmd`. It can list multiple files: require exactly the first and second fixture paths in that order, no current-directory or other candidate. Stop otherwise. Run name-based execution through the verified noninteractive CMD to avoid interactive DOSKEY expansion: `"%SystemRoot%\System32\cmd.exe" /d /v:off /c m03-probe.cmd`. Direct comparison: `"%SystemRoot%\System32\cmd.exe" /d /v:off /s /c ""%M03_LAB%\second\m03-probe.cmd""` prints second; use only the trusted disposable console with no unexpected macros.

PowerShell: `$M03_LAB = (Get-Location).ProviderPath`; `Set-Location -LiteralPath "$M03_LAB\work"`; `Get-Location`; `Get-ChildItem -Force`; `$env:Path = "$M03_LAB\first;$M03_LAB\second;$env:SystemRoot\System32"`. Verify actual resolution without filtering away shadowing: `$c = Get-Command m03-probe.cmd -ErrorAction Stop`; `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\first\m03-probe.cmd"` (True required). Inspect application candidates with `Get-Command m03-probe.cmd -CommandType Application`; do not invoke if the first check is False. Only then run `& 'm03-probe.cmd'`. Direct comparison: `& "$M03_LAB\second\m03-probe.cmd"` prints second.

Close the child. From the original trusted lab-root session start a separate child and repeat the root/work checks, then use the reversed assignment. POSIX: `export PATH="$M03_LAB/second:$M03_LAB/first"`; CMD: `set "PATH=%M03_LAB%\second;%M03_LAB%\first"`; PowerShell: `$env:Path = "$M03_LAB\second;$M03_LAB\first;$env:SystemRoot\System32"`. Verify reversed selection: POSIX `test "$(command -v m03-probe)" = "$M03_LAB/second/m03-probe"` (status 0); CMD repeat the absolute where.exe command and require second then first, exactly; PowerShell repeat the Get-Command assignment and require `$c.CommandType -eq 'Application' -and $c.Path -eq "$M03_LAB\second\m03-probe.cmd"` (True). Stop on mismatch before invoking. Name-based output must be second. Close the child to discard PATH changes. Fixed CI verifies actual fixture execution and two native lookup orders per tested environment; manual editor steps and displayed real-world paths remain instructional.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

The fixture executable prints first, then second with reversed order. Lookup output depends on the lab path; fixed CI tests actual execution and exact selection of its own lab fixtures, not a universal absolute path.

## Common errors

Never append an untrusted directory to persistent PATH or assume a successful lookup means the intended executable was chosen.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Predict both resolutions, inspect the chosen path, and compare a full-path invocation with name-based resolution.

## Summary

Precedence matters; check the actual selected executable.

## Navigation

[Guide](../../../README.md) · [Environment variables](../environment/README.md) · [Variables and scope](../variable-scope/README.md)
