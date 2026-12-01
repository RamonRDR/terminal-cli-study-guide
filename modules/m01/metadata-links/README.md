# Metadata and links

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect metadata and distinguish links from regular files

## Prerequisites

[File discovery](../search-files/README.md)

## Concepts

Metadata includes size, type, timestamps and attributes. Unix permissions and Windows attributes/ACLs are not equivalent. A symbolic link stores a reference to another path and may point outside the lab or be broken; hard links are names for the same underlying file, not symbolic pointers. Windows junctions are another reparse-point form. GNU and BSD stat formatting/options differ; use default output for inspection.

## Examples

Create a regular workspace and fictional note.txt in a fresh sandbox. Inspect the file without editing. CMD dir /al lists reparse-point entries and may report no matches; PowerShell properties vary by version; ls -ld inspects the named entry. Optional Unix-only demonstration: after verifying link.txt is absent, create a relative symlink with `ln -s note.txt workspace/link.txt` and inspect the link itself with `ls -ld workspace/link.txt`. Do not open or follow it. Windows link creation is not required.

CMD: `dir /a workspace\note.txt`; `dir /al workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Item -LiteralPath workspace/note.txt | Select-Object Name,Length,Attributes,LinkType,Target`.

Bash / Zsh: `stat workspace/note.txt`; `ls -ld workspace/note.txt`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

The regular file has a name, size and metadata; the optional symbolic link is a distinct directory entry pointing to note.txt. The link and target are not equivalent. No fixed timestamp, permission string or output format is assumed.

## Common errors

Size is bytes, not character count. A link may look like a regular path; some commands follow links by default or via options. An empty LinkType does not prove every parent is safe.

## Safety

Do not change permissions, elevate, create Windows junctions, follow links, or delete the target. Leave the optional link in the lab and do not reuse that tree for earlier recursive searches.

## Guided activity

Compare metadata for two regular fictional files of different sizes. If using the optional Unix demonstration, identify the link and its relative target without traversing it.

## Summary

Inspect metadata and distinguish entries from their targets; do not assume platform-specific formats or link semantics are identical.

## Navigation

[Guide](../../../README.md) · [Previous: File discovery](../search-files/README.md)
