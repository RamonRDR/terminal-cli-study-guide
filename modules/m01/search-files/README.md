# File discovery

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find files using names and attributes without assuming equivalent globbing

## Prerequisites

[Safe deletion](../delete-safely/README.md)

## Concepts

Discovery searches an intended tree without modifying it. CMD dir /s searches descendants and /a-d excludes directories; wildcard matching is Windows-specific. PowerShell Filter delegates matching to the filesystem provider, returns objects, and File selects files. Unix find tests entries and receives a quoted pattern; unquoted patterns can expand in the shell before find runs. Case, hidden entries and wildcard semantics vary.

## Examples

Build a new regular workspace with note.txt, nested/report.txt and image.bin through the file manager, all fictional. Inspect the tree for links first, then search only workspace. These commands list results without deletion.

CMD: `dir /b /s /a-d workspace\*.txt`.

Windows PowerShell 5.1 / PowerShell 7: `Get-ChildItem -LiteralPath workspace -Filter '*.txt' -File -Recurse`.

Bash / Zsh: `find workspace -type f -name '*.txt'`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

The intended matches include note.txt and nested/report.txt, not image.bin. Output may be absolute paths, objects or relative paths. Compare membership rather than ordering or formatting.

## Common errors

Unquoted shell patterns can expand early; recursive commands may traverse unexpected trees. Hidden entry treatment varies. A search result is not permission to modify a file.

## Safety

Use a tiny known lab, no links/junctions, no root searches, no follow-link options, and no action flags that delete or execute anything.

## Guided activity

Create another fictional file with an unused .txt name in the same known tree and search again. Compare names and explain why syntax is not interchangeable.

## Summary

Search by intent, quote patterns for the appropriate shell, and treat results as read-only evidence.

## Navigation

[Guide](../../../README.md) · [Previous: Safe deletion](../delete-safely/README.md) · [Next: Metadata and links](../metadata-links/README.md)
