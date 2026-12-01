# Safe deletion

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify destructive effects and preview target selection

## Prerequisites

[Copying and moving](../copy-move/README.md)

## Concepts

Terminal deletion commonly bypasses the recycle bin. Preview a single exact regular file before deciding whether to remove it. PowerShell WhatIf describes a proposed action without executing it; CMD del /p and Unix rm -i request confirmation but are not dry runs. Deleting a link is not the same as deleting its target.

## Examples

Create a fresh sandbox with regular workspace, disposable.txt and keep.txt, all fictional. Verify full paths and types; inspect disposable.txt first. Only if you choose to remove that exact file, run the confirmation command and approve only the expected target. A read-only preview is enough to practice without deleting.

Before any delete command, confirm the recorded absolute lab path and inspect each parent component in the file manager: ordinary local directory, not a symbolic link, junction or other reparse point. If you cannot positively establish this, stop after read-only inspection. Execute the checks below one at a time, from the verified lab root, not as a pasted block.

CMD read-only preflight: `cd`; `dir /a .`; `dir /a:l /b .`; `dir /a workspace`; `dir /a:l /b workspace`. In the parent listings, require workspace to be an ordinary directory and disposable.txt to be the exact regular file with a byte size, not a directory or reparse entry. Reject workspace or disposable.txt in the corresponding reparse listing; no matches can be reported as file not found. If any output is ambiguous or an inspection fails unexpectedly, stop. A bare-name listing alone does not establish type. CMD del accepts a directory target and can delete files inside it even without recursion or wildcards; see [Microsoft del documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/del).

Windows PowerShell 5.1 / PowerShell 7 read-only preflight: `Get-Location`; `Get-Item -LiteralPath '.', 'workspace', 'workspace/disposable.txt' | Select-Object FullName,PSIsContainer,Attributes,LinkType`. Require exact full paths, containers for the two directories, no container for disposable.txt, no ReparsePoint attribute or link type for any entry. Stop if any check is uncertain.

Bash / Zsh read-only preflight: `pwd -P`; `ls -ld . workspace workspace/disposable.txt`. Require the recorded physical lab path, type d for both directories, type - for the exact file, and no symbolic link. Check the parent components as above.

Only after all applicable checks pass, optionally run the matching confirmation command below. Do not approve any other target; stop if the listing or target changes. These commands are not a guarantee against concurrent changes.

CMD: `dir /b workspace\disposable.txt`; `del /p workspace\disposable.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/disposable.txt`; `Remove-Item -LiteralPath workspace/disposable.txt -WhatIf`; `Remove-Item -LiteralPath workspace/disposable.txt -Confirm`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `ls -l workspace/disposable.txt`; `rm -i workspace/disposable.txt`; `ls workspace`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

Expected results: every read-only check leaves both files unchanged. After confirmed deletion only keep.txt remains; if declined or only previewed, both remain. Verify with the final listing. Deletion is not required.

## Common errors

Wildcards may match more than intended, and a failed cd may leave the old directory active. WhatIf is not a backup. An absent confirmation is not evidence of safety.

## Safety

Never use recursive, forced or wildcard removal, roots, personal data, directories, links or administrator access. If anything is unexpected, stop; leave the lab for later inspection.

## Guided activity

Perform only the preview first and identify which file must remain. Optionally confirm deletion of the exact disposable file, then compare before and after listings.

## Summary

Inspect, decide, confirm one exact disposable target, and verify what remains.

## Navigation

[Guide](../../../README.md) · [Previous: Copying and moving](../copy-move/README.md) · [Next: File discovery](../search-files/README.md)
