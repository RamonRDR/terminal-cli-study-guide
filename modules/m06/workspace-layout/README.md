# Workspace organization

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Organize a reproducible local project workspace

## Prerequisites

[Developer tool discovery](../tool-discovery/README.md)

## Concepts

A reproducible workspace has a known root, predictable relative paths and separate source, data, documentation and temporary output. The current working directory belongs to a process, not to the project name. A small inventory makes unintended changes visible.

## Examples

Prepare a new private empty directory using the safe-workspace lesson. By manual local editor, create only a regular single-link ASCII file named demo report.txt with one line ready and a final newline; keep missing.txt absent. Verify all path components, ownership, inventory and trusted read tools; enter the root in the dedicated shell and run the matching read-only example. For Bash/Zsh verify cat; for PowerShell use trusted built-in cmdlets.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```bash
pwd -P
cat './demo report.txt'
printf 'read=%s\n' "$?"
cat './missing.txt'
printf 'missing=%s\n' "$?"
```

In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

```batch
set "ERRORLEVEL="
cd
type "demo report.txt"
echo read=%ERRORLEVEL%
type "missing.txt"
echo missing=%ERRORLEVEL%
```

```powershell
Get-Location
Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
try { Get-Content -LiteralPath './missing.txt' -ErrorAction Stop }
catch { 'missing' }
```

## Expected results

Observe the private root and one line ready. The missing file read fails (nonzero in Bash/Zsh and CMD; caught terminating error and explicit missing marker in PowerShell). No file is created or changed. Path display and error text differ; do not share raw paths. S2 will compare controlled workspace identity, exact content and inventory.

## Common errors

Relative paths are not relative to an editor tab. Missing quotes split names containing spaces; a successful directory display does not prove file identity. PowerShell errors may be nonterminating unless explicitly handled.

## Safety

Use only owned regular fixtures in a verified private directory; reject symlinks, junctions/reparse points, unexpected entries and replacements. Never redirect output into an existing target or clean an unknown directory. Stop on uncertain identity; clean only verified owned artifacts.

## Guided activity

Sketch src, data, docs and tmp as a proposed layout on paper; do not create unnecessary files. Run the fixed read and missing case only if preconditions hold. Compare inventory before/after and explain which relative path depends on cwd.

## Summary

Make cwd, inputs and effects explicit; reproducibility begins with a known workspace.

## Navigation

[Guide](../../../README.md) · [Previous: Developer tool discovery](../tool-discovery/README.md) · [Next: Editor-integrated terminal](../editor-terminal/README.md)
