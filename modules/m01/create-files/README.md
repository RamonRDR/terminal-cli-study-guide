# Creating files and directories

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create fictional files and directory trees locally

## Prerequisites

[Directory listing](../listing/README.md)

## Concepts

A directory groups entries; a file holds content and metadata. mkdir creates a directory, touch creates an absent file but updates timestamps if it already exists, and New-Item creates the requested item type. CMD echo with redirection creates or truncates a file; here it creates a new fictional text file only.

## Examples

Start in a new verified empty sandbox. Ensure draft does not exist, create it, verify it is a regular directory and not a link, then create the absent new.txt. Run commands one at a time and stop on errors.

CMD: `mkdir draft`; `echo sample>draft\new.txt`; `dir /b draft`.

Windows PowerShell 5.1 / PowerShell 7: `New-Item -ItemType Directory -Path draft`; `New-Item -ItemType File -Path draft/new.txt`; `Get-ChildItem -LiteralPath draft`.

Bash / Zsh: `mkdir draft`; `touch draft/new.txt`; `ls draft`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

A new draft directory contains new.txt. CMD writes sample plus a line ending, while the illustrated PowerShell and Unix commands create an empty file. List to verify; these are different content effects.

## Common errors

Existing names, permissions or incorrect location can cause failures. Redirection can truncate an existing file; touch is not a guarantee that a file was newly created.

## Safety

Do not overwrite existing data. If either name exists, stop and use a fresh sandbox; never add force options to make the example work.

## Guided activity

Repeat in a separate new sandbox with a directory named notes and an absent fictional text file. Explain why the file contents differ across commands.

## Summary

Create, verify type and location, then create only the intended absent file.

## Navigation

[Guide](../../../README.md) · [Previous: Directory listing](../listing/README.md) · [Next: Copying and moving](../copy-move/README.md)
