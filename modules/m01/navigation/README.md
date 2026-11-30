# Directory navigation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Navigate and confirm the current directory

## Prerequisites

[Paths and locations](../paths/README.md)

## Concepts

Changing location changes the meaning of later relative paths. CMD uses `cd /d` when a verified absolute destination also changes drives; PowerShell Set-Location accepts LiteralPath, avoiding wildcard interpretation. Bash and Zsh cd navigate directories; physical pwd resolves the current directory. A failed change can leave you in the old directory.

## Examples

Create a child folder named workspace in a fresh sandbox through the file manager. From the verified sandbox, enter it and check the location as separate steps. Stop if the first command fails.

CMD: `cd workspace`; `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Set-Location -LiteralPath workspace`; `Get-Location`.

Bash / Zsh: `cd workspace`; `pwd -P`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

The location should be the workspace child of the sandbox. Return using the exact verified sandbox path, then inspect the location again.

## Common errors

A misspelled folder, different drive, unquoted spaces or lack of access can prevent navigation. An unchanged prompt is not proof of success.

## Safety

Do not run any modifying command until the full destination has been confirmed. Do not use parent navigation to leave the sandbox or follow links.

## Guided activity

Create another child named study folder in the file manager. Navigate to it using a quoted relative path from the sandbox; compare the location before and after, and return via the verified absolute path.

## Summary

Navigate first, verify second, modify only after confirming the boundary.

## Navigation

[Guide](../../../README.md) · [Previous: Paths and locations](../paths/README.md) · [Next: Directory listing](../listing/README.md)
