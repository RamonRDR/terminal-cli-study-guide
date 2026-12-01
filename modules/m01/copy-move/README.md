# Copying and moving

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Copy, move and rename disposable files with verification

## Prerequisites

[Creating files and directories](../create-files/README.md)

## Concepts

Copy duplicates data while preserving the source; move changes the location or name. A destination that already exists can change the effect, including overwriting or placing a file inside a directory. Copy across filesystems need not preserve every metadata field; move across filesystems may copy then remove rather than perform an atomic rename.

## Examples

Prepare a fresh sandbox with a regular workspace folder containing fictional note.txt. Verify copy.txt and renamed.txt are absent and no item is a link. Copy, inspect both files and compare content, then move only the copy. Stop if a command fails or asks to overwrite.

CMD: `copy /-y workspace\note.txt workspace\copy.txt`; `move /-y workspace\copy.txt workspace\renamed.txt`; `dir /b workspace`.

Windows PowerShell 5.1 / PowerShell 7: `Copy-Item -LiteralPath workspace/note.txt -Destination workspace/copy.txt -ErrorAction Stop`; `Move-Item -LiteralPath workspace/copy.txt -Destination workspace/renamed.txt -ErrorAction Stop`; `Get-ChildItem -LiteralPath workspace`.

Bash / Zsh: `cp -i workspace/note.txt workspace/copy.txt`; `mv -i workspace/copy.txt workspace/renamed.txt`; `ls workspace`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

note.txt stays unchanged; copy.txt exists after copying and disappears after the move; renamed.txt contains the same fictional text. Verify names and contents with the file manager or editor.

## Common errors

Destination collisions and a trailing directory separator can change behavior. Interactive overwrite prompts differ by shell; PowerShell without Force is not a universal no-overwrite guarantee.

## Safety

Never approve an overwrite during this activity. Do not use recursive copy, wildcards or links; keep the original and both new destinations inside the lab.

## Guided activity

After verifying the original remains, make a second copy with an unused name and rename it. Explain the difference between duplication and relocation.

## Summary

Copy and move are different operations; verify source, destination, contents and final names.

## Navigation

[Guide](../../../README.md) · [Previous: Creating files and directories](../create-files/README.md) · [Next: Safe deletion](../delete-safely/README.md)
