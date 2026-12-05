# Editor-integrated terminal

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify editor terminal profile and working directory

## Prerequisites

[Workspace organization](../workspace-layout/README.md)

## Concepts

An integrated terminal hosts a shell inside an editor. The editor, terminal interface, shell and current directory are different layers; two tabs can have different environments and profiles. VS Code and Windows Terminal are optional interfaces, not additional shell certifications.

## Examples

Manual/documentary: if a trusted editor is already available, open only a verified private disposable folder, inspect the terminal profile and open a dedicated session without personal startup changes. Otherwise use an existing standalone shell. Read the matching cwd and version indicators; Bash/Zsh variables indicate the corresponding active shell only when interpreted in that shell. No GUI automation or setting changes.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```bash
pwd -P
printf '%s\n' "$BASH_VERSION" "$ZSH_VERSION"
```

```batch
cd
ver
```

```powershell
Get-Location
$PSVersionTable.PSVersion
```

## Expected results

The displayed cwd matches the intended workspace after private verification. Bash or Zsh version variable may be populated while the other is empty; CMD displays Windows version, PowerShell its version. Record only sanitized shell/profile and expected cwd match. S2 covers shell cwd, not editor GUI.

## Common errors

Do not infer the shell from the editor title, assume a new tab inherits another tab's cwd, or equate Windows Terminal with PowerShell. A shell variable alone is not trusted executable identity.

## Safety

Do not open unknown workspaces, run tasks/extensions, change personal settings, install editor components or paste untrusted commands. If the session or startup context is uncertain, read only. Git Bash/WSL and emulators are not homologated.

## Guided activity

Compare two dedicated sessions by profile and cwd without changing global configuration. If no editor is installed, draw the four layers and record standalone shell evidence; mark GUI portion unverified.

## Summary

Identify the actual shell and cwd before running a project command; editor integration is optional.

## Navigation

[Guide](../../../README.md) · [Previous: Workspace organization](../workspace-layout/README.md) · [Next: Git CLI context](../git-cli-context/README.md)
