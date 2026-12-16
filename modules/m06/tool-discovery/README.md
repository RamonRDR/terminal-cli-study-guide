# Developer tool discovery

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify installed tool versions and invocation requirements

## Prerequisites

[Portable automation](../../m05/portable-automation/README.md)

## Concepts

Tool discovery separates a command name, shell alias/function, executable path and version. PATH order and current-directory search can change what resolves. A version string alone does not prove identity or compatibility; compare the resolved application with the trusted installation before invoking it. A missing tool is an expected diagnostic case, not a reason to install automatically.

## Examples

Manual discovery only: use a dedicated non-elevated shell in a verified private workspace with a trusted restricted PATH. Bash/Zsh use command -v; CMD uses the trusted system where.exe with PATH-only search; PowerShell uses Get-Command restricted to applications. The known names and fictional absent names below are fixed; do not execute lookup results. Inspect the trusted location privately before any later invocation. If the system root or lookup tool cannot be verified, read only.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```bash
command -v sh
printf 'lookup=%s\n' "$?"
command -v m06_demo_missing_4821
printf 'missing=%s\n' "$?"
```

In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

```batch
set "ERRORLEVEL="
"%SystemRoot%\System32\where.exe" $PATH:cmd.exe
echo lookup=%ERRORLEVEL%
"%SystemRoot%\System32\where.exe" $PATH:m06_demo_missing_4821.exe
echo missing=%ERRORLEVEL%
```

```powershell
$tool = Get-Command -Name cmd.exe -CommandType Application -ErrorAction SilentlyContinue
if ($tool) { $tool.Source } else { 'missing' }
$missing = Get-Command -Name m06_demo_missing_4821.exe -CommandType Application -ErrorAction SilentlyContinue
if ($missing) { 'unexpected' } else { 'missing' }
```

## Expected results

A known tool should resolve to an expected trusted location; the fictional absent name should not resolve. Bash/Zsh and CMD report zero for the successful lookup and nonzero for absence; PowerShell reports the explicit missing marker, not a native process exit code. Paths vary and are not copied to shared logs. S1 will verify representative identity and absence in QA, with version probes separate.

## Common errors

Do not assume an alias is an executable, choose the first of several matches blindly, or interpret the previous command's status after another command has run. CMD where and PowerShell discovery have different search behavior. An unexpected match for the fictional name is a reason to stop.

## Safety

Inspect PATH only locally; never publish private paths or environment dumps. Do not run unknown executables, modify PATH globally, install tools, elevate or execute arbitrary discovered strings. Verify the actual executable and its prerequisites. If unavailable, mark it unverified.

## Guided activity

Compare the known and missing names in your available shell. Record shell family, trusted tool category, found/absent, status or explicit marker, and version only if the trusted tool supports a documented version query. Explain why a lookup is different from execution.

## Summary

Resolve, verify, then invoke only a trusted known tool. Discovery evidence is specific to the environment.

## Navigation

[Guide](../../../README.md) · [Next: Workspace organization](../workspace-layout/README.md)
