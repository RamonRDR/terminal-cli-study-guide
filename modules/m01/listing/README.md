# Directory listing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect visible and hidden entries with platform-aware options

## Prerequisites

[Directory navigation](../navigation/README.md)

## Concepts

Listing is inspection, not modification. CMD dir /b gives bare names and /a includes all attributes; PowerShell Get-ChildItem returns objects and Force includes hidden items but does not grant access; ls prints text. On Unix-like systems a leading dot hides names in ordinary ls. Windows hidden attributes are different; a dot-prefixed name alone need not be hidden.

## Examples

In a new sandbox, use the file manager to create workspace with note.txt and .hidden.txt, both fictional. If your file manager allows it, inspect the Windows Hidden attribute separately. Compare ordinary and expanded listings.

CMD: `dir /b workspace`; `dir /b /a workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace`; `Get-ChildItem -LiteralPath workspace -Force`.

Bash / Zsh: `ls workspace`; `ls -a workspace`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

The expanded listing should include both names; on Bash/Zsh ls -a can also include dot and dot-dot entries. Ordering, columns and timestamps may differ. A hidden attribute is not identical to a leading dot.

## Common errors

Do not confuse formatting with content, assume all shells share flags, or assume Force bypasses permissions. A bare-name listing does not tell you a file's type.

## Safety

Inspect the folder before modifying anything. Do not change hidden attributes on personal or system files.

## Guided activity

Record the two listings and explain why a name may appear in both on Windows but only the expanded listing on Unix-like systems.

## Summary

Listing options are shell-specific; distinguish names, attributes and object output.

## Navigation

[Guide](../../../README.md) · [Previous: Directory navigation](../navigation/README.md) · [Next: Creating files and directories](../create-files/README.md)
